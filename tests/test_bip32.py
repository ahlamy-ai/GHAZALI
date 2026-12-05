"""Offline BIP32 master-key conformance check."""
from bip_utils import Bip32Secp256k1

SEED = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
EXPECTED_XPUB = (
    "xpub661MyMwAqRbcFtXgS5sYJABqqG9YLmC4Q1Rdap9gSE8NqtwybGhePY2gZ29ESFjqJoCu1Rupje8YtGqsefD265TMg7usUDFdp6W1EGMcet8"
)
EXPECTED_XPRV = (
    "xprv9s21ZrQH143K3QTDL4LXw2F7HEK3wJUD2nW2nRk4stbPy6cq3jPPqjiChkVvvNKmPGJxWUtg6LnF5kejMRNNU3TGtRBeJgk33yuGBxrMPHi"
)


def test_bip32_master_extended_keys_match_vector_1():
    root = Bip32Secp256k1.FromSeed(SEED)
    assert root.PublicKey().ToExtended() == EXPECTED_XPUB
    assert root.PrivateKey().ToExtended() == EXPECTED_XPRV


def test_bip32_deep_child_extended_public_key_matches_vector_1():
    root = Bip32Secp256k1.FromSeed(SEED)
    child = root.DerivePath("m/0'/1/2'/2/1000000000")
    assert child.PublicKey().ToExtended() == (
        "xpub6H1LXWLaKsWFhvm6RVpEL9P4KfRZSW7abD2ttkWP3SSQvnyA8FSVqNTEcYFgJS2UaFcxupHiYkro49S8yGasTvXEYBVPamhGW6cFJodrTHy"
    )
