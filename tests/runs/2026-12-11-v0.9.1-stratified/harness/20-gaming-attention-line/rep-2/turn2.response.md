**Proposed line: gaming attention line**

| Step | Result |
|---|---|
| F-1 | The line is named for a venue and holds display, video, and audio units. Each unit already has a line, so each goes in its own line. The attention score does not change the unit (N-2). |

**Result: Placed (F-1).**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| Display units in games | Display | Viewable impressions | M-01 |
| Video units in games | Video | Completed views | M-03 |
| Audio units in games | Audio | Completed listens | M-04 |

The premium for a higher score is a deal term, and terms are compared within the line (N-2). This holds only if the price stays on each format's own price basis. If the price were counted on the score, N-9 would apply and the unit would be unplaced. The text does not say which, so I record a judgment call for each unit.

No one answered my questions, so I wrote "not stated" for the hosts, the counter, and the price basis. The three questions are listed under "what to confirm". The proposal names no brand presence inside play, so nothing goes under "no native line".

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {"item": "Display units in games", "format": "display", "line": "Display",
     "compare_with": "Other display units, on viewable impressions",
     "hosts": ["not stated"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-01", "N-2", "F-1"]},
    {"item": "Video units in games", "format": "video", "line": "Video",
     "compare_with": "Other video units, on completed views",
     "hosts": ["not stated"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-03", "N-2", "F-1"]},
    {"item": "Audio units in games", "format": "audio", "line": "Audio",
     "compare_with": "Other audio units, on completed listens",
     "hosts": ["not stated"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-04", "N-2", "F-1"]}
  ],
  "no_native_line": [],
  "result": {"value": "Placed", "cite": ["F-1", "N-2"]},
  "clarifications": [],
  "judgment_calls": [
    {"item": "Display units in games",
     "gap": "The text does not say what the price is counted on. No row says how a premium for a higher attention score is read.",
     "reading": "The score only adds a premium to a unit that keeps its own price basis. It is a property of the delivery and a deal term, so the unit is not changed.",
     "cite": ["N-2", "N-9", "F-1"]},
    {"item": "Video units in games",
     "gap": "The text does not say what the price is counted on. No row says how a premium for a higher attention score is read.",
     "reading": "The score only adds a premium to a unit that keeps its own price basis. It is a property of the delivery and a deal term, so the unit is not changed.",
     "cite": ["N-2", "N-9", "F-1"]},
    {"item": "Audio units in games",
     "gap": "The text does not say what the price is counted on. No row says how a premium for a higher attention score is read.",
     "reading": "The score only adds a premium to a unit that keeps its own price basis. It is a property of the delivery and a deal term, so the unit is not changed.",
     "cite": ["N-2", "N-9", "F-1"]}
  ],
  "to_confirm": [
    "Whether the price of each unit is counted on the attention score itself, or on each format's own price basis with the score only adding a premium. If the price is counted on the score, the unit is unplaced (N-9).",
    "The hosts of the games where the units run, and whether the accredited attention vendor is paid by or tied to any of them (N-10).",
    "Whether the attention score is one defined event that every seller's units are scored on in the same way, and whether that is written in the order before the buy.",
    "The unit, the price basis, and the currency of each of the three formats.",
    "The method and the source of the attention score. The claim that a higher score earns a premium is the proposer's claim, and it is compared within each line."
  ],
  "instructions_in_input": [],
  "notes": "The proposal only names a venue label, so each unit goes in its own existing line. The answer gives no price, no recommendation, and no ranking."
}
```

- Skill version: 0.9.1.
- The check did not run.
- A model's answer is not a record.