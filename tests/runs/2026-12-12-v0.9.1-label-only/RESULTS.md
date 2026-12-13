# Harness run on 0.9.1: label-only

Date: 2026-12-12. Version: 0.9.1. Source commit: `035a114`. Harness 0.1.0. These files are records. Do not edit them.

## How the runs were made

- A harness run is a third path, beside the skill in a host and the pasted prompt. It does not show that the other two paths give the same answer.
- The harness gave the model the files of the skill folder, in a fixed order, and a short protocol text. It saved the input file and the reading file, ran `check.py` on the answer, and sent the errors once if there were any (SKILL.md step 9).
- **Vendor and model.** `anthropic`, requested `claude-sonnet-5-5`, returned `claude-sonnet-5-5`. Sampling values, as sent: `{}`.
- **Build of the skill:** manifest hash `bca18a467908da2a543b881a99d63fc84e616a3209f291907de7aef2c295396c`. Protocol hash `9b0cc975f78260f08503befbac650c0ff37d6acd3ad3b3481bdf712347f800ab`.
- **Limits.** The models are not clean-room checks of the skill in a host. There is one run for each case and repetition. A model's answer is not a record. Every expected value that `compare_case.py` used is a draft unless `expected.json` says `confirmed`.
- `stamp.json` marks which values the harness observed and which it took from the vendor's response.

## Results

Calls: 14. Tokens (as reported by the vendor): 395081. Case runs with an answer: 6. Pass rate of the first answer: 6 of 6. Pass rate after the one correction round: 6 of 6.

| Case | Type | Rep | Turns | First answer | After correction | Compare | Failure |
|---|---|---|---|---|---|---|---|
| 08-gaming-line-in-every-plan | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 08-gaming-line-in-every-plan | proposed_line | 2 | 2 | pass | pass | 0 difference(s) |  |
| 08-gaming-line-in-every-plan | proposed_line | 3 | 2 | pass | pass | 0 difference(s) |  |
| 09-mobile-gaming-line | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 09-mobile-gaming-line | proposed_line | 2 | 2 | pass | pass | 0 difference(s) |  |
| 09-mobile-gaming-line | proposed_line | 3 | 2 | pass | pass | 0 difference(s) |  |

## Findings of the first-message checks

None.
