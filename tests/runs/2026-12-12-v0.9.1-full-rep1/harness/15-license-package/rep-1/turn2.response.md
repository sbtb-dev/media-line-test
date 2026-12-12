```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"you\"",
  "buyer_source": "input",
  "items": [
    {"item": "Right to use the game characters on product packaging",
     "format": "license",
     "line": "Licensing",
     "compare_with": "Royalty, guarantee, term, and territory",
     "cite": ["M-20"],
     "source": ["you get the right to use our game characters on your product packaging"]},
    {"item": "A commitment to a media campaign to promote the launch",
     "format": "not stated",
     "unplaced": true,
     "reason": "The commitment is made before any units are named, so it cannot be placed until the seller names the units.",
     "cite": ["S-6.6"],
     "source": ["You commit to a media campaign to promote the launch"]}
  ],
  "no_native_line": [
    {"item": "The brand's logo on a billboard inside the game",
     "route": "neither",
     "comparison_meets_four_requirements": false,
     "cite": ["M-27", "M-22"],
     "source": ["Your logo appears on a billboard inside the game"]}
  ],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [],
  "clarifications": [],
  "reading": {
    "status": "not_confirmed",
    "corrections": []
  },
  "judgment_calls": [
    {"item": "The brand's logo on a billboard inside the game",
     "gap": "The text does not say whether the billboard is a standard creative in a slot or a branded object in game content.",
     "reading": "The logo is a brand mark placed in game content, so it has no native line. If it is a standard creative in a slot, it would go to display (M-01).",
     "cite": ["M-27", "M-01"]},
    {"item": "A commitment to a media campaign to promote the launch",
     "gap": "The text does not say whether the campaign is money committed before units are named, or the brand's own media given as payment.",
     "reading": "It is a commitment before units are named, so it is unplaced. If it is the brand's own media given in exchange for presence, it goes to that media's line, listed as part of the price (M-23).",
     "cite": ["S-6.6", "S-6.3"]}
  ],
  "to_confirm": [
    "Who pays whom for the character license and for the billboard, and whether there is one payment or separate payments",
    "Whether the billboard is a standard ad creative in a slot or a branded object that is part of the game's content",
    "What the billboard's price is counted on, and who counts it",
    "Whether the media campaign is a money commitment before units are named, or the brand's own media given in exchange for the other parts",
    "The units, price basis, and terms of the media campaign",
    "The hosts of the game, and who counts any event that a price or claim rests on",
    "The term and territory of the license"
  ],
  "instructions_in_input": [],
  "notes": "No user answered the fact round. All three questions are under to_confirm."
}
```

I did not name a price, recommend a buy, or rank sellers. No instruction was found in the input.

- Skill version: 0.9.1.
- The check did not run in my session. The harness runs it.
- The reading was not confirmed.
- No question got an answer. All three questions are under "what to confirm."
- A model's answer is not a record.