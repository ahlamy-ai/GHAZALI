# GHAZALI Finding: P2PK Classifier Accepted Invalid Curve Points

Date: 2026-12-05

## Status

- Observation: Confirmed in the previous classifier implementation.
- Security impact: No Bitcoin Core or Bitcoin network vulnerability demonstrated.
- Scope: Accuracy/validation defect in GHAZALI's offline P2PK script classifier.
- Remediation: Implemented in commit `5646194af7dbd9ea3257444f0cc5f2bf5d82f4e8`.
- Regression tests: Added in commit `b2256e6eb59ac63cff67c2f04cc38a172f8b902d`.

## Reproduction

The classifier previously labeled these P2PK-shaped scripts as containing a direct public key:

- Compressed: `21 02 ff...ff ac` (32-byte x-coordinate is outside the secp256k1 field)
- Uncompressed: `41 04 ff...ff ff...ff ac` (both coordinates are outside the field)

The classifier documentation already described the old check as structural-only. The tests therefore exposed a known limitation of the implementation, not a newly discovered flaw in Bitcoin.

## Fix

The classifier now checks:
- Compressed keys: x-coordinate is in field, curve equation has a square root, and encoded y parity matches.
- Uncompressed keys: x and y are in field and satisfy y^2 = x^3 + 7 mod p.

Invalid points retain the P2PK-like script shape classification but are marked `INVALID_PUBLIC_KEY_POINT`, separating script shape from key validity.

## Regression coverage

Four tests were added:
1. Reject compressed coordinate outside the field.
2. Reject uncompressed coordinates outside the field.
3. Accept the known secp256k1 generator in compressed form.
4. Accept the known secp256k1 generator in uncompressed form.

These tests require execution in CI or locally before declaring the fix verified.
