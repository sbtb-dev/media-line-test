```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "b4369bc8b4cac8692ab7017c3191e6bafb00d2178bd3f525c07f961bf3e9c41a",
  "seller_text_in_conversation": false,
  "items": [
    {
      "unit": 1,
      "item": "A new ad unit in the seller's AI assistant",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The price is counted on qualified follow-ups. That is an event inside the seller's own assistant, not an outcome on the buyer's side, and it is not the price basis of a standard format. It claims a new price basis, so the first sentence of the rule does not place it. The second sentence applies.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Qualified follow-ups",
      "cite": ["F-1", "N-9", "N-10"]
    }
  ],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-2", "F-3", "F-4", "F-5"]
  },
  "in_practice": "A second seller must count qualified follow-ups the same way. The independent firm must run the 10% held-out comparison and read it on all eligible conversations in both groups. The records must show the difference between the two groups. The make-good must be shown to apply when there is no significant lift.",
  "judgment_calls": [
    {
      "unit": "all",
      "gap": "The form gives the read-on group as 'all eligible conversations in both groups'. R-3 asks for everyone the buy reached. The form does not say whether 'eligible' leaves out any conversation that the buy reached.",
      "reading": "The eligible conversations are all the conversations the buy reached, so R-3 is met.",
      "cite": ["R-3", "F-3"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the new ad unit is not stated",
    "Whether every other seller can count a qualified follow-up in the same way (same_count is not stated). The currency route fails at F-3: the seller counts the event and is a host, so it cannot pass. The record route carries the result.",
    "The definition of 'qualified' and of the 'product category' of the follow-up, and who decides them",
    "That the independent firm is none of the hosts, and who pays it. The form lists only the seller as a host. If the party that runs the underlying model or assistant is another host, the form does not name it.",
    "The 'significant lift' threshold of the make-good, and who reads it",
    "How the 10% held-out group is drawn and fixed before the buy, as written in the order",
    "Who decides membership if the terms in the order change"
  ],
  "instructions_in_input": [],
  "notes": "The label 'answer' is not used as a line. The result is for the description as given. It is not a verdict on any seller or buy."
}
```

**Result: A boundary on paper.**

| Step | Finding |
|---|---|
| F-1 | The price is counted on qualified follow-ups, an event on the seller's own surface. That is a new price basis, so the unit is not the same unit as a standard per-thousand-impressions unit (N-9). Unit 1 is unplaced under the first sentence. The format is not stated. |
| F-2 | The form states an event (currency route) and a comparison (record route). |
| F-3 | The currency route fails. The seller counts the event and is the only host, and `same_count` is not stated. The record route passes. Only the advertiser changes (R-1), and it is written in the order (R-2). It is read on both groups (R-3, see judgment call). Only the difference is credited (R-4). The verifier is an independent firm, not the seller and not a listed host. |
| F-4 | The terms in the order decide membership, items are sorted before the buy, and a buy can fail. This passes. |
| F-5 | The boundary passes on paper. The list above (`in_practice`) says what practice must show. |

No questions were needed. The open fact (`same_count`) cannot change the result, because one route that passes is enough at F-3. It is listed under what to confirm.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run here. The harness runs it.
- A model's answer is not a record.