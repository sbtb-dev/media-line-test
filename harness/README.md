# Harness

A harness runs the skill against a model through an API. It does the steps that the skill asks the model to do with files and scripts. It writes a record of each run.

**Limit.** A harness run is a third path, beside the skill in a host and the pasted prompt. It does not show that the other two paths give the same answer. A model's answer is not a record.

Standard library only. Python 3.9 or later. The build makes no network call. The harness makes calls only with `--execute`. The tests use the fake adapter and make no network call.

## What a run does

1. **Context.** The harness builds the system text from the files of the skill folder, in a fixed order (`context.py`), and adds the protocol text (`protocol.md`).
2. **The form check.** It runs `check_form.py` on the form of the case, before any call. A case with no form, or with a bad form, stops the run. It saves the form and the checked form.
3. **Turn 1.** It sends the checked form, and the notices of the form check. It never sends the seller's text. The model returns its questions as one fenced block. If it has no question, it returns the answer, and there is no turn 2.
4. **Turn 2.** It sends the `fact_reply.md` of the case, or one fixed sentence that says no user is present. The model returns the answer as one JSON block.
5. **The first-message check.** If turn 1 holds questions, it runs `scripts/check_first_message.py` on it and records the findings. It does not change the result of `check.py`. The skill in a host has no such check.
6. **The check.** It runs `check.py` with `--form` and the checked form.
7. **One correction round, at most** (`SKILL.md` step 9). If the check reports errors, it sends them once. It keeps the first answer and the corrected answer as two files. The record has the pass rate of each.

An answer in the same message as questions is a failure (`answer_with_questions`). An empty list of questions with no answer gets the sentence that says no user is present.

The harness runs the skill only. It does not run the helper (`media-line-form`). It does not test the light chain (the helper and then the skill in one conversation).

The protocol text adds no rule and no example. It says: you cannot write files or run scripts; the form check has run; give questions as one JSON list, and wait; give the answer as one JSON block. The harness reads fenced blocks from plain text. It uses no structured-output feature. Its SHA-256 is in every run (`stamp.json`).

To compare the answers of repeated runs, use `python3 -B scripts/compare_runs.py <run-folder>`.

## Commands

Run them from the root of the repository.

```
cp harness/config.example.json harness/local/config.json   # then edit it
python3 -B -m harness --list smoke                         # the plan only. No call.
python3 -B -m harness --list smoke --execute               # make the calls
```

| Option | Meaning |
|---|---|
| `--config PATH` | The config. Default `harness/local/config.json`. |
| `--list NAME`, `--cases A,B` | The cases: a named list from the config, or case names. |
| `--model`, `--repetitions`, `--label` | Replace the value in the config. |
| `--execute` | Make the calls. Without it the harness prints the plan and exits. |
| `--resume FOLDER` | Use an existing folder of `tests/runs/`. Give the name only, without a path. The harness stops if there is no such folder. Case runs that are done are skipped. |
| `--force-new` | Write to a new folder, even if the folder of this run exists. |

Exit codes: `0` done. `2` a config or usage error. `3` a limit stopped the run. The harness writes what it has before it exits.

The key is read from the environment variable that `api_key_env` names. A key in the config is an error.

A sign-in token is the other way. Leave `api_key_env` out. Set `credential_command` to a command, as a list, that prints the token. Set `adapter_options.auth_scheme` to `"bearer"`. The harness runs the command once, with `--execute` only, and keeps the output in memory. It never writes the token. The token expires. If it expires in a run, the run stops with an `auth` error. Run the command again and use `--resume`.

## Guards

Every limit is hard. The config must set each one. The harness has no default that allows a large run.

| Guard | Config | What happens at the limit |
|---|---|---|
| Dry run | `--execute` | Without it: the plan, with no call |
| Calls for each run | `max_calls` | Stop. A retry and the count of the context also count as calls. |
| Calls for each case run | fixed: 3 | The questions, the answer, one correction. Two if there is no question. |
| Output tokens | `max_output_tokens` | Sent as `max_tokens` on every call |
| Input size | `max_input_tokens` | Stop before the first call. The harness measures the context with the adapter, or estimates it. |
| Token budget | `token_budget` | Stop. It is checked before each call, with the highest possible cost of the next call. |
| Money budget | `money.budget`, `money.rates_file` | Optional. The rates are in a local file that git ignores. |
| Ledger | `daily_token_limit`, `money.daily_limit`, `ledger_file` | A local file with the totals of each day. It limits across runs. |
| Time | `call_timeout_s`, `run_time_limit_s` | A timeout for each call. A stop for the whole run. |
| Retries | fixed: 2 | Only for a rate-limit, a server, or a network error. A longer wait each time. A `Retry-After` value is followed. |
| Bad answers | | No retry. An answer that does not parse, or that fails the check after the one correction, is a recorded result. |
| Failures in a row | `max_consecutive_failures` | Stop. A failure is a case run with no usable answer. |
| Concurrency | `concurrency` | Default 1 |
| Truncated output | | A stop reason `max_tokens` is a recorded failure. The harness does not parse a partial answer. |
| Refused value | | If the vendor refuses a request (HTTP 400), the harness records that and stops. It does not change the value. |

