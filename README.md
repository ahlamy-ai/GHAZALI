# GHAZALI — Bitcoin Cryptography & Security Research

Independent, evidence-driven research into Bitcoin cryptography, wallet standards, protocol implementation, and post-quantum migration.

**Project status:** Research scaffold initialized. No vulnerability is claimed.

## Scope

- Validate BIP39, BIP32, BIP44, BIP49, and BIP84 implementations against published test vectors.
- Review Bitcoin Core code and public security documentation.
- Build reproducible tests in isolated local environments (including regtest).
- Study post-quantum signature migration and its protocol implications.
- Publish responsible, evidence-backed findings.

## Out of scope

- Searching random recovery phrases or private keys against Bitcoin Mainnet.
- Collecting, storing, or attempting to use credentials for wallets belonging to others.
- Testing systems or networks without authorization.

## Evidence labels

- **VERIFIED** — independently reproducible result with test, environment, and evidence.
- **UNPROVEN** — plausible hypothesis that lacks sufficient reproduction or evidence.
- **UNTESTED** — not yet examined.

## Repository map

- `docs/` — research process, roadmap, and findings.
- `tests/` — safe conformance and regression tests.
- `reports/` — dated research reports.
- `bitcoin_core/` — source-review notes.

## Reproducibility

Record the exact software version, operating system, commands, test vectors, expected output, actual output, and limitations for every experiment. Never publish real recovery phrases, private keys, tokens, or personal data.

## Getting started

See [the methodology](docs/methodology.md) and [the roadmap](docs/research-roadmap.md).

## Disclaimer

This repository is for defensive research and education. Findings must be tested only in environments and against assets for which the researcher has authorization.
