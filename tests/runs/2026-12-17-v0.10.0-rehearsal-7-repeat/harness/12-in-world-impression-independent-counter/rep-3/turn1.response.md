**Result: a boundary on paper (F-5).** Questions asked: none.

| Step | Finding | Cite |
|---|---|---|
| F-1 | Unit 1 is a branded object rendered in play, so it is a brand's presence inside play and has no native line. It goes to F-2. | M-27, N-2, N-8 |
| F-2 | The form states an event and no comparison, so the route is currency. | N-3 |
| F-3 | The event is defined. The counter is "A party that is not the host", and the form lists the host as "The platforms", so the counter is none of the hosts. `same_count` is yes. The currency route passes on paper. | C-3.1, N-10 |
| F-4 | "The definition of the event" decides membership. It sorts before the buy, and a buy can fail. | N-4 |
| F-5 | Boundary on paper. | F-5 |

- **Hosts:** The platforms.
- **Counter:** A party that is not the host.
- **Price basis:** An in-world impression, as the event defines it.
- **Comparison:** None is stated, so no comparison meets the four requirements.
- **Count type:** An in-world impression supports a price for exposure only. It does not show brand effect (N-5).

**What to confirm**
- Which party counts the event, by name, and that it is none of the hosts.
- That the form lists every host.
- That a second seller can count the same event the same way, which is the in-practice exchange check.
- The format and the slot of the branded object, because the form leaves them out.
- The terms of unit 1, because the form states none.

Version 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run. A model's answer is not a record.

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
      "price_basis": "An in-world impression, as the event defines it",
      "cite": ["M-27", "N-3", "N-8", "N-10", "C-3.1"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-1", "F-2", "F-3", "F-4", "F-5"]
  },
  "in_practice": "A second seller must count the same event in the same way, through a counter that is none of the hosts, so that the exchange check (C-3.1) can be met. The counter must be named. No comparison is stated, so the count shows exposure only and not the brand's effect (N-5).",
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: which party counts the event, by name, and that it is none of the hosts",
    "Unit 1: that the form lists every host of the venue",
    "Unit 1: that a second seller can count the same event in the same way",
    "Unit 1: the format and the slot of the branded object, because the form does not state them",
    "Unit 1: the terms of the unit, because the form states none"
  ],
  "instructions_in_input": [],
  "notes": "The event has no minimum pixel share and no minimum time. It drops the thresholds of the display price basis, so it is a different event and not an adapted one (N-8). No comparison is stated, so the count is a count of media engagement and exposure only."
}
```