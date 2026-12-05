"""Tests for the offline scriptPubKey exposure classifier."""
import pytest

from quantum_research.script_exposure import classify_script_pubkey


def test_p2pk_exposes_compressed_public_key():
    pubkey = "02" + "11" * 32
    script = "21" + pubkey + "ac"
    result = classify_script_pubkey(script)
    assert result.script_type == "P2PK"
    assert result.public_key_exposure == "DIRECT_PUBLIC_KEY"


def test_p2pkh_contains_hash_not_public_key():
    result = classify_script_pubkey("76a914" + "22" * 20 + "88ac")
    assert result.script_type == "P2PKH"
    assert result.public_key_exposure == "HASH_ONLY_IN_OUTPUT"


def test_p2sh_needs_redeem_script_to_assess():
    result = classify_script_pubkey("a914" + "33" * 20 + "87")
    assert result.script_type == "P2SH"
    assert result.public_key_exposure == "NOT_DETERMINABLE_FROM_OUTPUT"


def test_p2wpkh_contains_hash_not_public_key():
    result = classify_script_pubkey("0014" + "44" * 20)
    assert result.script_type == "P2WPKH"
    assert result.public_key_exposure == "HASH_ONLY_IN_OUTPUT"


def test_p2wsh_needs_witness_script_to_assess():
    result = classify_script_pubkey("0020" + "55" * 32)
    assert result.script_type == "P2WSH"
    assert result.public_key_exposure == "NOT_DETERMINABLE_FROM_OUTPUT"


def test_taproot_output_contains_xonly_public_key():
    result = classify_script_pubkey("5120" + "66" * 32)
    assert result.script_type == "P2TR"
    assert result.public_key_exposure == "DIRECT_X_ONLY_OUTPUT_KEY"


def test_op_return_is_not_a_spendable_wallet_output():
    result = classify_script_pubkey("6a04deadbeef")
    assert result.script_type == "OP_RETURN"
    assert result.public_key_exposure == "NO_SPENDABLE_KEY"


@pytest.mark.parametrize("bad", ["", "xyz", "0", "0x"])
def test_rejects_invalid_hex(bad):
    with pytest.raises(ValueError):
        classify_script_pubkey(bad)
