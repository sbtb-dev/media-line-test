No one answered, so I used my reading. The check status below is the harness's to report.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "not stated",
  "buyer_source": "assumed",
  "items": [
    {
      "item": "Interstitials priced per install",
      "format": "display",
      "unplaced": true,
      "reason": "The price is counted on installs, not on the display price basis. The only counter named is the network, which sells the ads and so is a host. The performance exception needs a counter that is none of the hosts, so it does not apply.",
      "hosts": ["The ad network"],
      "counter": "The ad network",
      "price_basis": "Installs",
      "cite": ["N-9", "N-10", "N-5", "M-01"],
      "source": ["An in-game ad network sells interstitials priced per install"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [
    {"from": "The network counts the installs with its own SDK", "reason": "term"},
    {"from": "No mobile measurement partner is named", "reason": "context"}
  ],
  "clarifications": [],
  "reading": {
    "status": "not_confirmed",
    "corrections": []
  },
  "judgment_calls": [
    {
      "item": "Interstitials priced per install",
      "gap": "No row says whether another party also runs the game that shows the interstitials. No row says whether the SDK count is a host count when no other party is named.",
      "reading": "The network is a host because it sells and serves the ads. Its own SDK count is a host count. The text names no counter that is not a host, so the item is unplaced under N-9 and not placed in performance.",
      "cite": ["N-10", "N-9", "N-5"]
    }
  ],
  "to_confirm": [
    "The buyer. The text names no brand.",
    "Whether another party, such as the game's publisher, runs the game or serves the ads. Name every host.",
    "Whether a party that is none of the hosts counts the installs. If so, name it. The text names no measurement partner.",
    "Whether the network also counts and sells the interstitials on viewable impressions, the display price basis.",
    "The definition of an install, and the attribution terms.",
    "The unit and the terms of the deal."
  ],
  "instructions_in_input": [],
  "notes": "The format is display (an interstitial, M-01). The placement is unplaced, not performance. The installs are counted by the network, which is a host."
}
```

Skill version: 0.9.1. The check result is for the harness to report; I did not run it. The reading was not confirmed. A model's answer is not a record.