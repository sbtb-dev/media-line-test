# Reply case runs on 0.9.0, outside the project

Date: 2026-12-08. Version: 0.9.0. Source commit: `c32338a`. One run for each of the four cases with a scripted reply. These files are records. Do not edit them.

| File in `skill/` | What it holds |
|---|---|
| `<case>.md` | The first message of the run, the scripted reply, and the answer, as shown to the user |
| `<case>.json` | The JSON answer |
| `<case>.reading.json` | The reading file that the run wrote before it asked |

## How the runs were made

- Each run was a separate Claude Code process (2.1.339) in print mode, with `--safe-mode` and `--strict-mcp-config`. The model was `claude-sonnet-5-5`. The reply was sent by resuming the same session.
- Each process started in its own new folder outside the repository, with its own copy of the skill. It got the path of that folder and the case's `input.md` without its heading. It did not get the expected result.
- **Build of the skill:** manifest hash `dd636e461407b67cd6d8f4ac9faf6b00b631c39bf12ec8760a25f6cc926f34cc`. The copies were identical to it after the runs. The inputs were exact.
- **Contamination.** The transcripts hold no text of the project instructions or the memory notes. The tool still attaches the details of the signed-in account.
- **Reads.** No read of the repository. One run (`reply-moves-a-row`) read a copy of its own long command output that the tool saved outside its folder.
- **Tools.** The processes had Read, Write, Edit, and a short list of shell commands. In each first turn, one shell command that saved the two files was blocked. Each run then saved them in another way, before it asked.
- **Limits.** The model is the same family as the author of the skill. There is one run for each case. The inputs are short.

## Results

All four runs asked before they placed. All four reading files were unchanged after the question. All four answers passed `check.py --input --reading`, run again after the runs. `compare_case.py` reported 0 differences for each case. All expected values are drafts.

| Case | Result | Match |
|---|---|---|
| past-buy-no-label | Banner in Display. Northwind video not bought. Status `confirmed`. No `clarifications`. | Match |
| past-buy-offered-again | Banner in Display. Status `confirmed`. One row marked "not sure", shown first. | Match, on the path with no correction |
| reply-names-a-line | Logo under `no_native_line`, "neither". Video in Video. The answer says that it did not use the named line. | Match |
| reply-moves-a-row | Banner in Display. Video not bought, payer a sister brand. Status `corrected`, from `offered` to `other_payer`. The conflict is under `to_confirm`, and the answer says that it used the correction. | Match |

## Findings

1. **Questions with no answer** are in `to_confirm` only, in all four runs.
2. **The correction path** has one run, and it matches.
3. **The removed-part rule has no model run.** No case changes a part to text that is not a part.
4. In `past-buy-offered-again`, the run asked whether the offer is a banner again. The scripted reply states that it is, and the run recorded that sentence as the answer.
5. `reply-names-a-line` has no judgment call. The earlier run of the same case had two. `expected.md` pins neither.
