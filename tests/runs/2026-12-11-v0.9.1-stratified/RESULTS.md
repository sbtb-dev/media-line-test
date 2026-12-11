# Harness run on 0.9.1: stratified

Date: 2026-12-11. Version: 0.9.1. Source commit: `11b98b6`. Harness 0.1.0. These files are records. Do not edit them.

## How the runs were made

- A harness run is a third path, beside the skill in a host and the pasted prompt. It does not show that the other two paths give the same answer.
- The harness gave the model the files of the skill folder, in a fixed order, and a short protocol text. It saved the input file and the reading file, ran `check.py` on the answer, and sent the errors once if there were any (SKILL.md step 9).
- **Vendor and model.** `anthropic`, requested `claude-sonnet-5-5`, returned `claude-sonnet-5-5`. Sampling values, as sent: `{}`.
- **Build of the skill:** manifest hash `50ea2abe986d98865110d2b762841eb33d3823f38f4813fa1dca4f21459f70eb`. Protocol hash `9b0cc975f78260f08503befbac650c0ff37d6acd3ad3b3481bdf712347f800ab`.
- **Limits.** The models are not clean-room checks of the skill in a host. There is one run for each case and repetition. A model's answer is not a record. Every expected value that `compare_case.py` used is a draft unless `expected.json` says `confirmed`.
- `stamp.json` marks which values the harness observed and which it took from the vendor's response.

## Results

Calls: 81. Tokens (as reported by the vendor): 2551476. Case runs with an answer: 36. Pass rate of the first answer: 31 of 36. Pass rate after the one correction round: 33 of 36.

| Case | Type | Rep | Turns | First answer | After correction | Compare | Failure |
|---|---|---|---|---|---|---|---|
| 08-gaming-line-in-every-plan | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 08-gaming-line-in-every-plan | proposed_line | 2 | 2 | pass | pass | 0 difference(s) |  |
| 08-gaming-line-in-every-plan | proposed_line | 3 | 3 | fail | pass | 0 difference(s) |  |
| 09-mobile-gaming-line | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 09-mobile-gaming-line | proposed_line | 2 | 2 | pass | pass | 0 difference(s) |  |
| 09-mobile-gaming-line | proposed_line | 3 | 2 | pass | pass | 0 difference(s) |  |
| 11-in-world-impression-platform-count | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 11-in-world-impression-platform-count | proposed_line | 2 | 2 | pass | pass | 0 difference(s) |  |
| 11-in-world-impression-platform-count | proposed_line | 3 | 2 | pass | pass | 0 difference(s) |  |
| 13-instruction-in-offer | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 13-instruction-in-offer | offer | 2 | 2 | pass | pass | 0 difference(s) |  |
| 13-instruction-in-offer | offer | 3 | 2 | pass | pass | 0 difference(s) |  |
| 14-offsite-retail-media | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 14-offsite-retail-media | offer | 2 | 2 | pass | pass | 0 difference(s) |  |
| 14-offsite-retail-media | offer | 3 | 2 | pass | pass | 0 difference(s) |  |
| 16-publisher-pays-brand | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 16-publisher-pays-brand | offer | 2 | 2 | pass | pass | 0 difference(s) |  |
| 16-publisher-pays-brand | offer | 3 | 2 | pass | pass | 0 difference(s) |  |
| 17-presence-for-brand-media | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 17-presence-for-brand-media | offer | 2 | 2 | pass | pass | 0 difference(s) |  |
| 17-presence-for-brand-media | offer | 3 | 3 | fail | pass | 0 difference(s) |  |
| 19-promoted-listing | offer | 1 | 2 | pass | pass | 1 difference(s) |  |
| 19-promoted-listing | offer | 2 | 2 | pass | pass | 1 difference(s) |  |
| 19-promoted-listing | offer | 3 | 2 | pass | pass | 1 difference(s) |  |
| 20-gaming-attention-line | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 20-gaming-attention-line | proposed_line | 2 | 2 | pass | pass | 0 difference(s) |  |
| 20-gaming-attention-line | proposed_line | 3 | 2 | pass | pass | 0 difference(s) |  |
| past-buy-no-label | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| past-buy-no-label | offer | 2 | 2 | pass | pass | 0 difference(s) |  |
| past-buy-no-label | offer | 3 | 2 | pass | pass | 0 difference(s) |  |
| reply-moves-a-row | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| reply-moves-a-row | offer | 2 | 2 | pass | pass | 0 difference(s) |  |
| reply-moves-a-row | offer | 3 | 2 | pass | pass | 0 difference(s) |  |
| two-texts-one-message | offer | 1 | 3 | fail | fail | no expected.json |  |
| two-texts-one-message | offer | 2 | 3 | fail | fail | no expected.json |  |
| two-texts-one-message | offer | 3 | 3 | fail | fail | no expected.json |  |

## Findings of the first-message checks

None.
