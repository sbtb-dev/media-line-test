## What changes

## Why

## Checklist

- [ ] I changed source files. I did not edit a generated file: `prompt/PROMPT.md`, the table in `mapping/MAPPING.md`, `tests/COVERAGE.md`, `tests/coverage.json`, `tests/CONFIRM_QUEUE.md`, `mapping/UNIT_LIST.md`, or the generated files in `skill/media-line-test/` and `skill/media-line-form/`.
- [ ] I ran `scripts/build.sh`, and it passed. I committed every file that it changed. The CI fails if the build changes a tracked file.
- [ ] My change adds no workflow that reads a secret or makes a model call.
- [ ] Every new mapping row is in `data/mapping.yaml` and has an unused ID. No ID is reused or renumbered.
- [ ] I did not set any expected value to `"status": "confirmed"`. Only the owner does that.
- [ ] I updated `VERSION` and `CHANGELOG.md`, with a reason.
- [ ] The rule's wording is unchanged, or the change is a minor or major version.
- [ ] Every new mapping row has a support label that the mapping README defines.
- [ ] I cited only sources that I opened.
- [ ] The change has no prices, recommendations, ratings, or motives.
