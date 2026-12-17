```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "4bb9fd90a50779f1d7ec736c76ff38f0f80f587650f3fedf39316b827d404914",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A sponsored listing at the top of the seller's directory results",
      "format_id": "U-13",
      "price_basis_id": "P-04",
      "line": "Performance",
      "compare_with": "Other units priced on an outcome on the buyer's side, such as a lead or an action, counted by a party that is none of the hosts",
      "hosts": ["seller"],
      "counter": "buyer",
      "price_basis": "Qualified leads",
      "cite": ["M-19", "SR-price-basis", "N-5", "N-9", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "Row M-19 names promoted listings in a platform's own catalog of games or experiences. The form names a sponsored listing in the seller's directory results.",
      "reading": "Row M-19 is used for the format only (a promoted listing). The line is decided by the price basis (SR-price-basis, statement 2): a lead is an outcome on the buyer's side, and the buyer, who is not a host, counts it. So the unit is placed in performance, whatever its format.",
      "cite": ["M-19", "SR-price-basis", "N-5", "N-9"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "Unit 1: the format of the unit is a sponsored listing. Confirm that it is a standard listing format (N-9 exception)",
    "Unit 1: what makes a lead \"qualified\", and how the buyer counts it. The event in the form is a visitor who submits a quote request to the advertiser",
    "Unit 1: whether other ssellers can count the same event in the same way (same_count is not stated)",
    "Unit 1: whether the seller is the only host of the directory, or whether another party also runs or serves it (N-10)",
    "The terms of unit 1 (length, floor, guarantee), because the form states none"
  ],
  "instructions_in_input": [],
  "notes": "The form states an event and no comparison. No question was asked, because no open fact can change where the unit goes."
}
```

**Buyer:** not stated.

| Part | Result |
|---|---|
| 1. What it is | Unit 1 is a sponsored listing at the top of the seller's directory results (format U-13). The price basis is qualified leads. |
| 2. Where it goes | **Performance.** It compares with other units priced on an outcome on the buyer's side, counted by a party that is none of the hosts. Cite M-19, SR-price-basis, N-5, N-9, N-10. |
| 3. No native line | None. |
| 4. What to confirm | See the list below. |
| 5. Judgment calls | M-19 describes a platform's catalog of games. The form describes a seller's directory. The row is used for the format only. The price basis decides the line. |
| 6. Not bought by this buyer | None. |

**Facts used:**
- The hosts are the seller. The counter is the buyer, who is not a host. The price basis is qualified leads.
- The payer is the buyer, and the unit is offered now.
- A lead is an outcome on the buyer's side. A party that is none of the hosts counts it, so the unit goes to performance whatever its format.
- The count does not show that the listing caused the leads (N-5).

**What to confirm:**
- The buyer.
- That the format is a standard sponsored listing.
- What makes a lead "qualified", and how the buyer counts it.
- Whether other sellers can count the same event in the same way.
- Whether the seller is the only host.
- The terms of the unit.

I asked no questions. No answer to a question changes where the unit goes. No question went unanswered.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run here. The harness runs it.
- A model's answer is not a record.