# Stability: a proposal for 1.0.0

**This file is a proposal.** It sets no version. Version 1.0.0 is not released and has no release-candidate tag. The owner set the numbers on 2026-12-11, and two more items on 2026-12-16 (all marked **Set by the owner**). The owner also decided on 2026-12-15 that the skill takes a filled form as its only input. Claude wrote all of them into this file. Claude did not choose them. Where the owner has not set a value, the file says **owner to set**.

The aim: after 1.0.0, a user can rely on the same result from the same filled [input form](forms/INPUT_FORM.md). The aim does not cover the step from a seller's text to a form (section 5). Three minor versions in five days (0.7.0, 0.8.0, 0.9.0) show why this needs a written rule.

## 1. What 1.0.0 freezes

A frozen item changes only in a new major version, or in a minor version with the reason in the changelog (see section 2).

| Frozen | Where |
|---|---|
| The rule, both sentences | `line-test/RULE.md` |
| The reading notes, the checks, the requirements, the scope items | `line-test/RULE.md` |
| The decision terms: the test for each term that decides a result | `line-test/DECISION_TERMS.md` |
| The mapping: the list of lines, each row's line, unit, and comparison basis, and the second rules | `data/mapping.yaml`, `mapping/` |
| The input form: its fields, which are required, the values they take, and its two formats (plain text and JSON). | `forms/INPUT_FORM.md` |
| The input form schema. A draft today. | `schema/input_form.schema.draft.json` |
| The errors of the form check: what `check_form.py` rejects, and what it accepts. Also what it writes in the checked form: the IDs, the units of a label, and no quotes. | `scripts/check_form.py`, copied into the skill |
| The two answer forms and their steps | `forms/OFFER_FORM.md`, `forms/PROPOSED_LINE_FORM.md` |
| The instructions of the skill and their IDs (I-) | `prompt/INSTRUCTIONS.md`, `data/instructions.yaml` |
| The answer format | `skill/media-line-test/SKILL.md`, "Answer format" |
| The errors of `check.py`: what it rejects, and what it accepts | `skill/media-line-test/scripts/check.py` |
| The unit list: each format and price basis with its ID, the other words for each, and what each label holds. | `data/units.yaml`, shown in `mapping/UNIT_LIST.md` |
| The answer schema: its fields, which are required, and the values they take. A draft today. | `schema/answer.schema.draft.json` |
| The IDs. An ID is never reused, never renumbered, and keeps its meaning. | `mapping/README.md`, section 7 |

**Not frozen: the helper skill, `media-line-form`.** It has its own version, its own instruction IDs (H-), and its own check (`check_draft.py`). It can change without a new version of the skill. It contains copies of `check_form.py`, the field list of the input form, the glossary, and the unit list. Those sources are in the table above, or they follow section 2.

**The reading is not on this list.** Before 0.10.0, the skill read a seller's text, split it into parts, and asked the user to confirm. 0.10.0 removed that work from the skill before the freeze, because a removal after the freeze is a major change.

## 2. Which changes can alter a placement

**These can alter a placement.** They need a reason in the changelog, and a new run of the cases (section 3):

- A change to the rule, a note, a check, a requirement, a scope item, or a second rule.
- A change to a mapping row's line, unit, or comparison basis, or to the list of lines.
- **A new mapping row.** Before 1.0.0, a new row is a patch (see `CHANGELOG.md`). A new row can move an item that had no row, so it can alter a placement. For 1.0.0, a new row is a minor change. **Set by the owner:** yes.
- A change to a form step, an instruction, or a step of `SKILL.md`.
- A change to the answer format or to an error of `check.py`.
- A change to a field of the input form, to an error of `check_form.py`, or to what it writes in the checked form.
- A change to the unit list: a format, a price basis, an other word, or what a label holds. The form check turns a word into an ID before the model reads the form. Example: "packaging space" gave a wrong format in case 17 until 0.10.0 removed it. A new other word is a minor change, as a new row is. **Set by the owner:** yes.
- A change to a test in `line-test/DECISION_TERMS.md`.
- A change to a definition in `GLOSSARY.md` that changes how a term is read.

**These cannot alter a placement.** They are patches:

- A fix of a spelling or a typo that does not change the meaning of a sentence.
- A change to the build, the CI workflow, the harness, or the tests.
- A change to the helper skill only. It changes the version of the helper, not the version of the skill.
- A new test case, a new fixture, a new run record, or a new expected value.
- A change to a generated report: `tests/COVERAGE.md`, `tests/coverage.json`, `tests/CONFIRM_QUEUE.md`.
- A change to `README.md`, `WHY.md`, or `CONTRIBUTING.md` that does not change a rule.

**When to stop changing the text before 1.0.0.** The owner set this on 2026-12-17. The text of the rule, the tests, the mapping, and the steps changes only if a result that condition 4 counts differs between runs, or if the owner finds a wrong result. A judgment call alone is not a reason. New kinds of offers will always appear, and "unplaced" and the judgment call are the correct answers for them.

If you are not sure which list a change belongs to, treat it as a change that can alter a placement.

## 3. Conditions for 1.0.0

Each condition has a number that the owner sets. Each links to the table of the [coverage report](tests/COVERAGE.md) that shows it. The report is generated. A table shows a count. It does not show that a placement is right.

