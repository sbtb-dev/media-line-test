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
      "cite": ["M-18", "SR-price-basis", "N-5", "N-9", "N-10"]
    }
  ],
  "result": {
    "value": "Placed",
    "cite": ["F-1", "N-5", "N-9"]
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the sponsored unit, which the form does not name",
    "Unit 1: that the seller is the only host of the venue, and that no other party that runs or is paid on the buy counts the appointments",
    "Unit 1: that the advertiser's own booking system counts the appointments, and how it ties an appointment to the unit",
    "The terms of the unit, which the form leaves out apart from who counts"
  ],
  "instructions_in_input": [],
  "notes": "The price is counted on an outcome on the buyer's side, an appointment. A party that is none of the hosts counts it. So the unit is in performance, whatever its format. The label 'sponsored unit' is not used to place the unit. The form states an event with no comparison. This does not change the result, because F-1 places the unit. No question was asked, because the format cannot change the placement."
}
```

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run.
A model's answer is not a record.