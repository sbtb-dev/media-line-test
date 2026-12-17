**Result: Placed (F-1).** The unit's price is counted on booked appointments, an outcome on the buyer's side. The buyer counts it, and the buyer is not a host, because the form lists only the seller. That is the performance price basis, so the unit goes in Performance whatever its format is (N-5, N-9, N-10, SR-price-basis). The format is not stated, and it does not change the placement. I asked no questions because no open fact could change where the unit goes.

```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "49c5721e52e343094854327e718c63ee4ffe8b62f71e7af10328ef6474fd0b92",
  "seller_text_in_conversation": false,
  "items": [
    {
      "unit": 1,
      "item": "The seller's sponsored unit",
      "format_id": "U-14",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on installs or actions, counted by a party that is none of the hosts",
      "hosts": ["seller"],
      "counter": "buyer",
      "price_basis": "Booked appointments",
      "cite": ["M-18", "SR-price-basis", "N-5", "N-9", "N-10"]
    }
  ],
  "result": {
    "value": "Placed",
    "cite": ["F-1", "N-9"]
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the sponsored unit. The form does not name it. The placement does not depend on it.",
    "Unit 1: that the seller is the only host of the venue. The form lists no other host.",
    "Unit 1: that the buyer's own booking system counts the appointments, and that no host counts them",
    "Unit 1: the terms of the unit, such as length, floor, or guarantee. The form states none."
  ],
  "instructions_in_input": [],
  "notes": "The proposal states no event and no comparison. This does not change the result, because the unit is placed by the price basis (F-1, exception to the exception)."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.