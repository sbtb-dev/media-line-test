```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "1f9648fc07559198711e85a82e0f2a1d7e8c801ad5d880d1c3b1d250ee16788e",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Promoted listing in the platform's catalog and catalog search",
      "format_id": "U-13",
      "price_basis_id": "P-08",
      "line": "Search",
      "compare_with": "Promoted listings in app stores and marketplaces, on the same price basis: a click or an impression",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the listing",
      "cite": ["M-19", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand (N-12)",
    "The seller: the form does not name it",
    "Unit 1: whether any party besides the seller hosts the catalog, because the form lists only the seller as host (N-10)",
    "Unit 1: whether the seller counts impressions of the listing as well as clicks, and how a click is defined and counted",
    "Unit 1: the terms of the unit, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "A click on a listing is an event on the seller's surface, not an outcome on the buyer's side (C-3.2). It is therefore not the performance price basis. The seller's click count is a host count. The form names no line, and none was used."
}
```

**Buyer:** not stated. The form lists the buyer as the payer of unit 1.

| Part | Content |
|---|---|
| 1. What it is | Unit 1 is a promoted listing in the platform's own catalog and catalog search (U-13). The price basis is clicks on the listing. The hosts are the seller. The seller counts the clicks. |
| 2. Where it goes | Unit 1 goes in **Search**. Compare it with promoted listings in app stores and marketplaces on the same price basis, a click or an impression (M-19). The price is counted on the listing's own price basis, so statement 1 of SR-price-basis applies. |
| 3. No native line | None. |
| 4. To confirm | The buyer and the seller are not named. Confirm whether another party also hosts the catalog. Confirm how a click is defined and counted, and whether impressions are counted too. Confirm the terms of the unit. |
| 5. Judgment calls | None. The placement rests on a stated row and a stated second rule. |
| 6. Not bought by this buyer | None. |

I asked no questions. No open fact could change where the unit goes.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.