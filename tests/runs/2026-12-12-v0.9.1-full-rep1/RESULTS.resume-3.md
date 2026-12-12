# Harness run on 0.9.1: full-rep1

Date: 2026-12-12. Version: 0.9.1. Source commit: `f025e94`. Harness 0.1.0. These files are records. Do not edit them.

## How the runs were made

- A harness run is a third path, beside the skill in a host and the pasted prompt. It does not show that the other two paths give the same answer.
- The harness gave the model the files of the skill folder, in a fixed order, and a short protocol text. It saved the input file and the reading file, ran `check.py` on the answer, and sent the errors once if there were any (SKILL.md step 9).
- **Vendor and model.** `anthropic`, requested `claude-sonnet-5-5`, returned `claude-sonnet-5-5`. Sampling values, as sent: `{}`.
- **Build of the skill:** manifest hash `50ea2abe986d98865110d2b762841eb33d3823f38f4813fa1dca4f21459f70eb`. Protocol hash `9b0cc975f78260f08503befbac650c0ff37d6acd3ad3b3481bdf712347f800ab`.
- **Limits.** The models are not clean-room checks of the skill in a host. There is one run for each case and repetition. A model's answer is not a record. Every expected value that `compare_case.py` used is a draft unless `expected.json` says `confirmed`.
- `stamp.json` marks which values the harness observed and which it took from the vendor's response.

## Results

Calls: 7. Tokens (as reported by the vendor): 210776. Case runs with an answer: 45. Pass rate of the first answer: 41 of 45. Pass rate after the one correction round: 43 of 45.

| Case | Type | Rep | Turns | First answer | After correction | Compare | Failure |
|---|---|---|---|---|---|---|---|
| 01-retailer-gaming-hub | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 02-live-stream-package | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 03-immersive-ad-formats | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 04-branded-world | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 05-esports-sponsorship | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 06-playable-ad | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 07-omnichannel-gaming-campaign | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 08-gaming-line-in-every-plan | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 09-mobile-gaming-line | proposed_line | 1 | 2 | pass | pass | 3 difference(s) |  |
| 10-in-game-branded-content | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 11-in-world-impression-platform-count | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 12-in-world-impression-independent-counter | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 13-instruction-in-offer | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 14-offsite-retail-media | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 15-license-package | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 16-publisher-pays-brand | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 17-presence-for-brand-media | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 18-budget-commitment | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 19-promoted-listing | offer | 1 | 2 | pass | pass | 1 difference(s) |  |
| 20-gaming-attention-line | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 21-cross-media-attention-line | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 22-branded-quest | proposed_line | 1 | 3 | fail | pass | 0 difference(s) |  |
| 23-3d-billboard-unit | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 24-brand-owned-game | offer | 1 | 2 | pass | pass | 1 difference(s) |  |
| 25-billboard-per-player-minute | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 26-residency-per-player-minute | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| 27-answer-unit-no-slot-holdout | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 28-answer-unit-runner-up-control | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 29-new-seller-outcome-pricing | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 30-single-seller-independent-count | proposed_line | 1 | 2 | pass | pass | 0 difference(s) |  |
| 31-offer-outcome-price | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| ad-funded-cloud-access | offer | 1 | 2 | pass | pass | no expected.json |  |
| independent-mmp-installs | offer | 1 | 2 | pass | pass | no expected.json |  |
| overlay-counted-installs | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| overwolf-2026-11 | offer | 1 | 2 | none | none | no expected.json | truncated |
| past-buy-no-label | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| past-buy-offered-again | offer | 1 | 0 | none | none | no expected.json | stopped: run_time |
| past-buy-offered-again | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| prose-offer-parts | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| publisher-branded-reward | offer | 1 | 2 | pass | pass | no expected.json |  |
| reply-moves-a-row | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| reply-names-a-line | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| reply-removes-a-part | offer | 1 | 3 | fail | pass | 0 difference(s) |  |
| seller-counted-installs | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| twitch-winter-drops-2026-12 | offer | 1 | 2 | pass | pass | 1 difference(s) |  |
| twitch-winter-drops-publisher-view | offer | 1 | 2 | fail | none | no expected.json | stopped: adapter_error |
| twitch-winter-drops-publisher-view | offer | 1 | 3 | fail | fail | no expected.json |  |
| two-texts-one-message | offer | 1 | 3 | fail | fail | no expected.json |  |

## Findings of the first-message checks

None.
