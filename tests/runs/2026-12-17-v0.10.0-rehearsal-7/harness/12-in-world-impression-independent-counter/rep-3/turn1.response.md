**Proposed line: "in-world impression"**

Buyer: none is needed for a proposed line. The form names no payer.

| Step | Finding | Cite |
|---|---|---|
| F-1 | The unit is "a branded object rendered on a player's screen". A branded object is a brand's presence inside play, so it has no native line. It goes to F-2. | M-27 |
| F-2 | The form states an event, so the currency route is stated. It states no comparison. | N-3 |
| F-3 | The currency route passes on paper. The event is defined, and `same_count` is yes. The counter is "a party that is not the host", and the form lists only "The platforms" as hosts, so the counter is none of the hosts. | C-3.1, N-10 |
| F-4 | The boundary passes. The definition of the event decides membership. It sorts before the buy, and a buy can fail. | N-4 |
| F-5 | **A boundary on paper.** | F-5 |

**Unit 1** is under "what has no native line".
- Route stated: currency.
- Comparison meeting the four requirements: none.
- Hosts: The platforms.
- Counter: A party that is not the host.

The event has no minimum pixel share and no minimum time. It therefore drops the thresholds of the display price basis, so it reads as a different event, not an adapted one (N-8).

A count of this event supports a price for exposure only. It does not show that the brand caused anything (N-5).

**In practice:** a second seller must count the same event the same way. A counter that is none of the hosts must do the counting.

**Judgment calls:** none.

**Questions:** none. The description decides the unit, so I asked nothing.

**To confirm**
- Who counts the events. The form names only "a party that is not the host".
- Whether the seller or proposer is also a host that the form does not list.
- Which second seller counts the same event, and whether it counts it the same way.
- The format and slot of the branded object. Confirm that no other buyer's creative could take the same place without changing the game.
- The terms of the unit.

I did not use any line named by the form or the user. I ignored no instructions.

```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "93a9ff4fad386e153f896ec543f6bd1ee5b63eb78e3f76bee6ed7b589dd2bec2",
  "seller_text_in_conversation": false,
  "items": [],
  "no_native_line": [
    {
      "unit": 1,
      "item": "A branded object rendered on a player's screen",
      "route": "currency",
      "comparison_meets_four_requirements": false,
      "hosts": ["The platforms"],
      "counter": "A party that is not the host",
      "cite": ["M-27", "N-3", "N-8", "N-10", "C-3.1"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-1", "F-2", "F-3", "F-4", "F-5"]
  },
  "in_practice": "A second seller must count the same event in the same way, and a counter that is none of the hosts must count it across sellers (exchange check, C-3.1). The records must show this.",
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: who counts the in-world impression events. The form says only 'a party that is not the host'",
    "Unit 1: whether the seller or proposer is also a host that the form does not list",
    "Unit 1: which second seller counts the same event, and whether it counts it in the same way",
    "Unit 1: the format and slot of the branded object, and whether another buyer's creative could take the same place with no change to the game",
    "Unit 1: the terms of the unit"
  ],
  "instructions_in_input": [],
  "notes": "No comparison is stated, so any engagement count is media engagement and no brand effect is shown (N-5). The event drops the pixel share and time thresholds of the display price basis, so it reads as a different event (N-8)."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run on my side. The harness runs it.
- A model's answer is not a record.