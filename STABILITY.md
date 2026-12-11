# Stability: a proposal for 1.0.0

**This file is a proposal for the owner.** It sets no version. Version 1.0.0 is not released and has no release-candidate tag. Every number in this file is marked **owner to set**. The owner decides each one.

The aim: after 1.0.0, a user can rely on the same result from the same text. Three minor versions in five days (0.7.0, 0.8.0, 0.9.0) show why this needs a written rule.

## 1. What 1.0.0 freezes

A frozen item changes only in a new major version, or in a minor version with the reason in the changelog (see section 2).

| Frozen | Where |
|---|---|
| The rule, both sentences | `line-test/RULE.md` |
| The reading notes, the checks, the requirements, the scope items | `line-test/RULE.md` |
| The mapping: each row's line, unit, and comparison basis, and the second rules | `data/mapping.yaml`, `mapping/` |
| The two forms and their steps | `forms/` |
| The instructions and their IDs | `prompt/INSTRUCTIONS.md`, `data/instructions.yaml` |
| The answer format | `skill/media-line-test/SKILL.md`, "Answer format" |
| The errors of `check.py`: what it rejects, and what it accepts | `skill/media-line-test/scripts/check.py` |
| The IDs. An ID is never reused, never renumbered, and keeps its meaning. | `mapping/README.md`, section 7 |

## 2. Which changes can alter a placement

**These can alter a placement.** They need a reason in the changelog, and a new run of the cases (section 3):

- A change to the rule, a note, a check, a requirement, a scope item, or a second rule.
- A change to a mapping row's line, unit, or comparison basis.
- **A new mapping row.** Before 1.0.0, a new row is a patch (see `CHANGELOG.md`). A new row can move an item that had no row, so it can alter a placement. Proposed for 1.0.0: a new row is a minor change. **Owner to set:** yes or no.
- A change to a form step, an instruction, or a step of `SKILL.md`.
- A change to the answer format or to an error of `check.py`.
- A change to a definition in `GLOSSARY.md` that changes how a term is read.

**These cannot alter a placement.** They are patches:

- A fix of a spelling or a typo that does not change the meaning of a sentence.
- A change to the build, the CI workflow, the harness, or the tests.
- A new test case, a new fixture, a new run record, or a new expected value.
- A change to a generated report: `tests/COVERAGE.md`, `tests/coverage.json`, `tests/CONFIRM_QUEUE.md`.
- A change to `README.md`, `WHY.md`, or `CONTRIBUTING.md` that does not change a rule.

If you are not sure which list a change belongs to, treat it as a change that can alter a placement.

## 3. Conditions for 1.0.0

Each condition has a number that the owner sets. Each links to the table of the [coverage report](tests/COVERAGE.md) that shows it. The report is generated. A table shows a count. It does not show that a placement is right.

| # | Condition | Number | Shown by |
|---|---|---|---|
| 1 | **A quiet period.** No change that can alter a placement (section 2) for this many days before the release. | **Owner to set:** __ days | No table. The changelog shows it. |
| 2 | **Every case run on the release build.** Each case has at least this many runs on the version that is released, on each listed model. | **Owner to set:** __ runs | [Table 1, cases by version](tests/COVERAGE.md#1-cases-by-version): no case is marked "NO RUN ON CURRENT VERSION". [Table 2](tests/COVERAGE.md#2-cases-by-model) gives the runs for each model. |
| 3 | **The listed models.** The models on which the runs are made. Each is a model from a different vendor, or the owner says why not. | **Owner to list:** __ | [Table 2, cases by model](tests/COVERAGE.md#2-cases-by-model) |
| 4 | **The agreement rate.** For each case and listed model with at least this many runs, the share of groups that the run comparison reports as "agree". | **Owner to set:** __ runs for each group, __ % of groups | [Table 6, agreement](tests/COVERAGE.md#6-agreement) |
| 5 | **The share of confirmed values.** The share of expected values that the owner has confirmed. | **Owner to set:** __ % | [Table 3, expected values](tests/COVERAGE.md#3-expected-values) |
| 6 | **The check passes.** The share of runs that pass `check.py` after the one correction round. | **Owner to set:** __ % | [Table 2, cases by model](tests/COVERAGE.md#2-cases-by-model) |
| 7 | **Every check error has a fixture.** Optional. Each error that `check.py` can report has a fail fixture, or the owner accepts the gap. | **Owner to set:** yes or no | [Table 5, check errors](tests/COVERAGE.md#5-check-errors) |
| 8 | **Every ID is named by a case.** Optional. Each active ID is named by the expected values of at least one case, or the owner accepts the gap. | **Owner to set:** yes or no | [Table 4, IDs](tests/COVERAGE.md#4-ids) |

A model's answer is not a record. A run that agrees with a draft value does not show that the value is right. The owner confirms values with the worksheet [tests/CONFIRM_QUEUE.md](tests/CONFIRM_QUEUE.md).

## 4. An earlier answer can fail a later check

A change to the answer format or to an error of `check.py` can make an answer from an earlier version fail the check of a later version. The answer was right under the rules of its time.

- Do not edit an old answer or a dated record to make it pass.
- The changelog says so in the entry of the change: which errors are new, and which answers they affect.
- A record names the version that it ran on. Use the check of that version to test it.
- After 1.0.0, a change that makes an answer of 1.x fail the check of a later 1.x version is a major change. **Owner to set:** yes or no.

## 5. What this file does not do

It does not set the version to 1.0.0. It does not choose any number. It does not show that any placement is right.
