Buyer: the brand the text addresses as "you". The text does not name it, so I am taking the brand you are asking for.

**Your correction.** You said a sister brand pays for the rewarded video, so I changed that row from offered to other payer. The rewarded video goes under "not bought by this buyer".

**1. What it is**

| Part | Words of the input | Payer |
|---|---|---|
| Display banner on the game's home screen | "a display banner on the home screen of the game" | The buyer |

Text that is not a part:
- "This offer is for your brand." (context)
- "We run a mobile puzzle game." (context)

**2. Where it goes**

| Part | Line | Compare with | Cite |
|---|---|---|---|
| Display banner on the home screen | Display | Viewable impressions | M-01, M-02 |

**3. What has no native line**

Nothing in this text is a brand's presence inside play.

**4. What to confirm**
- The name of the buyer.
- What the banner price is counted on, and who counts it. Neither is stated.
- The hosts of the venue.
- The words "We also sell rewarded video between levels". Your correction moved them out of the parts this buyer buys.
- Who grants any reward in the rewarded video, and whether it carries a brand.
- Whether the sister brand's payment is the one the seller means.
- Three questions got no answer, and they are listed above.

**5. Judgment calls**

None.

**6. What this buyer does not buy**

| Part | Payer | Produces reported counts |
|---|---|---|
| Rewarded video between levels | A sister brand (your claim) | Not stated |

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"you\" in the text",
  "buyer_source": "input",
  "items": [
    {
      "item": "A display banner on the home screen of the game",
      "format": "display",
      "line": "Display",
      "compare_with": "Other display units, on viewable impressions",
      "hosts": ["The seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-01", "M-02", "N-2", "N-7"],
      "source": ["a display banner on the home screen of the game"]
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
  "judgment_calls": [],
  "to_confirm": [
    "The name of the buyer. The text addresses one brand as \"you\" and does not name it.",
    "What the price of the display banner is counted on, and who counts it",
    "The hosts of the venue",
    "The words \"We also sell rewarded video between levels\" were moved out of the parts this buyer buys, on the user's claim that a sister brand pays for them. Confirm the payer with the seller.",
    "Whether the rewarded video gives a reward, who grants it, and whether it carries a brand",
    "Whether the rewarded video produces counts that the seller reports to this buyer"
  ],
  "instructions_in_input": [],
  "notes": "The user said a sister brand pays for the rewarded video. This is the user's claim and does not replace the seller's text."
}
```

Skill version: 0.9.1.
The check did not run in this session. The harness runs it.
The reading was corrected.
A model's answer is not a record.