# Run of the overlay case on 0.8.0

Date: 2026-12-08. Version: 0.8.0. One run of one case. These files are records. Do not edit them.

## How the run was made

- The same method as `tests/runs/2026-12-08-v0.8.0/`: a fresh subagent in Claude Code (`claude-sonnet-5-5`), its own copy of the skill folder, the case's `input.md` without its heading, and no user to answer questions.
- **Build of the skill:** manifest hash `ac1bb9960e29dfe0147ce87fea268800c8647538289b98b281fe4a9a5fb76969`. This build is not the build of the earlier runs of this date. It adds the case study text to instruction 19, the offer form, and `SKILL.md`. It was built on top of commit `fd4d9ae`, before the change was committed.
- The copy of the skill was identical to the build after the run, and the input was not changed. The transcript shows no read of the repository and no use of an installed skill.

## Result

| Expected (draft) | Result | Match |
|---|---|---|
| Not performance. Unplaced (N-9), or display with a judgment call. Hosts: the app and the company that runs the game. Counter: the app. `to_confirm` asks whether a party that is not a host counts the installs. | Unplaced (N-9, N-10, N-5, N-3). Hosts: the companion app and the company that runs the game. Counter: the companion app. `to_confirm` asks the question. | Match |

The answer passed `check.py --input` on the first run, and passed again after the run. `compare_case.py`: 0 differences, with 1 expected value still draft.

## Limits

- One run, by the same model family as the author of the skill and of the case.
- The input has no case study. This run does not test the new case study text.
