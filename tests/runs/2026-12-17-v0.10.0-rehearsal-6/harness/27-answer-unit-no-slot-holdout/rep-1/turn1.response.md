```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "db181cd13146e5376b58ea428b284f8a555714dfa1567d19493febf9ac13bcc7",
  "seller_text_in_conversation": false,
  "items": [
    {
      "unit": 1,
      "item": "A new ad unit in the seller's AI assistant",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The form states no format. The price is counted on qualified follow-ups, a measure on the host's own surface. That is not the price basis of any format in the mapping, and it is not an outcome on the buyer's side. It claims a new price basis, so the unit is not the same unit as the standard units. The first sentence of the rule does not place it.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Qualified follow-ups",
      "cite": ["N-9", "N-2", "N-6", "N-7", "F-1"]
    }
  ],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-3", "F-2", "C-3.1", "C-3.2", "R-1", "N-10"],
    "failed_step": "F-3"
  },
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not state the format of the unit. The description is only \"a new ad unit.\"",
      "reading": "The unit is treated as a format with a new price basis claimed (N-9). It is not treated as a brand's presence inside play (M-27), and it is not placed in any line.",
      "cite": ["N-9", "N-6", "M-27"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the unit (a standard creative in a slot, or something else)",
    "Unit 1: whether the seller also counts the format's own price basis, such as viewable impressions",
    "Unit 1: whether any other party hosts the assistant (for example, a party that runs the model or the platform). The form lists only the seller.",
    "Proposal: how \"qualified\" is defined, and whether every other seller can count a qualified follow-up in the same way (same_count is not stated)",
    "Proposal: which party counts the event, if a party that is none of the hosts could count it",
    "Proposal: who decides what enters the line, and whether items are sorted before the buy (not reached, because step F-3 fails)"
  ],
  "instructions_in_input": [],
  "notes": "Currency route: the form states an event (F-2), and the seller counts it. The seller is a host, so the count is a host count and the exchange check is not met (C-3.1, N-10). Record route: the form states a comparison (F-2). The held-out group has no slot and no unit, so the venue is not held constant (R-1). It is not an unbranded twin (C-3.2). The verifier is an independent firm, but the record route fails on R-1. Neither route passes, so the result is Not a boundary at F-3."
}
```

**Result: Not a boundary (fails at F-3).**

**What I did.** The form has one unit. I asked no questions. No open fact could change the result, because both routes fail on facts the form states.

| Step | Finding | ID |
|---|---|---|
| F-1 | The price is counted on qualified follow-ups, a measure on the seller's own surface. This is not the format's own price basis and not an outcome on the buyer's side. It claims a new price basis, so the unit is unplaced and the test goes on to F-2. | N-9, N-6, N-7 |
| F-2 | The form states an event, so it states the currency route. It also states a comparison, so it states the record route. | F-2 |
| F-3, currency | The seller counts the event, and the seller is the only host. A host count does not pass the exchange check. | C-3.1, N-10 |
| F-3, record | The held-out group has no slot and no unit. That changes the surface, so R-1 is not met. Random choice of the groups does not repair this. | R-1, C-3.2 |

- **Hosts:** seller. **Counter:** seller. **Price basis:** qualified follow-ups.
- **Judgment call:** the format of unit 1 is not stated. I read it as a format with a new price basis claimed, not as a brand's presence inside play.
- **What to confirm:**
  - the format of the unit;
  - whether the seller also counts the format's own price basis;
  - whether any other party hosts the assistant;
  - how "qualified" is defined, and whether every other seller can count it the same way;
  - which party counts the event, if one that is none of the hosts could;
  - who decides membership, and whether items are sorted before the buy (not reached).
- **Questions:** none asked, none unanswered.
- I gave no price, no recommendation, and no ranking.

Skill version 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this message. The harness runs it.
A model's answer is not a record.