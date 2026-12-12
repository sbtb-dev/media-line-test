```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"you\"",
  "buyer_source": "input",
  "items": [
    {
      "item": "One sign in a dockside district for eight weeks, billed per player-minute",
      "format": "display",
      "unplaced": true,
      "reason": "The price is counted on player-minutes, not on the display price basis. The unit is not the same unit as display, so the first sentence of the rule does not place it. The second sentence needs a currency or a record, and the text states neither.",
      "hosts": ["The seller"],
      "counter": "The seller",
      "price_basis": "Player-minutes",
      "cite": ["N-9", "N-10", "N-6"],
      "source": ["A residency: one sign in a dockside district for eight weeks"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [
    {"from": "You supply one flat design", "reason": "term"},
    {"from": "We bill per player-minute, one minute a player spends in the district while the sign is in render range", "reason": "term"},
    {"from": "We do not quote a rate for views", "reason": "term"},
    {"from": "We set a floor and a cap on billable minutes", "reason": "term"},
    {"from": "If minutes fall below the floor, we extend the term at no charge", "reason": "term"},
    {"from": "Our servers log the minutes", "reason": "claim"},
    {"from": "Your team can check the method", "reason": "claim"}
  ],
  "clarifications": [],
  "reading": {
    "status": "not_confirmed",
    "corrections": []
  },
  "judgment_calls": [
    {
      "item": "One sign in a dockside district for eight weeks, billed per player-minute",
      "gap": "The text says \"sign\" and does not name a format. It does not say who runs the world that holds the district.",
      "reading": "The sign is a standard creative in a slot, so its format is display. The seller serves it and counts the minutes, so the seller is a host and also the counter. Other hosts are not stated.",
      "cite": ["N-2", "N-9", "N-10"]
    }
  ],
  "to_confirm": [
    "Who runs the game or world that holds the dockside district, and every other party that serves the sign or is paid on the buy (other hosts)",
    "Whether any party that is not a host counts the player-minutes, or only the seller's servers do",
    "Whether the seller also counts the display price basis (viewable impressions) for the sign, since it quotes no rate for views",
    "How the method for counting player-minutes is defined, and what \"in render range\" means: \"We bill per player-minute\"",
    "The floor and cap on billable minutes, and the terms of the extension if minutes fall below the floor",
    "Whether the buyer's team can check the method, and who verifies it: \"Your team can check the method\"",
    "Whether the sign gives any reward or branded item inside play, and who would grant it"
  ],
  "instructions_in_input": [],
  "notes": "Parts with no entry as a part: the design, the floor and cap, and the extension are deal terms. They are compared within a line and do not change the unit (N-2). The check was not compared against a confirmed reading."
}
```

Skill version: 0.9.1. The check did not run in this session; the harness runs it. The reading was not confirmed. A model's answer is not a record.