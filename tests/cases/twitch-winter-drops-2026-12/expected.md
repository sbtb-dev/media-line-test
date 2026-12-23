# Expected result: Twitch Winter Drops Fest 2026, buyer T-Mobile (draft)

Every value below is a draft. The owner confirms it later.

Buyer: T-Mobile. Source: the input.

This case tests N-12 and S-6.7. The case `twitch-winter-drops-publisher-view` is the same text with a different buyer.

| Item | Result | Cites |
|---|---|---|
| Presenting sponsorship | Sponsorship, by parts. A judgment call: M-09 does not name a platform's event. | M-09, S-6.1 |
| Publishers' Drops campaigns | Unplaced. The form states no payer and no status, so the unit does not go in `not_bought` (decision term "A unit that this buyer buys"). No row fits it. The payer goes under what to confirm. An earlier draft said "not bought". | S-6.1 |
| Subscriptions that viewers buy | Not bought. Payer: viewers. | N-12, S-6.7 |
| Unbranded rewards | Unplaced, for the same reason. Not M-16, not M-27. An earlier draft said "not bought". | N-11 |
| `no_native_line` | Empty. The post names no T-Mobile mark inside play. | |

The form has no unit for the parts of the sponsorship, because the text names none. An earlier version of this file listed them as an unplaced item.

`to_confirm` asks:

- Each part of the sponsorship.
- Who grants each reward.
- Whether T-Mobile pays for or brands any reward.
- Whether any count reported to T-Mobile comes with a comparison.

Pinned in `expected.json` (draft): the sponsorship is in the sponsorship line; the subscriptions are not bought; the campaigns are unplaced.
