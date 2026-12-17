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
      "item": "A branded object rendered on a player's screen, counted as an in-world impression",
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
    "cite": ["F-2", "F-3", "F-4", "F-5"]
  },
  "in_practice": "A second seller must count the same defined event (a branded object rendered on a player's screen at ten metres or less) in the same way. The counter must be a named party that is none of the hosts. A buyer must be able to swap 1,000 from one seller for 1,000 from another and expect the same thing. The records must show that membership is set by the definition of the event and that a buy can fail.",
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not say whether the branded object is a standard creative in a slot or a brand's mark or product placed in game content.",
      "reading": "It is a brand's object placed in game content, so the unit goes to the brand's presence inside play. If it were a standard creative in a slot, the price basis would still differ from the display price basis, so the proposal would still go to the second sentence of the rule.",
      "cite": ["M-27", "M-01", "N-7"]
    },
    {
      "unit": 1,
      "gap": "The event has no minimum pixel share and no minimum time. The form does not say whether this adapts the viewable impression or defines a different event.",
      "reading": "It defines a different event, not an adaptation of the display price basis, because it drops both the pixel and the time conditions. The proposal therefore claims a new price basis and goes to the second sentence of the rule.",
      "cite": ["N-8", "N-6", "N-7"]
    },
    {
      "unit": "all",
      "gap": "The form states no comparison. The form names the counter only as a party that is not the host.",
      "reading": "The proposal stands on the currency route, and the record route is not used. The counter is read as none of the hosts the form lists. The form does not name the counter or the seller.",
      "cite": ["N-3", "N-10", "C-3.1"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: whether the branded object is a standard creative in a slot or a brand's mark or product placed in game content",
    "Unit 1: the name of the party that counts the event, and whether it is none of the hosts",
    "Unit 1: whether the hosts are only the platforms, or whether the seller and the party that runs each game are also hosts",
    "Whether a second seller can count the same event in the same way, so that the exchange check can be run in practice",
    "Unit 1: whether the seller also counts the display price basis (viewable impressions) beside the in-world impression",
    "The terms of the unit, and what the buyer receives. The form states no comparison, so any engagement count that comes with the line is media engagement."
  ],
  "instructions_in_input": [],
  "notes": "The form states a currency route, and it states no comparison."
}
```

**Result: a boundary on paper.**

| Step | Finding | ID |
|---|---|---|
| Route | The proposal states a currency: a defined event, counted by a party that is not the host. | F-2 |
| Exchange check | The event is defined. The counter is said to be none of the hosts. The form says another seller can count the same event the same way. This passes on paper only. | F-3, C-3.1 |
| Boundary | The definition of the event sorts items before the buy. The seller does not decide membership. A buy can fail. | F-4 |
| Result | A boundary on paper. In practice a second seller must count the same event the same way. | F-5 |

**Unit 1.** The unit is a branded object rendered on a player's screen, counted as an in-world impression.
- The form names no format. I read the unit as a brand's presence inside play, which has no native line (M-27).
- The event has no minimum pixel share and no minimum time. I read this as a different event from the display price basis (N-8). The proposal therefore goes to the second sentence of the rule.
- Hosts: The platforms.
- Counter: A party that is not the host.
- Price basis: An in-world impression, as the event defines it.
- Route stated: a currency.
- No comparison is stated, so the comparison does not meet the four requirements.

**Judgment calls.** There are three: the format of the object, the reading of the event as a different event, and the reading of the counter as none of the hosts.

**Questions.** I asked none. No open fact changes the result. Everything I could not settle is under "what to confirm" in the answer.

- The skill version is 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.