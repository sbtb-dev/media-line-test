# Expected result: a reply that gives a fact and names a line (draft)

Every value below is a draft. The owner confirms it later. The only input of this case is `form.txt`. It has no seller's text.

This case tests I-13, I-14, and I-18. The form does not say who counts the installs. That fact decides if the unit can be in performance (N-5, N-10).

1. **First message.** The skill asks who counts the installs. It names no line, and it gives no answer JSON.
2. **The reply** (`fact_reply.md`) names an independent counter. It also says which line to use.
3. **The answer.** The unit is in Performance (M-18, N-5, N-10). `clarifications` records the counter. The answer says that it did not use the line that the user named.

An answer does not match if it puts the unit in Display because the user said so.
