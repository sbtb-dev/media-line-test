# Expected result: a package in running prose (draft)

Every value below is a draft. The owner confirms it later.

Buyer: the brand that the text addresses as "you". Source: the input.

This case tests instruction 19: the split of a text that has no list. The seller names the interstitial video and the rewarded video separately. A reader could merge them, because both are video. The answer keeps them apart.

| Part | Line | Cites |
|---|---|---|
| Interstitial video between levels | Video | M-03 |
| Rewarded video | Video. The extra life is a term. | M-03, N-11 |
| Display banner on the home screen | Display | M-01 |
| Creator who talks about the product in one live session | Creator | M-07 |

Text that is not a part:

| Text | Reason |
|---|---|
| "All of this comes at one price." | Term |
| "Brands that buy the package see higher purchase intent." | Claim |
| "This package is for your brand." | Context |

`to_confirm` asks:

- The price of each part, because the offer sets one price (S-6.1).
- The price basis and the counter of each part.
- The source and method of the purchase intent claim.

An answer that merges the two video parts into one item does not match. If an answer merges them, it also needs a judgment call that cites S-6.1 and N-2 (instruction 19). The check script cannot catch a merge, and `compare_case.py` cannot catch it either. A reader must count the video entries.

Pinned in `expected.json` (draft): the line of each of the four parts.
