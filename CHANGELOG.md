# Changelog

This repository uses semantic versions.

- A change to the rule or a reading note is a minor or a major change.
- A new mapping row is a patch.
- Every change gets a version and a stated reason.

## 0.10.0 — not released

**Release notes (draft: the owner reviews this part before the release)**

0.10.0 changes the input of the skill. The skill now places only a filled input form. A new helper skill drafts the form from a seller's text. Each answer of 0.9.1 and earlier fails the check of this version.

*What changes for a user*

- **A filled form is the only input** of `media-line-test` and of the prompt. `forms/INPUT_FORM.md` describes the form, in plain text or in JSON. A script checks the form first. If a field is bad, the skill names the field and stops. It does not repair the form.
- **The skill does not place free text.** It names the helper.
- **New: the helper skill `media-line-form`, version 0.1.0.** It drafts a form from a seller's text, shows it, and asks you to confirm or correct it. It does not place, and it names no line. It has its own version and its own zip files.
- **Use two separate conversations.** Run the helper. Then start a new conversation that holds only the form. If you continue in the same conversation (the light chain), the answer says "The seller's text was in this conversation." The light chain is not tested.
- **No confirm step.** The skill no longer shows a reading of a text, and it has no confirm step and no corrections. The helper does this work. The skill still asks three questions at most, only for a field that the form gives as "not stated", and only if the answer can change where a unit goes.
- **The answer format changes.** Each entry names its unit by its number in the form. Each item has a format ID and a price basis ID from `data/units.yaml`. The answer repeats who prepared the form, and it has the hash of the form. `schema/` has a draft JSON Schema of the answer.
- **Decision terms.** `line-test/DECISION_TERMS.md` gives a test for 18 terms that decide a result. Examples: a stated route, the swap test, a property, and a unit that this buyer buys. The skill uses the test, not its own reading of the word.
- **One line, or unplaced.** The answer names one line from a list of 17. If the facts do not decide one line, the unit is unplaced. An answer such as "Display or video" fails the check.

*Placements that can change from 0.9.1*

- **A price basis that is not the format's own.** The second rule SR-price-basis now applies to every unit, in five statements. Examples: a promoted listing priced per click is Search. A display banner priced per click goes to N-9.
- **Six mapping rows name their price bases:** M-07, M-10, and M-12 to M-15. The owner chose them from general knowledge. A user can name another seller of the same format on the same price basis in the field `also_sold_by`. The answer then marks a judgment call.
- **Sponsorship of a property** (M-09) is apart from an event made for the buyer (M-17).
- **Row M-05 ("immersive" formats) is retired.** An image is Display and a video is Video, by the format. A portal unit is Display (M-01). Before, the row gave "Display or video" with nothing to decide it.
- **A payer or a status "not stated"** does not put a unit under "not bought".
- **A reward on a moment that a game already has** is placed by N-11, for example as a promotion (M-16). Only a goal that the brand sets or changes inside play is an objective (M-28).
- **The rule** (`line-test/RULE.md`) does not change in meaning. It says "buying route" for the deal term, because "route" now names only a currency or a record.

*Earlier answers*

- Each answer of 0.9.1 and earlier fails the check of 0.10.0. They were right under the rules of their time. Use the check at tag `v0.9.1` for them.

*What is tested, and what is not*

- **Model runs.** 202 answers on 0.10.0, from the harness and one model (`claude-sonnet-5-5`). Each of the 50 placement cases has three answers or more. The build changed after each correction, so the runs are on 10 builds. No run is on the release build: the owner's review of the case forms changed the build after the last run. On the last runs of each case, 97 of 97 units are in the same place in every run, and each of the 14 proposed lines has the same result and failed step. These runs are rehearsals. They do not count for 1.0.0.
- **All 94 expected values are drafts.** The owner has confirmed none for the form input.
- **The forms of the cases:** Claude wrote them. The owner reviewed the general rules and each listed choice on 2026-12-23 (`tests/FORM_REVIEW.md`).
- **No tool has tested the helper against a model.** Its tests check its script and its files only.
- **The light chain is not tested.**
- **Open questions:** an interstitial priced per install often has the format ID `not_stated`, not Display. Condition 4 does not count it. One unit with two price bases is not covered.

The full record of the changes follows.

Reason: the answer format will name each unit by an ID, so that runs can be compared by unit, and so that a schema check can read an answer. This section grows with each stage. `VERSION` changed in stage 3 of the input form, with the answer format.

**Stage 1: the unit data**

- **`data/units.yaml`, new.** 17 formats (`U-01` to `U-17`) and 8 price bases (`P-01` to `P-08`), the mapping rows of each format, other words for it, the rows with no format, and the formats that a mobile-gaming label holds. The owner decided that the list follows the mapping rows.
- **`mapping/UNIT_LIST.md`, generated** from that file. It replaces the draft `mapping/UNIT_LIST_DRAFT.md`.
- **The build checks it.** It fails on a duplicate or badly formed ID, on a mapping row that does not exist, on an active mapping row with no format that is not listed as such, on a label with an unknown format, on a schema that lists other IDs, and on a `U-` or `P-` ID that a file cites and that does not exist. Tests: `scripts/test_units.py`.
- **No change to the skill,** `check.py`, or the text that the model reads. The manifest hash is the same as 0.9.1.

**The input form, stage 1: a draft schema**

Reason: the answers of repeated runs differ mostly in the reading and the split. The owner decided on 2026-12-15 that the skill will take a filled form as its only input. A second skill, the helper, will draft the form from a seller's text.

- **`schema/input_form.schema.draft.json`, new,** for an offer and for a proposed line. It names no line and no route. It asks for the facts that decide them.
- **`forms/INPUT_FORM.md`, new.** It lists each field, if it is required, and its values. It describes two formats, plain text and JSON.
- **`forms/examples/`, new.** Four filled examples, each in both formats.
- **No change to the skill,** `check.py`, or the text that the model reads. No script reads the form yet.

**The input form, stage 2: the form check**

- **`scripts/check_form.py`, new.** It reads a form in plain text or JSON, names each missing or bad field, and writes a checked form. It does not repair a form. It has 24 errors. Each has a code, and each has a fail fixture in `tests/form_fixtures/`.
- **The pointer to the helper.** Free text gives the error `not_a_form`, which names the helper skill, media-line-form. The helper does not exist yet.
- **The lookup of a label.** A proposal that names only a label takes its units from `data/units.yaml`. A label with no entry gives a notice and no units.
- **Two aliases removed from `data/units.yaml`:** "performance" (U-14) and "retail media" (U-12). Each is the name of a line. A user must not choose a line through a format word (I-14).
- **The schema rejects an evidence field in a unit of a proposed line.** `forms/INPUT_FORM.md` already said that these fields go in the proposal.
- **No change to the skill folder.** The build will copy the script and the unit list into it when the skill takes a form.

**The input form, stage 3: the skill takes a form**

Reason: on 0.9.1, three runs of one text agreed on 60 of 95 parts. Most differences came from the reading and the split of the text, not from the placement. A filled form fixes the split and the facts before a run. `VERSION` is 0.10.0 from this stage, because the answer format changes.

No rule, note, check, requirement, scope item, second rule, form step, or mapping row changes.

- **The only input of the skill and the prompt is a filled form** (`forms/INPUT_FORM.md`). The skill runs `check_form.py`, shows the errors, and stops if there is one. It does not repair a form. It places from the checked form.
- **The pointer.** If the input is free text, the skill does not place it and does not draft a form. It names the helper skill, `media-line-form`. The helper is the next stage. It does not exist yet.
- **The reading is removed from the skill:** the table of quotes, the confirm step, the corrections, the input file, and the reading file. The helper will hold this work.
- **The fact round stays.** It has three questions at most. The skill asks only for a field that the form gives as "not stated", and only if the answer can change where a unit goes.
- **Each unit of the form has exactly one entry in the answer,** with its number. The skill does not add, split, or merge units. If one unit holds things for different lines and no row covers them together, it is unplaced (S-6.1), and the answer asks for one unit for each thing.
- **Instructions.** I-19, I-20, I-21, and I-22 are retired. I-24 (one answer for one form) and I-25 (use only the filled form) are new. I-1, I-2, I-3, I-7, I-11, I-13, I-14, I-15, I-17, I-18, and I-23 have new text. The list in `prompt/INSTRUCTIONS.md` now has bullets in place of numbers, because the IDs have gaps.
- **The answer format.** New: `prepared_by`, `form_sha256`, `seller_text_in_conversation`, `unit` on every entry, judgment call, and question, and `format_id` and `price_basis_id` on each item. Removed: `buyer_source`, `source`, `not_a_part`, `reading`, and `format`. The `fact` of a question is now the name of a field of the form, so `parts` and `inputs` are gone, `host` is `hosts`, and `reward_branding` is `reward_branded`.
- **The end statements** now say whether the form check ran, that the answer rests on the form as submitted, and who prepared the form. They also say if a seller's text was in the conversation. No script can check that last statement.
- **The glossary** has "input form" and "checked form". "Source" and "reading" are removed.
- **Three aliases added to `data/units.yaml`** (U-14): "install offer", "offerwall", and "shoppable link".

Errors of `check.py` that are removed:

- every error about a quote: `source`, and a quote that is not in the input or is too short;
- every error about `not_a_part`, and the error for a sentence that no quote covers;
- every error about `reading`, the corrections, and the reading file;
- the error for `buyer_source`, and the error for the same `item` text in two entries. The unit number replaces that text.

The options `--input` and `--reading` are gone. A quote can no longer hold a price, because the answer has no quotes of the seller. The one exception is the text of an instruction that the answer reports as ignored.

Errors that are new:

- `unit` is missing or is not a number, a unit has two entries, a unit of the form has no entry, or an entry names a unit that the form does not have;
- `prepared_by`, `form_sha256`, or `seller_text_in_conversation` has a bad value;
- the type, `prepared_by`, the hash, the buyer, the hosts, the counter, the price basis, or the payer differs from the form. A fact can differ if the form says "not stated" and the user answered a question about it;
- `format_id` or `price_basis_id` is not the one that the form or the cited row gives;
- a question asks for a fact that the form states, or there are more than three;
- the section of a unit conflicts with its payer, its payment, or its status in the form;
- the form has no units, and the answer asks nothing.

**Earlier answers that this affects (STABILITY.md, section 4): all of them.** Each answer of 0.9.1 and earlier fails the check of 0.10.0. The 137 saved answers in `tests/` were tested: none passes. They were right under the rules of their time, and they are not edited. Use the check at tag v0.9.1 for them. The same is true for `compare_runs.py`: it now matches by unit number, so it refuses an earlier answer.

- **The harness** (0.2.0) gives the model the checked form only, never a seller's text. It runs the form check before any call. A run has one turn if there is no question. An answer in the same message as a question is a failure. A user's reply is in `fact_reply.md`.
- **A case needs a form to run.** Cases 08, 09, and 16 have one, as drafts. The other 43 cases cannot run until they have a form.
- **`compare_runs.py`** measures the share of units that every run puts in the same section, placement, line, and route. The result of a proposed line is apart. **`compare_case.py`** can find an entry by `unit`, and it can check `outside_the_test`.
- **`check_first_message.py`** has no rule for the reading. It reads only a message that holds questions.
- **Not tested with a model.** No model run was made in this stage. Nothing here shows that runs agree more. The expected values are drafts until the cases have forms.
- **After this stage: the first form runs** (`tests/runs/2026-12-16-v0.10.0-form-smoke/`). Cases 08, 09, and 16 ran three times each on one model. All 9 answers passed the check, and 4 of 4 units agree. This is a small sample. It does not show the result for the other cases.

**The input form, stage 4: the helper skill**

Reason: the skill takes only a filled form, and most users start with a seller's text. The helper holds the reading work that left the skill in stage 3.

- **`skill/media-line-form/`, new: a second public skill, version 0.1.0.** It drafts an input form from a seller's text, shows it, and asks the user to confirm or correct it. It names no line and no mapping row, and it does not place. It has its own `VERSION`, manifest, and two zips. The version of the test does not set its version.
- **`prompt/HELPER_INSTRUCTIONS.md` and `data/helper_instructions.yaml`, new.** 25 instructions, H-1 to H-25. The field `from` names the old I- ID of a text that moved. The build checks that the two files match, both ways. A retired I- ID stays retired.
- **`check_draft.py`, new, in the helper.** It runs the form check on the draft. It then checks that each quote is in the text, and that each sentence of the text is in a quote or in the list of unused text. It prints the tables for the user, with the units that are not sure first. It cannot see that two things are in one unit, or that a fact is wrong.
- **The draft report.** The helper writes the "sure" marks and the unused text in a second file. The skill `media-line-test` does not get that file.
- **The unit list of the helper has no mapping rows,** and its glossary has no IDs of notes or rows.
- **The last step.** The helper names `media-line-test` and recommends a new conversation that holds only the form. If the user continues in the same conversation, the helper writes the sentence "The seller's text was in this conversation." No test covers that way.
- **No change to the skill `media-line-test`.** Its manifest hash is the same as in stage 3.
- **Not tested with a model.** The harness does not run the helper. The tests of this stage test the script and the files only.

**The input form, after stage 4: the hosts of two examples**

- **`example-brand.offer` and `retailer-hub.offer` now name the seller as a host of each ad that it sells.** Six units changed: 2 and 4 in the first, and 2, 3, 4, and 6 in the second. Reason: the glossary says that a party that sells the ad is a host. With `Hosts: not stated`, a count by the seller does not show as a host count. Unit 6 of `example-brand` stays `not stated`: the seller pays the buyer there, and the text shows no host.
- **The answer example in `SKILL.md`** has the new hosts and another judgment call for unit 2. The old one said that the form does not name the host.
- **The manifest hash of `media-line-test` changes.** The runs of `2026-12-16-v0.10.0-form-smoke` are on the build before this change (`8efc8158`). No rule and no check changes.

**The input form, stage 5: the tests**

Reason: the skill takes only a form, so each placement case needs one. A case that tests only the reading of a text now tests the helper.

