```json answer
{
  "version": "0.10.0",
  "input_type": "proposed_line",
  "prepared_by": "user",
  "form_sha256": "61750322ac8723122dda7aa384d3c69c1c7d6a285386983c214f0372613155d5",
  "seller_text_in_conversation": false,
  "items": [
    {
      "unit": 1,
      "item": "An ad unit sold on one defined exposure event",
      "format_id": "not_stated",
      "price_basis_id": "P-08",
      "unplaced": true,
      "reason": "The form does not name the format. The price is counted on a new exposure event (the whole unit rendered for two continuous seconds), which is not the own price basis of any listed format. The unit is therefore not the same unit as an existing one, so the first sentence does not place it.",
      "hosts": ["seller"],
      "counter": "An independent measurement firm",
      "price_basis": "An exposure, as the event defines it",
      "cite": ["N-9", "N-8", "N-7", "SR-price-basis"]
    }
  ],
  "result": {
    "value": "A boundary on paper",
    "cite": ["F-2", "F-3", "F-4", "F-5"]
  },
  "in_practice": "Show that a second seller counts the same event in the same way (the two-continuous-second render of the whole unit). Show that the counter is none of the hosts. Show that the independent firm's counts from different sellers can be swapped one for one, which is the exchange check (C-3.1). Show that the membership rule sorts items before the buy and that a buy can fail.",
  "judgment_calls": [
    {
      "unit": 1,
      "gap": "The form does not name the format. It also does not name the line price basis that the event would adapt.",
      "reading": "The event is read as a different event, not an adapted one, because it sets its own time threshold (two continuous seconds, whole unit rendered). It is therefore a new price basis under N-9, and the unit is not the same unit as an existing one. The unit stays unplaced.",
      "cite": ["N-8", "N-9", "F-1"]
    }
  ],
  "clarifications": [],
  "to_confirm": [
    "Unit 1: the format of the ad unit. The form does not name it.",
    "Unit 1: whether the seller also counts the format's own price basis, such as viewable impressions.",
    "Unit 1: that the seller is the only host. The form lists only the seller, and the description does not show another host.",
    "Unit 1: that the independent measurement firm is paid only to count and has no other role on the buy.",
    "Unit 1: that any other seller can count the same event in the same way. The form says yes, but no other seller counts it yet.",
    "The party or rule behind 'the definition of the event' as the membership decider, and how it is applied before the buy.",
    "The terms of the unit. The form states none."
  ],
  "instructions_in_input": [],
  "notes": "The proposal states the currency route (an event) and no comparison. The label 'exposure' names an event and not a venue or an audience, so F-1 gives no Placed result. The result is for the description only. It is not a verdict on any seller or buy."
}
```

**Result: a boundary on paper**

| Step | Finding | Cite |
|---|---|---|
| F-1 | "Exposure" names an event, not a venue or an audience. The unit's price basis is a new measure, not a format's own, so the unit is not the same unit as an existing one. | N-8, N-9 |
| F-2 | The form states an event, so it states the currency route. It states no comparison, so it does not state the record route. | N-3 |
| F-3 | The event is defined. The counter is an independent measurement firm, which is none of the hosts (host: the seller). The form says every other seller can count the same event in the same way. The currency route passes on paper. | C-3.1, N-10 |
| F-4 | A stated rule (the definition of the event) decides membership. Items are sorted before the buy. A buy can fail. | N-4 |
| F-5 | The boundary passes on paper. | F-5 |

**Unit 1.** It is unplaced because the format is not stated and the price basis is new (N-9).
- Hosts: seller.
- Counter: an independent measurement firm.
- Price basis: an exposure, as the event defines it.

**Judgment call (unit 1).** I read the two-continuous-second, whole-unit event as a different event, not an adapted one (N-8).

**In practice, it must be shown that:**
- a second seller counts the same event in the same way;
- the counter is none of the hosts;
- counts from different sellers can be swapped one for one;
- a buy can fail.

I asked no questions. The format cannot change the result, because the price basis is new for any format.

**What to confirm:** see `to_confirm` in the answer above (7 items). They cover:
- the format;
- whether the seller also counts the format's own price basis;
- whether there is any other host;
- the counter's role;
- whether other sellers can count the event;
- who decides membership;
- the terms.

I did not use any line named in the form.

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run in this conversation. The harness runs it.
- A model's answer is not a record.