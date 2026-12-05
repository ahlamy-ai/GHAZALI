"""Deterministic mutation smoke tests for the offline script classifier.

These tests are not a substitute for libFuzzer against Bitcoin Core. They ensure
arbitrary byte strings and nearby template mutations never crash this parser.
"""
import random

import pytest

from quantum_research.script_exposure import classify_script_pubkey


def test_deterministic_random_byte_inputs_never_crash():
    rng = random.Random(0x6A2A11)
    for _ in range(5000):
        raw = bytes(rng.getrandbits(8) for _ in range(rng.randrange(1, 96)))
        first = classify_script_pubkey(raw.hex())
        second = classify_script_pubkey(raw.hex())
        assert first == second
        assert isinstance(first.script_type, str)
        assert isinstance(first.public_key_exposure, str)


@pytest.mark.parametrize(
    "script",
    [
        "21" + "04" + "11" * 32 + "ac",  # wrong compressed-key length/prefix pairing
        "41" + "02" + "11" * 64 + "ac",  # wrong uncompressed-key prefix
        "76a914" + "00" * 19 + "88ac",  # short P2PKH payload
        "a914" + "00" * 19 + "87",  # short P2SH payload
        "0014" + "00" * 19,  # short P2WPKH program
        "0020" + "00" * 31,  # short P2WSH program
        "5120" + "00" * 31,  # short Taproot program
    ],
)
def test_near_template_mutations_do_not_match(script):
    assert classify_script_pubkey(script).script_type == "UNKNOWN_OR_UNSUPPORTED"


def test_uncompressed_p2pk_shape_is_recognized():
    pubkey = "04" + "22" * 64
    result = classify_script_pubkey("41" + pubkey + "ac")
    assert result.script_type == "P2PK"
    assert result.public_key_exposure == "DIRECT_PUBLIC_KEY"
