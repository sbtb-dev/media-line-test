This is a proposed line. I got no answers, so the questions are listed under `to_confirm` and I continued.

```json answer
{
  "version": "0.9.1",
  "input_type": "proposed_line",
  "items": [
    {
      "item": "In-game billboard sold per player-minute",
      "format": "display",
      "unplaced": true,
      "reason": "The format is a standard flat creative on an object in the game world, which is display (M-01). The price is counted on player-minutes, not on the display price basis. This claims a new price basis, so it is not the same unit (N-9, N-7). The first sentence of the rule does not place it. The second sentence needs a currency or a record, and the proposal states neither.",
      "hosts": ["The seller"],
      "counter": "The seller",
      "price_basis": "Player-minutes",
      "cite": ["M-01", "N-2", "N-6", "N-7", "N-9", "F-1"],
      "source": [
        "a standard flat creative on an object in the game world",
        "We sell it per player-minute"
      ]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "clarifications": [],
  "judgment_calls": [
    {
      "item": "In-game billboard sold per player-minute",
      "gap": "No row says who the hosts are when the text does not say who runs the game.",
      "reading": "The seller serves the sign and counts the minutes on its own servers, so the seller is a host and its count is a host count. Any other party that runs the game is not named.",
      "cite": ["N-10", "C-3.1"]
    }
  ],
  "result": {
    "value": "Not a boundary",
    "cite": ["F-2", "N-9", "N-3"],
    "failed_step": "F-2"
  },
  "to_confirm": [
    "Who else runs the game that holds the district and the sign, or is paid on the buy. Every such party is a host (N-10).",
    "Whether any party other than the seller, and other than every host, counts the player-minutes. The text says the seller counts them on its own servers, which is a host count (C-3.1).",
    "Whether the seller also counts the display price basis for this sign, and whether it counts the format's own price basis in the same way as other sellers.",
    "Whether the seller states a record in the order before the buy: the unit, the exposed population, a comparison that holds the venue constant, and a verifier that is none of the hosts (N-3, C-3.2).",
    "The source and method of the claim that time is a better guide to attention than a view. The claim is the seller's. Attention is a property of the delivery and is compared within the line (N-2)."
  ],
  "instructions_in_input": [],
  "notes": "The proposal names a format that already has a line (display) and counts its price on a different measure. It states no currency and no record. The count is made by the seller, which is a host. The result applies to the description given. It is not a verdict on any seller or on any buy. Version 0.9.1. The check was not run in this protocol. A proposed line has no reading file. A model's answer is not a record."
}
```