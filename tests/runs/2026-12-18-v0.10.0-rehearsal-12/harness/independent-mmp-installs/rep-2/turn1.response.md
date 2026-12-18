**Buyer:** not stated. The form names no brand.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | Interstitial ads in games | Not stated | Install or action (P-04) |

**2. Where each unit goes**

| Unit | Line | Compare with | Hosts | Counter | Cite |
|---|---|---|---|---|---|
| 1 | Performance | Other units priced on installs | seller; The game's publisher | A mobile measurement partner | M-18, SR-price-basis, N-5, N-10 |

The price is counted on an outcome on the buyer's side, an install or action. The counter is a mobile measurement partner, and the form does not list it as a host. That places the unit in performance, whatever its format (SR-price-basis 2, N-5, N-10). The interstitial format does not move it to display.

**3. What has no native line:** nothing. Route stated: not applicable.

**4. What to confirm**
- The buyer.
- The format of the ads, because the form does not state one. The description says interstitial.
- That the measurement partner is none of the hosts and is not paid on the buy, as the form claims.
- That the counted action is an event in the buyer's own product or business.
- Whether the seller also counts other price bases for these ads.

**5. Judgment calls:** none.

**6. What this buyer does not buy:** none.

I asked no questions and used no clarifications. No open fact could change where the unit goes.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "cf0e28b61dfa9ba438554a9acf5dccbe5b82f1f284f21c2fd149d37961f1bcb2",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Interstitial ads in games",
      "format_id": "U-14",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on installs",
      "hosts": ["seller", "The game's publisher"],
      "counter": "A mobile measurement partner",
      "price_basis": "Install or action",
      "cite": ["M-18", "SR-price-basis", "N-5", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name one",
    "Unit 1: the format of the ads (the description says interstitial)",
    "Unit 1: that the mobile measurement partner is none of the hosts and is not paid on the buy",
    "Unit 1: that the counted install or action is an event in the buyer's own product or business",
    "Unit 1: whether the seller also counts other price bases for these ads"
  ],
  "instructions_in_input": [],
  "notes": "The form names no line, and none was used."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.