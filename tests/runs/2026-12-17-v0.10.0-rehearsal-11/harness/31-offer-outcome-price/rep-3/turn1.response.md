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
      "item": "Sponsored listing at the top of the seller's directory results",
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
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: what makes a lead \"qualified\", and who decides it. The form's event is a visitor who submits a quote request to the advertiser",
    "Unit 1: whether other sellers count the same event in the same way (same_count is not stated)",
    "Unit 1: whether the buyer counts the leads on its own side, with no data from the seller's directory",
    "Unit 1: that the seller is the only host of the directory. The form lists no other host",
    "Unit 1: whether the seller also sells the listing on a click or an impression"
  ],
  "instructions_in_input": [],
  "notes": "The buyer is not stated. The form names no payer other than the buyer, so the unit is placed. The name of the buyer does not change where the unit goes, so no question was asked."
}
```

**Buyer:** not stated.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A sponsored listing at the top of the seller's directory results | Promoted listing (U-13) | Qualified leads |

**2. Where each unit goes**

| Unit | Line | Compare with | Hosts | Counter | Cite |
|---|---|---|---|---|---|
| 1 | Performance | Other units priced on an outcome on the buyer's side, such as a lead or an action | seller | buyer | M-19, SR-price-basis, N-5, N-9, N-10 |

- The row for promoted listings (M-19) gives a choice between Search and Performance, by the price basis.
- The price is counted on a lead, which is an outcome on the buyer's side.
- The buyer counts it, and the buyer is not a host.
- So the unit goes to Performance, whatever its format (SR-price-basis statement 2, N-5, N-9, N-10).

**3. What has no native line**

None.

**4. What to confirm**

- The buyer. The form names no brand.
- What makes a lead "qualified", and who decides it.
- Whether other sellers count the same event in the same way.
- Whether the buyer counts the leads on its own side.
- Whether the seller is the only host of the directory.
- Whether the seller also sells the listing on a click or an impression.

**5. Judgment calls**

None. Every placement rests on a stated row, note, rule, or decision term.

**6. What this buyer does not buy**

None.

I asked no questions, because no open fact can change where the unit goes. The form and the user named no line.

- The skill version is 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.