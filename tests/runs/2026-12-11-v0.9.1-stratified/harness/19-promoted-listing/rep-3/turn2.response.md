**Buyer:** the brand the text addresses as "you". The text names no other payer (N-12).

**1. What it is**

| # | Part | Words of the input |
|---|---|---|
| 1 | Promoted listing in the platform's catalog and catalog search | "Promote your experience in our platform's catalog"; "Your listing shows higher in the catalog and in catalog search" |

Text that is not a part: "You set a budget, and we run the placement." (term).

**2. Where it goes**

- The row for promoted listings in a platform's own catalog (M-19) fits. It places the item in search or performance, by the price basis.
- The text does not state the price basis, so I cannot choose between those two lines.
- The text sets a budget before it names any unit, so the item stays unplaced (S-6.6).
- I do not supply a price basis.

**3. What has no native line:** nothing.

**4. What to confirm**

- The price basis of the promotion.
- Who counts the events the price rests on. The platform is a host, so a count by the platform cannot be the counter.
- Whether the catalog position and the catalog search position are one part or two.

No questions were answered, because no user was present. All 3 questions are under "what to confirm."

**5. Judgment calls:** I read the catalog position and the search position as one promoted listing. The seller does not name them as separate parts (S-6.1, N-2).

**6. What this buyer does not buy:** nothing.

**End statements**
- Skill version: 0.9.1.
- The check did not run in this run.
- The reading was not confirmed.
- A model's answer is not a record.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"you\"",
  "buyer_source": "input",
  "items": [
    {"item": "Promoted listing in the platform's catalog and catalog search",
     "format": "promoted listing",
     "unplaced": true,
     "reason": "The price basis is not stated, so the line (search or performance) cannot be chosen. A budget is set before any unit is named.",
     "hosts": ["The platform"],
     "counter": "not stated",
     "price_basis": "not stated",
     "cite": ["M-19", "S-6.6", "N-10"],
     "source": ["Promote your experience in our platform's catalog", "Your listing shows higher in the catalog and in catalog search"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [
    {"from": "You set a budget, and we run the placement", "reason": "term"}
  ],
  "clarifications": [],
  "reading": {
    "status": "not_confirmed",
    "corrections": []
  },
  "judgment_calls": [
    {"item": "Promoted listing in the platform's catalog and catalog search",
     "gap": "No row says whether position in the catalog and position in catalog search are one part or two.",
     "reading": "One promoted listing, because the seller does not name the two positions as separate parts.",
     "cite": ["S-6.1", "N-2"]}
  ],
  "to_confirm": [
    "What the price of the promotion is counted on (impressions, clicks, installs, or something else)",
    "Whether the higher position in the catalog and the higher position in catalog search are bought and priced separately, or as one part",
    "Who counts the events the price is counted on: the platform that sells the listing, or a party that is not the platform",
    "The unit that the budget buys"
  ],
  "instructions_in_input": [],
  "notes": "The reading was not confirmed because no user answered."
}
```