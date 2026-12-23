"""Run cases against an adapter, with hard guards, and write the records."""
import datetime
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from . import HARNESS_VERSION, cases as cases_mod, context, messages
from .adapters.base import AdapterError, RETRYABLE
from .guards import Budget, GuardStop, Ledger

CALLS_PER_CASE = 3  # the questions, the answer, one correction. Two if there is no question.
OK_STOPS = ("end_turn", "stop_sequence")
CHECK_OUTPUT_ESTIMATE = 1500  # tokens, for the plan only


class CaseFailure(Exception):
    """A case run that ended with no usable answer. It is a recorded result."""

    def __init__(self, reason):
        super().__init__(reason)
        self.reason = reason


def canonical(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def put(path, text):
    """Create a file. Never overwrite one: a record is not changed after the run."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "x", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def find_blocks(text):
    """Return {label: [raw block text, ...]} for the fenced blocks ```json label."""
    found = {}
    for match in messages.BLOCK.finditer(text):
        found.setdefault(match.group(1), []).append(match.group(2))
    return found


def one_block(text, label):
    """Return the parsed JSON of the one block with this label."""
    blocks = find_blocks(text).get(label, [])
    if not blocks:
        raise CaseFailure("no_json_block:%s" % label)
    if len(blocks) > 1:
        raise CaseFailure("two_json_blocks:%s" % label)
    try:
        return json.loads(blocks[0])
    except ValueError:
        raise CaseFailure("bad_json:%s" % label)


class Events:
    """An ordered log with time stamps, for one case run."""

    def __init__(self, path, now):
        self.path = path
        self.now = now
        self.seq = 0
        self.handle = None

    def add(self, event, **fields):
        self.seq += 1
        row = {"seq": self.seq, "t": self.now().strftime("%Y-%m-%dT%H:%M:%S.%fZ"), "event": event}
        row.update(fields)
        mode = "x" if self.handle is None else "a"
        if self.handle is None:
            os.makedirs(os.path.dirname(self.path), exist_ok=True)
            self.handle = open(self.path, mode, encoding="utf-8", newline="\n")
        self.handle.write(json.dumps(row, ensure_ascii=False) + "\n")
        self.handle.flush()

    def close(self):
        if self.handle:
            self.handle.close()


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Runner:
    def __init__(self, cfg, root, adapter, case_names, run_dir, ledger=None, rates=None,
                 clock=time.monotonic, sleep=time.sleep, now=None, repetitions=None,
                 first_message_check=None):
        self.cfg = cfg
        self.root = root
        self.adapter = adapter
        self.case_names = list(case_names)
        self.run_dir = run_dir
        self.repetitions = repetitions or cfg.repetitions
        self.clock = clock
        self.sleep = sleep
        self.now = now or (lambda: datetime.datetime.now(datetime.timezone.utc))
        self.ledger = ledger or Ledger(None, lambda: self.now().strftime("%Y-%m-%d"))
        self.rates = rates
        self.budget = Budget(cfg, self.ledger, rates, clock)
        self.first_message_check = first_message_check
        self.check_path = os.path.join(root, "skill", "media-line-test", "scripts", "check.py")
        self.failure_lock = threading.Lock()
        self.consecutive_failures = 0
        self.models_returned = set()
        self.observed_context = 0
        self.system_text = None
        self.info = None
        self.ctx_tokens = None
        self.ctx_tokens_source = None
        self.checked = {}  # case name -> CheckedForm
        self.identity = None
        self.started_at = None

    # -- identity and keys ---------------------------------------------------

    def run_key(self, case, repetition):
        fields = {"manifest_hash": self.identity["manifest_hash"],
                  "protocol_hash": self.identity["protocol_hash"],
                  "messages_hash": self.identity["messages_hash"],
                  "vendor": self.cfg.vendor, "model": self.cfg.model,
                  "sampling": self.cfg.sampling, "case": case.name,
                  "form_sha256": self.checked[case.name].sha, "reply_sha256": case.reply_sha,
                  "repetition": repetition}
        return sha(canonical(fields)), fields

    def prepare(self):
        self.system_text, self.info = context.build_system_text(self.root)
        self.identity = {"manifest_hash": context.manifest_hash(self.root),
                         "protocol_hash": messages.protocol_hash(),
                         "messages_hash": messages.messages_hash()}
        self.checked = {name: cases_mod.check_form(self.root, cases_mod.load_case(self.root, name))
                        for name in self.case_names}

    def first_message(self, case):
        """The first user message: the checked form, and the notices of the form check."""
        checked = self.checked[case.name]
        return "%s```json\n%s\n```\n%s" % (messages.FORM, checked.text.rstrip("\n"),
                                          "".join("\n%s\n" % n for n in checked.notices))

    # -- the plan ------------------------------------------------------------

    def plan(self):
        """Return the numbers of a dry run. No call."""
        self.prepare()
        ctx = context.estimate_tokens(self.system_text)
        rows = []
        total_tokens = 0
        for name in self.case_names:
            case = cases_mod.load_case(self.root, name)
            text = context.estimate_tokens(self.first_message(case))
            reply = context.estimate_tokens(case.reply_text or messages.NO_USER)
            tokens = 0
            for call in range(1, CALLS_PER_CASE + 1):
                extra = {1: 0, 2: self.cfg.max_output_tokens + reply,
                         3: 2 * self.cfg.max_output_tokens + reply + CHECK_OUTPUT_ESTIMATE}[call]
                tokens += ctx + text + extra + self.cfg.max_output_tokens
            rows.append({"case": name, "type": case.type, "has_reply": case.reply_text is not None,
                         "input_tokens_estimate": text, "tokens_highest": tokens})
            total_tokens += tokens * self.repetitions
        runs = len(rows) * self.repetitions
        return {"cases": rows, "models": 1, "repetitions": self.repetitions,
                "case_runs": runs, "calls_highest": runs * CALLS_PER_CASE,
                "context_tokens_estimate": ctx, "tokens_highest": total_tokens}

    # -- one call ------------------------------------------------------------

    def _call(self, rep_dir, ev, calls_log, turn, msgs, case_name):
        chars = sum(len(m["content"]) for m in msgs)
        est_in = self.ctx_tokens + context.estimate_tokens("x" * chars) + 50
        # The conversation only grows. Use what the vendor reported for the last call
        # of this case run, if that is more than the estimate.
        if turn == 1:
            est_in = max(est_in, self.observed_context)
        done = [c for c in calls_log if c.get("status") == "ok"]
        if done:
            last = done[-1]
            est_in = max(est_in, last["input_tokens"] + last["cache_read_tokens"]
                         + last["cache_write_tokens"] + last["output_tokens"])
        for attempt in range(self.cfg.max_retries + 1):
            reservation = self.budget.reserve(est_in, self.cfg.max_output_tokens)
            timeout = max(1.0, min(self.cfg.call_timeout_s, self.budget.remaining_time()))
            started = self.now()
            ev.add("call_start", turn=turn, attempt=attempt + 1)
            try:
                reply = self.adapter.send(
                    self.system_text, msgs, self.cfg.sampling, self.cfg.max_output_tokens, timeout,
                    cache_system=self.cfg.use_cache and "cache" in self.adapter.capabilities,
                    meta={"case": case_name, "turn": turn, "attempt": attempt + 1, "rep_dir": rep_dir})
            except AdapterError as problem:
                self.budget.release(reservation)
                text = self.adapter.redact(problem)
                calls_log.append({"turn": turn, "attempt": attempt + 1, "status": "error",
                                  "kind": problem.kind, "http_status": problem.status,
                                  "message": text, "started": started.isoformat()})
                ev.add("call_error", turn=turn, attempt=attempt + 1, kind=problem.kind)
                if problem.kind == "bad_request":
                    # The vendor refused a value or a field. Record it. Do not change it.
                    self.budget.stop("request_refused", text)
                if problem.kind in RETRYABLE and attempt < self.cfg.max_retries:
                    wait = problem.retry_after if problem.retry_after is not None \
                        else self.cfg.retry_base_s * (2 ** attempt)
                    if wait >= self.budget.remaining_time():
                        self.budget.stop("run_time", "a retry wait of %.0f s is longer than the time left" % wait)
                    ev.add("retry_wait", seconds=wait)
                    self.sleep(wait)
                    continue
                if problem.kind in ("auth", "not_implemented"):
                    self.budget.stop("adapter_error", "%s: %s" % (problem.kind, text))
                raise CaseFailure("call_failed:%s" % problem.kind)
            self.budget.settle(reservation, reply)
            if turn == 1:
                self.observed_context = max(self.observed_context, reply.input_tokens
                                            + reply.cache_read_tokens + reply.cache_write_tokens)
            if reply.model_returned:
                self.models_returned.add(reply.model_returned)
            calls_log.append({
                "turn": turn, "attempt": attempt + 1, "status": "ok", "started": started.isoformat(),
                "stop_reason": reply.stop_reason, "model_returned": reply.model_returned,
                "request_id": reply.request_id, "input_tokens": reply.input_tokens,
                "output_tokens": reply.output_tokens, "cache_read_tokens": reply.cache_read_tokens,
                "cache_write_tokens": reply.cache_write_tokens, "sent_parameters": reply.sent_parameters})
            ev.add("call_end", turn=turn, attempt=attempt + 1, stop_reason=reply.stop_reason)
            return reply
        raise CaseFailure("call_failed:retries")  # not reached

    @staticmethod
    def _accept(reply):
        if reply.stop_reason == "max_tokens":
            raise CaseFailure("truncated")
        if reply.stop_reason == "refusal":
            raise CaseFailure("refused")
        if reply.stop_reason not in OK_STOPS:
            raise CaseFailure("stop_reason:%s" % reply.stop_reason)

    # -- the check -------------------------------------------------------------

    def _run_check(self, rep_dir, answer_name, out_name):
        command = [sys.executable, "-B", self.check_path, os.path.join(rep_dir, answer_name),
                   "--form", os.path.join(rep_dir, "checked_form.json")]
        result = subprocess.run(command, capture_output=True, text=True)
        output = result.stdout + (("\n[stderr]\n" + result.stderr) if result.stderr.strip() else "")
        put(os.path.join(rep_dir, out_name), output)
        return result.returncode, result.stdout

    # -- one case run ------------------------------------------------------------

    @staticmethod
    def _rep_dir(case_dir, repetition):
        n = 1
        while True:
            name = "rep-%d" % repetition if n == 1 else "rep-%d-a%d" % (repetition, n)
            if not os.path.exists(os.path.join(case_dir, name)):
                return os.path.join(case_dir, name), n
            n += 1

    def find_record(self, case, key):
        case_dir = os.path.join(self.run_dir, "harness", case.name)
        if not os.path.isdir(case_dir):
            return None
        for sub in sorted(os.listdir(case_dir)):
            path = os.path.join(case_dir, sub, "record.json")
            if os.path.exists(path):
                with open(path, encoding="utf-8") as handle:
                    record = json.load(handle)
                if record.get("key") == key:
                    return record
        return None

    def run_case(self, case, repetition):
        key, key_fields = self.run_key(case, repetition)
        if self.find_record(case, key):
            return "skipped"
        case_dir = os.path.join(self.run_dir, "harness", case.name)
        with self.failure_lock:  # two threads must not pick the same folder
            rep_dir, attempt = self._rep_dir(case_dir, repetition)
            os.makedirs(rep_dir, exist_ok=True)
        ev = Events(os.path.join(rep_dir, "events.jsonl"), self.now)
        calls_log = []
        record = {"key": key, "key_fields": key_fields, "case": case.name, "type": case.type,
                  "repetition": repetition, "attempt": attempt, "turns": 0,
                  "first_pass": None, "final_pass": None, "failure": None, "status": None}
        stop = None
        try:
            self._turns(case, rep_dir, ev, calls_log, record)
            record["status"] = "complete" if record["failure"] is None else "failed"
        except CaseFailure as problem:
            record["failure"] = problem.reason
            record["status"] = "failed"
        except GuardStop as problem:
            record["status"] = "stopped"
            record["stop"] = problem.reason
            stop = problem
        finally:
            ev.add("case_end", status=record["status"])
            ev.close()
            with open(os.path.join(rep_dir, "calls.jsonl"), "x", encoding="utf-8", newline="\n") as handle:
                for row in calls_log:
                    handle.write(json.dumps(row, ensure_ascii=False) + "\n")
            record["tokens"] = {
                "input": sum(c.get("input_tokens", 0) for c in calls_log),
                "output": sum(c.get("output_tokens", 0) for c in calls_log),
                "cache_read": sum(c.get("cache_read_tokens", 0) for c in calls_log),
                "cache_write": sum(c.get("cache_write_tokens", 0) for c in calls_log)}
            record["attempts_of_calls"] = len(calls_log)
            name = "record.json" if record["status"] != "stopped" else "record.partial.json"
            put(os.path.join(rep_dir, name), json.dumps(record, indent=2, ensure_ascii=False) + "\n")
        with self.failure_lock:
            if record["failure"] is not None and not record["status"] == "stopped":
                self.consecutive_failures += 1
                if self.consecutive_failures >= self.cfg.max_consecutive_failures \
                        and self.budget.stopped is None:
                    self.budget.stopped = GuardStop(
                        "failure_limit", "%d case runs failed in a row" % self.consecutive_failures)
            elif record["status"] == "complete":
                self.consecutive_failures = 0
        if stop:
            raise stop
        return record["status"]

    def _turns(self, case, rep_dir, ev, calls_log, record):
        # Save the files before anything is sent. The model gets the checked form only.
        checked = self.checked[case.name]
        first_message = self.first_message(case)
        put(os.path.join(rep_dir, "form.txt"), case.form_text())
        put(os.path.join(rep_dir, "form_check.txt"), checked.output)
        put(os.path.join(rep_dir, "checked_form.json"), checked.text)
        put(os.path.join(rep_dir, "turn1.sent.md"), first_message)
        ev.add("form_saved")
        msgs = [{"role": "user", "content": first_message}]

        # Turn 1: the questions, or the answer if there is no question.
        reply = self._call(rep_dir, ev, calls_log, 1, msgs, case.name)
        turn = record["turns"] = 1
        put(os.path.join(rep_dir, "turn1.response.md"), reply.text)
        self._accept(reply)
        blocks = find_blocks(reply.text)
        questions = one_block(reply.text, "questions") if "questions" in blocks else []
        if not isinstance(questions, list) or not all(isinstance(q, str) for q in questions):
            raise CaseFailure("bad_json:questions")
        if "answer" in blocks and questions:
            raise CaseFailure("answer_with_questions")  # it placed before the user could answer
        record["questions"] = len(questions)
        if "questions" in blocks:
            put(os.path.join(rep_dir, "questions.json"),
                json.dumps(questions, indent=2, ensure_ascii=False) + "\n")
            ev.add("questions_saved")
        if "questions" in blocks and "answer" not in blocks:
            if self.first_message_check:
                findings = self.first_message_check(reply.text, questions)
                record["first_message_findings"] = findings
                put(os.path.join(rep_dir, "first_message_findings.json"),
                    json.dumps(findings, indent=2, ensure_ascii=False) + "\n")
            # Turn 2: the user's reply, or the sentence that says no user is present.
            sent = case.reply_text if case.reply_text is not None else messages.NO_USER
            record["reply_sent"] = "fact_reply.md" if case.reply_text is not None else "no_user"
            put(os.path.join(rep_dir, "turn2.sent.md"), sent)
            ev.add("turn2_sent")
            msgs = msgs + [{"role": "assistant", "content": reply.text}, {"role": "user", "content": sent}]
            reply = self._call(rep_dir, ev, calls_log, 2, msgs, case.name)
            turn = record["turns"] = 2
            put(os.path.join(rep_dir, "turn2.response.md"), reply.text)
            self._accept(reply)
        answer = one_block(reply.text, "answer")
        if not isinstance(answer, dict):
            raise CaseFailure("bad_json:answer")
        put(os.path.join(rep_dir, "answer.json"), json.dumps(answer, indent=2, ensure_ascii=False) + "\n")
        code, output = self._run_check(rep_dir, "answer.json", "check.txt")
        ev.add("check_run", answer="answer.json", exit_code=code)
        if code not in (0, 1):
            raise CaseFailure("check_usage_error")
        record["first_pass"] = code == 0
        final_answer = "answer.json"
        if code == 1:
            # One correction round, at most (SKILL.md step 9).
            turn += 1
            correction = messages.CORRECTION + output
            put(os.path.join(rep_dir, "turn%d.sent.md" % turn), correction)
            msgs = msgs + [{"role": "assistant", "content": reply.text},
                           {"role": "user", "content": correction}]
            third = self._call(rep_dir, ev, calls_log, turn, msgs, case.name)
            record["turns"] = turn
            put(os.path.join(rep_dir, "turn%d.response.md" % turn), third.text)
            try:
                self._accept(third)
                fixed = one_block(third.text, "answer")
                if not isinstance(fixed, dict):
                    raise CaseFailure("bad_json:answer")
            except CaseFailure as problem:
                record["failure"] = "correction:" + problem.reason
                record["final_pass"] = False
                return
            put(os.path.join(rep_dir, "answer.corrected.json"),
                json.dumps(fixed, indent=2, ensure_ascii=False) + "\n")
            code2, _ = self._run_check(rep_dir, "answer.corrected.json", "check.corrected.txt")
            ev.add("check_run", answer="answer.corrected.json", exit_code=code2)
            if code2 not in (0, 1):
                raise CaseFailure("check_usage_error")
            record["final_pass"] = code2 == 0
            final_answer = "answer.corrected.json"
        else:
            record["final_pass"] = True
        self._compare(case, rep_dir, final_answer, record)

    def _compare(self, case, rep_dir, answer_name, record):
        if not case.expected_path:
            return
        compare = load_module(os.path.join(self.root, "scripts", "compare_case.py"), "compare_case")
        with open(os.path.join(rep_dir, answer_name), encoding="utf-8") as handle:
            answer = json.load(handle)
        with open(case.expected_path, encoding="utf-8") as handle:
            expected = json.load(handle)
        lines, bad = compare.compare(answer, expected)
        record["compare"] = {"answer": answer_name, "differences": bad, "lines": lines}

    # -- the whole run -------------------------------------------------------------

    def execute(self):
        """Run all cases. Return (exit code, summary)."""
        self.prepare()
        self.started_at = self.now()
        stop = None
        try:
            self._measure_context()
            tasks = []
            for name in self.case_names:
                case = cases_mod.load_case(self.root, name)
                for rep in range(1, self.repetitions + 1):
                    tasks.append((case, rep))
            self.tasks = tasks
            if self.cfg.concurrency == 1:
                for case, rep in tasks:
                    if self.budget.stopped:
                        break
                    self.run_case(case, rep)
            else:
                with ThreadPoolExecutor(max_workers=self.cfg.concurrency) as pool:
                    futures = [pool.submit(self._guarded, case, rep) for case, rep in tasks]
                    for future in futures:
                        future.result()
        except GuardStop as problem:
            stop = problem
        stop = stop or self.budget.stopped
        return stop

    def _guarded(self, case, rep):
        if self.budget.stopped:
            return None
        try:
            return self.run_case(case, rep)
        except GuardStop:
            return None

    def _measure_context(self):
        if "count_tokens" in self.adapter.capabilities:
            reservation = self.budget.reserve(0, 0)
            try:
                self.ctx_tokens = self.adapter.count_tokens(
                    self.system_text, [{"role": "user", "content": "x"}], self.cfg.call_timeout_s)
                self.ctx_tokens_source = "counted"
            except AdapterError:
                self.ctx_tokens = context.estimate_tokens(self.system_text)
                self.ctx_tokens_source = "estimated"
            self.budget.release(reservation)
        else:
            self.ctx_tokens = context.estimate_tokens(self.system_text)
            self.ctx_tokens_source = "estimated"
        self.budget.check_input_size(self.ctx_tokens)
