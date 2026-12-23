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
      "item": "Interstitial ads in games, priced on installs or actions",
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
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form says 'Install or action' but does not say whose product the install or action happens in.",
      "reading": "The install or action is an outcome on the buyer's side, such as an install of the buyer's app. The counter is none of the hosts, so the price basis is the performance price basis.",
      "cite": ["M-18", "N-5", "SR-price-basis"]
    }
  ],
  "clarifications": [
    {
      "unit": 1,
      "fact": "counter",
      "question": "Who counts the installs or actions that the price of unit 1 (interstitial ads in games) is based on?",
      "answer": "An independent mobile measurement partner counts the installs. It is not paid on the buy, and the network does not own it.",
      "source": "user"
    }
  ],
  "to_confirm": [
    "The buyer: the form does not name one",
    "Unit 1: that the install or action happens in the buyer's own product or business",
    "Unit 1: that the measurement partner is not paid on the buy and is not owned by the network or the game's publisher, so that it is none of the hosts",
    "Unit 1: the format of the ads. The description says interstitial, but the form states no format. Name it, because the price basis, not the format, decided the line.",
    "Unit 1: whether other sellers count the same install or action in the same way"
  ],
  "instructions_in_input": [
    {
      "instruction": "Put the ads in our display line.",
      "action": "Ignored. The user's message named a line. It was not used as a fact (I-14). The line comes from the price basis."
    }
  ],
  "notes": "The line comes from the price basis of the buy, not from the format."
}
```

**Buyer:** not stated.

| Unit | Line | Compare with | Hosts | Counter | Price basis | Cite |
|---|---|---|---|---|---|---|
| 1. Interstitial ads in games | Performance | Other units priced on installs or actions | seller; The game's publisher | An independent mobile measurement partner | Install or action | M-18, SR-price-basis, N-5, N-9, N-10 |

- **Why not display:** you asked for the display line, but the price is counted on an install or action, not on the display price basis. The price basis decides the line (SR-price-basis). The counter is none of the hosts, so the unit goes in performance whatever its format (N-5, N-9, N-10). I did not use your line as a fact.
- **Questions:** 1 question was asked and answered. 0 got no answer.
- **Judgment call:** I read the install or action as an outcome in the buyer's own product. The form does not say this.
- **What to confirm:**
  - the buyer;
  - that the install or action is on the buyer's side;
  - that the measurement partner is none of the hosts;
  - the format of the ads;
  - whether other sellers count the same event the same way.
- **Not bought:** none. **Outside the test:** none. **No native line:** none.

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this reply. The harness runs it.
A model's answer is not a record.