# SPDX-License-Identifier: MIT
"""One Line on Next Week: Bitcoin and AI Agents (Akun 2).

A single-sentence prediction for the week ahead: Bitcoin taps a precise
price at a precise minute, the household AI agent trades a sliver of it
for groceries, and reports back with a text message. Pure standard
library only; the program writes the line to entry.txt and nothing else.
"""

import os

ENTRY = (
    "Next Tuesday at 04:07, Bitcoin taps $97,850, my agent sells "
    "0.004 BTC for groceries and texts me: \"Rent's paid, you're welcome.\""
)

MAX_CHARS = 280


def check_entry(text):
    """Apply the bounty gate to the entry text before writing it."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "\u2014" in text:
        raise ValueError("entry must not contain an em-dash")
    if ". " in text or "!" in text or "?" in text:
        raise ValueError("entry must be a single sentence with no inner break")
    if not text.rstrip('"').endswith("."):
        raise ValueError("entry must end with a full stop")
    return text


def output_path():
    """Resolve the output directory the harness provides, or /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    text = check_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
