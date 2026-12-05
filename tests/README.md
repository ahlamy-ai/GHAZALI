# Offline conformance tests

These tests use published public test vectors and disposable inputs. They do not connect to Bitcoin Mainnet, scan addresses, or discover wallet credentials.

## Coverage

- BIP39: mnemonic checksum, seed derivation, invalid checksum handling.
- BIP32: master extended-key serialization and a deep child public-key vector.
- BIP44: first legacy receiving address.
- BIP49: first nested-SegWit receiving address.
- BIP84: first and second native-SegWit receiving addresses.

## Run

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

## Evidence rules

Each test should state:
1. The standard and vector identifier.
2. Expected output.
3. Actual output.
4. Whether the result passed.
5. Runtime and dependency versions.

A passing test is evidence for that exact vector and implementation version, not a general security guarantee.
