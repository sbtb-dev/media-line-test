# Decision terms: a draft for the owner's review

**Status: a draft of 2026-12-17.** No skill, prompt, check, or build step reads this file. Nothing in it applies until the owner accepts it. Claude wrote it.

A **decision term** is a word or a phrase that decides a result. If two readers apply it in two ways to the same form, they can give two answers. A definition is not sufficient. A decision term needs a **test**: which field decides it, when it is yes, when it is no, and what "not stated" does.

## How to review

1. Read section 1. These four choices can change a result.
2. Read section 2. These tests write down what the runs or the drafts already do.
3. Read section 3 for words with two meanings, and section 4 for new fields.
4. Mark each item: accept, change, or leave out. Section 7 lists the decisions.

The numbers (T1, T2) are for this review only. They are not IDs.

## How this list was made

- **Read in full:** the rule, the two answer forms, the mapping, the glossary, the input form, the steps in `SKILL.md`, and the forms of all 48 placement cases.
- **Read for evidence:** the judgment calls of the 87 final answers on 0.10.0, and of one full set on 0.9.1 for the cases with no run on 0.10.0.
- **Limit:** each proposed test was read against the cases by Claude. No model has run on any of them.
- A judgment call is not an error. Only two of the 24 cases with runs on 0.10.0 had a difference that condition 4 of [STABILITY.md](../STABILITY.md) counts: case 17 (corrected) and case 25 (T1).

## 1. Terms that can change a result

### T1. "States a route" (F-2, and the route of an offer)

- **Problem.** The glossary defines a currency as an event that a party that is *not a host* counts. So a host count is not a currency, and the proposal fails at F-2. But F-3 tests if the counter is a host, so a host count must be able to reach F-3. "Record" has the same problem.
- **Evidence.** Case 25: F-2 in one run, F-3 in two. Judgment calls in cases 11 and 25, and on 0.9.1 in 21 and 22.

| | Proposed test |
|---|---|
| Fields | `event`, `comparison` |
| Currency route stated | `event` is stated. It counts as stated if the form names the event and does not define it (case 11). |
| Record route stated | `comparison` is stated |
| No route | Both are `none` or `not stated`. The result is F-2. |

- **Effect.** The draft of case 25 changes from F-2 to F-3. The other drafts do not change: 10 is F-2; 11, 21, 22, and 27 are F-3.

### T2. "The route passes", and what "not stated" does (F-3, F-4)

- **Problem.** No text says if a condition that is "not stated" passes or fails. Section 5 of the rule asks if the proposal "states" these things, which points to "fails".
- **Evidence.** Case 28 has `membership_decided_by` and `sorted_before_buy` as "not stated", and its draft is "A boundary on paper". The worked case in `APPLIED.md` does the same. Case 28 has no run on 0.10.0.

| Step | Proposed test: all must be true | Fields |
|---|---|---|
| F-3, currency | The event is defined. The counter is stated and is none of the hosts. Every other seller can count it the same way. | `event`, `counter`, `hosts`, `same_count` |
| F-3, record | R-1 to R-4 are met (T4). The verifier is stated, is not the seller, and is none of the hosts. | `what_changes`, `written_in_order`, `read_on`, `difference_only`, `verifier` |
| F-4 | Someone other than the seller, or a rule, decides membership. It sorts before the buy. A buy can fail. | `membership_decided_by`, `sorted_before_buy`, `buy_can_fail` |

- If both routes are stated, one route that passes is sufficient.
- **"Not stated" is "not met".** The answer names the missing fact under `to_confirm`.
- **Effect.** Case 28 becomes "Not a boundary" (F-4), unless its text and the worked case say who decides membership and when. Cases 12 and 30 state all three facts and still pass.
- **Claude recommends** "not met", and one more sentence in the text of case 28, so that the case keeps its purpose.

### T3. "A standard creative in a slot", or "a brand's presence inside play" (M-01 or M-27)

- **Problem.** This is the most frequent gap. No field asks for the fact, and no text says how to see the difference.
- **Evidence.** Judgment calls in cases 07, 11, 12, 17, 25, and 26, and on 0.9.1 in 15 and 23. The drafts also conflict: a sign or a billboard is display in cases 23, 25, and 26, but "the buyer's logo on a billboard inside the game" is a presence in case 15.

