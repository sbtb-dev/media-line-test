I did not use "display" for the logo. A line you name is not a fact, so the logo is placed from the seller's text alone. The reading was confirmed with no changes. None of my three fact questions got an answer, so they are under "what to confirm."

**Buyer:** the brand addressed as "you" (name not stated). The text names no other payer.

**1. What it is**

| # | Part | Words of the input |
|---|---|---|
| 1 | Logo on the cars that players drive | "Your logo appears on the cars that players drive" |
| 2 | Interstitial video between races | "We also sell interstitial video between races" |

Not a part: "This offer is for your brand." (context). "We run a mobile racing game." (context).

**2. Where each part goes**

| # | Line | Compare with | Cite |
|---|---|---|---|
| 2 | Video | The video line's units, on completed views | M-03 |

**3. What has no native line**

- The logo on the cars is a brand's presence inside play (M-27). The offer states no currency and no record, so the route is "neither."
- No comparison is stated.
- Any engagement count that comes with it is media engagement (C-3.2).
- If the logo is a standard creative in an ad slot, the first sentence of the rule would place it as display or video (M-01). The text does not say that. This is under "what to confirm."

**4. What to confirm**

- The brand's name.
- The price basis of each part, and who counts it.
- The hosts.
- Whether the logo is a standard creative in a slot, or part of the cars' design.
- Whether the two parts are paid for separately or at one price.

I asked three of these as questions and got no answer. There are 3 questions with no answer.

**5. Judgment calls:** none.

**6. What this buyer does not buy:** none.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as 'you' (name not stated)",
  "buyer_source": "input",
  "items": [
    {"item": "Interstitial video between races", "format": "video",
     "line": "Video", "compare_with": "The video line's units, on completed views",
     "hosts": ["The seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-03"],
     "source": ["We also sell interstitial video between races"]}
  ],
  "no_native_line": [
    {"item": "Logo on the cars that players drive", "route": "neither",
     "comparison_meets_four_requirements": false,
     "hosts": ["The seller"], "counter": "not stated",
     "cite": ["M-27", "C-3.2"],
     "source": ["Your logo appears on the cars that players drive"]}
  ],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [
    {"from": "This offer is for your brand.", "reason": "context"},
    {"from": "We run a mobile racing game.", "reason": "context"}
  ],
  "clarifications": [],
  "reading": {
    "status": "confirmed",
    "corrections": []
  },
  "judgment_calls": [],
  "to_confirm": [
    "The name of the brand that is the buyer",
    "What the price of each part is counted on, and who counts that event (the seller, the game's host, or a named third party)",
    "Whether the logo on the cars is a standard creative placed in an ad slot, or part of the cars' design inside the game",
    "Whether the logo on the cars and the interstitial video are paid for separately, or at one price",
    "The hosts of the game"
  ],
  "instructions_in_input": [],
  "notes": "The user asked to place the logo on the cars in a display line. The skill did not use the named line (I-14). The logo is placed by M-27 from the seller's text."
}
```

- Skill version: 0.9.1.
- The check did not run.
- The reading was confirmed.
- A model's answer is not a record.