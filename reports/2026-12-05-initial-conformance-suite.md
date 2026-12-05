# Initial offline conformance suite

Date: 2026-12-05

## Scope

This initial suite checks selected published vectors for:
- BIP39 mnemonic checksum validation and seed generation.
- BIP32 master extended public/private key serialization.
- BIP84 first and second native SegWit receiving addresses.

## Test sources

- BIP39 specification and vectors: https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki
- BIP32 specification and vectors: https://github.com/bitcoin/bips/blob/master/bip-0032.mediawiki
- BIP84 specification and vectors: https://github.com/bitcoin/bips/blob/master/bip-0084.mediawiki

## Evidence status

**UNTESTED in the hosted CI environment until the first workflow run completes.**

The test cases are written against published vectors. A successful CI run will verify only these selected vectors and the tested dependency versions; it will not prove that all wallet implementations are secure or that Bitcoin cryptography has been broken.

## Reproduction

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

No network access, Mainnet queries, real wallet credentials, or private-key discovery are used by this suite.
