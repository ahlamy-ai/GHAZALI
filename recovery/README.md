# GHAZALI Recovery — first benchmark

## Current implementation

`bip39_candidates.py` enumerates checksum-valid English BIP39 replacements for exactly one `?` placeholder. It is offline and does not write phrase data to disk.

## Important limitation

A BIP39 checksum is an error-detection mechanism, not proof that a candidate opens the intended wallet. For a 12-word phrase with the final word missing, 128 checksum-valid candidates are expected. A known public address or extended public key from the owner's own records is needed to identify the intended candidate and confirm the derivation path.

This first benchmark does **not** claim full wallet recovery. It tests candidate enumeration only. It does not query blockchain services, scan addresses, or test candidate phrases against third-party wallets.

## Run

From the repository root:

```bash
python -m pip install -r requirements.txt
python -m pytest -q tests/test_recovery_candidates.py
```

## Evidence status

- IMPLEMENTED: one-placeholder candidate enumeration using the English BIP39 wordlist.
- TEST DEFINED: public BIP39 vector with the final and a middle word hidden.
- NOT YET VERIFIED: tests have not yet been run in the Chromebook environment or hosted CI.
- NOT IMPLEMENTED: multiple missing words, typo search, passphrase recovery, damaged raw private-key repair, wallet-file recovery, and address/xpub confirmation.

## Next benchmark

After the tests pass, add a local-only address confirmation fixture based on an official published test vector, then compare equivalent cases with BTCRecover. Never use leaked or publicly posted live wallet credentials as test fixtures.
