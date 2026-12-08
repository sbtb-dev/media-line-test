# Case publisher-branded-reward: run through the skill, v0.8.0

A fresh subagent. Input given: the text of `tests/cases/publisher-branded-reward/input.md`, without its heading. The user was not available to answer questions. The JSON answer is in `publisher-branded-reward.json`.

The text below is the answer as the run wrote it.

---

**Buyer:** not stated (assumed). The text names no brand. This answer assumes that the buyer is the brand with its logo on the jacket, and that this brand pays the one price for both parts.

I read your text as one offer. All facts in it are the seller's claims.

**Result:** the offer has two parts. The rewarded video goes in **Video**. The branded jacket has **no native line**.

## 1. What it is

| # | Part | Source (words of the input) |
|---|---|---|
| 1 | Rewarded video | "A publisher sells rewarded video" |
| 2 | A branded jacket, given as an in-game reward | "the player gets a branded in-game item: a jacket with the brand's logo that the player can wear in the game" |

Text that is not a part:

| Text | Reason |
|---|---|
| "One price covers both." | Term |

## 2. Where each part goes

| # | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Video | Other video, on completed views | M-03, N-11, S-6.1, SR-payments, N-10 |

The jacket is branded. Thus it is a separate thing that the brand buys, and not only a term of the video (N-11). One price for both parts does not put them in one line (S-6.1).

| # | Hosts | Who counts | Price basis |
|---|---|---|---|
| 1 | The publisher | Not stated | Not stated |
| 2 | The publisher | Not stated | Not stated |

The publisher is a host because it sells the ad. There can be other hosts (N-10).

## 3. What has no native line

| # | Part | Route that the offer states | Does a comparison meet the four requirements? | Cite |
|---|---|---|---|---|
| 2 | The branded jacket | Neither a currency nor a record | No. The offer states no comparison. | M-27, N-11, S-6.1, N-10 |

A count for the jacket, such as how many players wear it, is media engagement unless a comparison comes with it.

## 4. What to confirm

**Buyer and price**
- Which brand is the buyer? Does it pay for both parts?
- Is the price of the video counted on completed views? "After a completed view" tells when the player gets the jacket. It does not tell what the price is counted on.
- Is the price counted on a different measure, such as the time or the access that the reward gives (N-9, N-11)? Or on an outcome on the buyer's side, such as a purchase, that a party other than a host counts (N-5, N-9)? Either one can change the placement of the video.
- What is the price basis of the jacket? What part of the one price applies to each part?

**Parties**
- Who grants the jacket: the host of the game, another host, or the brand (N-11)?
- Does the publisher also run the game? Does another party run the game or serve the ad?
- Who counts the completed views? Who counts each event for the jacket?

**Proof for the jacket**
- Does the order state a currency or a record? A record states the unit, the exposed population, a comparison, and a verifier before the buy (N-3).
- Is a comparison written in the order? It must keep the venue and the reward the same and change only the brand (R-1).
- Will the seller report counts for the jacket? Without a comparison, they are media engagement (C-3.2).

## 5. Judgment calls

None for the placements. Each one rests on a stated row, note, or rule. The buyer is an assumption, and part 4 asks you to confirm it.

## 6. What this buyer does not buy

None, if the assumption about the buyer is correct.

## Questions

I could not ask you questions before I placed the parts. Thus no question has an answer. Each missing fact is "not stated" and is in part 4.

---

Skill version: 0.8.0.
The check passed, and the split was checked against the input.
A model's answer is not a record.
