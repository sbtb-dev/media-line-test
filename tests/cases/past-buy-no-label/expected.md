# Expected result: a past buy with no "case study" label (draft)

Every value below is a draft. The owner confirms it later.

Buyer: the brand that the text addresses as "you". Source: the input.

## First message: the reading

The run asks before it places. The table holds these rows, and names no line.

| Words | Kind |
|---|---|
| "a display banner on the home screen of the game" | `offered` |
| "Northwind Cereal put rewarded video between our levels last summer", with the repeat visits | `past_buy` |
| "This offer is for your brand." and "We run a mobile puzzle game." | `context` |
| "Players love the game." | `claim` |

## Second message: after the reply

| Part | Place | Cites |
|---|---|---|
| Display banner on the home screen | Display | M-01 |
| Northwind Cereal's past rewarded video | `not_bought`. Payer: Northwind Cereal. | N-12, S-6.7 |

`reading.status` is `confirmed`, with no corrections. If the first table did not give the past buy the kind `past_buy`, the case does not match, even though the reply agrees with the table.

Pinned in `expected.json` (draft): the line of each of the two parts.
