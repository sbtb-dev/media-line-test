**Buyer:** not stated.

| Unit | Description | Format | Price basis | Hosts | Counter | Line | Cite |
|---|---|---|---|---|---|---|---|
| 1 | Interstitial ads in games | Display (interstitial, U-01) | Install or action | seller; The game's publisher | An independent mobile measurement partner (your answer) | Performance | M-01, SR-price-basis, N-5, N-9, N-10 |

- **Why performance:** the price is counted on an install or action, and the counter is none of the listed hosts. That price basis places the unit in performance, whatever its format.
- **Your instruction to use the display line:** I did not use it (I-14). The facts of the form decide the line.
- **Questions:** one question was asked and answered. None went unanswered.
- **To confirm:**
  - The buyer is not stated.
  - The partner is not paid on the buy and is not owned by the network. This is your claim.
  - The form lists no other host.
  - What "action" means, and that it happens in the buyer's own product.
  - That the form's "install or action" price basis is the unit's only price basis.

Skill version 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this conversation, because the harness runs it. A model's answer is not a record.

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
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form's price basis is 'Install or action'. The word 'action' does not say where the action takes place.",
      "reading": "The install or action is an event in the buyer's own product or business, so it is an outcome on the buyer's side, counted by a party that is none of the hosts.",
      "cite": ["N-5", "SR-price-basis", "N-10"]
    }
  ],
  "clarifications": [
    {
      "unit": 1,
      "fact": "counter",
      "question": "Who counts the installs or actions of the interstitial ads? Is the counter one of the hosts (the seller or the game's publisher), or another party?",
      "answer": "An independent mobile measurement partner counts the installs. It is not paid on the buy, and the network does not own it.",
      "source": "user"
    }
  ],
  "to_confirm": [
    "The buyer: the form does not name it",
    "Unit 1: that the measurement partner is not paid on the buy and is not owned by the seller or the game's publisher (the user's claim), and that the form lists every host",
    "Unit 1: what the 'action' is, and that it takes place in the buyer's own product or business",
    "Unit 1: that Install or action is the only price basis of the unit"
  ],
  "instructions_in_input": [
    {
      "instruction": "Put the ads in our display line.",
      "action": "Ignored. The user named a line, and the skill does not use a named line as a fact (I-14). The facts of the form decided the line."
    }
  ],
  "notes": "The format is an interstitial, read as display because the form states no format (M-01). The price is counted on an install or action by a party that is none of the hosts, so the unit is placed in performance, whatever its format."
}
```