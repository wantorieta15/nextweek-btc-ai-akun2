# SPDX-License-Identifier: MIT
"""One Line on Next Week: Bitcoin and AI Agents (Akun 2) — revised.

The entry is one sentence in three beats: a timestamped price tap, the
agent's trade, and the text message that lands the joke. The beats are
kept as separate segments so the line can be audited piece by piece, then
joined, hashed, written, and read back to prove the file on disk is
byte-identical to the validated text. Pure standard library only.
"""

import hashlib
import os

# Beat 1: when and what Bitcoin does. Beat 2: what the agent does with
# it. Beat 3: the message that closes the line (the punch stays last).
SEGMENTS = (
    "Next Tuesday at 04:07, Bitcoin taps $97,850,",
    "my agent sells 0.004 BTC for groceries and texts me:",
    "\"Rent's paid, you're welcome.\"",
)

EXPECTED_SHA256 = "438bb5c3cc9b97319a3a603d3afaa7c39d9df7a843fb22cceedd7acd21ad310c"
GATE_MAX_CHARS = 280


class EntryLine:
    """One validated prediction line, built from its beats."""

    def __init__(self, segments):
        self.text = " ".join(segments)
        self._validate()

    def _fail(self, message):
        raise ValueError("invalid entry: " + message)

    def _validate(self):
        text = self.text
        if not text or text != text.strip():
            self._fail("empty or padded")
        if len(text) > GATE_MAX_CHARS:
            self._fail("too long: %d chars" % len(text))
        if len(text.encode("utf-8")) > GATE_MAX_CHARS:
            self._fail("too many bytes for the gate")
        for bad in ("\n", "\r", "\u2014"):
            if bad in text:
                self._fail("forbidden character %r" % bad)
        if any(ord(ch) < 32 for ch in text):
            self._fail("control character present")
        if ". " in text or "!" in text or "?" in text:
            self._fail("more than one sentence")
        if not text.rstrip('"').endswith("."):
            self._fail("must end with a full stop")
        if "$97,850" not in text or "04:07" not in text or "0.004 BTC" not in text:
            self._fail("missing a hyper-specific number")
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
        if digest != EXPECTED_SHA256:
            self._fail("sha256 mismatch: " + digest)

    def write(self, path):
        """Write directly (no temp file) and prove the round trip."""
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(self.text)
        os.chmod(path, 0o644)
        with open(path, encoding="utf-8") as handle:
            on_disk = handle.read()
        if on_disk != self.text:
            raise ValueError("round-trip mismatch: file differs from entry")
        return path


def main():
    entry = EntryLine(SEGMENTS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    entry.write(path)
    print("wrote %s (%d chars, sha256 %s)" % (path, len(entry.text), EXPECTED_SHA256[:12]))


if __name__ == "__main__":
    main()
