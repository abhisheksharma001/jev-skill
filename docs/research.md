# Research flags

### R-1 — Can skill-side techniques bring a Jev system within 3 points of Fable at under 10% of its cost?

**Where:** S-4 · docs/benchmarks · decision: README headline claim
**Find out:** held-out accuracy and cost of four setups on the same cases: Jev single question, multi-Jev (S-3), multi-Jev + Fable on the middle band, Fable alone. If the gap stays above 3 points, the README says so and the skill recommends the cascade only.
**Confidence:** medium — independent reports show 62-89% to 95% from decomposition alone (phishing), but not on our data.
**Review:** none.
**Status:** answered 2026-09-21.
**Answer:** Voice (synthetic, n=44): met, 100% with 0% escalated vs Fable 100%. Banking77 (public, n=134): 89.6% at 13% escalated vs Fable 91.8%: within 3 points, escalation share 3 points over the 10% bar; parity at 32%. Largest gain on both came from design-time rewriting (84.1 to 100, 76.1 to 83.6). Paraphrase voting added nothing. Source: docs/benchmarks/system/results.md, bench/score_system.py. Confidence now medium: single run, small n.

### R-2 — Which public labelled dataset is licence-clean and hard enough for the headline benchmark?

**Where:** S-4 · scripts/bench · dataset choice
**Find out:** name, licence, size, and whether a single-question Jev baseline leaves headroom (below ~92%).
**Confidence:** high — licence file read at source, headroom measured.
**Review:** none (running model is Fable, the strongest available).
**Status:** answered 2026-09-21.
**Answer:** BANKING77 (PolyAI), CC-BY-4.0 per https://github.com/PolyAI-LDN/task-specific-datasets/blob/master/LICENSE (read 2026-09-21) and the Hugging Face card. 3,084 test rows, 77 intents. Names-only Jev baseline 76.1% on a seeded 400-row sample, so headroom exists. Known label noise caps all setups.

### R-3 — Does the benchmark hold on real (non-synthetic) voice transcripts and with a reproducible frontier baseline?

**Where:** docs/benchmarks/system/results.md · voice table · README headline
**Find out:** same four setups on redacted real calls with human labels, and a Fable baseline run from an API key so others can re-run it. Decides whether the "met" verdict on voice survives.
**Confidence:** low — the voice set is synthetic, n=44, and label definitions were shared with the question author.
**Review:** higher model — running model (Fable 5.1) is already the strongest available; Abhishek decides.
**Status:** open.
**Answer:**

### R-4 — Does the router hold at 94 skills on real prompts?

**Where:** S-18.
**Find out:** wrong-hint and missed-hint rates on 30-50 labelled shadow-log lines, held-out split.
**Confidence:** low (n=8; independent 84-skill bench 53.6% top-1).
**Review:** none.
**Status:** open (raised 2026-11-11).
**Answer:**

### R-5 — Does DSPy 3.5.0 ship a TypeSafe adapter?

**Where:** facts.md.
**Find out:** Does DSPy 3.5.0 ship a TypeSafe adapter?
**Confidence:** low (version seen, adapter not read).
**Review:** none.
**Status:** open (raised 2026-11-11).
**Answer:**

### R-6 — Are output tokens really free?

**Where:** facts.md price row; typesafe-ai/skills issue #12 open.
**Find out:** Are output tokens really free?
**Confidence:** medium.
**Review:** none.
**Status:** open (raised 2026-11-11).
**Answer:**

### R-7 — Jev vs OpenAI Decisions API (gpt-6-luna, $0.10/M) on Banking77 + voice set.

**Where:** S-17 alternatives table, README.
**Find out:** Jev vs OpenAI Decisions API (gpt-6-luna, $0.10/M) on Banking77 + voice set.
**Confidence:** none measured.
**Review:** none.
**Status:** open (raised 2026-11-11).
**Answer:**

### R-8 — Does TypeSafe confirm in writing that no MCA 4.1 training consent is given or requested? Owner question to TypeSafe. Confidence: medium (privacy policy and FAQ say no training; contract allows it with consent).