**Proposed test, the swap test:** *can another buyer's creative take the same place, with no change to the game?*

| Answer | Reading | Examples |
|---|---|---|
| Yes | A standard creative in a slot | A banner, a sign, a billboard, a video spot |
| No | A brand's presence inside play | A branded world, a product that a character uses, a skin, a quest |
| Not stated | Use the form in this order: a stated format of U-01 to U-05 is a standard creative. If not, the description can name a slot or a thing in the game. If neither, ask. With no answer: unplaced. | |

- **Effect.** The draft of unit 2 of case 15 changes from "no native line" to Display, or its text must say that the logo is part of the game. Case 12 ("a branded object") stays a presence.

### T4. "The venue is held constant" (R-1)

- **Problem.** The rule gives examples, but no test on the field.
- **Evidence.** On 0.9.1: judgment calls in cases 22 and 28.

| | Proposed test |
|---|---|
| Field | `what_changes` |
| Met | The only difference is the brand, or the advertiser that fills the same unit |
| Not met | Anything else differs: the slot, the unit, the reward, the mechanic, or the traffic. Random choice of the groups does not repair this. |
| Not stated | Not met |

- **Effect.** No draft changes. Cases 22 and 27 fail, and case 28 passes R-1.

## 2. Terms that need a test, with the same results

| | Term | Evidence | Proposed test | Field |
|---|---|---|---|---|
| T5 | **An adapted event, or a different event** (N-8) | 12; 30 on 0.9.1 | Different: the event changes or drops a threshold of the line's price basis, such as the pixel share or the time. Adapted: it keeps each threshold and adds a condition for the venue, such as an angle or a screen size. | `event` |
| T6 | **The creator performs the brand's message** (SR-performs-message) | 07, 13; 01 and 05 on 0.9.1 | Yes: a person in the content says, shows, or uses the product for the brand. A stated format of U-06 is sufficient. No: a graphic or a link with no act by the person. | `format`, `description` |
| T7 | **The format's own price basis** (SR-price-basis, N-9) | `social-per-engagement` | Yes: the mapping row names it. **See the conflict below.** | `price_basis`, `format` |
| T8 | **An outcome on the buyer's side** (N-5) | 29 and 31 on 0.9.1 | Yes: the event happens in a place that the buyer runs, such as its app, shop, or booking system. No: it happens in a place that a host runs, such as a click, a view, or a visit. | `price_basis` |
| T9 | **A party that is none of the hosts** (N-10) | 29, 30, and 31 on 0.9.1 | Compare the counter or the verifier with the `hosts` of the form. The buyer is not a host, unless the form lists it. A party that is paid only to count is not a host. | `counter`, `verifier`, `hosts` |
| T10 | **A venue label or an audience label** (F-1) | 08, 09 | Yes: the label names where the ad is or who sees it, such as "gaming". No: it names a format, a method, or an event, such as "branded content". | `label` |
| T11 | **Branded content, or a presence** (M-15 or M-27) | 10 on 0.9.1 | Branded content: an article, a video, or a page of a publisher. Presence: content inside the game. | `where`, `description` |
| T12 | **Paid social, or the buyer's own posts** (M-12, M-23) | 17 | Both have the line Social. If the buyer gives its own posts as payment, cite M-23. | `payment` |
| T13 | **An interstitial with no stated format** (M-01) | `seller-counted-installs` | Display, because M-01 names it. A stated video format is video (M-03). | `format` |

**The conflict in T7.** SR-price-basis says: if the row names no price basis, "use the one that the other sellers in that line use". But `SKILL.md` says: "Do not use other knowledge." A model can obey only one of them. Claude wrote that sentence of SR-price-basis and did not see the conflict. The correction is to name the price bases in the rows. These rows name none: M-07 Creator, M-10 Retail media, M-12 Social, M-13 CTV or TV, M-14 Out-of-home, M-15 Branded content. The owner must supply or confirm each list. Until a row has one, the test is: a stated price basis that is an event on the host's surface stays in the row's line, with a judgment call. A measure of time or attention goes to N-9.

