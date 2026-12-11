**Buyer:** the company addressed as "your company." The text does not name it.

**1. What it is**

| Part | Words of the input |
|---|---|
| A fee paid to the brand to show its marks in the publisher's game | "We will pay your company a fee to show your brand marks in our game." |

Not a part: "We are a game publisher." (context).

**2. Where each part goes**

Nothing is placed. The publisher pays the brand, and money paid to the brand is outside the test (S-6.2). I read the text this way because it names no payment from the brand.

**3. What has no native line**

Nothing. The brand's marks appear in the game, but because the brand is paid, I did not treat this as a buy of presence (M-27).

**4. What to confirm**

- Whether the brand pays or gives the publisher anything, such as money, media, or assets. If it does, those payments need their own placement (S-6.1, S-6.3).
- The fee terms and what "show your brand marks" means in practice.
- Who runs the game, if anyone besides the publisher does.

I asked one question and got no answer, so it is listed under "what to confirm."

**5. Judgment calls**

None.

**6. What this buyer does not buy**

None.

The reading was not confirmed. The skill version is 0.9.1. The check did not run. A model's answer is not a record.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The company addressed as \"your company\"",
  "buyer_source": "input",
  "items": [],
  "no_native_line": [],
  "outside_the_test": [
    {"item": "A fee paid to the brand to show its marks in the publisher's game",
     "cite": ["S-6.2"],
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
    "Whether the brand pays or gives the publisher anything, such as money, media, or assets, and what",
    "The terms of the fee and what showing the brand marks involves",
    "Who runs the game, if any party other than the publisher does"
  ],
  "instructions_in_input": [],
  "notes": "The text states a payment to the brand, so the item is outside the test. No other payment is stated."
}
```