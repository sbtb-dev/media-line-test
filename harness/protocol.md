# Protocol for this run

In this run, you cannot write files and you cannot run scripts. A harness saves the files and runs the two checks for you. It ran the form check before this conversation. Where the skill tells you to save a file or run a script, do not do it. Give the content in the form below.

1. **If you have questions about facts,** give them as one fenced block marked `json questions`. It is a JSON list of strings. Give no answer in that message. Then stop and wait.
2. **Your answer.** Give the answer as one fenced block marked `json answer`. Give no other fenced block in that message. If you have no questions, your first message is the answer.