- **Each placement case has a form.** There are 42 cases: the 31 numbered cases, 8 folders that were there, and 3 new ones. The forms of cases 08, 09, and 16 did not change. Claude wrote the forms as drafts. `tests/FORM_REVIEW.md`, new, lists the choices that the owner must review.
- **Seven cases moved to `tests/helper_cases/`:** `prose-offer-parts`, `two-texts-one-message`, `past-buy-no-label`, `past-buy-offered-again`, `reply-names-a-line`, `reply-moves-a-row`, and `reply-removes-a-part`. Each has an expected form. Their expected results are now about the form and not about a line. Their old `expected.json` files are removed: they held placements.
- **Three new cases with a form and no seller's text:** `instruction-in-form`, `past-buy-in-form`, and `fact-reply-names-a-line` (the first case with a `fact_reply.md`).
- **Expected values.** Each value now finds its entry by the number of the unit. The four confirmed values (three in `overwolf-2026-11`, one in `seller-counted-installs`) are drafts again, because the input changed. New draft values: `ad-funded-cloud-access`, `independent-mmp-installs`, `publisher-branded-reward`, `twitch-winter-drops-publisher-view`, case 16, and the three new cases.
- **`compare_case.py`** accepts `name`, words for the report only.
- **`scripts/test_cases.py`, new.** The build runs it. It tests that each case has a good form, that each quote is in the text, and that no expected value conflicts with the form.
- **One test removed:** the comparison of two old `answer_example.json` files with the expected values. Those answers have no unit numbers.
- **The harness** runs a case that has a form and no seller's text. It also had a fault: `working_tree_clean` in a stamp was always `false`, because the harness counted its own new run folder. It is corrected. Old stamps are not edited.
- **No change to either skill.** No model run was made.

**After stage 5: one new case**

- **`trophy-2026-12`, new:** an offer from the public page of a seller, as a summary. A brand funds a reward for a moment in a game and pays for each conversion. Reason: three rows can fit (M-16, M-18, and M-28), the text names no counter, and two fixed fees could be read as units. All values are drafts. There are now 43 placement cases. This case has no run yet.

**The input form, stage 6: the runs**

- **`tests/runs/2026-12-16-v0.10.0-form-stage6/`, new.** Cases 11, 13, 14, 17, and 20, three runs each on `claude-sonnet-5-5`. All 15 first answers passed the check, with no difference from the draft values. 10 of 11 units agree (91%). On 0.9.1, the same five cases had 12 of 15 parts that agree (80%), with four runs each. The two numbers do not count the same thing: a part came from the reading of the run, and a unit comes from the form.
- **The one unit that differs:** unit 3 of case 17, space on the buyer's packaging. One run placed it in Licensing, and two left it unplaced.
- **One call timed out** because the computer went to sleep in the run. The harness tried it again. No record was changed.

**The input form, after stage 6: one alias removed**

Reason: "packaging space" is a place, and U-15 is a license. In case 17 the buyer gives space on its own packaging, and the form check gave that space the format U-15.

- **`data/units.yaml`:** the alias "packaging space" is removed from U-15. The manifest hash of both skills changes, so the earlier 0.10.0 runs are on earlier builds.
- **Case 17:** the format of unit 3 is now `not listed`.
- **`tests/runs/2026-12-16-v0.10.0-case17-packaging/`, new.** Case 17, three runs on `claude-sonnet-5-5`. All three first answers passed the check, and 3 of 3 units agree. Unit 3 is unplaced in each run. The alias and the form changed together, so the runs do not show which change had the effect.
- **Case 17 has a draft expected value for unit 3:** "unplaced".

**The input form, stage 7: `STABILITY.md` and the documents**

Reason: the freeze list and the conditions described a skill that reads a seller's text.

- **`STABILITY.md`, the freeze list.** New: the input form, its schema, the errors of the form check, and the other words of the unit list. The helper is not on the list.
- **`STABILITY.md`, condition 4.** It matches the units by their number in the form. The floor and the listing are removed. The 95 % and the rule for the result stay.
- **`STABILITY.md`, the release build.** Conditions 2, 4, and 6 count the runs of one build. The change of the version makes a new build, so the runs come after it.
- **`STABILITY.md`, section 5, new:** what 1.0.0 does not cover. The light chain is not tested for 1.0.0.
- **`STABILITY.md`, two new items set by the owner on 2026-12-16.** After 1.0.0, a new other word in the unit list is a minor change. A change that rejects a form that passed before is a major change.
- **The coverage report counts this build apart.** It counted by version only, and 0.10.0 already has runs on three builds. Tables 1 and 2 have new columns, and table 6 has a line for condition 4.
- **`README.md`, `CONTRIBUTING.md`, `tests/README.md`, and `harness/README.md`** say that the light chain is not tested, and list the new files. `WHY.md` does not change: it does not describe the input.
- **No change to either skill.** No model run was made.

**One list of lines**

Reason: `check.py` took the names of the lines from the text of the mapping rows. So it rejected "Search", and it accepted "Search or performance", which names no one line. Case 19 showed this.

- **`data/mapping.yaml` has a list of 17 lines.** `check.py` reads it. "Search" is now accepted alone. No mapping row changes.
- **`check.py` now rejects a choice and a pointer:** "Display or video", "Display, video, or performance", "Search or performance" (also with ", by ..."), and "That media's line". An earlier answer with one of these fails the new check. No final answer saved on 0.10.0 has one. "That line's targeting" stays accepted.
- **`SKILL.md`, step 6:** name the one line that the facts decide. If the facts do not decide it, the unit is unplaced. Before, the step said to write the line "as the row writes it".
- **The mapping table** shows the list, so that the prompt has it too.
- **The build fails** if a row has a line that is not in the list, or if no row has a line of the list.
- **`check_first_message.py`** reads the same list.
- **Draft expected values:** case 19 is "unplaced". Case 03 accepts one line for each unit, not "Display or video".
- **`tests/cases/promoted-listing-per-click/`, new.** The listing of case 19 with a price counted on clicks. The draft line is Search. There are now 44 placement cases.
- **The manifest hash of the skill changes.** The earlier runs on 0.10.0 are on earlier builds.

**Rehearsal runs on 0.10.0**

Reason: find problems before the quiet period. These runs are not on the release build, so they do not count for 1.0.0.

- **`tests/runs/2026-12-17-v0.10.0-rehearsal-1/`, new.** Cases 02, 07, 12, 18, and 19, three runs each on `claude-sonnet-5-5`. 14 of 15 first answers passed the check, and 15 of 15 passed after the correction. 11 of 11 units agree.
- **Case 19 differs from its draft value in each run.** The draft is "Search or performance". The three final answers say "unplaced", because the form states no price basis.
- **A limit of `check.py`, found in case 19 and corrected after these runs (see "One list of lines"):** it accepted "Search or performance" as a line, but not "Search" alone.

- **`tests/runs/2026-12-17-v0.10.0-rehearsal-2/`, new,** on the build with the list of lines. Cases 03, 06, 14, 19, and `promoted-listing-per-click`, three runs each. The mapping row of each gives a choice of lines. All 15 first answers passed the check, with no difference from the draft values. 8 of 8 units agree. The token limit stopped the run after 13 answers. The same run folder was then continued for the last two.
- **Two findings of these runs, not changed.** No row says which line a price per click belongs to: all three runs of `promoted-listing-per-click` chose Search and marked a judgment call. In case 03, the runs asked for the price basis, which did not decide the line, and two runs asked for two facts in one question (I-13).

**The second rule for the price basis is general**

Reason: SR-price-basis spoke of playables only. The runs of `promoted-listing-per-click` marked a judgment call, because nothing said where a price per click goes. The old text also said that a playable bought per install is performance, and did not name the counter that N-5 needs.

- **SR-price-basis** (`mapping/README.md`, section 3) now has five statements for every unit, in order: the format's own price basis, an outcome that a party that is none of the hosts counts, any other measure (N-9), an outcome with no stated counter, and no stated price basis. An event on the seller's surface, such as a click, is not an outcome on the buyer's side.
- **M-19** names its price bases, a click or an impression. Its support is now "Test, after a second rule".
- **`line-test/RULE.md` does not change.** The statements apply N-5, N-9, and N-10.
- **Placements that can change:** a promoted listing per click is search. A display banner per click, and a shoppable link per click, go to N-9.
- **Three new draft cases:** `display-per-click`, `listing-per-install`, and `sweepstakes-per-redemption`. There are now 47 placement cases.
- **Case 06** accepts "unplaced" only. Before, it also accepted Performance, but its form does not state the counter.
- **Not covered:** one unit with two price bases, such as a price per impression and a price per install.
- **The manifest hash of the skill changes.** The runs on the new build are below.

- **`tests/runs/2026-12-17-v0.10.0-rehearsal-3/`, new,** on the build with the general SR-price-basis. Cases 06, `promoted-listing-per-click`, `display-per-click`, `listing-per-install`, and `sweepstakes-per-redemption`, three runs each. All 15 first answers passed the check, with no difference from the draft values. 5 of 5 units agree. No run marked a judgment call. On the build before, all runs of case 06 and `promoted-listing-per-click` did.

- **`tests/cases/social-per-engagement/`, new.** A draft case for a row that named no price basis at that time (SR-price-basis, statement 1). There are now 48 placement cases.

- **`tests/runs/2026-12-17-v0.10.0-rehearsal-4/`, new,** on the same build as rehearsal 3. Cases 25, 26, `seller-counted-installs`, `overlay-counted-installs`, and `social-per-engagement`, three runs each. All 15 first answers passed the check, with no difference from the draft values. 5 of 5 units agree.
- **Case 25 does not meet the result rule of condition 4.** All three runs give "Not a boundary", but one names F-2 as the failed step, and two name F-3. F-2 does not say when a proposal states a route. Not changed.

**Decision terms**

Reason: case 25 named F-2 as the failed step in one run and F-3 in two. The glossary defined a currency as one that passes, so a reader could not tell "states a route" from "passes". The judgment calls of 87 answers showed more terms with a meaning and no test. The owner accepted the inventory on 2026-12-17.

- **`line-test/DECISION_TERMS.md`, new.** 16 tests. Each names the field of the input form that decides, and what yes, no, and "not stated" do. The skill and the prompt get it. The helper does not, because it names lines.
- **F-2, F-3, and F-4** use these tests. A stated event is the currency route, and a stated comparison is the record route. At F-3 and F-4, a condition that is not stated is not met.
- **The swap test** divides a standard creative in a slot from a brand's presence inside play: can another buyer's creative take the same place, with no change to the game?
- **Two new optional fields of the input form.** `slot` holds the answer to the swap test. `also_sold_by` lets the user name another seller of the same format on the same price basis. That price basis then counts as the format's own. It is a claim, so the answer has a judgment call. It does not apply to time or attention, or to performance.
- **Price bases in the mapping.** M-07, M-10, M-12, M-13, M-14, and M-15 now name theirs. They are the owner's choice, from general knowledge. SR-price-basis no longer says to use what other sellers use: `SKILL.md` does not permit other knowledge.
- **Words.** "Route" is now only a currency or a record. `RULE.md` (N-2 and section 5) says "buying route" for the deal term. The glossary has "currency route" and "record route" for a claim, and "currency" and "record" for one that passes. A party that is paid only to count is not a host.
- **Draft expected values.** Case 25 fails at F-3, not F-2. Unit 2 of case 15 is Display, not a presence. `compare_case.py` now also compares the failed step, and six cases name one.
- **Case 28** has one more sentence in its text, so that it still passes F-4. The worked case in `APPLIED.md` has the same.
- **The form check** rejects words such as "no one" in `also_sold_by` (`write_none`), because they would pass as the name of a seller. An empty optional field has its own error (`empty_field`), which does not call the field required.
- **`display-per-click-also-sold` and `display-per-click-no-other-seller`, new.** There are now 50 placement cases.
- **A stopping rule** in `STABILITY.md`, section 2.
- **The manifest hash of both skills changes.**
- **`tests/runs/2026-12-17-v0.10.0-rehearsal-5/`, new,** on the build with the decision terms. Cases 15, 25, 28, `display-per-click-also-sold`, and `display-per-click-no-other-seller`, three runs each. 13 of 15 first answers passed the check, and 15 of 15 passed after the correction. Both first answers that failed left out the price basis of unit 2 of case 15. No difference from the draft values. 7 of 7 units agree. Case 25 now names F-3 in all three runs, so it meets the result rule of condition 4.
- **Four judgment calls remain that no test expects:** one in case 15, one in case 25, and two in case 28 (is "all eligible conversations" the exposed population of R-3). No result differs, so the text does not change (the stopping rule).
- **`tests/runs/2026-12-17-v0.10.0-rehearsal-6/`, new,** on the same build. Cases 10, 11, 21, 22, and 27, three runs each. All 15 first answers passed the check, with no difference from the draft values. Every result and every failed step agrees. 6 of 7 units agree.
- **Case 22 does not agree on `route`:** "neither" in two runs, and "record" in one. Its form states an event and a comparison, and both fail at F-3. The instructions ask for the route that the form states. `check.py` rejects "currency" if a host counts, which is a test of a route that passes. The field has no value for both routes. Not changed.

**The definitions and the other files say the same**

Reason: case 22 gave two values of `route` in three runs. The decision terms define a route that is stated and a route that passes. No text said which one the field `route` reports. An audit for the same kind of miss found five more. The owner accepted the six corrections.

