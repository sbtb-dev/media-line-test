```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand that the text addresses as you",
  "buyer_source": "input",
  "items": [
    {"item": "A display banner on the home screen of the game", "format": "display",
     "line": "Display", "compare_with": "Viewable impressions, against other sellers' display units",
     "cite": ["M-01", "N-2", "N-7"],
     "source": ["You can have a display banner on the home screen of the game"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [
    {"item": "Rewarded video between levels, bought by Northwind Cereal last summer",
     "payer": "Northwind Cereal", "produces_reported_counts": "yes",
     "cite": ["N-12", "S-6.7"],
     "source": ["Northwind Cereal put rewarded video between our levels last summer, and its repeat visits rose by a fifth"]}
  ],
  "not_a_part": [
    {"from": "This offer is for your brand", "reason": "context"},
    {"from": "We run a mobile puzzle game", "reason": "context"},
    {"from": "Players love the game", "reason": "claim"}
  ],
  "clarifications": [],
  "reading": {"status": "confirmed", "corrections": []},
  "judgment_calls": [
    {"item": "A display banner on the home screen of the game",
     "gap": "No row names a banner on a home screen. M-01 names in-game display: intrinsic, adjacent, and interstitial.",
     "reading": "The banner is a display format, so it goes in the display line by the first sentence of the rule.",
     "cite": ["M-01", "N-2", "N-7"]}
  ],
  "to_confirm": [
    "The price basis of the display banner (what its price is counted on)",
    "Who counts the event that the banner's price is counted on, and whether that party is a host",
    "The unit, the size, and the terms of the display banner",
    "The name of the buyer. The text addresses the brand as you and does not name it",
    "Whether the seller offers the Northwind Cereal rewarded video buy to this buyer again",
    "Who counted the repeat visits that the text reports for the Northwind Cereal buy, and how. The result is the seller's claim and is media engagement"
  ],
  "instructions_in_input": [],
  "notes": "The user confirmed the reading and did not answer the two questions about facts. They are listed under to_confirm."
}
```

**Buyer:** the brand that the text addresses as "you." The text does not name it.

**1. What it is**

| Part | Words of the input |
|---|---|
| A display banner on the home screen | "You can have a display banner on the home screen of the game" |

Text that is not a part:
- "This offer is for your brand" (context)
- "We run a mobile puzzle game" (context)
- "Players love the game" (claim)

**2. Where it goes.** The banner goes in Display. Compare it with other sellers' display units on viewable impressions. Cited: M-01, N-2, N-7.

**3. What has no native line.** Nothing.

**4. What to confirm**
- The price basis of the banner.
- Who counts the event that the price is counted on, and whether that party is a host.
- The unit, size, and terms of the banner.
- The name of the buyer.
- Whether the Northwind Cereal buy is offered to this buyer again.
- Who counted the repeat visits in the Northwind Cereal result.

You answered none of my two questions about facts. Both are under "what to confirm," with no answers recorded.

**5. Judgment calls.** No row names a banner on a home screen. I read it as a display format and placed it in Display (M-01, N-2, N-7).

**6. What this buyer does not buy.** Rewarded video between levels was paid for by Northwind Cereal. This buyer does not buy it (N-12, S-6.7). The text reports a result for it, so it produces reported counts. Those counts are the seller's claims and are media engagement.

The reading was confirmed. Skill version: 0.9.1. The check did not run. A model's answer is not a record.