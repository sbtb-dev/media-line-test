# Case twitch-winter-drops-2026-12: run through the skill, v0.7.0

A fresh subagent. Input given: the text of `tests/cases/twitch-winter-drops-2026-12/input.md`, without its heading. The user was not available to answer questions. The JSON answer is in `twitch-winter-drops-2026-12.json`.

## Answer

The input is a public announcement, not an offer to a brand. I used the offer form, because N-12 gives an event announcement as its example. Every fact is the claim of the post's publisher. The input has no instruction to the model, so I ignored no instruction.

**Buyer:** T-Mobile. The source is the input ("Buyer for this case: T-Mobile").

**Questions and answers (fact round).** The user was not available, so no question was answered. Each answer is "not stated", and each question is also under part 4.

| Fact | Question | Answer |
|---|---|---|
| payer | Does T-Mobile pay for the "presented by T-Mobile" title, and to whom? | Not stated |
| parts | What does T-Mobile get in addition to its name in the title and the first line? | Not stated |
| price_basis | What is the title sponsorship's price counted on? | Not stated |
| counter | Who counts any figure for the title that is reported to T-Mobile? | Not stated |
| payer | Who pays for each of the about 40 per-game Drops campaigns? Does T-Mobile pay for any of them? | Not stated |
| reward_branding | Does any reward show T-Mobile's marks? | Not stated |
| reward_grantor | Who grants each reward: the publisher, Twitch, or T-Mobile? | Not stated |

**1. What it is**

| # | Part |
|---|---|
| 1 | Title sponsorship: "Winter Drops Fest 2026, presented by T-Mobile" (the name is in the title and the first line only) |
| 2 | About 40 per-game Drops campaigns. Viewers earn rewards when they watch Drops-enabled streams for a set time. |
| 3 | New subscriptions and gift subscriptions that viewers buy to earn rewards |
| 4 | Rewards: chat badges, emotes, and in-game items (skins, cosmetics, boosts) |

**2. Where each part goes** (only parts that T-Mobile pays for)

| # | Line | Compare with | Hosts / counter / price basis | Cite |
|---|---|---|---|---|
| 1 | Sponsorship, by parts | Compare each part separately. The only stated part is the name in the title and the first line. | Twitch / not stated / not stated | M-09, N-12, S-6.1 |

**3. What has no native line**

Nothing. The post names no brand presence or objective inside play for T-Mobile. Route: not applicable.

**4. What to confirm**

- Does T-Mobile pay for the title, and to which party?
- What does T-Mobile get in addition to the name? The post states no other part. Each part goes to its own line (S-6.1).
- The unit, price basis, currency, and terms of the title sponsorship.
- The hosts other than Twitch, and who counts any figure that is reported to T-Mobile.
- Who pays for each per-game campaign. Does any publisher pay Twitch or a creator?
- Who grants each reward (N-11).
- Does any reward show T-Mobile's marks? If yes, that reward is a brand presence inside play (M-27), and it must be placed for T-Mobile.
- Does Twitch report campaign, subscription, or reward counts to T-Mobile? Those counts are media engagement unless a comparison comes with them (C-3.2).
- The source of every fact. Each fact is the claim of the post's publisher.

**5. Judgment calls**

| Item | Gap | Reading | Cite |
|---|---|---|---|
| Title sponsorship | M-09 names esports teams, leagues, and tournaments, not a platform event. The post does not say that T-Mobile pays. | The event title is a sponsorship, compared by parts. "Presented by" is read as a part that T-Mobile pays for. The payer is in part 4. | M-09, N-12, S-6.1 |
| Per-game Drops campaigns | The payer is not stated. | T-Mobile is named only in the title, so I read the campaigns as not bought by T-Mobile. Payer: not stated. | N-12, S-6.7 |
| Rewards | Branding and grantor are not stated. A branded item would go to M-27. | I read the rewards as not paid for, granted, or branded by T-Mobile. They are not a promotion (M-16) and not M-27. | N-11, S-6.7 |

**6. What this buyer does not buy**

| Part | Payer | Produces counts reported to the buyer | Cite |
|---|---|---|---|
| About 40 per-game Drops campaigns (watch-time rewards) | Not stated | Not stated | N-12, N-11, S-6.7, C-3.2 |
| New subscriptions and gift subscriptions | Viewers | Not stated | N-12, S-6.7, C-3.2 |
| Rewards: badges, emotes, in-game items | Not stated | Not stated | N-11, N-12, S-6.7, C-3.2 |

These parts bring people to the event. Any count from them is media engagement (C-3.2).

Skill version: 0.7.0. The check passed. A model's answer is not a record.

## Check

The subagent ran `scripts/check.py` once. Output: `Check passed.` It changed nothing. The subagent reported: the check accepts only `source: "user"` in `clarifications`, so each unanswered question has the answer "Not answered. The user was not available. Not stated." and also appears under `to_confirm`.
