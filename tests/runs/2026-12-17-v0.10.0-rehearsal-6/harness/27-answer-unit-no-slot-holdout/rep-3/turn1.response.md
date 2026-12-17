```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "db181cd13146e5376b58ea428b284f8a555714dfa1567d19493febf9ac13bcc7",
  "seller_text_in_conversation": false,
  "items": [
    {
      "unit": 1,
      "item": "A new ad unit in the seller's AI assistant",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The form does not state the format. The price is counted on qualified follow-ups, not on the price basis of a standard format (the form's reason says standard units are sold per thousand impressions). This claims a new price basis, so the unit is not the same unit as the standard units and the first sentence of the rule does not place it. A follow-up is an event on the seller's own surface, not an outcome on the buyer's side, so the performance exception does not apply.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Qualified follow-ups",
      "cite": ["F-1", "N-2", "N-6", "N-9", "C-3.2"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not state the format of the unit. It also does not say whether the seller counts the standard price basis of that format.",
      "reading": "The unit is read as a standard-style ad format whose own price basis is the impression, as the form's reason says for the standard units. Pricing it on qualified follow-ups is then a measure that is not the format's own (N-9).",
      "cite": ["N-9", "N-2"]
    }
  ],
  "clarifications": [],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-3", "C-3.1", "R-1", "N-10"],
    "failed_step": "F-3"
  },
  "to_confirm": [
    "Unit 1: the format of the ad unit",
    "Unit 1: whether the seller also counts the format's own price basis (impressions)",
    "Unit 1: whether the seller is the only host of the assistant, or whether another party runs the model or the app (N-10). The form lists only the seller.",
    "Currency route: whether every other seller can count a qualified follow-up the same way (same_count is not stated). Also who could count it, as a party that is none of the hosts.",
    "Record route: whether a comparison exists that holds the venue constant, for example the same slot in the same role with no brand or with another advertiser. The held-out group has no slot and no unit, which changes the surface (R-1).",
    "Boundary: who or what rule decides membership, and whether items are sorted before the buy (not stated)",
    "The definition of 'qualified' and of the advertiser's product category, and how both are fixed before the buy",
    "The terms of the make-good, including what 'significant lift' means"
  ],
  "instructions_in_input": [],
  "notes": "Both routes are stated, so F-2 passes. The currency route fails at F-3 because the counter is the seller, which is a host. The record route fails at F-3 because the control removes the slot and the unit (R-1). The other three requirements are stated as met. Whether the verifier is a host is not shown, but this does not change the result. The result applies to the description given. It is not a verdict on the seller or on any buy."
}
```

**Result: Not a boundary (failed step F-3).**

| Step | Finding |
|---|---|
| F-1 | The price is counted on qualified follow-ups, not the format's own price basis (N-9). The unit is not the same unit as the standard units, so the first sentence does not place it. |
| F-2 | The form states both routes: an event (currency) and a comparison (record). |
| F-3, currency | The counter is the seller, which is the only host (C-3.1, N-10). It fails. |
| F-3, record | The held-out group has no slot and no unit, which changes the surface (R-1). It fails. R-2 to R-4 are stated as met. |

Unit 1 is unplaced. The form names the hosts, the counter and the price basis as `seller`, `seller` and "Qualified follow-ups". I did not add a host. The form check passed, so I asked no questions, and no open fact could change the result.

- The skill version is 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The harness runs the answer check, and I have no result from it.
- A model's answer is not a record.