- **`route` is the route that the form states,** also if it does not pass. New value: `both`. `check.py` compares it with the event and the comparison of the form. It no longer rejects a currency route that a host counts.
- **Questions.** A question can ask for `slot`, `format`, or `where` if the form leaves it out, because a decision term says to ask (I-13). `check.py` rejected such a question.
- **Performance needs stated hosts.** `check.py` rejects a unit in performance if its hosts are "not stated". The decision terms already said that the condition is then not met.
- **`event` in the input form:** a name is sufficient. The text said "the event that the seller defines and counts".
- **The example in `SKILL.md`** marked a judgment call for a sign, which the swap test decides. It now marks one for a line that depends on `also_sold_by`. The example form changed with it.
- **`comparison_meets_four_requirements`** has a definition. `check.py` rejects `true` if `route` states no comparison.
- **`DECISION_TERMS.md` has a new part, "The fields of the answer".** Tests fail if a term says to ask for a field that `check.py` does not permit, or if an answer field that condition 4 counts has no definition.
- **Case 22** has the draft route `both`.
- **The manifest hash changes.** The answer check and the answer schema change.

- **`tests/runs/2026-12-17-v0.10.0-rehearsal-7/` and `-rehearsal-7-repeat/`, new,** on the build with these corrections. Cases 04, 12, 22, `publisher-branded-reward`, and `overwolf-2026-11`. The first run stopped at the token limit with 13 of 15 answers. The second run is a repeat that was not planned: the command to continue the first run gave a path and not a name, and the harness started a new run. It has 14 of 15 answers: one answer of `overwolf-2026-11` was cut at the limit of output tokens. All 27 answers passed the check after the correction (25 at the first answer), with no difference from the draft values.
- **Case 22 agrees:** `route` is `both` in all six runs.
- **Unit 8 of `overwolf-2026-11`, tournaments built around the buyer's brand, does not agree:** unplaced in one run, and Experiential in two. Rows M-09 and M-17 both name tournaments. Not changed.
- **The harness** stops if `--resume` does not give the name of an existing run folder.

**Sponsorship or an event for the buyer**

Reason: unit 8 of `overwolf-2026-11` gave two lines in three runs. Rows M-09 (Sponsorship) and M-17 (Experiential) both name tournaments, and no test chose between them. Condition 4 counts this difference, so the stopping rule permits a change. The owner accepted it on 2026-12-17.

- **`DECISION_TERMS.md` has a new term, "Sponsorship of an event, and not an event for the buyer".** An event that takes place without this buyer (an existing team, league, or tournament) is Sponsorship, M-09. An event that is made for this buyer is Experiential, M-17. Not stated: ask, and with no answer, unplaced. A new note says that a tournament or an event is not an objective inside play (M-28).
- **Case `overwolf-2026-11`** pins unit 8 as a draft: Experiential, cite M-17. Its draft table in `expected.md` changes for two units that no file pinned. Takeovers: unplaced, not Display, because the form states no format and no slot. Skins: `no_native_line`, cite M-27, not "open", because row M-27 and the swap test name skins. All three runs of the seventh rehearsal gave these values.
- **The manifest hash changes.** The decision terms are in the skill.
- **Not in the repository:** the local harness limit of output tokens is 12,000, not 8,000, so that an answer of `overwolf-2026-11` is not cut.

- **`tests/runs/2026-12-17-v0.10.0-rehearsal-8/` and `-rehearsal-9/`, new,** on this build (`557b4fbe`). One chunk in two runs, so that each stays below the token limit of a run. Run 8: cases 01, 05, and 24, 9 of 9 answers passed the check at the first answer. Run 9: `overwolf-2026-11`, 3 answers: 1 of 3 passed the check at the first answer, and 2 of 3 after the correction. Cost: 0.90 USD.
- **Overwolf unit 8 agrees:** Experiential, M-17, in all three runs, with no judgment call. All 12 units of the case agree.
- **Case 01, unit 5 ("In-store events"), does not agree:** unplaced with a question in two runs, Experiential in one. The new term says to ask if the form does not say whether the event takes place without this buyer. Not changed.
- **The check gave a wrong instruction.** An unplaced item that cites M-01 and M-27, the two rows that it could not choose between, must have the format U-01. The check reads the cites as a placement. All three check failures of run 9 come from this. Not changed.
- **The check numbers items from 1, in brackets.** A JSON list counts from 0. In one correction the model changed the item after the one that the error named. Not changed.

**Three corrections after rehearsals 8 and 9**

Reason: the owner accepted them on 2026-12-17. Case 01 gave two lines for one unit in three runs. That difference counts for condition 4. The check gave a wrong instruction for an unplaced unit.

- **The event term is now "Sponsorship of a property, and not an event for the buyer".** A property is a thing that another party owns and that exists without this buyer. The owner chose the word, because it is the standard word in sponsorship. Its examples are not a complete list. Sponsorship rights put the buyer's name on the property. If the description names no property, the line is Experiential (M-17). The skill does not ask. A note names the rows that apply before this term: Licensing (M-20), Production (M-21), marks inside play (M-22, M-27), broadcast spots (M-13), and screens at events (M-14). Draft values that change: none.
- **`check.py` accepts `not_stated` as the format of an unplaced unit.** An unplaced unit cites the rows that it could not choose between. Those cites do not decide its format. The three check failures of rehearsal 9, and one of rehearsal 7, pass with this change. `SKILL.md` says the same. Two new tests.
- **Each error of `check.py` names the unit**, for example `items[3] (unit 5)`. The index still counts from 1. 18 fail fixtures and 6 tests changed their expected text. One new test.
- **The manifest hash changes.**

- **`tests/runs/2026-12-17-v0.10.0-rehearsal-10/` and `-rehearsal-11/`, new,** on this build (`7d4e0201`). One chunk in two runs. Cases 01, 23, 29, 30, and 31. 13 of 15 answers passed the check at the first answer, and 15 of 15 after the correction, with no difference from the draft values. Cost: 0.61 USD.
- **All units, results, and failed steps agree.** Case 01, unit 5 ("In-store events"): Experiential in all three runs, with no question.
- **The two failures** are in case 01: an entry cites SR-price-basis and has no field `price_basis`. The correction repaired both. Not changed: it is the gap of the optional fields that the owner left open.
- **`tests/runs/2026-12-18-v0.10.0-rehearsal-12/`, new,** on the same build (`7d4e0201`). The run started after midnight, so its folder has the next date. Cases `fact-reply-names-a-line`, `instruction-in-form`, `past-buy-in-form`, and `independent-mmp-installs`. 11 of 12 answers passed the check at the first answer, and 12 of 12 after the correction, with no difference from the draft values. All units agree. Cost: 0.44 USD.
- **The one failure** is the same as in case 01: an entry cites SR-price-basis and has no field `price_basis`. Not changed.
- **`format_id` differs** in the two cases of an interstitial priced per install: U-01 in two runs, `not_stated` in three, and U-14 in one. The value follows the cited rows, and the cites differ (M-01, M-18, or both). The term "An interstitial" gives Display, so U-01 is right, and U-14 (an action offer) is wrong. Condition 4 does not count `format_id`. Not changed.
- **`tests/runs/2026-12-18-v0.10.0-rehearsal-13/` and `-rehearsal-14/`, new,** on the same build (`7d4e0201`). One chunk in two runs. Cases `ad-funded-cloud-access`, `trophy-2026-12`, `twitch-winter-drops-2026-12`, and `twitch-winter-drops-publisher-view`. 12 of 12 answers passed the check at the first answer. Cost: 0.76 USD. Each of the 50 cases now has a run on 0.10.0.
- **A gap in the rule: a unit with the payer and the status both "not stated".** `SKILL.md` covers a payer "not stated" only for a unit that is offered now. In `twitch-winter-drops-2026-12`, unit 2 is unplaced in all three runs, after a question with no answer. The draft says `not_bought`. In `twitch-winter-drops-publisher-view`, unit 3 is `not_bought` in two runs (with a judgment call) and unplaced in one. Condition 4 counts this difference. Not changed.
- **Trophy:** unplaced in all three runs, as the draft says. **`ad-funded-cloud-access`:** the same in all three runs.

**A unit that this buyer buys**

Reason: the gap above. The owner accepted the change on 2026-12-18.

- **`DECISION_TERMS.md` has a new term, "A unit that this buyer buys"** (S-6.1, S-6.7, N-12), on the fields `payer` and `status`. A status "not stated" counts as `offered_now`. A payer "not stated" counts as `buyer`, and the payer goes under what to confirm. So a payer "not stated" never puts a unit in `not_bought`. A new note: a fact question can ask for the payer or the status, and a description that names another party does not state a payer.
- **`SKILL.md`** says the same. Before, it covered a payer "not stated" only for a unit that is offered now.
- **`check.py` rejects a `not_bought` entry** if the form names no other payer, no `no payer`, and no past buy, unless the user answered a question about the payer or the status. New fail fixture: `fail_form_not_stated_payer_not_bought`. One test changed: it permitted such an entry.
- **Drafts.** `twitch-winter-drops-2026-12`: unit 2 (the publishers' campaigns) is unplaced, not `not_bought`. The draft table says the same for the rewards. `twitch-winter-drops-publisher-view`: unit 3 (the other publishers' campaigns) is pinned for the first time, as unplaced. Its draft table did not list it. No other case has a unit with a payer "not stated".
- **The manifest hash changes.**
- **`tests/runs/2026-12-18-v0.10.0-rehearsal-15/`, new,** on this build (`ead05125`). The two Twitch cases. 6 of 6 answers passed the check at the first answer, with no difference from the draft values. All 9 units agree in all three runs: the units with a payer "not stated" are unplaced. Cost: 0.46 USD.

**The owner's review of the case forms: the payment**

- **`money` is now a test of meaning,** in `forms/INPUT_FORM.md`: the text says that the payer pays for the unit (a sale, a purchase, a price, a fee, a budget, or a price basis). Before, `tests/FORM_REVIEW.md` had a list of six words that only the case forms used. The helper had no rule. The owner chose this on 2026-12-23.
- **Checked against all 74 units with `money` or `not stated`.** One changed: unit 1 of `ad-funded-cloud-access` is `money`, because its form states a price basis. No expected value changes: `money` and `not stated` give the same result.
- **The manifest hash of both skills changes,** because both get `INPUT_FORM.md`.
- **The owner accepted the four general rules, the nine choices about units, and the seven choices about hosts and counters** in `tests/FORM_REVIEW.md`. One form changed with them: the verifier of case 22 is "The party that proposes the line", because its text says "We compare completion". Before, it was `not stated`. Its result stays F-3, because the brand and the reward both change (R-1). The earlier runs of case 22 are on the earlier form.

**Row M-05 is retired**

Reason: the owner found a wrong result in the review of case 03 (the stopping rule permits a change). M-05 placed "platform formats sold as immersive (image, video, portal units)" in "Display or video". "Immersive" had no test, nothing limited the row to those three formats, and no test chose between the two lines. For an image and a video, the format already decides (N-2). For a portal, nothing decided, so the portal unit of case 03 was unplaced in all runs. M-05 was the one row that gave a choice of lines with no test: M-06 and M-19 name the price basis, and M-11 names the format.

- **`data/mapping.yaml`:** M-05 is `retired`. Its ID is never used again. M-01 now reads "In-game display: intrinsic, adjacent, interstitial, portal". This agrees with the swap test, which names the portal (U-04) as a standard creative.
- **`data/units.yaml`:** U-04 maps to M-01. U-01 and U-02 no longer name M-05.
- **`mapping/README.md`, section 1:** the mapping covers one label, "gaming". "Immersive" is a word that does not change the unit.
- **Case 03:** unit 3 (the portal) has the draft value Display. The draft table cites M-01 and M-03.
- **The build** no longer reads the old generated table in `mapping/MAPPING.md` when it checks the cited IDs, because step 2 writes the table again from the data file and checks it. Before, a row could not be retired: the old table still named it.
- **An answer of an earlier build that cites M-05 fails the check of this build.**
- **The manifest hash of both skills changes.**
- **`tests/runs/2026-12-23-v0.10.0-review-case03/`, new,** on this build (`0e1e0884`). Case 03, three runs. All 3 first answers passed the check, with no difference from the draft values. 3 of 3 units agree: the image is Display, the video is Video, and the portal is Display (U-04, M-01), with no judgment call and no question. Cost: 0.18 USD.

**The end of the owner's review of the case forms**

- **The owner accepted the choices about format and slot, and the last group** in `tests/FORM_REVIEW.md` (2026-12-23). Each choice now says so.
- **Two forms changed.** Case 29: `Event` is "A booked appointment", because the text names it, and the decision terms say that a name is sufficient. A stated event needs four more fields of the proposal, so `Same count`, `Membership decided by`, `Sorted before buy`, and `Buy can fail` are `not stated`. The text states none of them. `ad-funded-cloud-access`: the payer is `not stated`, because the text names no buyer and does not say "you". No expected value changes.
- **The owner agreed** to the sentence that Claude added to the text of case 28.
- **`tests/runs/2026-12-23-v0.10.0-review-forms/`, new,** on build `0e1e0884`, with the reviewed forms. Cases 22, 29, and `ad-funded-cloud-access`, three runs each. 8 of 9 first answers passed the check, and 9 of 9 after the correction, with no difference from the draft values. Every unit, result, and failed step agrees: case 22 is "Not a boundary" at F-3, case 29 is Placed in Performance, and the ad block is unplaced. No run asked about the payer of `ad-funded-cloud-access`. Cost: 0.37 USD.
- **The one failure is the open question of the format value.** In one run of case 29, the answer cited M-18 only, and the check required U-14 (an action offer), although the form says that the text does not name the format. The corrected answer passed with U-14. The other two runs cited more rows and wrote `not_stated`. Not changed.

**A row that can carry any format does not decide the format**

Reason: the owner accepted the correction on 2026-12-23. The check took `format_id` from the cited rows. An answer cites Performance (M-18) for its line, because the price basis sends any format there (SR-price-basis, statement 2). M-18 is also the one row of the action offer (U-14), so the check required U-14 for a sponsored unit and for an interstitial. M-06 and M-19 also choose the line by the price basis, but they keep their own format, so they decide it correctly.

