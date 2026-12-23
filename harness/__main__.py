"""Command line: python3 -m harness [options]

Without --execute, this prints the plan and makes no call.
Exit codes: 0 done, 2 a config or usage error, 3 a limit stopped the run.
"""
import argparse
import datetime
import os
import sys

from . import cases as cases_mod, config as config_mod, context
from .adapters import get_adapter_class
from .adapters.base import AdapterError
from .guards import GuardStop, Ledger
from .records import write_run_records
from .runner import Runner

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_CONFIG = os.path.join("harness", "local", "config.json")


def parse_args(argv):
    p = argparse.ArgumentParser(prog="python3 -m harness", description=__doc__.splitlines()[0])
    p.add_argument("--config", default=DEFAULT_CONFIG, help="path of the config (default %s)" % DEFAULT_CONFIG)
    p.add_argument("--list", dest="case_list", help="name of a case list in the config, such as smoke")
    p.add_argument("--cases", help="case names, separated by commas. It replaces the list.")
    p.add_argument("--model", help="model identifier. It replaces the one in the config.")
    p.add_argument("--repetitions", type=int, help="repetitions of each case")
    p.add_argument("--label", help="label of the run folder")
    p.add_argument("--execute", action="store_true", help="make the calls. Without it the harness only prints the plan.")
    p.add_argument("--resume", metavar="FOLDER", help="name of an existing run folder in tests/runs/. Done case runs are skipped.")
    p.add_argument("--force-new", action="store_true", help="write to a new folder, even if the folder of this run exists")
    p.add_argument("--runs-dir", default=os.path.join("tests", "runs"), help=argparse.SUPPRESS)
    return p.parse_args(argv)


def pick_cases(cfg, args, root):
    if args.cases:
        names = [n.strip() for n in args.cases.split(",") if n.strip()]
    else:
        wanted = args.case_list or cfg.case_list
        if not wanted:
            raise config_mod.ConfigError("name a case list (--list) or give cases (--cases)")
        if wanted not in cfg.case_lists:
            raise config_mod.ConfigError("no case list named %r in the config" % wanted)
        names = cfg.case_lists[wanted]
    for name in names:
        # CaseError if the case does not exist, or has no form, or has a bad form.
        cases_mod.check_form(root, cases_mod.load_case(root, name))
    return names


def first_message_checker(root):
    """The check of the first message (scripts/check_first_message.py), as a function.
    It reports findings. It does not change the result of check.py."""
    from .runner import load_module
    module = load_module(os.path.join(root, "scripts", "check_first_message.py"), "check_first_message")
    names = module.line_names(module.load_data(os.path.join(root, "data", "mapping.yaml")))

    def check(text, questions):
        return module.check(text, questions, names)
    return check


def folder_name(now, version, label):
    return "%s-v%s-%s" % (now.strftime("%Y-%m-%d"), version, label)


def run_credential_command(command):
    """Run the command that prints the credential. Return its output. The output goes
    only to memory: it is not printed, and it is in no error message."""
    import subprocess
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        raise config_mod.ConfigError("cannot run the credential command %r" % command[0])
    secret = result.stdout.strip()
    if result.returncode != 0 or not secret:
        raise config_mod.ConfigError("the credential command %r gave no credential (exit code %d)"
                                     % (command[0], result.returncode))
    return secret