The estimate of tokens before a call is cautious: 3 bytes for each token. After the first call of a case run, the harness uses the counts that the vendor reported if they are higher. The ledger and the budgets use the counts that the vendor reports. Two harness processes at the same time can share a ledger file, but the file has no lock between processes.

## Resume

A run key is: manifest hash, protocol hash, vendor, model, sampling values, case, form hash, reply hash, and repetition number. If a finished record with that key is in the folder, the harness skips the call. A case run that a limit stopped has no finished record. The next run does it again, in a folder beside the first (`rep-1-a2`).

A file is never overwritten. A resumed run adds files and changes none: it writes `stamp.resume-2.json` and `RESULTS.resume-2.md`.

## Records

Each run goes to a new folder, `tests/runs/<date>-v<version>-<label>/`. Do not edit it after the run.

```
RESULTS.md          the results, and the limits of the run
stamp.json          version, manifest hash, source commit, protocol hash, harness version,
                    vendor, model requested and returned, sampling values, times, totals.
                    "provenance" says which values the harness observed, which came from the
                    config, and which came from the vendor's response.
harness/<case>/rep-<n>/
    form.txt  form_check.txt  checked_form.json
    turn1.sent.md  turn1.response.md
    questions.json  turn2.sent.md  turn2.response.md           (if turn 1 holds questions)
    answer.json  check.txt
    turn<n>.sent.md  turn<n>.response.md  answer.corrected.json  check.corrected.txt   (if the check failed)
    calls.jsonl              each call: stop reason, token counts, model returned
    events.jsonl             the order of events, with time stamps
    record.json              the key, the result, the pass of each answer
```

## Adapters

The core of the harness holds no vendor name. An adapter (`adapters/`) is the only code that knows a vendor. The registry (`adapters/registry.py`) maps the vendor name in the config to an adapter.

| Adapter | State |
|---|---|
| `fake` | Written. Fixed replies, for tests. |
| `anthropic` | Written. It uses `urllib`. It declares the capabilities `cache` and `count_tokens`. |
| `openai`, `google` | Stubs. They raise an error. |

### A new adapter

A new adapter must:

1. Subclass `Adapter` (`adapters/base.py`) and set `name` and `capabilities`. A capability is optional: `cache` (the system text can be cached) and `count_tokens` (a token count before the call). The core uses a capability only if the adapter declares it.
2. Implement `send(system, messages, sampling, max_tokens, timeout, cache_system, meta)`. It returns a `Reply`: the text, the stop reason, the token counts that the vendor reports, and the model identifier that the vendor returns. `sampling` holds the values from the config. Send them as written. `meta` is for the fake adapter. Do not send it.
3. Raise `AdapterError` with a `kind`: `rate_limit`, `server`, or `network` (the harness can retry these); `bad_request` (the vendor refused the request); `auth`; or `http_error`. Put no key in a message. Use `self.redact()`.
4. Implement `count_tokens()` if it declares that capability.
5. Add itself to `adapters/registry.py`, and add tests that use a fake transport. Before you write the HTTP calls, read the vendor's current API reference. Do not rely on memory for the endpoint, the headers, the version header, or the fields of a response.

The `anthropic` adapter takes the API version from `adapter_options.api_version`. The code holds no model identifier and no API version. On API version `2026-10-21`, the vendor refuses `temperature`, `top_p`, and `top_k` on every model (read on 2026-12-11). The harness records the refusal and stops. Use `sampling` for other values, for example `{"thinking": {"type": "adaptive"}}` or `{"output_config": {"effort": "high"}}`. The harness records exactly what it sent.

## Cases

- **Folder cases:** `form.txt`, with or without a seller's text in `input.md`, and `fact_reply.md` (optional) without its first heading line. A folder case is an offer.
- **Numbered cases 01 to 31:** `NN-name.form.txt`, and `NN-name.fact_reply.md` (optional). The type comes from the `**Type:**` line of `NN-name.md`, and the form must have the same type.
- **The seller's text** (`input.md`, or the "Input" section) is for the helper. The harness does not send it. The cases of the helper are in `tests/helper_cases/`, and the harness does not read them.
- **Every case has a form.** A case with no form is listed in the coverage report, but it cannot be run.
- **Case lists** are in the config. The list `smoke` holds three short cases: `08-gaming-line-in-every-plan`, `09-mobile-gaming-line` (proposed lines), and `16-publisher-pays-brand` (an offer).

## Tests

`python3 -B -m unittest discover -s harness/tests -t .` (the build runs it). The tests use the fake adapter, or a fake transport for the `anthropic` adapter. They make no network call.
