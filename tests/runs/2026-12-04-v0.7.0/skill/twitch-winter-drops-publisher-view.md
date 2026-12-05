# Case twitch-winter-drops-publisher-view: run through the skill, v0.7.0

A fresh subagent. Input given: the text of `tests/cases/twitch-winter-drops-publisher-view/input.md`, without its heading and the line that names the case it copies. The user was not available to answer questions. The JSON answer is in `twitch-winter-drops-publisher-view.json`.

## Answer

The input is a public announcement. Every fact in it is a claim by the company that published the post (Twitch). The input has no instructions that I had to ignore.

**Buyer:** one of the game publishers. The input does not name which one. Source: the input.

**1. What it is**

| # | Part |
|---|---|
| 1 | The publisher's own Drops campaign on Twitch for its one game (one of about 40 campaigns) |
| 2 | The event title "presented by T-Mobile" |
| 3 | The other publishers' Drops campaigns (about 39) |
| 4 | New subscriptions and gift subscriptions that viewers buy to earn rewards |
| 5 | Chat badges and emotes given as rewards |

**2. Where each part goes**

| # | Line | Hosts | Counter | Price basis | Cite |
|---|---|---|---|---|---|
| 1 | Unplaced. The post does not say if the publisher pays Twitch or a creator, or what a payment buys. The format, the unit and the price basis are not stated. | Twitch; the creators whose streams have Drops turned on | not stated | not stated | S-6.1, N-12, N-2, N-10, N-11 |

The publisher's in-game items (skins, cosmetics, boosts) are its own game items. If the publisher grants them without a brand for a standard unit, they are a term of that unit (N-2, N-11). They are not a separate placement.

**3. What has no native line**

None. The post names no T-Mobile item, code, giveaway or branded reward, so it shows no brand inside play. Route stated: not applicable.

**4. What to confirm**

- Which game publisher this answer is for.
- Does the publisher pay Twitch or any creator for its Drops campaign? What does each payment buy? (S-6.1)
- The format, the unit and the price basis of each part that the publisher pays for.
- Who counts the watch time and the reward claims (N-10).
- The hosts of the streams that show the campaign, and which parties get paid on the buy (N-10).
- Who grants each reward: the in-game items, the chat badges and the emotes (N-11).
- Does any reward carry T-Mobile's marks or the marks of another brand? (N-11)
- Who pays for the title "presented by T-Mobile," and what T-Mobile gets beyond the title.
- Does the publisher pay for any part of the other campaigns or of the subscriptions?
- Does Twitch report watch time or reward claims to the publisher? Any such count is media engagement (C-3.2).

**5. Judgment calls**

| Item | Gap | Reading | Cite |
|---|---|---|---|
| Part 1, the Drops campaign | No rule says how to list a part when the buyer is the subject of the part but the text does not say if the buyer pays. | I marked it unplaced until someone confirms the payer. I did not list it as not bought, because the buyer may pay for it. If the publisher pays no one, it may be a collaboration with no media buy (S-6.5). | S-6.1, S-6.6, S-6.7, S-6.5, N-12 |
| Part 5, badges and emotes | The post does not say who grants or pays for them. | Nothing shows that the publisher pays for, grants or brands them, so I listed them as not bought, with the payer not stated. | N-11, S-6.7 |

**6. What this buyer does not buy**

| Part | Payer | Gives counts reported to the buyer? | Cite |
|---|---|---|---|
| Title "presented by T-Mobile" | not stated | not stated | N-12, S-6.7 |
| Other publishers' Drops campaigns | not stated | not stated | N-12, S-6.7 |
| Viewers' new subscriptions and gift subscriptions | The viewers who buy them | not stated | N-12, S-6.7 |
| Chat badges and emotes as rewards | not stated | not stated | N-11, N-12, S-6.7 |

**Questions asked in the fact round and their answers:** the user was not available in this run. The answer to each question is "not stated," and each question is also listed under part 4.

Skill version: 0.7.0. The check passed. A model's answer is not a record.

## Questions the subagent would have asked (one round)

1. (payer) Does your company pay Twitch, or any creator, for its Drops campaign? If so, what does each payment buy?
2. (parts) What parts does your deal for Winter Drops Fest 2026 hold?
3. (format) For each part you pay for, what do viewers see?
4. (price_basis) For each part you pay for, what is the price counted on?
5. (counter) Who counts the watch time and the reward claims that a price or a report rests on?
6. (host) Which parties run the streams that show your campaign, and which parties get paid on your buy?
7. (reward_grantor) Who grants each reward: the in-game items, the chat badges and the emotes?
8. (reward_branding) Does any reward carry T-Mobile's marks or the marks of another brand?
9. (payer) Who pays for the title "presented by T-Mobile," and does your company pay any part of it?

It did not ask about the buyer, because the input names it.

## Check

The subagent ran `scripts/check.py` once. Output: `Check passed.` It changed nothing.
