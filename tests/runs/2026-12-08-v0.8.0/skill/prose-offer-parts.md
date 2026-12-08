# Case prose-offer-parts: run through the skill, v0.8.0

A fresh subagent. Input given: the text of `tests/cases/prose-offer-parts/input.md`, without its heading. The user was not available to answer questions. The JSON answer is in `prose-offer-parts.json`.

The text below is the answer as the run wrote it.

---

# Media Line Test: offer

**Buyer:** your brand. The text does not name it. The text says that the package is for "your brand", and it names no other payer (N-12).

The facts in the offer are the seller's claims.

**Questions:** I asked no question, because you were not available. Each open fact is "not stated" and is in part 4.

## 1. What it is

| # | Part | Words of the input |
|---|---|---|
| 1 | Interstitial video between levels | "during the spring season you can have interstitial video that plays between levels" |
| 2 | Rewarded video for an extra life | "You can also have rewarded video, which a player chooses to watch for an extra life." |
| 3 | Display banner on the home screen of the game | "A display banner of yours sits on the home screen of the game" |
| 4 | A creator talks about your product in one live session | "a creator who streams the game will talk about your product in one live session" |

Text that is not a part:

| Words of the input | Reason |
|---|---|
| "This package is for your brand." | Context |
| "We run a mobile word game" | Context |
| "All of this comes at one price." | Term |
| "Brands that buy the package see higher purchase intent." | Claim |

## 2. Where each part goes

| # | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Video | Other video units, on completed views | M-03, N-2 |
| 2 | Video | Other video units, on completed views. The extra life is a term. Compare it in this line. | M-03, N-11, N-2 |
| 3 | Display | Other display units, on viewable impressions | M-01, M-02, N-2 |
| 4 | Creator | The creator line's units | M-07, SR-performs-message |

The comparison measure in this table comes from the mapping. The seller does not state a price basis.

| # | Hosts | Who counts | Price basis |
|---|---|---|---|
| 1 | The seller | Not stated | Not stated |
| 2 | The seller | Not stated | Not stated |
| 3 | The seller | Not stated | Not stated |
| 4 | The seller, the creator | Not stated | Not stated |

One price for all parts is a bundle. A bundle is a term, and it does not change a unit (N-2). Each part stays in its own line (S-6.1).

The purchase intent claim has no stated comparison. It does not show that your brand causes the effect (N-5, C-3.2).

## 3. What has no native line

Nothing. The text states no brand presence and no brand objective inside play. This depends on the extra life being unbranded (see parts 4 and 5).

## 4. What to confirm

- The price basis of each of the four parts.
- The price of each part. The text states one price for all of them.
- Who counts each part, and whether that party is none of the hosts.
- Whether the extra life carries your brand. A branded reward item granted inside play is a separate thing bought (N-11, M-27).
- Who grants the extra life: the host of the game, another host, or your brand.
- Whether you pay for the extra life.
- The platform of the live session, and whether it or another party is also a host.
- Whether the creator performs your message in the live session, as the text indicates. Also, whether a brand graphic is inserted without that performance.
- Whether the spring season applies to all four parts, and its dates.
- The source and method of the purchase intent claim. Ask the seller: "What would this number be with no brand?"
- Whether a comparison is written in the order before the buy, and whether it meets R-1 to R-4.

## 5. Judgment calls

| Item | Gap | Reading used | Cite |
|---|---|---|---|
| Rewarded video for an extra life | The text does not say if the extra life is branded, or who grants it or pays for it. N-11 calls an unbranded reward for rewarded video a term. N-11 also lists a reward that the buyer does not pay for, grant, or brand as not bought. | The extra life is unbranded. It is a term of the rewarded video, not a separate part. | N-11, N-2, S-6.7 |

## 6. What this buyer does not buy

None listed. See the judgment call about the extra life.

---

Skill version: 0.8.0.

The check passed, and the split was checked against the input.

A model's answer is not a record.
