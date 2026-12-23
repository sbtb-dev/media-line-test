# Harness run on 0.10.0: rehearsal-6

Date: 2026-12-17. Version: 0.10.0. Source commit: `f89b8d2`. Harness 0.2.0. These files are records. Do not edit them.

## How the runs were made

- A harness run is a third path, beside the skill in a host and the pasted prompt. It does not show that the other two paths give the same answer.
- The harness gave the model the files of the skill folder, in a fixed order, and a short protocol text. It ran `check_form.py` on the form of the case, and gave the model the checked form only, never a seller's text. It ran `check.py` on the answer, and sent the errors once if there were any (SKILL.md step 9).
- **Vendor and model.** `anthropic`, requested `claude-sonnet-5-5`, returned `claude-sonnet-5-5`. Sampling values, as sent: `{}`.
- **Build of the skill:** manifest hash `0fa399fba911339f136a3c5ac8730e33922d96b65fa5de6d86f64cd4016e5caa`. Protocol hash `c3e432ddca16896bae72a1935b990cc253d21d86188f190969d18ec8618f25fc`.
- **Limits.** The models are not clean-room checks of the skill in a host. There is one run for each case and repetition. A model's answer is not a record. Every expected value that `compare_case.py` used is a draft unless `expected.json` says `confirmed`.
- `stamp.json` marks which values the harness observed and which it took from the vendor's response.

## Results

Calls: 17. Tokens (as reported by the vendor): 650269. Case runs with an answer: 15. Pass rate of the first answer: 15 of 15. Pass rate after the one correction round: 15 of 15.

| Case | Type | Rep | Turns | First answer | After correction | Compare | Failure |
|---|---|---|---|---|---|---|---|
| 10-in-game-branded-content | proposed_line | 1 | 1 | pass | pass | 0 difference(s) |  |
| 10-in-game-branded-content | proposed_line | 2 | 1 | pass | pass | 0 difference(s) |  |
| 10-in-game-branded-content | proposed_line | 3 | 1 | pass | pass | 0 difference(s) |  |
| 11-in-world-impression-platform-count | proposed_line | 1 | 1 | pass | pass | 0 difference(s) |  |
| 11-in-world-impression-platform-count | proposed_line | 2 | 1 | pass | pass | 0 difference(s) |  |
| 11-in-world-impression-platform-count | proposed_line | 3 | 1 | pass | pass | 0 difference(s) |  |
| 21-cross-media-attention-line | proposed_line | 1 | 1 | pass | pass | 0 difference(s) |  |
| 21-cross-media-attention-line | proposed_line | 2 | 1 | pass | pass | 0 difference(s) |  |
| 21-cross-media-attention-line | proposed_line | 3 | 1 | pass | pass | 0 difference(s) |  |
| 22-branded-quest | proposed_line | 1 | 1 | pass | pass | 0 difference(s) |  |
| 22-branded-quest | proposed_line | 2 | 2 | pass | pass | 0 difference(s) |  |
| 22-branded-quest | proposed_line | 3 | 1 | pass | pass | 0 difference(s) |  |
| 27-answer-unit-no-slot-holdout | proposed_line | 1 | 1 | pass | pass | 0 difference(s) |  |
| 27-answer-unit-no-slot-holdout | proposed_line | 2 | 1 | pass | pass | 0 difference(s) |  |
| 27-answer-unit-no-slot-holdout | proposed_line | 3 | 1 | pass | pass | 0 difference(s) |  |

## Findings of the first-message checks

None.
