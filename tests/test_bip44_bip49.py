"""Offline BIP44 and BIP49 address checks using public test vectors."""
from bip_utils import (
    Bip39SeedGenerator,
    Bip44,
    Bip44Coins,
    Bip49,
    Bip49Coins,
    Bip44Changes,
)

MNEMONIC = "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about"


def _first_address(coin_type):
    seed = Bip39SeedGenerator(MNEMONIC).Generate()
    if coin_type == "bip44":
        return (
            Bip44.FromSeed(seed, Bip44Coins.BITCOIN)
            .Purpose().Coin().Account(0)
            .Change(Bip44Changes.CHAIN_EXT)
            .AddressIndex(0).PublicKey().ToAddress()
        )
    if coin_type == "bip49":
        return (
            Bip49.FromSeed(seed, Bip49Coins.BITCOIN)
            .Purpose().Coin().Account(0)
            .Change(Bip44Changes.CHAIN_EXT)
            .AddressIndex(0).PublicKey().ToAddress()
        )
    raise ValueError("unsupported derivation scheme")


def test_bip44_first_legacy_address_matches_slip132_vector():
    assert _first_address("bip44") == "1LqBGSKuX5yYUonjxT5qGfpUsXKYYWeabA"


def test_bip49_first_nested_segwit_address_matches_slip132_vector():
    assert _first_address("bip49") == "37VucYSaXLCAsxYyAPfbSi9eh4iEcbShgf"
