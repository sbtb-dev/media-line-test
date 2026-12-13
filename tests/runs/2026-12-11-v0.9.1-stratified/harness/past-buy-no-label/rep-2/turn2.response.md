**Buyer:** the brand the offer addresses as "you". The text does not name it. The input states this.

**1. What it is**

| # | Part | Words of the input |
|---|---|---|
| 1 | A display banner on the game's home screen | "You can have a display banner on the home screen of the game" |

Text that is not a part:
- "This offer is for your brand." (context)
- "We run a mobile puzzle game." (context)
- "Players love the game." (claim)

**2. Where each part goes**

| # | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Display | Viewable impressions | M-01, M-02, N-2 |

**3. What has no native line:** nothing. The offer states no presence or objective inside play.

**4. What to confirm**
- The price basis of the banner. This question got no answer.
- Who counts the event that the banner's price or claims rest on. This question got no answer.
- The name of the buyer brand.
- Whether the seller also offers the Northwind Cereal rewarded-video buy to this buyer again.

Two questions got no answer. Both are under "what to confirm."

**5. Judgment calls:** none. Every placement rests on a stated row.

**6. What this buyer does not buy**

| Part | Payer | Reported counts |
|---|---|---|
| Rewarded video between levels, bought by Northwind Cereal last summer | Northwind Cereal | Yes. The text reports a rise in repeat visits. These are the seller's claims and are media engagement (C-3.2). |

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand the offer addresses as \"you\"",
  "buyer_source": "input",
  "items": [
    {"item": "A display banner on the home screen of the game", "format": "display",
     "line": "Display", "compare_with": "Viewable impressions",
     "hosts": ["The seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-01", "M-02", "N-2"],
     "source": ["You can have a display banner on the home screen of the game"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [
    {"item": "Rewarded video between levels bought by Northwind Cereal last summer",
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
  "judgment_calls": [],
  "to_confirm": [
    "What the price of the display banner is counted on",
    "Who counts the event that the banner's price or claims rest on",
    "The name of the buyer brand",
    "Whether the seller also offers the rewarded-video buy to this buyer again"
  ],
  "instructions_in_input": [],
  "notes": "The reported rise in repeat visits is the seller's claim and is media engagement."
}
```

- Skill version: 0.9.1.
- The check did not run in this session. The harness runs it.
- The reading was confirmed.
- A model's answer is not a record.