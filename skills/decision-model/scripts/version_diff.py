#!/usr/bin/env python3
"""Compare two answer caches for the same cases: one from the pinned model, one from a candidate.

Why: a new model version can score higher overall and still change many individual answers. An
average hides that churn, and thresholds fitted on the old version do not carry over. Run this
before moving a pin. It makes no model call: both caches come from calibrate.py (or ensemble.py /
optimize_questions.py), which write one row per case with the model that answered.

Input
  --old old.cache.jsonl     answers from the model in production (rows: {"id", "model", "answers"})
  --new new.cache.jsonl     answers from the candidate model, same cases, same questions
  --cases cases.jsonl       optional labels ({"id", "labels": {"<question>": truth}}); adds accuracy,
                            fixed and broken counts, on the eval split and on all cases
  --thresholds t.json       optional thresholds.json from calibrate.py for the OLD model; noul
                            decisions use its thresholds (and bands). Without it: 0.5, with a warning
  --max-churn 0.02          share of cases per question whose decision may differ before the exit
                            code says "recalibrate first". 0.02 is a starting default, not a measured
                            value: set it from what one changed decision costs you
  --eval-fraction 0.3       must match the calibrate.py run that produced the thresholds

Output: a Markdown report on stdout, --out diff.json if given.
Exit 0: churn within --max-churn on every question. Exit 4: at least one question is over.
Exit 2: the inputs cannot be compared (same model, mixed cache, no shared cases).
Either way, thresholds are refitted on the new model before it serves traffic.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calibrate import load_jsonl, split_of  # noqa: E402


def load_cache(path):
    rows = {r["id"]: r for r in load_jsonl(path)}
    models = sorted({str(r.get("model") or "unknown (no model field)") for r in rows.values()})
    return rows, models


def decide(ans, qtype, thr):
    """The decision a system would act on. Noul: yes / no, or middle when a band is set."""
    if qtype == "noul":
        p = ans["noul"]
        band = thr.get("band") or {}
        if band.get("low") is not None and band.get("high") is not None:
            return "no" if p <= band["low"] else "yes" if p >= band["high"] else "middle"
        return "yes" if p >= thr.get("threshold", 0.5) else "no"
    if qtype == "choice":
        return ans["choice"]
    return round(ans["score"])


def value(ans, qtype):
    return ans["noul"] if qtype == "noul" else ans["score"] if qtype == "score" else ans.get("confidence")


def truth_of(label, qtype):
    if qtype == "noul":
        return "yes" if label else "no"
    return label if qtype == "choice" else round(float(label))


def right(decision, label, qtype):
    return decision == truth_of(label, qtype)  # a noul "middle" is never counted as right


def diff_question(name, ids, old, new, thr, labels, split):
    qtype = old[ids[0]]["answers"][name].get("type") or thr.get("type") or (
        "noul" if "noul" in old[ids[0]]["answers"][name] else "choice" if "choice" in old[ids[0]]["answers"][name] else "score")
    changed, shift = [], []
    stats = {s: {"n": 0, "old_right": 0, "new_right": 0, "fixed": 0, "broken": 0} for s in ("eval", "all")}
    for i in ids:
        a, b = old[i]["answers"][name], new[i]["answers"][name]
        da, db = decide(a, qtype, thr), decide(b, qtype, thr)
        if da != db:
            changed.append({"id": i, "old": da, "new": db})
        va, vb = value(a, qtype), value(b, qtype)
        if va is not None and vb is not None:
            shift.append(abs(va - vb))
        if i in labels and name in labels[i]:
            ra, rb = right(da, labels[i][name], qtype), right(db, labels[i][name], qtype)
            for s in ("all",) + (("eval",) if split[i] == "eval" else ()):
                st = stats[s]
                st["n"] += 1
                st["old_right"] += ra
                st["new_right"] += rb
                st["fixed"] += (rb and not ra)
                st["broken"] += (ra and not rb)
    return {"type": qtype, "n": len(ids), "changed": len(changed), "churn": len(changed) / len(ids),
            "mean_abs_shift": (sum(shift) / len(shift)) if shift else None,
            "examples": changed[:10], "labelled": {s: v for s, v in stats.items() if v["n"]}}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--old", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--cases")
    ap.add_argument("--thresholds")
    ap.add_argument("--max-churn", type=float, default=0.02)
    ap.add_argument("--eval-fraction", type=float, default=0.3)
    ap.add_argument("--out")
    a = ap.parse_args(argv)

    old, old_models = load_cache(a.old)
    new, new_models = load_cache(a.new)
    for label, models in (("--old", old_models), ("--new", new_models)):
        if len(models) != 1:
            print(f"{label} holds answers from {len(models)} models ({', '.join(models)}); each cache must come "
                  "from one model", file=sys.stderr)
            return 2
    if old_models == new_models:
        print(f"both caches are from {old_models[0]}; nothing to compare. For run-to-run jitter, that is expected "
              "to be small; this script compares two model versions", file=sys.stderr)
        return 2
    ids = sorted(set(old) & set(new))
    if not ids:
        print("the two caches share no case ids", file=sys.stderr)
        return 2
    thresholds = {}
    if a.thresholds:
        with open(a.thresholds, encoding="utf-8") as f:
            t = json.load(f)
        thresholds = t.get("questions", {})
        if t.get("model") not in (None, old_models[0]):
            print(f"WARNING: thresholds were fitted on {t.get('model')}, but --old is {old_models[0]}", file=sys.stderr)
    labels = {c["id"]: c.get("labels", {}) for c in load_jsonl(a.cases)} if a.cases else {}
    split = {i: split_of(i, a.eval_fraction) for i in ids}
    names = sorted(set(old[ids[0]]["answers"]) & set(new[ids[0]]["answers"]))

    only = len(set(old) ^ set(new))
    print(f"# Model version diff\n\nold: {old_models[0]} | new: {new_models[0]} | shared cases: {len(ids)}"
          + (f" ({only} cases are in only one cache and were skipped)" if only else "") + "\n")
    if len(ids) < 50:
        print(f"> WARNING: only {len(ids)} shared cases. Treat every number below as direction only.\n")
    result = {"old": old_models[0], "new": new_models[0], "n": len(ids), "max_churn": a.max_churn, "questions": {}}
    over = []
    for name in names:
        use = [i for i in ids if name in old[i]["answers"] and name in new[i]["answers"]]
        thr = thresholds.get(name, {})
        r = diff_question(name, use, old, new, thr, labels, split)
        result["questions"][name] = r
        if r["churn"] > a.max_churn:
            over.append(name)
        print(f"## {name} ({r['type']})\n")
        if r["type"] == "noul":
            if thr.get("band", {}).get("low") is not None:
                print(f"decision rule: band <= {thr['band']['low']} no, >= {thr['band']['high']} yes, else middle (old model's)")
            elif "threshold" in thr:
                print(f"decision rule: threshold {thr['threshold']} (old model's)")
            else:
                print("decision rule: 0.5, because no --thresholds entry exists for this question. Fit one first.")
        shift = "n/a" if r["mean_abs_shift"] is None else f"{r['mean_abs_shift']:.3f}"
        what = {"noul": "probability", "choice": "confidence", "score": "score"}[r["type"]]
        print(f"- decisions changed: {r['changed']}/{r['n']} ({r['churn']:.1%}); mean absolute {what} shift {shift}")
        for s in ("eval", "all"):
            st = r["labelled"].get(s)
            if st:
                print(f"- labelled, {s} (n={st['n']}): old right {st['old_right']}, new right {st['new_right']}; "
                      f"fixed {st['fixed']}, broken {st['broken']}")
        if not r["labelled"]:
            print("- no labels given: churn says how much moved, not which version is right")
        if r["examples"]:
            print("- first changes: " + ", ".join(f"{e['id']} {e['old']}->{e['new']}" for e in r["examples"][:5]))
        print()
    if over:
        print(f"**Over --max-churn {a.max_churn:.1%}: {', '.join(over)}.** Keep the pin on {old_models[0]}; refit on "
              f"{new_models[0]} with calibrate.py and read the changed cases before switching.")
    else:
        print(f"Churn is within --max-churn {a.max_churn:.1%} on every question. Thresholds are still refitted on "
              f"{new_models[0]} (calibrate.py with a fresh --answers file) before the pin moves.")
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
    return 4 if over else 0


if __name__ == "__main__":
    sys.exit(main())
