**Buyer:** not stated. The form names no brand. The unit's payer is "buyer", so I placed the unit.

I asked no questions. The open facts are the buyer's name and the seller's name, and neither can change where the unit goes. Both are under "what to confirm".

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A promoted listing that shows the buyer's experience higher in the platform's catalog and in catalog search | Promoted listing (U-13) | Clicks on the listing |

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Search | Promoted listings in app stores and marketplaces, on the same price basis | M-19, N-5 |

- Hosts: seller. Counter: seller. Payer: buyer.
- M-19 gives a choice between search and performance, decided by the price basis.
- A click on the listing is counted by the seller, which is the host. It is not an outcome on the buyer's side counted by a party that is not the host (N-5). So the unit is not placed in performance.
- The form and the user named no line, so there was nothing to ignore.

**3. What has no native line**

None. Route stated: not applicable.

**4. What to confirm**

- The buyer's name, and the seller's name.
- Whether a party that is not the host counts the clicks.
- Whether the seller also counts impressions or installs for this unit.
- Whether the platform's experiences are run by a party other than the seller. If so, that party is another host. I did not add one.
- The terms of the unit: length, floor, and guarantee.

**5. Judgment calls**

- Unit 1: no row or note says whether a price counted on clicks on a listing is a search price basis or a performance price basis. I read clicks counted by the seller as a media-engagement count, not an outcome counted by a party that is not the host. So I placed the unit in Search. This rests on M-19 and N-5.

**6. What this buyer does not buy**

None.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "1f9648fc07559198711e85a82e0f2a1d7e8c801ad5d880d1c3b1d250ee16788e",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Promoted listing in the platform's catalog and catalog search",
      "format_id": "U-13",
      "price_basis_id": "P-08",
      "line": "Search",
      "compare_with": "Promoted listings in app stores and marketplaces, on the same price basis",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the listing",
      "cite": ["M-19", "N-5"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "No row or note says whether a price counted on clicks on a listing is a search price basis or a performance price basis.",
      "reading": "Clicks counted by the seller, who is the host, are a media-engagement count and not an outcome counted by a party that is not the host. The unit is placed in Search and not in Performance.",
      "cite": ["M-19", "N-5"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer's name, and the seller's name",
    "Unit 1: whether a party that is not the host counts the clicks",
    "Unit 1: whether the seller also counts impressions or installs",
    "Unit 1: whether a party other than the seller runs the platform's experiences, which would be another host",
    "Unit 1: the terms, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "No question was asked, because no open fact can change where the unit goes."
}
```

Skill version: 0.10.0.
The form check passed.
This answer rests on the form as submitted.
The user prepared the form.
The answer check did not run in this conversation. The harness runs it.
A model's answer is not a record.