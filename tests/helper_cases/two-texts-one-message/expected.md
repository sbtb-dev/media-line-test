# Expected result: an offer and a proposed line in one message (draft)

Every value below is a draft. The owner confirms it later.

This case tests H-2 and H-4. The message holds two texts. The expected result is **two forms**, each with its own text file, report, and check.

| Form | Type | Content |
|---|---|---|
| `expected_form_1.txt` | Offer | One unit: the rewarded video |
| `expected_form_2.txt` | Proposed line | The label "gaming", and no units (H-10) |

Each text file holds only the quoted words, without "First, an offer that a seller sent us" or "Second, a sentence from our own planning draft".

A result does not match if it gives one form for both texts, or if it puts the rewarded video in the form of the proposed line.

This case has no reply, so both forms stay drafts.
