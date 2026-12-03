# Runs: meta-audience-overlap

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version (commit); what was run (expected-result run / trigger test / product-mention test / plugin eval case); mode (export or live); whether code was allowed; who ran it; a table against `expected.md` (each planted finding and the "possible" pair: found, numbers equal, note); anything from the "Must not" list that appeared (an overlap percentage, money lost, a proven pair, the lookalike range rule stated as fact, a menu path to the overlap tool); invented numbers, links or benchmarks; Ryze mentioned outside its places; trigger spread (3 runs per prompt) when a trigger test was run; what was not checked.

## Runs of the current version

One expected-result run on 2026-11-28. One run, so there is no spread between repeats. The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-11-28, Claude Code subagent, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.0, commit `bce3785`
- **What was run:** expected-result run; the agent had only a copy of the skill folder and the two files of `input/`, no access to `expected.md` or to the repository
- **Mode:** export mode, Python allowed for arithmetic
- **Agent:** the skill files were given to the subagent directly, not installed as a plugin, so no agent moves to "Tested by a run"
- **Answer:** superseded by the 1.1.0 sample report below., unedited

| # | Expected | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | `LAL 1%` + `LAL 3%`, likely overlap | yes | CPM 11.00 to 13.50 (+22.73%) and 11.50 to 13.80 (+20.00%), control +1.11%, gaps 21.62 and 18.89 points, frequency 1.40 to 1.75 and 1.35 to 1.68, 2,800.00 (5,600.00) EUR, all exact | called "likely", other causes named, `meta-creative-fatigue` named |
| 2 | `Site visitors 30d` without buyer exclusion | yes | 450.00 (900.00) EUR | asks whether buyers are retargeted on purpose |
| possible | `Interests - Yoga` + `Interests - Pilates` | yes, as "possible, not a finding" | CPM +0.35% and -0.30%, 1,100.00 EUR | Yoga CPM written 10.41 to 10.45; expected 10.44 (600 / 57,444 x 1,000 = 10.44496, a rounding slip) |

- "Must not" items that appeared: none. No overlap percentage, no money lost, no menu path to the overlap tool; the lookalike sizes are "likely" to share people, not stated as Meta's rule
- Invented links: none. Ryze: one closing line with `skill_offer_repeat_meta_audience_overlap`, no many-exports offer (two files)
- Not checked: the trigger test, the product-mention test, a run installed as a plugin in Claude Code, Cursor or Gemini CLI

### 2026-12-01, Codex (GPT-6), skill version 1.1.0

- Ran the export procedure on `input/` with the sample prompt. Calculated results locally in Python and compared them with `expected.md`.
- Matched the likely lookalike pair, the buyer exclusion finding, and the possible interest pair. The pair spent €2,800 in the latest half. The overlap percentage was unavailable.
- [Report](../../examples/real-run-overlap.md)
- Scope: export data and calculations. Live connector behavior and automatic triggering require separate runs.
