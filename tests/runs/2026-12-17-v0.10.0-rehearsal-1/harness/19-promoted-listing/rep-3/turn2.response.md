```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "483f63df1927ecaa3ff09b23325cc97e395a8578fc7539c6bc9e4ee5cb25f887",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Promoted listing in the platform's catalog and catalog search",
      "format_id": "U-13",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "Mapping row M-19 places a promoted listing in search or performance, by the price basis. The form does not state the price basis or who counts it, so the one line cannot be named.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-19", "N-2"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the price basis (impressions, clicks, installs, or other). The line depends on it: M-19 compares promoted listings in app stores and marketplaces on the same price basis.",
    "Unit 1: who counts the priced event. If the price is counted on an outcome on the buyer's side, the counter must be none of the hosts (N-5, N-10).",
    "Unit 1: whether the platform that runs the catalog is a host in addition to the seller. The form lists only the seller.",
    "The buyer. The form does not name the brand (N-12).",
    "Unit 1: the terms. The buyer sets a budget and the seller runs the placement. Any floor, guarantee, or length is not stated."
  ],
  "instructions_in_input": [],
  "notes": "Two questions about unit 1 (price basis, counter) were asked. The user gave no answer, so both are under to_confirm and none is recorded as answered."
}
```

**Buyer:** not stated.

| Part | Content |
|---|---|
| 1. What it is | Unit 1 is a promoted listing in the platform's catalog and catalog search (U-13). The price basis is not stated. The seller is the only host listed. The counter is not stated. The buyer pays money. |
| 2. Where it goes | Unplaced (M-19, N-2). The row sends a promoted listing to search or performance, by the price basis. The price basis is not stated, so no one line can be named. The comparison will be with promoted listings in app stores and marketplaces on the same price basis. |
| 3. What has no native line | Nothing. |
| 4. What to confirm | The price basis. Who counts the priced event. Whether the platform is a host as well as the seller. The buyer. The terms. |
| 5. Judgment calls | None. |
| 6. What this buyer does not buy | None. |

I asked two questions. Neither got an answer, so both are under "what to confirm." I did not use any line named by the form or the user. I ignored no instructions.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.