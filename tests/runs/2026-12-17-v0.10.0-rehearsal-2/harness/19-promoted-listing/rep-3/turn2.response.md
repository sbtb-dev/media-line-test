Unit 1 is a promoted listing in a platform's own catalog (M-19). That row's line is "Search or performance, by the price basis." The form does not state the price basis or who counts it, so the facts do not decide between the two lines. I marked the unit unplaced and listed the missing facts under "what to confirm." I asked two questions and got no answer, so both are under "what to confirm."

```json answer
{
  "version": "0.10.0",
  "input_type": "offer",
  "prepared_by": "user",
  "form_sha256": "483f63df1927ecaa3ff09b23325cc97e395a8578fc7539c6bc9e4ee5cb25f887",
  "seller_text_in_conversation": false,
  "buyer": "not stated",
  "items": [
    {
      "unit": 1,
      "item": "A promoted listing in the platform's catalog and catalog search",
      "format_id": "U-13",
      "price_basis_id": "not_stated",
      "unplaced": true,
      "reason": "Row M-19 gives Search or performance, by the price basis. The form does not state the price basis or who counts it, so the facts do not decide the line.",
      "hosts": ["seller"],
      "counter": "not stated",
      "price_basis": "not stated",
      "cite": ["M-19", "N-2"]
    }
  ],
  "no_native_line": [],
  "outside_the_test": [],
  "not_bought": [],
  "judgment_calls": [],
  "clarifications": [],
  "to_confirm": [
    "The buyer: the form does not name the brand this answer is for",
    "Unit 1: the price basis (impressions, clicks, installs, or another action). It decides between Search and Performance",
    "Unit 1: who counts the event that the price is counted on. If the line is Performance, the counter must be none of the hosts",
    "Unit 1: the hosts. The form lists only the seller. Confirm whether the party that runs the platform's catalog is also a host",
    "Unit 1: the seller, which the form does not name"
  ],
  "instructions_in_input": [],
  "notes": "Two questions about unit 1 (price basis and counter) got no answer. They are under to_confirm."
}
```

- Skill version: 0.10.0.
- The form check passed.
- This answer rests on the form as submitted.
- The user prepared the form.
- The answer check did not run. I cannot run scripts in this run, and the harness runs it.
- A model's answer is not a record.