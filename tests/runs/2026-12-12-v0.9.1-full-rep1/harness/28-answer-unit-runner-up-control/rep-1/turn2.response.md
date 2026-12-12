**Result: a boundary on paper (F-5).** The proposal states a record route and passes steps F-2 to F-4 on paper. It still has to be shown in practice.

- **Standard units.** The format is not stated, so they are unplaced.
- **Qualified-follow-up unit.** It is priced on an event that the seller logs, not on the price basis of the standard units. Under N-9 it is not the same unit, so the first sentence of the rule does not place it. A follow-up in the assistant is not an outcome on the buyer's side, so the performance exception does not apply.
- **Record route (N-3, C-3.2).** The order states the unit, the exposed population, the comparison and the verifier before the flight.
- **Judgment call.** The held-out group sees a unit filled by the runner-up advertiser, not an unbranded twin. I read this as holding the venue constant. I did not confirm that it isolates the brand's effect (R-1, R-4).
- **Questions.** No user answered, so both questions are under `to_confirm`.

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {
      "item": "Standard units below answers, sold per thousand impressions",
      "unplaced": true,
      "reason": "The format of the unit is not stated, so the first sentence of the rule cannot place it.",
      "cite": ["F-1", "N-2", "N-7"],
      "source": ["Our standard units sit below answers and are sold per thousand impressions"]
    },
    {
      "item": "A unit billed per qualified follow-up",
      "unplaced": true,
      "reason": "The price is counted on a measure that is not the price basis of the standard units. It claims a new price basis, so it is not the same unit. The event is a follow-up inside the assistant, not an outcome on the buyer's side. The unit goes to the second sentence of the rule and a route.",
      "format": "Unit below answers, format not stated",
      "hosts": ["The seller"],
      "counter": "The seller",
      "price_basis": "Qualified follow-ups",
      "cite": ["F-1", "N-9", "N-6", "N-10"],
      "source": ["The new unit is billed per qualified follow-up", "We log the follow-ups"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "clarifications": [],
  "judgment_calls": [
    {
      "item": "A unit billed per qualified follow-up",
      "gap": "No row, note or rule says whether a held-out group that sees a unit filled by the runner-up advertiser holds the venue constant and isolates the brand's effect.",
      "reading": "Format, size and position are the same in both groups, so only the brand changes. The comparison is read as meeting R-1 and R-4 on paper. The control is another brand, not no brand.",
      "cite": ["R-1", "R-4", "C-3.2"]
    },
    {
      "item": "A unit billed per qualified follow-up",
      "gap": "The text does not say whether any party other than the seller runs the assistant or serves the units.",
      "reading": "The seller is treated as the only host and as the counter of the follow-ups. The independent firm is treated as the verifier and as none of the hosts.",
      "cite": ["N-10", "N-3"]
    }
  ],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-5", "F-2", "F-3", "F-4", "N-3", "C-3.2", "R-1", "R-2", "R-3", "R-4"]
  },
  "in_practice": "Show that the independent firm is none of the hosts and computes the report from records the seller cannot change. Show that the 10% hold-out is random and is drawn as the order states. Show that the runner-up fill really holds format, size, position and traffic constant, and that it isolates the brand's effect. Show that the reading covers all eligible conversations in both groups. Show that the order fixes the terms, the significance rule and the make-good before the flight. Show that a buy can fail and the make-good is applied.",
  "to_confirm": [
    "Who counts a qualified follow-up: only the seller's log, or does the independent firm also count it from its own data?",
    "Does any party other than the seller run the assistant or serve the units, such as a model provider or an app owner, or is the seller the only host?",
    "The format of the standard units sold per thousand impressions, and who counts those impressions",
    "How the order defines an eligible conversation and a product category",
    "Whether the runner-up advertiser that fills the held-out unit is in the same product category as the advertiser",
    "Whether the independent firm is independent of every host and of the seller",
    "The significance rule for lift, and what the make-good is",
    "Whether another seller can count the same qualified follow-up the same way"
  ],
  "instructions_in_input": [],
  "notes": "The result applies to the description given. It is not a verdict on any seller or on any buy."
}
```

Version 0.9.1. The check did not run in this session; the harness runs it. A model's answer is not a record.