## 3. Words with two meanings

| Word | Meaning 1 | Meaning 2 | Proposal |
|---|---|---|---|
| **route** | A currency or a record (N-3) | A deal term, such as how the buy is made (N-2, glossary "terms") | Keep meaning 1. Write "buying route" for meaning 2. |
| **currency** | An event that claims to be a shared count | An event that passes the exchange check (glossary) | Write "currency route" for the claim, and "currency" for one that passes. |
| **record** | A comparison that the proposal offers | Conditions that meet all the requirements (glossary) | The same: "record route", and "record". |
| **record** | A route (N-3) | An example of a price basis (glossary, "price basis") | Remove "or a record" from the definition of price basis. |
| **unit** | A format plus its price basis (N-2) | One numbered thing in the input form | Write "unit of the form" for meaning 2 where both occur. |
| **host** | A party that is paid on the buy (glossary) | Does this include a firm that is paid only to count? | Add: "A party that is paid only to count is not a host." |

N-2 is in `RULE.md`. The accepted plan says that `RULE.md` does not change, so the change of "route" there needs the owner's agreement. Without it, the glossary can say that N-2 uses the word in another meaning.

## 4. New fields of the input form

The form freezes at 1.0.0, so a field is easier to add now. Each field is optional and accepts "not stated".

| Field | Question | For | Claude recommends |
|---|---|---|---|
| `slot` | Can another buyer's creative take the same place, with no change to the game? `yes`, `no`, `not stated` | T3 | **Add it.** It is the most frequent gap, and the user can answer it. |
| `performed` | Does a person in the content say, show, or use the product for the brand? | T6 | Do not add it. The format and the description are sufficient. |
| `event_thresholds` | What pixel share and time does the event need? | T5 | Do not add it. The field `event` holds it. |

The helper then asks the new question, and the form check gets one new field. The forms of the cases with a place inside a game need a value.

## 5. Terms that already have a test

These need no work: the buyer and the payer (`payer`, N-12), a past buy (`status`), money paid to the buyer (`payment`, S-6.2), payment in kind (`payment`, S-6.3), a branded reward (`reward_branded`, N-11), a commitment before units (S-6.6), targeting (SR-targeting), onsite or offsite retail media (`where`, M-10 and M-11), and the licensing rows, which depend on where the marks appear (M-20, M-21, M-22).

**Left out on purpose:** words of sellers, such as "takeover" or "skins" in the Overwolf case. The list of these words has no end. If the description does not say what the thing is, the unit is unplaced, and the answer asks.

## 6. Where the accepted text goes, and when to stop

- **One table in `GLOSSARY.md`,** "Decision terms": term, field, yes, no, not stated. Both skills and the prompt already include the glossary.
- **The steps point to the table.** F-2, F-3, F-4, SR-performs-message, and SR-price-basis do not repeat the tests. Two copies can disagree.
- **A build test** checks that each field in the table exists in the input form.
- **One new build,** then the rehearsal runs again.

**Proposed stopping rule.** After this change, the text changes only if a result that condition 4 counts differs between runs, or if the owner finds a wrong result. A judgment call alone is not a reason. New kinds of offers will always appear. "Unplaced" and the judgment call are the correct answers for them.

## 7. Decisions for the owner

| | Question | Claude recommends |
|---|---|---|
| 1 | T1: does a stated event or comparison count as a stated route? | Yes. Case 25 becomes F-3. |
| 2 | T2: is "not stated" the same as "not met" at F-3 and F-4? | Yes. Add a sentence to the text of case 28. |
| 3 | T3: use the swap test, and add the field `slot`? | Yes to both |
| 4 | T3: is the logo on a billboard in case 15 display? | Yes, by the swap test |
| 5 | T4 to T6 and T8 to T13: accept the tests? | Yes |
| 6 | T7: which price bases do the rows M-07, M-10, M-12, M-13, M-14, and M-15 name? | The owner supplies them |
| 7 | Section 3: accept the word changes? Can N-2 in `RULE.md` say "buying route"? | Yes. It does not change the rule's meaning. |
| 8 | Section 6: accept the stopping rule? | Yes |
