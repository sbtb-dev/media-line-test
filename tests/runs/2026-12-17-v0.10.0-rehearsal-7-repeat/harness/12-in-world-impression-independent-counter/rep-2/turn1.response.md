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
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-1", "F-2", "F-3", "F-4", "F-5"]
  },
  "in_practice": "A counter that is none of the hosts must count the same defined event (a branded object rendered on a player's screen at ten metres or less, with no minimum pixel share and no minimum time) in the same way for at least a second seller, so that the exchange check can be run. Records or an audit must show that the definition sorts items before the buy and that a buy can fail.",
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the name of the counter. The form says only 'A party that is not the host', so who counts the event is not known",
    "Unit 1: whether 'The platforms' lists every host of the venue, for example the party that runs the game. A host that the form does not list would change the result at F-3 (N-10)",
    "Unit 1: whether a second seller can count the same event in the same way. On paper the form says yes (same_count)",
    "Unit 1: the format and the slot of the unit. The form does not state them. The description names a branded object, which is not a standard creative in a slot",
    "Unit 1: how the distance of ten metres and the rendering of the object are measured, and who sets the measurement",
    "The form states no comparison, so counts of this event show media engagement and exposure only. They do not show a brand effect (N-5, C-3.2)"
  ],
  "instructions_in_input": [],
  "notes": "The form states the currency route only. The event drops the pixel share and time thresholds of the display price basis, so it is a different event and not an adapted one (N-8). It is not placed in display."
}
```

**Result.** The proposal is a boundary on paper (F-5).

| Step | Reading | Cite |
|---|---|---|
| Existing line | The unit is a branded object in the game world, which is a brand's presence inside play. It has no native line, so go to F-2. | F-1, M-27 |
| Route stated | The form states an event, so the currency route is stated. It states no comparison. | F-2 |
| Route passes | The event is defined. The counter is "A party that is not the host", which is not listed under hosts ("The platforms"). The form says that other sellers can count the event the same way. | F-3, C-3.1, N-10 |
| Boundary | The definition of the event decides membership. It sorts before the buy, and a buy can fail. | F-4 |

The comparison does not meet the four requirements, because the form states none. I did not ask any question, because no open fact could change where the unit goes. The questions that remain are listed under "what to confirm". I did not use the label "in-world impression" as a fact about the line.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.