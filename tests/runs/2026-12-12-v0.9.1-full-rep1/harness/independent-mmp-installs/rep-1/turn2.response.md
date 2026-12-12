No user answered, so I used my reading and did not confirm it. The three questions are listed under "what to confirm."

**Buyer:** not stated. The text names no brand, so the buyer is assumed and must be confirmed.

**1. What it is**

| Part | Words of the input |
|---|---|
| Interstitials sold by the network, priced per install | "The same network sells the same interstitials priced per install" |

Text that is not a part: "A named mobile measurement partner, which the network does not own and which is not paid on the buy, counts the installs" (term). I used it to name the counter of the installs.

**2. Where it goes**

| Part | Line | Compare with | Cite |
|---|---|---|---|
| Interstitials priced per install | Performance | Other units priced on installs | M-18, N-5, N-9, N-10 |

- **Hosts:** the network. Any party that runs the apps is also a host, but the text does not name it.
- **Counter:** the named mobile measurement partner.
- **Price basis:** installs.
- **Format:** interstitial. A price counted on an outcome on the buyer's side, by a party that is not a host, is the performance price basis, whatever the format (N-9).

**3. What has no native line:** nothing.

**4. What to confirm:** see `to_confirm` in the answer below. Three questions got no answer.

**5. Judgment calls:** M-18 names install offers, not interstitials priced per install. I placed this item in performance by the exception in N-9 and by N-5. The result depends on the text's claim that the partner is not owned by the network and is not paid on the buy.

**6. What this buyer does not buy:** none.

Version 0.9.1. The check did not run. The reading was not confirmed. A model's answer is not a record.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "not stated",
  "buyer_source": "assumed",
  "items": [
    {"item": "Interstitials priced per install", "format": "interstitial",
     "line": "Performance", "compare_with": "Other units priced on installs",
     "hosts": ["The network"], "counter": "A named mobile measurement partner",
     "price_basis": "Installs", "cite": ["M-18", "N-5", "N-9", "N-10"],
     "source": ["The same network sells the same interstitials priced per install"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [
    {"from": "A named mobile measurement partner, which the network does not own and which is not paid on the buy, counts the installs", "reason": "term"}
  ],
  "clarifications": [],
  "reading": {
    "status": "not_confirmed",
    "corrections": []
  },
  "judgment_calls": [
    {"item": "Interstitials priced per install",
     "gap": "No row places an interstitial whose price is counted on installs. M-18 names install offers, offerwalls, and shoppable links.",
     "reading": "The price is counted on an outcome on the buyer's side by a party that is not a host, so the item is placed in performance whatever its format. The partner is read as not a host because the text says the network does not own it and does not pay it on the buy. Other hosts are not stated.",
     "cite": ["M-18", "N-5", "N-9", "N-10"]}
  ],
  "to_confirm": [
    "The buyer. The text names no brand.",
    "Whether \"the same network\" and \"the same interstitials\" refer to another text that should get its own answer.",
    "Who runs the apps or games where the interstitials appear, and whether any such party is paid by or owns the measurement partner.",
    "Whether the measurement partner is paid by any party on the buy.",
    "The name of the measurement partner and the definition of an install.",
    "Whether any other seller counts the same install event the same way.",
    "The unit, the terms, and the currency of the interstitials."
  ],
  "instructions_in_input": [],
  "notes": "Skill version 0.9.1. The reading was not confirmed. A model's answer is not a record."
}
```