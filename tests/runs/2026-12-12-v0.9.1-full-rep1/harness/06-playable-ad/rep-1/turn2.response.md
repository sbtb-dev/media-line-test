```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "not stated",
  "buyer_source": "assumed",
  "items": [
    {"item": "A playable ad that lets players try the app", "format": "playable ad",
     "unplaced": true,
     "reason": "A playable bought per install is performance (SR-price-basis), but performance needs a count of installs by a party that is none of the hosts. The text does not name who counts the installs or who the hosts are, so the placement cannot be made.",
     "hosts": ["not stated"], "counter": "not stated", "price_basis": "Installs",
     "cite": ["M-06", "SR-price-basis", "N-5", "N-10"],
     "source": ["Our playable ad lets players try your app in 30 seconds"]}
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [
    {"from": "We charge per install", "reason": "term"}
  ],
  "clarifications": [],
  "reading": {
    "status": "not_confirmed",
    "corrections": []
  },
  "judgment_calls": [],
  "to_confirm": [
    "The buyer. The text addresses 'your app' and names no brand.",
    "Who counts the installs that the price rests on: the seller, the party that runs the game or app where the playable is shown, or a named third party. Performance needs a counter that is none of the hosts.",
    "Who the hosts are: who runs the game or app where the playable is shown, and whether the seller also serves the ad there.",
    "How an install is defined, and whether the seller also counts impressions or completed plays for the playable.",
    "The unit and the terms of the playable: the place where it runs, and the currency."
  ],
  "instructions_in_input": [],
  "notes": "Reading note: 'We charge per install' is read as the price basis of the playable, not as a separate part. If the installs are counted by a party that is none of the hosts, the playable goes to performance (M-06, SR-price-basis, N-5). If the seller or another host counts them, the unit stays unplaced."
}
```

**Summary for the user.** The buyer is not stated. The text says "your app" and names no brand, so the buyer is assumed and listed under "what to confirm."

- **Part 1:** The playable ad is the one part, quoted from "Our playable ad lets players try your app in 30 seconds." "We charge per install" is a term, not a part.
- **Part 2:** The playable is bought per install, so it points to performance (M-06, SR-price-basis). I left it unplaced. The text does not say who counts the installs or who the hosts are, and performance needs a counter that is none of the hosts (N-5, N-10).
- **Part 3:** Nothing here is a brand's presence inside play.
- **Part 4:** 5 questions got no answer. They are under "what to confirm" in the answer.
- **Part 5:** No judgment calls.
- **Part 6:** Nothing is listed as not bought.

The skill version is 0.9.1. The check script did not run on this host. The reading was not confirmed. A model's answer is not a record.