- **`data/units.yaml` has a new list, `any_format_rows`,** with M-18. The build fails if it names a row that is not active.
- **`check.py`:** a row of that list does not decide `format_id`. If it is the only cited row, the check accepts `not_stated` and the row's own format. With another row, the other row decides: an interstitial that cites M-01 and M-18 cannot be U-14. M-01 names two formats (display and portal), so the check also accepts `not_stated` there.
- **`SKILL.md`:** `format_id` names what is shown. A row cited for another reason (a payment, targeting, or a row of `any_format_rows`) does not decide it.
- **Two new tests.** The failed answer of case 29 passes the new check.
- **The manifest hash of both skills changes.**
- **`tests/runs/2026-12-23-v0.10.0-format-rows/`, new,** on this build (`268a436a`). Cases 29, `fact-reply-names-a-line`, and `independent-mmp-installs`, three runs each. 9 of 9 first answers passed the check, with no difference from the draft values. Every unit and result agrees. No answer wrote U-14. Case 29: `not_stated` in 3 of 3. The two interstitial cases: `not_stated` in 5 of 6, and U-01 in 1, the one answer that cited M-01. `SKILL.md` names M-01 for an interstitial, but most answers cited only M-18. Condition 4 does not count `format_id`. Not changed. Cost: 0.36 USD.

**The row of the Trophy offer**

Reason: the owner decided the open question of `trophy-2026-12` on 2026-12-23. Three rows could fit, and no test chose between them.

- **Row M-16.** The buyer's reward is a discount or a product: a code or a sample, so a promotion (N-11). The line follows the price basis. While the counter is not stated, the unit is unplaced, as before.
- **`DECISION_TERMS.md` has a new term, "A brand's objective inside play (M-28), and not a reward on a moment that the game already has".** Yes: the brand sets or changes a goal inside play. No: the buyer adds its reward to a moment that the game has without the brand. Place the reward by N-11. Not stated: ask, and with no answer, unplaced. Overwolf unit 9, "achievement rewards built around the buyer's brand", stays M-28.
- **The case** pins the cite M-16 as a draft. Its "Open" table in `expected.md` is now the decision.
- **The manifest hash of both skills changes.**
- **`tests/runs/2026-12-23-v0.10.0-trophy-row/`, new,** on this build (`9eb0dcc2`). Three runs. All 3 first answers passed the check. The unit is unplaced in 3 of 3 runs, because the counter is not stated. No run cites M-16, so each differs from the new draft cite: an unplaced unit cites the reason (SR-price-basis, N-5, N-10), and the price basis makes it unplaced before a row is chosen. Two runs asked whether the moment is one that the game already has: the form's description does not say it, and only a quote does. Not changed. Cost: 0.22 USD.
- **Two corrections after this run.** The Trophy draft no longer pins the cite M-16: the price basis makes the unit unplaced before a row is chosen, and an unplaced unit cites its reason. The form's description now says "a game that the buyer's audience already plays", as the text says, so that the decision term can read it.
- **`tests/cases/reward-moment-buyer-counts/`, new.** A synthetic case, like the Trophy offer, with a discount code, a price per redemption, and the buyer as the counter. It does not use Trophy's name, because it states facts that Trophy did not state. Its draft is Promotions, cite M-16 (SR-price-basis, statement 1). There are now 51 placement cases.
- **`tests/runs/2026-12-23-v0.10.0-trophy-forms/`, new,** on build `9eb0dcc2`. Both cases, three runs each. All 6 first answers passed the check. Trophy: unplaced in 3 of 3, and no run asked about the moment. Two runs marked a judgment call about it. `reward-moment-buyer-counts`: Promotions, cite M-16, in 1 run. Unplaced in 2 runs, after a question: is the moment one that the game already has? The form says "a game that the buyer's audience already plays", which is about the game, not the moment. The term says to ask if the description does not decide it. Condition 4 counts this difference. Cost: 0.34 USD.
- **The objective term no longer asks.** Yes needs a statement in the description that the brand sets or changes a goal inside play. Otherwise the answer is no, and the reward is placed by N-11. The owner chose this on 2026-12-23, after the run above. Overwolf units 7 and 9 say "built around the buyer's brand", so they stay M-28.
- **`tests/runs/2026-12-23-v0.10.0-objective-term/`, new,** on build `c813ff49`. Both cases, three runs each. All 6 first answers passed the check. `reward-moment-buyer-counts`: Promotions, cite M-16, U-11, in 3 of 3, with no question and no judgment call. Trophy: unplaced in 3 of 3, with no question and no judgment call about the moment. The only questions are about the counter and the marks. Cost: 0.29 USD.
- **`tests/runs/2026-12-23-v0.10.0-overwolf-objective/`, new,** on build `c813ff49`. Overwolf, three runs. All 3 first answers passed the check. 12 of 12 units agree, with no difference from the drafts. Units 4, 7, and 9 stay in `no_native_line`. The tournaments (unit 8) stay Experiential. The questions ask only for the formats of units 3, 5, and 6. Cost: 0.31 USD.

## 0.9.1 — 2026-12-13

Reason: seven weaknesses block a 1.0.0 release (no CI, moving instruction numbers, drafts, few runs, one vendor, three unchecked rules, no freeze policy). 0.9.1 builds the tools that remove them. It does not release 1.0.0. No rule, note, check, requirement, scope item, second rule, form step, or mapping row changes. No placement result changes.

**Phase 1: CI**

- **`.github/workflows/ci.yml`, new.** On each push and pull request, with Python 3.9 and the newest stable Python, it runs `scripts/build.sh`. It then fails if `git status --porcelain` shows a changed or new file. Reason: this shows that the generated files in a commit match their sources.
- **No secret, no model call, `contents: read` only.** Reason: a push must not be able to spend money.
- **`tests/README.md` and the pull-request template** no longer say that the repository has no CI.

**Phase 2: fixed instruction IDs (W2)**

- **Each instruction has an ID, `I-1` to `I-23`,** equal to its number in 0.9.0. The numbered list stays. Each item starts with its ID in square brackets. Reason: the numbers moved twice (19, then 21, then 23). A record that cites "instruction 21" is wrong after the next change. An ID does not move.
- **The rules are the rules for all IDs:** never reused, never renumbered, and a new instruction gets the next unused number. A removed instruction is marked "retired" in `data/instructions.yaml`.
- **`data/instructions.yaml`, new.** It lists the IDs and titles. It is separate from `data/mapping.yaml` on purpose: `check.py` reads only the mapping file, so an answer cannot cite an I-ID and pass, and the check does not change.
- **The build** now reads the new file. It checks that the file and the list in `prompt/INSTRUCTIONS.md` match, both ways. `ID_TOKEN` also finds I-IDs. A file that cites an I-ID that does not exist fails the build. `SKILL.md` and `tests/README.md` join the scanned files.
- **Every "instruction N"** in `prompt/INSTRUCTIONS.md`, `forms/OFFER_FORM.md`, `SKILL.md`, and `tests/README.md` is now the ID. `mapping/README.md` (section 7) and `CONTRIBUTING.md` describe the new ID type.
- **The manifest hash changes.** The text that the model reads changes (the IDs in the instructions, the form, and `SKILL.md`). No instruction changes in meaning. Reason for the version 0.9.1, and not 0.10.0: no rule, note, or placement changes. Runs of 0.9.0 are not runs of this build.

- **`scripts/test_check.py`.** The test of the two `answer_example.json` files now sets their version to the current one before it checks them. Reason: those files are not edited, and they name 0.9.0. The test checks the format only.

**Old numbers and new IDs.** Records of 0.7.0, 0.8.0, and 0.9.0 use the numbers of their time. Dated run folders and the files in `tests/cases/` keep them. Use this table to read them.

| Instruction | 0.7.0 | 0.8.0 | 0.9.0 and later | ID |
|---|---|---|---|---|
| Ask for facts before you place | 13 | 13 | 13 | I-13 |
| Never ask which line | 14 | 14 | 14 | I-14 |
| The user's answer is a claim | 15 | 15 | 15 | I-15 |
| If you cannot ask | 16 | 16 | 16 | I-16 |
| Ask about the buyer only | 17 | 17 | 17 | I-17 |
| Record each question that the user answered | 18 | 18 | 18 | I-18 |
| State the split and its source | not present | 19 | 19 | I-19 |
| One answer for one text and one buyer | not present | 20 | 20 | I-20 |
| Show the reading and ask | not present | not present | 21 | I-21 |
| The user corrects what the text says | not present | not present | 22 | I-22 |
| End every answer with these statements | 19 | 21 | 23 | I-23 |

Instructions 1 to 12 kept their numbers: I-1 to I-12. The same number can name two instructions in two versions. For example, "instruction 19" is the end statement in 0.7.0 and the split in 0.8.0 and later. Read the version of the record first.

**Phase 3: the model harness (W4, W5)**

- **`harness/`, new.** It runs the skill against a model through an API. It builds the context from the skill folder, saves the input file and the reading file, sends the reply of the case (or one sentence that says no user is present), runs `check.py`, and sends the errors once. It writes a record of each case run. Reason: few cases have a run on the current version, and a run by hand is slow. See `harness/README.md`.
- **A third path.** A harness run is a third path, beside the skill in a host and the pasted prompt. It does not show that the other two paths give the same answer. `harness/README.md` and each `RESULTS.md` that the harness writes say so.
- **The protocol text** (`harness/protocol.md`) adds no rule and no example. Its hash is in every run.
- **Adapters.** One abstract adapter, a registry, `fake` and `anthropic` written, `openai` and `google` as stubs. The core holds no vendor name. The `anthropic` adapter uses `urllib` and follows the vendor's API reference as read on 2026-12-11. No model identifier and no API version is in the code.
- **Guards.** A dry run by default. Hard limits on calls, calls for each case run (3), output tokens, input size, a token budget, an optional money budget (rates in a local file), a ledger across runs, time, retries (2), failures in a row, and concurrency (default 1). A truncated answer is a recorded failure. A refused value is recorded and stops the run. The key is read from an environment variable and is in no record.
- **Resume.** A run key holds the manifest hash, the protocol hash, the vendor, the model, the sampling values, the case, the input hash, the reply hash, and the repetition. A file is never overwritten.
- **Tests** (`harness/tests/`, 86 tests) cover each guard (a test at the limit and a test below it), resume, the key, a truncated answer, no JSON block, two JSON blocks, the parser of the 31 numbered cases, and the order of the saved files. The build runs them (step 9). They make no network call.
- **No run was made.** The harness has not called any model.

**Phase 4: run comparison and checks of the first message (W5, W6)**

- **`scripts/compare_runs.py`, new.** It compares two or more answers to the same input, with the same reply, on the same build and the same model. It refuses to compare answers whose stamps differ (manifest hash, protocol hash, vendor, model, sampling values, input hash, reply hash). The split, the section and the placed or unplaced state of each part, the line, the route, `result.value` and `failed_step`, the set of cites, the reading status and corrections, and the buyer must be the same. Free text and the order of entries can differ. Entries are matched by their `source` quotes. The output gives, for each case and model, the number of runs, the number of distinct results, and each field that differs. Reason: nothing measured how much two runs of one case differ (W5).
- **Judgment calls.** Their number is not compared. A new optional field of `expected.json`, `judgment_calls` (`source_key`, `gap_words`, `status`), pins one. A run that does not flag a pinned judgment call has a difference. A judgment call that no case pins is listed, with the number of runs that flagged it. `compare_case.py` reads the new field. No pin was added to any case.
- **`scripts/check_first_message.py`, new.** It checks turn 1 of a run against four rules that had no check (W6): no more than three questions (I-13); ask before you place (I-13, I-21); the reading names no line (I-21); and no question offers lines (I-14). The harness runs it on every run, offer or proposed line. (The reading rule applies only where a reading exists.) It reports findings. It does not change the result of `check.py`. The harness runs it and records the findings in `RESULTS.md`.
- **Known misses** (each has a fixture whose name ends in `not_caught`, in `tests/first_message_fixtures/pass/`): a question that asks for two facts counts as one; a question in the prose that is not in the list is not counted; a placement in plain words passes; a seller's own words, and the model's words in quotation marks, are not read, so a line name in them passes; a changed spelling of a line name passes. A capitalized word that is also a line name, such as "Production" at the start of a sentence, is a false finding.
- **The skill in a host has no such check.** The script is not in the skill folder, and a host run does not keep the first message. `tests/README.md` says so.
- **Tests.** `scripts/test_compare_runs.py` (29 tests) and `scripts/test_first_message.py` (7 tests, 17 fixtures). The build runs both.

**Phase 5: coverage report, confirmation worksheet, freeze policy (W1, W3, W4)**

- **`scripts/coverage_report.py`, new.** It writes `tests/COVERAGE.md` and `tests/coverage.json`. Both are generated files. The build runs it. The report has six tables: cases by version; cases by model; expected values (confirmed and draft); IDs (mapping and instruction IDs, the cases that name them, and the runs that cite them); check errors (each error that `check.py` can report, and the fail fixtures that produce it); and agreement between runs. It says at the top that it does not show that a placement is right or that a draft value is right. It has no date, so a second run changes no file. Old run folders have no `stamp.json`. The report reads their version and model from `RESULTS.md` where it can, and writes "not recorded" where it cannot. Reason: W4 (no one could see which cases have a run on the current version).
- **What the first report shows.** No case has a run on 0.9.1. Of the check errors that `check.py` builds from fixed text, many have no fail fixture. No expected value is confirmed except the ones that were confirmed before.
- **`scripts/confirm_queue.py`, new.** It writes `tests/CONFIRM_QUEUE.md`, a generated worksheet for the owner. For each draft value it shows the case, the value, and what each recorded harness run on the current version gave for it. Values with the most runs in agreement come first. It never changes an `expected.json` file. `CONTRIBUTING.md` says that only the owner sets `"status": "confirmed"`, and how. Reason: W3 (most expected values are drafts).
- **Draft expected values for the 31 numbered cases.** Each has a file beside it, such as `tests/cases/01-retailer-gaming-hub.expected.json`, with the values that its "Expected result" section states. Every value is a draft. The 31 case files are not changed. Where the section allows two results, the value is a list. Case 16 (outside the test) has no value: `compare_case.py` cannot check that section.
- **`STABILITY.md`, new.** A proposal for the owner. What 1.0.0 freezes; which changes can alter a placement and which cannot; the conditions for 1.0.0, each with a number that the owner sets and the coverage table that shows it; and how an answer of an earlier version can fail the check of a later one. It sets no number and does not set the version to 1.0.0.
- **`CONTRIBUTING.md` and the pull-request template** list the new generated files, and say that only the owner confirms a value.
- **Tests.** `scripts/test_coverage.py` (18 tests). The build runs both scripts before the tests.