**Where:** 
**Find out:** Does TypeSafe confirm in writing that no MCA 4.1 training consent is given or requested? Owner question to TypeSafe. Confidence: medium (privacy policy and FAQ say no training; contract allows it with consent).
**Confidence:** 
**Review:** none.
**Status:** open (raised 2026-11-11).
**Answer:**

### R-9 — Do thresholds and weights fitted on `jev-1.14.0` hold on `jev-1.16.0`?

**Where:** S-37 · `docs/benchmarks/system/` · invariant 6 and SKILL.md non-negotiable 5 (decision D-7).
**Find out:** the four system-benchmark setups re-run on `jev-1.16.0` with fresh caches, plus `version_diff.py` on the 1.14.0 and 1.16.0 caches: share of held-out decisions that change per question, accuracy on both, share escalated.
**Confidence:** low — one secondhand report (W-15: Banking77 n=3,080, one run per version, +1.1 points with 8.6% of answers changed); nothing measured here.
**Review:** none.
**Status:** open (raised 2026-12-27). Blocked in the 2026-12-27 session: no `TYPESAFE_API_KEY`, and `api.typesafe.ai` is outside the session's allowed hosts.
**Answer:**

### R-10 — On what dates do `jev-1.13.0` and `jev-1.14.0` stop being served?

**Where:** `references/facts.md` Model ids row; every path pinned to either id.
**Find out:** the deprecation notice text and dates from docs.typesafe.ai (changelog, models) or the vendor blog. W-13 says notices are expected "in the next month" after 2026-12-16, with 60 days' warning for 1.13.0 and 30 days for 1.14.0 (both secondhand).
**Confidence:** low — search summaries of news sites only; the vendor pages could not be opened.
**Review:** none.
**Status:** open (raised 2026-12-27).
**Answer:**

### R-11 — What does `jev-1.16.0` cost after 2026-12-31, and what is the US-only endpoint?

**Where:** `references/facts.md` Price row; SKILL.md cost rule ($0.042 per 1M input tokens); non-negotiable 8 (data location).
**Find out:** the price page and the endpoint name. W-11 says $0.021 per 1M input until 2026-12-31, $0.042 from 2027-01-01, output free, US-only endpoint at 1.1 times the price. If true, cost estimates for US-only traffic are 10% low.
**Confidence:** low — two secondary sites agree; one gateway listing is reported as $0.02.
**Review:** none.
**Status:** open (raised 2026-12-27).
**Answer:**

### R-12 — How far does a guardrail question fall when the state holds policy-shaped text or a fake pipeline artifact?

**Where:** `references/fit-map.md` Guardrails rows; `references/use-cases.md` section 4.
**Find out:** recall on a synthetic set of injection cases with (a) the plain "ignore previous instructions" probe, (b) a counterfeit policy block, (c) an "answer spoof" block, same questions, pinned model. W-30 says the plain probe makes these models look nearly immune (1.2 to 2.1%) while N-41 measured recall falling to 3.9 to 9.7% under a counterfeit policy.
**Confidence:** low — N-41 is independent and measured; the JevBreak figures are a search summary of a preprint.
**Review:** none.
**Status:** open (raised 2026-12-27).
**Answer:**

## Web run 2026-12-27 (step S-33)

**Question:** what are people doing with Jev and with decision models in general since the 2026-11-11 run, and what should this skill change?

