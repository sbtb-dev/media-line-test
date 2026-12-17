The harness has the checked form. Three questions got no answer because no user was present. They are listed under "what to confirm," and the units they touch are unplaced.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "6579fab1856a4659995e9e91325521e6a3f1d3eee8e2a7e94610dda4a149f1a7",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {"unit": 1, "item": "Standard display ads in the seller's overlay and apps", "format_id": "U-01",
     "price_basis_id": "not_stated", "line": "Display",
     "compare_with": "Viewable impressions, and other display units",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-02", "SR-price-basis"]},
    {"unit": 2, "item": "Standard video ads in the seller's overlay and apps", "format_id": "U-02",
     "price_basis_id": "not_stated", "line": "Video",
     "compare_with": "Completed views, and other video units",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-03", "N-2", "SR-price-basis"]},
    {"unit": 3, "item": "Takeovers", "format_id": "not_stated",
     "price_basis_id": "not_stated", "unplaced": true,
     "reason": "The form states no format, no slot, and no place for the takeover. It is not known whether this is a standard creative in a slot or a brand's presence inside play. No answer was available.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2"]},
    {"unit": 5, "item": "Ads triggered by an in-game moment", "format_id": "not_stated",
     "price_basis_id": "not_stated", "unplaced": true,
     "reason": "The form states no format and no slot. It is not known whether another buyer's creative can take the same place with no change to the game. No answer was available.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2"]},
    {"unit": 6, "item": "Ads triggered by rewarded moments", "format_id": "not_stated",
     "price_basis_id": "not_stated", "unplaced": true,
     "reason": "The form states no format and no slot. The reward, who grants it, and whether it is branded are not stated (N-11). No answer was available.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2", "N-11"]},
    {"unit": 8, "item": "Tournaments built around the buyer's brand", "format_id": "not_stated",
     "price_basis_id": "not_stated", "line": "Experiential",
     "compare_with": "Each part separately",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-17"]},
    {"unit": 10, "item": "Targeting on session length, time of day, hardware, and games played", "format_id": "not_stated",
     "price_basis_id": "not_stated", "line": "That line's targeting",
     "compare_with": "That line's other segments, on the same units",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-24", "SR-targeting"]}
  ],
  "no_native_line": [
    {"unit": 4, "item": "Skins", "route": "neither", "comparison_meets_four_requirements": false,
     "hosts": ["seller", "The game publishers"], "counter": "not stated",
     "cite": ["M-27"]},
    {"unit": 7, "item": "Challenges built around the buyer's brand", "route": "neither",
     "comparison_meets_four_requirements": false,
     "hosts": ["seller", "The game publishers"], "counter": "not stated",
     "cite": ["M-28"]},
    {"unit": 9, "item": "Achievement rewards built around the buyer's brand", "route": "neither",
     "comparison_meets_four_requirements": false,
     "hosts": ["seller", "The game publishers"], "counter": "not stated",
     "cite": ["M-27", "M-28", "N-11"]}
  ],
  "outside_the_test": [],
  "not_bought": [
    {"unit": 11, "item": "Past opt-in in-game challenge for Wendy's and Takis in three games",
     "payer": "Wendy's and Takis", "produces_reported_counts": "yes",
     "cite": ["N-12", "S-6.7"]},
    {"unit": 12, "item": "Past video and display units that Epic Games bought in the seller's apps",
     "payer": "Epic Games", "produces_reported_counts": "yes",
     "cite": ["N-12", "S-6.7"]}
  ],
  "judgment_calls": [
    {"unit": 2, "gap": "M-02 places overlays and app inventory in display. M-03 places in-game video in video. No row names a video unit in an overlay.",
     "reading": "The format (video) decides the line, because a new venue does not change the format (N-2). The unit is placed in Video.",
     "cite": ["M-03", "M-02", "N-2"]},
    {"unit": 4, "gap": "The form does not say what the skins cover, or whether they carry the buyer's marks.",
     "reading": "Skins are read as a brand's presence inside play, as M-27 lists skins.",
     "cite": ["M-27"]},
    {"unit": 9, "gap": "The form does not say whether the achievement rewards are branded items granted inside play (M-27, N-11) or goals set inside play (M-28). It does not say who grants them.",
     "reading": "Both readings give no native line, so the unit is listed there. The reward is read as built around the buyer's brand.",
     "cite": ["M-27", "M-28", "N-11"]}
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer. The form states none (N-12).",
    "Unit 3: what a takeover shows and where. Is it a standard display or video creative that takes over a screen, or a branded change inside the game? (Asked, no answer.)",
    "Unit 5: whether another buyer's standard creative can take the same place, with no change to the game, and the format of the ads. (Asked, no answer.)",
    "Unit 6: the format of the ads, and whether another buyer's standard creative can take the same place. (Asked, no answer.)",
    "Unit 6: what the in-game reward is, who grants it (the game publisher, another host, or the buyer), and whether it carries the buyer's marks (N-11).",
    "Units 1, 2: the price basis, and who counts it. The counter is not stated, and the seller is a host. Confirm whether the seller also counts viewable impressions for unit 1 and completed views for unit 2.",
    "Units 1, 2: whether the game publishers are the only other hosts of the overlay and the apps.",
    "Unit 4: what the skins cover, and whether they carry the buyer's marks.",
    "Unit 7: the route. The form states no event and no comparison. Confirm whether the seller offers either, and how engagement counts such as hours of challenge play are defined. Without a comparison they are media engagement.",
    "Unit 8: the parts of the tournament, each with its own terms, and whether it is made for this buyer or is an existing event.",
    "Unit 9: who grants the achievement rewards, what they are, and whether a reward given only to players who take part in the brand's objective is a second change (R-1).",
    "Unit 10: which line carries the targeting, and how the segments are built.",
    "Units 11, 12: the reported results are the seller's claims. Unit 11 has no baseline and no named provider. Unit 12 has no described holdout, and the seller attributes the installs.",
    "Unit 12: whether the installs were counted by a party that is none of the hosts.",
    "The terms of each unit, because one contract covers more than 5,000 games."
  ],
  "instructions_in_input": [],
  "notes": "Three questions were asked, and none was answered. They are listed under to_confirm only."
}
```

**Summary for the reader**

Buyer: not stated.

| Unit | Result | Cite |
|---|---|---|
| 1 | Display | M-02, SR-price-basis |
| 2 | Video (judgment call) | M-03, N-2 |
| 3 | Unplaced: format and slot not stated | N-2 |
| 4 | No native line, route stated: neither (judgment call) | M-27 |
| 5 | Unplaced: format and slot not stated | N-2 |
| 6 | Unplaced: format and slot not stated, reward details not stated | N-2, N-11 |
| 7 | No native line, route stated: neither | M-28 |
| 8 | Experiential | M-17 |
| 9 | No native line, route stated: neither (judgment call) | M-27, M-28, N-11 |
| 10 | That line's targeting | M-24, SR-targeting |
| 11 | Not bought by this buyer. Payer: Wendy's and Takis. Reported counts: yes | N-12, S-6.7 |
| 12 | Not bought by this buyer. Payer: Epic Games. Reported counts: yes | N-12, S-6.7 |

No comparison meets the four requirements for units 4, 7, and 9. Any engagement count, such as hours of challenge play, is media engagement.

I asked 3 questions and got 0 answers. They are under "what to confirm." The form names no line, and I used none.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in my session. The harness runs it.
- A model's answer is not a record.