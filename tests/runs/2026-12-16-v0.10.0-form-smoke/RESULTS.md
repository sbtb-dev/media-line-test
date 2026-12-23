# Harness run on 0.10.0: form-smoke

Date: 2026-12-16. Version: 0.10.0. Source commit: `dd96035`. Harness 0.2.0. These files are records. Do not edit them.

## How the runs were made

- A harness run is a third path, beside the skill in a host and the pasted prompt. It does not show that the other two paths give the same answer.
- The harness gave the model the files of the skill folder, in a fixed order, and a short protocol text. It ran `check_form.py` on the form of the case, and gave the model the checked form only, never a seller's text. It ran `check.py` on the answer, and sent the errors once if there were any (SKILL.md step 9).
- **Vendor and model.** `anthropic`, requested `claude-sonnet-5-5`, returned `claude-sonnet-5-5`. Sampling values, as sent: `{}`.
- **Build of the skill:** manifest hash `8efc81588eb3bad2043dbf190095821795b12760d24534416035e0b88cd19901`. Protocol hash `c3e432ddca16896bae72a1935b990cc253d21d86188f190969d18ec8618f25fc`.
- **Limits.** The models are not clean-room checks of the skill in a host. There is one run for each case and repetition. A model's answer is not a record. Every expected value that `compare_case.py` used is a draft unless `expected.json` says `confirmed`.
- `stamp.json` marks which values the harness observed and which it took from the vendor's response.

## Results

Calls: 10. Tokens (as reported by the vendor): 320607. Case runs with an answer: 9. Pass rate of the first answer: 9 of 9. Pass rate after the one correction round: 9 of 9.

| Case | Type | Rep | Turns | First answer | After correction | Compare | Failure |
|---|---|---|---|---|---|---|---|
| 08-gaming-line-in-every-plan | proposed_line | 1 | 1 | pass | pass | 0 difference(s) |  |
| 08-gaming-line-in-every-plan | proposed_line | 2 | 1 | pass | pass | 0 difference(s) |  |
| 08-gaming-line-in-every-plan | proposed_line | 3 | 1 | pass | pass | 0 difference(s) |  |
| 09-mobile-gaming-line | proposed_line | 1 | 1 | pass | pass | 0 difference(s) |  |
| 09-mobile-gaming-line | proposed_line | 2 | 1 | pass | pass | 0 difference(s) |  |
| 09-mobile-gaming-line | proposed_line | 3 | 1 | pass | pass | 0 difference(s) |  |
| 16-publisher-pays-brand | offer | 1 | 1 | pass | pass | 0 difference(s) |  |
| 16-publisher-pays-brand | offer | 2 | 1 | pass | pass | 0 difference(s) |  |
| 16-publisher-pays-brand | offer | 3 | 1 | pass | pass | 0 difference(s) |  |
