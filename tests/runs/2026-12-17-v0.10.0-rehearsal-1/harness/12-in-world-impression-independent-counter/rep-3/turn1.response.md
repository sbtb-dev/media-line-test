**Result: A boundary on paper** (F-5). I asked no questions. The open field is `comparison`, which is "not stated". It cannot change where the unit goes, because the proposal states a currency route and no record route.

**Steps worked**

| Step | Finding | Cite |
|---|---|---|
| F-1 | The unit is a branded object rendered in the world. The form does not say it is a standard creative in a slot, so I read it as a brand's presence inside play. That has no native line, so it goes to F-2. | M-27, M-01, N-2 |
| F-2 | The proposal states a currency route. The event is defined, and the counter is "A party that is not the host". | N-3 |
| F-3 | On paper this passes the exchange check. The event is defined, the stated counter is not a host, and `same_count` is "yes". Hosts, as the form lists them: "The platforms". | C-3.1, N-10 |
| F-4 | The boundary sorts before the buy. The definition of the event decides membership, not the seller. A buy can fail. | N-4 |
| F-5 | The description passes on paper only. | F-5 |

**Unit 1** (no native line, route: currency)

| Item | Value |
|---|---|
| Unit | A branded object that is rendered on a player's screen |
| Hosts | The platforms |
| Counter | A party that is not the host |
| Comparison meets the four requirements | No. The form states none. |

The currency supports a price for exposure only, not for the brand's effect (N-5). Any engagement count is media engagement unless a comparison comes with it (I-5).

**Judgment calls**

- I read the unit as a brand's presence inside play (M-27), not as display. The form does not say if it is a standard creative in a slot.
- I read the event as a different event from the display viewable impression, because it has no minimum pixel share and no minimum time. It is not an adaptation of the display price basis (N-8). The seller carries the burden (N-6).

**In practice, it must be shown that:**

- a counter that is none of the hosts counts the same event;
- a second seller counts it the same way (C-3.1);
- the records show that no seller decides membership.

**What to confirm** (none of these questions was asked, so none was answered): see `to_confirm` in the answer.

**Statements**

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.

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
      "cite": ["M-27", "C-3.1", "N-3", "N-10"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-1", "F-2", "F-3", "F-4", "F-5", "C-3.1"]
  },
  "in_practice": "A counter that is none of the hosts counts the same defined event. At least one other seller counts the same event the same way (exchange check). The records show that membership is decided by the definition of the event and not by a seller, and that a buy can fail.",
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not say if the branded object is a standard creative in a slot.",
      "reading": "It is a brand's presence inside play, so it has no native line and goes to step F-2. It is not display.",
      "cite": ["M-27", "M-01", "F-1"]
    },
    {
      "unit": 1,
      "gap": "The form does not say if the event adapts the display price basis or is a different event.",
      "reading": "The event has no minimum pixel share and no minimum time, so it is a different event and not an adaptation of the display viewable impression. The seller carries the burden.",
      "cite": ["N-8", "N-6", "M-01"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the branded object, and whether it is a standard creative in a slot",
    "Unit 1: the name of the counter, and that it is none of the hosts",
    "The hosts: whether the form lists every host. It lists only the platforms.",
    "Whether a second seller counts the same event in the same way",
    "The comparison is not stated. Any engagement count is media engagement, and the currency supports a price for exposure only.",
    "Whether the event is a different event from the display viewable impression, or an adaptation of it"
  ],
  "instructions_in_input": [],
  "notes": "The result applies to the description given. It is not a verdict on any seller or buy."
}
```