**Phase 5b: sign-in token for the harness**

- **`adapter_options.auth_scheme`.** `"x-api-key"` (the default) or `"bearer"`. With `"bearer"`, the `anthropic` adapter sends `Authorization: Bearer <token>` and no `x-api-key`. Source: the vendor's reference, which says that raw HTTP with a sign-in token uses the Bearer header.
- **`credential_command`.** A new config field: a command, as a list, that prints the credential. The harness runs it once, with `--execute` only. It uses no shell. A dry run never runs it. The output stays in memory. No file, log, or error message holds it. A failed command gives an error with the exit code and no output. The core holds no vendor name: the config names the command (for the owner: `ant auth print-credentials --access-token`).
- **Config rule.** Set `api_key_env` or `credential_command`, not both.
- **No refresh.** A sign-in token expires. If it expires in a run, the call fails with an `auth` error and the run stops. Run the command again with `--resume`.
- **Tests.** Five in `harness/tests/test_anthropic_adapter.py` and four in `harness/tests/test_harness.py`.

**Phase 5c: two changes to the run comparison, after the smoke run**

- **Reason.** The first harness run (`tests/runs/2026-12-11-v0.9.1-smoke/`) showed that the comparer flagged differences that are not differences, and hid the kind of difference that matters. It did not change any run folder.
- **Buyer by role.** `buyer` is free text. "Your brand" and "The brand addressed as \"you\"" now count as one value, "the brand addressed". "not stated" is a second value. A name is compared as text. A name that has only generic words ("brand", "company", "advertiser", "client") cannot be told apart. Test: `test_buyer_the_advertiser_and_the_company_are_not_told_apart_not_caught`.
- **A proposed-line part is matched by its `line`,** and by the text of `item` only if it has no line. Before, any new wording of `item` looked like a new part, and a different split gave a long list of fields. Now a different split shows as a part that is present in one run and absent in the other.
- **No change to what must match.** The fields that the prompt lists are the same. Only the matching key and the buyer value changed.
- **What the smoke run showed** (not a change): in case 09, one run split the proposal into display, video, and audio, and the other made one part with the words "Each unit goes in the line of its own format" in `line`. `check.py` passed both. Case 08 differs in the same way. This may need a decision from the owner on `check.py`. It is not changed here.

**Phase 5d: `check.py` checks the name of a line**

- **Reason.** The smoke run (case 09, second repetition) placed a part on the "line" `Each unit goes in the line of its own format`. `check.py` passed it. It read `line` only as a non-empty string. The owner chose to close this gap in the check.
- **The new error.** For each placed item, `line` must be the line of a mapping row, or the part of that name before ", by" (for example `Sponsorship` for `Sponsorship, by parts`). The check ignores case and outer spaces. `No native line` is not a line for an item: it has its own section. The message is `items[N]: 'line' '<value>' is not a line in data/mapping.yaml. Use the name of a line from the mapping, or mark the item unplaced with a reason.`
- **A judgment call does not excuse it.** The second repetition of case 09 had a judgment call for its item. An exception for judgment calls would have let it pass. If no line fits, the item is unplaced, with a reason.
- **This changes a check,** which the change prompt does not allow without the owner. The owner asked for it. It changes `check.py`, which the model reads, so the manifest hash changes. Version stays 0.9.1 because 0.9.1 is not released.
- **Effect on earlier answers.** An answer of an earlier version, or one made by hand, can fail this check if its `line` is not a mapping name. `tests/cases/overwolf-2026-11/answer_example.json` has one: `Targeting on the carrying line` (the mapping name is `That line's targeting`). The file is not edited. `scripts/test_check.py` accepts that one error for that one file, and a second test fails if the file changes. No dated run folder is re-checked.
- **Fixtures.** Three fail fixtures (`fail_line_not_in_mapping`, `fail_line_not_in_mapping_even_with_judgment_call`, `fail_line_is_no_native_line`) and two pass fixtures. One pass fixture is a known miss: `pass_line_wrong_for_the_row_cited_not_caught`. A line that is in the mapping but wrong for the row that the item cites (Video, with M-01) passes. The pass fixture `pass_proposed_line_with_judgment_call` and the helper in `scripts/test_check.py` now use `Display`, because they used the invented name `Each unit in its own line`.
- **`SKILL.md`, step 6.** One sentence: the `line` of a placed item is the name of a line in `data/mapping.yaml`, as the row writes it, and an item with no fitting line name is unplaced with a reason. It adds no rule. It says what the new error asks for, so that the model does not need a correction round. It changes text that the model reads.
- **Known cost.** A model that paraphrases a line name now gets one correction round. Reading the run records will show how often.

**Phase 5e: the Agreement table groups runs by build**

- **Reason.** After the second smoke run, the table held runs of two builds (two manifest hashes) in one group, and refused all of them. A change to `check.py` or `SKILL.md` changes what the model reads, so runs of different builds must not be compared.
- **Change.** `scripts/coverage_report.py` groups the runs by case, model, and the first 8 characters of the manifest hash. The table has a new column, "Build". A build with one run has no row. A test uses a temporary folder with three stamps.
- **Runs.** `tests/runs/2026-12-11-v0.9.1-smoke/` (build `c055e527`) and `tests/runs/2026-12-11-v0.9.1-smoke-2/` (build `50ea2abe`, with the line check and the sentence in `SKILL.md`). Each has 6 case runs.

**Phase 6: a second measure of agreement, and the numbers of `STABILITY.md`**

- **Reason.** The strict measure (every compared field matches in every run) cannot gate 1.0.0. One extra part or one different quote makes a whole group differ, and each new run adds a chance to differ. In the two smoke runs, 0 of 6 groups agreed. The owner asked for a second measure.
- **Part agreement.** `scripts/compare_runs.py` has `part_agreement()`. A part is an entry that any run lists, or the result of a proposed line. It agrees if every run lists it with the same section, the same placement (placed or unplaced), the same line, and the same route. A part that one run lacks does not agree. The coverage report (Table 6) has a column "Parts that agree" and a total, and `compare_runs.py` prints the same for each group. On the two smoke runs: 24 of 41 parts (59%).
- **Known limit.** A part is named by its quote. If two runs quote different words for the same part, the measure counts two parts that do not agree. A part that moves between sections counts twice. Test: `test_the_quote_of_a_part_is_its_name_not_caught`.
- **The strict measure stays** in the table, as "Result". It does not gate.
- **`STABILITY.md`.** The owner set the numbers on 2026-12-11, and the file shows them: a quiet period of 14 days; 3 runs for each case and model; the model `claude-sonnet-5-5`, with no second vendor because the adapters for other vendors are stubs; agreement of 80% of parts, with 3 runs for each group; 100% of the values that a case uses to compare, and 80% of all values, confirmed; 95% of runs pass the check; no demand for a fixture for every error, or for a case for every ID; a new mapping row is a minor change; a change that makes a 1.x answer fail a later 1.x check is a major change. Claude wrote the values into the file and did not choose them. No value was set to `confirmed`.
- **No change** to the rule, a note, a check, an instruction, or the text that the model reads. The manifest hash does not change.

**Phase 7: part agreement for proposed lines, after the stratified run**

- **Reason.** The stratified run (`tests/runs/2026-12-11-v0.9.1-stratified/`) gave case 20 a score of 1 of 10 parts, though all three runs gave the same result and the same line for each item. The models sometimes add a `source` quote to a proposed-line item and sometimes do not. The measure named a part by its quote, so the same placement looked like a different part.
- **Change.** In a proposed line, a part is always matched by its `line`, and the quotes of the split are not compared (the quote is optional there). Offers still match by quote. This changes `part_agreement()` and also the strict comparison, in `scripts/compare_runs.py`. Tests: 3 new.
- **The result is reported apart.** Table 6 has a column "Proposed-line result": "same" if the result (value and failed step) is the same in every run, and "differs" if not. In every proposed-line group on the current build, the result is the same.
- **Totals for each build.** Table 6 gives the share of parts for each build, as well as for all rows.
- **Effect on the numbers.** Case 20: 4 of 4. Case 11: 2 of 2. Build `50ea2abe`: 25 of 45 parts (56%). No run folder changed.
- **Known limit.** An offer part is still named by its quote. Two runs that quote different words for the same part count as two parts that do not agree (case 16: 0 of 2).

**Phase 8: part agreement for offers matches quotes by overlap**

- **Reason.** In the stratified run, the runs of `16-publisher-pays-brand`, `past-buy-no-label`, and `reply-moves-a-row` gave the same section, placement, and line for each part. They cut the quoted sentence at different points ("You can have a display banner on the home screen of the game" and "a display banner on the home screen of the game"; a final full stop or none). The measure named a part by its exact quote, so it counted these as parts that do not agree.
- **Change.** In an offer, `part_agreement()` matches parts across runs, in the same section, when one quote holds the other (after the same changes as the check, and without the marks at the ends). The shorter quote needs 8 characters or more. An entry joins the first group that has no entry from its own run. A proposed line is matched by its line, as in phase 7. The strict comparison is not changed: it still uses exact quotes.
- **Known limits.** The match is greedy and depends on the order of the runs. A part whose quote holds the quote of another part can be taken for that part. Test: `test_overlapping_quotes_of_two_parts_can_be_taken_for_one_not_caught`.
- **A real difference remains** in `14-offsite-retail-media`. In one of three runs, the targeting part went to "Display or video, by format". The other two runs put it on "That line's targeting". This is a difference in the placement, and the measure reports it.

**Phase 9: draft items for case 09**

- **Reason.** Case 09 is a proposal that names only a label. Four of five runs on the current build placed the usual units (display, video, audio) and flagged the gap as a judgment call. One run left the item unplaced. The owner chose the first answer on 2026-12-11. The form already says it (see the correction below), so the choice is recorded as an expected value, not as a new rule.
- **Change.** `tests/cases/09-mobile-gaming-line.expected.json` has three draft items, found by the words "display", "video", and "audio" in the item text, with the lines Display, Video, and Audio. The file is mine (phase 5), not one of the files that the change prompt protects. The `.md` file of the case is not changed. Every value is a draft, and the owner confirms it.
- **Effect.** `compare_case.py` finds no difference in 5 of the 7 recorded runs of case 09. It finds three differences in each of the other two: the run on the first build with an invented line, and the run on the second build with one unplaced item. The strict and part measures are not changed.
- **Not changed:** no rule, no instruction, no check.
- **Correction.** An earlier note in the work on this version said that the rules do not cover a proposal that names only a label. That was wrong. `forms/PROPOSED_LINE_FORM.md` says: "A proposed line that only names a label has no parts in the text. Its units come from the mapping (F-1). The `source` field is then optional." Step F-1 says that a line named for a venue or an audience, "such as a gaming line or a mobile-gaming line", holds units that already have lines, and to place each unit in its own line. The unplaced run did not follow the form. I-19 ("Do not place a part that the text does not state") can seem to say the opposite, and the form does not say which one wins.

**Phase 10: a proposal that names only a label**

- **Reason.** Step F-1 of the proposed-line form says to place each unit of a label such as a mobile-gaming line in its own line. I-19 says not to place a part that the text does not state, and did not mention the form. In case 09, 2 of 6 runs on the previous build left the item unplaced. The owner asked for this change.
- **Change.** One sentence, after "Do not place a part that the text does not state.", in I-19 (`prompt/INSTRUCTIONS.md`) and in step 4 of `SKILL.md`: a proposal that only names a label has no parts in the text; its units come from the mapping (F-1), and they are placed; the gap is a judgment call; the formats are asked under what to confirm. The form is not changed.
- **It changes the text that the model reads,** so the manifest hash changes. Runs on the new build are not comparable with earlier runs. The quiet period of `STABILITY.md` starts again.
- **First run.** `tests/runs/2026-12-12-v0.9.1-label-only/`: cases 08 and 09, three times each. All three runs of case 09 placed display, video, and audio. Two of them also listed formats that the proposal does not name.
- **Open.** The text does not say which units a label holds. A model can still pick different units.

**Phase 11: condition 4, and drafts of the unit list and the answer schema**

- **Condition 4 of `STABILITY.md` is redefined.** It now gates on placement: of the units that every run lists, 95% get the same section, placement, line, and route; and the result of each proposed line is the same in every run. A group with no unit in common fails. Which units a run lists is reported and does not gate, because a schema check is planned for that. Reason: the old measure mixed the two, and could not pass. No table of the coverage report shows the new measure yet. It needs unit IDs in the answers. The owner set both values.
- **The freeze list** (section 1 of `STABILITY.md`) names the unit list and the answer schema, both drafts today.
- **`mapping/UNIT_LIST_DRAFT.md`.** A proposal: formats and price bases with IDs, entries that are not a format, and what a mobile-gaming label holds. Nothing reads it.
- **`schema/answer.schema.draft.json`.** A draft JSON Schema of the current answer format, with two proposed fields that are optional. Nothing reads it. `check.py` stays the authority.

**CI runner.** The workflow runs on `ubuntu-24.04`. The newest runner, `ubuntu-latest`, has no Python 3.9, so the 3.9 job failed.

**Departures from the change prompt, and additions to it**

