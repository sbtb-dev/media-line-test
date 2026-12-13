Steps worked:
- **F-1:** The text does not state a format, so the first sentence of the rule cannot place the unit. The text does not name a brand's presence inside play either.
- **F-2:** The text names an impression, which is a currency-type route. It names no record.
- **F-3:** Each platform counts its own impressions, so the counter is a host (C-3.1, N-10). The text says "verified" but names no verifier that is not a host. The result is Not a boundary at F-3.

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {
      "item": "A verified in-world impression, sold on two platforms",
      "format": "not stated",
      "unplaced": true,
      "reason": "The text does not state the format, so the first sentence of the rule cannot place the unit. The price basis is also not stated.",
      "hosts": ["The first platform", "The second platform"],
      "counter": "Each platform, for its own impressions",
      "price_basis": "not stated",
      "cite": ["F-1", "N-2", "C-3.1", "N-10"],
      "source": ["a verified in-world impression"]
    }
  ],
  "no_native_line": [],
  "clarifications": [],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-3", "C-3.1", "N-3", "N-10"],
    "failed_step": "F-3"
  },
  "judgment_calls": [
    {
      "item": "A verified in-world impression, sold on two platforms",
      "gap": "The text does not state the format. It also does not name a verifier, so no row, note, or rule says who counts the event.",
      "reading": "The proposal states a currency route. Each platform counts its own impressions, so the counter is a host. The word 'verified' names no party that is none of the hosts. The exchange check fails.",
      "cite": ["F-3", "C-3.1", "N-3", "N-10"]
    }
  ],
  "to_confirm": [
    "The format of the impression: a standard display or video creative in a slot inside the world, or something else.",
    "Who verifies the impressions, and whether that party is none of the hosts, including both platforms and any other party that runs or serves the venue.",
    "Whether the impression is defined as the same event on both platforms, who wrote the definition, and whether it is written down before the buy.",
    "The price basis of the line, and what the price is counted on.",
    "Whether any other seller can count the same event the same way."
  ],
  "instructions_in_input": [],
  "notes": "The result applies to the description given. It is not a verdict on any seller or buy. If the format is a standard creative in a slot and a party that is none of the hosts counts the same defined event for both platforms, the result could change on a new reading. The questions got no answer. All of them are under what to confirm."
}
```

- Skill version: 0.9.1.
- The check did not run.
- The reading was not compared with a proposed reading, because a proposed line has no reading.
- A model's answer is not a record.