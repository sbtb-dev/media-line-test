Result: **A boundary on paper** (F-5). This is a proposed line, so there is no reading and no buyer. Nobody answered the two questions, so both are under "what to confirm" and nothing is in `clarifications`. The unit's format is not stated, so I did not place it in an existing line. The text defines a different event from a viewable impression, so the first sentence of the rule does not place it.

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {
      "item": "An exposure: the whole unit rendered for two continuous seconds",
      "format": "not stated",
      "unplaced": true,
      "reason": "The format is not stated. The proposal defines its own event as the price basis, so the unit is not the same unit as an existing line's unit. The second sentence of the rule applies, and the route is a currency.",
      "hosts": ["not stated"],
      "counter": "An independent measurement firm",
      "price_basis": "Exposures: the whole unit rendered for two continuous seconds",
      "cite": ["F-1", "N-2", "N-6", "N-7", "N-8", "C-3.1"],
      "source": ["the whole unit is rendered for two continuous seconds"]
    }
  ],
  "no_native_line": [],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-2", "F-3", "F-4", "F-5", "C-3.1"]
  },
  "in_practice": "A second seller must count the same event the same way through the same firm. It must be shown that the firm is none of the hosts of the venue. It must be shown that a buy can miss its count, and that membership is set by the published definition and not by the seller.",
  "clarifications": [],
  "judgment_calls": [
    {
      "item": "An exposure: the whole unit rendered for two continuous seconds",
      "gap": "The text calls the firm independent but does not say whether it is a host. A host runs the venue, serves or sells the ad, or is paid on the buy (N-10).",
      "reading": "The firm is none of the hosts, as the text says it is independent. This is the seller's claim.",
      "cite": ["N-10", "C-3.1", "F-3"]
    },
    {
      "item": "An exposure: the whole unit rendered for two continuous seconds",
      "gap": "No row says whether this event is an adaptation of an existing price basis or a different event.",
      "reading": "It is a different defined event, not an adaptation of the viewable impression. So the unit is new and needs a currency or a record.",
      "cite": ["N-8", "N-6", "C-3.1"]
    }
  ],
  "to_confirm": [
    "Is the independent measurement firm a host of the venue? That means: does it run the venue, serve or sell the ad, or get paid on the buy? Is it owned by or paid by any such party?",
    "What format is the unit that is rendered for two continuous seconds (display, video, or another), and what is the price counted on?",
    "Who are the hosts of the venue?",
    "Whether a second seller will count the same event through the same firm",
    "Who decides membership, and whether the seller has any say in it"
  ],
  "instructions_in_input": [],
  "notes": "The definition is published and the event is defined before the buy. The firm's independence and the lack of a second seller are the seller's claims. On paper, one seller can pass the exchange check if the firm is none of the hosts and any other seller can count the same event the same way."
}
```

Skill version: 0.9.1. The check did not run. A model's answer is not a record.