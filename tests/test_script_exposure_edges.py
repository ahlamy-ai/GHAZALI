"""Boundary and negative tests for the offline script classifier."""
import pytest

from quantum_research.script_exposure import classify_script_pubkey


def test_accepts_prefix_and_whitespace():
    result = classify_script_pubkey("  0x00 14" + "aa" * 20 + "  ")
    assert result.script_type == "P2WPKH"


def test_unknown_valid_script_is_not_misclassified():
    result = classify_script_pubkey("51")
    assert result.script_type == "UNKNOWN_OR_UNSUPPORTED"
    assert result.public_key_exposure == "NOT_DETERMINED"


def test_malformed_p2pk_push_is_not_classified_as_p2pk():
    # Claims a 33-byte push but supplies only 32 bytes before OP_CHECKSIG.
    result = classify_script_pubkey("21" + "02" + "11" * 31 + "ac")
    assert result.script_type == "UNKNOWN_OR_UNSUPPORTED"


def test_non_string_input_is_rejected():
    with pytest.raises(TypeError):
        classify_script_pubkey(None)


def test_p2tr_requires_exactly_32_byte_program():
    result = classify_script_pubkey("5120" + "77" * 31)
    assert result.script_type == "UNKNOWN_OR_UNSUPPORTED"
