#!/usr/bin/env python3
"""Check that the (8') lock text has not changed since it was published.

Usage:  python3 verify_lock_sha256.py [path-to-lock-text]

The lock text is items 1-7 of the lock, HTML tags removed and every run of
whitespace collapsed to one space, with no trailing newline (UTF-8).
"""
import hashlib
import pathlib
import re
import sys

EXPECTED = "1fd4bb843d0fb6c4f0cd28831e7a0a9c30bef7d299e6dcc421767c733e9ead2a"

path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).with_name("01_8prime_lock_text.txt")
text = path.read_text(encoding="utf-8")
text = re.sub(r"\s+", " ", text)  # same normalisation as the published rule
got = hashlib.sha256(text.encode("utf-8")).hexdigest()
print("SHA-256:", got)
print("PASS" if got == EXPECTED else "FAIL (expected %s)" % EXPECTED)
sys.exit(0 if got == EXPECTED else 1)