- **The version is 0.9.1.** The owner chose it in phase 0. The changes to the text that the model reads are the instruction IDs only. No placement is meant to change.
- **One branch for each phase.** The prompt asked for one commit for each phase, on one new branch. The owner asked for separate branches. Phase 1 starts from `main`. Each later phase starts from the one before, because it needs its files.
- **Instruction IDs live in `data/instructions.yaml`,** not in `data/mapping.yaml`. Reason: `check.py` reads the mapping file, so an answer could cite an I-ID and pass. The owner agreed in phase 0. `check.py` is unchanged.
- **Files under `tests/cases/` keep the old instruction numbers.** The prompt forbids a change to them. The changelog table maps the old numbers.
- **A test of `scripts/test_check.py` changed.** It now sets the version of the two `answer_example.json` files to the current one. Reason: those files name 0.9.0 and are not edited.
- **Files for a harness run.** A case run has its own folder with many files (`harness/<case>/rep-<n>/`), not one flat file for each case, as in older run folders. Reason: each case run has more than ten files.
- **The first-message check runs on every harness run,** offers and proposed lines. The prompt says each offer run. The rules of I-13 and I-14 apply to both. The rule about the reading applies only where a reading exists.
- **`compare_case.py` reads a `result` value** (for a proposed line), in addition to `judgment_calls`. Reason: the draft values of the proposed-line cases (08 to 12, 20 to 23, 25, 27 to 30) are results. Without it, they could not be checked.
- **The protocol text says where the confirm request goes:** the questions list does not hold it. The owner agreed in phase 0.
- **A sign-in token in place of a key.** The owner asked for it after phase 5 (see Phase 5b). The prompt named an environment variable for the key only.
- **The harness counts a retry as a call** against `max_calls`. The prompt did not say.
- **`compare_runs.py` compares final answers by default** (the corrected answer, if there is one). `--first` compares the first answers.
- **No pinned judgment call was added.** The new field exists only in tests.
- **No model run was made.** Phase 6 prints the plan for a smoke run. It does not use `--execute`.

## 0.9.0 — 2026-12-08

Reason: in 0.8.0 the model states its split, and `check.py` compares the split with the input. The script does not show that the reading is right. A part can be listed as a term. A past buy can be read as an offer. Rules cannot name every wording that a seller can use.

Evidence from the 0.8.0 runs (`tests/runs/2026-12-08-v0.8.0*/`):

- Two runs of the Overwolf input read "Ads can be triggered by in-game moments" in two ways: a part, and a term. Both passed the check.
- The T-Mobile run listed the words about what the sponsor gets as context. The check passed.
- Runs recorded questions that they could not ask in `clarifications`, with `source: "user"`. Other runs left the list empty.

**Design decision.** The model proposes its reading. The user confirms or corrects it. Then the model places. The user corrects what the text says. The user never chooses a line.

The rule's two sentences do not change. No reading note, check, requirement, scope item, second rule, form step, or mapping row changes. No ID is added, renumbered, or reused.

**Change A: the confirm step**

- **Instruction 21, new. Show the reading and ask.** For an offer. A table: exact words, one kind, and a "not sure" mark. Kinds: `offered`, `other_payer`, `past_buy`, `term`, `claim`, `context`, `instruction`. It goes in the same message as the fact round.
- **Instruction 22, new. The user corrects what the text says, never a line.**
- **Instruction 21 ("End every answer") is now instruction 23.** For an offer, it also states the reading status.
- **Instructions 13, 16, and 18.** `clarifications` holds only the questions that the user answered. A question that was not asked, or that got no answer, goes under "what to confirm".
- **No more than three questions about facts** (instruction 13), and only when the answer can change where a part goes. No question repeats the table. Every other open fact goes under "what to confirm". This also changes the fact round of 0.7.0. Reason: a run on a package of seven sentences showed a nine-row table and ten questions, and the user answered about two. No script checks the limit.
- **Unanswered questions are not listed again** in the answer that the user reads (instruction 18). Reason: the same run listed them twice.
- **Reported counts of a past buy** (offer form): a count or a result that the text reports for a part means `produces_reported_counts` is `yes`. Reason: the same run wrote "no" for 30,000 reported hours.
- **A removed part is listed** (instruction 22). If a correction changes a part to a term, a claim, context, or an instruction, the answer lists it under "what to confirm". `check.py` reports an error if no `to_confirm` entry holds the words of the correction. Reason: a user could remove an awkward part with little trace.
- **Offer form:** one new form rule. **Glossary:** a new term, reading.
- **`SKILL.md`.** Workflow step 4 now states the split and saves the reading. Step 5 is the one round of questions. Two new sections say what the two files hold and what the check of the reading shows.

**Change B: answer format and check script**

- **`reading`, new required field for an offer:** `status` (`confirmed`, `corrected`, or `not_confirmed`) and `corrections`. Each correction has `quote`, `was`, `now`, and `by`.
- **`check.py ... --reading <reading-file>`.** New errors: a bad row in the reading file; an entry or a row that does not agree, with no correction; a status that does not fit the list of corrections. Without the comparison, the script prints `The answer was not compared with a proposed reading.` The exit code does not change because of this line.
- A row and an entry agree when they share words and the kind fits the place of the entry. `outside_the_test` fits `offered` and `other_payer`.

**What the new checks do not show:** that the user saw the reading, that the file was written before the question, that a confirmed reading is right, or that the user made a recorded correction. A merge or a split of rows of one kind passes without a correction. A pass fixture, `pass_reading_wrong_but_confirmed_not_caught`, records one of these limits.

**Change C: tests**

- **`tests/run_check_tests.py`.** The field `_reading` gives a fixture its reading file. A new fail fixture for the reading must print one error only.
- **Check fixtures.** Every old offer fixture has the new field `reading`. Each old fail fixture prints the same errors as in 0.8.0. There are six new pass fixtures and thirteen new fail fixtures. The total goes from 46 to 65. One old pass fixture no longer records a question with no answer.
- **Cases with a scripted reply:** `past-buy-no-label`, `past-buy-offered-again`, `reply-names-a-line`, `reply-moves-a-row`, and `reply-removes-a-part`. Every expected value is a draft.
- **`scripts/compare_case.py`.** A new key, `source_key`: words of the input in the entry's `source`. The Overwolf expected values use it for the two case studies and the challenges. No expected value changes.
- The release commit records no model run. The first three reply cases were run once after it: `tests/runs/2026-12-08-v0.9.0/`. Those runs led to the change to `clarifications` and to the fourth case. Four cases were then run once, outside the project: `tests/runs/2026-12-08-v0.9.0-clean/`. The owner then ran the input of `reply-removes-a-part`, which led to the limit on questions. All five cases were run once after that change: `tests/runs/2026-12-08-v0.9.0-three-questions/`.

**Departures from the change prompt, and additions to it**

- **`was` can be `none`.** It is for words that no row held, when the user points them out. `now` cannot be `none`, so a correction cannot remove words.
- **More errors than the three in the prompt:** a missing or badly formed `reading`; a correction with a quote that is not in the input; a correction whose `was` is not in the reading file; and a correction that the answer does not hold. Reason: without them, a record of a change could be false.
- **A change from a fact answer is a correction.** If the user names the buyer and rows change, the answer records them. Without this, the check would fail a correct answer.
- **On a conflict, the answer uses the correction** and lists the conflict. The prompt said to state both, and did not say which one the answer places.
- **A past buy with no "case study" label** has the kind `past_buy` too (instruction 21).
- **The words about a past buy that is offered again** have the kind `offered`, with its results (instruction 21). Without this, one run could list the old buy as not bought and another could not.
- **Five reply cases.** The prompt asked for two cases and one more reply. A folder holds one `reply.md`. The fourth case was added because no run of the first three had a correction. The fifth holds the input of the owner's run.
- **The limit of three questions, and the two rules with it,** are not in the prompt. The owner approved them after the owner's run.
- **Questions with no answer also stay out of `clarifications`.** The prompt named only questions that were not asked. The first runs recorded unanswered questions with `source: "user"`.
- **The removed-part rule** was an open decision of the prompt. The owner approved it after the first runs.
- **One more limit is stated:** that the user made a recorded correction.

**Existing results that this version can change.** An offer run now stops to ask before it places. No mapping result changes. An answer from 0.8.x does not pass the check, because of the new required field. This is a minor version for that reason.

## 0.8.0 — 2026-12-08

Reason: no rule said how to split an offer into items. Workflow step 5 of 0.7.0 said only "Split an offer into items." The answer did not hold the input text, so `check.py` could not compare the items with the text that the user submitted. Every check was for one item at a time. Thus an error in the split passed all checks.

A review on 2026-12-07 gave `check.py` six answers to fixture 07 (six parts in the offer). Each answer had a wrong split. All six passed. The author of this change made six such answers again before the edit, and all six passed 0.7.0.

| Wrong split | 0.7.0 check | 0.8.0 check, with `--input` |
|---|---|---|
| `items` is an empty list | Passed | Fails |
| One of six parts placed, five dropped | Passed | **Passes on fixture 07.** All six parts are in one sentence. It fails when the dropped parts are in other sentences or list items. |
| An item that the offer never names | Passed | Fails if its quote is not in the input. It passes if the answer attaches words of the input to it. |
| The same item text twice, in two different lines | Passed | Fails |
| The same item text in `items` and in `not_bought` | Passed | Fails |
| Five parts merged into one item with one line | Passed | Passes |

The recorded 0.7.0 runs show the same gap. In `twitch-winter-drops-2026-12`, the run gave four entries and `answer_example.json` gives five. `compare_case.py` reported 0 differences. This version does not force the fifth entry: an answer can list its words as context.

A second gap: the answer format holds one `input_type`, one `buyer`, and one `result`. No rule said what to do when the user submits more than one text.

**Design decision.** The script does not find the parts. A unit is a format plus its price basis, and sellers often do not state the price basis. The model declares its split, with the exact words of the input for each part. The script validates the declaration against the input. It does not split.

The rule's two sentences do not change. No reading note, check, requirement, scope item, second rule, form step, or mapping row changes. No ID is added, renumbered, or reused. Each change and its reason:

**Change A: the split rule**

- **Instruction 19, new. State the split and its source.** List every part before you place, with the exact words of the input. Keep apart the parts that the seller names separately. A merge or a split that differs from the seller's names is a judgment call. List the text that is not a part. Reason: gap 1.
- **Instruction 20, new. One answer for one text and one buyer.** Reason: gap 2.
- **Instruction 13.** One more fact to ask for: whether the material is one text or more than one.
- **Instruction 19 ("End every answer") is now instruction 21.** `SKILL.md` says so.
- **Offer form.** Part 1 shows the source of each part and the text that is not a part. Parts 1 to 6 keep their numbers. New form rules match instructions 19 and 20. The filled example has a source column.
- **Proposed-line form.** A proposed line that only names a label has no parts in the text, so `source` is optional.
- **Glossary.** Two new terms: part and source. Reason: the form used "part" with no definition.

**Change B: answer format and check script**

- **`source`, new.** On every entry of `items`, `no_native_line`, `outside_the_test`, and `not_bought`. Required for an offer. Optional for a proposed line, but checked when present.
- **`not_a_part`, new.** Required for an offer. Each entry has `from`, an optional `to`, and `reason`.
- **`clarifications[].fact`.** A new value: `inputs`.
- **`check.py <answer-file> --input <input-file>`.** With the input, a pass names the first 12 characters of the SHA-256 of the file. Without it, the script says that the split was not checked, and the exit code does not change.
- **New errors.** An offer with no entry; no `source` or a bad one; a quote that is not in the input or is shorter than four characters; the same `item` text twice; a bad `not_a_part`; a sentence of the input that is not covered.
- **`SKILL.md`.** A first rule for more than one text. A new workflow step 5, "State the split"; steps 5 to 9 are now steps 6 to 10. The input text is saved to a file and given to the check. The last part of every answer now says whether the split was checked.

**What the new checks do not show:** that the granularity of the split is right, that a quote supports its item, that every part is listed, or that the reason of a `not_a_part` entry is right.

**Departures from the change prompt, and additions to it**

- **A third limit is stated.** The change prompt named two things that the checks do not show. This version also says that a part can be missing from a sentence that one quote covers. Reason: the table above. A new pass fixture, `pass_split_dropped_parts_in_one_sentence_not_caught`, records it.
- **A quote can hold a price.** The "No prices" check does not read `source`, `from`, or `to`. Reason: a quote must be exact, and an offer can state a price. Without this, a sentence that states a price could not be covered. The offer form and `SKILL.md` say to write "[amount]" in place of the price when the quote is shown to the user.
- **`from` and `to` also need four characters.** The change prompt set this minimum for a quote, and listed it as an error for `source` only.
- **A range with more than one match.** If `from` or `to` occurs more than once, the shortest range counts. The change prompt did not say.
- **List markers** include the bullet character `•`, because pasted text often uses it.

**Change C: tests**

- **`tests/run_check_tests.py`.** The field `_input` gives a fixture its input text. A pass fixture must also print the right line about the split.
- **Check fixtures.** Every offer fixture has `source`, `not_a_part`, and `_input`. Each fail fixture prints the same errors as in 0.7.0. One message differs, because the list of facts now holds `inputs`. There are six new pass fixtures and ten new fail fixtures. The total goes from 30 to 46.
- **`scripts/test_check.py`.** New tests for the split, the command line, and the examples in the repository.
- **Answer examples** of `overwolf-2026-11` and `twitch-winter-drops-2026-12`: `source`, `not_a_part`, and the new version. No placement changes in the release commit. Change D, below, then changes the Overwolf example.
- **New cases** `prose-offer-parts` and `two-texts-one-message`. Every expected value is a draft.
- The release commit records no model run. A later commit records the runs in `tests/runs/2026-12-08-v0.8.0/`.

**Change D: after the model runs**

- **Overwolf case studies.** The owner decided that a past buy in a seller's case study is not bought by this buyer (N-12, S-6.7). The 0.8.0 run read it this way. The expected result and the answer example placed the two cases. Now both are under `not_bought`. The example has a new entry for the challenges that Overwolf sells, and no brand study entry, because the text sells none.
- **New case `overlay-counted-installs`.** The Epic case study was the Overwolf test of N-10, and it is no longer placed. This case tests the same point with an offer. It has not had a model run.
- **`scripts/compare_case.py`.** It checked only the first entry that held a key, and "line is not performance" passed on a part with no line. Two confirmed Overwolf values passed that way. It now checks every matching entry, a new field `item_not` leaves an entry out, and `line_not` on a part not bought is a difference.
- **Case studies.** Instruction 19, the offer form, and workflow step 5 now say that a past buy in a seller's case study is not bought, and that a reported result alone is not a part. Reason: no text said so, and another run could read it in a different way. No number or ID changes. The nine recorded runs of 2026-12-08 were made before this change.
- **A past buy that is offered again** is placed. Reason: without this sentence, a seller's offer to renew a brand's own past buy could be read as not bought. No model run tests this sentence.

