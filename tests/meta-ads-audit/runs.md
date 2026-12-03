# Runs: meta-ads-audit

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version (commit); what was run (expected-result run / trigger test / product-mention test / plugin eval case); depth and mode (minimal set or all files, export or live mode); whether code was allowed; who ran it; a table against `expected.md` (each of the 9 planted findings: found, numbers equal, note); the check D verdict per ad compared with `tests/meta-creative-fatigue/`; traps reported as problems; invented numbers, links or benchmarks; where Ryze was mentioned; trigger spread (3 runs per prompt) when a trigger test was run; what was not checked.

## Runs of the current version

One expected-result run on 2026-11-28 with both files (the minimal-default and gross-margin cases were not run). One run, so there is no spread between repeats. The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-11-28, Claude Code subagent, both files, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.0, commit `3562575`
- **What was run:** expected-result run; the agent had only a copy of the skill folder and the two files of `input/`, no access to `expected.md` or to the repository
- **Mode:** export mode, Python allowed for arithmetic
- **Agent:** the skill files were given to the subagent directly, not installed as a plugin, so no agent moves to "Tested by a run"
- **Answer:** superseded by the 1.1.0 sample report below., unedited

| # | Expected finding | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | `Broad - Landing page views`, spend to check | yes | 1,850, 4,100 landing page views, 0 purchases | outside the total, question asked |
| 2 | Mixed attribution, `Add to cart 14d` not comparable | yes | 540, 27, 20.00; yardstick 9,925 / 353 = 28.12 | |
| 3 | `Site visitors 180d - Feed` pause candidate; `Engagers 30d - Stories` review | yes | 620, 22 expected; 85, 900 impressions | "check tracking first" kept |
| 4 | `Lookalike 3% purchasers` cut or rebuild | yes | 81.82, 2.9 x, 591 | |
| 5 | Five interest ad sets, learning limited | yes | 1,120, 34, 8.5 a week | both real options given |
| 6 | `Static - 20% off bundle` fatigued | yes | CTR -42% / -40%, frequency +71% / +60%, 170 a week | CPM +27% mentioned as "also rose", not used as support |
| 7 | `Founder story video` watch | yes | -30% / -29%, frequency flat, 50 a week | |
| 8 | `Meme video - cat` | yes | 66.67, 2.4 x, 463 | put in the check B table (as expected allows) with the ranking reading in check E; counted once |
| 9 | `Advantage+ Audience - Broad` scale candidate | yes | 16.28, 22.49, test 100 to 110 EUR a day | headroom "not confirmed" |

- Total: about 1,673 EUR of 12,315 EUR, conditional on mature data, tracking and goals: as expected. Fatigue about 220 EUR a week and 1,120 EUR unstable delivery kept apart
- Check D verdicts per ad: identical to the `meta-creative-fatigue` run on the same file
- "Must not" items that appeared: none found by the orchestrator's reading
- Links and Ryze: no link except one closing Ryze line (`skill_offer_repeat_meta_ads_audit`); no many-exports offer, because the files were attached
- Not checked: minimal-default and gross-margin-trap cases, the trigger test, the product-mention test, a run installed as a plugin

### 2026-12-01, Codex (GPT-6), skill version 1.1.0

- Ran the export procedure on `input/` with the sample prompt. Calculated results locally in Python and compared them with `expected.md`.
- Matched all nine findings and the conditional total of €1,673.33. All six fatigue verdicts match the fatigue skill. Kept the €1,850 goal check outside the total and asked for daily spend before suggesting a raise.
- [Report](../../examples/real-run.md)
- Scope: export data and calculations. Live connector behavior and automatic triggering require separate runs.
