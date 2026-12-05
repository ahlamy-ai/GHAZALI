"""Offline BIP84 native SegWit address conformance check."""
from bip_utils import Bip39SeedGenerator, Bip84, Bip84Coins, Bip44Changes

MNEMONIC = "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about"
EXPECTED_ADDRESS_0 = "bc1qcr8te4kr609gcawutmrza0j4xv80jy8z306fyu"
EXPECTED_ADDRESS_1 = "bc1qnjg0jd8228aq7egyzacy8cys3knf9xvrerkf9g"


def _address(index: int) -> str:
    seed = Bip39SeedGenerator(MNEMONIC).Generate()
    return (
        Bip84.FromSeed(seed, Bip84Coins.BITCOIN)
        .Purpose()
        .Coin()
        .Account(0)
        .Change(Bip44Changes.CHAIN_EXT)
        .AddressIndex(index)
        .PublicKey()
        .ToAddress()
    )


def test_bip84_first_receiving_address_matches_vector():
    assert _address(0) == EXPECTED_ADDRESS_0


def test_bip84_second_receiving_address_matches_vector():
    assert _address(1) == EXPECTED_ADDRESS_1
