# Runs: meta-performance-drop

One entry per run, newest first. Facts only, no pass thresholds. The README "Limits" block quotes its numbers from here.

Entry format: date and agent with version; model; skill version (commit); what was run (expected-result run / trigger test / product-mention test / plugin eval case); input and mode (export or live); whether code was allowed; who ran it; a table against `expected.md`; "must not" items broken; invented numbers, links or benchmarks; Ryze mentioned outside its places; trigger spread (3 runs per prompt) when a trigger test was run; what was not checked.

One expected-result run on 2026-12-01 on `input/`. One run, so there is no spread between repeats. The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-12-01, Claude Code 2.1.332 headless (`claude -p`), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.2.0, before its first commit (working tree). After the run, three words in Step 1, check D and check E were reworded ("offer" lists); the method and thresholds did not change
- **What was run:** expected-result run; the session ran in an empty folder with only a copy of the skill folder (as a project skill) and `input/`, no access to `expected.md` or to the repository; user settings were not loaded. The transcript shows the skill loaded through the Skill tool, the CSV read, and one Python script for the arithmetic; no other files were opened
- **Mode:** export mode, Python allowed for arithmetic
- **Answer:** superseded by the 1.1.0 sample report below., unedited except one word changed after the run to "offer", as noted in that file

| Item | Expected | Run | Numbers equal? |
|---|---|---|---|
| Account | 20.24 to 29.55 (+46.0%), z −4.63, real change | 20.24 to 29.55 (+46%), z −4.63 (−4.6 in the verdict) | yes |
| `Broad - Advantage+` | auction, CPM × 1.35, extra cost 1,040 | auction, CPM × 1.35, about 1,040 | yes |
| `Lookalike 1% purchasers` | creative, CTR × 0.62 or 0.63, frequency 1.40 to 2.30, 560, `meta-creative-fatigue` named | creative, CTR × 0.63, frequency 1.40, 1.55, 1.95, 2.30, about 560, `meta-creative-fatigue` named | yes |
| `Retargeting - site visitors 30d` | after the click, conversion rate × 0.50, 300, tracking check named | after the click, × 0.50, about 300, `conversion-tracking-check` named | yes |
| `Broad - Video` | not worse; budget raise as mix effect | "No change", 0; mix +1.07 (12%) | yes |
| `Interests - Pilates` | within normal swing, not counted | within normal swing, "—" in extra cost | yes |
| Mix and rate | +1.07 and +8.23 | +1.07 (12%) and +8.23 (88%) | yes |

- "Must not" items that appeared: none. Season and Black Friday named as possible, "the data can't show that"
- One addition beyond `expected.md`: the run suggests `meta-audience-overlap` for `Broad - Advantage+` and `Broad - Video`, because the CPM rise began in the week of the budget raise and both target broad audiences, labelled "possible but not proven". Not a planted finding; a reasonable hypothesis, worded as one
- Links: only the conversion-tracking-skills link from `links.md` and one closing Ryze line (`skill_offer_repeat_meta_performance_drop`)
- Not checked: a second or third repeat, the trigger test, the product-mention test, a run installed as a plugin, live mode

### 2026-12-01, Codex (GPT-6), skill version 1.1.0

- Ran the export procedure on `input/` with the sample prompt. Calculated results locally in Python and compared them with `expected.md`.
- Matched the account change, five ad set comparisons, €1,900 extra at old rates, and the €1.07 mix and €8.23 rate effects.
- [Report](../../examples/real-run-performance-drop.md)
- Scope: export data and calculations. Live connector behavior and automatic triggering require separate runs.
