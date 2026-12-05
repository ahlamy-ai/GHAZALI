# GHAZALI — Bitcoin Cryptography & Security Research

Independent, evidence-driven research into Bitcoin cryptography, wallet standards, protocol implementation, and post-quantum migration.

**Project status:** Initial offline conformance suite added. Hosted CI result is pending; no vulnerability is claimed.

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

- `docs/` — research process, roadmap, and commercial strategy.
- `tests/` — offline BIP conformance and regression tests.
- `reports/` — dated research reports.
- `bitcoin_core/` — source-review notes.
- `quantum_research/` — quantum threat-modeling workstream.
- `.github/workflows/` — automated test execution.

## Run the tests

Requires Python 3.11+.

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

GitHub Actions runs the same offline suite on pushes and pull requests to `main`.

The initial suite checks selected published vectors for BIP39 mnemonic validation and seed generation, BIP32 master extended-key serialization, and BIP44/BIP49/BIP84 first receiving addresses. Passing these tests confirms only the selected vectors and dependency versions; it is not a general security certification.

## Reproducibility

Record the exact software version, operating system, commands, test vectors, expected output, actual output, and limitations for every experiment. Never publish real recovery phrases, private keys, tokens, or personal data.

See [the methodology](docs/methodology.md), [the roadmap](docs/research-roadmap.md), [the quantum-risk report](reports/2026-12-05-quantum-risk-alice-bob-google.md), [the sponsorship brief](docs/sponsorship-brief.md), [contributing](CONTRIBUTING.md), and [security policy](SECURITY.md).

## Disclaimer

This repository is for defensive research and education. Findings must be tested only in environments and against assets for which the researcher has authorization.