def main(argv=None, adapter_factory=None, now=None, root=None, credential_runner=None):
    root = root or ROOT
    args = parse_args(argv if argv is not None else sys.argv[1:])
    now = now or (lambda: datetime.datetime.now(datetime.timezone.utc))
    try:
        cfg_path = args.config if os.path.isabs(args.config) else os.path.join(root, args.config)
        cfg = config_mod.load(cfg_path)
        if args.model:
            cfg.model = args.model
        if args.repetitions:
            cfg.repetitions = args.repetitions
        label = args.label or cfg.label
        names = pick_cases(cfg, args, root)
        with open(os.path.join(root, "VERSION"), encoding="utf-8") as handle:
            version = handle.read().strip()
        runs = os.path.join(root, args.runs_dir)
        folder = args.resume or folder_name(now(), version, label)
        if args.force_new:
            base, n = folder, 2
            while os.path.exists(os.path.join(runs, folder)):
                folder = "%s-%d" % (base, n)
                n += 1
        run_dir = os.path.join(runs, folder)
        if args.resume and (os.path.basename(folder) != folder or not os.path.isdir(run_dir)):
            raise config_mod.ConfigError("--resume needs the name of a folder in %s, without a path. "
                                         "There is no such folder: %s" % (args.runs_dir, folder))
        rates = config_mod.read_rates(cfg.rates_file, root) if (cfg.rates_file and os.path.exists(
            os.path.join(root, cfg.rates_file) if not os.path.isabs(cfg.rates_file) else cfg.rates_file)) else None
        if (cfg.money_budget is not None or cfg.daily_money_limit is not None) and rates is None:
            raise config_mod.ConfigError("a money limit is set, but the rates file is missing. "
                                         "Put your rates in a local file that git ignores.")
        ledger_path = cfg.ledger_file if os.path.isabs(cfg.ledger_file) else os.path.join(root, cfg.ledger_file)
        ledger = Ledger(ledger_path, lambda: now().strftime("%Y-%m-%d"))

        if adapter_factory is None:
            key = os.environ.get(cfg.api_key_env) if cfg.api_key_env else None
            if args.execute and cfg.credential_command:
                key = (credential_runner or run_credential_command)(cfg.credential_command)
            elif args.execute and cfg.vendor != "fake" and not key:
                raise config_mod.ConfigError("the environment variable %r holds no key" % cfg.api_key_env)
            if args.execute and cfg.model.startswith("SET-"):
                raise config_mod.ConfigError("set the model identifier: it is a placeholder")
            adapter = None
            if args.execute:
                adapter = get_adapter_class(cfg.vendor)(cfg.adapter_options, key, cfg.model)
        else:
            adapter = adapter_factory(cfg)
        runner = Runner(cfg, root, adapter, names, run_dir, ledger=ledger, rates=rates,
                        repetitions=cfg.repetitions, now=now,
                        first_message_check=first_message_checker(root)
                        if os.path.exists(os.path.join(root, "scripts", "check_first_message.py")) else None)
        if os.path.exists(run_dir) and not args.resume and not args.force_new and args.execute:
            print("The folder %s exists. It will be resumed: done case runs are skipped." % folder)
    except (config_mod.ConfigError, cases_mod.CaseError, AdapterError, ValueError, GuardStop) as problem:
        print("error: %s" % problem, file=sys.stderr)
        return 2

    if not args.execute:
        return print_plan(runner, cfg, folder, ledger, cfg_path, rates)

    from .adapters.base import Adapter  # noqa: F401
    started = now()
    stop = runner.execute()
    ended = now()
    stamp_name = write_run_records(runner, version, started, ended, stop, run_dir, label)
    print("Calls: %d. Tokens: %d. Folder: %s. Stamp: %s." % (
        runner.budget.calls, runner.budget.tokens, os.path.relpath(run_dir, root), stamp_name))
    if stop:
        print("STOPPED at a limit: %s" % stop, file=sys.stderr)
        return 3
    return 0


def print_plan(runner, cfg, folder, ledger, cfg_path, rates):
    plan = runner.plan()
    day = ledger.totals()
    say = print
    say("Plan (dry run). The harness makes no call and writes no file.")
    say("")
    say("Config:        %s" % os.path.relpath(cfg_path, runner.root))
    say("Vendor:        %s" % cfg.vendor)
    say("Model:         %s" % cfg.model)
    say("Sampling:      %s" % (cfg.sampling or "none (the vendor's defaults)"))
    say("Output folder: tests/runs/%s" % folder)
    say("")
    say("Cases (%d), models (%d), repetitions (%d):" % (len(plan["cases"]), plan["models"], plan["repetitions"]))
    for row in plan["cases"]:
        say("  - %-40s %-13s reply: %-3s input about %d tokens" % (
            row["case"], row["type"], "yes" if row["has_reply"] else "no", row["input_tokens_estimate"]))
    say("")
    say("Case runs:                    %d" % plan["case_runs"])
    with_retries = plan["calls_highest"] * (1 + cfg.max_retries) + 1
    say("Highest number of calls:      %d (3 for each case run: turn 1, turn 2, one correction; plus 1 to count the context)"
        % (plan["calls_highest"] + 1))
    say("  with every call retried:    %d (up to %d retries for each call. A retry counts as a call.)"
        % (with_retries, cfg.max_retries))
    say("Limit on calls (config):      %d  %s" % (cfg.max_calls, "OK" if with_retries <= cfg.max_calls else (
        "BELOW THE HIGHEST NUMBER WITH RETRIES: the run would stop at the limit" if plan["calls_highest"] + 1 > cfg.max_calls
        else "above the highest number without retries. Retries could reach the limit.")))
    say("Context (estimate):           about %d tokens. Limit: %d." % (plan["context_tokens_estimate"], cfg.max_input_tokens))
    say("Highest number of tokens:     about %d (input plus output, an estimate at 3 bytes for each token, "
        "with every output at the limit of %d)" % (plan["tokens_highest"], cfg.max_output_tokens))
    say("Token budget of the run:      %d  %s" % (cfg.token_budget, "OK" if plan["tokens_highest"] <= cfg.token_budget
                                                  else "BELOW THE HIGHEST NUMBER: the run would stop at the limit"))
    say("Daily token limit:            %d. Used today (ledger): %d." % (cfg.daily_token_limit, day["tokens"]))
    say("Time: %s s for each call, %s s for the run. Failures in a row before a stop: %d. Concurrency: %d."
        % (cfg.call_timeout_s, cfg.run_time_limit_s, cfg.max_consecutive_failures, cfg.concurrency))
    if rates and cfg.money_budget is not None:
        worst = plan["tokens_highest"] / 1e6 * max(rates["input_per_mtok"], rates["output_per_mtok"])
        say("Money budget:                 %s. Highest cost, at the dearer rate for all tokens: %.2f." % (cfg.money_budget, worst))
    else:
        say("Money budget:                 not set")
    say("")
    say("To start the run, add --execute. Nothing has been sent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
