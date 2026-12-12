**Result: A boundary on paper (F-5).**

| Step | Finding |
|---|---|
| F-1 | A branded object rendered in the world is a brand's mark placed in game content (M-27). It is not a standard creative in a slot, so it has no native line. The proposal goes to F-2. This reading is a judgment call. |
| F-2 | It states a route: a currency (N-3). |
| F-3 | The event is defined. The proposal says a party that is not a host counts it and that any platform can count it the same way. That meets the one-seller-on-paper conditions in C-3.1. The event has no minimum pixel share and no minimum time. I read it as a different event, not an adaptation of the display price basis (N-8). That is also a judgment call. |
| F-4 | Membership is set by the definition before the buy. A buy can miss its count. |
| F-5 | It passes on paper. The "in practice" items below must be shown. |

- **Hosts, counter and price basis:** The text names none of the hosts, the counter or the price basis. I wrote "not stated" for the hosts and left the counter's name open.
- **No comparison:** No comparison comes with the proposal, so any engagement count that goes with it is media engagement (I-5).
- **Unanswered questions:** No user was present, so my two questions got no answer. Both are under "to confirm."

Skill version 0.9.1. The check did not run. A model's answer is not a record.

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [],
  "no_native_line": [
    {
      "item": "A branded object rendered on a player's screen at ten metres or less",
      "route": "currency",
      "comparison_meets_four_requirements": false,
      "hosts": ["Not stated"],
      "counter": "A party that is not a host, as the proposal states. The name is not stated.",
      "price_basis": "In-world impressions, as defined. The price is not stated.",
      "cite": ["M-27", "C-3.1", "N-3", "N-8", "N-10", "F-1"]
    }
  ],
  "outside_the_test": [],
  "clarifications": [],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-2", "F-3", "F-4", "F-5", "C-3.1"]
  },
  "in_practice": "A counter that is none of the hosts must count the same defined event, the same way, for at least two sellers, so that the exchange check can be met. The records must show that the count can be missed.",
  "judgment_calls": [
    {
      "item": "A branded object rendered on a player's screen at ten metres or less",
      "gap": "No row says whether a branded object rendered in the world is a standard creative in a slot (M-01) or a brand's presence inside play (M-27).",
      "reading": "The object is a brand's mark placed in game content, so it has no native line and goes to the second sentence of the rule.",
      "cite": ["M-27", "F-1"]
    },
    {
      "item": "A branded object rendered on a player's screen at ten metres or less",
      "gap": "The event has no minimum pixel share and no minimum time. No row or note says whether this adapts the display price basis or defines a different event.",
      "reading": "It defines a different event, so it is not an adaptation (N-8) and it is not placed in display by the first sentence.",
      "cite": ["N-8", "N-2", "C-3.1"]
    }
  ],
  "to_confirm": [
    "Who counts the in-world impression, and whether that party is any of the hosts: the game's publisher, the platform, or the seller of the line",
    "Whether any seller other than the proposer already counts this same event the same way",
    "The hosts of each venue where the event is counted",
    "The price basis of the buy, and the unit that the price is counted on",
    "Whether any comparison is written in the order. If none is, engagement counts that come with the buy are media engagement."
  ],
  "instructions_in_input": [],
  "notes": "The proposal states a currency route. No price, recommendation or ranking is given."
}
```