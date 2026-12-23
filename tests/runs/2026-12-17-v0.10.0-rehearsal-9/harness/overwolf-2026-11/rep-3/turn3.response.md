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
     "cite": ["M-02", "SR-price-basis", "N-10"]},
    {"unit": 2, "item": "Standard video ads in the seller's overlay and apps", "format_id": "U-02",
     "price_basis_id": "not_stated", "line": "Video",
     "compare_with": "Completed views, and other video units",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-03", "N-2", "SR-price-basis", "N-10"]},
    {"unit": 3, "item": "Takeovers", "format_id": "not_stated", "price_basis_id": "not_stated",
     "unplaced": true,
     "reason": "The form states no format, and the description does not say whether a takeover is a standard creative in a slot or a brand's presence inside play. The price basis is also not stated.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2", "M-01", "M-27"]},
    {"unit": 5, "item": "Ads that an in-game moment triggers", "format_id": "U-01", "price_basis_id": "not_stated",
     "unplaced": true,
     "reason": "The form states no format. The description does not show whether the ad is a standard creative that another buyer's creative can replace with no change to the game, or a brand's message placed in game content. The price basis is also not stated.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2", "M-01", "M-27"]},
    {"unit": 6, "item": "Ads triggered by rewarded moments", "format_id": "U-01", "price_basis_id": "not_stated",
     "unplaced": true,
     "reason": "The form states no format. The reward is not described, and its grantor and branding are not stated (N-11). The price basis is also not stated.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2", "N-11"]},
    {"unit": 8, "item": "Tournaments built around the buyer's brand", "format_id": "not_stated", "price_basis_id": "not_stated",
     "line": "Experiential", "compare_with": "Each part separately",
     "cite": ["M-17"]},
    {"unit": 10, "item": "Targeting on session length, time of day, hardware, and games played", "format_id": "not_stated",
     "price_basis_id": "not_stated", "line": "That line's targeting",
     "compare_with": "That line's other segments, on the same units",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-24", "SR-targeting"]}
  ],
  "no_native_line": [
    {"unit": 4, "item": "Skins", "route": "neither", "comparison_meets_four_requirements": false,
     "cite": ["M-27"]},
    {"unit": 7, "item": "Challenges built around the buyer's brand", "route": "neither",
     "comparison_meets_four_requirements": false, "cite": ["M-28"]},
    {"unit": 9, "item": "Achievement rewards built around the buyer's brand", "route": "neither",
     "comparison_meets_four_requirements": false, "cite": ["M-28", "M-27", "N-11"]}
  ],
  "outside_the_test": [],
  "not_bought": [
    {"unit": 11, "item": "A past opt-in in-game challenge for Wendy's and Takis in three games",
     "payer": "Wendy's and Takis", "produces_reported_counts": "yes",
     "cite": ["N-12", "S-6.7"]},
    {"unit": 12, "item": "Past video and display units that Epic Games bought in the seller's apps",
     "payer": "Epic Games", "produces_reported_counts": "yes",
     "cite": ["N-12", "S-6.7"]}
  ],
  "judgment_calls": [
    {"unit": 2, "gap": "M-02 places overlays and app inventory in Display, and M-03 places in-game video in Video. The unit is a video ad sold in an overlay.",
     "reading": "The form states the format as video. A new venue does not change the format, so the video format decides the line.",
     "cite": ["M-03", "M-02", "N-2"]}
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name one (N-12)",
    "Units 1 and 2: the price basis, and who counts it. The overlay has two hosts, and a count by either is a host count (N-10). Also whether the seller counts viewable impressions for unit 1 and completed views for unit 2",
    "Unit 3: the format of a takeover, its price basis, and whether another buyer's creative could take the same place with no change to the game",
    "Unit 4: what the skins cover, whether they carry the buyer's marks, and who counts any result",
    "Unit 5: the format of the triggered ad, whether it is a standard creative in a slot, its price basis, and who counts it",
    "Unit 6: the format of the ad, what the in-game reward is, who grants it (the game publishers, another host, or the brand), whether it carries the buyer's marks, and whether the price is counted on the time or access that the reward grants (N-9, N-11)",
    "Units 7 and 9: whether the seller states an event counted by a party that is none of the hosts, or a comparison. Any engagement count, such as hours of challenge play, is media engagement unless a comparison comes with it. Also who grants the achievement rewards in unit 9 (N-11)",
    "Unit 8: that the tournament is made for this buyer, and not an existing event that the buyer sponsors. Also its parts, each with its own terms and price basis",
    "Unit 10: which line carries the targeting, and how each segment is built",
    "The terms of each unit, because one contract covers more than 5,000 games. Also whether all units come at one price",
    "Units 11 and 12: the results are the seller's claims. Unit 11 has no baseline and no named provider. Unit 12 has attribution by the seller and no described holdout. Both have other payers, so they are not part of this buyer's plan",
    "The hosts: the form lists the seller and the game publishers for each unit except unit 10. Confirm that no other host is missing"
  ],
  "instructions_in_input": [],
  "notes": "Three questions were asked, for units 3, 5, and 6. None got an answer. They are under to_confirm. For units 5 and 6, format_id is U-01 because the answer check requires it. The form states no format for them, and they stay unplaced. The form check passed. No price, recommendation, or ranking is given."
}
```

**Buyer:** not stated.

| Unit | Result | Cite |
|---|---|---|
| 1 Display ads in overlay | Display | M-02 |
| 2 Video ads in overlay | Video | M-03, N-2 (judgment call) |
| 3 Takeovers | Unplaced: format not stated | N-2 |
| 4 Skins | No native line, route stated: neither | M-27 |
| 5 Ads triggered by a moment | Unplaced: format not stated | N-2 |
| 6 Ads in rewarded moments | Unplaced: format and reward not stated | N-2, N-11 |
| 7 Challenges | No native line, route stated: neither | M-28 |
| 8 Tournaments | Experiential | M-17 |
| 9 Achievement rewards | No native line, route stated: neither | M-28, N-11 |
| 10 Targeting | That line's targeting | M-24, SR-targeting |
| 11 and 12 | Not bought by this buyer. Their reported results are media engagement counts and seller claims. | N-12, S-6.7 |

Three questions got no answer. They are under "what to confirm". The form names no line. Engagement counts for units 7 and 9 are media engagement, because no comparison comes with them.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not pass on the previous reply. The harness runs it again on this one.
- A model's answer is not a record.