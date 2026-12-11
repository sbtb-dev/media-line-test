"""Read and check the config. Every limit is required. No limit has a default that
allows a large run. The config holds no key: it names an environment variable."""
import json
import os

REQUIRED_INTS = ("max_calls", "max_output_tokens", "max_input_tokens", "token_budget",
                 "daily_token_limit", "max_consecutive_failures", "repetitions")
REQUIRED_NUMBERS = ("call_timeout_s", "run_time_limit_s")
HARD_CEILING_CALLS = 1000  # a config above this is refused as a mistake


class ConfigError(Exception):
    pass


class Config:
    def __init__(self, data):
        self.data = data
        for name in REQUIRED_INTS:
            value = data.get(name)
            if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
                raise ConfigError("config: '%s' is required and must be a positive integer" % name)
        for name in REQUIRED_NUMBERS:
            value = data.get(name)
            if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
                raise ConfigError("config: '%s' is required and must be a positive number" % name)
        if data["max_calls"] > HARD_CEILING_CALLS:
            raise ConfigError("config: 'max_calls' is above %d" % HARD_CEILING_CALLS)
        for name in ("vendor", "model"):
            if not isinstance(data.get(name), str) or not data[name].strip():
                raise ConfigError("config: '%s' is required" % name)
        self.vendor = data["vendor"]
        self.model = data["model"]
        self.api_key_env = data.get("api_key_env")
        # A command that prints the credential to its standard output, as a list. The
        # harness runs it once, with --execute only, and keeps the output in memory.
        self.credential_command = data.get("credential_command")
        if self.credential_command is not None and (
                not isinstance(self.credential_command, list) or not self.credential_command
                or not all(isinstance(x, str) for x in self.credential_command)):
            raise ConfigError("config: 'credential_command' must be a list of strings")
        if self.credential_command and self.api_key_env:
            raise ConfigError("config: set 'api_key_env' or 'credential_command', not both")
        self.adapter_options = dict(data.get("adapter_options") or {})
        self.sampling = dict(data.get("sampling") or {})
        for key in ("max_tokens", "model", "messages", "system"):
            if key in self.sampling:
                raise ConfigError("config: '%s' does not belong in 'sampling'" % key)
        for name in REQUIRED_INTS:
            setattr(self, name, data[name])
        for name in REQUIRED_NUMBERS:
            setattr(self, name, data[name])
        self.concurrency = data.get("concurrency", 1)
        if not isinstance(self.concurrency, int) or self.concurrency < 1:
            raise ConfigError("config: 'concurrency' must be 1 or more")
        self.use_cache = bool(data.get("use_cache", True))
        self.max_retries = 2  # fixed by the design: no more than 2
        self.retry_base_s = float(data.get("retry_base_s", 2.0))
        self.label = data.get("label", "run")
        self.case_lists = dict(data.get("case_lists") or {})
        self.case_list = data.get("case_list")
        money = data.get("money") or {}
        self.money_budget = money.get("budget")
        self.daily_money_limit = money.get("daily_limit")
        self.rates_file = money.get("rates_file")
        self.ledger_file = data.get("ledger_file", "harness/local/ledger.json")
        for name in ("money_budget", "daily_money_limit"):
            value = getattr(self, name)
            if value is not None and (not isinstance(value, (int, float)) or value <= 0):
                raise ConfigError("config: money '%s' must be a positive number" % name)

    def public(self):
        """The config as it goes into a record. It holds no key."""
        keep = dict(self.data)
        keep.pop("api_key", None)
        return keep


def load(path):
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as problem:
        raise ConfigError("cannot read the config %s (%s)" % (path, problem))
    if not isinstance(data, dict):
        raise ConfigError("the config must be a JSON object")
    if "api_key" in data:
        raise ConfigError("config: do not put a key in the config. Name an environment variable in 'api_key_env'.")
    return Config(data)


def read_rates(path, root):
    if not path:
        return None
    full = path if os.path.isabs(path) else os.path.join(root, path)
    try:
        with open(full, encoding="utf-8") as handle:
            rates = json.load(handle)
    except (OSError, ValueError) as problem:
        raise ConfigError("cannot read the rates file %s (%s)" % (full, problem))
    for name in ("input_per_mtok", "output_per_mtok"):
        if not isinstance(rates.get(name), (int, float)):
            raise ConfigError("rates file: '%s' is required" % name)
    return rates
