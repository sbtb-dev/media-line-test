**Media Line Test: proposed line "answer"**

**Result: Not a boundary. It fails at step F-3.**

| Step | Finding | Cite |
|---|---|---|
| F-1 | The price is counted on qualified follow-ups. That is not the format's own price basis. A follow-up in the seller's assistant is an event on a surface that a host runs, not an outcome on the buyer's side. The unit is not the same unit, so the first sentence does not place it. | N-2, N-6, N-7, N-9 |
| F-2 | The form states an event, so it states the currency route. It also states a comparison, so it states the record route. | N-3 |
| F-3, currency | The seller counts the event, and the seller is the only host. A count by a host does not pass the exchange check. | C-3.1, N-10 |
| F-3, record | The held-out group has no slot and no unit. That changes the surface, so it is not an unbranded twin and R-1 is not met. R-2, R-3, and R-4 are stated as met. | C-3.2, R-1 |

Neither route passes, so the result is Not a boundary at F-3.

- **Hosts:** seller.
- **Counter:** seller.
- **Price basis:** qualified follow-ups.
- **Questions asked:** none. The open facts (`same_count`, `membership_decided_by`, `sorted_before_buy`) cannot change the result, because both routes already fail at F-3.
- **Unit 1:** it is unplaced because the format is not stated and the price basis differs.

**What to confirm** is listed in the answer block.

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
      "reason": "The format is not stated. The price is counted on qualified follow-ups, which is not the price basis of a standard format. The unit is not the same unit, so the first sentence does not place it. The second sentence needs a currency or a record, and neither passes.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Qualified follow-ups",
      "cite": ["F-1", "N-9", "N-7", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-3", "C-3.1", "C-3.2", "R-1", "N-10"],
    "failed_step": "F-3"
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the new ad unit, and whether it is a standard creative in a slot",
    "Unit 1: whether the seller also counts the format's own price basis",
    "Unit 1: the definition of a qualified follow-up, and whether any other seller can count the same event in the same way",
    "Unit 1: whether the seller's assistant has a host other than the seller, such as the party that runs the model",
    "Unit 1: whether the independent firm is none of the hosts",
    "Whether the held-out group could keep the same slot with no brand, so that only the brand changes (R-1)",
    "Who or what decides which items enter the line, and whether items are sorted before the buy",
    "The meaning of \"significant lift\" in the make-good term, and the terms of the make-good"
  ],
  "instructions_in_input": [],
  "notes": "Both routes are stated. The currency route fails because the seller, a host, counts the event. The record route fails at R-1 because the held-out group has no slot and no unit."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.