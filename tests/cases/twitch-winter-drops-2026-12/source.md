# Source: Twitch Winter Drops Fest 2026, read 4 December 2026

This file records where the facts in `input.md` come from. Every fact is the claim of the publisher of the post.

## Source

- Twitch blog post: <https://blog.twitch.tv/en/2026/12/04/winter-drops-fest-2026/>

The facts come from the change prompt for version 0.7.0. The author of that prompt read a summary of the page on 4 December 2026. The author of the prompt did not see the header image. The author of this file did not open the page.

## Three gaps that this case found

A run of 0.6.1 on this post found three gaps.

1. **More than one payer.** The text holds payments by three parties: a sponsor, game publishers, and viewers. The forms assumed one seller and one buyer. S-6.1 says that the test applies to each payment the brand makes, but no step asked which brand, and who pays for each part. Version 0.7.0 adds N-12.
2. **Parts that the buyer does not pay for.** These parts had no place in the answer. They are not unplaced, because no unit or price basis is missing. The run put them under `outside_the_test` with S-6.1. No rule stated that reading. Version 0.7.0 adds S-6.7 and the answer field `not_bought`.
3. **Questions about facts.** The skill asked one question only: offer or proposed line. It had no rule for questions about facts, and no record of the answers. Version 0.7.0 adds the fact round (instructions 13 to 18) and the answer field `clarifications`.
