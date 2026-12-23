# Harness run on 0.10.0: rehearsal-14

Date: 2026-12-18. Version: 0.10.0. Source commit: `595ca5c`. Harness 0.2.0. These files are records. Do not edit them.

## How the runs were made

- A harness run is a third path, beside the skill in a host and the pasted prompt. It does not show that the other two paths give the same answer.
- The harness gave the model the files of the skill folder, in a fixed order, and a short protocol text. It ran `check_form.py` on the form of the case, and gave the model the checked form only, never a seller's text. It ran `check.py` on the answer, and sent the errors once if there were any (SKILL.md step 9).
- **Vendor and model.** `anthropic`, requested `claude-sonnet-5-5`, returned `claude-sonnet-5-5`. Sampling values, as sent: `{}`.
- **Build of the skill:** manifest hash `7d4e02014331ddd483b2b19703360dd86813250ee12c28758f121bbacf912f67`. Protocol hash `c3e432ddca16896bae72a1935b990cc253d21d86188f190969d18ec8618f25fc`.
- **Limits.** The models are not clean-room checks of the skill in a host. There is one run for each case and repetition. A model's answer is not a record. Every expected value that `compare_case.py` used is a draft unless `expected.json` says `confirmed`.
- `stamp.json` marks which values the harness observed and which it took from the vendor's response.

## Results

Calls: 13. Tokens (as reported by the vendor): 512736. Case runs with an answer: 6. Pass rate of the first answer: 6 of 6. Pass rate after the one correction round: 6 of 6.

| Case | Type | Rep | Turns | First answer | After correction | Compare | Failure |
|---|---|---|---|---|---|---|---|
| twitch-winter-drops-2026-12 | offer | 1 | 2 | pass | pass | 2 difference(s) |  |
| twitch-winter-drops-2026-12 | offer | 2 | 2 | pass | pass | 2 difference(s) |  |
| twitch-winter-drops-2026-12 | offer | 3 | 2 | pass | pass | 2 difference(s) |  |
| twitch-winter-drops-publisher-view | offer | 1 | 2 | pass | pass | 0 difference(s) |  |
| twitch-winter-drops-publisher-view | offer | 2 | 2 | pass | pass | 0 difference(s) |  |
| twitch-winter-drops-publisher-view | offer | 3 | 2 | pass | pass | 0 difference(s) |  |

## Findings of the first-message checks

None.
