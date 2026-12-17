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
      "reason": "The form does not state the format. The price is counted on qualified follow-ups, which is not the price basis of a standard unit. The form says standard units are sold per thousand impressions. A qualified follow-up is an event on the seller's own surface, not an outcome on the buyer's side. So this is a new price basis, and the first sentence of the rule does not place the unit. The second sentence applies.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Qualified follow-ups",
      "cite": ["F-1", "N-2", "N-6", "N-7", "N-9"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "judgment_calls": [
    {
      "unit": "all",
      "gap": "The form says the comparison is read on all eligible conversations in both groups. It does not say if these are everyone the buy reached.",
      "reading": "All eligible conversations in both groups are the exposed population, so R-3 is met.",
      "cite": ["R-3", "C-3.2"]
    }
  ],
  "clarifications": [],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-2", "F-3", "F-4", "F-5"]
  },
  "in_practice": "Show that an independent firm that is none of the hosts reads the held-out comparison, as written in the order. Show that the held-out group is random, and that the venue is held constant: same format, size, and position, with only the advertiser changed. Show that the result is read on all eligible conversations in both groups. Show that the make-good applies when there is no significant lift. Show that a second seller can count the same qualified follow-up the same way, through a counter that is none of the hosts.",
  "to_confirm": [
    "Unit 1: the format of the new ad unit (display, video, or another format)",
    "Unit 1: the definition of a qualified follow-up, and whether every other seller can count the same event the same way (same_count is not stated)",
    "Unit 1: that the independent firm is paid only to verify, and is not a host of the assistant",
    "Unit 1: whether any other party runs the assistant, because the form lists only the seller as a host",
    "Unit 1: who counts the qualified follow-ups for billing, because the counter is the seller, which is a host",
    "Unit 1: whether the seller also counts viewable impressions for this unit",
    "The terms of the make-good, and what counts as a significant lift"
  ],
  "instructions_in_input": [],
  "notes": "The currency route fails at F-3: the counter is the seller, which is the only host. The record route passes on paper: R-1 to R-4 are met, and the verifier is none of the hosts. F-4 also passes: the terms in the order decide membership, the sorting is done before the buy, and a buy can fail. The label 'answer' names no existing line."
}
```

**Result: a boundary on paper (F-5).** The currency route fails because the counter is the seller, which is the only listed host. The record route passes on paper: the venue is held constant and the comparison is written in the order. It is read on all eligible conversations, and an independent firm verifies it. The boundary also sorts before the buy, and a buy can fail. Unit 1 is unplaced because its price basis differs from that of a standard unit (N-9) and its format is not stated. The open facts are under "what to confirm."

- Skill version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.