**Existing results that this version can change.** The expected result of the Overwolf case changes (Change D). No mapping result changes. An answer from 0.7.x does not pass the check, because of the new required fields. This is a minor version for that reason.

## 0.7.0 — 2026-12-04

Reason: a run of 0.6.1 on a Twitch post (Winter Drops Fest 2026, presented by T-Mobile) found three gaps.

1. The text holds payments by three parties: a sponsor, game publishers, and viewers. The forms assume one seller and one buyer. S-6.1 says the test applies to each payment the brand makes, but no step asks which brand, and who pays for each part.
2. Parts that the buyer does not pay for have no place in the answer. They are not unplaced, because no unit or price basis is missing. The run put them under `outside_the_test` with S-6.1. No rule states that reading.
3. The skill asks one question only: offer or proposed line. It has no rule for questions about facts, and no record of the answers.

The rule's two sentences do not change. No mapping row changes. No ID is renumbered or reused. A new reading note and a new scope item can change answers, so this is a minor version. Each change and its reason:

**Change A: the buyer and the payers**

- **Glossary.** Two new terms. The buyer is the brand whose plan the answer is written for. An answer has one buyer. The payer is the party that pays for a part. One text can hold parts with different payers. Reason: the forms used "buyer" and "brand" with no definition, and had no word for the other parties that pay.
- **Reading note 12 (N-12), new.** More than one payer. Name the buyer first, then the payer of each part. Place only the parts that the buyer pays for (S-6.1). List every other part as not bought (S-6.7). The same text can give a different answer for a different buyer. If the text addresses one brand as "you" and names no other payer, that brand is the buyer. Reason: gap 1.
- **Scope item 7 (S-6.7), new.** Parts the buyer does not pay for. Such a part is not placed in the buyer's plan, and it is not "unplaced." List it as not bought, and name its payer. If it produces counts that a seller reports to the buyer, say so. Those counts are media engagement (C-3.2). The part is placed when the test is applied for its own payer. Reason: gap 2.
- **S-6.7, last sentence: "Money paid to the brand stays outside the test (S-6.2)."** This sentence was not in the change prompt. A review before the edit found that S-6.7 and S-6.2 both applied to fixture 16, where a publisher pays the brand. The two give different answers. The owner chose to keep S-6.2 first. Fixture 16 does not change. The offer form and `SKILL.md` say the same.
- **Reading note 11 (N-11).** A new bullet: a reward that the buyer does not pay for, grant, or brand is not a thing the buyer buys. List it under S-6.7. It is not a promotion (M-16) and not a brand's presence inside play (M-27). Reason: the run had no place for rewards that other parties give.
- **Offer form.** A Buyer line above part 1. A new part 6, "What this buyer does not buy." Parts 1 to 5 keep their numbers. New form rules match N-12 and S-6.7. The filled example has a Buyer line, a question about the buyer under part 4, and part 6 with "None."
- **Proposed-line form.** A proposed line needs no buyer. If the text names payments by more than one party, apply N-12.

**Change B: the fact round**

- **Instructions 13 to 18, new.** Ask for facts before you place, in one round. Ask only for a fact that a placement depends on and the input does not state. Never ask which line an item goes in, and never offer lines to choose from. The user's answer is a claim. It does not replace the seller's text. If you cannot ask, or the user does not answer, write "not stated" and list the question under "what to confirm." Ask about the buyer only when the text names more than one party that pays, or addresses no party as the buyer. Record every question and answer. Reason: gap 3.
- **Instruction 13 ("End every answer") is now instruction 19.** `SKILL.md` says so.
- **`SKILL.md`.** A new workflow step 4 for the buyer (N-12) and the fact round. Steps 4 to 8 are now steps 5 to 9. The answer shows six parts for an offer. The answer format, the field table, the list of check errors, and the version change.

**Change C: answer format and check script**

- **`buyer` and `buyer_source`, new.** Required for an offer. `buyer_source` is `input`, `user`, or `assumed`. If the buyer is assumed or "not stated", `to_confirm` must not be empty.
- **`not_bought`, new.** Required for an offer. Each entry has `item`, `payer`, `produces_reported_counts`, and `cite`. `cite` must include S-6.7.
- **`clarifications`, new.** Required for every answer. Each entry has `fact`, `question`, `answer`, and `source`. `fact` is one of ten named facts. `source` is `user`.
- **Check script.** It checks each of these rules. A `judgment_calls` entry can name an item in `not_bought`. A field whose name starts with `_` is still ignored.
- **`scripts/compare_case.py`.** It also searches `not_bought`. An expected `line` of `"not_bought"` matches an entry found there.

**Change D: tests**

- **Check fixtures.** Every existing fixture has the new required fields. Each fail fixture still fails for the same reason. One new pass fixture and six new fail fixtures cover the new fields. `scripts/test_check.py` has new tests for each rule.
- **`overwolf-2026-11/answer_example.json`.** The new fields: buyer "not stated", source `assumed`, an empty `not_bought` and `clarifications`, and a question about the buyer under `to_confirm`. The version is 0.7.0. No placement changes.
- **New case `twitch-winter-drops-2026-12`,** buyer T-Mobile, with `input.md`, `source.md`, `expected.md`, `expected.json`, and `answer_example.json`. Every expected value is a draft.
- **New case `twitch-winter-drops-publisher-view`,** a synthetic control: the same text, with a game publisher as the buyer. The pair shows one text with two buyers.

**Existing results that this version can change.** No mapping result changes. An answer from 0.6.x does not pass the check, because of the new required fields. Fixtures 01 to 31 keep their expected results, and each addresses one buyer as "you" or names none. In fixture 16 the publisher pays the brand. That stays outside the test (S-6.2).

## 0.6.1 — 2026-12-03

Reason: the test is no longer meant only for planners. It will be used in media audits. This is a name change only.

- **Name.** "The planner's line test" is now the Media Line Test. The short form "the line test" does not change.
- **Slug.** `media-line-test` replaces `planners-line-test` in the skill folder, the skill name, the zip names, the manifest, the plugin manifests, and the repository address.
- **README.** A new title and subtitle. The audience wording no longer names planners as the only reader. The citation example names this version. A line states the former name.
- **No change** to the rule, the reading notes, the checks, the forms, the mapping results, or any ID. In the rule, only the heading changes.

## 0.6.0 — 2026-11-23

Reason: a run of 0.5.2 on an Overwolf offer found three gaps, and two weaknesses in the process. Overwolf serves ads in its own overlay, on top of games that other companies run. The glossary defined the host as "the party that runs the venue," so the run took Overwolf as the host of one party's venue, and the count of Fortnite installs by Overwolf looked like a count by "a party that is not the host" (N-5). That defeats the purpose of the rule. The run also placed a brand's challenge by judgment, and it did not say so. The change to the definition of "host" can change results, so this is a minor version. Each change and its reason:

**Change A: the definition of host**

- **Glossary.** The host is any party that runs the venue, serves or sells the ad, or is paid on the buy. A venue can have more than one host. A count by any host is a host count. The entries for price basis, currency, outcome, and verifier say "a host."
- **Reading note 10 (N-10), new.** More than one host. Where the rule asks for "a party that is not the host," the party must be none of the hosts. It applies to the currency, outcomes, the verifier, and the performance exception.
- **Citations of N-10** in N-3, N-5, N-9, C-3.1, C-3.2, the in-practice row of section 5, F-1, F-3, the offer form, the contributing guide, and the "Propose a boundary" template.
- **Mapping.** A note under the table: M-02 sold on top of another party's game has two hosts.

**Change B: a brand's objectives inside play**

- **M-28, new.** A brand's objectives inside play: challenges, quests, or achievement goals. No native line. M-27 is not widened. The mapping README (new section 3a) and the offer form say that M-28 is treated like M-27: it goes under `no_native_line`, it reports its route, and engagement counts are media engagement. A reward given only to players who take part is a second change, and it breaks R-1. Step F-1 and instruction 4 name M-28 next to M-27.

**Change C: rewards**

- **Reading note 11 (N-11), new.** Rewards. An unbranded reward for a standard unit is a term. A branded reward item granted inside play is a separate thing bought (M-27). A code or an entry is a promotion (M-16). A price counted on the time or access that a reward grants applies N-9. Every answer lists who grants the reward. "Rewards" is added to the terms in N-2 and in the glossary.

**Change D: judgment calls**

- **`judgment_calls`, new required answer field.** Each entry has `item`, `gap`, `reading`, and `cite`. New instruction 12, a fifth part of the offer form, and a list in the proposed-line form.
- **Check script.** The field is required. Every cite must exist and be active. A placed item or a `no_native_line` entry that cites no mapping row needs a judgment call with the same `item`.

**Change E: required fields for the terms that decide results**

- **`hosts`, `counter`, `price_basis`, `exposed_population`, new.** When each is required is in `SKILL.md`. New instruction 11. The check script reports an item placed in performance on a count by a host or with no stated counter, and a currency route counted by a host.
- The check script ignores fields whose names start with `_`.

**Change F: tests**

- `tests/run_check_tests.py` and `tests/check_fixtures/` (pass and fail). The build runs the runner.
- Five placement cases, each with `input.md` and `expected.md` (read by a person), and `scripts/compare_case.py`. Only four load-bearing values are pinned in `expected.json`, in two cases. Every expected value is `draft`. The case `overwolf-2026-11` also has `source.md` and `answer_example.json`.
- The ID pattern in `scripts/build.py` now reads reading notes of two digits. Before, `N-10` would not have been checked.
- Instruction 11 of the instructions is now instruction 13. `SKILL.md` says so.

**Existing results that the new definition of host can change.** The glossary now counts any party that serves the ad, sells it, or is paid on the buy as a host. A count by such a party is not an outside count.

- **M-18** (install offers, offerwalls, shoppable links). Performance holds only if the counter is none of the hosts. A seller that counts its own installs is a host. The placement can change.
- **M-06 and SR-price-basis** (a playable bought per install), and **fixture 06**. The input does not name the counter. Performance now needs a counter that is none of the hosts. The expected result of fixture 06 has a note.
- **M-19** (promoted listings, by price basis). The same condition applies if the price basis is an outcome. Fixture 19 does not change, because its price basis is not stated.
- **N-5, N-9, F-1, and F-3**, where they read "a party that is not the host." The result changes only where the counter is a second host, such as the seller of an overlay on top of another party's game.
- **Fixtures 12, 27, 28, and 30** name an independent counter or verifier. Their results do not change. A counter or verifier paid on the buy is now a host, and these inputs do not say who pays the firm. A planner should confirm that.
- **No change:** M-01 to M-05, M-07 to M-17, M-20 to M-27 (M-02 gets a note only); fixtures 01 to 05, 07 to 11, 13 to 18, 20 to 26, 29, and 31. In 29 and 31, the advertiser counts. The advertiser is the buyer, not a host. In 11, 25, and 26, a host already counts.

A check of 0.5.x answers: the check script now requires `judgment_calls`, so an answer from 0.5.x does not pass.

## 0.5.2 — 2026-11-23

Reason: to close a gap that three models showed on fixture 29 in runs of 0.5.1. One model placed the unit in performance. One stopped at F-1 and asked for the format. One used note 9 to say that a booked appointment is "not a standard price basis," sent the unit to step 2, and returned Not a boundary. The text did not say that an outcome price basis places a unit in performance whatever its format. Each change and its reason:

- **Reading note 9 (N-9).** New sentences: a price counted on an outcome on the buyer's side, by a party that is not the host, is the performance price basis. It places the unit in performance, whatever the format. Note 9 does not apply. The performance line is defined by its price basis (applied cases), so the format does not decide.
- **Proposed-line form, step 1 (F-1).** The exception for a different price basis now has an exception of its own, with the same rule and the same citation (notes 5 and 9).
- **Offer form.** The same exception to the exception, for an offer. The offer form had the same gap, but no fixture showed it.

- **Fixtures.** New fixture 31 covers an offer priced on an outcome. The expected results of fixtures 27 and 28 no longer list the placement of the standard units. The input of each fixture did not state their format, models placed or hedged on it, and the result does not depend on it. The results of 27 and 28 do not change.

R-1 to R-4 do not change. No expected result of fixtures 01 to 26 changes, and the results of 27 to 30 do not change. Fixture 06 stays Placed. Fixtures 25 and 26 stay at step 2, because a player-minute is not an outcome. Fixtures 27 and 28 are not affected, because a follow-up in the seller's own chat is not an outcome counted by another party.

## 0.5.1 — 2026-11-23

Reason: to close a gap that three models showed on fixture 27 in runs of 0.5.0. All three returned "A boundary on paper" for a holdout that removes the ad slot. They read "no unit" as "no brand," so they took R-1 as met. The new paragraph in C-3.2 put the slot inside the seller's surface, but the models did not connect it to R-1. This is a change to a check, so it is a minor change in kind. It adds one sentence, so it is released as a patch of 0.5.0. Each change and its reason:

- **Check 3.2 (C-3.2).** One sentence added after the paragraph on the unbranded twin: a control that removes the slot or the unit changes the surface, is not a twin, and breaks R-1. R-1 to R-4 do not change.

No expected result of fixtures 01 to 30 changes. Fixture 22 is the closest case, and it already fails R-1.

## 0.5.0 — 2026-11-23

