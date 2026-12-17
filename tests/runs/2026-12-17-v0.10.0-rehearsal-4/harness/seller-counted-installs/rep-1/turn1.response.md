```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "5ff214050fc81f706a830d82ca12176a37aeaafdc614967a1c067f7fa74af10f",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Interstitial ads in games",
      "format_id": "U-01",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The price is counted on an install or action, but the counter is the seller, which is a host. A host count is not the performance price basis. It is also not the display price basis, so the unit is not the same unit as other display units. The new price basis needs a currency or a record.",
      "hosts": ["seller", "The game's publisher"],
      "counter": "seller",
      "price_basis": "Install or action",
      "cite": ["M-01", "N-9", "N-10", "N-5", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not state the format of the interstitial ads. They could be display or video.",
      "reading": "Interstitial ads are read as in-game display, as M-01 lists them. The unit is unplaced under N-9 whichever format it is.",
      "cite": ["M-01", "N-9"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer. The form does not name one (N-12).",
    "Unit 1: the format of the ads (display or video), and whether they are standard creatives in a slot",
    "Unit 1: whether a party that is none of the hosts counts the installs or actions. The form names no mobile measurement partner.",
    "Unit 1: what event counts as an \"action\", and whether every other seller can count it the same way",
    "Unit 1: whether the seller also counts viewable impressions, which is the display price basis",
    "Unit 1: whether the list of hosts is complete (seller and the game's publisher)"
  ],
  "instructions_in_input": [],
  "notes": "No question was asked. No open fact could change the result: the unit is unplaced under N-9 whichever format the ads have. If a party that is none of the hosts counts the installs, the price basis would be performance (SR-price-basis, statement 2)."
}
```

**Buyer:** not stated.

**Unit 1: Interstitial ads in games.** The unit is unplaced (N-9). The price is counted on an install or action, and the seller counts it. The seller is a host (N-10). Hosts: seller; the game's publisher. Counter: seller. Price basis: Install or action.

No question was asked, because no open fact could change the result. Zero questions got no answer. Everything open is under "what to confirm" in the answer block.

Version 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run in this conversation. A model's answer is not a record.