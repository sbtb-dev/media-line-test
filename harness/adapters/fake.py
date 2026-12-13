"""The fake adapter: fixed replies, for tests. It makes no network call.

Two ways to give it replies:
- script: a function (meta, messages) -> str or dict, set by a test.
- options["replies_dir"]: a folder with <case>/turn1.md, turn2.md, turn3.md.
  An optional <case>/turn1.json holds {"stop_reason", "input_tokens",
  "output_tokens", "error", "retry_after"}.

A dict reply can hold: text, stop_reason, input_tokens, output_tokens,
error (an AdapterError kind), message, retry_after, model_returned.
"""
import json
import os

from .base import Adapter, AdapterError, Reply


def estimate(text):
    return (len(text.encode("utf-8")) + 2) // 3


class FakeAdapter(Adapter):
    name = "fake"
    capabilities = frozenset(["cache", "count_tokens"])

    def __init__(self, options, api_key, model, transport=None, script=None):
        super().__init__(options, api_key, model, transport)
        self.script = script
        self.calls = []

    def count_tokens(self, system, messages, timeout):
        return estimate(system) + sum(estimate(m["content"]) for m in messages)

    def _scripted(self, meta, messages):
        if self.script is not None:
            return self.script(meta, messages)
        folder = self.options.get("replies_dir")
        if not folder:
            raise AdapterError("bad_request", "the fake adapter has no replies")
        base = os.path.join(folder, meta["case"], "turn%d" % meta["turn"])
        reply = {}
        if os.path.exists(base + ".json"):
            with open(base + ".json", encoding="utf-8") as handle:
                reply = json.load(handle)
        if os.path.exists(base + ".md"):
            with open(base + ".md", encoding="utf-8") as handle:
                reply["text"] = handle.read()
        if "text" not in reply and "error" not in reply:
            raise AdapterError("bad_request", "no scripted reply for %s turn %d" % (meta["case"], meta["turn"]))
        return reply

    def send(self, system, messages, sampling, max_tokens, timeout,
             cache_system=False, meta=None):
        meta = meta or {}
        self.calls.append({"meta": dict(meta), "messages": [dict(m) for m in messages],
                           "system": system, "sampling": dict(sampling),
                           "max_tokens": max_tokens, "cache_system": cache_system})
        reply = self._scripted(meta, messages)
        if isinstance(reply, str):
            reply = {"text": reply}
        if reply.get("error"):
            raise AdapterError(reply["error"], reply.get("message", "scripted error"),
                               status=reply.get("status"), retry_after=reply.get("retry_after"))
        text = reply["text"]
        in_tokens = reply.get("input_tokens")
        if in_tokens is None:
            in_tokens = estimate(system) + sum(estimate(m["content"]) for m in messages)
        out_tokens = reply.get("output_tokens")
        if out_tokens is None:
            out_tokens = min(estimate(text), max_tokens)
        return Reply(text, reply.get("stop_reason", "end_turn"), in_tokens, out_tokens,
                     model_returned=reply.get("model_returned", self.model + "-returned"),
                     sent_parameters={"model": self.model, "max_tokens": max_tokens,
                                      "sampling": dict(sampling), "cache_system": cache_system})
