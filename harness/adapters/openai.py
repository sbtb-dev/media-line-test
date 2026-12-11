"""A stub. This adapter is not written. See harness/README.md ("A new adapter")."""
from .base import Adapter, AdapterError


class OpenAIAdapter(Adapter):
    name = "openai"

    def __init__(self, options, api_key, model, transport=None):
        raise AdapterError(
            "not_implemented",
            "the openai adapter is a stub. It makes no call. Write it first: see harness/README.md.")
