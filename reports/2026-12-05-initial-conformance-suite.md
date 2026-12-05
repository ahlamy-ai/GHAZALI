# Initial offline conformance suite

Date: 2026-12-05

## Scope

The repository now contains selected published-vector tests for:
- BIP39 mnemonic checksum validation and seed generation.
- BIP32 master extended public/private key serialization and a deep child derivation vector.
- BIP44 first legacy receiving address.
- BIP49 first nested-SegWit receiving address.
- BIP84 first and second native-SegWit receiving addresses.

## Test sources

- BIP39: https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki
- BIP32: https://github.com/bitcoin/bips/blob/master/bip-0032.mediawiki
- BIP44: https://github.com/bitcoin/bips/blob/master/bip-0044.mediawiki
- BIP49: https://github.com/bitcoin/bips/blob/master/bip-0049.mediawiki
- BIP84: https://github.com/bitcoin/bips/blob/master/bip-0084.mediawiki
- SLIP-0132 Bitcoin address vectors: https://github.com/satoshilabs/slips/blob/master/slip-0132.md

## Hosted CI evidence

GitHub Actions workflow run #1 completed with **6 passed in 0.15s**. That run covered the then-present BIP39, BIP32 master-key, and BIP84 address tests.

The BIP44/BIP49 tests and the deeper BIP32 child derivation test were committed after run #1. They remain **UNTESTED in hosted CI** until a subsequent run executes the current repository head.

## Interpretation

The successful run verifies only the six executed test cases and the dependency versions installed in that run. It does not prove all wallet implementations are secure, does not constitute an audit, and does not demonstrate a Bitcoin cryptographic break or vulnerability.

## Reproduction

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

No network access, Mainnet queries, real wallet credentials, or private-key discovery are used by this suite.
