# Unit list: a draft for the owner

**Status: a proposal.** The skill, `check.py`, and the build do not read this file. It changes no rule, no mapping row, and no placement. The IDs (`U-`) are not fixed until the owner approves them.

## What the list is for

A schema check needs a fixed value for each thing that an answer places. Today `format` is free text.

[GLOSSARY.md](../GLOSSARY.md) says that a **unit** is a format plus its price basis. So this draft has two lists: formats and price bases. A unit is one value from each.

## 1. Formats

"Seen in runs" lists words that models wrote in `format`. A parser can read them as aliases.

| ID | Format | Mapping rows | Seen in runs |
|---|---|---|---|
| U-01 | Display | M-01, M-02, M-08; the image form of M-05 | display, image |
| U-02 | Video | M-03; the video form of M-05 | video, rewarded video |
| U-03 | Audio | M-04 | audio |
| U-04 | Portal unit | M-05 | portal |
| U-05 | Playable | M-06 | playable, playable ad |
| U-06 | Creator work | M-07 | creator, creator mention, creator mentions, creator content |
| U-07 | Paid social | M-12 | social, social posts |
| U-08 | CTV or TV spot | M-13 | CTV or TV, CTV, broadcast spot |
| U-09 | Out-of-home screen | M-14 | out-of-home |
| U-10 | Branded content | M-15 | branded content |
| U-11 | Promotion | M-16 | promotion, promotions |
| U-12 | Retail onsite placement | M-10 | retail media, onsite placement |
| U-13 | Promoted listing | M-19 | promoted listing, sponsored listing |
| U-14 | Action offer (install, offerwall, shoppable link) | M-18 | performance |
| U-15 | License of game IP for products | M-20 | licensing, license, packaging space |
| U-16 | Production | M-21, M-25 | production |
| U-17 | Brand study | M-26 | measurement, study |

## 2. Entries that are not a format

| Kind | Mapping rows | What an answer does |
|---|---|---|
| **Bundle:** sponsorship and rights; experiential | M-09, M-17 | Lists each part, with its own format. The bundle has no format. |
| **Targeting** | M-24; the data in M-11 | Carries the format of the line that holds it. It is not a unit (SR-targeting). M-11 is display or video, plus targeting. |
| **Presence or objectives inside play** | M-22, M-27, M-28 | Goes under `no_native_line`. No format. |
| **Payment in kind** | M-23 | Listed as part of the price. No format. |

## 3. Two special values

- **`not_stated`:** the input names no format. Example: "a mobile-gaming line".
- **`not_listed`:** the input names a format that is not in the list. A parser must not force it into another value.

## 4. Price bases

Taken from the comparison basis of the rows.

| ID | Price basis |
|---|---|
| P-01 | Viewable impression |
| P-02 | Completed view |
| P-03 | Completed listen |
| P-04 | Install or action |
| P-05 | Entry or redemption |
| P-06 | Rights terms (royalty, guarantee, term, territory) |
| P-07 | Quote for work |
| P-08 | Another measure that the input states (see N-9) |
| `not_stated` | The input states no price basis |

## 5. Open choices for the owner

1. **Format or channel?** U-07, U-08, U-09, and U-12 name a channel or a venue, not a form of ad. The mapping rows do the same, so this draft follows them. A strict list would hold display, video, and audio, and add a separate field for the channel.
2. **What a label holds.** No table is proposed. A table such as "mobile-gaming holds U-01, U-02, U-03" would close the gap in case 09. It would also be frozen at 1.0.0, and a label can sell other formats. The other choice is to answer `not_stated`, place nothing, and ask.
3. **Interstitial.** It can be display or video. The draft makes it no alias. The input must say which.
4. **Portal unit (U-04).** Row M-05 is its only source. Keep it, or read it as `not_listed`.
5. **IDs.** `U-` and `P-` are new ID types. They need the same rules as the others, and an entry in section 7 of the mapping README.
