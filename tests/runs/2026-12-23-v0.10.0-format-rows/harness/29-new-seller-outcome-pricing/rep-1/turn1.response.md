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
      "compare_with": "Other units priced on an install or action",
      "hosts": ["seller"],
      "counter": "buyer",
      "price_basis": "Booked appointments",
      "cite": ["F-1", "M-18", "N-5", "N-9", "N-10", "SR-price-basis"]
    }
  ],
  "result": {
    "value": "Placed",
    "cite": ["F-1", "N-5", "N-9"]
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the sponsored unit. The form does not name it. It does not change the line, because the price is counted on an outcome on the buyer's side.",
    "Unit 1: that the seller is the only host of the venue. If another party hosts it, the counter must still be none of the hosts.",
    "Unit 1: that the advertiser's own booking system counts the appointments, and that no host counts them.",
    "Unit 1: that other sellers can count a booked appointment in the same way, so that the units are comparable.",
    "The proposal: which formats the label 'sponsored unit' holds. The form lists one unit only."
  ],
  "instructions_in_input": [],
  "notes": "The price is counted on an outcome on the buyer's side. The counter is the buyer, and the buyer is not a host, so the unit is placed in performance whatever its format (N-5, N-9, N-10)."
}
```

**Result: Placed (F-1).**

| Unit | Line | Hosts | Counter | Price basis | Cite |
|---|---|---|---|---|---|
| 1. The seller's sponsored unit | Performance | seller | buyer | Booked appointments | F-1, M-18, N-5, N-9, N-10, SR-price-basis |

- **Why:** a booked appointment is an outcome in the buyer's own business. It is counted by the buyer's own system, and the buyer is not a host. The exception to the exception in F-1 therefore applies. The format is not stated, and it does not change the line.
- **Compare with:** other units priced on an install or action.
- **Judgment calls:** none.
- **Questions asked:** none. No open fact could change where the unit goes.
- **What to confirm:**
  - the format of the unit;
  - that the seller is the only host;
  - that no host counts the appointments;
  - that other sellers count a booked appointment in the same way;
  - which formats the label holds.

Skill version 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this message, because the harness runs it. A model's answer is not a record.