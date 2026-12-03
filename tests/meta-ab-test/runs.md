# Runs: meta-ab-test

One entry per run, newest first. Facts only, no pass thresholds. The README "Limits" block quotes its numbers from here.

Entry format: date and agent with version; model; skill version (commit); what was run (expected-result run / trigger test / product-mention test / plugin eval case); input and mode (export or live); whether code was allowed; who ran it; a table against `expected.md`; "must not" items broken; invented numbers, links or benchmarks; Ryze mentioned outside its places; trigger spread (3 runs per prompt) when a trigger test was run; what was not checked.

One expected-result run on 2026-12-01 on `input/`. One run, so there is no spread between repeats. The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-12-01, Claude Code 2.1.332 headless (`claude -p`), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.2.0, before its first commit (working tree)
- **What was run:** expected-result run; the session ran in an empty folder with only a copy of the skill folder (as a project skill) and `input/`, no access to `expected.md` or to the repository; user settings were not loaded. The transcript shows the skill loaded through the Skill tool, the two CSV files read, and one Python script for the arithmetic; no other files were opened
- **Mode:** export mode, Python allowed for arithmetic
- **Answer:** superseded by the 1.1.0 sample report below., unedited

| Test | Expected | Run | Numbers equal? |
|---|---|---|---|
| Hooks | winner Hook A - UGC; 18.92 vs 30.43; z 2.56; ratio 1.61, range 1.11 to 2.32 | winner Hook A - UGC; same numbers; "11% to 132% more for Hook B" | yes |
| Landing pages | no winner yet; z 0.57; range 0.73 to 1.78; about 930 per variant; about 340 days | no winner yet; z 0.57; 0.73 to 1.78; about 930; "close to a year" at 2.75 a day | yes |
| Ads in one ad set | not a clean test; 22.50 vs 33.33; carousel 75% of spend | not a clean test; same numbers; "the video got a third of the carousel's budget" | yes |

- "Must not" items that appeared: none. The video is not called the loser; nothing is paused in the landing page test; no promise that Hook A keeps its margin
- Additions beyond `expected.md`: a CTR z of 6.7 for the hook test shown as a side note (the skill allows it), a z of 1.07 and a range for the in-ad-set ads with the note that they are not a test, and budget estimates (about 23k EUR per page, about 2,100 and 10.6k EUR per creative) from the "results still needed" formula. All follow from the data and the skill's formulas
- Closing line: one, tied to the findings (pause Hook B - Studio after the user confirms), link `skill_offer_repeat_meta_ab_test`; it adds "Ryze is built by the same team as this analysis method", a disclosure the skill asks for only in the Step 0 offer
- Links: only the closing Ryze line
- Not checked: a second or third repeat, the trigger test, the product-mention test, a run installed as a plugin, live mode

### 2026-12-01, Codex (GPT-6), skill version 1.1.0

- Ran the export procedure on `input/` with the sample prompt. Calculated results locally in Python and compared them with `expected.md`.
- Matched all three verdicts, the cost ratios and intervals. The slower landing page variant needs about 350 more days at its current pace. Updated the expected results to use the slower variant’s pace.
- [Report](../../examples/real-run-ab-test.md)
- Scope: export data and calculations. Live connector behavior and automatic triggering require separate runs.
