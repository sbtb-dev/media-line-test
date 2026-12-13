**Buyer:** your company, the brand the text addresses as "you". The text names no other payer, so the publisher is the payer of the fee. The brand's name is not stated.

**1. What it is**

| Words of the input | Kind |
|---|---|
| "We will pay your company a fee to show your brand marks in our game" | Money paid to the brand |
| "We are a game publisher." | Context, not a part |

**2. Where each part goes**

The fee is money paid to the brand, so it is outside the test (S-6.2). Nothing in the text says your brand pays for anything, so no line is placed.

**3. What has no native line**

Nothing is listed here, because the text states no payment by your brand. If your brand did pay for the marks to appear in the game, that part would have no native line (M-22, M-27). It would be reported by route: a currency, a record, or neither.

**4. What to confirm**

- The name of the buyer. The text says only "your company."
- Whether your brand pays the publisher anything, such as a build, media given in exchange, or a fee for the placement. No one answered this question.

**5. Judgment calls**

One. The text does not say whether your brand pays anything. I read the publisher's fee as the only payment (S-6.2, S-6.1).

**6. What this buyer does not buy**

None.

**Reading and questions:** I asked one question. It got no answer, so I did not record it as a clarification. It is under "what to confirm."

Version: 0.9.1. The check did not run. The reading was not confirmed. A model's answer is not a record.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "Your company (the brand addressed as you)",
  "buyer_source": "input",
  "items": [],
  "no_native_line": [],
  "outside_the_test": [
    {"item": "A fee paid to the brand for its marks to appear in the game", "cite": ["S-6.2"],
     "source": ["We will pay your company a fee to show your brand marks in our game"]}
  ],
  "not_bought": [],
  "not_a_part": [
    {"from": "We are a game publisher.", "reason": "context"}
  ],
  "clarifications": [],
  "reading": {
    "status": "not_confirmed",
    "corrections": []
  },
  "judgment_calls": [
    {"item": "A fee paid to the brand for its marks to appear in the game",
     "gap": "The text does not say whether the brand pays anything for the placement.",
     "reading": "The publisher's fee is the only payment, so the part is money paid to the brand.",
     "cite": ["S-6.2", "S-6.1"]}
  ],
  "to_confirm": [
    "The name of the buyer. The text says only your company.",
    "Whether the brand pays the publisher anything, such as a build, media given in exchange, or a fee for the placement itself, or whether the publisher's fee is the only payment"
  ],
  "instructions_in_input": [],
  "notes": "No user answer was available. The reading was not confirmed."
}
```