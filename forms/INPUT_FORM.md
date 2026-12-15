# Input form: a draft

**Status: a draft for the owner, for 0.10.0.** No script and no skill reads it yet. The schema is [schema/input_form.schema.draft.json](../schema/input_form.schema.draft.json).

The input form holds the facts of one offer or one proposed line, for one buyer. It is the only input of the skill. It is not the offer form or the proposed-line form, which say how to place and how to answer.

The form names no line and no route. It asks for the facts that decide them.

## The values that every fact can take

- **`not stated`**: the text does not say. The fact is open. Never guess.
- **`none`**: the text says that there is none. Example: "We offer no comparison."
- **An optional field that you leave out**: the text names nothing of this kind. A field that the tables call required cannot be left out.
- **`buyer` and `seller`** can stand for a name in `payer`, `counter`, `hosts`, `reward_grantor`, and `verifier`. Write a party the same way in every field, because the script compares names.
- **No amount of money** in any field except `quote`.

## The top of the form

| Field | Required | Values |
|---|---|---|
| `input_form` | Yes | `1`, the version of the form |
| `type` | Yes | `offer` or `proposed_line` |
| `prepared_by` | Yes | `user`, `helper_confirmed`, `other_tool_confirmed`, or `draft`. The form check will reject `draft`: a person must confirm it first. |
| `buyer` | Offer: yes. Proposed line: no. | A name, or `not stated` (N-12) |
| `seller` | No | A name, or `not stated` |
| `terms` | No | Words. Terms that apply to all units, such as one price for all. |
| `proposal` | Proposed line: yes. Offer: not permitted. | See "The proposal" |
| `units` | Yes | Offer: one or more. Proposed line: can be empty if the proposal names only a label. |

## Each unit

Make one unit for each thing that is paid for separately, and for each format. A branded reward is a unit of its own (N-11).

| Field | Required | Values |
|---|---|---|
| `unit` | Yes | The number: 1, 2, 3, with no gap |
| `description` | Yes | Plain words, 4 to 300 characters. One thing only. Not `not stated`. |
| `price_basis` | Yes | What the price is counted on: words, a price basis ID such as P-01, or `not stated` |
| `counter` | Yes | The party that counts that event: `buyer`, `seller`, a name, or `not stated` |
| `hosts` | Yes | A list of every host (N-10): `buyer`, `seller`, names, or only `not stated` |
| `payer` | Offer: yes. Proposed line: no. | `buyer`, `seller`, a name, `no payer`, or `not stated` |
| `payment` | Offer: yes. Proposed line: no. | See the next table |
| `status` | Offer: yes. Proposed line: no. | `offered_now`, `past_buy`, or `not stated` |
| `format` | No | A format ID such as U-01, a word from [the unit list](../mapping/UNIT_LIST.md), `not stated`, or `not listed` |
| `where` | No | Words. The surface or the place. |
| `reward` | No | Words, `none`, or `not stated`. What a player gets for taking part. |
| `reward_grantor` | If `reward` is stated | `buyer`, `seller`, a name, or `not stated` |
| `reward_branded` | If `reward` is stated | `yes`, `no`, or `not stated`. Does the reward carry the buyer's marks? If yes, the reward needs its own unit. |
| `reward_of` | Only on the unit of a branded reward | The number of the unit that carries the reward |
| `reported_results` | If `status` is `past_buy` | Words, `none`, or `not stated`. The counts or results that the text reports. |
| `terms` | No | Words. Length, floor, guarantee. |
| `quote` | No | A list of exact quotes of the seller's text. The helper always fills it. The skill does not get it. |
| The evidence fields | No | See "Evidence". In an offer only, for a unit with a defined event or a comparison. |

`payment` says how the payer pays:

| Value | Meaning |
|---|---|
| `money` | The payer pays money for the unit |
| `in_kind` | The payer pays with its own media or assets (S-6.3) |
| `given_as_payment` | This unit is what the buyer gives in place of money (S-6.3) |
| `paid_to_buyer` | The money goes to the buyer (S-6.2) |
| `none` | Nobody pays |
| `not stated` | The text does not say |

## The proposal

For a proposed line only.

