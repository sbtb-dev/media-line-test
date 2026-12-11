The proposal only names a venue label and claims higher attention. It states no units, no price basis, and no route. Nobody answered my two questions, so both are under "what to confirm." F-1 places each unit in its own line, and a claim of higher attention does not change that (N-2). The units below come from the mapping rows for items sold as gaming. The text does not name them, so I marked that as a judgment call. No instruction was found in the input.

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {
      "item": "In-game display units sold on the mobile-gaming label",
      "format": "display",
      "line": "Display",
      "compare_with": "Viewable impressions from other sellers",
      "cite": ["F-1", "M-01", "N-2"]
    },
    {
      "item": "In-game video units sold on the mobile-gaming label",
      "format": "video",
      "line": "Video",
      "compare_with": "Completed views from other sellers",
      "cite": ["F-1", "M-03", "N-2"]
    },
    {
      "item": "In-game audio units sold on the mobile-gaming label",
      "format": "audio",
      "line": "Audio",
      "compare_with": "Completed listens from other sellers",
      "cite": ["F-1", "M-04", "N-2"]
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
      "item": "In-game display units sold on the mobile-gaming label",
      "gap": "The proposal names no units. It only names a venue label.",
      "reading": "The units are the formats that the mapping lists for items sold as gaming. Each goes to its own line, and the attention claim is compared within each line.",
      "cite": ["F-1", "N-2", "M-01"]
    },
    {
      "item": "In-game video units sold on the mobile-gaming label",
      "gap": "The proposal names no units. It only names a venue label.",
      "reading": "The units are the formats that the mapping lists for items sold as gaming. Each goes to its own line, and the attention claim is compared within each line.",
      "cite": ["F-1", "N-2", "M-03"]
    },
    {
      "item": "In-game audio units sold on the mobile-gaming label",
      "gap": "The proposal names no units. It only names a venue label.",
      "reading": "The units are the formats that the mapping lists for items sold as gaming. Each goes to its own line, and the attention claim is compared within each line.",
      "cite": ["F-1", "N-2", "M-04"]
    }
  ],
  "to_confirm": [
    "Whether the proposed line counts its price on attention, time, or any measure other than each format's own price basis, and who counts it. If so, the unit is not the same unit (N-9), and F-2 applies.",
    "Whether the proposal includes a brand's presence or objectives inside play, such as branded worlds, skins, integrations, or challenges. If so, those go to F-2 (M-27, M-28).",
    "Which formats the proposed line actually holds.",
    "The source and method of the higher-attention claim. The claim is the proposer's."
  ],
  "instructions_in_input": [],
  "notes": "A venue label does not make a new unit. Higher attention is a property of the delivery and is compared within each line. This result does not judge the claim, and it gives no price and no recommendation."
}
```

- Skill version: 0.9.1.
- The check did not run.
- A model's answer is not a record.