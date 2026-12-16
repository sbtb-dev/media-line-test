"""Helpers for the harness tests. No test makes a network call."""
import datetime
import json
import os
import shutil
import tempfile

from harness import cases as cases_mod, config as config_mod
from harness.adapters.fake import FakeAdapter
from harness.guards import Ledger
from harness.runner import Runner

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIXTURES = os.path.join(ROOT, "tests", "check_fixtures", "pass")
# The harness must never send these two.
SELLER_TEXT = "We sell a hub that only the seller would describe in this way."
HELPER_REPLY = "Your reading is right."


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
        offer = fixture("pass_form_offer.json")
        line = fixture("pass_form_label_units.json")
        self.offer_form = "\n".join(offer["_form"]) + "\n"
        with open(os.path.join(ROOT, *line["_form"].split("/")), encoding="utf-8") as handle:
            self.line_form = handle.read()
        cases = os.path.join(self.root, "tests", "cases")
        os.makedirs(os.path.join(cases, "fx-offer"))
        for name, text in (("fx-offer/input.md", "# Input: a test offer\n\n%s\n" % SELLER_TEXT),
                           ("fx-offer/reply.md", "# Reply\n\n%s\n" % HELPER_REPLY),
                           ("fx-offer/form.txt", self.offer_form),
                           ("fx-line.md", "# A test line\n\n**Type:** Proposed line\n\n## Input\n\n> %s\n\n"
                            "## Expected result\n\nNone.\n" % SELLER_TEXT),
                           ("fx-line.form.txt", self.line_form)):
            with open(os.path.join(cases, *name.split("/")), "w", encoding="utf-8") as handle:
                handle.write(text)
        self.offer_answer = self.filled(offer, "fx-offer")
        self.line_answer = self.filled(line, "fx-line")
        self.runs = os.path.join(self.dir, "runs")
        self.run_dir = os.path.join(self.runs, "2026-12-11-v%s-test" % version())
        self.ledger_path = os.path.join(self.dir, "ledger.json")
        self.sleeps = []
        self.ticks = [0.0]

    def filled(self, answer, case):
        """A fixture as a real answer: with the version and the hash of its form."""
        answer = {k: v for k, v in answer.items() if not k.startswith("_")}
        checked = cases_mod.check_form(self.root, cases_mod.load_case(self.root, case))
        return dict(answer, version=version(), form_sha256=checked.sha)

    # scripted replies --------------------------------------------------------

    def good(self, meta, messages, fail_first=False, fail_always=False, ask=True):
        """Turn 1 asks one question, unless ask is False. Then comes the answer."""
        if ask and meta["turn"] == 1:
            return block("questions", ["Who counts?"])
        answer = self.offer_answer if meta["case"] == "fx-offer" else self.line_answer
        first_answer = meta["turn"] == (2 if ask else 1)
        bad = fail_always or (fail_first and first_answer)
        return block("answer", dict(answer, version="0.0.0") if bad else answer)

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
