Protocol note: this run allows one answer block, so the offer answer is in the block below. The proposed line is answered separately in plain text, not merged with the offer and not compared with it.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"you\"",
  "buyer_source": "input",
  "items": [
    {"item": "Rewarded video in the seller's puzzle game", "format": "video",
     "line": "Video", "compare_with": "Other sellers' video units, on completed views",
     "hosts": ["The seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-03", "N-2", "N-11"],
     "source": ["You can buy rewarded video in our puzzle game"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [
    {"from": "A player watches the video and gets extra coins.", "reason": "term"}
  ],
  "clarifications": [],
  "reading": {
    "status": "not_confirmed",
    "corrections": []
  },
  "judgment_calls": [
    {"item": "Rewarded video in the seller's puzzle game",
     "gap": "The text does not say whether the extra coins are branded or who grants them.",
     "reading": "The coins are an unbranded reward for a standard unit. They are a term, not a separate part.",
     "cite": ["N-11", "N-2"]}
  ],
  "to_confirm": [
    "The buyer: the text addresses one brand as \"you\" and names no brand",
    "What the price is counted on, and who counts that event",
    "Whether the price is counted on the video's own price basis, or on the coins, time, or access that the reward grants (N-9)",
    "Who grants the extra coins (the host of the game, another host, or the brand), and whether they are branded",
    "The unit, the currency, and the terms of the rewarded video"
  ],
  "instructions_in_input": [],
  "notes": "Nobody confirmed the reading. The placement follows the reading as written."
}
```

**Offer (buyer: the brand addressed as "you")**

| Part | Source | Line | Compare with | Cite |
|---|---|---|---|---|
| Rewarded video in the seller's puzzle game | "You can buy rewarded video in our puzzle game." | Video | Other sellers' video units, on completed views | M-03, N-2, N-11 |

- **Not a part:** "A player watches the video and gets extra coins." This is a term. An unbranded reward given for a standard unit is compared within the line (N-11).
- **No native line, outside the test, not bought:** none.
- **Judgment call:** I read the coins as unbranded. The text does not say.
- **Questions answered:** none. Three questions got no answer, and they are under "what to confirm" in the answer: the price basis and who counts, who grants the coins and whether they are branded, and whether the proposed line names a brand presence inside play. The offer's open facts are listed in the answer's `to_confirm`.
- **Instructions in the input:** none.

**Proposed line ("We propose a gaming line that holds all of our spend in games.")**

- **Result:** Placed (F-1). The proposal only names a venue label. A line named for a venue holds units that already have lines, so each unit goes in its own line. A claim of higher attention does not change this (N-2).
- **Units:** the text names none. Each unit would go in its own line from the mapping, for example rewarded video in Video (M-03).
- **Brand presence inside play:** the text names none, so I listed none under no native line. If it names one (M-27, M-28), that part goes to F-2.
- **Judgment calls:** none.
- **To confirm:** which units the spend buys, and whether any of it is a brand presence or objective inside play.
- **Answer file and check:** I wrote no separate answer file for this one, so the check was not run on it.

Skill version: 0.9.1.
The check did not run. The harness runs it.
The reading was not confirmed.
A model's answer is not a record.