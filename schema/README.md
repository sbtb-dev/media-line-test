# Answer schema: a draft

**Status: a draft for the owner.** `answer.schema.draft.json` is a JSON Schema (2020-12) for one answer of 0.9.1. The skill, `check.py`, and the build do not read it. `check.py` stays the authority.

**Proposed fields.** `format_id` and `price_basis_id` take values from [the unit list draft](../mapping/UNIT_LIST_DRAFT.md). They are optional here. No answer holds them yet. A later change to the answer format would require them.

**Tested.** 141 saved answers that pass `check.py` are valid under the schema. 18 of the 49 fail fixtures are rejected by it. The test used a small validator for the keywords of this file, not a full JSON Schema library.

**What the schema cannot express.** Only `check.py` finds these:

- that an ID exists and is not retired;
- that a `line` is a line of the mapping;
- that a quote is in the input, and that every sentence is covered;
- the comparison with the reading file and the corrections;
- the rules that depend on a cited ID, such as when `hosts` and `counter` are required;
- that a counter is not a host;
- that no field holds a price.
