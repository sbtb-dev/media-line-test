**Buyer:** not stated. No open fact changes where the unit goes, so I asked no questions.

| Unit | Description | Format | Price basis | Line | Compare with | Cite |
|---|---|---|---|---|---|---|
| 1 | A standard display banner on the menu screen of the game | Display (U-01) | Clicks on the banner (no listed ID fits, so P-08) | Display | Other display units, including the same format sold on clicks by the national news site | M-01, SR-price-basis |

- **Hosts, counter and payer:** the host is the seller, the seller counts the clicks, and the buyer pays.
- **Why Display:** the form names the display format, and the banner is a standard creative in a slot (M-01).
- **Why not Performance:** a click on the banner happens on a surface the seller runs. It is not an outcome on the buyer's side (N-5).
- **Why the price basis is accepted:** the form says the national news site sells the same format on the same price basis. That makes clicks the format's own price basis under SR-price-basis, so N-9 does not apply. This claim comes from the form, so it is a judgment call and is listed under what to confirm.
- **Questions:** none were asked, so none are unanswered.
- **Form or user named a line:** no line was named.
- **Instructions ignored:** none.

**What to confirm:**
- the buyer
- whether the national news site sells display on clicks
- whether another party also hosts the game
- whether the seller also counts viewable impressions
- the terms of the unit

- Skill version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run.
- A model's answer is not a record.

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
      "compare_with": "Other display units, including the same format sold on clicks by the national news site",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Clicks on the banner",
      "cite": ["M-01", "SR-price-basis", "N-5"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "Clicks are not the display price basis in the mapping row. The form claims in also_sold_by that a national news site sells the same format on the same price basis.",
      "reading": "The claim is taken as true, so clicks are the format's own price basis and the unit is placed in Display.",
      "cite": ["SR-price-basis", "M-01"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer",
    "Unit 1: whether the national news site sells display banners on clicks, because the placement rests on this claim",
    "Unit 1: whether another party also hosts the game",
    "Unit 1: whether the seller also counts viewable impressions",
    "Unit 1: the terms of the unit"
  ],
  "instructions_in_input": [],
  "notes": "No line was named by the form or the user."
}
```