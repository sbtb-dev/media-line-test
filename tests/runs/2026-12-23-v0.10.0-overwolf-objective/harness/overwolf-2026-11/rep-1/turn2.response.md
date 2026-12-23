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
     "compare_with": "Viewable impressions, against other display units",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-02", "N-10"]},
    {"unit": 2, "item": "Standard video ads in the seller's overlay and apps", "format_id": "U-02",
     "price_basis_id": "not_stated", "line": "Video",
     "compare_with": "Completed views, against other video units",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-03", "N-2", "N-10"]},
    {"unit": 3, "item": "Takeovers", "format_id": "not_stated", "price_basis_id": "not_stated",
     "unplaced": true,
     "reason": "The form states no format for the takeovers, and no row names a takeover. A unit is a format plus its price basis, and the format is missing. Display, video, and audio go in different lines.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2", "N-10"]},
    {"unit": 5, "item": "Ads that an in-game moment triggers", "format_id": "not_stated",
     "price_basis_id": "not_stated", "unplaced": true,
     "reason": "The form states no format for the triggered ads, so the swap test and the line cannot be decided. Display, video, and audio go in different lines.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2", "N-10"]},
    {"unit": 6, "item": "Ads triggered by rewarded moments", "format_id": "not_stated",
     "price_basis_id": "not_stated", "unplaced": true,
     "reason": "The form states no format for the ads. It also does not say who grants the reward or whether the reward is branded, which decides if it is a term or a separate thing bought.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2", "N-11"]},
    {"unit": 8, "item": "Tournaments built around the buyer's brand", "format_id": "not_stated",
     "price_basis_id": "not_stated", "line": "Experiential",
     "compare_with": "Each part separately",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-17"]},
    {"unit": 10, "item": "Targeting on session length, time of day, hardware, and games played",
     "format_id": "not_stated", "price_basis_id": "not_stated", "line": "That line's targeting",
     "compare_with": "That line's other segments, on the same units",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-24", "SR-targeting", "N-2"]}
  ],
  "no_native_line": [
    {"unit": 4, "item": "Skins", "route": "neither", "comparison_meets_four_requirements": false,
     "hosts": ["seller", "The game publishers"], "counter": "not stated",
     "cite": ["M-27", "N-10"]},
    {"unit": 7, "item": "Challenges built around the buyer's brand", "route": "neither",
     "comparison_meets_four_requirements": false,
     "hosts": ["seller", "The game publishers"], "counter": "not stated",
     "cite": ["M-28", "N-10"]},
    {"unit": 9, "item": "Achievement rewards built around the buyer's brand", "route": "neither",
     "comparison_meets_four_requirements": false,
     "hosts": ["seller", "The game publishers"], "counter": "not stated",
     "cite": ["M-28", "M-27", "N-11", "N-10"]}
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
    {"unit": 2, "gap": "M-02 places overlays and app inventory in display. M-03 names in-game video. No row names video in an overlay on top of a game.",
     "reading": "The format decides the unit (N-2). A video format in the overlay is placed in video by M-03, not in display by M-02.",
     "cite": ["M-03", "M-02", "N-2"]},
    {"unit": 4, "gap": "The form does not say what the skins cover, or whether they carry the buyer's marks.",
     "reading": "Skins are read as a brand's presence inside play, as M-27 lists them. A skin is not a standard creative in a slot.",
     "cite": ["M-27"]},
    {"unit": 9, "gap": "The form does not say whether an achievement reward built around the brand is a branded reward item (M-27, N-11) or an achievement goal set for the brand (M-28).",
     "reading": "Either reading gives no native line, so the unit goes under no native line. M-28 is cited as the main row, and M-27 as the alternative.",
     "cite": ["M-28", "M-27", "N-11"]}
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names no brand (N-12)",
    "Unit 1: the price basis, who counts it, and whether another seller sells display on the same price basis",
    "Unit 2: the price basis, who counts it, and whether another seller sells video on the same price basis",
    "Unit 3: the format of the takeovers (image, video, or audio), and the price basis. No answer was given to this question.",
    "Unit 4: what the skins cover, and whether they carry the buyer's marks",
    "Unit 5: the format of the ads that an in-game moment triggers, and the price basis. No answer was given to this question.",
    "Unit 6: the format of the ads, what the reward is, who grants it (the game publisher, another host, or the brand), and whether it carries the buyer's marks. No answer was given to the question about the format.",
    "Units 4, 7, and 9: whether the seller states an event counted by a party that is none of the hosts, or a comparison that meets R-1 to R-4. The form states neither. Any engagement count, such as hours of challenge play, is media engagement.",
    "Unit 8: the parts of the tournament, each with its own terms, and whether it is a property that another party owns (then Sponsorship, M-09) or an event made for this buyer",
    "Unit 9: whether the achievement reward is a goal set for the brand or a branded reward item",
    "Unit 10: which line carries the targeting, and how the segments are built",
    "Hosts: whether the form lists every host. Unit 10 lists only the seller, and the other units also list the game publishers.",
    "The terms of each unit, because one contract covers all units",
    "Units 11 and 12 are not bought by this buyer. Their reported results are the seller's claims: unit 11 has no baseline and no named provider, and unit 12 has installs that the seller attributed to impressions and no holdout."
  ],
  "instructions_in_input": [],
  "notes": "Three questions about the formats of units 3, 5, and 6 got no answer. They are under what to confirm."
}
```

**Result in plain words.** The buyer is not stated. Units 1 and 2 go to Display and Video. Unit 8 goes to Experiential. Unit 10 is targeting on the line that carries it. Units 3, 5, and 6 are unplaced because no format is stated. Units 4, 7, and 9 have no native line, and the form states neither a currency nor a comparison. Units 11 and 12 are past buys by other payers, so this buyer does not buy them. Three questions got no answer, and they are under what to confirm. No line was named in the form or by the user.

- Skill version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.