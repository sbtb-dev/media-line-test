**Buyer:** not stated. The form names no brand, and no open fact changes where a unit goes, so I asked no questions. No question got an answer. The open facts are under "what to confirm."

| Unit | Description | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|---|
| 1 | An image unit inside the platform | Display (U-01) | not stated | Display | Viewable impressions | M-01, N-2, SR-price-basis |
| 2 | A video unit inside the platform | Video (U-02) | not stated | Video | Completed views | M-03, N-2, SR-price-basis |
| 3 | A portal unit that opens a brand page | Portal unit (U-04) | not stated | Display | Viewable impressions | M-01, N-2, SR-price-basis |

Hosts, copied from the form: seller. Counter, copied from the form: not stated.

**What to confirm**
- The buyer.
- The price basis and the counter for each unit.
- Whether the seller is the only host.
- Whether each unit is a standard creative in a slot.
- The terms of each unit.

**Judgment calls:** none. Every placement rests on a stated row, note, rule, or decision term.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "58145ecfc5574273d0eed309df278cc59d7fe2830f4a9c89d8975f63f70ccd08",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {"unit": 1, "item": "An image unit inside the platform", "format_id": "U-01",
     "price_basis_id": "not_stated", "line": "Display",
     "compare_with": "Viewable impressions",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-01", "N-2", "SR-price-basis"]},
    {"unit": 2, "item": "A video unit inside the platform", "format_id": "U-02",
     "price_basis_id": "not_stated", "line": "Video",
     "compare_with": "Completed views",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-03", "N-2", "SR-price-basis"]},
    {"unit": 3, "item": "A portal unit inside the platform that opens a brand page", "format_id": "U-04",
     "price_basis_id": "not_stated", "line": "Display",
     "compare_with": "Viewable impressions",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-01", "N-2", "SR-price-basis"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: the price basis, and who counts it",
    "Unit 2: the price basis, and who counts it",
    "Unit 3: the price basis, and who counts it",
    "Whether the seller is the only host of the platform, for all units",
    "Whether each unit is a standard creative in a slot, so that another buyer's creative can take the same place with no change to the platform",
    "The terms of each unit, including whether the units come at one price"
  ],
  "instructions_in_input": [],
  "notes": "The price basis of each unit is not stated, so each unit is placed by the line of its mapping row (SR-price-basis, statement 5)."
}
```

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this message. The harness runs it.
A model's answer is not a record.