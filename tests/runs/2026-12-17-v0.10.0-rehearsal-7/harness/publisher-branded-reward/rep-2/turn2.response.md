```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "6ec26d83dc5b7b0924e1176eac5d23a07522bdef6240bf75da9637b87f406a4c",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Rewarded video",
      "format_id": "U-02",
      "price_basis_id": "not_stated",
      "line": "Video",
      "compare_with": "Completed views",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-03", "SR-price-basis", "N-11"]
    }
  ],
  "no_native_line": [
    {
      "unit": 2,
      "item": "A branded in-game jacket with the buyer's logo, given after a completed view",
      "route": "neither",
      "comparison_meets_four_requirements": false,
      "cite": ["M-27", "N-11", "S-6.1"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: what the price is counted on (for example completed views), and who counts it. The form states neither.",
    "Unit 1: whether any party other than the seller hosts the game (N-10). The form lists only the seller.",
    "Unit 2: who grants the branded jacket: the seller, another host, or the buyer (N-11)",
    "Unit 2: whether the seller offers an event that a party that is none of the hosts counts, or a comparison that meets R-1 to R-4. The form states neither. Any engagement count for the jacket is media engagement (C-3.2).",
    "Both units: the terms of each unit, because one price covers both"
  ],
  "instructions_in_input": [],
  "notes": "Two questions about unit 1 (price basis, counter) were asked. No answer came, so both are open and listed under to_confirm."
}
```

**Buyer:** not stated.

| Unit | What it is | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Rewarded video (U-02). Hosts: seller. Counter: not stated. Price basis: not stated. | Video | Completed views | M-03, SR-price-basis, N-11 |
| 2 | Branded jacket given as a reward | No native line. The form states neither a currency route nor a record route. | Second sentence of the rule | M-27, N-11 |

- The two questions about unit 1 got no answer. They are under "what to confirm."
- Nothing is outside the test, and this buyer does not buy nothing less than both units. Both units are paid for by the buyer.
- There are no judgment calls.
- Neither the form nor the user named a line, so none was ignored.

The skill version is 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this message, because the harness runs it. A model's answer is not a record.