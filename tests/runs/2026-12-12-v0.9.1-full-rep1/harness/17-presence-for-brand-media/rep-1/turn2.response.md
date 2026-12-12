```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"you\"",
  "buyer_source": "input",
  "items": [
    {"item": "Posts about the game on the brand's social accounts", "format": "social posts",
     "line": "Social", "compare_with": "Listed as part of the price. The brand pays with its own media.",
     "cite": ["M-23", "SR-in-kind", "S-6.3"],
     "source": ["you post about the game on your social accounts"]},
    {"item": "Space on the brand's product packaging", "format": "packaging space",
     "unplaced": true,
     "reason": "No line in the mapping fits packaging space. The unit and the price basis are not stated. The brand pays with its own asset, so it is listed as part of the price.",
     "cite": ["M-23", "SR-in-kind", "S-6.3"],
     "source": ["give us space on your product packaging"]}
  ],
  "no_native_line": [
    {"item": "Brand's product placed in the game", "route": "neither",
     "comparison_meets_four_requirements": false,
     "hosts": ["The seller"], "counter": "not stated",
     "cite": ["M-27", "M-22"],
     "source": ["We will place your product in our game"]}
  ],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [
    {"from": "No fee is paid", "reason": "term"}
  ],
  "clarifications": [],
  "reading": {
    "status": "not_confirmed",
    "corrections": []
  },
  "judgment_calls": [
    {"item": "Posts about the game on the brand's social accounts",
     "gap": "M-23 sends the brand's media to that media's own line. No row names the line for a brand's own social posts. The text also joins this part and the packaging part in one sentence with \"and\".",
     "reading": "The posts are the brand's own media, given as payment in kind. They go to the Social line and are listed as part of the price. They are a separate part from the packaging space.",
     "cite": ["M-23", "SR-in-kind", "S-6.1", "N-2"]},
    {"item": "Space on the brand's product packaging",
     "gap": "The text joins this part and the social posts in one sentence with \"and\". No row names a line for packaging space.",
     "reading": "The packaging space is a separate payment from the social posts. It is the brand's own asset, given in exchange. It is left unplaced until the seller states a unit and a price basis.",
     "cite": ["S-6.1", "N-2", "S-6.3"]}
  ],
  "to_confirm": [
    "The form of \"place your product in our game\": a standard creative in a slot, or the brand's product or marks shown as content inside the game world. A standard creative in a slot would go to display or video (M-01).",
    "Who runs the game, who else hosts the venue, and whether any party that is not a host counts and reports what happens (views, play time).",
    "Whether the order sets a comparison before the buy that holds the game surface constant and separates the brand's effect from the game's effect. If so, what it is.",
    "The brand's name. The text addresses the brand only as \"you\".",
    "The unit, the format and the price basis for the social posts: how many posts, on which accounts, and what they are counted on.",
    "The unit, the format and the price basis for the packaging space: size, placement, run length and reach.",
    "Whether the seller or the brand writes and performs the posts. If the brand performs a message for the seller, the posts may need another line (SR-performs-message).",
    "Whether \"No fee is paid\" means that no money moves in either direction. Money paid to the brand would be outside the test (S-6.2).",
    "Whether any reward is granted to players inside the game, and who grants and brands it (N-11).",
    "Any engagement count the seller reports for the placement is media engagement, unless a comparison comes with it."
  ],
  "instructions_in_input": [],
  "notes": "Nobody confirmed the reading or answered the questions, so the answer follows my own reading. The brand pays in kind with its own media and assets (S-6.3). The brand's presence inside play has no native line. The route stated is neither a currency nor a record."
}
```

**Buyer:** the brand the text addresses as "you". The text names no other payer.

**1. What it is**

| Part | Words of the input |
|---|---|
| Brand's product placed in the game | "We will place your product in our game" |
| Posts about the game on the brand's social accounts | "you post about the game on your social accounts" |
| Space on the brand's product packaging | "give us space on your product packaging" |

Text that is not a part: "No fee is paid" (term).

**2. Where each part goes**

| Part | Line | Compare with | Cite |
|---|---|---|---|
| Social posts | Social | Listed as part of the price. The brand pays with its own media. | M-23, SR-in-kind, S-6.3 |
| Packaging space | Unplaced. No line fits, and the unit and price basis are not stated. | Not applicable | M-23, SR-in-kind, S-6.3 |

**3. What has no native line**

| Part | Route stated | Comparison meets the four requirements? | Cite |
|---|---|---|---|
| Product placed in the game | Neither | No | M-27, M-22 |

Any engagement count the seller reports for the placement is media engagement, unless a comparison comes with it.

**4. What to confirm**

- No questions got an answer. Ten items are listed under what to confirm in the answer above.
- The main ones are the form of the placement, who hosts and who counts, whether a comparison is written in the order, the units and price bases of the posts and the packaging space, and what "No fee is paid" covers.

**5. Judgment calls**

- Social posts: M-23 sends the brand's own media to "that media's line". No row names the line for a brand's own posts. I used Social.
- Posts and packaging: the text joins them with "and". I split them as separate payments (S-6.1, N-2).

**6. What this buyer does not buy**

None.

I did not use any line from you, and none was named. The text holds no instruction to ignore.

- Skill version: 0.9.1.
- The check did not run. A harness runs it.
- The reading was not confirmed.
- A model's answer is not a record.