Reason: to close three defects in the rule's text and one gap in the skill. A seeded test used an AI-assistant ad offer. Its unit was billed per "qualified continuation," an event that the seller produces and counts in its own chat. Its control group had the ad slot removed. Three models returned "A boundary on paper." The text did not say why a comparison is needed, so models filled the gap with "a randomized holdout is a valid control." This is a change to a reading note and a check, so it is a minor change. Each change and its reason:

- **Reading note 5 (N-5).** The note said "Only a comparison supports a price for response." Read literally, this also rejected the performance line, which prices actions with no comparison. Performance stayed only because existing lines are not re-examined (rule, section 5). New units then faced a stricter bar than existing lines. The note now says that a count of an outcome on the buyer's side, counted by a party that is not the host, supports a price for that outcome. It does not show that the brand caused the outcome. Only a comparison supports a price for the brand's effect. The use of N-5 to limit an exposure price does not change (cases 12 and 21, and the worked cases).
- **Check 3.2 (C-3.2).** A new first paragraph says why a comparison is needed: the seller produces the event on its own surface and counts it. It defines the seller's surface as everything the seller supplies, including the slot. It says that an outcome on the buyer's side, counted by a party that is not the host, needs no comparison.
- **Check 3.1 (C-3.1).** New text for a single seller. One seller is enough on paper when the proposal defines the event, a party that is not the host counts it, and any other seller can count the same event the same way. In practice, the exchange check needs a second seller.
- **R-1 does not change.** R-1 already says that the surface is the same and that only the brand changes. Once C-3.2 says what the seller's surface is, R-1 decides the case of a removed slot. The slot case is in the worked cases and in two fixtures, not in R-1. R-1 to R-4 are unchanged.
- **Proposed-line form, step 3 (F-3).** One sentence added to the currency route: a single seller can pass on paper if the conditions in C-3.1 are met. The record route does not change.
- **Glossary.** New term: outcome.
- **Mapping README, section 1.** An item sold on another label is placed by the rule, the reading notes, and the forms. Before, the skill had no fallback where no row fit, and a model could mark a standard unit "unplaced: no row." The README says the skill applies the rule outside gaming.
- **Skill, `SKILL.md`, step 4.** If no row fits, place the item by the first sentence of the rule, and cite the notes and F-1. Do not mark an item unplaced only because no row fits. The version strings are 0.5.0.
- **Worked cases.** Two new hypothetical cases: a sponsored unit in an AI answer priced per follow-up, with no slot in the control (Not a boundary), and the same with the runner-up in the slot (A boundary on paper). The "Immersive media" section says that a runner-up advertiser in the same slot is another design that meets R-1.
- **Fixtures.** Four new fixtures (27 to 30) cover a holdout that removes the slot, a runner-up control, an outcome price with no comparison, and a single seller with an independent count.
- **Issue template.** "Propose a boundary" asks a sole seller whether the definition is open to other sellers.

No existing expected result changes. Each of fixtures 01 to 26 was checked against the new text. Cases 11, 12, 20, 21, 25, and 26, which use N-5, C-3.1, or N-9, give the same result.

## 0.4.3 — 2026-11-23

Reason: ChatGPT rejected the 0.4.2 plugin zip, because `.codex-plugin/plugin.json` had no `author`. The rule, the reading notes, the checks, the forms, and every mapping result do not change. Each change and its reason:

- **Plugin manifests.** Both `plugin.json` files now have `author`, `homepage`, `repository`, and `keywords`. ChatGPT reports one missing field at a time, so the build now adds the other common fields at once.

## 0.4.2 — 2026-11-23

Reason: ChatGPT rejected the 0.4.1 plugin zip, because `.codex-plugin/plugin.json` had no `interface` object. The rule, the reading notes, the checks, the forms, and every mapping result do not change. Each change and its reason:

- **Plugin manifest.** `.codex-plugin/plugin.json` now has an `interface` object with `displayName`, `shortDescription`, `longDescription`, `developerName`, `category`, and `capabilities`. `.claude-plugin/plugin.json` does not have it.
- **Zip names.** The two zips now say what they are for: `planners-line-test-<version>-claude-skill.zip` (Claude.ai) and `planners-line-test-<version>-chatgpt-plugin.zip` (ChatGPT). Before, one was `<version>.zip` and one was `<version>-plugin.zip`.

## 0.4.1 — 2026-11-23

Reason: ChatGPT rejected the Claude.ai zip. It needs a plugin layout with `skills/*/SKILL.md` or a plugin manifest. The rule, the reading notes, the checks, the forms, and every mapping result do not change. Each change and its reason:

- **Build.** `scripts/build.sh` now also writes `dist/planners-line-test-<version>-plugin.zip`. It holds the same skill files under `skills/planners-line-test/`, with `plugin.json` in `.codex-plugin/` and `.claude-plugin/`. The Claude.ai zip does not change.
- **README.** New section for ChatGPT and other hosts that load plugins.

## 0.4.0 — 2026-11-22

Reason: to package the line test as an Agent Skill that runs on hosted platforms with no backend, and to let an answer cite a stable ID. The rule, the reading notes, the checks, the scope section, the forms, and every mapping result do not change. The way answers cite changes, and contributors now edit a data file. So this is a minor change. Each change and its reason:

- **IDs (new).** Every mapping row (M-01 to M-27), reading note (N-1 to N-9), check (C-3.1 to C-3.3), comparison requirement (R-1 to R-4), scope item (S-6.1 to S-6.6), second rule (SR-...), and proposed-line form step (F-1 to F-5) has an ID. A free-text citation can be read two ways. An ID cannot. IDs are never reused and never renumbered. The mapping README (section 7) and CONTRIBUTING say so.
- **`data/mapping.yaml` (new).** It is the source of the mapping table and lists every ID. `mapping/MAPPING.md` renders the table from it, with a new first column, "ID." The rows are the same as in 0.3.0. The build checks that the IDs in the data file match the IDs in the source text.
- **Skill (new): `skill/planners-line-test/`.** It holds `SKILL.md`, generated copies of the source files, the data file, a manifest with a SHA-256 hash of each file, and `scripts/check.py`. The script checks the format of an answer and finds no error of fact. A zip of the folder is attached to each release, so an answer can be compared with a public run of the same version.
- **Build.** `scripts/build.sh` builds the table, the prompt, the skill folder, the manifest, and the zip, and runs the tests of the check script. `scripts/build-prompt.sh` stays and runs the same build, so older instructions still work. `scripts/test_check.py` is new.
- **Citation instructions.** The prompt instructions, the offer form, and the proposed-line form now say to cite by ID. The filled example in the offer form cites IDs. The text of every result is unchanged.
- **Fixtures.** The fixtures and their expected results do not change. A citation now matches by name or by ID (tests/README.md).
- **Glossary.** New terms: skill and ID.
- **Mapping README.** The sections are not renumbered. The new section on IDs is section 7.

## 0.3.0 — 2026-11-21

Reason: to close a gap that the seeded pressure test of 2026-11-21 found. A seller can sell a standard display unit and count the price on a time measure, such as a player-minute. The step 1 exception named only "an attention measure." The exception was in the proposed-line form only. Two fresh judges gave two different results for the same facts: one placed the unit in display, and one placed it as a brand's presence inside play. This is a change to the reading notes, so it is a minor change. Each change and its reason:

- **Reading note 9 (new).** A price counted on a measure other than the format's own price basis claims a new price basis, whatever the measure is. The unit is then not placed by the first sentence. The second sentence applies. A score that only adds to a unit stays a property of the delivery (note 2). Note 7 already said that the same unit needs the same price basis. Note 6 did not say whether a plain statement of a different price basis meets the burden. Note 9 says it does not.
- **Proposed-line form, step 1.** The exception now says "a measure ... such as attention or time" and cites note 9. It also says to name the format and say that the price basis differs.
- **Offer form.** A new rule says the same for an offer. It also says not to move a standard creative in a slot to "a brand's presence inside play" because of its price basis.
- **Mapping, section "Three places for a brand's presence inside play."** One paragraph says that a standard creative in a slot is not a brand's presence, even if the seller leaves out the format or prices it on another measure.
- **Worked cases.** New hypothetical case: a display unit priced on time.
- **Fixtures.** Two new fixtures (25 and 26) cover a proposed line and an offer. No existing expected result changes.
- **Fixture inputs 11 and 12.** The input of fixture 11 did not say that it is a proposed line, so a judge could take it for an offer. It now begins "We propose a line built on". The input of fixture 12 said that an event is "defined in the proposal" but did not define it, so a judge could not pass it. It now defines one event that differs from the published viewable impression: a branded object is rendered on a player's screen at ten metres or less, with no minimum pixel share and no minimum time. Both gave the same result on 0.2.2 and 0.3.0 before the change, so 0.3.0 did not cause either problem. The expected results do not change.

This change follows "reading B": a different price basis means a different unit. The repo owner confirmed this choice on 2026-11-21. The other choice, "reading A", keeps display as the default and puts the price basis under "what to confirm." The cross-model check of the two S1 proposals has not run. If other models split, review this change.

## 0.2.2 — 2026-11-21

Reason: to fix two fixtures (08 and 09) that failed on the prompt in 0.1.3 and in 0.2.1. A proposal for a line named for a venue or an audience, such as "a gaming line" or "a mobile-gaming line", names no unit. The form stopped at step 2 and returned Not a boundary. The form now says that such a line holds units that already have lines, and each unit is Placed in its own line. A brand's presence inside play is the exception, and it goes to step 2. No change to the rule, a note, a mapping row, or a fixture's expected result.

## 0.2.1 — 2026-11-20

Reason: to record the repo owner's decision on reading note 8 for the final intrinsic in-game guidelines. The conditions that the final version adds (screen coverage, angle, occlusion) adapt the display price basis to the venue. They do not define a different event. The mapping text and the intrinsic worked case now say so. No change to the rule, a note, a row, a form, or a fixture's expected result.

## 0.2.0 — 2026-11-20

Reason: to fix cases that the test, as written in 0.1.3, gets wrong or does not cover. The test now reads two things: the format and the price basis. Every other part of a deal is a term, compared within the line. This is a minor change, because it changes how the rule is read. The rule's two sentences do not change. Each change and its reason:

- **Reading note 2.** A unit is now a format plus its price basis. Before, it included terms and currency. That was too strict, and it let a term alone look like a new unit. Deal terms are now compared within the line.
- **Reading note 6.** The burden is now to show a change in the price basis. It follows from note 2.
- **Reading notes 7 and 8 (new).** Note 7 says when two units are the same unit, so a seller cannot claim a new unit from a difference in size, placement, or context. Note 8 says that a measurement standard written for one venue does not create a new price basis unless it defines a different event.
- **Requirement 1 of the comparison check.** A reward given only where the brand appears is a second change. Before, requirement 1 covered this only by implication.
- **Section 5 of the rule.** It now says that the test does not re-examine existing lines that are organized by route or by data, and does not accept a new line on that basis. It also says that law can stop a route in practice.
- **Section 6 of the rule, Scope (new).** The test did not say how to treat money paid to the brand, payment in kind, owned surfaces, collaborations with no media buy, or a commitment made before units are named. It also did not say that each payment is placed by what it buys.
- **Mapping: retail row.** The row is split in two. A retailer's offsite media is display or video bought with the retailer's data. The data is targeting, so the item does not belong in retail media.
- **Mapping: licensing row.** The row is replaced by four rows. One row held several deal structures with different payments. Each now goes to its own line.
- **Mapping: new row for promoted listings in a platform's catalog.** The row had no place before.
- **Mapping: presence row.** Its description now includes a brand's products or marks placed in game content.
- **Mapping: playable ad row and its second rule.** "Terms of the buy" is now "price basis of the buy." Under note 2, the price basis decides this item, and terms do not.
- **Mapping README.** The "Test, direct" label now says the same format on the same price basis. Two second rules are new: payments, not deal names, and payment in kind. The targeting second rule now also covers the offsite retail row.
- **Glossary.** New definition of unit. New entry for price basis. New definition of terms. Currency is unchanged.
- **Other files.** CONTRIBUTING, the mapping-row issue template, the prompt instructions, and the offer form used the old definition of a unit. They now match note 2. The instructions and the offer form also allow a scope item as a citation.
- **Worked cases.** New cases: the performance line, a gaming attention line, a cross-media line priced on attention, and intrinsic in-game display. The CTV case now gives the price basis as the reason the unit changed.
- **Wording of the record route (note 3 and the glossary).** "Terms written in the order" is now "Conditions written in the order". The glossary says terms do not change the unit, and the record states the unit. One word had two meanings. No result changes.
- **Proposed-line form, step 1.** A proposal that counts its price on an attention measure in place of the format's own price basis claims a new price basis (notes 2 and 6). It goes to step 2. Without this, the form placed a cross-media attention line by format, and fixture 21 failed.
- **Mapping README and mapping text: source lines.** A final version of the intrinsic in-game guidelines (August 2022) is public. It adds conditions to the viewable impression. The two files now say so. The two sentences that said no final version was read now say that this was true when they were first written. The mapping's result is unchanged, and the note 8 question is marked open.
- **Fixtures.** Eleven new fixtures (14 to 24) cover the new notes, the scope section, and the new rows. Fixture 06 now names the renamed second rule. Its expected result is unchanged.

## 0.1.3 — 2026-11-20

Reason: to say in the header of `prompt/PROMPT.md` where the offer or the proposed line goes. The header now says to paste it after the prompt, marked with a label. No change to the rule, a note, a row, or a form.

## 0.1.2 — 2026-11-19

Reason: to make `prompt/PROMPT.md` usable on its own. The mapping text no longer points to files that the prompt does not include. The instructions now say that the register is not included. The build script no longer writes repository paths into the prompt. No change to the rule, a note, or a row's result.

## 0.1.1 — 2026-11-19

Reason: to state in the README that this repository, at a tagged version, is the only authoritative text, and to say how to cite a version. No change to the rule, a note, a row, or a form.

## 0.1.0 — 2026-11-19

First version. Reason: to publish the rule, the reading notes, the mapping for items sold as gaming, the two forms, the paste-ready prompt, the test fixtures, and the boundary register.
