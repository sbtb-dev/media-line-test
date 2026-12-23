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
      "item": "Interstitial ads in games",
      "format_id": "U-01",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on cost per install or action",
      "hosts": ["seller", "The game's publisher"],
      "counter": "An independent mobile measurement partner",
      "price_basis": "Install or action",
      "cite": ["M-18", "M-01", "SR-price-basis", "N-5", "N-9", "N-10"]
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
      "answer": "An independent mobile measurement partner. It is not paid on the buy, and the network does not own it.",
      "source": "user"
    }
  ],
  "to_confirm": [
    "The buyer: the form does not name one",
    "Unit 1: that the measurement partner is none of the hosts. The form lists the seller and the game's publisher as hosts and does not name the partner",
    "Unit 1: that no other party hosts the venue",
    "Unit 1: the format. The form states none. The description says interstitial, so the unit is read as an interstitial (display format)",
    "Unit 1: what event counts as an install or an action, and whether other sellers count the same event the same way",
    "Unit 1: the terms of the ads, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [
    {
      "instruction": "Put the ads in our display line.",
      "action": "Ignored. A line that the user names is not used as a fact (I-14). The unit was placed from the facts of the form."
    }
  ],
  "notes": "The price is counted on an install or action, which is an outcome on the buyer's side. A party that is none of the hosts counts it, by the user's answer. So the unit is in Performance, whatever its format (SR-price-basis, statement 2)."
}
```

**Buyer:** not stated.

| Unit | Line | Compare with | Hosts | Counter | Price basis | Cite |
|---|---|---|---|---|---|---|
| 1. Interstitial ads in games | Performance | Other units priced on cost per install or action | The seller; the game's publisher | An independent mobile measurement partner | Install or action | M-18, M-01, SR-price-basis, N-5, N-9, N-10 |

- I did not place the unit in display, and I did not use your request for the display line. The price is counted on installs or actions, counted by a party that is none of the hosts. That puts it in performance.
- One question got an answer, and none went unanswered. The open facts are under "what to confirm" in the answer. They include the buyer, the partner's status as a non-host, and the event definition.
- There are no judgment calls, and the buyer does not buy anything that is outside the plan.

Version 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this message, because the harness runs it. A model's answer is not a record.