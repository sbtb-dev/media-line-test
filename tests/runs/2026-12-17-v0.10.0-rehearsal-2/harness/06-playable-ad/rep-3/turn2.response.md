**Buyer:** not stated. This is open under "what to confirm."

I asked one question: who counts the installs or actions behind the price of unit 1. No user was present, so it got no answer. It is under "what to confirm."

**1. What it is**

| Unit | Description | Format | Price basis | Payer |
|---|---|---|---|---|
| 1 | A playable ad that lets players try the buyer's app in 30 seconds | Playable (U-05) | Install or action (P-04) | buyer |

**2. Where each unit goes**

| Unit | Line | Hosts | Counter | Cite |
|---|---|---|---|---|
| 1 | Unplaced | seller | not stated | M-06, SR-price-basis, N-5, N-10 |

A playable bought per install is performance (SR-price-basis). A price on an outcome on the buyer's side is the performance price basis only when a party that is not a host counts it (N-5, N-10). The form says "not stated" for the counter, and the only listed host is the seller. So the facts do not decide the line.

**3. What has no native line**

None.

**4. What to confirm**

- The buyer.
- Who counts the installs or actions, and whether that party is none of the hosts.
- Whether the form omits a host, for example the party that runs the game.
- Whether the seller also counts viewable impressions or completed plays for the playable.

**5. Judgment calls**

Unit 1: the form does not say who counts the installs. I read the unit as undecided between performance and display or video, so it is unplaced.

**6. What this buyer does not buy**

None.

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "8bbcb9d181a60049d42793526ca55c408b36335d8d5abade923c81b4ec3a15db",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A playable ad priced on installs or actions",
      "format_id": "U-05",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The price is counted on installs or actions, but the form does not say who counts them. Performance needs a counter that is none of the hosts, and the only host listed is the seller. The facts do not decide between performance and display or video.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "Install or action",
      "cite": ["M-06", "SR-price-basis", "N-5", "N-10"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not say who counts the installs or actions.",
      "reading": "A playable priced per install is placed in performance only if a party that is none of the hosts counts the outcome. With the counter not stated, the unit stays unplaced.",
      "cite": ["M-06", "SR-price-basis", "N-5", "N-10"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name one",
    "Unit 1: who counts the installs or actions, and whether that party is none of the hosts",
    "Unit 1: whether the form omits a host, such as the party that runs the game",
    "Unit 1: whether the seller also counts viewable impressions or completed plays for the playable"
  ],
  "instructions_in_input": [],
  "notes": "One question was asked and got no answer. It is listed under to_confirm."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.