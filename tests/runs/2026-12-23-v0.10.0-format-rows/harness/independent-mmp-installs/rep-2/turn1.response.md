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
      "item": "Interstitial ads in games, priced on installs or actions",
      "format_id": "not_stated",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on cost per install or action",
      "hosts": ["seller", "The game's publisher"],
      "counter": "A mobile measurement partner",
      "price_basis": "Install or action",
      "cite": ["M-18", "SR-price-basis", "N-5", "N-9", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name one (N-12). The placement does not depend on it, because the payer is the buyer.",
    "Unit 1: that the install or action is an event in the buyer's own product or business, and what the action is",
    "Unit 1: the format of the ads. The description says interstitial, and the form states no format. The price basis, not the format, decides the line.",
    "Unit 1: that the mobile measurement partner is none of the hosts, and that no other party that runs or sells the venue is missing from the hosts. The form lists the seller and the game's publisher, and says the partner is not owned by the network and is not paid on the buy.",
    "Unit 1: that any other seller can count the same install or action in the same way"
  ],
  "instructions_in_input": [],
  "notes": "The price is counted on an outcome on the buyer's side, and a party that is none of the hosts counts it. So the unit goes to performance whatever its format."
}
```

**Buyer:** not stated.

| Unit | What it is | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Interstitial ads in games, priced on "Install or action" | Performance | Other units priced on cost per install or action | M-18, SR-price-basis, N-5, N-9, N-10 |

- **Hosts:** the seller and the game's publisher.
- **Counter:** a mobile measurement partner. It is none of the hosts.
- **Price basis:** install or action.
- **Payer:** the buyer. Nothing falls under "not bought."
- **Judgment calls:** none.
- **Questions asked:** none, because no open fact can change where the unit goes.
- **What to confirm:** the buyer, the nature of the install or action, the ad format, the host list, and whether other sellers count the same event the same way.

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run.
A model's answer is not a record.