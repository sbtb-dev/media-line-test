"""Tests of the Anthropic adapter. A fake transport stands in for the network.
No test makes a network call."""
import io
import json
import unittest
import urllib.error

from harness.adapters.anthropic import AnthropicAdapter
from harness.adapters.base import AdapterError

KEY = "sk-ant-test-SECRET-1234"


class Response:
    def __init__(self, body, headers=None):
        self.body = json.dumps(body).encode("utf-8")
        self.headers = headers or {}

    def read(self):
        return self.body

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class Transport:
    def __init__(self, result):
        self.result = result
        self.requests = []

    def __call__(self, request, timeout):
        self.requests.append((request, timeout))
        if isinstance(self.result, Exception):
            raise self.result
        return self.result


def adapter(transport, **options):
    opts = {"api_version": "2026-10-21"}
    opts.update(options)
    return AnthropicAdapter(opts, KEY, "model-from-config", transport=transport)


OK = {"id": "msg_1", "type": "message", "model": "model-returned", "stop_reason": "end_turn",
      "content": [{"type": "thinking", "thinking": ""}, {"type": "text", "text": "Hello"},
                  {"type": "text", "text": " there"}],
      "usage": {"input_tokens": 10, "output_tokens": 4, "cache_creation_input_tokens": 7,
                "cache_read_input_tokens": 3}}


def http_error(code, body, headers=None):
    return urllib.error.HTTPError("https://x", code, "msg", headers or {},
                                  io.BytesIO(json.dumps(body).encode("utf-8")))


class Request(unittest.TestCase):
    def test_request_shape(self):
        t = Transport(Response(OK))
        a = adapter(t, betas=["b-1", "b-2"])
        a.send("SYSTEM", [{"role": "user", "content": "hi"}], {"thinking": {"type": "adaptive"}},
               300, 12, cache_system=True)
        request, timeout = t.requests[0]
        self.assertEqual(request.full_url, "https://api.anthropic.com/v1/messages")
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(timeout, 12)
        headers = {k.lower(): v for k, v in request.header_items()}
        self.assertEqual(headers["x-api-key"], KEY)
        self.assertEqual(headers["anthropic-version"], "2026-10-21")
        self.assertEqual(headers["content-type"], "application/json")
        self.assertEqual(headers["anthropic-beta"], "b-1,b-2")
        body = json.loads(request.data)
        self.assertEqual(body["model"], "model-from-config")
        self.assertEqual(body["max_tokens"], 300)
        self.assertEqual(body["messages"], [{"role": "user", "content": "hi"}])
        self.assertEqual(body["system"], [{"type": "text", "text": "SYSTEM", "cache_control": {"type": "ephemeral"}}])
        self.assertEqual(body["thinking"], {"type": "adaptive"})
        self.assertNotIn(KEY, request.data.decode())

    def test_no_cache_marker_when_not_asked(self):
        t = Transport(Response(OK))
        adapter(t).send("S", [{"role": "user", "content": "x"}], {}, 10, 5)
        body = json.loads(t.requests[0][0].data)
        self.assertNotIn("cache_control", body["system"][0])

    def test_sampling_values_are_sent_exactly_as_configured(self):
        t = Transport(Response(OK))
        reply = adapter(t).send("S", [{"role": "user", "content": "x"}], {"temperature": 0.2}, 10, 5)
        self.assertEqual(json.loads(t.requests[0][0].data)["temperature"], 0.2)
        self.assertEqual(reply.sent_parameters["temperature"], 0.2)
        self.assertNotIn("messages", reply.sent_parameters)
        self.assertNotIn("system", reply.sent_parameters)

    def test_no_api_version_is_an_error(self):
        with self.assertRaises(AdapterError):
            AnthropicAdapter({}, KEY, "m")

    def test_no_key_is_an_error(self):
        with self.assertRaises(AdapterError) as ctx:
            AnthropicAdapter({"api_version": "x"}, None, "m")
        self.assertEqual(ctx.exception.kind, "auth")

    def test_count_tokens(self):
        t = Transport(Response({"input_tokens": 1234}))
        n = adapter(t).count_tokens("SYS", [{"role": "user", "content": "x"}], 9)
        self.assertEqual(n, 1234)
        request, _ = t.requests[0]
        self.assertTrue(request.full_url.endswith("/v1/messages/count_tokens"))
        self.assertEqual(json.loads(request.data)["model"], "model-from-config")

    def test_default_scheme_sends_x_api_key_only(self):
        t = Transport(Response(OK))
        adapter(t).send("SYS", [{"role": "user", "content": "x"}], {}, 50, 10)
        headers = {k.lower(): v for k, v in t.requests[0][0].header_items()}
        self.assertEqual(headers["x-api-key"], KEY)
        self.assertNotIn("authorization", headers)

    def test_bearer_scheme_sends_authorization_only(self):
        t = Transport(Response(OK))
        adapter(t, auth_scheme="bearer").send("SYS", [{"role": "user", "content": "x"}], {}, 50, 10)
        headers = {k.lower(): v for k, v in t.requests[0][0].header_items()}
        self.assertEqual(headers["authorization"], "Bearer " + KEY)
        self.assertNotIn("x-api-key", headers)
        self.assertEqual(headers["anthropic-version"], "2026-10-21")

    def test_bearer_scheme_on_count_tokens(self):
        t = Transport(Response({"input_tokens": 5}))
        adapter(t, auth_scheme="bearer").count_tokens("SYS", [{"role": "user", "content": "x"}], 9)
        headers = {k.lower(): v for k, v in t.requests[0][0].header_items()}
        self.assertIn("authorization", headers)
        self.assertNotIn("x-api-key", headers)

    def test_unknown_scheme_is_an_error(self):
        with self.assertRaises(AdapterError):
            adapter(Transport(Response(OK)), auth_scheme="basic")

    def test_bearer_token_is_removed_from_errors(self):
        t = Transport(http_error(401, {"type": "error", "error": {"type": "authentication_error",
                                                                  "message": "bad " + KEY}}))
        with self.assertRaises(AdapterError) as ctx:
            adapter(t, auth_scheme="bearer").send("S", [{"role": "user", "content": "x"}], {}, 5, 10)
        self.assertNotIn(KEY, str(ctx.exception))

    def test_repr_has_no_key(self):
        self.assertNotIn(KEY, repr(adapter(Transport(Response(OK)))))


