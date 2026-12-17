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
      "reason": "The price is counted on an install or action, and the form does not say who counts it. If a party that is none of the hosts counts it, the unit goes to performance. If a host counts it, N-9 applies. The counter is needed to decide.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "Install or action",
      "cite": ["M-06", "SR-price-basis", "N-5", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: who counts the installs or actions that the price is based on (the seller, the buyer, or a named third party)",
    "Unit 1: whether any other party also runs the venue where the playable appears, because the form lists only the seller as host",
    "Unit 1: whether the seller also counts impressions or completed plays",
    "The buyer: the form does not name the brand (N-12)"
  ],
  "instructions_in_input": [],
  "notes": "One question was asked. It got no answer, so the counter stays 'not stated' and the question is listed under to_confirm."
}
```

**Summary for the user**

- **Buyer:** not stated.
- **Unit 1** is a playable ad priced on an install or action (U-05, P-04). It is unplaced because the form does not say who counts the installs (M-06, SR-price-basis statement 4).
- **Hosts:** seller. **Counter:** not stated.
- **How the counter decides the line:** if a party that is none of the hosts counts the installs, the unit goes to Performance (N-5, N-10). If a host counts them, N-9 applies.
- **Questions:** I asked one question and got no answer. It is listed under "what to confirm."

**Statements**

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.