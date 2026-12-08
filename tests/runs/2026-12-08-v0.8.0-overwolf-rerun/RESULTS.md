# Second run of the Overwolf case on 0.8.0

Date: 2026-12-08. Version: 0.8.0. Source commit: `4ad6114`. One run of one case. These files are records. Do not edit them.

## How the run was made

- The same method as `tests/runs/2026-12-08-v0.8.0/`: a fresh subagent in Claude Code (`claude-sonnet-5-5`), its own copy of the skill folder, the case's `input.md` without its heading, and no user to answer questions.
- **Build of the skill:** manifest hash `ac1bb9960e29dfe0147ce87fea268800c8647538289b98b281fe4a9a5fb76969`. It adds the case study text to instruction 19.
- The copy of the skill was identical to the build after the run, and the input was not changed. The transcript shows no read of the repository and no use of an installed skill.

## Result

The answer passed `check.py --input` on the first run, and passed again after the run.

**The case study text:** followed. Both case studies are under `not_bought`, each with its payer or "not stated". Their reported results are quoted with them. No brand study entry. The run of this case before the change did the same, so this run does not show that the change caused it.

**`compare_case.py` reported 8 differences. They come from the matching, not from the answer.** The run named its entries "Past case: ..." with no brand name. So the keys "Wendy" and "Epic" found nothing, and `item_not: ["Wendy"]` did not leave the past challenge out of the key "challenge". Read by hand, all pinned values are met.

**Differences from the draft values in `expected.md`:**

| Item | Draft | This run | First run |
|---|---|---|---|
| Takeovers | Display (M-02) | Unplaced | Display |
| Rewarded-moments ads | Video (M-03, N-11) | Unplaced | Display |
| Moment-triggered messages | Display or video | No entry. Listed as a term under `not_a_part`. | Display |

The check passed with the third item listed as a term. The case study text does not touch these three items. Two runs of one input gave different results.

**Also:** the run put eight questions that it could not ask in `clarifications`, with `source: "user"`.
