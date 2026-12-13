"""The adapter for the Anthropic Messages API, over urllib.

Source of the request and response fields: the vendor's API reference, read on
2026-12-11 (POST /v1/messages and POST /v1/messages/count_tokens).
- Headers: Content-Type, x-api-key, anthropic-version. anthropic-beta is optional.
  With adapter_options.auth_scheme "bearer", the credential is a sign-in token, and the
  adapter sends Authorization: Bearer <token> instead of x-api-key (the same reference:
  "for raw HTTP with an OAuth token, use Authorization: Bearer, not x-api-key").
- Request: model, max_tokens, messages, system. The system text can be a list of
  blocks. A block can hold cache_control {"type": "ephemeral"}.
- Response: content (a list of blocks, text blocks have type "text"), stop_reason,
  model, id, usage {input_tokens, output_tokens, cache_creation_input_tokens,
  cache_read_input_tokens}.
- Error body: {"type": "error", "error": {"type", "message"}}. Status 429 is a
  rate limit. Status 500, 504, and 529 are server errors. The header retry-after
  gives the wait in seconds.
- On the API version 2026-10-21, a request with temperature, top_p, or top_k
  returns a 400, on every model. The harness sends only what the config holds.
  If the vendor refuses a value, the harness records that and stops.

The model identifier, the API version, and the key come from the config. None is
in this file, except the default base URL.
"""
import json
import socket
import urllib.error
import urllib.request

from .base import Adapter, AdapterError, Reply

DEFAULT_BASE_URL = "https://api.anthropic.com"


def _retry_after(headers):
    value = headers.get("retry-after") if headers else None
    try:
        return max(0.0, float(value)) if value is not None else None
    except ValueError:
        return None


class AnthropicAdapter(Adapter):
    name = "anthropic"
    capabilities = frozenset(["cache", "count_tokens"])

    def __init__(self, options, api_key, model, transport=None):
        super().__init__(options, api_key, model, transport)
        if not api_key:
            raise AdapterError("auth", "no API key. Set the environment variable that the config names.")
        if not self.options.get("api_version"):
            raise AdapterError("bad_request", "adapter_options.api_version is required")
        self.scheme = self.options.get("auth_scheme", "x-api-key")
        if self.scheme not in ("x-api-key", "bearer"):
            raise AdapterError("bad_request", "adapter_options.auth_scheme must be 'x-api-key' or 'bearer'")
        self.base_url = self.options.get("base_url", DEFAULT_BASE_URL).rstrip("/")

    # -- HTTP --------------------------------------------------------------

    def _headers(self):
        headers = {"Content-Type": "application/json", "anthropic-version": str(self.options["api_version"])}
        if self.scheme == "bearer":
            headers["Authorization"] = "Bearer " + self._api_key
        else:
            headers["x-api-key"] = self._api_key
        betas = self.options.get("betas") or []
        if betas:
            headers["anthropic-beta"] = ",".join(betas)
        return headers

    def _post(self, path, body, timeout):
        data = json.dumps(body).encode("utf-8")
        request = urllib.request.Request(self.base_url + path, data=data, method="POST",
                                         headers=self._headers())
        opener = self.transport or urllib.request.urlopen
        try:
            with opener(request, timeout=timeout) as response:
                payload = response.read()
                headers = {k.lower(): v for k, v in response.headers.items()}
        except urllib.error.HTTPError as problem:
            raise self._http_error(problem)
        except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError, OSError) as problem:
            raise AdapterError("network", self.redact("network error: %s" % problem))
        try:
            return json.loads(payload.decode("utf-8")), headers
        except ValueError:
            raise AdapterError("server", "the response is not JSON")

    def _http_error(self, problem):
        status = problem.code
        try:
            body = json.loads(problem.read().decode("utf-8"))
            detail = body.get("error", {})
            kind_text, message = detail.get("type", ""), detail.get("message", "")
        except (ValueError, AttributeError, OSError):
            kind_text, message = "", ""
        text = self.redact("HTTP %d %s: %s" % (status, kind_text, message)).strip()
        headers = {k.lower(): v for k, v in (problem.headers.items() if problem.headers else [])}
        if status == 429:
            return AdapterError("rate_limit", text, status, _retry_after(headers))
        if status in (500, 502, 503, 504, 529):
            return AdapterError("server", text, status, _retry_after(headers))
        if status == 400:
            return AdapterError("bad_request", text, status)
        if status in (401, 403):
            return AdapterError("auth", text, status)
        return AdapterError("http_error", text, status)

    # -- The surface -------------------------------------------------------

    def _body(self, system, messages, max_tokens, sampling, cache_system):
        body = {"model": self.model, "max_tokens": max_tokens,
                "messages": [{"role": m["role"], "content": m["content"]} for m in messages]}
        block = {"type": "text", "text": system}
        if cache_system:
            block["cache_control"] = {"type": "ephemeral"}
        body["system"] = [block]
        for key, value in sampling.items():
            body[key] = value
        return body

    def send(self, system, messages, sampling, max_tokens, timeout,
             cache_system=False, meta=None):
        body = self._body(system, messages, max_tokens, sampling, cache_system)
        data, _ = self._post("/v1/messages", body, timeout)
        if not isinstance(data, dict) or "content" not in data:
            raise AdapterError("server", "the response has no content")
        text = "".join(b.get("text", "") for b in data["content"]
                       if isinstance(b, dict) and b.get("type") == "text")
        usage = data.get("usage") or {}
        sent = {k: v for k, v in body.items() if k not in ("messages", "system")}
        sent["cache_system"] = bool(cache_system)
        return Reply(text, data.get("stop_reason"), usage.get("input_tokens"),
                     usage.get("output_tokens"), usage.get("cache_read_input_tokens"),
                     usage.get("cache_creation_input_tokens"), data.get("model"),
                     sent, data.get("id"))

    def count_tokens(self, system, messages, timeout):
        body = {"model": self.model, "system": system,
                "messages": [{"role": m["role"], "content": m["content"]} for m in messages]}
        data, _ = self._post("/v1/messages/count_tokens", body, timeout)
        if not isinstance(data, dict) or not isinstance(data.get("input_tokens"), int):
            raise AdapterError("server", "the token count response has no input_tokens")
        return data["input_tokens"]
