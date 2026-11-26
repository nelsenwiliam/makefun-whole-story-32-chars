#!/usr/bin/env python3
"""Tell a Whole Story in 32 Characters — make.fun entry.

Writes one Wi-Fi network name (at most 32 characters) to /output/entry.txt.
Pure standard library only.
"""

import os

# The line: a deadpan divorce story in one breath.
# "The WiFi died with my marriage" — the network outlived nothing;
# the marriage ended, and the Wi-Fi went down with it.
# Chosen over 9 other candidates (ex-took-the-router, dad-changed-it,
# window-stalker, first-born password, dog-ate-router, ...) because it
# scores best on the judge's brief, in order: the joke lands on the
# first read, it implies a character + a situation + something that
# happened, it is fresh (not a stock Wi-Fi joke), and every one of its
# 30 characters earns its place.
LINE = "The WiFi Died With My Marriage"


def main() -> None:
    # Gate counts characters of the file content, so write exactly the
    # line: no trailing newline, no extra whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 32, f"entry must be 1-32 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text.encode("utf-8")) == len(text), "entry must be ASCII"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
