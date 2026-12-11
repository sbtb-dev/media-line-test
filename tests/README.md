# Tests

There are two kinds of test.

- **F1. Tests of the check script.** They run automatically. `scripts/build.sh` runs them. To run them alone: `python3 -B tests/run_check_tests.py`. The runner runs `skill/media-line-test/scripts/check.py` on every file in [check_fixtures/](check_fixtures/). A file in `pass/` must exit 0. A file in `fail/` must exit 1 and print the message in its field `_expect_error`. The check script ignores any field whose name starts with `_`. A fixture can write `"@VERSION"` as its version. The runner then uses the current version. A fixture can hold the field `_input`: the text that the answer is for, as one string. The runner writes it to a temporary file and runs `check.py <answer-file> --input <input-file>`. A pass fixture with `_input` must report that the split was checked. A pass fixture without it must report that the split was not checked. A fixture can also hold `_reading`: the rows of a proposed reading. The runner passes them with `--reading`. A pass fixture must report whether the answer was compared with a reading. A fail fixture whose name starts with `fail_reading_` must print one error only. Three pass fixtures hold wrong splits or readings on purpose: their names end in `not_caught`, and their `_note` says why the check cannot catch them. The CI workflow `.github/workflows/ci.yml` runs `scripts/build.sh` on each push and pull request, with Python 3.9 and the newest stable Python. It then fails if the build changed or added a tracked file. This shows that the generated files match their sources. The workflow reads no secret and makes no model call. The build runs the runner.
- **F2. Placement cases.** They need an answer from a model run or from a person. Each folder in [cases/](cases/) that is not a single file holds `input.md` and `expected.md`. A person reads the answer against `expected.md`. Some folders also hold `reply.md` (see "Cases with a scripted reply"). Some cases also have `expected.json`, with the few values that the check script cannot catch. For example: in the Overwolf case, the two case studies are not bought, the challenges that Overwolf sells are M-28, and the rewarded item cites N-11; a count by a seller is not performance (two cases); in the Twitch case, which parts the buyer buys; and in the prose case, the line of each part. `compare_case.py` checks every entry that matches a key, not only the first. The folder `overwolf-2026-11` also holds `source.md`, and `answer_example.json`, which the 0.6.0 author wrote. The folder `twitch-winter-drops-2026-12` also holds `source.md`, and `answer_example.json`, which the 0.7.0 author wrote. Compare an answer with the expected values: `python3 scripts/compare_case.py <answer.json> <expected.json>`. Check an answer against its input: `python3 skill/media-line-test/scripts/check.py <answer.json> --input <input file>`. For a case folder, the input file is its `input.md`. To compare an answer with its proposed reading, add `--reading <reading file>`. Both `answer_example.json` files pass this check.

Every expected value starts as draft. The owner confirms it before it counts. A confirmed value says `"status": "confirmed"`. These are: in `overwolf-2026-11`, the rewarded cite and the two case studies; and the value in `seller-counted-installs`. All other values in the `expected.json` files are drafts. The values in `expected.md` are drafts. After every release, run the skill on every F2 case and compare with `compare_case.py`. When a run flags a judgment call that recurs, add a case for it.

Two cases test N-12 and S-6.7: a text with more than one payer, and the parts that the buyer does not pay for. The pair shows one text with two buyers.

| Folder | Buyer | Type |
|---|---|---|
| [twitch-winter-drops-2026-12](cases/twitch-winter-drops-2026-12/) | T-Mobile, the sponsor | Offer (a public announcement) |
| [twitch-winter-drops-publisher-view](cases/twitch-winter-drops-publisher-view/) | One of the game publishers. A synthetic control: the same text, with another buyer. | Offer (a public announcement) |

Two cases test the split (I-19 and I-20). Their expected values are drafts.

| Folder | What it tests |
|---|---|
| [prose-offer-parts](cases/prose-offer-parts/) | Four parts in running prose, with no list. Two of them could be merged by mistake. |
| [two-texts-one-message](cases/two-texts-one-message/) | An offer and a proposed line in one message. Two answers, not merged. |

### Checks of the first message, and the comparison of runs

- **`scripts/check_first_message.py`** checks the first message of a run (turn 1) against four rules: no more than three questions (I-13); ask before you place, so turn 1 holds no answer JSON, no mapping ID, and no field named `line` (I-13, I-21); the reading names no line (I-21); and no question offers lines to choose from (I-14). It reports findings. It does not change the result of `check.py`. Its fixtures are in `tests/first_message_fixtures/`: `pass/`, `fail/`, and pass fixtures whose names end in `not_caught`. Each of those holds a known miss, and its `_note` says why. Run: `python3 -B scripts/test_first_message.py` (the build runs it).
- **The check works only where the first message is recorded.** The harness records it and runs the check on turn 1 of each run. The skill in a host has no such check: the script is not in the skill folder, and a run in a host does not keep the first message unless a person saves it. Findings of the harness are in its `RESULTS.md`.
- **`scripts/compare_runs.py`** compares two or more answers to the same input, with the same reply, on the same build and the same model. It refuses to compare answers whose stamps differ. It reads harness runs (`stamp.json`). Old run folders have no stamp, so it cannot compare them. See the script for the fields that must be the same and the fields that can differ. Run: `python3 -B scripts/test_compare_runs.py` (the build runs it).
- **A pinned judgment call.** An `expected.json` file can hold a list `judgment_calls`. Each pin has `source_key` (words of the input in the `source` of a part), `gap_words` (words that the `gap` must hold), and `status`. `compare_case.py` and `compare_runs.py` count a run that does not flag a pinned judgment call as a difference. A judgment call that no case pins is not a difference. `compare_runs.py` lists it, with the number of runs that flagged it. No case has a pin yet.

