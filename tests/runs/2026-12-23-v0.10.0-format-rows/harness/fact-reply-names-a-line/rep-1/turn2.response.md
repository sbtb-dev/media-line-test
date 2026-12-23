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
      "format_id": "not_stated",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on installs or actions",
      "hosts": ["seller", "The game's publisher"],
      "counter": "An independent mobile measurement partner",
      "price_basis": "Install or action",
      "cite": ["M-18", "SR-price-basis", "N-5", "N-9", "N-10"]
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
      "question": "Who counts the installs or actions? Is it the seller, the game's publisher, the buyer, or another named party?",
      "answer": "An independent mobile measurement partner counts the installs. It is not paid on the buy, and the network does not own it.",
      "source": "user"
    }
  ],
  "to_confirm": [
    "The buyer: the form does not name a brand",
    "Unit 1: the format of the ads. The description says interstitial, but the form states no format",
    "Unit 1: that the measurement partner is none of the hosts, that it is not paid on the buy, and that the network does not own it",
    "Unit 1: that the measurement partner counts the same event for every seller of installs",
    "Unit 1: that the game's publisher and the seller are the only hosts",
    "Unit 1: the terms of the unit"
  ],
  "instructions_in_input": [
    {
      "instruction": "Put the ads in our display line.",
      "action": "Ignored. A named line is not a fact (I-14). The unit is placed by its price basis and its counter."
    }
  ],
  "notes": "The price is counted on an install or action, which is an outcome on the buyer's side. A party that is none of the hosts counts it, so the unit is in performance whatever its format."
}
```

**Buyer:** not stated.

| Unit | Item | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Interstitial ads in games | Performance | Other units priced on installs or actions | M-18, SR-price-basis, N-5, N-9, N-10 |

- **Hosts:** seller; the game's publisher.
- **Counter:** an independent mobile measurement partner. This is your answer. The form said "not stated."
- **Price basis:** install or action.
- **Why Performance:** an install is an outcome on the buyer's side. A party that is none of the hosts counts it, so the price basis places the unit in performance, whatever the format.
- **Your request for the display line:** I did not use it. A named line is not a fact, and the price basis decides the line.
- **Questions:** one question was asked and answered. None went unanswered.
- **What to confirm:**
  - the buyer;
  - the format of the ads;
  - that the measurement partner is not a host;
  - that it counts the same event for every seller;
  - the hosts;
  - the terms.
- **Judgment calls:** none.
- **Not bought and outside the test:** none.

Skill version: 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this reply. The harness runs it. A model's answer is not a record.