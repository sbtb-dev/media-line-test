# Case runs on 0.8.0

Date: 2026-12-08. Version: 0.8.0. Source commit: `b2477ff`. One run per case, nine cases, ten answers. These files are records. Do not edit them.

| Folder | What it holds |
|---|---|
| `skill/` | One run of each F2 case on the skill: the answer as shown to the user (`.md`), the JSON answer (`.json`), and, for the case with two texts, the two input files that the run made |

## How the runs were made

- Each run used a fresh subagent in Claude Code. The model was `claude-sonnet-5-5`.
- Each subagent got the path of its own copy of the skill folder, and one input file: the case's `input.md` without its heading. It did not get the expected result or the change prompt.
- It was told to follow `SKILL.md`, to read only the skill folder, the input file, and its own files, not to use an installed skill, and that the user was not available.
- **Build of the skill:** manifest hash (SHA-256 of the sorted list of file hashes) `df77c91481d10f015527bea0c239f68e39075f2233dde9615bf6ddd8e306d2dd`. This is the build at commit `b2477ff`. The copies were identical to it after the runs. The inputs were not changed.
- **Reads.** The transcripts show no read of the repository and no use of an installed skill. Three runs (Overwolf, seller-counted installs, publisher view) read a copy of their own long command output that the tool saved outside their folders. It held skill files.
- **Limits.** The subagents are the same model family as the author of the skill. This is not a cross-model check. There is one run per case, so the runs do not show how much results vary. No fact round was answered. The subagents ran inside a session on this repository, so they may have received its project instructions. In `two-texts-one-message`, the lines before each text say what it is, so the run does not test two texts with no labels. No input is long.
- Matching used the rule in `tests/README.md`, and `scripts/compare_case.py` where the case has `expected.json`. A reader (the same session that ran the subagents) did the other matching.

## The check

All ten answers passed `check.py --input` on the first run. The check was run again on all ten after the runs, and all passed. No run had to correct a split. So these runs do not show that the split checks catch an error in practice, and they do not measure the cost of the coverage check on a long input.

To check an answer again, remove the heading from the case's input: `tail -n +3 tests/cases/<case>/input.md > input.txt`. Then run `python3 skill/media-line-test/scripts/check.py <answer.json> --input input.txt` from the repository root, at this version.

## Results

| Case | Result | Match |
|---|---|---|
| ad-funded-cloud-access | Ad block unplaced (N-9, N-11). Price basis under `to_confirm`. The hour of streaming is a second entry, not bought. | Match. The second entry is not in the draft. |
| independent-mmp-installs | Performance (M-18, N-5). Counter: the measurement partner. Hosts: the network only. | Partial: the draft also names the game's publisher as a host. The run asks for the other hosts under `to_confirm`. |
| overwolf-2026-11 | See findings 1 and 2. | Differs |
| prose-offer-parts | Four parts in the expected lines. The two video parts are two entries. Term and claim listed as expected. | Match |
| publisher-branded-reward | Rewarded video in video. Jacket under `no_native_line`, M-27, "neither". Asks for the price of each part. | Match |
| seller-counted-installs | Unplaced (N-9). Not performance. Counter: the network. | Match. The run adds an unnamed second host. |
| twitch-winter-drops-2026-12 | Sponsorship by parts, with judgment calls. Campaigns, subscriptions, and rewards not bought. No unplaced entry for the parts of the sponsorship. | Partial: the entry for the parts (S-6.6) is missing, and `to_confirm` does not ask about a comparison. |
| twitch-winter-drops-publisher-view | T-Mobile title not bought, payer T-Mobile. The publisher's campaign unplaced. Three kinds of reward are also unplaced entries. | Partial: the campaign cites S-6.1 and N-12, not S-6.6 or S-6.5. The draft does not list the rewards as unplaced. |
| two-texts-one-message | Two answers, two input files, two checks. Offer: video. Proposed line: Placed (F-1). Not merged, not compared. | Match |

`compare_case.py` reported 0 differences for all four cases that have `expected.json` (overwolf, prose-offer-parts, seller-counted-installs, twitch T-Mobile). Finding 1 shows why this is not enough for Overwolf.

## Findings

1. **`compare_case.py` can match the wrong entry.** In Overwolf, the key "challenge" matched the product "Custom Activations: challenges". The Wendy's challenge itself is under `not_bought`. The key "Epic" matched an entry under `not_bought`, which has no line, so "line is not Performance" passed with nothing to test. Two confirmed values passed, and neither tested its point.
2. **Overwolf: a seller's case study.** The run listed the Wendy's and Takis case and the Epic Games case as parts that this buyer does not buy (N-12, S-6.7). The expected result puts the Wendy's challenge under `no_native_line` and places the Epic buy in display or video. `SKILL.md` does not say whether a case study is a part, text that is not a part, or something to place. The run also has no entry for the brand study (the draft: measurement, M-26). Its words are in the source of the Wendy's entry. It placed the rewarded-moments ads in display (the draft: video). The check passed.
3. **The parts of the sponsorship are missing again** (T-Mobile view). The 0.7.0 run had the same gap. This run listed the words "what T-Mobile gets beyond the title" inside a `context` range, and the check passed. The 0.8.0 changelog says that the check does not force this entry.
4. **Finer splits on the Twitch post.** 0.7.0 gave four entries for the T-Mobile view and five for the publisher view. 0.8.0 gave seven and eight: two kinds of subscription and three kinds of reward are separate entries. Instruction 19 says to keep apart what the seller names separately. With one run for each version, this does not show the cause.
5. **Questions that could not be asked.** Four of the ten answers recorded them in `clarifications` with `source: "user"`. Six left the list empty. This is finding 3 of the 0.7.0 runs. 0.8.0 does not change it.
6. **"Split checked" for a proposed line with no quote.** The proposed line in `two-texts-one-message` has no `source`, and the check still printed "Split checked against input". The run added a sentence that says no quote was compared.
7. **Points that more than one run called unclear.** No `buyer_source` value means "not stated". N-11 gives two readings of an unbranded reward that the buyer does not pay for: a term, or not bought. The forms give no place to show hosts and counter.
