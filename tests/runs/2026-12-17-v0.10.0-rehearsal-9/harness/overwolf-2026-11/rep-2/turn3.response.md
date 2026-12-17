```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "6579fab1856a4659995e9e91325521e6a3f1d3eee8e2a7e94610dda4a149f1a7",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Standard display ads in the seller's overlay and apps",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Viewable impressions, against other display units",
      "hosts": ["seller", "The game publishers"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-02", "SR-price-basis"]
    },
    {
      "unit": 2,
      "item": "Standard video ads in the seller's overlay and apps",
      "format_id": "U-02",
      "price_basis_id": "not_stated",
      "line": "Video",
      "compare_with": "Completed views, against other video units",
      "hosts": ["seller", "The game publishers"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-03", "M-02", "N-2", "SR-price-basis"]
    },
    {
      "unit": 3,
      "item": "Takeovers",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The form gives no format and no slot fact. The swap test cannot be run, so the unit could be a standard creative in a slot (M-01) or a brand's presence inside play (M-27).",
      "hosts": ["seller", "The game publishers"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-01", "M-27"]
    },
    {
      "unit": 5,
      "item": "Ads that an in-game moment triggers",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The form gives no format and no slot fact. The swap test cannot be run, so the unit could be a standard creative in a slot (M-01) or a brand's presence inside play (M-27).",
      "hosts": ["seller", "The game publishers"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-01", "M-27"]
    },
    {
      "unit": 6,
      "item": "Ads triggered by rewarded moments",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The form gives no format and no slot fact. The reward is not described: its grantor and whether it is branded are not stated (N-11). If the reward is unbranded, it is a term of a standard unit. If it is branded, it is a separate thing bought.",
      "hosts": ["seller", "The game publishers"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-01", "M-27", "N-11"]
    },
    {
      "unit": 8,
      "item": "Tournaments built around the buyer's brand",
      "format_id": "not_stated",
      "price_basis_id": "not_stated",
      "line": "Experiential",
      "compare_with": "Each part separately",
      "hosts": ["seller", "The game publishers"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-17"]
    },
    {
      "unit": 10,
      "item": "Targeting on session length, time of day, hardware, and games played",
      "format_id": "not_stated",
      "price_basis_id": "not_stated",
      "line": "That line's targeting",
      "compare_with": "That line's other segments, on the same units",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-24", "SR-targeting"]
    }
  ],
  "no_native_line": [
    {
      "unit": 4,
      "item": "Skins",
      "route": "neither",
      "comparison_meets_four_requirements": false,
      "cite": ["M-27"]
    },
    {
      "unit": 7,
      "item": "Challenges built around the buyer's brand",
      "route": "neither",
      "comparison_meets_four_requirements": false,
      "cite": ["M-28"]
    },
    {
      "unit": 9,
      "item": "Achievement rewards built around the buyer's brand",
      "route": "neither",
      "comparison_meets_four_requirements": false,
      "cite": ["M-28", "M-27", "N-11"]
    }
  ],
  "outside_the_test": [],
  "not_bought": [
    {
      "unit": 11,
      "item": "Past opt-in in-game challenge for Wendy's and Takis in three games",
      "payer": "Wendy's and Takis",
      "produces_reported_counts": "yes",
      "cite": ["N-12", "S-6.7", "C-3.2"]
    },
    {
      "unit": 12,
      "item": "Past video and display units that Epic Games bought in the seller's apps",
      "payer": "Epic Games",
      "produces_reported_counts": "yes",
      "cite": ["N-12", "S-6.7", "C-3.2"]
    }
  ],
  "judgment_calls": [
    {
      "unit": 2,
      "gap": "Row M-02 places overlays and app inventory in Display. Row M-03 places in-game video in Video. The unit is video in an overlay, and no row covers both.",
      "reading": "The format decides the line. A new venue does not change the format (N-2), so the video unit goes to Video.",
      "cite": ["M-03", "M-02", "N-2"]
    },
    {
      "unit": 9,
      "gap": "The form does not say whether the unit is an objective inside play (M-28) or a branded reward item granted inside play (M-27, N-11). The reward is not described.",
      "reading": "Either reading gives no native line, so the unit is listed there under the route that the form states (neither).",
      "cite": ["M-28", "M-27", "N-11"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer. The form does not name it. Confirm that the buyer is not Wendy's, Takis, or Epic Games (units 11 and 12).",
    "Units 1 and 2: the price basis, who counts the events, and whether the seller counts viewable impressions (unit 1) or completed views (unit 2). Whether another seller sells these formats on the same price basis. Whether the party that counts is none of the hosts.",
    "Unit 2: whether the unit is the same unit as unit 1 or a video unit of its own, and who counts the views.",
    "Unit 3: the format of a takeover, and whether another buyer's creative can take the same place with no change to the game.",
    "Unit 4: what the skins cover, whether they carry the buyer's marks, who grants them, and whether any event or comparison comes with them.",
    "Unit 5: the format of the ads, and whether another buyer's creative can take the same place with no change to the game.",
    "Unit 6: the format of the ads, whether another buyer's creative can take the same place with no change to the game, what the in-game rewards are, who grants them (the host of the game, another host, or the brand), and whether they carry the buyer's marks.",
    "Unit 7: who sets and scores the challenges, and whether an event or a comparison comes with them. Any count of challenge play is media engagement unless a comparison comes with it. A reward given only to players who take part in the brand's challenge is a second change (R-1).",
    "Unit 8: the parts of the tournaments, each with its own terms, and whether each tournament is made for this buyer.",
    "Unit 9: what the achievement rewards are, who grants them, whether they carry the buyer's marks (a branded reward needs its own unit), and whether any event or comparison comes with them.",
    "Unit 10: which line carries the targeting, and how the segments are built.",
    "Unit 11: this is a past buy. Its results (48K hours of challenge gameplay, purchase intent, consideration) are the seller's claims with no baseline and no named provider. The hours are media engagement.",
    "Unit 12: this is a past buy. The 160,864 installs are attributed by the seller, which is a host. No holdout is described. The counts are the seller's claims.",
    "The terms of each unit, because one contract covers more than 5,000 games. Confirm whether all units come at one price, and ask for the terms of each unit.",
    "The hosts of each venue beyond those the form lists, and who counts each event that a price or a claim rests on."
  ],
  "instructions_in_input": [],
  "notes": "Three questions were asked (units 3, 5, and 6) and got no answer. They are listed under to_confirm. The form names no line, and none was used. No price, recommendation, or ranking is given."
}
```

- The skill version is 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run on this corrected answer. The harness ran it on the earlier version, which had three errors. I corrected those errors.
- The three questions I asked got no answer. They are under "what to confirm" (units 3, 5, and 6).
- A model's answer is not a record.