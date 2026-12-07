"""Offline BIP39 single-unknown-word candidate enumeration.

This module enumerates checksum-valid candidates for a user-supplied phrase
containing exactly one '?' placeholder. It does not identify the intended
wallet by checksum alone; callers must verify a candidate against a known
public wallet fingerprint/address using the owner's local wallet metadata.
"""
from __future__ import annotations

from mnemonic import Mnemonic

_WORDS = Mnemonic("english").wordlist
_BIP39_LENGTHS = {12, 15, 18, 21, 24}


def recover_one_missing(phrase: str) -> list[str]:
    """Return checksum-valid replacement words for exactly one '?' token."""
    words = phrase.lower().split()
    if len(words) not in _BIP39_LENGTHS:
        raise ValueError("BIP39 phrase must contain 12, 15, 18, 21, or 24 tokens")
    missing = [i for i, word in enumerate(words) if word == "?"]
    if len(missing) != 1:
        raise ValueError("exactly one '?' placeholder is required")

    index = missing[0]
    mnemonic = Mnemonic("english")
    candidates: list[str] = []
    for word in _WORDS:
        trial = words.copy()
        trial[index] = word
        if mnemonic.check(" ".join(trial)):
            candidates.append(word)
    return candidates
