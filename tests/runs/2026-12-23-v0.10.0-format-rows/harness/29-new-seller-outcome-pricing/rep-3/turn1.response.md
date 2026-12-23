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
      "cite": ["F-1", "M-18", "N-5", "N-9", "N-10", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "judgment_calls": [],
  "clarifications": [],
  "result": {
    "value": "Placed",
    "cite": ["F-1", "N-5", "N-9"]
  },
  "to_confirm": [
    "Unit 1: the format of the sponsored unit. The text does not name it. It does not change the line, because the price is counted on an outcome on the buyer's side",
    "Unit 1: that the seller is the only host of the venue. The form lists only the seller",
    "Unit 1: that the buyer counts the booked appointments, and that the buyer's booking system is not run or paid by a host",
    "Unit 1: whether other sellers price on booked appointments, and whether they count the event in the same way (the form leaves same_count open)",
    "The terms of the unit, such as the length of the deal and any guarantee"
  ],
  "instructions_in_input": [],
  "notes": "The label 'sponsored unit' names no venue or audience. The placement rests on the price basis: a booked appointment is an outcome on the buyer's side, and the buyer is none of the hosts (N-5, N-9, N-10). The form names an event but no comparison, so it states the currency route. The route is not tested here, because the unit is placed in an existing line."
}
```

**Result:** Placed (F-1), in Performance, for the one unit of the form.

| Unit | Format | Price basis | Hosts | Counter | Line |
|---|---|---|---|---|---|
| 1. The seller's sponsored unit | Not stated | Booked appointments | seller | buyer | Performance |

- **Why Performance:** the price is counted on an appointment in the buyer's own booking system. That is an outcome on the buyer's side. The buyer is none of the listed hosts. This is the performance price basis, whatever the format (N-5, N-9, N-10, SR-price-basis, M-18).
- **Questions:** I asked none, because no open fact can change the line.
- **Judgment calls:** none.
- **What to confirm:**
  - The format of the unit.
  - That the seller is the only host.
  - That the buyer counts the appointments, and that its booking system is run by no host.
  - Whether other sellers price on booked appointments in the same way.
  - The terms of the unit.
- **Not given:** I did not use the label "sponsored unit" to place the unit. I gave no price, no recommendation, and no ranking of sellers.

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run here. The harness runs it.
A model's answer is not a record.