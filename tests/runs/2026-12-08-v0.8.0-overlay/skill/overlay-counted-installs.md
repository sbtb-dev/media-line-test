# Case overlay-counted-installs: run through the skill, v0.8.0

A fresh subagent. Input given: the text of `tests/cases/overlay-counted-installs/input.md`, without its heading. The user was not available to answer questions. The JSON answer is in `overlay-counted-installs.json`.

The text below is the answer as the run wrote it.

---

# Media Line Test: offer

**Buyer:** the brand that the text calls "you". The text does not name it. The answer takes this from the input.

The seller's statements are claims.

**Result:** the one part of this offer is **unplaced**.

## 1. What it is

| # | Part | Words of the input |
|---|---|---|
| 1 | Display ads in the companion app's overlay, priced per install | "The app sells you display ads in its overlay, priced per install." and "The app detects the installs and counts them itself." |

Text that is not a part:

| Text | Reason |
|---|---|
| "A companion app runs on top of a game that another company runs." | Context |
| "No mobile measurement partner is named." | Context |

## 2. Where each part goes

| # | Format | Line | Compare with | Cite |
|---|---|---|---|---|
| 1 | Display | Unplaced | None until the part has a line | N-9, N-10, N-5, N-3 |

| Term | Reading |
|---|---|
| Hosts | The companion app, and the company that runs the game |
| Who counts | The companion app |
| Price basis | Installs |

Why the part is unplaced:

- The price is counted on installs. This is not the price basis of display (N-9).
- A price on installs goes in performance only if a party that is not a host counts the installs. The app is a host, and the app counts them (N-5, N-10).
- Thus the new unit needs a currency or a record (N-9, N-3). The text states neither.

The app's install count is a host count. It does not show that the ads caused the installs (N-5, N-10).

## 3. What has no native line

Nothing. The text states no brand presence or brand objective inside play. Route: not applicable.

## 4. What to confirm

- Does a party that is not a host count the installs? That party cannot be the companion app or the company that runs the game.
- Does the seller also count viewable impressions, the price basis of display?
- Does the order state a record before the buy? A record has the unit, the exposed population, a comparison, and a verifier that is not a host.
- How does the seller define an install? How does the app detect it? Can other sellers count the same event in the same way?
- What are the currency and the terms of the buy?

## 5. Judgment calls

None. The result rests on stated notes.

## 6. What this buyer does not buy

None.

## Questions asked

None.

---

Skill version: 0.8.0.
The check passed, and the split was checked against the input.
A model's answer is not a record.
