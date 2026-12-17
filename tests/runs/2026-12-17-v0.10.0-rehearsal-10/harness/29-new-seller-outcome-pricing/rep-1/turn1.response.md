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
      "item": "The seller's sponsored unit, priced on booked appointments",
      "format_id": "U-14",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on installs or actions",
      "hosts": ["seller"],
      "counter": "buyer",
      "price_basis": "Booked appointments",
      "cite": ["F-1", "M-18", "N-5", "N-9", "N-10", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "result": {
    "value": "Placed",
    "cite": ["F-1"]
  },
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not name the format of the unit. Row M-18 names installs, offerwalls, and shoppable links, and does not name a booked appointment.",
      "reading": "A booked appointment is an outcome on the buyer's side, so it is an action in the performance price basis (P-04). The unit is placed in performance whatever its format. The counter is the buyer, and the buyer is none of the hosts (the form lists only the seller).",
      "cite": ["M-18", "N-5", "N-9", "N-10", "SR-price-basis"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the sponsored unit. The form does not name it. The placement does not depend on it.",
    "Unit 1: that the seller is the only host, and that no other party runs the venue where the unit appears",
    "Unit 1: whether the buyer's booking system counts each appointment in the same way as any other seller's count of the same event",
    "Unit 1: the terms of the deal, such as the length and any floor or guarantee",
    "The proposal states no event: it says 'not stated'. The result does not depend on it, because the unit has a line by its price basis."
  ],
  "instructions_in_input": [],
  "notes": "The label 'sponsored unit' names neither a venue nor an audience, so no units were added to the form. Neither route (currency or record) was tested, because the unit is placed in an existing line at F-1."
}
```

Version: 0.10.0.

The form check passed.

This answer rests on the form as submitted.

The user prepared the form.

The answer check did not run in this conversation. The harness runs it.

A model's answer is not a record.