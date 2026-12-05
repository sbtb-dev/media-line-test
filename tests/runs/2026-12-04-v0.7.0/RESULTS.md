# Case runs on 0.7.0

Date: 2026-12-04. Version: 0.7.0. Source commit: `b0433c9`. One run per case. These files are records. Do not edit them.

| Folder | What it holds |
|---|---|
| `skill/` | One run of each Twitch case on the skill: the answer as shown to the user (`.md`) and the JSON answer (`.json`) |

## How the runs were made

- Each run used a fresh subagent in Claude Code. It got only the text of one case's `input.md`. It did not get the expected result, the repository, or the change prompt.
- The subagent got the path of a copy of the skill folder. It was told to read only files inside it and the input file, and to follow `SKILL.md`. It was told that the user was not available to answer questions, and to follow the skill's rule for that case.
- **Build of the skill:** manifest hash (SHA-256 of the sorted list of file hashes) `a4c88605099d202e8200abf90866e067faadc1aeec3b976bb71b60c1252c4eed`. This is the build in the repository at commit `b0433c9`. The tested copy is identical to it.
- **Limits.** The subagents are the same model family as the author of the skill. This is not a cross-model check. There is one run per case, so the runs do not show how much results vary. No fact round was answered, so the runs do not test how the skill uses the user's answers. A model's answer is not a record.
- Matching used the rule in `tests/README.md`, and `scripts/compare_case.py` where the case has `expected.json`. Every expected value of both cases is a draft.

## Results

Both answers passed `scripts/check.py` on the first run. The check was run again on both files after the runs, and both passed.

| Case | Expected (draft) | Result | Match |
|---|---|---|---|
| twitch-winter-drops-2026-12 (buyer T-Mobile) | Sponsorship by parts (M-09, judgment call). Its parts unplaced (S-6.6). Campaigns, subscriptions, and unbranded rewards not bought (S-6.7). `no_native_line` empty. | Sponsorship by parts (M-09, N-12, S-6.1), with a judgment call. Campaigns, subscriptions, and rewards not bought (S-6.7). `no_native_line` empty. No separate unplaced item for the parts of the sponsorship. They are under `to_confirm`. | `compare_case.py`: 0 differences. By the reader: match, except the missing unplaced item for the parts (S-6.6). |
| twitch-winter-drops-publisher-view (buyer a game publisher) | T-Mobile sponsorship not bought, payer T-Mobile. The publisher's campaign unplaced (S-6.6) or outside the test (S-6.5). The reward is the publisher's own item. `to_confirm` asks whether the publisher pays Twitch or any creator. | T-Mobile title not bought, payer "not stated". The publisher's campaign unplaced, cites S-6.1 and N-12. S-6.6 and S-6.5 only in its judgment call. In-game items are the publisher's own items. Badges and emotes not bought. `to_confirm` asks the question. | Partial: the payer of the T-Mobile title differs, and the campaign cites differ. |

`compare_case.py` output for twitch-winter-drops-2026-12:

```
sponsorship    found; line match
subscription   found; line match
campaign       found; line match; cites present
0 item(s) with a difference. 4 expected value(s) still draft.
```

## Findings

1. **Payer of the T-Mobile title (publisher view).** The post says "presented by T-Mobile." It does not say that T-Mobile pays. The run wrote "not stated." The draft expected value is "T-Mobile." The owner decides which value is right.
2. **The parts of the sponsorship (T-Mobile view).** The run did not list them as a separate unplaced item (S-6.6). It asked for them under `to_confirm`. The result does not change, but the draft expects the item.
3. **Questions that could not be asked.** Both runs recorded these questions in `clarifications` with `source: "user"` and the answer "not stated". The hand-written `answer_example.json` of the T-Mobile case leaves `clarifications` empty in the same situation. Instructions 16 and 18 do not say which is right. The check accepts only `source: "user"`, so an answer cannot show that a question was not asked.
