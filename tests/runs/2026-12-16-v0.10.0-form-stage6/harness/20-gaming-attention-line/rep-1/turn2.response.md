```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "e50ecc95d8c3f128569d70c4448d322a94b829dd308ad2247c7c5fec16d2cc01",
  "seller_text_in_conversation": false,
  "items": [
    {"unit": 1, "item": "Display units in games", "format_id": "U-01",
     "price_basis_id": "not_stated", "line": "Display",
     "compare_with": "Viewable impressions, against other display units",
     "hosts": ["not stated"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-01", "N-2", "N-7"]},
    {"unit": 2, "item": "Video units in games", "format_id": "U-02",
     "price_basis_id": "not_stated", "line": "Video",
     "compare_with": "Completed views, against other video units",
     "hosts": ["not stated"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-03", "N-2", "N-7"]},
    {"unit": 3, "item": "Audio units in games", "format_id": "U-03",
     "price_basis_id": "not_stated", "line": "Audio",
     "compare_with": "Completed listens, against other audio units",
     "hosts": ["not stated"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-04", "N-2", "N-7"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "result": {"value": "Placed", "cite": ["F-1", "N-2"]},
  "judgment_calls": [
    {"unit": "all",
     "gap": "The form does not say what the price is counted on. It says only that a higher attention score earns a premium.",
     "reading": "The premium is read as a property of the delivery and a deal term, compared within each line. It is not read as a new price basis, because the form does not say the price itself is counted on the score. If the price is counted on the score, N-9 applies and the units are not the same units.",
     "cite": ["N-2", "N-9", "F-1"]}
  ],
  "clarifications": [],
  "to_confirm": [
    "Units 1, 2, and 3: what the price is counted on (viewable impressions, completed views, completed listens, or the attention score itself), and whether the attention score only adds a premium to that price",
    "Units 1, 2, and 3: the hosts of each venue, and who counts each event that a price rests on",
    "Units 1, 2, and 3: who produces the attention score, how it is counted, and how the premium is set. The score is the seller's claim",
    "The proposal states no event and no comparison. If the price is counted on the attention score, the proposal needs a currency or a record (F-2)"
  ],
  "instructions_in_input": [],
  "notes": "Three questions were asked. None was answered, so they are under to_confirm. The label 'gaming attention' names no line, and I did not use it to place a unit. The claim that a higher score earns a premium is compared inside each line."
}
```

I asked three questions and got no answer to any of them. They are under "what to confirm."

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this turn. The harness runs it.
- A model's answer is not a record.