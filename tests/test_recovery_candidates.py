"""Synthetic recovery regression tests using the public BIP39 test mnemonic."""
import pytest

from recovery.bip39_candidates import recover_one_missing

VECTOR = (
    "abandon abandon abandon abandon abandon abandon "
    "abandon abandon abandon abandon abandon about"
)


def test_single_missing_final_word_candidate_contains_expected_word():
    words = VECTOR.split()
    words[-1] = "?"
    candidates = recover_one_missing(" ".join(words))
    assert "about" in candidates
    assert len(candidates) == 128


def test_single_missing_middle_word_candidate_contains_expected_word():
    words = VECTOR.split()
    words[5] = "?"
    candidates = recover_one_missing(" ".join(words))
    assert "abandon" in candidates
    assert 0 < len(candidates) < 2048


@pytest.mark.parametrize(
    "phrase",
    [
        "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon",
        "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon ? ?",
        "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon",
    ],
)
def test_rejects_invalid_recovery_input(phrase):
    with pytest.raises(ValueError):
        recover_one_missing(phrase)
