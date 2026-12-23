**Proposed line: "verified in-world impression"**

**Result: Not a boundary (failed step F-3).**

| Step | What the form shows |
|---|---|
| F-1 | The unit is an ad in a game's world. Its price is counted on "a verified in-world impression". The form does not define this event, so it cannot be shown to be the display price basis (N-6, N-9). The unit is not placed in an existing line, and the work goes to F-2. |
| F-2 | The proposal names an event, so a currency route is attempted. No comparison is stated, so there is no record route. |
| F-3 | Each platform counts its own impressions. The counter is the host (N-10), so the exchange check fails (C-3.1). The form also does not say whether other sellers can count the same event the same way. |

**Unit 1.** The unit is unplaced. The hosts, the counter and the price basis are copied from the form. The hosts are "The two platforms". The counter is "The two platforms". The price basis is "A verified in-world impression".

**Judgment calls.** I read the ad as an in-game display unit, and I read the undefined event as a price basis that differs from viewable impressions. Neither reading is stated in the form.

**To confirm.** The items are listed in the answer block.

I asked no questions. No open fact would change the result, because the counter is a host.

Version 0.10.0. The form check passed. This answer rests on the form as submitted. The user prepared the form. The answer check did not run. A model's answer is not a record.

```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "933b3b6a820387eb9730f438ac92c782e6a5b33bc49d005c200964663ff26775",
  "seller_text_in_conversation": false,
  "items": [
    {
      "unit": 1,
      "item": "An ad in the world of a game, sold on two platforms",
      "format_id": "U-01",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The price is counted on a verified in-world impression that the form does not define. It is not shown to be the display price basis, so the unit is not the same unit as in-game display. The proposal then fails the exchange check because the counter is a host.",
      "hosts": ["The two platforms"],
      "counter": "The two platforms",
      "price_basis": "A verified in-world impression",
      "cite": ["M-01", "F-1", "N-6", "N-9", "N-10"]
    }
  ],
  "result": {
    "value": "Not a boundary",
    "failed_step": "F-3",
    "cite": ["F-3", "C-3.1", "N-3", "N-10"]
  },
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not say whether the ad is a standard creative in a slot, or what the verified in-world impression counts.",
      "reading": "The ad is an in-game display unit, and the verified in-world impression is a price basis that differs from viewable impressions, so the unit is not placed by the first sentence.",
      "cite": ["M-01", "N-8", "N-9"]
    },
    {
      "unit": "all",
      "gap": "The proposal names an event but does not define it, so it is unclear whether a route is stated at step F-2.",
      "reading": "The event is stated, so a currency route is attempted and step F-2 passes. The proposal fails at F-3 because the counter is a host.",
      "cite": ["F-2", "F-3", "C-3.1"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the ad, including whether it is a standard creative in a slot",
    "Unit 1: how the verified in-world impression is defined",
    "Unit 1: who verifies the impression, since the form names none",
    "Unit 1: whether either platform also counts viewable impressions",
    "Whether any other seller can count the same event the same way",
    "Whether a party that is not a host counts the event",
    "Whether the two platforms are the only hosts of the venue",
    "Whether the proposal has a comparison, and what it holds constant",
    "Who decides what enters the line, whether items are sorted before the buy, and whether a buy can fail"
  ],
  "instructions_in_input": [],
  "notes": "Each platform counts its own impressions, so the count is a host count."
}
```