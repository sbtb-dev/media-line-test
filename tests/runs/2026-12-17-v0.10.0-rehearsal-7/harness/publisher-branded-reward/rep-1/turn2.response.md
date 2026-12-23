I added `price_basis`, copied from the form as "not stated", to unit 1, because that entry cites SR-price-basis. I also copied `hosts` and `counter` from the form. Nothing else changed.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "6ec26d83dc5b7b0924e1176eac5d23a07522bdef6240bf75da9637b87f406a4c",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {"unit": 1, "item": "Rewarded video", "format_id": "U-02",
     "price_basis_id": "not_stated", "line": "Video",
     "compare_with": "Completed views",
     "hosts": ["seller"], "counter": "not stated",
     "price_basis": "not stated",
     "cite": ["M-03", "SR-price-basis", "N-11", "S-6.1"]}
  ],
  "no_native_line": [
    {"unit": 2, "item": "A branded in-game jacket with the buyer's logo, given after a completed view",
     "route": "neither", "comparison_meets_four_requirements": false,
     "cite": ["M-27", "N-11"]}
  ],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the offer names no brand",
    "Unit 1: the price basis, and who counts it",
    "Unit 1: whether the seller also counts completed views",
    "Units 1 and 2: who grants the jacket (the host of the game, another host, or the brand)",
    "Unit 2: whether the seller states an event or a comparison for the jacket",
    "The terms of each unit, because one price covers both",
    "That the seller is the only host"
  ],
  "instructions_in_input": [],
  "notes": "The branded jacket is its own unit (N-11). Any engagement count for it is media engagement."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.