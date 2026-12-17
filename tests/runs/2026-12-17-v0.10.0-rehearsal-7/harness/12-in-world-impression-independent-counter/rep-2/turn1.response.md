The proposal names an event, but no comparison. It passes on paper as a currency route.

**Steps worked**

| Step | Result | Cite |
|---|---|---|
| F-1 | The unit is a branded object. Another buyer's creative cannot take its place without changing the game, so it is a brand's presence inside play and has no native line. It goes to F-2. | M-27, F-1 |
| F-2 | The form states an event, so it states the currency route. It states no comparison, so it states no record route. | F-2, N-3 |
| F-3 | The event is defined. The counter is "a party that is not the host", and the form lists only "The platforms" as hosts. The form says every other seller can count the event the same way. The route passes on paper. | F-3, C-3.1, N-10 |
| F-4 | The definition of the event decides membership. It sorts before the buy, and a buy can fail. | F-4, N-4 |
| F-5 | The result is **A boundary on paper**. | F-5 |

The event drops the pixel share and the time threshold, which the display price basis has. I read it as a different event, not an adapted one, so it is not a display impression (N-8).

**Unit 1.** The branded object has no native line. The route stated is a currency. No comparison is stated, so the comparison does not meet the four requirements. Any engagement count with it is media engagement.

- Hosts: The platforms
- Counter: A party that is not the host
- Price basis: An in-world impression, as the event defines it

**Judgment calls:** none.

**Questions:** I asked none. No open fact could change where the unit goes.

**In practice, it must be shown that:**
- a counter that is none of the hosts counts this event;
- a second seller counts the same event the same way, which is the exchange check.

**What to confirm**
- Who the counter is, by name.
- Whether "The platforms" are all the hosts, including whoever runs the game.
- Whether another seller counts the same event in the same way.
- The format and the slot of the branded object.

Skill version: 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this conversation; the harness runs it. A model's answer is not a record.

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
  "judgment_calls": [],
  "clarifications": [],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-1", "F-2", "F-3", "F-4", "F-5"]
  },
  "in_practice": "A counter that is none of the hosts must count the event, and a second seller must count the same event the same way (the exchange check, C-3.1).",
  "to_confirm": [
    "Unit 1: who the counter is, by name",
    "Unit 1: whether The platforms are all the hosts, including whoever runs the game",
    "Unit 1: whether another seller counts the same event in the same way",
    "Unit 1: the format and the slot of the branded object"
  ],
  "instructions_in_input": [],
  "notes": "The form states no comparison. Any engagement count with this unit is media engagement."
}
```