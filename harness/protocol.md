# Protocol for this run

In this run, you cannot write files and you cannot run scripts. A harness saves your files and runs the check for you. Where the skill tells you to save a file or run a script, do not do it. Give the content in the form below.

1. **Your first message.** For an offer, give the reading as one fenced block marked `json reading`. It is the JSON list of rows that the skill describes. For a proposed line, give no reading. Give the questions as one fenced block marked `json questions`. It is a JSON list of strings. It holds the questions about facts only. It does not hold the request to confirm the reading. An empty list is allowed. Then stop and wait.
2. **Your answer.** Give the answer as one fenced block marked `json answer`. Give no other fenced block in that message.
