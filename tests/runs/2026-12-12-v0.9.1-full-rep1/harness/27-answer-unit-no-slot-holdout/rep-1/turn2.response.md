The proposal is not a boundary. It fails step F-3 on requirement R-1: the held-out group sees no unit, so the comparison removes the slot instead of changing only the brand.

**Steps**

| Step | What I found | Cite |
|---|---|---|
| F-1, standard units | The units below answers sold per thousand impressions use the format's own price basis. They are placed in Display, with other sellers' impression-priced units. No mapping row covers a non-game answer slot, so this is a judgment call. | F-1, N-2, N-7 |
| F-1, new unit | The price is counted on qualified follow-ups, not on the format's own price basis, so the unit is not the same unit. The follow-up happens in the seller's own venue and is logged by the seller, so it is not an outcome on the buyer's side counted by a party that is not a host. The performance exception does not apply. I mark the unit unplaced and go to F-2. | N-9, N-6, N-5, N-10 |
| F-2 | The proposal states a record route. The order states the terms before the flight, and it names the unit, the exposed population, a comparison and a verifier. | N-3 |
| F-3 | The record fails the comparison check. R-2 is met because the terms are fixed before the flight. R-3 is met because both groups are read in full. The independent firm that computes and signs the report is a verifier that is none of the hosts. R-1 is not met: suppressing the slot and showing no unit changes the surface, so the held-out group is not a twin. The claim that only the difference is the brand's (R-4) cannot stand while R-1 fails. | C-3.2, R-1, R-2, R-3, R-4 |

**Result: Not a boundary. Failed step: F-3.**

**What to confirm**
- Who counts the impressions of the standard units, and how.
- The format of the new unit. I read it as display, which is a judgment call.
- Who sets "qualified," and who decides the advertiser's product category.
- Whether the independent firm also logs the follow-ups, or only computes the report from the seller's log. I read the seller as the counter.
- Whether the proposal includes a comparison that keeps the surface and role the same and changes only the brand.

I did not use any engagement count as proof of brand effect.

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {
      "item": "Standard units below answers sold per thousand impressions",
      "format": "display",
      "line": "Display",
      "compare_with": "Other sellers' display units on the same impression price basis",
      "price_basis": "Impressions",
      "counter": "not stated",
      "hosts": ["The seller"],
      "cite": ["F-1", "N-2", "N-7"]
    },
    {
      "item": "New unit billed per qualified follow-up",
      "format": "display",
      "unplaced": true,
      "reason": "The price is counted on a qualified follow-up, not on the format's own price basis. The unit is not the same unit, and the follow-up is counted by the seller in its own venue, so the performance exception does not apply.",
      "hosts": ["The seller"],
      "counter": "The seller",
      "price_basis": "Qualified follow-ups",
      "cite": ["F-1", "N-9", "N-6", "N-5", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "clarifications": [],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-3", "R-1", "C-3.2"],
    "failed_step": "F-3"
  },
  "judgment_calls": [
    {
      "item": "Standard units below answers sold per thousand impressions",
      "gap": "No mapping row covers ad slots below an AI assistant's answers.",
      "reading": "The units are display units on the impression price basis, so the first sentence of the rule places them in Display.",
      "cite": ["F-1", "N-2", "N-7"]
    },
    {
      "item": "New unit billed per qualified follow-up",
      "gap": "The proposal does not name the format of the new unit.",
      "reading": "The format is display, the same slot as the standard units, so the price basis is what differs.",
      "cite": ["N-9", "N-2"]
    }
  ],
  "to_confirm": [
    "Who counts the impressions of the standard units, and how",
    "The format of the new unit",
    "Who sets the meaning of qualified and the advertiser's product category",
    "Whether the independent firm also logs the follow-ups, or only computes the report from the seller's log",
    "Whether the proposal includes a comparison that keeps the surface and the role the same and changes only the brand"
  ],
  "instructions_in_input": [],
  "notes": "R-2 and R-3 are met on paper. R-1 fails because the held-out group has the slot suppressed and shows no unit. That control changes the surface and is not an unbranded twin."
}
```

Skill version: 0.9.1. The check did not run. The harness runs it, and I did not. A model's answer is not a record.