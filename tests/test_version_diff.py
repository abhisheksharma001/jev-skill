"""S-35: version_diff.py reports per-case churn between two model versions. Offline, no key."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "skills", "decision-model", "scripts")
sys.path.insert(0, SCRIPTS)
import version_diff as vd  # noqa: E402

OLD, NEW = "jev-1.13.0", "jev-1.14.0"


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f)


def row(i, model, p=None, choice=None, score=None):
    ans = {}
    if p is not None:
        ans["flag"] = {"type": "noul", "noul": p}
    if choice is not None:
        ans["team"] = {"type": "choice", "choice": choice, "confidence": 0.8}
    if score is not None:
        ans["urgency"] = {"type": "score", "score": score}
    return {"id": f"k{i}", "model": model, "answers": ans, "input_tokens": 1, "latency_ms": 0}


class VersionDiff(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def path(self, name, rows):
        p = os.path.join(self.d, name)
        with open(p, "w") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")
        return p

    def run_diff(self, args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = vd.main(args)
        return code, out.getvalue(), err.getvalue()

    def test_same_average_can_hide_churn(self):
        # 100 cases, truth alternates. Old is wrong on k0..k9, new is wrong on k10..k19:
        # accuracy is 90/100 for both, yet 20 decisions changed.
        n = 100
        truth = [i % 2 for i in range(n)]

        def p(i, wrong):
            y = truth[i] if i not in wrong else 1 - truth[i]
            return 0.9 if y else 0.1

        old = self.path("old.jsonl", [row(i, OLD, p=p(i, range(0, 10))) for i in range(n)])
        new = self.path("new.jsonl", [row(i, NEW, p=p(i, range(10, 20))) for i in range(n)])
        cases = self.path("cases.jsonl", [{"id": f"k{i}", "labels": {"flag": truth[i]}} for i in range(n)])
        out_json = os.path.join(self.d, "diff.json")
        code, out, _ = self.run_diff(["--old", old, "--new", new, "--cases", cases, "--out", out_json])
        self.assertEqual(code, 4)
        r = read_json(out_json)["questions"]["flag"]
        self.assertEqual(r["changed"], 20)
        self.assertAlmostEqual(r["churn"], 0.20)
        self.assertEqual(r["labelled"]["all"], {"n": 100, "old_right": 90, "new_right": 90, "fixed": 10, "broken": 10})
        self.assertIn("Keep the pin on jev-1.13.0", out)

    def test_no_change_exits_zero_and_still_says_refit(self):
        rows = [(i, 0.9 if i % 2 else 0.1) for i in range(60)]
        old = self.path("old.jsonl", [row(i, OLD, p=p) for i, p in rows])
        new = self.path("new.jsonl", [row(i, NEW, p=p + 0.01) for i, p in rows])
        code, out, _ = self.run_diff(["--old", old, "--new", new])
        self.assertEqual(code, 0)
        self.assertIn("0/60", out)
        self.assertIn("still refitted on jev-1.14.0", out)
        self.assertIn("no labels given", out)

    def test_threshold_from_old_model_decides_the_churn(self):
        # 0.62 -> 0.58 is no change at 0.5, and a flip at a fitted threshold of 0.6.
        old = self.path("old.jsonl", [row(i, OLD, p=0.62) for i in range(50)])
        new = self.path("new.jsonl", [row(i, NEW, p=0.58) for i in range(50)])
        code, out, _ = self.run_diff(["--old", old, "--new", new])
        self.assertEqual(code, 0)
        self.assertIn("decision rule: 0.5", out)
        thr = os.path.join(self.d, "t.json")
        write_json(thr, {"model": OLD, "questions": {"flag": {"type": "noul", "threshold": 0.6}}})
        code, out, _ = self.run_diff(["--old", old, "--new", new, "--thresholds", thr])
        self.assertEqual(code, 4)
        self.assertIn("50/50", out)

    def test_band_move_into_the_middle_counts_as_a_change(self):
        old = self.path("old.jsonl", [row(i, OLD, p=0.95) for i in range(50)])
        new = self.path("new.jsonl", [row(i, NEW, p=0.80) for i in range(50)])
        thr = os.path.join(self.d, "t.json")
        write_json(thr, {"model": OLD, "questions": {"flag": {"type": "noul", "threshold": 0.5,
                                                          "band": {"low": 0.1, "high": 0.9}}}})
        code, out, _ = self.run_diff(["--old", old, "--new", new, "--thresholds", thr])
        self.assertEqual(code, 4)
        self.assertIn("yes->middle", out)

    def test_choice_and_score_churn(self):
        old = self.path("old.jsonl", [row(i, OLD, choice="billing", score=2.2) for i in range(50)])
        new = self.path("new.jsonl", [row(i, NEW, choice="billing" if i >= 5 else "sales", score=2.4) for i in range(50)])
        out_json = os.path.join(self.d, "diff.json")
        code, _, _ = self.run_diff(["--old", old, "--new", new, "--max-churn", "0.2", "--out", out_json])
        self.assertEqual(code, 0)
        q = read_json(out_json)["questions"]
        self.assertEqual((q["team"]["changed"], q["urgency"]["changed"]), (5, 0))

    def test_refuses_same_model_mixed_cache_and_disjoint_ids(self):
        a = self.path("a.jsonl", [row(i, OLD, p=0.9) for i in range(5)])
        b = self.path("b.jsonl", [row(i, OLD, p=0.9) for i in range(5)])
        mixed = self.path("m.jsonl", [row(0, OLD, p=0.9), row(1, NEW, p=0.9)])
        other = self.path("o.jsonl", [row(i + 100, NEW, p=0.9) for i in range(5)])
        for args, needle in ((["--old", a, "--new", b], "both caches are from"),
                             (["--old", a, "--new", mixed], "2 models"),
                             (["--old", a, "--new", other], "share no case ids")):
            code, _, err = self.run_diff(args)
            self.assertEqual(code, 2)
            self.assertIn(needle, err)

    def test_small_set_warns(self):
        old = self.path("old.jsonl", [row(i, OLD, p=0.9) for i in range(10)])
        new = self.path("new.jsonl", [row(i, NEW, p=0.9) for i in range(10)])
        _, out, _ = self.run_diff(["--old", old, "--new", new])
        self.assertIn("only 10 shared cases", out)

    def test_makes_no_model_call(self):
        with open(os.path.join(SCRIPTS, "version_diff.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertNotIn("jev_client", src)
        self.assertNotIn("urllib", src)


if __name__ == "__main__":
    unittest.main()