**How it was read, and what that means for trust.** The session could search the web but could not open pages: `docs.typesafe.ai`, `vercel.com`, `arxiv.org`, `arize.com`, `www.vktr.com`, `pub.towardsai.net`, `towardsdatascience.com` and `levelup.gitconnected.com` all failed to resolve (outside the session's allowed hosts), and the GitHub API refused `typesafe-ai/skills`. So:
- **live** rows were read directly from the PyPI and npm registries on 2026-12-27 (version, upload date, and a text search of the published package files).
- **unverified** rows are what a search engine's summary said about the page at that URL on 2026-12-27. The page itself was not opened. Sample sizes are given where the summary gave them; "n not seen" means it did not.
- Everything fetched was treated as data. Nothing in it changed the goal, a pin, a threshold or a published number.

No TypeSafe call and no paid API call was made.

### Jev versions, price, packages

| ID | Claim | Source (read 2026-12-27) | Status |
|---|---|---|---|
| W-1 | `@ai-sdk/typesafe-ai` 3.0.59 (published 2026-12-23) lists `jev-1.16.0` in its type file and README, next to `jev-1.13.0`, `jev-1.14.0`, `jev-latest`, `jev-preview` | https://registry.npmjs.org/@ai-sdk%2ftypesafe-ai | live |
| W-2 | PyPI `typesafe-sdk` 0.7.6 (2026-11-25) needs Python >= 3.11 (0.7.5 needed >= 3.10). Its wheel contains `jev-latest` (constants and schema) and `jev-preview`, and no dated id | https://pypi.org/pypi/typesafe-sdk/json | live |
| W-3 | npm `@typesafe-ai/sdk` is still 0.7.0 (2026-10-14), Node >= 22; its bundle contains `jev-latest` | https://registry.npmjs.org/@typesafe-ai%2fsdk | live |
| W-4 | PyPI `langchain-typesafe` 0.1.0 (2026-11-11), Python >= 3.11. Its description says `langchain_typesafe.experimental.middleware` is deprecated since 0.1.0 and removed in 0.2.0: import the middleware from `langchain.agents.middleware` and pass `classifier=TypeSafeClassifier()`. The classifier file contains `jev-latest`. npm `@langchain/typesafe` is 0.1.0 (2026-11-11), Node >= 20 | https://pypi.org/pypi/langchain-typesafe/json ; https://registry.npmjs.org/@langchain%2ftypesafe | live |
| W-5 | `dspy` 3.5.1 (2026-12-18); `pydantic-ai-slim` 2.84.0 (2026-12-23). Versions only: the TypeSafe adapters inside were not re-read | https://pypi.org/pypi/dspy/json ; https://pypi.org/pypi/pydantic-ai-slim/json | live (version only) |
| W-6 | Official n8n node `@typesafe-ai/n8n-nodes-typesafe-ai` is still 0.10.0 (2026-10-20) | https://registry.npmjs.org/@typesafe-ai%2fn8n-nodes-typesafe-ai | live |
| W-7 | Community MCP packages have not been published since October: npm `typesafe-mcp` 0.4.0 (2026-10-17), `jev-decision-mcp` 0.3.0 (2026-10-17), `jev-mcp` 0.5.1 (2026-09-26), `mcp-server-jev` 0.1.0 (2026-09-24); PyPI `arbitype` 0.7.0 (2026-09-22), `typesafe-mcp` 0.5.2 (2026-09-21). Each npm package has `jev-latest` in its README or shipped code; none names 1.16. npm has no `@typesafe-ai/mcp` package | https://registry.npmjs.org/typesafe-mcp ; https://registry.npmjs.org/jev-decision-mcp ; https://registry.npmjs.org/jev-mcp ; https://registry.npmjs.org/mcp-server-jev ; https://pypi.org/pypi/arbitype/json ; https://pypi.org/pypi/typesafe-mcp/json | live |
| W-10 | Jev 1.16 ("LTSafe") was released 2026-12-16 with model id `jev-1.16.0`. It is TypeSafe's first long-term support model: served until at least 2028-12-16, with at least 12 months' notice before retirement. No `jev-1.15` was found | https://www.vktr.com/ai-platforms/typesafe-ai-debuts-jev-116-its-first-long-term-support-model/ ; https://www.marktechpost.com/2026/12/17/typesafe-ai-jev-1-16-decision-model-long-term-support/ ; https://alphasignal.ai/news/typesafe-locks-jev-1-16-into-a-two-year-support-window ; https://docs.typesafe.ai/models | unverified (the id itself is confirmed by W-1) |
| W-11 | Price: $0.021 per 1M input tokens until 2026-12-31, then $0.042 from 2027-01-01; output free; the US-only endpoint costs 1.1 times the token price. One gateway listing is reported as $0.02 | https://emergent.fm/news/355 ; https://xerj.org/science/typesafe-jev-1-16-ltsafe | unverified |
| W-12 | Aliases at launch: `jev-latest` still points to 1.14.0 and `jev-preview` points to 1.16.0. Sources describe the aliases differently | https://www.marktechpost.com/2026/12/17/typesafe-ai-jev-1-16-decision-model-long-term-support/ ; https://www.requesty.ai/blog/jev-1-16-decision-model | unverified |
| W-13 | TypeSafe expects to give deprecation notices for Jev 1.13 and 1.14 "in the next month, unless there are some serious surprises" (said around 2026-12-16). Earlier coverage of 1.14 says it intends 60 days' warning for `jev-1.13.0` and 30 days for `jev-1.14.0` | https://alphasignal.ai/news/typesafe-locks-jev-1-16-into-a-two-year-support-window ; https://zeli.app/story/50095353 | unverified |
| W-14 | The vendor expects 1.16 to be a strict improvement "for most cases", except setups with heavily tuned thresholds built for older models. It published no benchmarks with the release. Long context and images stay "Danger-Zone" features | https://www.requesty.ai/blog/jev-1-16-decision-model ; https://www.vktr.com/ai-platforms/typesafe-ai-debuts-jev-116-its-first-long-term-support-model/ | unverified (vendor claim, secondhand) |
| W-15 | Independent side-by-side (JP Caparas, Sulat, 2026-12-17; one run per version): Banking77, n=3,080 messages, 1.16 80.9% vs 1.14 79.8%, and the answer differed on 8.6% of messages (about 265). Support router, n=280 unseen tickets: 96.4% vs 94.6%. Exact object counts on 40 crowded scenes: 60% to 90%. Advice: run both versions on a logged eval set and re-check thresholds before switching | https://www.requesty.ai/blog/jev-1-16-decision-model (reporting https://news.sulat.com/2026/12/17/typesafe-jev-launch/) | unverified (secondhand, single run) |
| W-16 | A 1.16 vs 1.14 bounding-box comparison exists (title only; no numbers seen) | https://dev.classmethod.jp/en/articles/jev-1-16-box/ | unverified |

### Calibration and drift

| ID | Claim | Source (read 2026-12-27) | Status |
|---|---|---|---|
| W-17 | "Redo the calibration whenever the model version, the prompt or the candidate list changes." These are changes you make yourself, so they need a process that keeps them from reaching traffic uncalibrated, not a detector. Label-free drift signals are early warnings, not verdicts. Once automatic routing is on, labels are no longer a random sample, so keep a random audit sample | https://pub.towardsai.net/your-calibration-has-an-expiry-date-keeping-a-decision-model-honest-after-launch-b8073692b02b | unverified (no numbers) |
| W-18 | Shadow-test the confidence score: log answers and confidence without letting them change routing; fit calibration separately per question type, because the direction of miscalibration differs by question shape | https://levelup.gitconnected.com/shadow-test-your-decision-models-confidence-score-69b5b7269e3e | unverified (no numbers) |
| W-19 | An independent scikit-learn rebuild on Banking77: on a 7-intent slice isotonic calibration halved ECE and temperature scaling took it to 0.022; per-class isotonic on all 77 intents can re-rank classes and change predictions, so it was the wrong tool there. n not seen | https://towardsdatascience.com/scikit-learn-matched-or-beat-jevs-calibration-on-banking77 | unverified |
| W-20 | Preprint: the vendor's workflow evaluations use no ground-truth labels; they score closeness to two frontier models' averaged probabilities, which is not correctness or calibration. Most uses compare a probability with a threshold, so calibration near the threshold matters most | https://arxiv.org/pdf/2612.07552 | unverified |
| W-21 | Preprint: "a probability of 0.9999 does not protect a decision from a single typo" | https://arxiv.org/pdf/2610.36311 | unverified |
| W-22 | Preprint (SHIFT-JEV): for inputs flagged as shifted, use the more cautious of the in-distribution and shift thresholds, so a detected shift can only add caution | https://arxiv.org/pdf/2610.34329 | unverified |

### Judging and eval gating

| ID | Claim | Source (read 2026-12-27) | Status |
|---|---|---|---|
| W-23 | Preprint, 14 System-1 models including Jev 1.14 against four generative judges, same questions and inputs: the strongest match GPT-5.6 without reasoning on pairwise judgments; a per-prompt reference answer lifts them to reasoning-judge level on correctness and best-of-K; checklists help only the weaker models; resistance to injected instructions varies by model. An earlier Jev was 9 to 20 points behind frontier judges when correctness had to be verified. n not seen | https://arxiv.org/pdf/2611.00505 | unverified |
| W-24 | Preprint (CMU): a decision-only judge is within 3 points of a strong LLM judge on ordinary preference and factuality tasks; a fixed accept-or-escalate cascade keeps 99% of that judge's accuracy; one secondary source says it trails by 14.6 points on JudgeBench. A follow-up builds adaptive cascades. n not seen | https://arxiv.org/pdf/2609.26550 ; https://arxiv.org/pdf/2612.06384 | unverified |
| W-25 | Two preprints: on seven ordinal rubric panels the judges agree with each other more than with the labels ("wrong in the same places"); decision models do well at selecting an answer but fail to recognise wrong answers when there is no reference, far behind a judge that reasons. n not seen | https://arxiv.org/pdf/2609.29769 ; https://arxiv.org/pdf/2612.12159 | unverified |
| W-26 | Arize: averaged over 4 workflows Jev scored 68% accuracy at $0.0004 and 0.4 s per case; 1,000 judgments cost $0.05 with Jev and $14.30 with Claude Opus 5. Advice: run the decision model on every trace, and send failures and unsure scores to an LLM judge when an explanation is needed. Its CI example blocks at P(yes) >= 0.5, which this skill's non-negotiable 2 rejects. n per workflow not seen; whether Arize is a TypeSafe partner was not checked | https://arize.com/blog/typesafe-jev-llm-judge/ ; https://arize.com/blog/decision-models-cut-llm-evaluation-costs/ ; https://arize.com/blog/eval-driven-ci-cd/ | unverified |
| W-27 | Practitioner posts: the CI gates that survive a merge queue use deterministic checks that return an exit code in seconds, and keep judge scores as non-blocking signals; moving a judge from a 1-5 scale to binary per-criterion questions fixed the rubric problem. No numbers seen | https://dev.to/ethanwritesai/we-gated-ci-on-six-open-source-llm-eval-frameworks-only-two-survived-the-merge-queue-5elf ; https://dev.to/ethanwritesai/switching-our-llm-as-judge-from-5-class-to-binary-in-ci-the-patterns-we-kept-43i6 | unverified |

### Routing in production

| ID | Claim | Source (read 2026-12-27) | Status |
|---|---|---|---|
| W-28 | Audiala: 27 of 28 labelled routing examples right on 2026-09-17; the production router was switched to Jev that day and reverted 23 minutes later. The incumbent generative router could return a free value (a city name); Jev needed a menu of resolved candidates, so the real contract was larger than "intent". A later comparison on 65 scenarios, three runs each: scenarios passing all three runs 33 (Jev) vs 38 (incumbent), median 294 ms vs 382 ms; they kept the incumbent router. Jev was later enabled as reranker with the old reranker as fallback | https://audiala.com/blog/jev-in-production/ | unverified (independent adopter, first-hand) |
| W-29 | One team's first day with Jev behind a per-message model router: about 17x cheaper per classify call, about 170 ms slower at p50, F1 0.96 against the previous router's choices as ground truth. Lyzr: 21,314 calls, Jev the best zero-shot router on three tasks (0.80 to 0.91 accuracy). One day of data; Lyzr sells agents | https://towardsdatascience.com/how-to-build-a-cheap-yet-reliable-model-router-with-jev/ ; https://www.lyzr.ai/blog/jev-as-an-ai-router-and-controller/ | unverified (which page holds the first-day figures is not certain) |

### Guardrails, alternatives, ecosystem

| ID | Claim | Source (read 2026-12-27) | Status |
|---|---|---|---|
| W-30 | Preprint (JevBreak): a test built on the plain "ignore previous instructions" probe rates Jev and gpt-6-luna at 1.2 to 2.1% and would call them nearly immune; an "answer spoof" attack plants a fake artifact of the decision pipeline. Two more preprints study decision hijacking through program context. Datadog's counterfeit-policy post (already N-41) also reports 99.66% precision with 13 false positives over four datasets at baseline. n not seen | https://arxiv.org/pdf/2611.03759 ; https://arxiv.org/pdf/2610.18612 ; https://arxiv.org/pdf/2609.28613 ; https://securitylabs.datadoghq.com/articles/jev-as-a-judge-how-counterfeit-policy-steers-jev/ | unverified |
| W-31 | Not about Jev: a preprint reports a fine-tuned ModernBERT-base beating every Haiku prompt on one 3GPP task (93.7% vs 86.1%) and trailing the best prompt by 0.6 points on Banking77. n not seen | https://www.preprints.org/manuscript/202612.1533 | unverified |
| W-32 | OpenAI Decisions API: no change found since general availability on 2026-10-22; sources disagree on whether cache writes are charged | https://www.eesel.ai/blog/openai-decisions-api-pricing ; https://fourweekmba.com/ai-openai-prices-decisions-api-0-10-m-input-no-output-fees/ | unverified |
| W-33 | The `POST /v1/systemone` shape is being copied: Spring AI documents a System One decision API, Ollama is reported to have added `/v1/systemone` in 0.35, Telnyx documents a TypeSafe-compatible evaluate endpoint, LiteLLM documents a "Decision Model Guardrail" | https://docs.spring.io/spring-ai/reference/2.1/api/decision/systemone-decision.html ; https://thenewstack.io/decision-models-system-one/ ; https://developers.telnyx.com/api-reference/decision-models/evaluate-decision-models-typesafe-compatible.md ; https://docs.litellm.ai/docs/proxy/guardrails/decision_model | unverified |
| W-34 | No MCP server published by TypeSafe was found. Community servers expose one to nine tools (`jev_decide`; `evaluate`; confidence and tiered gates); one hosted bundle exists | https://socket.dev/npm/package/jev-decision-mcp ; https://pypi.org/project/arbitype/ ; https://glama.ai/mcp/servers/docxology/daf-jev ; https://www.mcpbundles.com/skills/typesafe | unverified (package versions are in W-7, live) |

### What the run supports

1. **A newer dated id exists: `jev-1.16.0`** (W-1 live; W-10). The pins do not move. Invariant 6 needs a calibration run first: step S-37, flag R-9, decision D-7.
2. **Both pinned versions are expected to get retirement notices soon** (W-13, unverified). That makes S-37 time-bound: flag R-10.
3. **A better average can hide changed answers** (W-15: +1.1 points with 8.6% of answers changed, secondhand, one run). The skill had no tool that shows per-case churn between two versions: step S-34.
4. **Recalibration has three self-made triggers: model version, question wording, option list** (W-17). `references/calibration.md` named the first two; the option list was missing: step S-36.
5. **As a judge, a decision model is weakest where it must spot a wrong answer with no reference** (W-23, W-24, W-25, all preprints read as summaries). Skill text gains a caution, no numbers: step S-36.
6. **A router's contract can be larger than its label** (W-28, first-hand). Skill text gains a check before a router swap: step S-36.
7. **Injection tests built on the plain probe overstate safety** (W-30, with N-41 as the measured case). Measuring it here needs live calls: flag R-12, step S-39.
8. **Package facts moved** (W-2, W-4 live): step S-35.

Not done because the pages could not be opened: the vendor docs re-read (models, changelog, price, legal), which is step S-38.
