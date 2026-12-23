I changed `format_id` to U-14. The entry cites M-18, and the only format of that row is U-14. The form still does not name the format, so that question stays under `to_confirm`. Nothing else changed.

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
      "format_id": "U-14",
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
    "Unit 1: the format of the sponsored unit. The form does not name it. The format U-14 comes from the cited row M-18",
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