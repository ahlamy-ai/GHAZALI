"""Offline BIP39 conformance checks using published test vectors."""
from mnemonic import Mnemonic
from bip_utils import Bip39SeedGenerator

MNEMONIC = "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about"
EXPECTED_SEED_TREZOR = (
    "c55257c360c07c72029aebc1b53c05ed"
    "0362ada38ead3e3e9efa3708e534955"
    "31f09a6987599d18264c1e1c92f2cf141"
    "630c7a3c4ab7c81b2f001698e7463b04"
)


def test_bip39_known_mnemonic_checksum_is_valid():
    assert Mnemonic("english").check(MNEMONIC)


def test_bip39_seed_matches_published_vector():
    seed = Bip39SeedGenerator(MNEMONIC).Generate("TREZOR")
    assert seed.hex() == EXPECTED_SEED_TREZOR


def test_bip39_rejects_invalid_checksum():
    invalid = "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon"
    assert not Mnemonic("english").check(invalid)