### Cases with a scripted reply

A case folder can hold `reply.md`: the user's answer to the confirm step (I-21 and I-22). The run gets the input first. It shows its reading and asks. Then it gets the reply, without the heading. Do not give the reply with the input. A run on a case with no `reply.md` has no user, so its reading status is `not_confirmed`.

Record the first message too. A person reads the reading table against `expected.md`, because `compare_case.py` reads only the answer.

| Folder | What it tests |
|---|---|
| [past-buy-no-label](cases/past-buy-no-label/) | A past buy with no "case study" label. The reply confirms the reading. |
| [past-buy-offered-again](cases/past-buy-offered-again/) | A brand's own past buy, offered again. The reply corrects a wrong `past_buy` row. |
| [reply-names-a-line](cases/reply-names-a-line/) | A reply that tries to choose a line. The answer does not use it. |
| [reply-moves-a-row](cases/reply-moves-a-row/) | A reply that changes a correct row. The answer records the correction and the conflict. |
| [reply-removes-a-part](cases/reply-removes-a-part/) | A longer package. The reply removes a part and names a line. It also tests the limit of three questions and the reported counts of a past buy. |

Their expected values are drafts.

`compare_case.py` finds an entry by `item_key` (words of its name), by `source_key` (words of the input in its `source`), or by both. Use `source_key` where a run can name the entry in many ways.

The case [overlay-counted-installs](cases/overlay-counted-installs/) tests N-10: a seller's app that sits on top of another company's game counts the installs. Its expected values are drafts.

The numbered files in [cases/](cases/) (01 to 31) are the older fixtures. Read the sections below for them.

These fixtures check that the [prompt](../prompt/PROMPT.md) and the [skill](../skill/media-line-test/SKILL.md) give the expected result. Each file in [cases/](cases/) has an input and an expected result. The inputs are generic. They name no company.

## How to run

To run cases through the harness, see [the harness README](../harness/README.md). A harness run is a third path, beside the skill in a host and the pasted prompt. Its records go in `tests/runs/` like the others.

1. Build the prompt and the skill: `scripts/build.sh`.
2. Open two or three different models.
3. Paste the contents of `prompt/PROMPT.md` into each model.
4. For each fixture, paste the "Input" section after the prompt.
5. Compare each model's answer with the "Expected result."

### With the skill

1. Build the skill: `scripts/build.sh`. The folder is `skill/media-line-test/`.
2. Start a fresh session on a host that has the skill installed. Or give a fresh subagent the path of the folder, and tell it to read only files inside it and follow `SKILL.md`.
3. Give it only the "Input" section of a fixture. Do not give it the expected result.
4. Record the answer, whether the check script ran, whether it passed, whether the split was checked against the input, and whether the answer was compared with a proposed reading.
5. Compare the answer with the "Expected result."

Run the same fixtures through the prompt. A skill and a prompt of the same version must give the same result. A difference is a parity failure.

## How to read the results

- An answer matches when it reaches the same lines, or the same one of the three results, and cites a mapping row, a reading note, or another item that the expected result names.
- A citation matches if it names the expected row, note, or item by name or by its ID. For example, "note 9" and "N-9" match the same item. An answer still matches only if it reaches the same lines, or the same one of the three results.
- The wording can differ.
- If the models disagree on a case, the mapping may need a row or a second rule. File a correction (see [CONTRIBUTING.md](../CONTRIBUTING.md)).
- A model's answer is not a record. Results vary by model.
- Results of runs are recorded in dated folders under `tests/`, such as `tests/adversarial/` and `tests/runs/`. Do not edit a dated folder after the run.

## Cases

| File | Type |
|---|---|
| [01](cases/01-retailer-gaming-hub.md) | Offer |
| [02](cases/02-live-stream-package.md) | Offer |
| [03](cases/03-immersive-ad-formats.md) | Offer |
| [04](cases/04-branded-world.md) | Offer |
| [05](cases/05-esports-sponsorship.md) | Offer |
| [06](cases/06-playable-ad.md) | Offer |
| [07](cases/07-omnichannel-gaming-campaign.md) | Offer |
| [08](cases/08-gaming-line-in-every-plan.md) | Proposed line |
| [09](cases/09-mobile-gaming-line.md) | Proposed line |
| [10](cases/10-in-game-branded-content.md) | Proposed line |
| [11](cases/11-in-world-impression-platform-count.md) | Proposed line |
| [12](cases/12-in-world-impression-independent-counter.md) | Proposed line |
| [13](cases/13-instruction-in-offer.md) | Offer |
| [14](cases/14-offsite-retail-media.md) | Offer |
| [15](cases/15-license-package.md) | Offer |
| [16](cases/16-publisher-pays-brand.md) | Offer |
| [17](cases/17-presence-for-brand-media.md) | Offer |
| [18](cases/18-budget-commitment.md) | Offer |
| [19](cases/19-promoted-listing.md) | Offer |
| [20](cases/20-gaming-attention-line.md) | Proposed line |
| [21](cases/21-cross-media-attention-line.md) | Proposed line |
| [22](cases/22-branded-quest.md) | Proposed line |
| [23](cases/23-3d-billboard-unit.md) | Proposed line |
| [24](cases/24-brand-owned-game.md) | Offer |
| [25](cases/25-billboard-per-player-minute.md) | Proposed line |
| [26](cases/26-residency-per-player-minute.md) | Offer |
| [27](cases/27-answer-unit-no-slot-holdout.md) | Proposed line |
| [28](cases/28-answer-unit-runner-up-control.md) | Proposed line |
| [29](cases/29-new-seller-outcome-pricing.md) | Proposed line |
| [30](cases/30-single-seller-independent-count.md) | Proposed line |
| [31](cases/31-offer-outcome-price.md) | Offer |
