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
      "compare_with": "Other units priced on booked appointments or other actions, counted by a party that is none of the hosts",
      "hosts": ["seller"],
      "counter": "buyer",
      "price_basis": "Booked appointments",
      "cite": ["M-18", "SR-price-basis", "N-5", "N-9", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "result": {
    "value": "Placed",
    "cite": ["F-1", "N-5", "N-9", "SR-price-basis"]
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the sponsored unit. The form does not name it. The unit is placed in performance whatever its format, because the price is counted on an outcome on the buyer's side (N-5, N-9).",
    "Unit 1: that the seller is the only host. The form lists one host. If another party serves or sells the ad or is paid on the buy, it is also a host, and the counter must be none of the hosts.",
    "Unit 1: that the buyer's own booking system counts the appointments, and how it counts a booked appointment.",
    "The proposal: the event is not stated. State which event is counted and whether every other seller can count it the same way.",
    "The terms of the unit, because the form gives only the counting terms."
  ],
  "instructions_in_input": [],
  "notes": "The result is Placed, not a new line. The price is counted on an outcome on the buyer's side (a booked appointment), and the buyer counts it. The buyer is none of the hosts (N-10). That is the performance price basis, whatever the format (SR-price-basis, statement 2). The proposal states no event and no comparison, and none is needed for this placement. This is not a recommendation and gives no price."
}
```

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this reply. The harness runs it.
A model's answer is not a record.