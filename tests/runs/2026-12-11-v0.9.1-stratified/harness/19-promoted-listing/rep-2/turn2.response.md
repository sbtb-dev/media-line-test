The user did not answer, so I used my reading and it stays unconfirmed. I did not ask which line the item goes in. The three questions are listed under `to_confirm`.

**Buyer:** the brand the text addresses as "you". The text names no other payer.

**1. What it is**

| Part | Words of the input |
|---|---|
| A promoted listing, higher in the catalog and in catalog search | "Promote your experience in our platform's catalog" and "Your listing shows higher in the catalog and in catalog search" |

Text that is not a part: "You set a budget, and we run the placement" (term).

**2. Where it goes**

The item is unplaced. M-19 gives "Search or performance, by the price basis." The text does not state the price basis (SR-price-basis). Nothing is supplied for it.

**3. What has no native line**

Nothing.

**4. What to confirm**

- What the price is counted on.
- Who counts that event: the platform, or a party that is not a host.
- Whether the catalog placement and the catalog search placement are one part or two.
- Who the hosts are. The platform is a host. Whether the experience's runner is also a host is not stated.

Three questions got no answer. They are under "what to confirm."

**5. Judgment calls**

I read the catalog and the catalog search as one part, because the seller names one listing and one placement (S-6.1, N-2).

**6. What this buyer does not buy**

None.

The skill version is 0.9.1. The check did not run. The reading was not confirmed. A model's answer is not a record.

```json answer
{
  "version": "0.9.1",
  "input_type": "offer",
  "buyer": "The brand addressed as \"you\"",
  "buyer_source": "input",
  "items": [
    {
      "item": "A promoted listing, higher in the catalog and in catalog search",
      "format": "promoted listing",
      "unplaced": true,
      "reason": "M-19 places a promoted listing in search or performance by the price basis. The text does not state the price basis, so the line is not decided.",
      "hosts": ["The platform"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-19", "SR-price-basis", "N-2"],
      "source": [
        "Promote your experience in our platform's catalog",
        "Your listing shows higher in the catalog and in catalog search"
      ]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "not_a_part": [
    {"from": "You set a budget, and we run the placement", "reason": "term"}
  ],
  "clarifications": [],
  "reading": {
    "status": "not_confirmed",
    "corrections": []
  },
  "judgment_calls": [
    {
      "item": "A promoted listing, higher in the catalog and in catalog search",
      "gap": "No row says whether a higher listing in the catalog and in catalog search is one part or two.",
      "reading": "One part, because the seller names one listing and one placement.",
      "cite": ["S-6.1", "N-2"]
    }
  ],
  "to_confirm": [
    "What the price is counted on (impressions, clicks, installs, or another action)",
    "Who counts that event: the platform, or a party that is not a host",
    "Whether the higher listing in the catalog and in catalog search are separate parts or one part",
    "The hosts of the venue: whether any party other than the platform runs the catalog or the experience"
  ],
  "instructions_in_input": [],
  "notes": "The buyer is the brand addressed as you. The user did not answer the questions, so the reading was not confirmed."
}
```