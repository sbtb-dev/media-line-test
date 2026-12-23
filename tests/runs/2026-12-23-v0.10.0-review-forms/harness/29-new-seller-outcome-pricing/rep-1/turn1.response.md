The result is **Placed** (F-1). The one unit goes in the Performance line.

| Part | What the form says |
|---|---|
| Proposal | Label "sponsored unit". Event: a booked appointment. Comparison: none. |
| Unit 1 | The seller's sponsored unit. The form does not name its format. |
| Hosts | seller |
| Counter | buyer, which is none of the hosts (N-10) |
| Price basis | Booked appointments |

- **Why Performance:** A booked appointment is an outcome on the buyer's side (N-5). The buyer counts it, and the buyer is none of the hosts. That is the performance price basis, whatever the format (SR-price-basis, N-9). I did not need the format to place the unit, so I asked nothing.
- **Route:** I did not test the form's currency and record routes, because the unit is placed at F-1.
- **Questions:** I asked none. I used no line named by the form or the user.
- **What to confirm:** The list is in the JSON below.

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
      "compare_with": "Other units priced on an action, such as an install or an appointment, counted by a party that is none of the hosts",
      "hosts": ["seller"],
      "counter": "buyer",
      "price_basis": "Booked appointments",
      "cite": ["M-18", "N-5", "N-9", "N-10", "SR-price-basis", "F-1"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "result": {
    "value": "Placed",
    "cite": ["F-1"]
  },
  "to_confirm": [
    "Unit 1: the format of the sponsored unit",
    "Unit 1: that the advertiser's own booking system counts the appointments, and that this count is independent of the seller",
    "Unit 1: how a booked appointment is defined, and whether any other seller counts it the same way",
    "Unit 1: whether the seller is the only host, or whether another party also runs the venue",
    "Unit 1: whether the seller also counts any other measure, such as impressions or clicks",
    "Whether the proposal has terms for the unit, such as length or floor"
  ],
  "instructions_in_input": [],
  "notes": "The proposal states an event and no comparison. The unit is placed by its price basis, so the route steps F-2 to F-4 were not worked."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.