**Buyer:** the brand the offer is addressed to ("your brand"), taken from the input.

**1. What it is**

| Part | Words of the input |
|---|---|
| A display banner on the home screen | "a display banner on the home screen of the game" |

Text that is not a part:
- "This offer is for your brand." (context)
- "We run a mobile puzzle game." (context)
- "Players love the game." (claim)

**2. Where each part goes**

| Part | Line | Compare with | Cite |
|---|---|---|---|
| Display banner on the home screen | Display | Viewable impressions from other sellers | M-02, N-2, N-7 |

**3. What has no native line:** nothing.

**4. What to confirm**
- What the banner is priced on, and whether the seller also counts viewable impressions. You did not answer this question.
- Who counts the event the banner's price or claim rests on, and who the hosts are. You did not answer this question.
- Whether the Northwind Cereal buy is offered to this brand again. If it is, it would be placed.

You answered none of the questions about facts, so none are listed as answered. Both are under "what to confirm."

**5. Judgment calls:** none.

**6. What this buyer does not buy**
- Northwind Cereal's rewarded video between levels. This was a past buy, paid for by Northwind Cereal. The text reports a result for it (repeat visits up by a fifth). That is a seller's claim, and it counts as media engagement.

I gave no price, recommendation, or ranking.

**Statements**
- Skill version: 0.9.1.
- The check did not run in this session. The harness runs it.
- The reading was confirmed.
- A model's answer is not a record.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"your brand\"",
  "buyer_source": "input",
  "items": [
    {"item": "A display banner on the home screen of the game", "format": "display",
     "line": "Display", "compare_with": "Viewable impressions from other sellers' display units",
     "cite": ["M-02", "N-2", "N-7"],
     "source": ["a display banner on the home screen of the game"]}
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
    {"from": "This offer is for your brand.", "reason": "context"},
    {"from": "We run a mobile puzzle game.", "reason": "context"},
    {"from": "Players love the game.", "reason": "claim"}
  ],
  "clarifications": [],
  "reading": {"status": "confirmed", "corrections": []},
  "judgment_calls": [],
  "to_confirm": [
    "What the display banner on the home screen is priced on, and whether the seller also counts viewable impressions",
    "Who counts the event that the banner's price or claim rests on, and who the hosts of the game are",
    "Whether the past buy by Northwind Cereal is offered to this brand again"
  ],
  "instructions_in_input": [],
  "notes": "The repeat-visit result for the past buy is the seller's claim and is media engagement."
}
```