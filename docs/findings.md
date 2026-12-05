# Findings register

No Bitcoin vulnerability has been discovered or verified by GHAZALI.

| ID | Area | Status | Evidence | Next step |
|---|---|---|---|---|
| GZ-001A | BIP39 checksum and seed vectors | VERIFIED | GitHub Actions run #28: 3 tests passed | Expand Unicode normalization vectors |
| GZ-001B | BIP32 master and deep child vectors | VERIFIED | GitHub Actions run #28: 2 tests passed | Add hardened/non-hardened edge cases |
| GZ-001C | BIP84 first and second receive addresses | VERIFIED | GitHub Actions run #28: 2 tests passed | Add address invalid-input cases |
| GZ-001D | BIP44 and BIP49 first receive addresses | VERIFIED | GitHub Actions run #28: 2 tests passed | Add more published vectors |
| GZ-002 | Script exposure classifier | VERIFIED (limited scope) | GitHub Actions run #28: 16 classifier tests passed | Validate malformed script templates and compare with Bitcoin Core |
| GZ-003 | Bitcoin Core source review | UNTESTED | No source commit reviewed by GHAZALI yet | Select a supported release and inspect defensive code paths |
| GZ-004 | Post-quantum migration | IN PROGRESS | Alice & Bob and Google resource estimates reviewed | Analyze candidate migration proposals |
| GZ-005 | Practical quantum attack against Bitcoin | NOT DEMONSTRATED | Resource estimates are theoretical; no capable machine demonstrated | Track hardware evidence; do not claim a break |
| GZ-006 | Public Bitcoin Core vulnerability patterns | IN PROGRESS | Official advisories and OSS-Fuzz documentation reviewed | Build a local regression/fuzzing plan without targeting live nodes |

## CI evidence

GitHub Actions run #28 completed successfully on commit `929487f6a57abc788089a4a08f342d1a3ef1a13c`. The job reported **25 passed in 0.22s** on Ubuntu with Python 3.11.

The 25 tests include BIP39, BIP32, BIP44, BIP49, BIP84, and synthetic script-classifier tests. This verifies only the implemented test cases and dependency versions, not the security of Bitcoin Core or the Bitcoin network.

## Public vulnerability research leads

Official Bitcoin Core advisories show recurring defensive areas worth studying in a local test harness: peer-to-peer message handling, orphan transaction bookkeeping, resource bounds, block processing, and cross-platform networking behavior. These are research themes, not claims that GHAZALI has reproduced any vulnerability. See [the public advisory pattern review](../reports/2026-12-05-bitcoin-core-disclosure-patterns.md).

## Quantum research note

Alice & Bob's paper 2026/2665 estimates up to about 30,000 cat qubits and about one hour for ECDLP on secp256k1 under demanding assumptions. The company's newsroom reports 29,588 qubits and 61.8 minutes for a balanced configuration. This is a resource estimate, not a demonstrated attack. See [the detailed report](../reports/2026-12-05-quantum-risk-alice-bob-google.md).

Google's March 2026 estimate is fewer than 500,000 physical superconducting qubits for ECDLP-256 in minutes under its own assumptions. The hardware architectures and accounting models differ, so headline qubit counts are not directly comparable.

## Reporting rule

Do not label an issue a vulnerability until its impact, affected versions, reproduction, and plausible mitigations are documented. A failed test may indicate a test harness defect; investigate before drawing conclusions.
