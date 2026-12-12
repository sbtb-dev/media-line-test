**Buyer:** the brand the text addresses as "you". The text names no other payer, so it is the buyer.

**1. What it is**

| Part | Words of the input |
|---|---|
| Display banner on the home screen | "You can have a display banner on the home screen of the game." |
| Rewarded video between levels (not bought by this buyer) | "We also sell rewarded video between levels." |

Not a part: "This offer is for your brand." (context). "We run a mobile puzzle game." (context).

**2. Where each part goes**

| Part | Line | Compare with | Cite |
|---|---|---|---|
| Display banner | Display | Viewable impressions | M-01 |

**3. What has no native line:** nothing.

**4. What to confirm:** The three questions I asked got no answer, so the reply gave no price basis, counter, host, or reward grantor. They are listed in the answer under "what to confirm." The sister brand's payment is your claim, and the seller's text does not state it. It is recorded as a correction.

**5. Judgment call:** a home screen banner is not named in M-01. I placed it in display as an in-game display unit.

**6. What this buyer does not buy:** the rewarded video. Its payer is a sister brand. The text reports no counts for it.

**Reading correction:** "We also sell rewarded video between levels" changed from offered to other_payer, by the user.

You did not name a line, so none was used.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"you\"",
  "buyer_source": "input",
  "items": [
    {
      "item": "Display banner on the home screen of the game",
      "format": "display",
      "line": "Display",
      "compare_with": "Viewable impressions",
      "hosts": ["The seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-01", "N-2"],
      "source": ["You can have a display banner on the home screen of the game"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [
    {
      "item": "Rewarded video between levels",
      "payer": "A sister brand",
      "produces_reported_counts": "not stated",
      "cite": ["N-12", "S-6.7"],
      "source": ["We also sell rewarded video between levels"]
    }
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
    {
      "item": "Display banner on the home screen of the game",
      "gap": "M-01 lists intrinsic, adjacent, and interstitial display. A home screen banner is not named.",
      "reading": "A banner on the home screen is an in-game display unit, so it is placed in display.",
      "cite": ["M-01", "N-2"]
    }
  ],
  "to_confirm": [
    "What the price is counted on for the display banner, and whether the seller also counts viewable impressions",
    "Who counts the event that the price rests on, and whether any party other than the seller serves ads in or runs the game",
    "The payer of the rewarded video: the user says a sister brand pays, and the seller's text does not state this. The words: \"We also sell rewarded video between levels\"",
    "Whether the rewarded video gives a reward, who grants it, and whether it is branded",
    "Whether the seller reports any counts for the rewarded video"
  ],
  "instructions_in_input": [],
  "notes": "Three questions were asked in the fact round. None got an answer. The user's statement about the payer of the rewarded video is recorded as a reading correction."
}
```

- Skill version: 0.9.1.
- The check did not run.
- The reading was corrected.
- A model's answer is not a record.