| Field | Required | Values |
|---|---|---|
| `label` | Yes | The name of the proposed line, without the word "line" |
| `event` | Yes | See "Evidence" |
| `comparison` | Yes | See "Evidence" |
| `reason` | No | Words. Why the proposal says that it needs its own line. |
| `membership_decided_by` | If `event` or `comparison` is stated | The party or the rule that decides what enters the line, or `not stated` |
| `sorted_before_buy` | If `event` or `comparison` is stated | `yes`, `no`, or `not stated` |
| `buy_can_fail` | If `event` or `comparison` is stated | `yes`, `no`, or `not stated` |

If the proposal names only a label, leave the units empty. The script will take the units from the entry of the label in `data/units.yaml`. If the label has no entry, the form passes with a notice and has no units.

## Evidence

These fields are in the proposal of a proposed line. In an offer, they are in the unit. "Stated" means a value other than `not stated` or `none`.

| Field | Required | Values |
|---|---|---|
| `event` | In the proposal | Words. The event that the seller defines and counts. Or `none`, or `not stated`. |
| `same_count` | If `event` is stated | `yes`, `no`, or `not stated`. Can every other seller count the same event in the same way (C-3.1)? |
| `comparison` | In the proposal | Words. What the brand's result is set beside. Or `none`, or `not stated`. |
| `what_changes` | If `comparison` is stated | Words, or `not stated`. What is different between the two sides (R-1). |
| `written_in_order` | If `comparison` is stated | `yes`, `no`, or `not stated`. Is it in the order before the buy (R-2)? |
| `read_on` | If `comparison` is stated | Words, or `not stated`. The people that the result is read on (R-3). The answer calls them the exposed population. |
| `difference_only` | If `comparison` is stated | `yes`, `no`, or `not stated`. Is only the difference credited to the brand (R-4)? |
| `verifier` | If `comparison` is stated | `buyer`, `seller`, a name, or `not stated` |

## Two formats

Both formats hold the same fields and follow the same schema.

**Plain text.** For a person to fill in.

- The first line is `INPUT FORM 1`.
- Each fact is on one line: the name of the field, a colon, the value. Only the first colon divides them.
- A heading line starts each part: `PROPOSAL`, or `UNIT` and its number.
- A space and an underscore are the same in a field name and in a fixed value: `Price basis`, `offered now`. Case is ignored.
- Put a semicolon between hosts. Repeat the `Quote` line for a second quote.
- A line that starts with two spaces continues the line above. A line that starts with `#` is a comment.

**JSON.** For a tool to write.

**Recommended: plain text**, for the user and for the helper's draft. A person can read and correct it, and no bracket or comma can break it. Tools can give JSON, because both formats give the same data.

### A form to copy

```text
INPUT FORM 1
Type: offer
Prepared by: user
Buyer: not stated

UNIT 1
Description:
Status: offered now
Payer: buyer
Payment: not stated
Price basis: not stated
Counter: not stated
Hosts: not stated
```

```text
INPUT FORM 1
Type: proposed line
Prepared by: user

PROPOSAL
Label:
Event: not stated
Comparison: not stated

UNIT 1
Description:
Price basis: not stated
Counter: not stated
Hosts: not stated
```

## Filled examples

| Example | Type | Plain text | JSON |
|---|---|---|---|
| The retailer's hub, from the [offer form](OFFER_FORM.md) | Offer | [txt](examples/retailer-hub.offer.txt) | [json](examples/retailer-hub.offer.json) |
| The offer to Example Brand, from `SKILL.md`. It has another payer and money paid to the buyer. | Offer | [txt](examples/example-brand.offer.txt) | [json](examples/example-brand.offer.json) |
| A "trip line" in a transit app, with a comparison. Invented for this file. | Proposed line | [txt](examples/trip-line.proposed-line.txt) | [json](examples/trip-line.proposed-line.json) |
| A mobile-gaming line. It names only a label. | Proposed line | [txt](examples/mobile-gaming.proposed-line.txt) | [json](examples/mobile-gaming.proposed-line.json) |

## What the schema cannot express

Only the form check script can find these:

- that a format word or an ID is in `data/units.yaml`;
- that the unit numbers have no gap and no repeat;
- that `reward_of` names a unit that exists, and that a branded reward has its own unit;
- that `hosts` does not mix `not stated` with a name;
- that `prepared_by` is not `draft`;
- that no field except `quote` holds an amount of money;
- that the input is a form, and not free text.

Nothing can show that a fact is right, or that the split is right. The person who confirms the form owns both.
