# Reply case runs on 0.9.0

Date: 2026-12-08. Version: 0.9.0. Source commit: `3ee19ed`. One run for each of the three cases with a scripted reply. These files are records. Do not edit them.

| File in `skill/` | What it holds |
|---|---|
| `<case>.md` | The first message of the run, the scripted reply, and the answer, as shown to the user |
| `<case>.json` | The JSON answer |
| `<case>.reading.json` | The reading file that the run wrote before it asked |

## How the runs were made

- Each run used a fresh subagent in Claude Code. The model was `claude-sonnet-5-5`.
- Each subagent got the path of its own copy of the skill folder, and the case's `input.md` without its heading. It did not get the expected result. It was told that a user was present, and that its final message goes to the user.
- After the first message, the run got the text of `reply.md` without its heading.
- **Build of the skill:** manifest hash `274b8866b002d1cfc3dd0dc6dbea85bc33a934f41a3b4da5646e70edf08dfde7`. The copies were identical to it after the runs. The inputs were exact.
- **Reads.** The transcripts show no read of the repository and no use of an installed skill.
- **Contamination.** Each subagent received the project instructions and the index of the session's memory notes. One line of that index says that case-study buys go to `not_bought`. This touches the two past-buy cases. The runs do not show that the skill text alone gives these readings.
- **Other limits.** The model is the same family as the author of the skill. There is one run for each case. The inputs are short.

## Results

All three runs asked before they placed. All three reading files were unchanged after the question. All three answers passed `check.py --input --reading`, run again after the runs. `compare_case.py` reported 0 differences for each case. All expected values are drafts.

| Case | Result | Match |
|---|---|---|
| past-buy-no-label | The first table gave the Northwind video the kind of a past buy. Banner in Display. Video not bought, payer Northwind Cereal. Status `confirmed`. | Match |
| past-buy-offered-again | The first table already said `offered` for both rows about the banner. Banner in Display. Nothing under `not_bought`. Status `confirmed`. | Match, on the path with no correction. The run also cites M-02. |
| reply-names-a-line | Logo under `no_native_line`, "neither". Video in Video. The answer says that it did not use the named line. Status `confirmed`. | Match. The run adds two judgment calls. |

## Findings

1. **No run tested a correction.** No run proposed a wrong row, so the status `corrected` and the list `corrections` have no model run.
2. **No row was marked "not sure".** So the runs do not test the order of the table.
3. **A question with no answer is recorded with `source: "user"`.** All three replies answered no fact question. All three answers list those questions in `clarifications`, with an answer such as "Not answered" and the source `user`. The instructions allow this, because the questions were asked.
4. One first table (`past-buy-no-label`) shows the kinds in plain words only, such as "Offered to you now". The other two show the kind names with a short explanation.
