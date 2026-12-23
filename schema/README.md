# Answer schema: a draft

**Status: a draft for the owner.** `answer.schema.draft.json` is a JSON Schema (2020-12) for one answer of 0.10.0. The skill and `check.py` do not read it. `check.py` stays the authority. The build checks that its ID lists are those of [the unit list](../mapping/UNIT_LIST.md), and a test checks that its fields for questions are those of `check.py`.

**Tested.** With a full JSON Schema library, all 19 pass fixtures of `check.py` and the example in `SKILL.md` are valid under the schema. The schema rejects 19 of the 62 fail fixtures. Only `check.py` finds the other errors.

**What the schema cannot express.** Only `check.py` finds these:

- that an ID exists and is not retired;
- that a `line` is a line of the mapping;
- that a unit has only one entry;
- the comparison with the checked form: the units, the buyer, the hosts, the counter, the price basis, the payer, the format, and the questions;
- the rules that depend on a cited ID, such as when `hosts` and `counter` are required;
- that a counter is not a host;
- that no field holds a price.

# Input form schema: a draft

**Status: a draft, new in 0.10.0.** The owner accepted the fields on 2026-12-15. `input_form.schema.draft.json` is a JSON Schema (2020-12) for the form that the skill takes as its only input. [forms/INPUT_FORM.md](../forms/INPUT_FORM.md) lists the fields. `scripts/check_form.py` is the authority. It does not read this schema. A test fails if the fields, the required fields, or the fixed values of the two differ.

**Tested.** The four examples in `forms/examples/` are valid under the schema, and the plain text and the JSON of each example hold the same data.
