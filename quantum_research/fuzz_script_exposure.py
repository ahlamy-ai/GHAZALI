"""Deterministic mutation fuzzing for the real Python script classifier.

This exercises quantum_research.script_exposure.classify_script_pubkey directly.
It is an offline robustness test, not Bitcoin Core/libFuzzer coverage and not a
cryptographic vulnerability test.
"""
from __future__ import annotations

import random
import sys

from script_exposure import classify_script_pubkey

SEED = 20261205
CASES = 50_000
MAX_BYTES = 256


def main() -> int:
    rng = random.Random(SEED)
    expected_rejections = 0
    successful_classifications = 0

    seeds = [
        "76a914" + "11" * 20 + "88ac",  # P2PKH shape
        "a914" + "22" * 20 + "87",      # P2SH shape
        "0014" + "33" * 20,             # P2WPKH shape
        "0020" + "44" * 32,             # P2WSH shape
        "5120" + "55" * 32,             # P2TR shape
        "6a",                           # OP_RETURN
        "21" + "02" + "66" * 32 + "ac", # P2PK compressed shape
    ]

    for index in range(CASES):
        if index < len(seeds):
            candidate = seeds[index]
        else:
            raw = bytearray(rng.randbytes(rng.randrange(0, MAX_BYTES + 1)))
            # Frequently mutate a valid template to probe boundary handling.
            if rng.random() < 0.5:
                base = bytearray.fromhex(rng.choice(seeds))
                if base:
                    for _ in range(rng.randrange(1, 4)):
                        pos = rng.randrange(len(base))
                        base[pos] = rng.randrange(256)
                    raw = base
            candidate = raw.hex()

        try:
            result = classify_script_pubkey(candidate)
            assert isinstance(result.script_type, str)
            assert isinstance(result.public_key_exposure, str)
            assert isinstance(result.explanation, str)
            successful_classifications += 1
        except ValueError:
            # Invalid hex/empty/odd-length input is an expected rejection.
            expected_rejections += 1
        except Exception as exc:
            print(f"UNEXPECTED FAILURE at case {index}: {type(exc).__name__}: {exc}")
            print(f"Input: {candidate[:160]}")
            return 1

    print(f"PASS: {CASES} deterministic inputs tested")
    print(f"Classified: {successful_classifications}")
    print(f"Expected input rejections: {expected_rejections}")
    print("Unexpected exceptions: 0")
    print(f"Seed: {SEED}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
