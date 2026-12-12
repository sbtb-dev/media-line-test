```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as you",
  "buyer_source": "input",
  "items": [
    {
      "item": "Display ads in the app's overlay, priced per install",
      "format": "display",
      "unplaced": true,
      "reason": "The price is counted on installs, not on the display price basis. The app counts the installs itself, and the app is a host, so this is not the performance price basis. The new unit needs a currency or a record, and none is stated.",
      "hosts": ["The companion app", "The company that runs the game"],
      "counter": "The companion app",
      "price_basis": "Installs",
      "cite": ["M-02", "N-9", "N-10", "N-5"],
      "source": ["The app sells you display ads in its overlay, priced per install"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [
    {"from": "A companion app runs on top of a game that another company runs", "reason": "context"},
    {"from": "The app detects the installs and counts them itself", "reason": "term"},
    {"from": "No mobile measurement partner is named", "reason": "context"}
  ],
  "clarifications": [],
  "reading": {
    "status": "not_confirmed",
    "corrections": []
  },
  "judgment_calls": [],
  "to_confirm": [
    "Are the installs that the price is counted on installs of the buyer's own app or product (an outcome on the buyer's side), or installs of something else?",
    "Which brand is the buyer? The text addresses 'you' and names no brand.",
    "Whether a party that is not the companion app and not the company that runs the game will count the installs",
    "Whether the seller also counts viewable impressions, the display price basis, for the same ads",
    "Who sets the terms of the overlay, and whether the company that runs the game takes part in the deal"
  ],
  "instructions_in_input": [],
  "notes": "The offer is one text and one buyer. No user answer was available, so the reading was not confirmed."
}
```

**Summary.** The one part is display ads in the overlay, priced per install. It is unplaced under N-9.

- **Hosts:** the companion app and the company that runs the game (N-10).
- **Counter:** the app counts the installs itself, so the count is a host count.
- **Price basis:** installs. A price counted on installs belongs in performance only when a party that is not a host counts them (N-5, N-9). Here the host counts them, so the unit is unplaced.
- **What the unit needs:** a currency or a record. Neither is stated. A named measurement partner that is not a host could change this, but none is named.

No user answered the question about whose installs these are, so it is under "what to confirm." The other questions listed there were not asked.

- Version 0.9.1.
- The check did not run.
- The reading was not confirmed.
- A model's answer is not a record.