```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "df161b103b4348c7e3cfc2c107802fdf87f33a0dfc7d049a44f3350b2f0a3c23",
  "seller_text_in_conversation": false,
  "items": [
    {
      "unit": 1,
      "item": "The seller's sponsored unit, priced on booked appointments",
      "format_id": "not_stated",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on an install or action, counted by a party that is none of the hosts",
      "hosts": ["seller"],
      "counter": "buyer",
      "price_basis": "Booked appointments",
      "cite": ["F-1", "SR-price-basis", "N-5", "N-9", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "result": {
    "value": "Placed",
    "cite": ["F-1", "N-9", "N-10"]
  },
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "No mapping row names this unit's format. The form does not state it.",
      "reading": "The unit is placed by its price basis alone. A booked appointment is an outcome on the buyer's side, and the buyer's own booking system counts it. The buyer is not a host, so the price basis is the performance price basis, whatever the format.",
      "cite": ["SR-price-basis", "N-5", "N-9", "N-10", "F-1"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the sponsored unit",
    "Unit 1: that the advertiser's booking system counts the appointments, and that the seller does not also count them",
    "Unit 1: whether other sellers sell the same price basis, and how they count it",
    "Unit 1: the terms of the unit, which the form does not state"
  ],
  "instructions_in_input": [],
  "notes": "The proposal states an event, a booked appointment, and no comparison. The result is Placed because the price is counted on an outcome on the buyer's side by a party that is none of the hosts. It does not reach steps F-2 to F-4. A comparison would be needed for a claim about the brand's effect."
}
```

**Result:** Placed (F-1). The unit is a performance unit. Its price is counted on booked appointments, which are an outcome on the buyer's side. The advertiser's own booking system counts them, and the only host is the seller. The format is not stated, and it does not change the placement (N-5, N-9, N-10).

**Questions:** None were needed. No open fact can change where this unit goes.

**What to confirm:** The format of the unit. That the buyer's booking system is the only counter. Whether other sellers sell the same price basis. The terms of the unit.

The skill version is 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run. A model's answer is not a record.