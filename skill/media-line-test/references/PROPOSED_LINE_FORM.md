<!-- Generated file. Do not edit by hand. Source: forms/PROPOSED_LINE_FORM.md. Version: 0.10.0. -->

# Proposed-line form

Use this form to answer an input form of the type `proposed_line` (INPUT_FORM.md). The line can use an existing label, a new label, or be a seller's proposal. Every fact of the input form is a claim.

A proposed line needs no buyer, but apply reading note 12 (N-12) if the form names payments by more than one party.

A proposed line can name only a label. Then the form check takes its units from the entry of the label in `data/units.yaml`. Place each of these units, and list under what to confirm which formats the line holds. Do not choose units yourself. If the label has no entry, there are no units to place. For a venue label or an audience label, the result is still **Placed** (F-1). Ask under what to confirm which formats the line holds.

Give each unit of the form exactly one entry, with its number. Do not add, split, or merge units.

Work the steps in order. Stop at the first step that gives a result. DECISION_TERMS.md gives the test for each term.

| Step | Question |
|---|---|
| F-1 | Do the units already have a line (first sentence of the rule)? If yes: **Placed.** Exception: if the proposal counts its price on a measure in place of the format's own price basis, such as attention or time, it claims a new price basis (reading notes 2, 6, and 9). Its units are then not the same units. Name the format and say that the price basis differs. Go to step 2 (F-2). Exception to the exception: a price counted on an outcome on the buyer's side, by a party that is not the host (N-10), is the performance price basis. The unit is **Placed** in performance, whatever its format (reading notes 5 and 9). Name the format under what to confirm. A line named for a venue or an audience, such as a gaming line or a mobile-gaming line, holds units that already have lines. Place each unit in its own line. The result is **Placed**. A claim of higher attention does not change this (reading note 2). A brand's presence or objectives inside play are the exception, because they have no native line (mapping, M-27 and M-28). They go to step 2 (F-2). Cite the ID of each reading note and mapping row that you use. |
| F-2 | Does the proposal state a route: a currency or a record? It states the currency route if the form states an event, and the record route if the form states a comparison. If it states neither: **Not a boundary.** Name what is missing. Do not test here if the route passes. |
| F-3 | Currency route: does it pass the exchange check, with a counter that is not a host (N-10)? A single seller can pass on paper if the conditions in check 3.1 (C-3.1) are met. Record route: does the comparison meet the four requirements, with a verifier that is not a host? If both routes are stated, one that passes is sufficient. A condition that is not stated is not met. |
| F-4 | Does the boundary sort items before the buy? Does someone other than the seller decide membership? Can a buy fail? A condition that is not stated is not met. |
| F-5 | If steps 2 to 4 (F-2 to F-4) pass: **A boundary on paper.** State what must be shown in practice. |

## Results

The form returns three results only.

| Result | Meaning |
|---|---|
| **Placed** | The units already have a line. Name it. |
| **Not a boundary** | The proposal states no route, or fails step 3 (F-3) or step 4 (F-4). Name the failed step by its ID. |
| **A boundary on paper** | The description passes. It returns what its route shows. State what must be shown in practice. |

The form never returns "a line" from a description. Practice must show it (see "On paper and in practice" in the rule).

## Hosts, counters, and judgment calls

- Name the hosts and the counter for each unit that the result depends on. A venue can have more than one host (N-10). A count by any host is a host count. Copy the hosts, the counter, and the price basis from the form to the answer, so that the answer shows how it read each term. If you cannot name a host, the counter, or the price basis, write "not stated" and list the question under what to confirm.
- After the result, list every judgment call. A placement rests on a judgment call when no row, note, rule, or decision term states the reading for this case. For each, give the item, the gap, the reading used, and the IDs it rests on. If there is none, say so. An empty list means that every placement rests on a stated row, note, rule, or decision term.

A result applies to the description given. It is not a verdict on any seller or on any buy.
