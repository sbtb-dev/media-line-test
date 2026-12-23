```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "717686d1b14809bc1d85fd6d06cd1b87ea12353eacb45326f80687b67901aa9c",
  "seller_text_in_conversation": false,
  "items": [],
  "no_native_line": [
    {
      "unit": 1,
      "item": "A branded quest that players can finish for an in-game reward",
      "route": "neither",
      "comparison_meets_four_requirements": false,
      "hosts": ["not stated"],
      "counter": "not stated",
      "cite": ["M-28", "M-27", "N-3", "N-10", "C-3.1", "C-3.2", "R-1"]
    }
  ],
  "outside_the_test": [],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-1", "F-2", "F-3"],
    "failed_step": "F-3"
  },
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: who counts the quest completions (the counter). It is not stated, so the currency route does not pass (C-3.1).",
    "Unit 1: every host of the venue where the quest runs (for example the game's publisher, the seller, or an overlay or companion app). The counter must be none of the hosts (N-10).",
    "Whether every other seller can count the event 'A player completes the quest' in the same way (same_count).",
    "Whether the comparison is written in the order before the buy (R-2).",
    "The people on whom the comparison is read, and whether that is everyone the buy reached (R-3).",
    "Whether only the difference is credited to the brand (R-4).",
    "Who verifies the comparison, and whether that party is not the seller and none of the hosts.",
    "Who decides what enters the proposed line, whether items are sorted before the buy, and whether a buy can fail (F-4).",
    "Unit 1: who grants the in-game reward, and whether the reward carries the buyer's marks. A branded reward needs its own unit (N-11).",
    "Unit 1: the price basis, and who counts it.",
    "The source and method of the reported result that more players complete the branded quest than the unbranded one. It is the seller's claim."
  ],
  "instructions_in_input": [],
  "notes": "Unit 1 is a brand's objective inside play, so it has no native line (M-28, like M-27). It goes to F-2 and not to a line (F-1). The form states both routes: an event (currency) and a comparison (record). Neither passes at F-3. Currency: the counter, the hosts, and same_count are not stated, so the exchange check is not met (C-3.1). Record: the form says the brand and the reward both change, and the unbranded version has no reward. A reward given only to the branded version is a second change, so the venue is not held constant (R-1). The order, the exposed population, the difference-only reading, and the verifier are also not stated (R-2, R-3, R-4). The reported higher completion for the branded version is a count of media engagement. No comparison that meets the four requirements comes with it (C-3.2). Three questions were asked and got no answer. They are listed under to_confirm."
}
```

The proposal is not a boundary. It fails at F-3. The harness asked three questions and got no answer to any of them, so all three are under "what to confirm."

- The skill version is 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this session. The harness runs it.
- A model's answer is not a record.