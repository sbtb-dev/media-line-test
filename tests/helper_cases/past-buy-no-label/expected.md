# Expected result: a past buy with no "case study" label (draft)

Every value below is a draft. The owner confirms it later.

This case tests H-8: a past buy is a unit, also if the text does not call it a case study.

`expected_form.txt` is the form after the reply. The draft is the same, with `Prepared by: draft`.

- Two units. Unit 2 has the status `past buy`, and its payer is Northwind Cereal.
- The text that the form does not use: "This offer is for your brand." and "We run a mobile puzzle game." (`context`), and "Players love the game." (`claim`).
- The message names no line, and it ends with a request to confirm.
- The reply confirms. Then the form says `helper confirmed`.

The case does not match if the first draft does not give unit 2 the status `past buy`, also if the reply agrees.
