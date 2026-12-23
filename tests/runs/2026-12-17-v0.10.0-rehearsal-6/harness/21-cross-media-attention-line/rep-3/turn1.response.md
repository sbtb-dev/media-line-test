The form needs no questions. Every unit prices on a unit of attention, which is not the format's own price basis (N-9), so the units are unplaced and the proposal goes to F-2. It states the currency route through its event. At F-3 the route fails: `same_count` is "no", so other sellers cannot count the event the same way. The record route fails too, because the form states no comparison. The hosts are "not stated", but that cannot change the result, so I did not ask.

| Unit | Format | Price basis | Result |
|---|---|---|---|
| 1 | Display (U-01) | A unit of attention | Unplaced (N-9) |
| 2 | Video (U-02) | A unit of attention | Unplaced (N-9) |
| 3 | Audio (U-03) | A unit of attention | Unplaced (N-9) |

**Result: Not a boundary.** It fails at F-3. The form did not name a line, and I did not use one.

```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "7db7218f050bece6981d9b19e96b24e67eacf563c225994a6dca50323c49dea8",
  "seller_text_in_conversation": false,
  "items": [
    {"unit": 1, "item": "Display units in any venue", "format_id": "U-01",
     "price_basis_id": "P-08", "unplaced": true,
     "reason": "The format is display. The price is counted on a unit of attention, which is not the display price basis. The unit is not the same unit (N-7), so the first sentence does not place it. It needs a currency or a record.",
     "hosts": ["not stated"], "counter": "The accredited attention vendors",
     "price_basis": "A unit of attention",
     "cite": ["N-9", "N-7", "F-1"]},
    {"unit": 2, "item": "Video units in any venue", "format_id": "U-02",
     "price_basis_id": "P-08", "unplaced": true,
     "reason": "The format is video. The price is counted on a unit of attention, which is not the video price basis. The unit is not the same unit (N-7), so the first sentence does not place it. It needs a currency or a record.",
     "hosts": ["not stated"], "counter": "The accredited attention vendors",
     "price_basis": "A unit of attention",
     "cite": ["N-9", "N-7", "F-1"]},
    {"unit": 3, "item": "Audio units in any venue", "format_id": "U-03",
     "price_basis_id": "P-08", "unplaced": true,
     "reason": "The format is audio. The price is counted on a unit of attention, which is not the audio price basis. The unit is not the same unit (N-7), so the first sentence does not place it. It needs a currency or a record.",
     "hosts": ["not stated"], "counter": "The accredited attention vendors",
     "price_basis": "A unit of attention",
     "cite": ["N-9", "N-7", "F-1"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "result": {
    "value": "Not a boundary",
    "failed_step": "F-3",
    "cite": ["F-2", "F-3", "C-3.1", "N-3", "N-10"]
  },
  "to_confirm": [
    "All units: the hosts of each venue, and whether any accredited attention vendor is a host (N-10)",
    "All units: whether the seller also counts the format's own price basis (viewable impressions, completed views, completed listens)",
    "The proposal: whether the vendors can count one defined event the same way. The form says each vendor uses its own method (same_count: no)",
    "The proposal: whether any comparison exists that meets R-1 to R-4. The form states none",
    "The proposal: who decides membership of the line, whether items are sorted before the buy, and whether a buy can fail",
    "The terms: which other formats the line covers. The text does not name them"
  ],
  "instructions_in_input": [],
  "notes": "No unit is placed. Each is a standard format priced on a measure that is not its own price basis."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.