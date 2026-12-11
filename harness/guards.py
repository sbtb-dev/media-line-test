"""The hard limits. When a limit is reached, the harness raises GuardStop. It does
not go on."""
import json
import os
import threading


class GuardStop(Exception):
    def __init__(self, reason, detail=""):
        super().__init__("%s%s" % (reason, (": " + detail) if detail else ""))
        self.reason = reason
        self.detail = detail


class Ledger:
    """A local file with the totals of each day. It is across runs."""

    def __init__(self, path, today):
        self.path = path
        self.today = today  # a function that returns "YYYY-MM-DD"
        self.lock = threading.Lock()
        self.data = {}
        if path and os.path.exists(path):
            try:
                with open(path, encoding="utf-8") as handle:
                    self.data = json.load(handle)
            except (OSError, ValueError):
                raise GuardStop("ledger", "cannot read the ledger file %s. Fix or remove it." % path)

    def day(self):
        return self.data.setdefault(self.today(), {"calls": 0, "tokens": 0, "cost": 0.0})

    def totals(self):
        with self.lock:
            return dict(self.day())

    def add(self, tokens, cost, calls=1):
        with self.lock:
            day = self.day()
            day["calls"] += calls
            day["tokens"] += tokens
            day["cost"] = round(day["cost"] + cost, 6)
            self._save()

    def _save(self):
        if not self.path:
            return
        os.makedirs(os.path.dirname(self.path) or ".", exist_ok=True)
        temp = self.path + ".tmp"
        with open(temp, "w", encoding="utf-8") as handle:
            json.dump(self.data, handle, indent=2, sort_keys=True)
        os.replace(temp, self.path)


class Budget:
    """Counts calls, tokens, money, and time. reserve() runs before each call, with
    the highest possible cost of that call. settle() runs after it."""

    def __init__(self, cfg, ledger, rates, clock):
        self.cfg = cfg
        self.ledger = ledger
        self.rates = rates
        self.clock = clock
        self.started = clock()
        self.lock = threading.Lock()
        self.calls = 0
        self.tokens = 0
        self.reserved = 0
        self.cost = 0.0
        self.reserved_cost = 0.0
        self.stopped = None  # a GuardStop, once one fires

    # -- helpers -----------------------------------------------------------

    def elapsed(self):
        return self.clock() - self.started

    def remaining_time(self):
        return self.cfg.run_time_limit_s - self.elapsed()

    def _price(self, input_tokens, output_tokens, cache_read=0, cache_write=0):
        if not self.rates:
            return 0.0
        r = self.rates
        in_rate = r["input_per_mtok"]
        return (input_tokens * in_rate
                + cache_read * r.get("cache_read_per_mtok", in_rate)
                + cache_write * r.get("cache_write_per_mtok", in_rate)
                + output_tokens * r["output_per_mtok"]) / 1e6

    def _worst_input_rate(self):
        r = self.rates
        return max(r["input_per_mtok"], r.get("cache_write_per_mtok", 0), r.get("cache_read_per_mtok", 0))

    def stop(self, reason, detail=""):
        err = GuardStop(reason, detail)
        if self.stopped is None:
            self.stopped = err
        raise err

    # -- the guards --------------------------------------------------------

    def reserve(self, est_input, max_output):
        with self.lock:
            if self.stopped:
                raise self.stopped
            if self.elapsed() >= self.cfg.run_time_limit_s:
                self.stop("run_time", "the run reached %s seconds" % self.cfg.run_time_limit_s)
            if self.calls + 1 > self.cfg.max_calls:
                self.stop("max_calls", "the run reached %d calls" % self.cfg.max_calls)
            need = est_input + max_output
            if self.tokens + self.reserved + need > self.cfg.token_budget:
                self.stop("token_budget", "the next call could take the run above %d tokens"
                          % self.cfg.token_budget)
            day = self.ledger.totals()
            if day["tokens"] + self.reserved + need > self.cfg.daily_token_limit:
                self.stop("daily_token_limit", "the next call could take today above %d tokens"
                          % self.cfg.daily_token_limit)
            if self.rates:
                worst = (est_input * self._worst_input_rate() + max_output * self.rates["output_per_mtok"]) / 1e6
                if self.cfg.money_budget is not None and \
                        self.cost + self.reserved_cost + worst > self.cfg.money_budget:
                    self.stop("money_budget", "the next call could take the run above the money budget")
                if self.cfg.daily_money_limit is not None and \
                        day["cost"] + self.reserved_cost + worst > self.cfg.daily_money_limit:
                    self.stop("daily_money_limit", "the next call could take today above the daily money limit")
            else:
                worst = 0.0
            self.calls += 1
            self.reserved += need
            self.reserved_cost += worst
            return (need, worst)

    def release(self, reservation):
        """A call failed and used no tokens that we know of."""
        need, worst = reservation
        with self.lock:
            self.reserved -= need
            self.reserved_cost -= worst
        self.ledger.add(0, 0.0)

    def settle(self, reservation, reply):
        need, worst = reservation
        cost = self._price(reply.input_tokens, reply.output_tokens,
                           reply.cache_read_tokens, reply.cache_write_tokens)
        with self.lock:
            self.reserved -= need
            self.reserved_cost -= worst
            self.tokens += reply.total_tokens
            self.cost += cost
        self.ledger.add(reply.total_tokens, cost)

    def check_input_size(self, tokens):
        if tokens > self.cfg.max_input_tokens:
            self.stop("input_size", "the context is %d tokens. The limit is %d."
                      % (tokens, self.cfg.max_input_tokens))
