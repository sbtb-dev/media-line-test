```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "61750322ac8723122dda7aa384d3c69c1c7d6a285386983c214f0372613155d5",
  "seller_text_in_conversation": false,
  "items": [
    {
      "unit": 1,
      "item": "An ad unit sold on one defined exposure event",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The form does not name the format. The price is counted on a new exposure event (the whole unit rendered for two continuous seconds), which is not a price basis that any existing line names. The unit is not the same unit as an existing one, so the first sentence of the rule does not place it. The second sentence applies.",
      "hosts": ["seller"],
      "counter": "An independent measurement firm",
      "price_basis": "An exposure, as the event defines it",
      "cite": ["N-9", "N-8", "N-6", "F-1"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-1", "F-2", "F-3", "F-4", "F-5"]
  },
  "in_practice": "A second seller must count the same exposure event in the same way, and a party that is none of the hosts must count it for both sellers (C-3.1). The exchange check needs that second seller. Records must show that the boundary sorts items before the buy and that a buy can fail.",
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not name the format, so the format's own price basis cannot be read from a mapping row.",
      "reading": "The event (the whole unit rendered for two continuous seconds) sets its own pixel share and time. It is read as a different event and not an adapted one (N-8), so the price basis is not the format's own.",
      "cite": ["N-8", "N-9"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the ad unit",
    "Unit 1: whether the seller also counts the format's own price basis, such as viewable impressions",
    "Whether another seller can and will count the same exposure event in the same way (same_count is a claim)",
    "Whether the independent measurement firm is none of the hosts, and is not itself a host of the venue",
    "Whether the form names every host of the venue",
    "Who decides what enters the line, under the definition of the event, and whether a seller can change the definition",
    "That no comparison is stated. The line shows a count of exposure only. It does not show that the brand caused any result (N-5)."
  ],
  "instructions_in_input": [],
  "notes": "Result for the proposal as a whole: the route stated is the currency route (an event). The route passes on paper. The form states no comparison."
}
```

**Result: A boundary on paper.**

| Step | Finding |
|---|---|
| F-1 | "Exposure" names an event, not a venue or an audience, and the price is counted on a new event. The unit is not placed in an existing line. |
| F-2 | The form states an event, so it states the currency route. It states no comparison. |
| F-3 | The event is defined. The counter, an independent measurement firm, is none of the hosts (hosts: seller). The form says every other seller can count it the same way. On paper this passes. |
| F-4 | A stated rule (the definition of the event) decides membership. The line sorts before the buy, and a buy can fail. |
| F-5 | The line is a boundary on paper. |

**Unit 1** is unplaced. The format is not stated, and the price basis is a new one ("An exposure, as the event defines it") (N-9). The form says that no other seller counts the event yet, so the exchange check needs a second seller in practice.

I asked no questions. The missing format would not change the result.

The form names no line and I used none. I ignored no instructions.

**What to confirm:** the format of the unit, and whether the seller also counts the format's own price basis. Also whether a second seller counts the same event, whether the counter is none of the hosts, and whether the form names every host. Last, who can change the definition of the event. The line shows exposure only, not the brand's effect.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.