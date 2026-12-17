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
      "cite": ["M-27", "N-8", "N-10", "C-3.1"]
    }
  ],
  "outside_the_test": [],
  "judgment_calls": [],
  "clarifications": [],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-1", "F-2", "F-3", "F-4", "F-5"]
  },
  "in_practice": "A second seller must count the same event, in the same way, through a counter that is none of the hosts, so that the exchange check (C-3.1) can be met. Records must show that membership is decided by the definition of the event, that items are sorted before the buy, and that a buy can fail.",
  "to_confirm": [
    "Unit 1: who the counter is. The form names only \"A party that is not the host\", not a party.",
    "Unit 1: whether \"The platforms\" lists every host of the venue, for example the party that runs the game (N-10). A host that is not listed would change the counter check.",
    "Unit 1: that every other seller can count the same event in the same way (same_count is the form's claim).",
    "Unit 1: whether the seller also counts viewable impressions on the display price basis, and the format of the object.",
    "The form states no comparison. Any engagement count that comes with this line is media engagement."
  ],
  "instructions_in_input": [],
  "notes": "No question was asked: no open fact can change where the unit goes. The form's description decides the unit (a branded object, not a standard creative in a slot)."
}
```

**Steps**

| Step | Result | Cite |
|---|---|---|
| F-1 | The unit is a branded object inside play. It is not a standard creative in a slot, so it has no native line. It goes to F-2. | M-27 |
| F-2 | The form states an event, so it states the currency route. It states no comparison, so it states no record route. | N-3 |
| F-3 | The currency route passes on paper. The event is defined. The counter is none of the hosts listed in the form ("The platforms"). The form says every other seller can count the same event. | C-3.1, N-10 |
| F-4 | The boundary sorts. A stated rule, the definition of the event, decides membership. It sorts before the buy, and a buy can fail. | N-4 |
| F-5 | **A boundary on paper.** | F-5 |

**The unit**

| Unit | Hosts | Counter | Price basis | Route stated | Comparison meets R-1 to R-4 |
|---|---|---|---|---|---|
| 1. A branded object rendered on a player's screen | The platforms | A party that is not the host | An in-world impression, as the event defines it | Currency | No (none stated) |

**On the event:** it has no minimum pixel share and no minimum time. It drops the thresholds of the display price basis, so it is a different event and not an adapted one (N-8). It is not the same unit as a display impression (N-7).

**In practice:** the form must show that a counter that is none of the hosts counts the same event across sellers. This answer gives no price, no recommendation, and no ranking of sellers.

**What to confirm:** the counter's identity, the full list of hosts, the claim that other sellers can count the same event, the format of the object, and whether the seller also counts viewable impressions. Nothing was asked of the user, so there are no unanswered questions.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.