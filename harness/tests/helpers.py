"""Helpers for the harness tests. No test makes a network call."""
import datetime
import json
import os
import shutil
import tempfile

from harness import config as config_mod
from harness.adapters.fake import FakeAdapter
from harness.guards import Ledger
from harness.runner import Runner

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIXTURES = os.path.join(ROOT, "tests", "check_fixtures", "pass")


def fixture(name):
    with open(os.path.join(FIXTURES, name), encoding="utf-8") as handle:
        return json.load(handle)


def version():
    with open(os.path.join(ROOT, "VERSION"), encoding="utf-8") as handle:
        return handle.read().strip()


def block(label, data):
    return "Some words.\n\n```json %s\n%s\n```\n" % (label, json.dumps(data, indent=2))


def base_config(**over):
    data = {"vendor": "fake", "model": "fake-model", "api_key_env": "HARNESS_TEST_KEY",
            "adapter_options": {}, "sampling": {"temperature": 0.3},
            "max_output_tokens": 500, "max_input_tokens": 1000000, "max_calls": 100,
            "token_budget": 10000000, "daily_token_limit": 100000000,
            "call_timeout_s": 30, "run_time_limit_s": 1000, "max_consecutive_failures": 5,
            "concurrency": 1, "repetitions": 1, "retry_base_s": 1.0, "label": "test",
            "case_lists": {"all": ["fx-offer", "fx-line"]}, "case_list": "all"}
    data.update(over)
    return config_mod.Config(data)


class World:
    """A temporary root with a copy of the skill, the check script, and two cases."""

    def __init__(self, test):
        self.dir = tempfile.mkdtemp(prefix="harness-test-")
        test.addCleanup(shutil.rmtree, self.dir, True)
        self.root = os.path.join(self.dir, "root")
        shutil.copytree(os.path.join(ROOT, "skill"), os.path.join(self.root, "skill"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        os.makedirs(os.path.join(self.root, "scripts"))
        for name in ("compare_case.py", "check_first_message.py"):
            shutil.copy(os.path.join(ROOT, "scripts", name), os.path.join(self.root, "scripts"))
        os.makedirs(os.path.join(self.root, "data"))
        shutil.copy(os.path.join(ROOT, "data", "mapping.yaml"), os.path.join(self.root, "data"))
        with open(os.path.join(self.root, "VERSION"), "w") as handle:
            handle.write(version() + "\n")
        offer = fixture("pass_reading_confirmed.json")
        line = fixture("pass_split_proposed_line_no_source.json")
        self.offer_input = offer["_input"]
        self.reading = offer["_reading"]
        self.offer_answer = {k: v for k, v in offer.items() if not k.startswith("_")}
        self.offer_answer["version"] = version()
        self.line_input = line["_input"]
        self.line_answer = {k: v for k, v in line.items() if not k.startswith("_")}
        self.line_answer["version"] = version()
        cases = os.path.join(self.root, "tests", "cases")
        os.makedirs(os.path.join(cases, "fx-offer"))
        with open(os.path.join(cases, "fx-offer", "input.md"), "w") as handle:
            handle.write("# Input: a test offer\n\n" + self.offer_input + "\n")
        with open(os.path.join(cases, "fx-line.md"), "w") as handle:
            handle.write("# A test line\n\n**Type:** Proposed line\n\n## Input\n\n> %s\n\n## Expected result\n\nNone.\n"
                         % self.line_input)
        self.runs = os.path.join(self.dir, "runs")
        self.run_dir = os.path.join(self.runs, "2026-12-11-v%s-test" % version())
        self.ledger_path = os.path.join(self.dir, "ledger.json")
        self.sleeps = []
        self.ticks = [0.0]

    # scripted replies --------------------------------------------------------

    def good(self, meta, messages, fail_first=False, fail_always=False):
        case, turn = meta["case"], meta["turn"]
        offer = case == "fx-offer"
        answer = self.offer_answer if offer else self.line_answer
        if turn == 1:
            text = block("questions", ["Who pays?"])
            return (block("reading", self.reading) + text) if offer else text
        bad = dict(answer, version="0.0.0")
        if turn == 2:
            return block("answer", bad if (fail_first or fail_always) else answer)
        return block("answer", bad if fail_always else answer)

    def runner(self, script=None, cases=("fx-offer", "fx-line"), clock=None, rates=None,
               ledger_tokens=0, adapter=None, **over):
        cfg = base_config(**over)
        script = script or self.good
        self.adapter = adapter or FakeAdapter({}, os.environ.get("HARNESS_TEST_KEY"), cfg.model, script=script)
        now = lambda: datetime.datetime(2026, 12, 11, 12, 0, tzinfo=datetime.timezone.utc)
        ledger = Ledger(self.ledger_path, lambda: "2026-12-11")
        if ledger_tokens:
            ledger.add(ledger_tokens, 0.0)
        return Runner(cfg, self.root, self.adapter, cases, self.run_dir, ledger=ledger, rates=rates,
                      clock=clock or (lambda: self.ticks[0]), sleep=self.sleeps.append, now=now)

    def records(self):
        out = []
        base = os.path.join(self.run_dir, "harness")
        for case in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            for rep in sorted(os.listdir(os.path.join(base, case))):
                for name in ("record.json", "record.partial.json"):
                    path = os.path.join(base, case, rep, name)
                    if os.path.exists(path):
                        with open(path) as handle:
                            out.append(json.load(handle))
        return out

    def all_text(self):
        parts = []
        for folder, _, files in os.walk(self.dir):
            for name in files:
                with open(os.path.join(folder, name), encoding="utf-8", errors="replace") as handle:
                    parts.append(handle.read())
        return "\n".join(parts)
