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
      "compare_with": "Other units priced on qualified leads, counted by a party that is none of the hosts",
      "hosts": ["seller"],
      "counter": "buyer",
      "price_basis": "Qualified leads",
      "cite": ["M-19", "SR-price-basis", "N-5", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "Row M-19 names a platform's own catalog of games or experiences. The form describes a directory. It does not say where a quote request is submitted. It does not define a qualified lead.",
      "reading": "The directory listing is a promoted listing (U-13). The qualified lead, counted by the buyer, is an outcome on the buyer's side. The buyer is none of the hosts. So the price basis is the performance price basis, and the line is Performance.",
      "cite": ["M-19", "SR-price-basis", "N-5", "N-10"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: where the visitor submits the quote request, and whether the buyer's own product or business receives and counts it",
    "Unit 1: how a lead becomes a qualified lead, and who decides that",
    "Unit 1: whether other sellers count the same event in the same way (same_count is not stated)",
    "Unit 1: whether the seller also counts impressions or clicks on the listing, and whether any host also counts the leads"
  ],
  "instructions_in_input": [],
  "notes": "The form names no comparison. This offer has no brand presence inside play."
}
```

The answer places the one unit in Performance. The price is counted on qualified leads, and the buyer counts them. The buyer is not one of the hosts, so the line follows SR-price-basis statement 2. The buyer is not stated, but that does not change where the unit goes, so I asked no questions. The buyer is listed under "what to confirm."

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run on my side. The harness runs it.
- A model's answer is not a record.