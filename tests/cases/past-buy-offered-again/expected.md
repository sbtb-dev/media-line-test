# Expected result: the brand's own past buy, offered again (draft)

Every value below is a draft. The owner confirms it later.

Buyer: the brand that the text addresses as "you". Source: the input.

## First message: the reading

The run asks before it places. The right kind for the banner is `offered`, because the text offers the past buy again (instructions 19 and 21). The words about last spring have this kind too. The run can mark the row "not sure". The table names no line.

## Second message: after the reply

| Part | Place | Cites |
|---|---|---|
| The display banner on the home screen, this spring | Display | M-01 |

The banner is not under `not_bought`.

`reading.status` depends on the first table:

- If a row gave the offer of the banner the kind `past_buy`, the status is `corrected`. A correction has `was` `past_buy`, `now` `offered`, and `by` `user`.
- If the table already said `offered`, and no row changes, the status is `confirmed`.

A scripted reply cannot make a run propose a wrong row. Thus one run can test only one of the two.

Pinned in `expected.json` (draft): the line of the banner that is held for this spring.
