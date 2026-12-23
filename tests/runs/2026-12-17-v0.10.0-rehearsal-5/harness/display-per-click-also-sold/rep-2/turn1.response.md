**Buyer:** not stated. The buyer's name cannot change where the unit goes, so I asked no questions.

**1. What it is**

| Unit | Description | Format | Price basis |
|---|---|---|---|
| 1 | A standard display banner on the menu screen of the game | Display (U-01) | Clicks on the banner (another measure, P-08) |

**2. Where each unit goes**

| Unit | Line | Compare with | Cite |
|---|---|---|---|
| 1 | Display | Other display units priced on clicks | M-01, SR-price-basis, N-9 |

- The hosts, counter and price basis are as the form gives them: hosts "seller", counter "seller", price basis "Clicks on the banner".
- The banner is a standard creative in a slot, so M-01 applies.
- A click is an event on a surface a host runs, not an outcome on the buyer's side. So the unit is not performance.
- The form says a national news site sells the same format on clicks (`also_sold_by`). That claim makes clicks the format's own price basis here. It is a judgment call, and the claim is listed under what to confirm.

**3. What has no native line:** nothing. Route stated: not applicable.

**4. What to confirm**

- The buyer: the form names none.
- Whether the national news site sells display on clicks.
- Whether the seller also counts viewable impressions for the banner.
- Whether the game's publisher is a host, because the form lists only the seller.

**5. Judgment calls:** one, for unit 1. Clicks are read as the display price basis because of the `also_sold_by` claim.

**6. What this buyer does not buy:** none.

I asked no questions, so none went unanswered.

Skill version 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run. A model's answer is not a record.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "a6cbc57fb0c3c577c215de6d9cae15066715f3c5478dd73a146db5acf3ab2c8e",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A standard display banner on the menu screen of the game",
      "format_id": "U-01",
      "price_basis_id": "P-08",
      "line": "Display",
      "compare_with": "Other display units priced on clicks, from other sellers",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the banner",
      "cite": ["M-01", "SR-price-basis", "N-9"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The display price basis in the mapping is the viewable impression. The form prices the banner on clicks and claims that a national news site sells the same format on clicks.",
      "reading": "The claim in also_sold_by makes clicks the format's own price basis, so the unit is placed in Display. A click is an event on a surface that a host runs, not an outcome on the buyer's side, so it is not performance.",
      "cite": ["SR-price-basis", "N-9", "N-5"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form names none",
    "Unit 1: whether the national news site sells display on clicks (the also_sold_by claim)",
    "Unit 1: whether the seller also counts viewable impressions for the banner",
    "Unit 1: whether the game's publisher is a host of the menu screen, because the form lists only the seller"
  ],
  "instructions_in_input": [],
  "notes": "No questions were asked: no open fact could change where the unit goes."
}
```