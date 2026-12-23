"""Build the system text from the skill folder, in a fixed order, plus the protocol."""
import hashlib
import os
import re

from . import messages

# The order is fixed. A file that is not here is not sent. The two scripts are not
# sent: the model cannot run them. The harness runs them.
ORDER = [
    "SKILL.md",
    "references/INSTRUCTIONS.md",
    "references/RULE.md",
    "references/DECISION_TERMS.md",
    "references/MAPPING_README.md",
    "references/MAPPING.md",
    "references/INPUT_FORM.md",
    "references/OFFER_FORM.md",
    "references/PROPOSED_LINE_FORM.md",
    "references/GLOSSARY.md",
    "data/mapping.yaml",
    "data/units.yaml",
]


def skill_dir(root):
    return os.path.join(root, "skill", "media-line-test")


def manifest_hash(root):
    """The overall hash that MANIFEST.txt records."""
    with open(os.path.join(skill_dir(root), "MANIFEST.txt"), encoding="utf-8") as handle:
        text = handle.read()
    match = re.search(r"one hash per line\): ([0-9a-f]{64})", text)
    if not match:
        raise ValueError("MANIFEST.txt has no overall hash")
    return match.group(1)


def build_system_text(root):
    """Return (text, info). info lists the files with their hashes."""
    parts = []
    files = []
    for rel in ORDER:
        with open(os.path.join(skill_dir(root), *rel.split("/")), encoding="utf-8", newline="") as handle:
            body = handle.read()
        parts.append("=== FILE: %s ===\n%s" % (rel, body.rstrip("\n")))
        files.append({"file": rel, "sha256": hashlib.sha256(body.encode("utf-8")).hexdigest()})
    parts.append("=== PROTOCOL FOR THIS RUN ===\n" + messages.protocol_text().rstrip("\n"))
    text = "\n\n".join(parts) + "\n"
    return text, {"files": files, "context_sha256": messages.sha256_text(text)}


def estimate_tokens(text):
    """A cautious upper estimate: 3 bytes for each token."""
    return (len(text.encode("utf-8")) + 2) // 3