class ResponseParsing(unittest.TestCase):
    def test_reply_fields(self):
        reply = adapter(Transport(Response(OK))).send("S", [{"role": "user", "content": "x"}], {}, 10, 5)
        self.assertEqual(reply.text, "Hello there")  # the thinking block is skipped
        self.assertEqual(reply.stop_reason, "end_turn")
        self.assertEqual((reply.input_tokens, reply.output_tokens), (10, 4))
        self.assertEqual((reply.cache_read_tokens, reply.cache_write_tokens), (3, 7))
        self.assertEqual(reply.total_tokens, 24)
        self.assertEqual(reply.model_returned, "model-returned")
        self.assertEqual(reply.request_id, "msg_1")

    def test_max_tokens_stop_reason_is_passed_on(self):
        body = dict(OK, stop_reason="max_tokens")
        reply = adapter(Transport(Response(body))).send("S", [{"role": "user", "content": "x"}], {}, 10, 5)
        self.assertEqual(reply.stop_reason, "max_tokens")

    def test_no_content_is_a_server_error(self):
        with self.assertRaises(AdapterError) as ctx:
            adapter(Transport(Response({"type": "error"}))).send("S", [{"role": "user", "content": "x"}], {}, 10, 5)
        self.assertEqual(ctx.exception.kind, "server")


class Errors(unittest.TestCase):
    def kind(self, error):
        with self.assertRaises(AdapterError) as ctx:
            adapter(Transport(error)).send("S", [{"role": "user", "content": "x"}], {}, 10, 5)
        return ctx.exception

    def test_rate_limit_with_retry_after(self):
        e = self.kind(http_error(429, {"type": "error", "error": {"type": "rate_limit_error", "message": "slow"}},
                                 {"retry-after": "7"}))
        self.assertEqual((e.kind, e.status, e.retry_after), ("rate_limit", 429, 7.0))

    def test_server_errors(self):
        for code in (500, 504, 529):
            e = self.kind(http_error(code, {"type": "error", "error": {"type": "api_error", "message": "x"}}))
            self.assertEqual(e.kind, "server", code)

    def test_bad_request_is_not_retryable(self):
        e = self.kind(http_error(400, {"type": "error", "error": {"type": "invalid_request_error",
                                                                  "message": "temperature: not allowed"}}))
        self.assertEqual(e.kind, "bad_request")
        self.assertIn("temperature", str(e))

    def test_auth(self):
        self.assertEqual(self.kind(http_error(401, {"type": "error", "error": {"type": "authentication_error",
                                                                               "message": "bad"}})).kind, "auth")

    def test_network_error(self):
        self.assertEqual(self.kind(urllib.error.URLError("no route")).kind, "network")
        self.assertEqual(self.kind(TimeoutError("slow")).kind, "network")

    def test_the_key_is_removed_from_messages(self):
        e = self.kind(http_error(400, {"type": "error", "error": {"type": "invalid_request_error",
                                                                  "message": "bad key " + KEY}}))
        self.assertNotIn(KEY, str(e))
        self.assertIn("[key removed]", str(e))
        e = self.kind(urllib.error.URLError("failed with " + KEY))
        self.assertNotIn(KEY, str(e))

    def test_error_body_that_is_not_json(self):
        err = urllib.error.HTTPError("https://x", 500, "m", {}, io.BytesIO(b"<html>"))
        self.assertEqual(self.kind(err).kind, "server")


if __name__ == "__main__":
    unittest.main()
