# Findings register

No Bitcoin vulnerability has been verified by this project.

| ID | Area | Status | Evidence | Next step |
|---|---|---|---|---|
| GZ-001A | BIP39 checksum and seed vectors | VERIFIED | Initial GitHub Actions run: 3 tests passed within a 6-test suite | Expand normalization and entropy vectors |
| GZ-001B | BIP32 master extended-key vector | VERIFIED | Initial GitHub Actions run: master xpub/xprv test passed | Confirm deep child test in hosted CI |
| GZ-001C | BIP84 first and second receive addresses | VERIFIED | Initial GitHub Actions run: 2 address tests passed | Add Bech32 boundary tests |
| GZ-001D | BIP44 and BIP49 first receive addresses | UNTESTED | Tests committed after initial CI run | Confirm in a later CI run |
| GZ-001E | BIP32 deep child derivation vector | UNTESTED | Test committed after initial CI run | Confirm in a later CI run |
| GZ-002 | Bech32 validation boundaries | UNTESTED | No dedicated boundary tests | Add valid and invalid vectors |
| GZ-003 | Bitcoin Core implementation review | UNTESTED | No commit selected | Select release and review scope |
| GZ-004 | Post-quantum migration | IN PROGRESS | Literature review of Alice & Bob IACR ePrint 2026/2665 and Google March 2026 estimate | Expand migration and output-type threat model |
| GZ-005 | Practical quantum attack against Bitcoin | NOT DEMONSTRATED | Reviewed resource estimates are theoretical; no capable machine demonstrated | Track hardware evidence; do not claim a break |
| GZ-006 | Offline script public-key exposure classifier | IMPLEMENTED — TESTS PENDING | Classifier and synthetic unit tests committed; no hosted result for these tests yet | Confirm CI and review edge cases |

## Quantum research note

Alice & Bob's paper 2026/2665 estimates up to about 30,000 cat qubits and about one hour for ECDLP on secp256k1 under demanding assumptions. The company's newsroom reports 29,588 qubits and 61.8 minutes for a balanced configuration. This is a resource estimate, not a demonstrated attack. See [the detailed report](../reports/2026-12-05-quantum-risk-alice-bob-google.md).

Google's March 2026 estimate is fewer than 500,000 physical superconducting qubits for ECDLP-256 in minutes under its own assumptions. The hardware architectures and accounting models differ, so headline qubit counts are not directly comparable.

## Evidence note

The initial GitHub Actions run completed successfully and reported six passing tests. Later BIP44/BIP49, deeper BIP32, and offline script-classifier tests were committed afterward and remain untested in hosted CI until a subsequent run confirms them.

A passing test confirms only the exact behavior covered by that test and environment. It is not a general security certification.

## Reporting rule

Do not label an issue a vulnerability until its impact, affected versions, reproduction, and plausible mitigations are documented. A failed test may indicate a test harness defect; investigate before drawing conclusions.
