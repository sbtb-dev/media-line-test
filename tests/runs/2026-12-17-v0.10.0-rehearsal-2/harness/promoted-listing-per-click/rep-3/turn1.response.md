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
      "compare_with": "Promoted listings in app stores and marketplaces, on the same price basis",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the listing",
      "cite": ["M-19", "N-2", "N-7"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "Row M-19 gives a choice between two lines by the price basis. No row or note says which line a price counted on clicks on a listing belongs to.",
      "reading": "A click on a listing in catalog search is read as the price basis of a promoted listing, so the unit is placed in Search. It is not an install or an action on the buyer's side counted by a party that is not a host, and the form names the seller, a host, as the counter.",
      "cite": ["M-19", "N-5", "N-10"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Unit 1: whether the platform that runs the catalog is the seller, and whether any other party is a host of the venue",
    "Unit 1: whether a party that is not a host also counts the clicks, and how a click is defined",
    "Unit 1: the terms of the unit (length, floor, guarantee), because the form states none"
  ],
  "instructions_in_input": [],
  "notes": "No question was asked. No open fact (the buyer, the seller's name) changes where the unit goes."
}
```

**Summary:** Unit 1 is placed in Search by M-19. You compare it with other promoted listings in app stores and marketplaces on the same price basis, which is clicks. This rests on a judgment call, and the answer lists it.

No question was asked, so none went unanswered. The open facts are under "what to confirm."

- Version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run here. The harness runs it.
- A model's answer is not a record.