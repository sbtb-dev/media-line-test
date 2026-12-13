"""Map the vendor name in the config to an adapter class."""
import importlib

# vendor name -> (module, class)
_TABLE = {
    "fake": ("harness.adapters.fake", "FakeAdapter"),
    "anthropic": ("harness.adapters.anthropic", "AnthropicAdapter"),
    "openai": ("harness.adapters.openai", "OpenAIAdapter"),
    "google": ("harness.adapters.google", "GoogleAdapter"),
}


def vendor_names():
    return sorted(_TABLE)


def get_adapter_class(vendor):
    if vendor not in _TABLE:
        raise ValueError("unknown vendor %r. Known vendors: %s" % (vendor, ", ".join(vendor_names())))
    module, cls = _TABLE[vendor]
    return getattr(importlib.import_module(module), cls)
