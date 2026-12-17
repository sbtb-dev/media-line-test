# Media Line Test

**Which line, and what to compare it with.**

The Media Line Test, applied to gaming media.

A neutral reference for media plans. It answers one question: can this thing be a line in a media plan, and if so, which one?

The test is general. Gaming media is the first thing it is applied to.

Version: see [VERSION](VERSION). Maintained by the repo owner. License: CC BY 4.0.

The repo owner maintains this test and also stewards one boundary in the register. That boundary is listed on the same terms as any other.

## The rule

> Each format goes in the line where the brand buys the same unit from every other seller. A new line earns its place only when being in it predicts the unit, the terms, and the return.

The first sentence answers a price problem. The second sentence answers a proof problem. Read [the rule and its notes](line-test/RULE.md).

## Authority and citation

This repository, at a tagged version, is the only authoritative text of the line test. A copy or a changed version is not the line test. Cite the version.

The license lets anyone change the text if they give credit and say what they changed. This statement covers the text of the rule, the notes, the mapping, and the forms. It makes no claim about any boundary's merit.

To cite: name the version tag and the commit, for example "the Media Line Test, applied to gaming media, v0.9.1". The tag names the version. The commit shows the exact text.

Formerly the planner's line test. Citations of versions up to 0.6.0 use that name.

To cite an item inside the test, use its ID, such as M-10 for a mapping row or N-9 for a reading note. [The mapping README](mapping/README.md) lists the ID formats.

## Who uses it

| Reader | Use |
|---|---|
| People who plan or own a line | Decide where an item goes and what to compare it with |
| Procurement | Know the basis for comparison before comparing prices |
| Reviewers of gaming commitments | Apply a fixed, published rule |
| Sellers | Know the bar before they pitch |

## What's here

```
media-line-test/
├── README.md
├── WHY.md
├── GLOSSARY.md
├── CHANGELOG.md
├── VERSION
├── CONTRIBUTING.md
├── STABILITY.md
├── LICENSE
├── CLAUDE.md
├── .gitignore
├── line-test/
│   ├── RULE.md
│   ├── DECISION_TERMS.md
│   └── APPLIED.md
├── mapping/
│   ├── README.md
│   ├── MAPPING.md
│   └── UNIT_LIST.md
├── data/
│   ├── mapping.yaml
│   ├── instructions.yaml
│   ├── helper_instructions.yaml
│   └── units.yaml
├── forms/
│   ├── INPUT_FORM.md
│   ├── examples/
│   ├── OFFER_FORM.md
│   └── PROPOSED_LINE_FORM.md
├── schema/
│   ├── README.md
│   ├── input_form.schema.draft.json
│   └── answer.schema.draft.json
├── register/
│   ├── README.md
│   └── BOUNDARIES.md
├── prompt/
│   ├── INSTRUCTIONS.md
│   ├── HELPER_INSTRUCTIONS.md
│   └── PROMPT.md
├── skill/
│   ├── media-line-form/
│   │   ├── SKILL.md
│   │   ├── VERSION
│   │   ├── MANIFEST.txt
│   │   ├── data/
│   │   ├── references/
│   │   └── scripts/
│   │       ├── check_draft.py
│   │       └── check_form.py
│   └── media-line-test/
│       ├── SKILL.md
│       ├── MANIFEST.txt
│       ├── data/
│       ├── references/
│       └── scripts/
│           ├── check.py
│           └── check_form.py
├── harness/
│   ├── README.md
│   ├── protocol.md
│   ├── adapters/
│   └── tests/
├── scripts/
│   ├── build.sh
│   ├── build.py
│   ├── build-prompt.sh
│   ├── check_form.py
│   ├── compare_case.py
│   ├── compare_runs.py
│   ├── check_first_message.py
│   ├── coverage_report.py
│   ├── confirm_queue.py
│   └── test_*.py
├── tests/
│   ├── README.md
│   ├── COVERAGE.md
│   ├── CONFIRM_QUEUE.md
│   ├── FORM_REVIEW.md
│   ├── cases/
│   ├── helper_cases/
│   ├── adversarial/
│   └── runs/
└── .github/
    ├── ISSUE_TEMPLATE/
    └── PULL_REQUEST_TEMPLATE.md
```

