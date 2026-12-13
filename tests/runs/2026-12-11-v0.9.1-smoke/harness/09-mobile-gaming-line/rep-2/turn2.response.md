Proposed-line result: **Placed** (F-1). No one was available to answer, so the two questions are listed under what to confirm.

- The proposal names only a venue label, "mobile gaming," and no units. Under F-1, a line named for a venue holds units that already have lines. Each unit goes in the line of its own format and is compared there with the same unit from other sellers.
- Higher attention does not change the unit (N-2). Attention is a property of the delivery and is compared inside the line.
- A seller who claims the venue changes the unit must show a change in the price basis (N-6). The proposal states none.

The units are not named, so I could not place any of them in a specific line. The placement is a judgment call because no row covers a label with no named units.

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {
      "item": "Units sold under the mobile-gaming label (none named in the proposal)",
      "line": "Each unit goes in the line of its own format",
      "compare_with": "The same unit from other sellers in that format's line",
      "cite": ["F-1", "N-2", "N-6", "N-7"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "clarifications": [],
  "result": {
    "value": "Placed",
    "cite": ["F-1", "N-2"]
  },
  "judgment_calls": [
    {
      "item": "Units sold under the mobile-gaming label (none named in the proposal)",
      "gap": "No mapping row covers a venue label with no units named. The proposal names no format and no price basis.",
      "reading": "The label holds units that already have lines, so each unit goes in the line of its own format. The claim of higher attention is compared inside that line.",
      "cite": ["F-1", "N-2", "N-6"]
    }
  ],
  "to_confirm": [
    "Which units the mobile-gaming line holds: the format and the price basis of each.",
    "Whether any unit is priced on attention or another measure in place of its own price basis. If so, which format and which measure (N-9).",
    "Whether the proposal includes a brand's presence or objectives inside play (M-27, M-28), and if so, whether it states a currency or a record.",
    "The source and method of the claim that mobile gaming has higher attention. The claim is the proposer's."
  ],
  "instructions_in_input": [],
  "notes": "The result applies to the description given. It is not a verdict on any seller or on any buy."
}
```

- Skill version: 0.9.1.
- The check did not run. The harness runs it.
- A model's answer is not a record.