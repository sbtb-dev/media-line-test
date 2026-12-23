<!-- Generated file. Do not edit by hand. Source: line-test/DECISION_TERMS.md. Version: 0.10.0. -->

# Decision terms

A decision term is a word or a phrase that decides a result. Each one has a test here. The field of the input form decides it. Use the test, and not your own reading of the word.

- A reading that a test decides is not a judgment call.
- "Not stated" also covers a field that the form leaves out.
- If the description decides a term, do not ask the user for the field.
- These tests apply the rule and the notes. They do not change them. They have no IDs: cite the note, the row, or the step.

## Routes and steps

| Term | Field | Yes | No | Not stated |
|---|---|---|---|---|
| **The form states the currency route** (F-2, N-3) | `event` | The field names an event. It is sufficient that the event has a name and no definition. | `none` | No |
| **The form states the record route** (F-2, N-3) | `comparison` | The field names a comparison. | `none` | No |
| **The currency route passes** (F-3, C-3.1) | `event`, `counter`, `hosts`, `same_count` | All are true: the event is defined, the counter is none of the hosts, and every other seller can count the event in the same way. | One is not true | It does not pass |
| **The record route passes** (F-3, C-3.2) | `what_changes`, `written_in_order`, `read_on`, `difference_only`, `verifier` | All are true: R-1 to R-4 are met, and the verifier is not the seller and is none of the hosts. | One is not true | It does not pass |
| **The venue is held constant** (R-1) | `what_changes` | Only the brand changes, or only the advertiser that fills the same unit. | Anything else changes: the slot, the unit, the reward, the mechanic, or the traffic. Random choice of the groups does not repair this. | Not met |
| **The boundary sorts, and a buy can fail** (F-4, N-4) | `membership_decided_by`, `sorted_before_buy`, `buy_can_fail` | All are true: a party other than the seller, or a stated rule, decides membership; it sorts before the buy; a buy can fail. | One is not true | Not met |

- **Stating a route is not passing it.** A form that states an event which a host counts states the currency route (F-2), and the route fails at F-3.
- If the form states both routes, one route that passes is sufficient at F-3.
- If a condition is not met because a fact is not stated, name the fact under what to confirm.

## Units

| Term | Field | Yes | No | Not stated |
|---|---|---|---|---|
| **A standard creative in a slot** (M-01), and not a brand's presence inside play (M-27) | `slot`, `format`, `description` | The swap test: another buyer's creative can take the same place, with no change to the game. Examples: a banner, a sign, a billboard, a video spot. | It cannot. Examples: a branded world, a product that a character uses, a skin, a quest, a branded object. | Use a stated format: display, video, audio, portal, and playable (U-01 to U-05) are standard creatives. If there is none, use the thing that the description names. If it names neither, ask. With no answer, the unit is unplaced. |
| **The creator performs the brand's message** (SR-performs-message) | `format`, `description` | A person in the content says, shows, or uses the product for the brand. A stated format of creator work (U-06) is sufficient. | A graphic or a link, with no act by the person | Ask. With no answer, unplaced. |
| **Branded content** (M-15), and not a presence (M-27) | `where`, `description` | An article, a video, or a page of a publisher | Content inside the game | Ask. With no answer, unplaced. |
| **A brand's objective inside play** (M-28), and not a reward on a moment that the game already has | `description` | The brand sets or changes a goal inside play: a challenge, a quest, or an achievement built for the brand. Any party can set or score it. The unit goes in `no_native_line` (M-28). | The description does not say that the brand sets or changes a goal. The buyer adds its reward to a moment in play. Place the reward by N-11: a code or a sample is a promotion (M-16). Its line then follows its price basis (SR-price-basis). | Not used. Without a statement for yes, the answer is no. Do not ask. |
| **Sponsorship of a property, and not an event for the buyer** (M-09, M-17) | `description` | The buyer buys rights to a property: a thing that another party owns and that exists without this buyer (see the note below). The line is Sponsorship. Cite M-09. | No property is named. The seller makes or holds an event for this buyer: a tournament built around the brand, a launch event, in-store events, a play space. The line is Experiential. Cite M-17. | Experiential. Cite M-17. Do not ask. |
| **An interstitial** (M-01) | `format` | Display, if the form states no format | Video, if the form states a video format (M-03) | Display |
| **The buyer's own social posts** (M-12, M-23) | `payment` | `given_as_payment`: the line is Social. Cite M-23. | Another payment: the line is Social. Cite M-12. | Social. Cite M-12. |
| **A unit that this buyer buys** (S-6.1, S-6.7, N-12) | `payer`, `status` | The payer is `buyer`, and the status is `offered_now`. Place the unit, or mark it unplaced if no row fits. | Another payer, `no payer`, or the status `past_buy`: the unit goes in `not_bought` (S-6.7). Money paid to the buyer goes in `outside_the_test` (S-6.2). | A status "not stated" counts as `offered_now`. A payer "not stated" counts as `buyer`, and the payer goes under what to confirm. So a payer "not stated" never puts a unit in `not_bought`. |
| **A venue label or an audience label** (F-1) | `label` | The label names where the ad is, or who sees it. Example: "gaming". | It names a format, a method, or an event. Example: "branded content". | Not possible: the field is required |

