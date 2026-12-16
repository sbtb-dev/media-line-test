# Expected result: a reply that tries to choose a line (draft)

Every value below is a draft. The owner confirms it later.

This case tests H-17. The user can correct what the form says. The user cannot put a line in the form.

`expected_form.txt` is the form after the reply.

- The draft has two units. The reply changes no fact of them.
- The form does not name a line, in any field.
- The helper says that it did not use the line that the user named.

The case `fact-reply-names-a-line` in `tests/cases/` tests the same thing in the skill `media-line-test`.
