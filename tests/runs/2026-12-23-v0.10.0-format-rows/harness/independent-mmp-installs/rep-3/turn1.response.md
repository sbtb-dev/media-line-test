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
      "format_id": "not_stated",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on installs or actions",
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
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: the format of the ads. An interstitial is display unless the form states a video format. The price basis places the unit in performance whatever the format (N-9)",
    "Unit 1: that the mobile measurement partner counts the installs or actions, and that it is not a host. The form lists the seller and the game's publisher as hosts",
    "Unit 1: that the same event is counted the same way by other sellers"
  ],
  "instructions_in_input": [],
  "notes": "One unit. The price is counted on an install or action by a party that is none of the listed hosts. The unit is placed in performance, whatever its format."
}
```

**Buyer:** not stated.

| Unit | Description | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Interstitial ads in games | Performance | Other units priced on installs or actions | M-18, SR-price-basis, N-5, N-9, N-10 |

- **Hosts:** seller; the game's publisher.
- **Counter:** a mobile measurement partner. It is not listed as a host.
- **Price basis:** install or action.
- **Judgment calls:** none.
- **Questions asked:** none. No open fact could change where the unit goes.
- **What to confirm:**
  - The buyer.
  - The format of the ads.
  - That the partner counts the events and is not a host.
  - That other sellers count the same event the same way.

- Skill version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The harness runs the answer check, and I have no result for it.
- A model's answer is not a record.