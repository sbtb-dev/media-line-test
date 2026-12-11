"""The adapter interface. The core of the harness knows only this surface."""


class AdapterError(Exception):
    """A failed call. `kind` is one of:
    rate_limit, server, network   the harness can retry these
    bad_request                   the vendor refused the request (a value, a field)
    auth, http_error, not_implemented   the harness cannot retry these
    """

    def __init__(self, kind, message, status=None, retry_after=None):
        super().__init__(message)
        self.kind = kind
        self.status = status
        self.retry_after = retry_after


RETRYABLE = ("rate_limit", "server", "network")


class Reply:
    """What an adapter returns for one call."""

    def __init__(self, text, stop_reason, input_tokens, output_tokens,
                 cache_read_tokens=0, cache_write_tokens=0, model_returned=None,
                 sent_parameters=None, request_id=None):
        self.text = text
        self.stop_reason = stop_reason
        self.input_tokens = int(input_tokens or 0)
        self.output_tokens = int(output_tokens or 0)
        self.cache_read_tokens = int(cache_read_tokens or 0)
        self.cache_write_tokens = int(cache_write_tokens or 0)
        self.model_returned = model_returned
        self.sent_parameters = sent_parameters or {}
        self.request_id = request_id

    @property
    def total_tokens(self):
        return (self.input_tokens + self.cache_read_tokens + self.cache_write_tokens
                + self.output_tokens)


class Adapter:
    """One vendor. A new adapter must:

    1. Set `name` and `capabilities`. Capabilities are optional: "cache" (it can
       cache the system text) and "count_tokens" (it can count tokens before a call).
    2. Implement send(). It sends the system text and the list of messages, with
       the model, `max_tokens`, and the sampling values from the config. It returns
       a Reply: the text, the stop reason, the token counts that the vendor
       reports, and the model identifier that the vendor returns.
    3. Raise AdapterError with the right `kind` for each failure. Never put the API
       key in an error message.
    4. Implement count_tokens() if it declares "count_tokens".

    The messages are a list of {"role": "user" | "assistant", "content": str}.
    """

    name = ""
    capabilities = frozenset()

    def __init__(self, options, api_key, model, transport=None):
        self.options = dict(options or {})
        self._api_key = api_key
        self.model = model
        self.transport = transport

    def __repr__(self):
        return "<%s adapter, model %s>" % (self.name, self.model)

    def send(self, system, messages, sampling, max_tokens, timeout,
             cache_system=False, meta=None):
        raise NotImplementedError

    def count_tokens(self, system, messages, timeout):
        raise AdapterError("not_implemented", "this adapter cannot count tokens")

    def redact(self, text):
        """Remove the key from any text that may be stored."""
        text = str(text)
        if self._api_key:
            text = text.replace(self._api_key, "[key removed]")
        return text
