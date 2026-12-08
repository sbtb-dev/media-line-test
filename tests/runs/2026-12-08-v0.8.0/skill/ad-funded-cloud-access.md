# Case ad-funded-cloud-access: run through the skill, v0.8.0

A fresh subagent. Input given: the text of `tests/cases/ad-funded-cloud-access/input.md`, without its heading. The user was not available to answer questions. The JSON answer is in `ad-funded-cloud-access.json`.

The text below is the answer as the run wrote it.

---

# Media Line Test: ad-supported cloud streaming

**Buyer:** not stated (assumed). The text names no brand. This answer is for a brand that buys the ads. Please confirm the brand.

I read the text as an offer, because it describes what a seller sells. All facts in it are the seller's claims. I asked no questions, because you were not available. The open questions are in part 4.

**Short result:** the ad block is **unplaced** (N-9). The seller describes it in minutes of access, and that is not the price basis of video.

## 1. What it is

| # | Part | Words of the input |
|---|---|---|
| 1 | The two-minute block of ads before the streaming session | "A player watches a two-minute block of ads"; "The seller describes the unit in minutes of access" |
| 2 | One hour of streaming that the player gets for watching the ads | "then streams for one hour" |

Text that is not a part:

| Words of the input | Reason |
|---|---|
| "A console maker tests ad-supported cloud streaming." | Context |
| "The ads run before the session and do not interrupt gameplay." | Term |

## 2. Where each part goes

| # | Format | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Video (my reading) | **Unplaced** | None until the price basis or a route is confirmed | N-9, N-11, N-6 |

| # | Hosts | Who counts | Price basis |
|---|---|---|---|
| 1 | The console maker; the seller | Not stated | Minutes of access |

- A price counted on time claims a new price basis (N-9). The first sentence of the rule then does not place the unit.
- The new unit needs a currency or a record. The text states neither one.
- Minutes of access are not an outcome on the buyer's side. Thus, they do not put the unit in performance (N-9).
- Treat a count of minutes of access as media engagement, unless a comparison comes with it (C-3.2).
- The position of the ads before the session does not change the format or the unit. Compare it within a line (N-2, N-7).

If the price is in fact counted on the usual video price basis, run the test again with that fact. The result for part 1 can then change.

## 3. What has no native line

Nothing. The text states no brand presence and no brand objective inside play. The ads run before the session.

## 4. What to confirm

- Who is the buyer?
- Who pays for each part, including the hour of streaming?
- Is the price counted on minutes of access? If not, what is it counted on?
- Does the seller also count the video price basis, such as completed views? Who counts it?
- Are the ads video? How many ads are in the block, and how long is each one?
- Who counts the minutes of access, and how is one minute defined?
- Is the seller the console maker? Which other parties run the venue, serve or sell the ads, or are paid on the buy?
- Who grants the hour of streaming: the host of the game, another host, or the brand?
- Does the hour carry any brand?
- Does the seller report any counts from the hour of streaming to the buyer?
- Is there a currency, or a record written in the order before the buy?

## 5. Judgment calls

| Item | Gap | Reading used | Cite |
|---|---|---|---|
| Part 1 | The seller "describes" the unit in minutes of access. The text does not say that the price is counted on them. | A unit includes its price basis. Thus, the price is counted on minutes of access. | N-2, N-9 |
| Part 1 | The text does not name the format. | A player "watches" the ads, so the format is video. | M-03, N-2 |
| Part 2 | The text does not say who pays for, grants, or brands the hour. | It is an unbranded reward that the buyer does not pay for, grant, or brand. The minutes of access measure the ad unit. They are not a second thing bought. | N-11, S-6.7, S-6.1 |

## 6. What this buyer does not buy

| Part | Payer | Produces counts reported to the buyer? | Cite |
|---|---|---|---|
| One hour of streaming that the player gets for watching the ads | Not stated | Not stated. If the seller reports such counts, they are media engagement (C-3.2). | N-11, S-6.7 |

---

- Skill version: 0.8.0.
- The check passed, and the split was checked against the input.
- A model's answer is not a record.
