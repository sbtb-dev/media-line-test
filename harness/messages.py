"""The fixed texts that the harness sends as user messages, and the format of the
blocks that it reads. They are part of the protocol. Their hash is in every run."""
import hashlib
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PROTOCOL_FILE = os.path.join(HERE, "protocol.md")

FORM = ("The harness saved the form and ran the form check. The form check passed. "
        "This is the checked form:\n\n")

NO_USER = "No user is present to answer. Continue with the answer."

CORRECTION = ("The check script ran on your answer. It reported errors. Correct the answer. "
              "Give the whole answer again as one fenced block marked `json answer`.\n\n")

# The fenced blocks that the protocol asks for: ```json answer ... ```
BLOCK = re.compile(r"^```json[ \t]+([a-z]+)[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def protocol_text():
    with open(PROTOCOL_FILE, encoding="utf-8", newline="") as handle:
        return handle.read()


def protocol_hash():
    """The hash of protocol.md."""
    return sha256_text(protocol_text())


def messages_hash():
    """The hash of the fixed user messages."""
    return sha256_text(FORM + "\n" + NO_USER + "\n" + CORRECTION)
