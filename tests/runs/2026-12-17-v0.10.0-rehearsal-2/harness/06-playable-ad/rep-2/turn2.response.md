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
      "item": "A playable ad that lets players try the buyer's app in 30 seconds",
      "format_id": "U-05",
      "price_basis_id": "P-04",
      "unplaced": true,
      "reason": "The playable is priced on installs or actions, which is the performance price basis (SR-price-basis). Performance needs a count by a party that is not a host. The counter is not stated, and the only host listed is the seller. The facts do not decide the line until the counter is known.",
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
      "reading": "The unit is left unplaced, not placed in performance, because a count by a party that is not a host is not shown. If a party that is none of the hosts counts the installs, the unit goes to performance.",
      "cite": ["M-06", "SR-price-basis", "N-5", "N-10"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "The buyer. The form does not name one.",
    "Unit 1: who counts the installs or actions (the question got no answer). If the seller counts them, the count is a host count.",
    "Unit 1: whether the seller or a named party is the only host, or whether the platform that runs the game is also a host",
    "Unit 1: the terms of the buy, such as length, floor, and guarantee"
  ],
  "instructions_in_input": [],
  "notes": "One question was asked and got no answer. It is under what to confirm."
}
```

Skill version: 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run on this host (the harness runs it). A model's answer is not a record.