**Buyer:** the brand addressed as "you" in the text. The text names no other payer.

**1. What it is**

| # | Part | Source (words of the input) |
|---|---|---|
| 1 | A display banner on the home screen of the mobile puzzle game, offered again this spring | "Last spring you ran a display banner on the home screen of our mobile puzzle game, and your repeat visits rose"; "We have held that same spot for you again this spring" |

Not a part: "This offer is for your brand." (context).

I applied your correction. The sentence about last spring is now `offered`. It describes the same banner spot that is offered to you again. The claim that repeat visits rose stays with that part as the seller's claim.

**2. Where it goes**

| # | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Display | Viewable impressions, against other display units | M-02, N-2, N-7 |

**3. What has no native line:** nothing.

**4. What to confirm**
- The price basis of the banner. The text does not state it, and I did not supply one.
- Who counts the repeat visits, or any other event that the price or the claim rests on.
- The brand's name, since the text only says "you."
- Whether the repeat-visits rise is the seller's claim only. It is not shown to be caused by the banner.
- The hosts of the venue. I did not name them, as no placement here depends on them.

Two of my three questions got no answer. They are under "what to confirm."

**5. Judgment calls:** none.

**6. What this buyer does not buy:** nothing.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"you\"",
  "buyer_source": "input",
  "items": [
    {"item": "A display banner on the home screen of the mobile puzzle game, offered again this spring",
     "format": "display",
     "line": "Display",
     "compare_with": "Viewable impressions, against other display units",
     "cite": ["M-02", "N-2", "N-7"],
     "source": [
       "Last spring you ran a display banner on the home screen of our mobile puzzle game, and your repeat visits rose",
       "We have held that same spot for you again this spring"
     ]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [
    {"from": "This offer is for your brand", "reason": "context"}
  ],
  "clarifications": [
    {"fact": "format",
     "question": "Is the spot held this spring a display banner on the home screen, the same format as last spring, or a different format?",
     "answer": "The banner on the home screen is for sale to us again this spring.",
     "source": "user"}
  ],
  "reading": {
    "status": "corrected",
    "corrections": [
      {"quote": "Last spring you ran a display banner on the home screen of our mobile puzzle game, and your repeat visits rose",
       "was": "past_buy", "now": "offered", "by": "user"}
    ]
  },
  "judgment_calls": [],
  "to_confirm": [
    "What the price of the banner is counted on (the price basis). The text does not state it.",
    "Who counts the repeat visits, or any other event that the price or the claim rests on (the counter).",
    "The name of the brand addressed as \"you\".",
    "Whether the rise in repeat visits is the seller's claim only. The text does not show that the banner caused it."
  ],
  "instructions_in_input": [],
  "notes": "The user changed the row about last spring from a past buy to offered. The seller's claim that repeat visits rose is kept with the part as a claim. No price basis was supplied."
}
```

- Skill version: 0.9.1.
- The check did not run on this host. The harness runs it.
- The reading was corrected.
- A model's answer is not a record.