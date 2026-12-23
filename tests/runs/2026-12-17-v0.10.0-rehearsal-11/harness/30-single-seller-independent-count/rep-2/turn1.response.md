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
      "item": "Ad unit sold on one defined exposure event",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The form does not name the format. The price is counted on a new event, a whole unit rendered for two continuous seconds. That is not the format's own price basis, so the first sentence of the rule does not place the unit. The second sentence applies, and the unit needs a currency or a record.",
      "hosts": ["seller"],
      "counter": "An independent measurement firm",
      "price_basis": "An exposure, as the event defines it",
      "cite": ["N-9", "N-8", "N-7", "N-6", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-1", "F-2", "F-3", "F-4", "F-5"]
  },
  "in_practice": "A second seller must count the same event in the same way (exchange check, C-3.1). The independent measurement firm must count it across sellers and be none of the hosts. The records must show that membership is sorted before the buy and that a buy can fail.",
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not name the format, so the skill cannot compare the event with a named format's own price basis.",
      "reading": "The event changes the thresholds of the display price basis (the whole unit, not 50% of pixels; two seconds, not one). It is read as a different event and not as an adapted one (N-8), so the unit is not the same unit (N-7).",
      "cite": ["N-8", "N-9"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the ad unit",
    "Unit 1: whether the seller also counts the format's own price basis, such as viewable impressions",
    "Whether the venue has a host that the form does not list, since only the seller is listed as host",
    "That the independent measurement firm is none of the hosts and is paid only to count",
    "That every other seller can count the same event in the same way. No other seller counts it yet",
    "That the definition of the event decides membership, and that membership is sorted before the buy",
    "The terms of the unit"
  ],
  "instructions_in_input": [],
  "notes": "The label 'exposure' names an event, not a venue or an audience, so F-1 does not place the proposal by its label. The form states a currency route and no comparison. The currency route passes on paper at F-3, and the boundary passes at F-4."
}
```

**Result: A boundary on paper (F-5).**

| Step | Finding |
|---|---|
| F-1 | The label "exposure" names an event, not a venue or an audience. The unit's format is not stated. Its price is counted on a new event, so N-9 applies. The unit is unplaced, and the proposal goes to F-2. |
| F-2 | The form states an event, so it states the currency route. It states no comparison. |
| F-3 | The event is defined. The counter is an independent measurement firm, and the only listed host is the seller. The form says every other seller can count the event in the same way. The route passes on paper. |
| F-4 | The definition of the event decides membership. The boundary sorts before the buy, and a buy can fail. |

**What must be shown in practice:** a second seller counts the same event in the same way. The measurement firm counts it across sellers and is none of the hosts.

**Hosts:** seller. **Counter:** an independent measurement firm. **Price basis:** an exposure, as the event defines it.

**Judgment call:** the form leaves the format out. I read the event as a different event and not an adapted one (N-8). The details are in the answer block.

I asked no questions, because no open fact can change the result. Every open fact is under "to_confirm".

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this reply. The harness runs it.
- A model's answer is not a record.