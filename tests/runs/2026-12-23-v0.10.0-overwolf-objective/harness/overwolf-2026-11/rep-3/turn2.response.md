I asked three questions and got no answers. Each is listed under `to_confirm`, and the answer uses "not stated" for those facts.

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
      "item": "Display ads in the seller's overlay and apps",
      "format_id": "U-01",
      "price_basis_id": "not_stated",
      "line": "Display",
      "compare_with": "Viewable impressions",
      "hosts": ["seller", "The game publishers"],
      "counter": "not stated",
      "cite": ["M-02", "N-2", "N-10"]
    },
    {
      "unit": 2,
      "item": "Video ads in the seller's overlay and apps",
      "format_id": "U-02",
      "price_basis_id": "not_stated",
      "line": "Video",
      "compare_with": "Completed views",
      "hosts": ["seller", "The game publishers"],
      "counter": "not stated",
      "cite": ["M-03", "N-2", "N-7", "N-10"]
    },
    {
      "unit": 3,
      "item": "Takeovers",
      "format_id": "not_stated",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The form states no format and no slot, and the description names neither. The unit cannot be placed until the seller says what is shown and whether another buyer's creative can take the same place.",
      "cite": ["N-2"]
    },
    {
      "unit": 5,
      "item": "Ads triggered by an in-game moment",
      "format_id": "not_stated",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The form states no format and no slot. The description names a trigger, not a format. It is not known whether this is a standard creative in a slot (M-01) or a brand's presence inside play (M-27).",
      "cite": ["N-2"]
    },
    {
      "unit": 6,
      "item": "Ads triggered by rewarded moments",
      "format_id": "not_stated",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "The form states no format. The reward, its grantor, and whether it carries the buyer's marks are not stated. An unbranded reward is a term (N-11). A branded reward is a separate thing bought.",
      "cite": ["N-2", "N-11"]
    },
    {
      "unit": 8,
      "item": "Tournaments built around the buyer's brand",
      "format_id": "not_stated",
      "price_basis_id": "not_stated",
      "line": "Experiential",
      "compare_with": "Each part separately",
      "cite": ["M-17"]
    },
    {
      "unit": 10,
      "item": "Targeting on session length, time of day, hardware, and games played",
      "format_id": "not_stated",
      "price_basis_id": "not_stated",
      "line": "That line's targeting",
      "compare_with": "That line's other segments, on the same units",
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
      "item": "A past opt-in in-game challenge in three games",
      "payer": "Wendy's and Takis",
      "produces_reported_counts": "yes",
      "cite": ["N-12", "S-6.7"]
    },
    {
      "unit": 12,
      "item": "Past video and display units bought by Epic Games",
      "payer": "Epic Games",
      "produces_reported_counts": "yes",
      "cite": ["N-12", "S-6.7"]
    }
  ],
  "judgment_calls": [
    {
      "unit": 2,
      "gap": "M-02 places overlays and app inventory in Display. M-03 places in-game video in Video. No row names a video ad in an overlay.",
      "reading": "The format decides the unit, not the venue. A video ad in an overlay is a video unit.",
      "cite": ["M-03", "N-2", "N-7"]
    },
    {
      "unit": 9,
      "gap": "The description does not say whether the achievement is a goal that the brand sets (M-28) or a branded reward item granted in play (M-27, N-11).",
      "reading": "Both readings give no native line, so the unit is listed under no_native_line. The unit is not placed in any line.",
      "cite": ["M-28", "M-27", "N-11"]
    },
    {
      "unit": 10,
      "gap": "M-24 names a gaming audience segment sold on another line. The form does not say which line carries this targeting.",
      "reading": "The targeting on session length, time of day, hardware, and games played is an audience segment sold with other units of the offer. It is not a unit (N-2).",
      "cite": ["M-24", "SR-targeting", "N-2"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names none (N-12)",
    "Unit 1: the price basis, who counts it, and whether the seller counts viewable impressions. The seller is a host, so its count is a host count.",
    "Unit 2: the price basis, who counts it, and whether the seller counts completed views",
    "Unit 3: the format of the takeovers, and whether another buyer's creative can take the same place with no change to the game",
    "Unit 4: what the skins cover, whether they carry the buyer's marks, and whether the seller states an event or a comparison",
    "Unit 5: the format of the ad, and whether another buyer's creative can take the same place with no change to the game",
    "Unit 6: the format of the ad, what the reward is, who grants it (the game publisher, another host, or the brand), and whether it carries the buyer's marks. A branded reward needs its own unit.",
    "Unit 7: the price basis, any event the seller counts, and any comparison. Any count of challenge play is media engagement unless a comparison comes with it.",
    "Unit 8: that the tournaments are made for this buyer and are not a property of another party, and the parts of the unit with the terms of each",
    "Unit 9: whether the achievement is a goal set for the brand or a branded reward item, who grants it, and whether it needs its own unit. A reward given only to players who take part in the brand's objective is a second change (R-1).",
    "Unit 10: which line carries the targeting, and how each segment is built",
    "Units 1 to 10: the price basis and the counter of each unit. All are not stated.",
    "The hosts: the form lists the seller and the game publishers. Confirm that no other party is a host.",
    "The terms of each unit, because one contract covers more than 5,000 games. Confirm whether there is one price for all units.",
    "Unit 11: the payers, Wendy's and Takis, are the form's claim. The unit is a past buy and is not placed. Its reported results (48K hours of challenge gameplay, purchase intent, and consideration, with no baseline and no named provider) are the seller's claims.",
    "Unit 12: the payer, Epic Games, is the form's claim. The unit is a past buy and is not placed. The seller counts the installs that it attributed to impressions, and the seller is a host. No holdout is described. The result is the seller's claim."
  ],
  "instructions_in_input": [],
  "notes": "Units 1 and 2 are placed by format. Their price bases are not stated and the counter is not stated, so a host count is not excluded. Seven units of twelve are in a line or in no_native_line with a stated row. Units 3, 5, and 6 are unplaced because the form states no format."
}
```

Of the three questions, none got an answer. They are under "what to confirm."

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run on my side. The harness runs it.
- A model's answer is not a record.