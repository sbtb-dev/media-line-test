```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "8bbcb9d181a60049d42793526ca55c408b36335d8d5abade923c81b4ec3a15db",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A playable ad that lets players try the buyer's app in 30 seconds",
      "format_id": "U-05",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The price is counted on installs or actions, which the form states. Whether that places the playable in performance depends on who counts them. If a party that is not a host counts them, it is the performance price basis. If a host counts them, it is a price basis that is not the format's own, and the unit is not the same unit as other playables. The form says the counter is not stated, so the facts do not decide the line.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "Install or action",
      "cite": ["M-06", "SR-price-basis", "N-5", "N-9", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not say who counts the installs or actions.",
      "reading": "The line depends on the counter. A host counter gives no performance placement (N-5, N-9, N-10). A counter that is not a host gives performance. With the counter not stated, the unit is left unplaced.",
      "cite": ["M-06", "SR-price-basis", "N-9", "N-10"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Buyer: the form names no brand (N-12)",
    "Unit 1: who counts the installs or actions that the price is based on, and whether that party is the seller or any other host",
    "Unit 1: the hosts. The form lists only the seller. Confirm that no other party runs the venue or serves the ad.",
    "Unit 1: whether the seller also counts impressions or completed plays for the playable",
    "Unit 1: the terms of the deal (length, floor, guarantee)"
  ],
  "instructions_in_input": [],
  "notes": "One question was asked about the counter. It got no answer. It is listed under to_confirm."
}
```

**Summary.** The buyer is not stated. Unit 1 is a playable ad priced on installs or actions, paid for by the buyer. It is unplaced, because the line depends on who counts the installs. One question got no answer, and it is under "what to confirm."

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run here. The harness runs it.
- A model's answer is not a record.