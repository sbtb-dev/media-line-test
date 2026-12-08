# Case seller-counted-installs: run through the skill, v0.8.0

A fresh subagent. Input given: the text of `tests/cases/seller-counted-installs/input.md`, without its heading. The user was not available to answer questions. The JSON answer is in `seller-counted-installs.json`.

The text below is the answer as the run wrote it.

---

# Media Line Test: offer

**Buyer:** not stated (assumed). The text names no brand. This answer is for the brand that buys the interstitials from the network. It assumes that this brand pays for them.

All facts from the seller's text are claims.

**Result:** the interstitials are **unplaced** (N-9). The price is per install, and the seller's network counts the installs itself.

**Questions asked before placement:** none. You were not available. The open questions are in part 4.

## 1. What it is

| # | Part | Words of the input |
|---|---|---|
| 1 | Interstitials priced per install | "An in-game ad network sells interstitials priced per install" and "The network counts the installs with its own SDK" |

Text that is not a part:

| Words of the input | Reason |
|---|---|
| "No mobile measurement partner is named." | Context |

## 2. Where each part goes

| # | Format | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Display (M-01 names in-game interstitials) | Unplaced | No comparison until the unit has a line | N-9, N-5, N-10, N-3, C-3.1, M-01 |

| Term | How this answer reads it |
|---|---|
| Hosts | The in-game ad network. Also the party that runs each game (not named) (N-10). |
| Counter | The in-game ad network, with its own SDK |
| Price basis | Installs |

Why part 1 is unplaced:

- Installs are not the display price basis. Thus this is not the same unit as a usual display interstitial (N-9, M-01).
- A price per install is the performance price basis only when a party that is not a host counts the installs (N-5, N-9, N-10). Here, a host counts them.
- A new unit needs a currency or a record (N-9, N-3). The count by a host is not a currency (C-3.1). The text states no record.

## 3. What has no native line

Nothing. The text states no brand presence and no brand objective inside play.

## 4. What to confirm

- Which brand is this answer for? Does that brand pay for the interstitials?
- Does a party that is none of the hosts count the billed installs? Name the party. This fact can change the result: part 1 can then go in performance (N-9, N-5).
- Does the seller also count viewable impressions for these interstitials?
- Are the interstitials static display or video?
- Who runs each game in which the interstitials appear?
- How is a billed install defined? Can another seller count it the same way?
- Does the order state a record before the buy: the unit, the exposed population, a comparison, and a verifier?
- What are the terms of the buy?

## 5. Judgment calls

None. The result rests on a stated row, notes, and a check.

## 6. What this buyer does not buy

Nothing is listed. The text states no part with a different payer.

---

Skill version: 0.8.0.

The check passed, and the split was checked against the input.

A model's answer is not a record.