**The release build.** Conditions 2, 4, and 6 count the runs of one build only. A build is the manifest hash of the skill folder. One version can have many builds before its release. The files of the skill name the version, so the change of `VERSION` to 1.0.0 also makes a new build. The runs that count are made after that change, and before the release tag. Every other change of a skill file comes before the runs too, such as the status line of `forms/INPUT_FORM.md` ("The format can change before 1.0.0").

**The path of the runs.** The runs use the two-run path only: the skill gets a filled form, and nothing from the conversation that made the form. Each case is a placement case in `tests/cases/`.

| # | Condition | Number | Shown by |
|---|---|---|---|
| 1 | **A quiet period.** No change that can alter a placement (section 2) for this many days before the release. | **Set by the owner:** 14 days | No table. The changelog shows it. |
| 2 | **Every case run on the release build.** Each placement case has at least this many runs on the release build, on each listed model. The cases of the helper do not count. | **Set by the owner:** 3 runs for each case and listed model | [Table 1, cases by version](tests/COVERAGE.md#1-cases-by-version): the column "Mark" is empty for every case. [Table 2](tests/COVERAGE.md#2-cases-by-model), column "Runs on this build", gives the runs for each model. |
| 3 | **The listed models.** The models on which the runs are made. Each is a model from a different vendor, or the owner says why not. | **Set by the owner:** `claude-sonnet-5-5`. No second vendor, because the `openai` and `google` adapters are stubs (`harness/README.md`). The owner may add `claude-opus-5-5`. | [Table 2, cases by model](tests/COVERAGE.md#2-cases-by-model) |
| 4 | **Placement agreement.** For each case and listed model with 3 or more runs on the release build. **Placement:** match the units by their number in the form. Count the share that every run puts in the same section, placement, line, and route. The total over all groups counts. **Result:** for a proposed line, the result and the failed step are the same in every run. | **Set by the owner:** 95 % for placement; every proposed-line group for the result | [Table 6, agreement](tests/COVERAGE.md#6-agreement), the line "For condition 4, this build". |
| 5 | **The share of confirmed values.** The share of expected values that the owner has confirmed. | **Set by the owner:** 100 % of the values that a case uses to compare, and at least 80 % of all values | [Table 3, expected values](tests/COVERAGE.md#3-expected-values) |
| 6 | **The check passes.** The share of runs that pass `check.py` after the one correction round. | **Set by the owner:** 95 % | [Table 2, cases by model](tests/COVERAGE.md#2-cases-by-model), column "Passed on this build" |
| 7 | **Every check error has a fixture.** Optional. Each error that `check.py` can report has a fail fixture, or the owner accepts the gap. | **Set by the owner:** no, the gap is accepted. A new or changed error needs a fixture. Each error of `check_form.py` has one: a test fails if one is missing. | [Table 5, check errors](tests/COVERAGE.md#5-check-errors) |
| 8 | **Every ID is named by a case.** Optional. Each active ID is named by the expected values of at least one case, or the owner accepts the gap. | **Set by the owner:** no | [Table 4, IDs](tests/COVERAGE.md#4-ids) |

**What 0.10.0 changed in condition 4.** The form gives every run the same units, and `check.py` rejects an answer that omits one. So the floor (a group with no unit in common) and the listing (units that only some runs list) are removed. The 95 % and the rule for the result stay.

**The forms are part of the evidence.** Claude drafted the forms of the cases. The owner reviews them with [tests/FORM_REVIEW.md](tests/FORM_REVIEW.md) before the runs that count. A changed form is a changed input, so the earlier runs of that case do not count.

A model's answer is not a record. A run that agrees with a draft value does not show that the value is right. The owner confirms values with the worksheet [tests/CONFIRM_QUEUE.md](tests/CONFIRM_QUEUE.md).

## 4. An earlier answer can fail a later check

A change to the answer format or to an error of `check.py` can make an answer from an earlier version fail the check of a later version. The answer was right under the rules of its time.

- Do not edit an old answer or a dated record to make it pass.
- The changelog says so in the entry of the change: which errors are new, and which answers they affect.
- A record names the version that it ran on. Use the check of that version to test it.
- 0.10.0 is an example. Its answer format changed with the input form. No answer saved from an earlier version passes its check. Use the check at tag v0.9.1 for those answers.
- After 1.0.0, a change that makes an answer of 1.x fail the check of a later 1.x version is a major change. **Set by the owner:** yes.
- After 1.0.0, a change that makes a form that passed the form check of 1.x fail the form check of a later 1.x version is a major change. **Set by the owner:** yes.

## 5. What 1.0.0 does not cover

- **The helper.** Its cases (`tests/helper_cases/`) do not gate 1.0.0. They are to be measured and reported. No tool runs the helper against a model yet, so there is no measurement today.
- **The light chain.** A user can run the helper and then the skill in one conversation. This is a convenience. **It is not tested for 1.0.0.** The seller's text is then in the conversation and could change a placement. The answer says: "The seller's text was in this conversation."
- **The step from a text to a form.** Two people, or two runs of the helper, can make different forms from one text. Different forms can give different placements. The person who submits the form is responsible for its units and facts.
- **The pasted prompt and the skill in a host.** The runs for the conditions are harness runs. A harness run does not show that the other two paths give the same answer (`harness/README.md`).

## 6. What this file does not do

It does not set the version to 1.0.0. It does not show that any placement is right.
