# Case overwolf-2026-11: run through the skill, v0.8.0

A fresh subagent. Input given: the text of `tests/cases/overwolf-2026-11/input.md`, without its heading. The user was not available to answer questions. The JSON answer is in `overwolf-2026-11.json`.

The text below is the answer as the run wrote it.

---

# Media Line Test: the Overwolf offer

**Buyer:** not stated. The text addresses no brand. This answer assumes a brand to which Overwolf offers these products. Confirm the buyer.

Every fact in the text is the seller's claim.

**Questions:** I could not ask questions, so I asked none. Each open fact is "not stated" and is in part 4.

## 1. What it is

| # | Part | Words of the input |
|---|---|---|
| 1 | Standard Media: display | "Standard Media: IAB display and video in high-attention placements, served in Overwolf's own overlay and companion and tracker apps on top of games" |
| 2 | Standard Media: video | The same words as part 1 |
| 3 | Custom Media: takeovers | "Custom Media: takeovers and skins" |
| 4 | Custom Media: skins | "Custom Media: takeovers and skins" |
| 5 | Ads triggered by in-game moments | "Ads can be triggered by in-game moments, for example a message on screen when a player scores a kill" |
| 6 | Rewarded-moments triggered ads | ""Rewarded-moments triggered ads" give players in-game rewards for achievements" |
| 7 | Custom Activations: challenges | "Custom Activations: challenges, tournaments, and achievement rewards built around the brand" |
| 8 | Custom Activations: tournaments | The same words as part 7 |
| 9 | Custom Activations: achievement rewards | "achievement rewards built around the brand" |
| 10 | Targeting | "Targeting uses session length, time of day, hardware, and games played" |
| 11 | Case: Wendy's and Takis challenge | "Wendy's and Takis ran an opt-in in-game challenge in Fortnite, Marvel Rivals, and R.E.P.O." and "the seller reports 48K hours of challenge gameplay, purchase intent, and consideration, with no baseline and no named provider" |
| 12 | Case: rewards in that challenge | "players unlocked rewards" |
| 13 | Case: Epic Games video units | "Epic Games bought video and display units in Overwolf apps to acquire new Fortnite players" and "attributed 160,864 installs to impressions" |
| 14 | Case: Epic Games display units | The same words as part 13 |

Text that is not a part:

| Words of the input | Reason |
|---|---|
| "Every fact is the seller's claim." | Context |
| "Overwolf sells three products." | Context |
| "high-attention placements" | Claim |
| "the seller does not say what the rewards are or who grants them" | Context |
| "One contract covers more than 5,000 games." | Term |
| "No holdout is described." | Context |
| "The price basis is not stated." | Context |

## 2. Where each part goes

For parts 1, 2, 3, 5, 6, and 8:

- **Hosts:** Overwolf and the publisher of each game (N-10).
- **Counter:** not stated.
- **Price basis:** not stated.

| # | Part | Line | Compare on or with | Cite |
|---|---|---|---|---|
| 1 | Display | Display | Viewable impressions | M-02, N-2, N-10 |
| 2 | Video | Video | Completed views | M-03, N-2, N-7, N-10 |
| 3 | Takeovers | Display | Viewable impressions | M-02, N-2, N-7, N-10 |
| 5 | Moment-triggered ads | Display | Viewable impressions | M-02, N-2, N-10 |
| 6 | Rewarded-moments ads | Display | Viewable impressions | M-02, N-2, N-10, N-11 |
| 8 | Tournaments | Experiential, by parts | Each part separately | M-17, N-10 |
| 10 | Targeting | Not a unit. It is targeting on the line that carries it. | That line's other segments, on the same units | M-24, SR-targeting, N-2 |

Compare the high-attention claim inside the line of the part that it describes (N-2).

## 3. What has no native line

For all three parts, the hosts are Overwolf and the publisher of each game. The counter and the price basis are not stated.

| # | Part | Route that the offer states | A comparison meets the four requirements | Cite |
|---|---|---|---|---|
| 4 | Skins | Neither | No | M-27 |
| 7 | Challenges | Neither | No | M-28, N-10 |
| 9 | Achievement rewards | Neither | No | M-28, N-10, N-11 |

