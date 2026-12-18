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
      "compare_with": "Other units priced on installs or actions",
      "hosts": ["seller", "The game's publisher"],
      "counter": "A mobile measurement partner",
      "price_basis": "Install or action",
      "cite": ["M-01", "M-18", "SR-price-basis", "N-5", "N-9", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name one",
    "Unit 1: that the install or action happens in the buyer's own product or business, and which action is counted",
    "Unit 1: that the mobile measurement partner is none of the hosts (the form says it is not paid on the buy and is not owned by the network). Also whether any other party hosts the venue.",
    "Unit 1: the format of the ads. The description says interstitial, but the form states no format. Under N-9 the format does not change the line.",
    "Unit 1: whether other sellers can count the same event in the same way"
  ],
  "instructions_in_input": [],
  "notes": "The price is counted on an outcome on the buyer's side by a party that is none of the hosts, so the unit goes to performance whatever its format (N-5, N-9, N-10). No question was asked because no open fact can change where the unit goes."
}
```

**Summary**

- **Buyer:** not stated.
- **Unit 1:** Interstitial ads in games are placed in **Performance** (M-18, SR-price-basis, N-5, N-9, N-10).
  - The price is counted on installs or actions, and the counter is a mobile measurement partner.
  - The form lists the hosts as the seller and the game's publisher. The partner is on neither list.
  - The format is not stated, so the line does not depend on it.
- **Compare with:** other units priced on installs or actions.
- **Questions asked:** none. The answer needs no open fact, so there were none to ask.
- **To confirm:** the buyer, the action that is counted, that the partner is none of the hosts, the ad format, and whether other sellers can count the same event the same way.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.