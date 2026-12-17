```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "8bbcb9d181a60049d42793526ca55c408b36335d8d5abade923c81b4ec3a15db",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A playable ad that lets players try the buyer's app in 30 seconds",
      "format_id": "U-05",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The price is counted on an install or action, which is an outcome on the buyer's side. The form does not say who counts it. If a party that is none of the hosts counts it, the unit is performance. If a host counts it, N-9 applies. The counter must be known to decide.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "Install or action",
      "cite": ["M-06", "SR-price-basis", "N-5"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand",
    "Unit 1: who counts the installs or actions, and whether that party is none of the hosts",
    "Unit 1: whether the seller is the only host, or whether another party runs the game or app where the playable appears",
    "Unit 1: whether the seller also counts impressions or completed plays"
  ],
  "instructions_in_input": [],
  "notes": "One question was asked about who counts the installs or actions. No user was present, so it got no answer. It is listed under to_confirm."
}
```

**Summary.** The buyer is not stated. Unit 1 is a playable ad (U-05) priced on an install or action (P-04). The seller is the only host the form lists. The payer is the buyer, paying money, and the unit is offered now.

The unit is unplaced (M-06, SR-price-basis, N-5). A playable priced on an outcome on the buyer's side is performance only if a party that is none of the hosts counts it. The form says "not stated" for the counter, so the line cannot be decided.

One question got no answer. It is under "what to confirm."

- The skill version is 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.