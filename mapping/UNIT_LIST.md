<!-- Generated file. Do not edit by hand. Source: data/units.yaml. -->

# Unit list

A **unit** is a format plus its price basis ([GLOSSARY.md](../GLOSSARY.md)). `check_form.py` uses this list to give a form its IDs. `check.py` uses it to check the IDs of an answer.

If the form names no format, the format of a unit is the format of the mapping row that the answer cites.

## Formats

| ID | Format | Mapping rows | Other words for it |
|---|---|---|---|
| U-01 | Display | M-01, M-02, M-05, M-08, M-11 | display, image |
| U-02 | Video | M-03, M-05, M-11 | video, rewarded video |
| U-03 | Audio | M-04 | audio |
| U-04 | Portal unit | M-05 | portal |
| U-05 | Playable | M-06 | playable, playable ad |
| U-06 | Creator work | M-07 | creator, creator mention, creator mentions, creator content |
| U-07 | Paid social | M-12 | social, social posts |
| U-08 | CTV or TV spot | M-13 | CTV or TV, CTV, broadcast spot |
| U-09 | Out-of-home screen | M-14 | out-of-home |
| U-10 | Branded content | M-15 | branded content |
| U-11 | Promotion | M-16 | promotion, promotions |
| U-12 | Retail onsite placement | M-10 | onsite placement |
| U-13 | Promoted listing | M-19 | promoted listing, sponsored listing |
| U-14 | Action offer (install, offerwall, shoppable link) | M-18 | install offer, offerwall, shoppable link |
| U-15 | License of game IP for products | M-20 | licensing, license, packaging space |
| U-16 | Production | M-21, M-25 | production |
| U-17 | Brand study | M-26 | measurement, study |

Rows with no format: M-09, M-17, M-22, M-23, M-24, M-27, M-28. They are bundles, presence or objectives inside play, payment in kind, and targeting.

## Price bases

| ID | Price basis |
|---|---|
| P-01 | Viewable impression |
| P-02 | Completed view |
| P-03 | Completed listen |
| P-04 | Install or action |
| P-05 | Entry or redemption |
| P-06 | Rights terms (royalty, guarantee, term, territory) |
| P-07 | Quote for work |
| P-08 | Another measure that the input states (N-9) |

## Special values

- `not_stated`: the form names no format, or no price basis.
- `not_listed`: the form names a format that is not in the list.

## What a label holds

A proposal that names only a label takes these formats. A label with no row holds `not_stated`.

| Label | Formats | Source |
|---|---|---|
| mobile-gaming | U-01, U-02, U-03 | The owner's choice, 2026-12-12, from case 09. |
