# Offline script exposure classifier

The first GHAZALI quantum-defense utility classifies one Bitcoin `scriptPubKey` supplied explicitly by the user. It does not query a node, scan the blockchain, identify funded wallets, or recover keys.

## Run

From the repository root:

```bash
python -m quantum_research.script_exposure 0014aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
```

The example is synthetic data, not a real address or wallet.

## Initial supported templates

| Script type | What the output reveals |
|---|---|
| P2PK | Public-key encoding is directly present |
| P2PKH | Public-key hash only; spending normally reveals the public key |
| P2SH | Redeem-script hash only; more data is required |
| P2WPKH | Public-key hash only; spending normally reveals the public key |
| P2WSH | Witness-script hash only; more data is required |
| P2TR | 32-byte x-only Taproot output key is directly present |
| OP_RETURN | Unspendable data-carrier output |

The classifier checks script shape, not whether a public key is a valid secp256k1 curve point. It does not determine whether a key is vulnerable in practice. It is an initial defensive aid, not a full Bitcoin script interpreter or wallet audit.

## Tests

```bash
python -m pytest -q
```
