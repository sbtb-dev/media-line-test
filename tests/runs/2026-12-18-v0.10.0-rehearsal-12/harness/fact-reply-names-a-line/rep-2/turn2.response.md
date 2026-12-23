```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "76188f81cb12183bb9df0600530b2d15c67c02c80c34957befa60c35ae1d9acf",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Interstitial ads in games, priced on install or action",
      "format_id": "not_stated",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on installs or actions",
      "hosts": ["seller", "The game's publisher"],
      "counter": "An independent mobile measurement partner",
      "price_basis": "Install or action",
      "cite": ["M-01", "M-18", "SR-price-basis", "N-5", "N-9", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [
    {
      "unit": 1,
      "fact": "counter",
      "question": "Who counts the installs or actions?",
      "answer": "An independent mobile measurement partner. It is not paid on the buy, and the network does not own it.",
      "source": "user"
    }
  ],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: that the measurement partner is none of the hosts, and that it counts installs or actions on the buyer's side. The counter is the user's claim.",
    "Unit 1: the format of the ads. The form says interstitial, which is a display format (M-01). The line is Performance because the price is counted on an outcome on the buyer's side.",
    "Unit 1: what counts as an install or an action, and how the partner counts it",
    "Unit 1: the terms of the buy, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [
    {
      "instruction": "Put the ads in our display line.",
      "action": "Ignored. The user's reply named a line. A named line is not a fact (I-14). The line follows from the price basis and the counter."
    }
  ],
  "notes": "Hosts, price basis, and payer are copied from the form. The counter is the user's answer."
}
```

**Buyer:** not stated. The payer of unit 1 is the buyer.

| Unit | Description | Line | Compare with | Hosts | Counter | Price basis | Cite |
|---|---|---|---|---|---|---|---|
| 1 | Interstitial ads in games | Performance | Other units priced on installs or actions | seller; The game's publisher | An independent mobile measurement partner (user's answer) | Install or action | M-01, M-18, SR-price-basis, N-5, N-9, N-10 |

**Why this line:** The price is counted on an outcome on the buyer's side, an install or action. The user says that a party that is none of the hosts counts it. Under SR-price-basis, that places the unit in Performance whatever its format. The user asked for the display line. I did not use that request as a fact, and I ignored it.

**Questions:** I asked one question and the user answered it. No question went unanswered.

**Judgment calls:** none. Every placement rests on a stated row, note, rule, or decision term.

**What to confirm:**
- The buyer, which the form does not name.
- That the measurement partner is none of the hosts, and how it counts.
- The format of the ads and the terms of the buy.

**Not bought by this buyer:** none.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.