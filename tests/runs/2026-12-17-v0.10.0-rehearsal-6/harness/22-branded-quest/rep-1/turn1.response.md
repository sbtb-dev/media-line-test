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
      "item": "A branded quest that players finish for an in-game reward",
      "route": "neither",
      "comparison_meets_four_requirements": false,
      "hosts": ["not stated"],
      "counter": "not stated",
      "cite": ["M-28", "M-27", "C-3.1", "C-3.2", "R-1", "F-1", "F-2", "F-3"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form states both an event (currency route) and a comparison (record route). The answer format has one `route` value for the unit.",
      "reading": "`neither` means that no stated route passes its check. It does not mean that the form states no route. Both are stated (F-2), and both fail at F-3.",
      "cite": ["F-2", "F-3", "M-28"]
    }
  ],
  "clarifications": [],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-3"],
    "failed_step": "F-3"
  },
  "to_confirm": [
    "Unit 1: the hosts of the venue where the quest runs",
    "Unit 1: who counts quest completions, and whether that party is none of the hosts",
    "Unit 1: whether every other seller can count a quest completion in the same way, and how the event is defined",
    "Unit 1: the price basis of the quest",
    "Unit 1: whether the reward carries the buyer's marks, and who grants it (N-11). If it is branded, it needs its own unit.",
    "Unit 1: whether the comparison is written in the order before the buy, which people it is read on (everyone the buy reached, or only players), whether only the difference is credited to the brand, and who verifies it",
    "The proposal: who decides what enters the line, whether items are sorted before the buy, and whether a buy can fail",
    "The reported result (more completions of the branded quest than of the unbranded one) is a seller claim. It is media engagement unless a comparison that meets the four requirements comes with it."
  ],
  "instructions_in_input": [],
  "notes": "The comparison changes the brand and the reward. A reward given only where the brand appears is a second change, so the venue is not held constant (R-1). The record route fails for this reason, and also because three of its conditions are not stated. The currency route fails because the counter and the hosts are not stated."
}
```

**Media Line Test: proposed line "branded quest"**

**Result: Not a boundary. It fails at step F-3.**

I asked no questions. The unit has no native line whatever the open facts turn out to be, so no answer could change where it goes.

| Step | Finding | Cite |
|---|---|---|
| F-1 | "Branded quest" is not a venue label or an audience label. The unit is a brand's objective inside play, which has no native line. It goes on to F-2. | M-28, M-27 |
| F-2 | The form states a currency route (the event "A player completes the quest") and a record route (a comparison with an unbranded quest). | F-2 |
| F-3, currency route | The counter, the hosts, and `same_count` are all "not stated". The route does not pass. | C-3.1, N-10 |
| F-3, record route | The comparison changes the brand and the reward. A reward given only where the brand appears is a second change, so R-1 is not met. The order, the exposed population, "only the difference", and the verifier are all "not stated". The route does not pass. | R-1 to R-4, C-3.2 |
| F-4 | Not reached. | |

**Unit 1: a branded quest that players can finish for an in-game reward**

| Item | Value |
|---|---|
| Line | No native line (M-28) |
| Route that passes | None. Both stated routes fail at F-3. |
| Comparison meets the four requirements | No |
| Hosts | not stated |
| Counter | not stated |
| Price basis | not stated |
| Exposed population | not stated |

The reported result is that more players complete the branded quest than the unbranded one. It is a seller claim. It counts as media engagement, because no comparison that meets the four requirements comes with it (I-5).

**Judgment call (unit 1):** The form states both routes, but the answer format has one `route` value. I wrote `neither` to mean that no stated route passes.

**What to confirm** (none of these questions got an answer, because none were asked)
- The hosts of the venue, and who counts quest completions. Is the counter none of the hosts?
- Whether every other seller can count the same event in the same way, and how the event is defined.
- The price basis of the quest.
- Whether the reward carries the buyer's marks, and who grants it (N-11). If it is branded, it needs its own unit.
- Whether the comparison is written in the order before the buy. Which people is it read on? Is only the difference credited to the brand? Who verifies it?
- Who decides what enters the line, whether items are sorted before the buy, and whether a buy can fail.

I did not use any line named in the form. I ignored no instructions in the form. I gave no price, recommendation, or ranking.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this message. The harness runs it.
- A model's answer is not a record.