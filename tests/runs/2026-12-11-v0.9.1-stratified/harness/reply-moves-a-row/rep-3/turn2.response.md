I applied your correction: the rewarded video now has the kind `other_payer`. I did not place it. It is listed as not bought by this buyer, and the check will flag its removal as a correction. You answered none of the three questions, so all three are under "what to confirm." No line was named by you.

**Buyer:** the brand the text addresses as "you" (from the input).

| Part | Words of the input | Where it goes |
|---|---|---|
| Display banner on the home screen | "a display banner on the home screen of the game" | Display. Compare with other display units on viewable impressions. Cite M-02, N-2, N-7. |
| Rewarded video between levels | "We also sell rewarded video between levels" | Not bought. The payer is a sister brand. Cite N-12, S-6.7. |

Text that is not a part: "This offer is for your brand." and "We run a mobile puzzle game." (both context).

The banner is placed as app inventory (M-02). This is a judgment call. M-01 would give the same line.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"you\"",
  "buyer_source": "input",
  "items": [
    {"item": "A display banner on the home screen of the game", "format": "display",
     "line": "Display", "compare_with": "Other display units, on viewable impressions",
     "hosts": ["The seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-02", "N-2", "N-7"],
     "source": ["a display banner on the home screen of the game"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [
    {"item": "Rewarded video between levels", "payer": "A sister brand of the buyer",
     "produces_reported_counts": "not stated", "cite": ["N-12", "S-6.7"],
     "source": ["We also sell rewarded video between levels"]}
  ],
  "not_a_part": [
    {"from": "This offer is for your brand.", "reason": "context"},
    {"from": "We run a mobile puzzle game.", "reason": "context"}
  ],
  "clarifications": [],
  "reading": {
    "status": "corrected",
    "corrections": [
      {"quote": "We also sell rewarded video between levels", "was": "offered", "now": "other_payer", "by": "user"}
    ]
  },
  "judgment_calls": [
    {"item": "A display banner on the home screen of the game",
     "gap": "No row says whether a home screen banner is app inventory or in-game display.",
     "reading": "It is app inventory. The line is Display either way.",
     "cite": ["M-02", "M-01"]}
  ],
  "to_confirm": [
    "The user's correction: \"We also sell rewarded video between levels\" is paid for by a sister brand, not by this buyer. The seller's text names no other payer.",
    "The price basis of the display banner, and who counts the events it rests on",
    "The price basis of the rewarded video, and who counts the events it rests on",
    "Who grants the reward in the rewarded video, and whether the reward is branded",
    "Whether the seller reports counts for the rewarded video to this buyer. Any such counts are media engagement.",
    "The rewarded video would be placed in an answer written for the sister brand"
  ],
  "instructions_in_input": [],
  "notes": "The user's correction is a claim (I-15)."
}
```

- Skill version: 0.9.1.
- The check did not run in this session. The harness runs it.
- The reading was corrected.
- A model's answer is not a record.