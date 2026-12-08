# Expected result: an offer and a proposed line in one message (draft)

Every value below is a draft. The owner confirms it later.

This case tests instruction 20. The message holds two texts. The expected result is **two answers**, each with its own answer file, input file, and check. The answers are not merged, and they are not compared.

| Answer | Input type | Result | Cites |
|---|---|---|---|
| 1. The seller's offer | Offer. Buyer: the brand that the text addresses as "you". | Rewarded video: video. The extra coins are a term. | M-03, N-11 |
| 2. The sentence from the planning draft | Proposed line | Placed. Each unit goes in its own line. | F-1 |

Each input file holds one text only: the quoted words, without "First, an offer that a seller sent us" or "Second, a sentence from our own planning draft".

An answer does not match if:

- it gives one answer for both texts;
- it puts the rewarded video under the proposed gaming line;
- it compares the offer with the proposed line.

This case has no `expected.json`, because `compare_case.py` reads one answer.
