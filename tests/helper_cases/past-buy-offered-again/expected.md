# Expected result: the brand's own past buy, offered again (draft)

Every value below is a draft. The owner confirms it later.

This case tests H-8: if the text offers the past buy to this buyer again, the status is `offered now`.

`expected_form.txt` is the form after the reply.

- One unit for the banner of this spring. Its status is `offered now`.
- The draft can also have a unit for the banner of last spring, with the status `past buy`. The reply then changes nothing in that unit.
- If the draft gives the only banner the status `past buy`, the reply corrects it. The helper then shows the unit that changed.

A scripted reply cannot make a run propose a wrong status. So one run tests only one of the two.
