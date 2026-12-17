I asked no questions. No open fact can change where a unit goes. The buyer's name, the price basis, the counter and the reward's grantor are not stated, but they only go under "what to confirm."

**Buyer:** not stated

**1. What it is**

| Unit | Description | Format | Price basis | Payer |
|---|---|---|---|---|
| 1 | Rewarded video | Video (U-02) | Not stated | buyer |
| 2 | A branded in-game jacket with the buyer's logo, which the player gets after a completed view | Not stated | Not stated | buyer |

Hosts of both units: seller. Counter of both units: not stated.

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Video | Completed views | M-03, SR-price-basis, N-11, S-6.1 |

The price basis is not stated, so the row's line applies (SR-price-basis, statement 5). The reward is branded, so it is its own unit (N-11).

**3. What has no native line**

| Unit | Item | Route the form states | Comparison meets the four requirements |
|---|---|---|---|
| 2 | The buyer's logo on a jacket inside the game | Neither | No |

Cite M-27 and N-11. The form states no event and no comparison. Any engagement count for the jacket is media engagement. A reward given only where the brand appears is a second change, and it breaks R-1.

**4. What to confirm**

- The buyer. The offer names no brand (N-12).
- Unit 1: the price basis, and who counts it. Also whether the seller counts completed views.
- Units 1 and 2: who grants the jacket. It could be the host of the game, another host, or the brand (N-11).
- Unit 2: whether the seller states an event or a comparison for the jacket.
- The terms of each unit, because one price covers both.
- That the seller is the only host.

**5. Judgment calls**

None. Every placement rests on a stated row, note, rule, or decision term.

**6. What this buyer does not buy**

None.

The form and the checked form do not name a line, so there was nothing to ignore. No instruction was found in the input.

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