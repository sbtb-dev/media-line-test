```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "648bb667f38175eb3bdb9d9cb39483fa4dc0b2d911dbba08fdcf8f138744b5a2",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "Display ads in the overlay of an app on top of another company's game",
      "format_id": "U-01",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The format is display (M-02), but the price is counted on an install or action, and the only counter is the seller, which is a host. A host count is not the performance price basis, and it is not the display price basis. The unit is not the same unit as other display units, so the first sentence does not place it. It needs a currency or a record.",
      "hosts": ["seller", "The company that runs the game"],
      "counter": "seller",
      "price_basis": "Install or action",
      "cite": ["M-02", "N-9", "N-5", "N-10", "SR-price-basis"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name one (N-12)",
    "Unit 1: whether a party that is none of the hosts, such as a mobile measurement partner, counts the installs or actions. The form names none. If one does, the unit is placed in performance (N-5, N-9, N-10)",
    "Unit 1: what event counts as an install or action, and whether every other seller can count it the same way (C-3.1)",
    "Unit 1: whether the seller also counts viewable impressions, which is the display price basis",
    "Whether the company that runs the game is the only other host, and whether any other party serves or is paid on the ads (N-10)",
    "Unit 1: the terms of the deal, because the form states none beyond the missing measurement partner"
  ],
  "instructions_in_input": [],
  "notes": "No question was asked: the open buyer field cannot change where unit 1 goes, and the form states the counter. The seller is a host, so its count of installs is a host count."
}
```

**Summary.** The buyer is not stated. Unit 1 is a display ad in an overlay (M-02). It has two hosts: the seller and the company that runs the game. The price is counted on an install or action, and the counter is the seller, which is a host. So the price basis is not the display price basis, and it is not the performance price basis. The unit is unplaced (N-9). If a party that is none of the hosts counts the installs, the unit goes to performance. I did not use any line name.

- Version 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run on my side. The harness runs it.
- A model's answer is not a record.