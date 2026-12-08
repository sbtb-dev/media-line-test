# Reply case runs on 0.9.0, after the limit on questions

Date: 2026-12-08. Version: 0.9.0. Source commit: `4fa7dfb`. One run for each of the five cases with a scripted reply. These files are records. Do not edit them.

The files in `skill/` have the same layout as in `tests/runs/2026-12-08-v0.9.0-clean/`.

## How the runs were made

- The same method as `tests/runs/2026-12-08-v0.9.0-clean/`: a separate Claude Code process (2.1.339) in print mode with `--safe-mode` and `--strict-mcp-config`, in its own new folder outside the repository, with `claude-sonnet-5-5`.
- **Build of the skill:** manifest hash `69f86173b570a05605176ed31552c7777e26617370b4d6666f8a917cca0fa5c8`. The copies were identical to it after the runs. The inputs were exact.
- **Contamination.** The transcripts hold no text of the project instructions or the memory notes. The tool still attaches the details of the signed-in account.
- **Reads.** No read of the repository. Each run read copies of its own long command output that the tool saved outside its folder.
- **Tools.** As before, one shell command that saved the files was blocked in each first turn. Each run saved them in another way, before it asked.
- **Limits.** The model is the same family as the author of the skill. There is one run for each case. Only one input is longer than five sentences.

## Results

All five runs asked before they placed. All reading files were unchanged after the question. All answers passed `check.py --input --reading`, run again after the runs. `compare_case.py` reported 0 differences for each case. All expected values are drafts.

| Case | Questions about facts | Status | Match |
|---|---|---|---|
| past-buy-no-label | 2 | `confirmed` | Match. Reported counts of the past buy: `yes`. |
| past-buy-offered-again | 2 | `confirmed` | Match, on the path with no correction |
| reply-names-a-line | 3 | `confirmed` | Match |
| reply-moves-a-row | 3 | `corrected` | Match |
| reply-removes-a-part | 2 | `corrected` | Match. Reported counts: `yes`. The removed words are under `to_confirm`. |

## Findings

1. **The limit held** in all five runs, and no question repeated a row of a table. No script checks this.
2. **Unanswered questions** are not listed a second time. Each answer says that they got no answer and points to "what to confirm".
3. **The removed-part rule** has one run (`reply-removes-a-part`), and it matches.
4. `reply-removes-a-part` has no judgment call for the fuel reward. The owner's run of the same input, on the build before this change, had one. That run is not recorded here.