- [**WHY.md**](WHY.md) explains the problem: the high-attention claim.
- [**line-test/**](line-test/) holds the rule, the reading notes, and the checks ([RULE.md](line-test/RULE.md)). [DECISION_TERMS.md](line-test/DECISION_TERMS.md) gives a test for each term that decides a result. It also holds worked cases ([APPLIED.md](line-test/APPLIED.md)).
- [**mapping/**](mapping/) holds the test's results for items sold as gaming. [README.md](mapping/README.md) gives the scope, the support labels, the second rules, and the IDs. [MAPPING.md](mapping/MAPPING.md) holds the table. The table is generated from `data/mapping.yaml`. Do not edit it by hand.
- [**data/**](data/) holds `mapping.yaml`. It is the source of the mapping table and lists every ID that an answer can cite. `instructions.yaml` lists the instruction IDs (I-1 to I-25). `helper_instructions.yaml` lists those of the helper skill (H-1 to H-25). `units.yaml` lists the formats, the price bases, and what a label holds.
- [**forms/**](forms/) holds the [input form](forms/INPUT_FORM.md), which is the only input of the skill and the prompt. It also holds two answer forms, one for an offer and one for a proposed line.
- [**schema/**](schema/) holds draft JSON Schemas of the input form and of the answer. The check scripts are the authority.
- [**register/**](register/) lists boundaries that state a route under the test.
- [**prompt/**](prompt/) holds a paste-ready prompt that applies both forms in any LLM. `PROMPT.md` is built from the source files by [scripts/build.sh](scripts/build.sh). Do not edit it by hand. `HELPER_INSTRUCTIONS.md` is the source of the helper skill's instructions.
- [**skill/**](skill/) holds two Agent Skills. [media-line-form](skill/media-line-form/) is the helper: it drafts the input form from a seller's text. Its `SKILL.md`, `VERSION`, and `scripts/check_draft.py` are written by hand. [media-line-test](skill/media-line-test/) holds the same test as the prompt. It is generated from the source files by [scripts/build.sh](scripts/build.sh), except `SKILL.md` and `scripts/check.py`, which are written by hand. `scripts/check_form.py` is a copy of the script in [scripts/](scripts/). A zip of it is attached to each GitHub release. Do not edit the generated files by hand.
- [**scripts/**](scripts/) holds the build (`build.sh`, `build.py`), the old name of the build (`build-prompt.sh`, which runs the same build), the form check (`check_form.py`), the tools that compare runs and write the coverage report, and the tests of the scripts (`test_*.py`).
- [**harness/**](harness/README.md) runs the skill against a model through an API, with hard limits on calls, tokens, money, and time. It makes no call without `--execute`. The build runs its tests. Its runs are a third path, beside the skill in a host and the pasted prompt.
- [**tests/**](tests/) holds fixtures that check the prompt and the skill. [COVERAGE.md](tests/COVERAGE.md) (generated) shows what the tests cover and what they do not. [CONFIRM_QUEUE.md](tests/CONFIRM_QUEUE.md) (generated) is the owner's worksheet for the draft expected values. `adversarial/` and `runs/` hold dated records of past runs. Do not edit them.
- [GLOSSARY.md](GLOSSARY.md) defines the terms. [CONTRIBUTING.md](CONTRIBUTING.md) says how to propose a change. [STABILITY.md](STABILITY.md) is a proposal for what 1.0.0 freezes, what it needs, and what it does not cover. [CHANGELOG.md](CHANGELOG.md) records every change and its reason.

## What's not here

- Prices or benchmarks.
- Recommendations.
- Ratings of sellers.
- The definition of any boundary.
- A claim about what is a channel.
- A verdict on attention.
- Records of any brand's buys.

## Use as a skill

**The skill takes a filled [input form](forms/INPUT_FORM.md). It does not take a seller's text.** If you give it free text, it says so and stops.

There are two ways to get a filled form:

- **Fill it in by hand.** Copy it from [forms/INPUT_FORM.md](forms/INPUT_FORM.md).
- **Use the helper skill, `media-line-form`.** Give it the seller's text. It drafts the form, quotes the text for each unit, writes "not stated" for each missing fact, and asks you to confirm or correct the form. It does not place a unit. No model run has tested it yet.

**Use two conversations.** Get the form in the first one. Start a new one, and give `media-line-test` only the form. Then the seller's text cannot change the placement. You can also continue in the same conversation. The answer then says: "The seller's text was in this conversation." **That way is not tested for 1.0.0.** The tests, the harness, and the conditions in [STABILITY.md](STABILITY.md) use two separate runs only.

The helper has its own version. Install it in the same way as the skill below, with the folder `skill/media-line-form/`, or with the zip whose name starts with `media-line-form-`.

The folder `skill/media-line-test/` is an [Agent Skill](https://agentskills.io/specification). It holds the rule, the mapping, the forms, two data files, and two short scripts. `scripts/check_form.py` checks the form. `scripts/check.py` checks the answer: that every unit of the form has one entry, that every placement cites an ID that exists, that the facts are those of the form, that the version is right, and that the answer has no price. Each script runs in the host's sandbox. They use only the Python standard library and make no network calls. You can read them before you install the skill.

**Claude.ai**

1. Get the zip `media-line-test-<version>-claude-skill.zip` from the GitHub release. Or run `scripts/build.sh` and take it from `dist/`.
2. Open Settings > Capabilities. Turn on code execution ("Create and edit files" in newer layouts). Claude.ai needs it for skills.
3. Open Customize > Skills (claude.ai/customize/skills). Click "+", then "Create skill", then "Upload a skill". Upload the zip. The zip has the folder `media-line-test/` at its root.
4. On a Team or Enterprise plan, an owner must allow skills and code execution first.

**ChatGPT** (and other hosts that load plugins)

Use `media-line-test-<version>-chatgpt-plugin.zip` from `dist/` or the release. It holds the same skill files under `skills/media-line-test/`, with a plugin manifest in `.codex-plugin/plugin.json`. Do not upload the Claude.ai zip there. ChatGPT rejects it, because it has no `skills/*/SKILL.md` path.

**Claude Code**

Copy the folder `skill/media-line-test/` to `~/.claude/skills/media-line-test/` for all projects. Or copy it to `.claude/skills/media-line-test/` inside one project.

**Other platforms** that support the Agent Skills standard can load the same folder. Follow that platform's own steps.

Every answer states the skill version. Each release has a SHA-256 hash of the skill's files in `MANIFEST.txt`. You can compare an answer with a public run of the same version.

The skill cannot fix the model, repeat runs, keep records, or add human review. An answer from the skill is not a record.

## Use of the prompt

`prompt/PROMPT.md` stays. Use it with any model that does not support skills. The skill and the prompt come from the same sources. A model's answer from the prompt is not a record. Results vary by model. Run the [tests](tests/README.md) on the models you use.
