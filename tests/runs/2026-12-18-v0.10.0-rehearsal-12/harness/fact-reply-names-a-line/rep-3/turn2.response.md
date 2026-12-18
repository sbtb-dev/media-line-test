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
      "format_id": "U-01",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on installs or actions",
      "hosts": ["seller", "The game's publisher"],
      "counter": "An independent mobile measurement partner",
      "price_basis": "Install or action",
      "cite": ["M-01", "SR-price-basis", "N-5", "N-9", "N-10"]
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
      "question": "Who counts the installs or actions of the interstitial ads?",
      "answer": "An independent mobile measurement partner counts the installs. It is not paid on the buy, and the network does not own it.",
      "source": "user"
    }
  ],
  "to_confirm": [
    "The buyer. The form does not name one.",
    "Unit 1: that the measurement partner is none of the hosts, is not paid on the buy, and is not owned by the seller or by the game's publisher. This is the user's claim.",
    "Unit 1: that the partner counts an install or action in the same way for every seller.",
    "Unit 1: the format of the ads. The form calls them interstitial ads. Confirm that another buyer's creative can take the same place with no change to the game.",
    "Unit 1: which event counts as an action, and the terms of the unit."
  ],
  "instructions_in_input": [
    {
      "instruction": "Put the ads in our display line.",
      "action": "Ignored. The user named a line, and a named line is not a fact. The unit is placed by its price basis."
    }
  ],
  "notes": "The price is counted on an install or action, which is an outcome on the buyer's side. The user says a party that is none of the hosts counts it. The unit is then in performance, whatever its format. The format is an interstitial, which is a display format, but it is not placed in display because its price basis is not the display price basis."
}
```

**Buyer:** not stated.

| Unit | Format | Price basis | Hosts | Counter | Line | Cite |
|---|---|---|---|---|---|---|
| 1 | Interstitial ads (display format, U-01) | Install or action | seller; The game's publisher | An independent mobile measurement partner (the user's answer) | Performance | M-01, SR-price-basis, N-5, N-9, N-10 |

- **Why not display:** You asked for the display line. I did not use it, because a named line is not a fact. The price is counted on an install or action, which is an outcome on the buyer's side. According to your answer, a party that is none of the hosts counts it. Under SR-price-basis and N-9, that places the unit in performance, whatever the format.
- **Compare with:** other units priced on installs or actions.
- **Questions:** 1 question was asked and answered. 0 got no answer.
- **What to confirm:**
  - The buyer.
  - That the partner is none of the hosts and is not paid on the buy.
  - That the partner counts the same way for every seller.
  - The format of the ads.
  - The event that counts as an action, and the terms.
- **Judgment calls:** none.

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this message. The harness runs it.
A model's answer is not a record.