# Expected result: a package in running prose (draft)

Every value below is a draft. The owner confirms it later.

This case tests H-5: the split of a text that has no list. The seller names the interstitial video and the rewarded video separately. A reader could merge them, because both are video.

`expected_form.txt` is the draft. This case has no reply, so the form stays a draft.

- Four units. The two videos are two units.
- The text that the form does not use: "This package is for your brand." and "We run a mobile word game" (`context`), and "Brands that buy the package see higher purchase intent." (`claim`).
- "All of this comes at one price." is in `Terms`. It is not a reason to merge the units.

A draft that merges the two videos does not match. The script `check_draft.py` cannot find a merge. A reader must count the units.
