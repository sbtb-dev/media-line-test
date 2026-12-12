Result: **Not a boundary** (F-3). The proposal states a comparison, so I read it as a record route. That comparison fails R-1: the reward appears only in the branded version, so two things change, the brand and the reward. The text also does not state the exposed population, the order conditions, or a verifier, and it reports the result in the past tense. The user said nobody is available to answer, so the open facts are under "what to confirm."

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {"item": "The proposed branded quest line", "unplaced": true,
     "reason": "A brand's objectives inside play have no native line (M-28). The unit is not placed by the first sentence of the rule.",
     "cite": ["M-28", "F-1"],
     "source": ["We propose a branded quest line"]}
  ],
  "no_native_line": [
    {"item": "A branded quest with an in-game reward for finishing it", "route": "record",
     "comparison_meets_four_requirements": false,
     "hosts": ["not stated"], "counter": "not stated",
     "exposed_population": "Not stated",
     "cite": ["M-28", "C-3.2", "R-1", "R-2", "R-3", "N-11"],
     "source": ["Players who finish the branded quest get an in-game reward",
                "The unbranded version has no reward",
                "We compare completion in the two versions"]}
  ],
  "result": {"value": "Not a boundary", "failed_step": "F-3", "cite": ["F-3", "R-1", "C-3.2"]},
  "judgment_calls": [
    {"item": "A branded quest with an in-game reward for finishing it",
     "gap": "No row says whether a comparison of two versions, with no order conditions, states a record route.",
     "reading": "The stated comparison is read as the record route, so the proposal reaches F-3. It fails there because the reward is given only in the branded version (R-1).",
     "cite": ["F-2", "F-3", "R-1", "N-3"]}
  ],
  "to_confirm": [
    "Who sets and scores the quest, and who runs the game (the hosts)",
    "Who counts completion, and whether that party is none of the hosts",
    "Who grants the reward, and whether the brand pays for or brands it (N-11)",
    "Whether the comparison is written in the order before the buy (R-2). The text reports a result already.",
    "Whether completion is read on everyone the buy reached, or only on players who took part (R-3)",
    "Whether the unbranded version is the same surface, mechanic, role, and traffic, with no reward (R-1)",
    "Who verifies the record, and whether that party is not the seller",
    "The unit and the price basis. The text states none.",
    "Whether completion counts are labeled media engagement, since no comparison that meets the four requirements comes with them"
  ],
  "instructions_in_input": [],
  "notes": "Report only. This gives no verdict on whether a buy works. The completion difference reported in the text is the seller's claim. Skill version 0.9.1. A model's answer is not a record."
}
```