- Counts of play in these parts are media engagement, unless a comparison comes with them (C-3.2).
- A reward that goes only to players who take part in the brand's objective breaks R-1.

## 4. What to confirm

**Buyer and general facts**

- Which brand is this answer for?
- What is the price basis of each part? The seller states none.
- Who counts each event that a price or a claim rests on? A count by Overwolf or by a game publisher is a host count.
- Which party runs each game, overlay, and app? Where do the tournaments run?
- Does the one contract for more than 5,000 games commit money before the units are named? Which units does it cover?

**Parts**

- Part 1 and 2: Is display counted on viewable impressions, and video on completed views? Is the video in-stream, rewarded, or a different type?
- Part 1: What are the source and the method of the high-attention claim?
- Part 3: What are the format and the unit of a takeover?
- Part 4: Is a skin an item in game content, or a dressing of Overwolf's overlay or app?
- Part 5: What is the format? Is the trigger paid for separately, or is it a timing term?
- Part 6: What is the format? What is the reward? Who grants it: a game publisher, Overwolf, or the brand? Is it branded? Is it a code or an entry?
- Parts 7 to 9: Is each activation paid for separately?
- Part 8: What are the parts of a tournament, and the terms of each?
- Part 9: What are the rewards? Who grants them? Are they branded?
- Parts 4, 7, and 9: Will the order state a currency or a record? A record states the unit, the exposed population, a comparison, and a verifier that is not a host.
- Part 10: How is each segment built, and which line carries it?

**Cases**

- Wendy's and Takis: Who paid? Who granted the rewards? What are the baseline and the provider for purchase intent and consideration?
- Epic Games: Did a party that is not a host count the installs? Is there a holdout or a different comparison?

## 5. Judgment calls

| # | What the skill does not decide | Reading used | Rests on |
|---|---|---|---|
| 1 | The seller names Standard Media as one product with two formats. | Split into display and video. | S-6.1, N-2 |
| 2 | No row names video in an overlay or a companion app. M-02 gives Display for app inventory. The seller names Standard Media as one product. | Split by format. Video goes to Video. Confirm the price basis. | S-6.1, N-2, N-7, M-03 |
| 3 | The seller names Custom Media as one product. It does not state the format of a takeover. | Split from skins. A takeover is a display placement. Size and placement are compared within the line. | S-6.1, N-2, N-7, M-02 |
| 4 | The seller does not say what a skin changes. | Split from takeovers. M-27 names skins, so it is a presence inside play. If the skin only dresses the app, M-02 can apply. | S-6.1, N-2, M-27, M-02 |
| 5 | The seller does not name this as one of its three products, or as paid for separately. | A separate part in Display, from the on-screen message example. Timing is a term. | S-6.1, N-2, M-02 |
| 6 | The format and the reward are not described. | An on-screen display ad. The reward is a term until the seller shows that it is branded, or is a code or an entry. | N-11, N-2, M-02 |
| 8 | A tournament built around the brand can be an event or a set of objectives inside play. | M-17 names tournaments, so it goes to Experiential. | M-17, M-28 |
| 9 | The rewards are not described. | The brand's achievement goals. A branded reward item would also go by M-27. | M-28, N-11 |
| 11 | The text says that the brands ran the challenge, not that they paid. | A past buy by Wendy's and Takis. This buyer does not pay for it. | N-12, S-6.7 |

## 6. What this buyer does not buy

| # | Part | Payer | Produces counts that the seller reports | Cite |
|---|---|---|---|---|
| 11 | Wendy's and Takis challenge | Wendy's and Takis | Yes | N-12, S-6.7, C-3.2 |
| 12 | Rewards in that challenge | Not stated | Yes | N-11, S-6.7, C-3.2 |
| 13 | Epic Games video units | Epic Games | Yes | N-12, S-6.7 |
| 14 | Epic Games display units | Epic Games | Yes | N-12, S-6.7 |

About the case counts:

- The 48K hours of challenge gameplay are media engagement (C-3.2).
- The purchase intent and consideration results have no baseline and no named provider.
- In the Epic Games case, Overwolf served the impressions, matched the players, detected the installs, and attributed them. Thus the install count is a host count (N-10). It does not show that the ads caused the installs (N-5).

---

Skill version: 0.8.0.
The check passed, and the split was checked against the input.
A model's answer is not a record.
