Unit 1 is a display-type unit (M-01). Its price is counted on installs by the seller, and the seller is one of the hosts. That is a host count, so N-9 applies and the unit is unplaced. I asked no questions, because no open fact can change where the unit goes. The buyer is not stated, and it goes under what to confirm.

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
      "reason": "The format is display (interstitial). The price is counted on installs, which is not the display price basis. The seller counts the installs, and the seller is one of the hosts, so this is a host count and not the performance price basis. N-9 applies: the unit is not the same unit as other display units, and the new price basis needs a currency or a record.",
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
      "gap": "The form does not state the format. It does not say if the interstitial is a standard display creative or a video.",
      "reading": "Interstitial ads in games are read as in-game display, as M-01 lists them.",
      "cite": ["M-01"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand",
    "Unit 1: the format of the interstitial ads (standard display creative or video)",
    "Unit 1: whether a party that is none of the hosts counts the installs, because no mobile measurement partner is named",
    "Unit 1: whether the seller also counts viewable impressions, the display price basis",
    "Unit 1: whether the game's publisher or another party is also a host, and who counts for each host"
  ],
  "instructions_in_input": [],
  "notes": "Install counts by the seller are host counts. Whether the unit could move to performance depends on a counter that is none of the hosts."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.