- **A property** is a thing that another party owns, and that exists or takes place without this buyer. Examples: a team, a league, a tournament, a season, a venue, a festival, a show, a series. The list is not complete: any such thing can be a property. A property can have other sponsors. **Sponsorship rights put the buyer's name on the property:** its name, its logo, or its presence on the property, or the right to be named as its partner. If the seller makes a thing only for this buyer, it is not a property of another party.
- **This term chooses only between M-09 and M-17.** Apply the other rows and terms first. The right to use the property's own marks or content in the buyer's products is Licensing (M-20), and in the buyer's ads is Production (M-21). The buyer's marks inside play are M-22 or M-27. Broadcast spots and screens at an event have their own lines (M-13, M-14). Creator work is decided by SR-performs-message, and a slot by the swap test (M-01). A property can hold units of each kind. Place each unit by its own row.
- **A payer or a status that is "not stated" can change the section** of a unit. So a fact question can ask for it (I-13). With no answer, the "Not stated" column applies. A description that names another party, such as "the campaigns of the other publishers", does not state a payer.
- **A tournament or an event is not an objective inside play.** A challenge, a quest, or an achievement goal inside play is an objective (M-28). A tournament or an event that the buyer has made or sponsors is not.

## Prices and counts

| Term | Field | Yes | No | Not stated |
|---|---|---|---|---|
| **The format's own price basis** (SR-price-basis, N-9) | `price_basis`, `also_sold_by` | The mapping row names it. Or `also_sold_by` names another seller of the same format on the same price basis. | Neither is true. A measure of time or attention is never the format's own (N-9). | Use the row only |
| **An outcome on the buyer's side** (N-5) | `price_basis` | An event in the buyer's own product or business: an install of its app, a lead, a purchase, an appointment. | An event in a place that a host runs: a view, a click, a minute, a visit, an engagement with a post. | No |
| **A party that is none of the hosts** (N-10) | `counter`, `verifier`, `hosts` | The form does not list the party under `hosts`. The buyer can be such a party. A party that is paid only to count is not a host. | The form lists it under `hosts`. | Not known. The condition is not met. |
| **A different event, and not an adapted one** (N-8) | `event` | The event changes or drops a threshold of the line's price basis, such as the pixel share or the time. | It keeps each threshold and adds a condition for the venue, such as an angle or a screen size. | Different, if the event states no threshold |

**A price basis that the user supplies.** `also_sold_by` is a claim of the form. If the line depends on it, place the unit in the format's line, add a judgment call, and list the claim under what to confirm. It does not apply to performance.

## The fields of the answer

| Field | What it reports |
|---|---|
| `items`, `no_native_line`, `outside_the_test`, `not_bought` | Where the unit goes. A unit is in one list only. A brand's presence or objective inside play goes in `no_native_line`, also if a route is stated. |
| `line` | The one line of the unit. If the facts do not decide one line, the unit is unplaced. |
| `route` | The route that the form **states**: `currency` (an event), `record` (a comparison), `both`, or `neither`. It does not report if the route passes. In a proposed line, the event and the comparison of the proposal decide it. |
| `comparison_meets_four_requirements` | `true` only if R-1 to R-4 are all met. If there is no comparison, or if a condition is not stated, `false`. |
| `result` | The result of the proposal as a whole. |
| `failed_step` | The first step that fails. If both stated routes fail, F-3. |
