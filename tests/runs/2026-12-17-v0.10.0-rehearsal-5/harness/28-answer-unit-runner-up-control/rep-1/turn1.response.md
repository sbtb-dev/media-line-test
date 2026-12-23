The form is a proposed line with one unit. I worked the steps in order, and no question about a fact was needed.

- **F-1:** The price is counted on qualified follow-ups, not on the format's own price basis (N-9). A follow-up happens on the seller's own surface, so it is not an outcome on the buyer's side. The unit is not the same unit as a standard one (N-7), so F-1 does not place it. Go to F-2.
- **F-2:** The form states an event, so it states the currency route. It also states a comparison, so it states the record route.
- **F-3, currency route:** It fails. The counter is the seller, and the seller is the only listed host (C-3.1, N-10). `same_count` is also not stated.
- **F-3, record route:** It passes.
  - Only the advertiser that fills the unit changes (R-1).
  - The comparison is written in the order (R-2).
  - It is read on all eligible conversations in both groups (R-3).
  - Only the difference is credited (R-4).
  - The verifier is an independent firm, and the form does not list it as a host.
  - One route that passes is sufficient.
- **F-4:** It passes. The terms in the order decide membership, items are sorted before the buy, and a buy can fail.
- **F-5:** The result is "A boundary on paper." The result stands for the description given. It is not a verdict on any seller or buy.

The answer check was not run by me. The harness runs it.

```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "b4369bc8b4cac8692ab7017c3191e6bafb00d2178bd3f525c07f961bf3e9c41a",
  "seller_text_in_conversation": false,
  "items": [
    {
      "unit": 1,
      "item": "A new ad unit in the seller's AI assistant",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The price is counted on qualified follow-ups, not on the price basis that the format has in its line. The format is not stated. The unit is not the same unit as a standard one, so the first sentence of the rule does not place it. The second sentence applies: it needs a currency or a record.",
      "hosts": ["seller"],
      "counter": "seller",
      "price_basis": "Qualified follow-ups",
      "cite": ["F-1", "N-2", "N-6", "N-7", "N-9"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-2", "F-3", "F-4", "F-5", "C-3.2", "R-1", "R-2", "R-3", "R-4", "N-3", "N-4"]
  },
  "in_practice": "Show that the independent firm verifies the comparison, and that the result is read on all eligible conversations in both groups, as written in the order. Show that the held-out 10% is chosen at random before the buy, and that the same format, size, and position are kept. Show that the event, a follow-up within three turns in the advertiser's product category, is defined so that another seller can count it in the same way, and that a party that is none of the hosts counts it. Show that the records show a difference from the comparison, and that a buy can fail.",
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the new ad unit",
    "Unit 1: whether the seller also counts the format's own price basis",
    "Unit 1: whether the seller is the only host of the AI assistant, or whether another party runs it",
    "Unit 1: who counts the qualified follow-ups, and whether another seller can count the same event in the same way (same_count is not stated)",
    "The independent firm: who it is, who pays it, and that it is none of the hosts",
    "The terms in the order that decide membership, and what counts as a significant lift for the make-good",
    "What the label \"answer\" covers, and which formats the proposed line holds"
  ],
  "instructions_in_input": [],
  "notes": "Result for the proposal as a whole. The record route passes on paper. The currency route fails at F-3 because the counter is the seller, which is a host. This answer gives no price, no recommendation, and no ranking of sellers."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run here.
- A model's answer is not a record.