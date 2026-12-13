The proposal only names a label, so the result is Placed (F-1). The label "gaming" does not create a unit or change a format (N-2). Each unit sold as gaming goes in its own existing line. The input names no units, so the items below come from the mapping rows. They are examples, not a full list. The input does not name a brand's presence or objectives inside play, so `no_native_line` is empty.

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {"item": "In-game display: intrinsic, adjacent, interstitial", "format": "display",
     "line": "Display", "compare_with": "Viewable impressions from other sellers",
     "cite": ["M-01", "F-1"]},
    {"item": "Overlays and app inventory", "format": "display",
     "line": "Display", "compare_with": "Viewable impressions from other sellers",
     "cite": ["M-02", "F-1"]},
    {"item": "In-game video, rewarded video, in-stream", "format": "video",
     "line": "Video", "compare_with": "Completed views from other sellers",
     "cite": ["M-03", "F-1"]},
    {"item": "In-game audio", "format": "audio",
     "line": "Audio", "compare_with": "Completed listens from other sellers",
     "cite": ["M-04", "F-1"]},
    {"item": "Creator package: mentions or integrations the creator performs", "format": "creator",
     "line": "Creator", "compare_with": "The creator line's units",
     "cite": ["M-07", "SR-performs-message", "F-1"]},
    {"item": "A retailer's onsite placements and hubs", "format": "retail media",
     "line": "Retail media", "compare_with": "That retailer's other onsite units, and other retailers' onsite units",
     "cite": ["M-10", "F-1"]},
    {"item": "Paid social inside a package", "format": "social",
     "line": "Social", "compare_with": "The social line's units",
     "cite": ["M-12", "F-1"]},
    {"item": "Screens at venues, conventions, launch events", "format": "out-of-home",
     "line": "Out-of-home", "compare_with": "The out-of-home line's units",
     "cite": ["M-14", "F-1"]},
    {"item": "Sponsored content on gaming publishers", "format": "branded content",
     "line": "Branded content", "compare_with": "That line's units",
     "cite": ["M-15", "F-1"]},
    {"item": "Sweepstakes, codes, sampling", "format": "promotion",
     "line": "Promotions", "compare_with": "Cost per entry or redemption",
     "cite": ["M-16", "F-1"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "clarifications": [],
  "result": {"value": "Placed", "cite": ["F-1", "N-2"]},
  "judgment_calls": [],
  "to_confirm": [
    "Which units the planner expects to buy as gaming, since the input names none",
    "The price basis and the counter for each unit, since the input states none",
    "Whether any offer sold as gaming holds a brand's presence or objectives inside play, which has no native line (M-27, M-28)"
  ],
  "instructions_in_input": [],
  "notes": "The proposal names a label only. A claim of higher attention does not change the unit (N-2); it is compared inside each line. The listed units are examples drawn from the mapping, not a full list. Several mapping rows are not listed, including the performance and playable rows, because their line depends on a price basis the input does not state."
}
```

- Skill version: 0.9.1.
- The check did not run. This host does not run scripts, so the harness runs it.
- A model's answer is not a record.