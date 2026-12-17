# Harness run on 0.10.0: rehearsal-7

Date: 2026-12-17. Version: 0.10.0. Source commit: `9e23f9f`. Harness 0.2.0. These files are records. Do not edit them.

## How the runs were made

- A harness run is a third path, beside the skill in a host and the pasted prompt. It does not show that the other two paths give the same answer.
- The harness gave the model the files of the skill folder, in a fixed order, and a short protocol text. It ran `check_form.py` on the form of the case, and gave the model the checked form only, never a seller's text. It ran `check.py` on the answer, and sent the errors once if there were any (SKILL.md step 9).
- **Vendor and model.** `anthropic`, requested `claude-sonnet-5-5`, returned `claude-sonnet-5-5`. Sampling values, as sent: `{}`.
- **Build of the skill:** manifest hash `0c9d5096ebed3d24b32021cc47223a1f2aff4d128894171aacca255c0b696242`. Protocol hash `c3e432ddca16896bae72a1935b990cc253d21d86188f190969d18ec8618f25fc`.
- **Limits.** The models are not clean-room checks of the skill in a host. There is one run for each case and repetition. A model's answer is not a record. Every expected value that `compare_case.py` used is a draft unless `expected.json` says `confirmed`.
- `stamp.json` marks which values the harness observed and which it took from the vendor's response.

**The run stopped at a limit:** `token_budget`. the next call could take the run above 800000 tokens

## Results

Calls: 19. Tokens (as reported by the vendor): 751435. Case runs with an answer: 13. Pass rate of the first answer: 11 of 13. Pass rate after the one correction round: 13 of 13.

| Case | Type | Rep | Turns | First answer | After correction | Compare | Failure |
|---|---|---|---|---|---|---|---|
| 04-branded-world | offer | 1 | 1 | pass | pass | 0 difference(s) |  |
| 04-branded-world | offer | 2 | 1 | pass | pass | 0 difference(s) |  |
| 04-branded-world | offer | 3 | 1 | pass | pass | 0 difference(s) |  |
| 12-in-world-impression-independent-counter | proposed_line | 1 | 1 | pass | pass | 0 difference(s) |  |
| 12-in-world-impression-independent-counter | proposed_line | 2 | 1 | pass | pass | 0 difference(s) |  |
| 12-in-world-impression-independent-counter | proposed_line | 3 | 1 | pass | pass | 0 difference(s) |  |
| 22-branded-quest | proposed_line | 1 | 1 | pass | pass | 0 difference(s) |  |
| 22-branded-quest | proposed_line | 2 | 1 | pass | pass | 0 difference(s) |  |
| 22-branded-quest | proposed_line | 3 | 1 | pass | pass | 0 difference(s) |  |
| overwolf-2026-11 | offer | 1 | 3 | fail | pass | 0 difference(s) |  |
| overwolf-2026-11 | offer | 2 | 1 | none | none | no expected.json | stopped: token_budget |
| publisher-branded-reward | offer | 1 | 2 | fail | pass | 0 difference(s) |  |
| publisher-branded-reward | offer | 2 | 2 | pass | pass | 0 difference(s) |  |
| publisher-branded-reward | offer | 3 | 1 | pass | pass | 0 difference(s) |  |

## Findings of the first-message checks

None.
