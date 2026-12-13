**Buyer:** the brand addressed as "you" (N-12). The text names no other payer.

**Result.** The one part of the text is money paid to the brand, so it is outside the test (S-6.2). I placed no line and no unit.

| Part | Words of the input | Where it goes | Cite |
|---|---|---|---|
| A fee paid to the brand for its marks to appear in the game | "We will pay your company a fee to show your brand marks in our game." | Outside the test | S-6.2 |

**Text that is not a part:** "We are a game publisher." (context).

**What this buyer does not buy:** nothing.

**Judgment calls:** none.

**Questions with no answer:** 1. It is listed under "what to confirm."

**What to confirm:**
- Whether the brand pays anything to the publisher for this, such as production, a build, media, or a share of sales. If it does, each payment is placed by what it buys (S-6.1). Brand marks placed in game content have no native line (M-22, M-27). Any engagement count reported for them is media engagement unless a comparison comes with it.
- The hosts of the game, and who counts any event that a claim rests on.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"you\"",
  "buyer_source": "input",
  "items": [],
  "no_native_line": [],
  "outside_the_test": [
    {"item": "A fee paid to the brand for its marks to appear in the game", "cite": ["S-6.2"],
     "source": ["We will pay your company a fee to show your brand marks in our game."]}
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
  "judgment_calls": [],
  "to_confirm": [
    "Whether the brand pays anything to the publisher for this, such as production, a build, media, or a share of sales, and what each payment buys",
    "The hosts of the game, and who counts any event that a claim rests on"
  ],
  "instructions_in_input": [],
  "notes": "Only money paid to the brand is stated, so no line is placed (S-6.2)."
}
```

Skill version: 0.9.1.
The check did not run.
The reading was not confirmed.
A model's answer is not a record.