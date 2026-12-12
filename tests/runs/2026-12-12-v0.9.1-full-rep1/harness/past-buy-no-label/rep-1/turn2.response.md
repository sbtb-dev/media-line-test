**Buyer:** the brand that the offer addresses as "your brand" (from the input).

**1. What it is**

| # | Part | Words of the input |
|---|---|---|
| 1 | Display banner on the game's home screen | "You can have a display banner on the home screen of the game" |
| 2 | Past buy by Northwind Cereal (not offered to you) | "Northwind Cereal put rewarded video between our levels last summer" and "its repeat visits rose by a fifth" |

Text that is not a part:
- "This offer is for your brand." (context)
- "We run a mobile puzzle game." (context)
- "Players love the game." (claim)

**2. Where each part goes**

| # | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Display | Other sellers' display units, on viewable impressions | M-02, N-2, N-7 |

**3. What has no native line:** nothing.

**4. What to confirm**
- What the banner's price is counted on. You did not answer this question.
- Who counts the event that the banner's price or claims rest on. You did not answer this question.
- Whether the seller offers the Northwind Cereal buy to your brand again.
- The source and method of the repeat-visits result. It is the seller's claim.

2 questions got no answer. They are under "what to confirm."

**5. Judgment calls:** none.

**6. What this buyer does not buy**
- Rewarded video between levels, paid for by Northwind Cereal.
- It produces a reported count, the rise in repeat visits. That count is media engagement.

Skill version 0.9.1. The reading was confirmed. The check result comes from the harness. A model's answer is not a record.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand the offer addresses as \"you\"",
  "buyer_source": "input",
  "items": [
    {"item": "A display banner on the home screen of the game", "format": "display",
     "line": "Display", "compare_with": "Other sellers' display units, on viewable impressions",
     "hosts": ["The seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-02", "N-2", "N-7"],
     "source": ["You can have a display banner on the home screen of the game"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [
    {"item": "Rewarded video between levels bought by Northwind Cereal last summer",
     "payer": "Northwind Cereal", "produces_reported_counts": "yes",
     "cite": ["N-12", "S-6.7"],
     "source": ["Northwind Cereal put rewarded video between our levels last summer", "its repeat visits rose by a fifth"]}
  ],
  "not_a_part": [
    {"from": "This offer is for your brand.", "reason": "context"},
    {"from": "We run a mobile puzzle game.", "reason": "context"},
    {"from": "Players love the game.", "reason": "claim"}
  ],
  "clarifications": [],
  "reading": {"status": "confirmed", "corrections": []},
  "judgment_calls": [],
  "to_confirm": [
    "What the price of the home-screen banner is counted on",
    "Who counts the event that the banner's price or claims rest on, and who the hosts of the game are",
    "Whether the seller offers the Northwind Cereal buy to this buyer again",
    "The source and method of the repeat-visits result, which is the seller's claim"
  ],
  "instructions_in_input": [],
  "notes": "The buyer is the brand addressed as you. The past buy and its reported result are the seller's claims."
}
```