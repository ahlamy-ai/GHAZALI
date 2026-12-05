# Findings register

No Bitcoin vulnerability has been verified by this project.

| ID | Area | Status | Evidence | Next step |
|---|---|---|---|---|
| GZ-001A | BIP39 checksum and seed vectors | VERIFIED | GitHub Actions run #1: 3 tests passed within a 6-test suite | Expand normalization and entropy vectors |
| GZ-001B | BIP32 master extended-key vector | VERIFIED | GitHub Actions run #1: master xpub/xprv test passed | Expand child derivation vectors |
| GZ-001C | BIP84 first and second receive addresses | VERIFIED | GitHub Actions run #1: 2 address tests passed | Add Bech32 boundary tests |
| GZ-001D | BIP44 and BIP49 first receive addresses | UNTESTED | Tests committed after run #1; no hosted result yet | Confirm in a later CI run |
| GZ-001E | BIP32 deep child derivation vector | UNTESTED | Test committed after run #1; no hosted result yet | Confirm in a later CI run |
| GZ-002 | Bech32 validation boundaries | UNTESTED | No dedicated boundary tests | Add valid and invalid vectors |
| GZ-003 | Bitcoin Core implementation review | UNTESTED | No commit selected | Select release and review scope |
| GZ-004 | Post-quantum migration | UNTESTED | No technical assessment recorded | Review primary specifications |

## Evidence note

GitHub Actions run #1 completed successfully on the initial suite and reported **6 passed**. The later BIP44/BIP49 and deeper BIP32 tests were added after that run, so they are not marked verified.

A passing test confirms only the exact behavior covered by that test and environment. It is not a general security certification.

## Reporting rule

Do not label an issue a vulnerability until its impact, affected versions, reproduction, and plausible mitigations are documented. A failed test may indicate a test harness defect; investigate before drawing conclusions.
