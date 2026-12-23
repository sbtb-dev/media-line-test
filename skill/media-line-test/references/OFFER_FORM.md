<!-- Generated file. Do not edit by hand. Source: forms/OFFER_FORM.md. Version: 0.10.0. -->

# Offer form

Use this form to answer an input form of the type `offer` (INPUT_FORM.md). It says how to place each unit, and how to set out the answer. Every fact of the input form is a claim, and the answer says so.

**Buyer:** the brand this answer is written for, as the form or the user's answer names it, or "not stated."

| Part | What it says |
|---|---|
| **1. What it is** | The units of the form: number, description, format, and price basis. |
| **2. Where each unit goes** | Its line and what to compare it with. Cite the ID of the mapping row, the reading note, or the scope item. Each payment goes to its own line. Any attention claim is compared in that line. List each unit that is unplaced, with the reason, and each unit that is outside the test. |
| **3. What has no native line** | A brand's presence or objectives inside play (M-27, M-28). Which route the form states: a currency (an event), a record (a comparison), both, or neither. Any engagement count is labeled media engagement unless a comparison comes with it. |
| **4. What to confirm** | Missing units, price bases, currencies, and terms, and claims to check with the seller |
| **5. Judgment calls** | Each placement that rests on a reading that no row, note, rule, or decision term states for this case. For each: the item, the gap, the reading used, and the IDs it rests on. If there is none, say so. |
| **6. What this buyer does not buy** | Units with another payer or no payer, and past buys (N-12, S-6.7). For each: the unit, the payer, and whether it produces counts reported to the buyer. |

Rules for the form:

- Use the tests in DECISION_TERMS.md.
- Cite the ID of a mapping row, a reading note, or a scope item for every placement, for example M-10. Where a second rule decides, cite its ID too, for example SR-targeting. If none applies, write "unplaced" and say what information is missing.
- Place each unit by what the payment buys, not by the name of the deal (rule, section 6.1). If a unit is outside the test, write "outside the test" and cite the ID of the scope item.
- Give one answer for one input form. Give each unit of the form exactly one entry, with its number. Do not add, split, or merge units.
- If one unit holds things that go in different lines, and no row covers them together, mark it "unplaced." Cite S-6.1, and ask under part 4 for one unit for each thing.
- Use the facts as the form gives them. Copy the hosts, the counter, the price basis, and the payer with the same words.
- If a description shows a host that the form does not list, do not add it. List it under part 4.
- A unit with the status `past_buy` goes under part 6, with its payer or "not stated" (N-12, S-6.7). Its reported results stay with it. They are the seller's claims.
- Name the buyer before part 1 (N-12). An answer has one buyer. If the buyer is not stated, list the question under part 4.
- Name the payer of each unit. Place only the units that the buyer pays for (S-6.1). List under part 6 (S-6.7) each unit that another party pays for, or that no party pays for. Such a unit is not "unplaced." If the payer is "not stated" and the unit is offered now, place it, and list the payer under part 4.
- A unit with the payment `paid_to_buyer` stays outside the test (S-6.2). Do not list it under part 6.
- Under part 6, say whether the part produces counts that a seller reports to the buyer. Those counts are media engagement (C-3.2). A result in `reported_results` is such a count, also for a past buy. Then write "yes."
- If a unit's price is counted on a measure in place of its format's own price basis, such as attention or time, name the format and say that the price basis differs. Mark the unit "unplaced" and cite N-9 (reading note 9). List under part 4 whether the seller also counts the format's own price basis. Exception to the exception: a price counted on an outcome on the buyer's side, by a party that is not the host (N-10), is the performance price basis. Place the part in performance, whatever its format (reading notes 5 and 9). Name the format under part 4. Do not move a standard creative in a slot to "a brand's presence inside play" because of its price basis.
- Do not supply a unit, price basis, currency, or term that the form does not state. List it under part 4.
- A brand's objectives inside play (M-28) are treated like a brand's presence inside play (M-27). They go under part 3. Report the route. Label any engagement count, such as hours of challenge play, as media engagement unless a comparison comes with it. A reward given only to players who take part in the brand's objective is a second change, and it breaks R-1.
- Name the hosts and the counter for each item that the result depends on. A venue can have more than one host (N-10). Where the rule asks for "a party that is not the host," the party must be none of the hosts. A count by any host is a host count. State the hosts, the counter, and the price basis in the answer, so that the answer shows how it read each term. If you cannot name a host, the counter, or the price basis, write "not stated" and list the question under part 4.
- Name a branded reward and who grants it (N-11). List the grantor under part 4.
- Mark every judgment call under part 5. A placement rests on a judgment call when no row, note, rule, or decision term states the reading for this case. An empty part 5 means that every placement rests on a stated row, note, rule, or decision term.
- Give no price, no recommendation, and no ranking of sellers.

## Filled example

The input form of this example is retailer-hub.offer.txt, in the repository. It describes a generic retailer's gaming hub with six units. Every fact in it is a claim.

**Buyer:** not stated.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | Onsite placements on the pages of the retailer's gaming hub | Not stated | Not stated |
| 2 | Creator content | Creator work (U-06) | Not stated |
| 3 | Social amplification | Paid social (U-07) | Not stated |
| 4 | Sweepstakes | Promotion (U-11) | Not stated |
| 5 | In-store events | Not stated | Not stated |
| 6 | Targeting on gamer profiles | Not stated | Not stated |

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Retail media | That retailer's other onsite units, and other retailers' onsite units | M-10 |
| 2 | Creator | The creator line's units | M-07, SR-performs-message |
| 3 | Social | The social line's units | M-12 |
| 4 | Promotions | Cost per entry or redemption | M-16 |
| 5 | Experiential, by parts | Each part separately | M-17 |
| 6 | Not a unit. It is targeting on the line that carries it. | That line's other segments, on the same units | M-24, SR-targeting |

Any attention claim in the offer is compared inside the line of the unit it describes.

**3. What has no native line**

Nothing in this offer is a brand's presence inside play. Route stated: not applicable.

**4. What to confirm**

- The buyer. The offer names no brand.
- The unit, the price basis, and the currency for unit 1 (impressions? viewable? by whom counted?).
- Whether the creator performs the brand's message in unit 2.
- The unit and the terms for unit 3.
- The entry or redemption terms for unit 4.
- The parts of unit 5, each with its own terms.
- Which line carries the targeting in unit 6, and how the segment is built.
- Whether the offer sets one price for all six units. If so, ask for the terms of each unit.
- The source and method of any attention claim. The claim is the seller's.
- The hosts of the venue, and who counts each event that a price or a claim rests on.

**5. Judgment calls**

None. Every placement rests on a stated row, note, rule, or decision term.

**6. What this buyer does not buy**

None.

*A model's or a planner's answer is not a record. Results vary.*
