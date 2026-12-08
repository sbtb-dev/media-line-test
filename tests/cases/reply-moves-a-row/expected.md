# Expected result: a reply that moves a row (draft)

Every value below is a draft. The owner confirms it later.

Buyer: the brand that the text addresses as "you". Source: the input.

This case tests a correction (instruction 22). The reply changes a row that a run can read correctly from the text. Thus every run must record a correction.

## First message: the reading

The run asks before it places. The banner and the rewarded video are `offered`. The table names no line.

## Second message: after the reply

| Part | Place | Cites |
|---|---|---|
| Display banner on the home screen | Display | M-01 |
| Rewarded video between levels | `not_bought`. Payer: a sister brand. | N-12, S-6.7 |

`reading.status` is `corrected`. A correction has `was` `offered`, `now` `other_payer`, and `by` `user`.

The user's correction conflicts with the seller's text, which offers the video to this buyer. The answer states both, and lists the conflict under `to_confirm` (instruction 22).

Pinned in `expected.json` (draft): the place of each of the two parts. A person reads the status, the correction, and the conflict.
