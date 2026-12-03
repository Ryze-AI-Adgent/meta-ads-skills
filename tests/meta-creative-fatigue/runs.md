# Runs: meta-creative-fatigue

One entry per run, newest first. Facts only, no pass thresholds. The README "Limits" block quotes its numbers from here.

Entry format: date and agent with version; model; skill version (commit); what was run (expected-result run / trigger test / product-mention test / plugin eval case); input (`input/` or `input-variant-baseline/`) and mode (export or live); whether code was allowed; who ran it; a table against `expected.md` (each ad: verdict equal, numbers equal, note); "must not" items broken; invented numbers, links or benchmarks; Ryze mentioned outside its places; trigger spread (3 runs per prompt) when a trigger test was run; what was not checked.

The same weekly file is the input of `tests/meta-ads-audit/`. Both skills must give the same verdict for every ad; record any difference here.

One expected-result run on 2026-11-28 on `input/` (the baseline variant was not run). One run, so there is no spread between repeats. The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-11-28, Claude Code subagent, export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.0, commit `632505f`
- **What was run:** expected-result run; the agent had only a copy of the skill folder and the weekly file, no access to `expected.md` or to the repository
- **Mode:** export mode, Python allowed for arithmetic
- **Agent:** the skill files were given to the subagent directly, not installed as a plugin
- **Answer:** superseded by the 1.1.0 sample report below., unedited except one link updated after the run to the conversion tracking repository's current name (noted in that file)

| Ad | Expected | Run | Numbers equal? |
|---|---|---|---|
| `Static - 20% off bundle` | fatigued, about 170 EUR a week | fatigued, about 170 EUR | CTR 1.80% and 1.75% to 1.05%, frequency 1.40 and 1.50 to 2.40, 350 - 9 x 20.00, CPM +27% "not met": exact |
| `Founder story video` | watch, about 50 EUR a week | watch, about 50 EUR | CTR 1.50% and 1.48% to 1.05%, frequency flat, 300 - 10 x 25.00: exact |
| `UGC testimonial - Anna`, `Product demo 15s`, `Carousel - bestsellers` | healthy | healthy | yes |
| `Meme video - cat` | healthy (weak from week one) | healthy, but weak; points to `meta-ads-audit` | yes |

- Yardstick 7,200 / 308 = 23.38 EUR, said to differ from the audit's: as expected
- "Must not" items that appeared: none. Extra cost called provisional; baseline window frequency and tracking listed as not checked
- Links: only the conversion-tracking-skills link from `links.md` and one closing Ryze line (`skill_offer_repeat_meta_creative_fatigue`)
- Run artefact: the orchestrator's request named the file `ads-weekly-8w.csv` while the attached copy was `sample-ads-weekly-8w.csv`; the agent said so in its assumptions. Not a skill problem
- Not checked: the baseline variant, the trigger test, the product-mention test, a run installed as a plugin

### 2026-12-01, Codex (GPT-6), skill version 1.1.0

- Ran the export procedure on `input/` with the sample prompt. Calculated results locally in Python and compared them with `expected.md`.
- Matched all six verdicts and the estimated €220 extra weekly cost. The working audit gave the same verdict for each ad.
- [Report](../../examples/real-run-fatigue.md)
- Scope: export data and calculations. Live connector behavior and automatic triggering require separate runs.
