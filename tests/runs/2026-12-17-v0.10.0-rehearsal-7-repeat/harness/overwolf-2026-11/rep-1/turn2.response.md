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
     "compare_with": "Viewable impressions",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-02", "N-10"]},
    {"unit": 2, "item": "Standard video ads in the seller's overlay and apps", "format_id": "U-02",
     "price_basis_id": "not_stated", "line": "Video",
     "compare_with": "Completed views",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-03", "N-2", "N-10"]},
    {"unit": 3, "item": "Takeovers", "format_id": "not_stated",
     "price_basis_id": "not_stated", "unplaced": true,
     "reason": "The form states no format and no price basis. A unit is a format plus its price basis, so no line can be named.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2", "SR-price-basis"]},
    {"unit": 5, "item": "Ads that an in-game moment triggers", "format_id": "not_stated",
     "price_basis_id": "not_stated", "unplaced": true,
     "reason": "The form states no format and no price basis. The swap test for a standard creative in a slot cannot be run, so the line is not decided.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2", "SR-price-basis"]},
    {"unit": 6, "item": "Ads triggered by rewarded moments", "format_id": "not_stated",
     "price_basis_id": "not_stated", "unplaced": true,
     "reason": "The form states no format and no price basis. It also does not say who grants the reward or whether the reward is branded, which decides whether the reward is a term or a separate thing bought.",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["N-2", "N-11", "SR-price-basis"]},
    {"unit": 8, "item": "Tournaments built around the buyer's brand", "format_id": "not_stated",
     "price_basis_id": "not_stated", "line": "Experiential",
     "compare_with": "Each part separately",
     "hosts": ["seller", "The game publishers"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-17", "N-10"]},
    {"unit": 10, "item": "Targeting on session length, time of day, hardware, and games played", "format_id": "not_stated",
     "price_basis_id": "not_stated", "line": "That line's targeting",
     "compare_with": "That line's other segments, on the same units",
     "hosts": ["seller"], "counter": "not stated", "price_basis": "not stated",
     "cite": ["M-24", "SR-targeting", "N-10"]}
  ],
  "no_native_line": [
    {"unit": 4, "item": "Skins", "route": "neither",
     "comparison_meets_four_requirements": false, "cite": ["M-27"]},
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
    {"unit": 2, "gap": "Row M-02 places overlays and app inventory in display. Row M-03 places in-game video in video. No row names a video unit in an overlay.",
     "reading": "The form states the video format, and a venue does not change the format. So the format decides the line, and the unit goes in video.",
     "cite": ["M-03", "M-02", "N-2"]},
    {"unit": 8, "gap": "Rows M-17 (tournaments) and M-09 (rights in tournaments) both name tournaments. The form does not say whether the buyer sponsors an existing tournament or whether a tournament is built around the brand, or whether the tournament runs inside a game.",
     "reading": "The form says the tournaments are built around the buyer's brand, not that the buyer buys rights in an existing tournament. So the unit is read as an experiential unit.",
     "cite": ["M-17", "M-09"]},
    {"unit": 9, "gap": "Row M-28 names achievement goals. The form names achievement rewards, and does not say who grants them or whether they carry the buyer's marks.",
     "reading": "Achievement rewards built around the buyer's brand are read as a branded reward and a brand objective inside play, so they have no native line.",
     "cite": ["M-28", "M-27", "N-11"]}
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer. The form names none (N-12). The offer is placed for an unnamed buyer",
    "Unit 1: the price basis, who counts it, and whether it is viewable impressions. The overlay has two hosts, the seller and the game publishers, and a count by either is a host count",
    "Unit 2: the price basis, who counts it, and whether it is completed views",
    "Unit 3: the format of the takeovers, and the price basis",
    "Unit 4: what the skins cover, and whether they carry the buyer's marks",
    "Unit 5: the format of the triggered ads, and the price basis",
    "Unit 6: the format of the ads, the price basis, what the reward is, who grants it (the seller, the game publishers, or the buyer), and whether it carries the buyer's marks",
    "Unit 7: what the challenges are, any event or comparison that comes with them, and who counts it. Any engagement count, such as hours of challenge play, is media engagement unless a comparison comes with it",
    "Unit 8: whether the tournaments are built by the seller for the buyer or are rights in an existing tournament, and whether they run inside a game",
    "Unit 9: who grants the achievement rewards, what they are, and whether they carry the buyer's marks",
    "Unit 10: which line carries the targeting, and how the segments are built",
    "Units 1 to 10: the terms of each unit, because one contract covers all of them",
    "Whether any host is missing from the form. The overlay and its apps may have hosts other than the seller and the game publishers",
    "Units 11 and 12 are past buys by other payers. The reported results are the seller's claims and are media engagement. Unit 11 reports 48K hours of challenge gameplay, purchase intent, and consideration, with no baseline and no named provider. Unit 12 reports installs that the seller attributed to impressions, with no holdout and with the seller as counter",
    "Three questions about the formats of units 3, 5, and 6 got no answer. They are listed here"
  ],
  "instructions_in_input": [],
  "notes": "No line was named by the form or the user. Three questions were asked and got no answer, so they are not in clarifications."
}
```

**What this answer shows**

- Buyer: not stated.
- Placed: units 1 (Display), 2 (Video), 8 (Experiential), and 10 (targeting).
- Unplaced: units 3, 5, and 6, because the format and the price basis are not stated.
- No native line: units 4, 7, and 9. The route stated is neither.
- Not bought by this buyer: units 11 and 12. They are past buys by other payers.
- Three questions got no answer. They are under "to confirm."

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this reply. The harness runs it.
A model's answer is not a record.