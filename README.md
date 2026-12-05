# GHAZALI — Bitcoin Cryptography & Security Research

Independent, evidence-driven research into Bitcoin cryptography, wallet standards, protocol implementation, and post-quantum migration.

**Project status:** Initial offline conformance tests and a first quantum-risk utility are committed. Later tests and the new utility await a hosted CI result. No vulnerability is claimed.

## Scope

- Validate BIP39, BIP32, BIP44, BIP49, and BIP84 implementations against published test vectors.
- Review Bitcoin Core code and public security documentation.
- Build reproducible tests in isolated local environments (including regtest).
- Study quantum resource estimates and post-quantum migration.
- Build defensive, offline tools for user-supplied Bitcoin data.
- Publish responsible, evidence-backed findings.

## Out of scope

- Searching random recovery phrases or private keys against Bitcoin Mainnet.
- Collecting, storing, or attempting to use credentials for wallets belonging to others.
- Testing systems or networks without authorization.

## Evidence labels

- **VERIFIED** — independently reproducible result with test, environment, and evidence.
- **UNPROVEN** — plausible hypothesis that lacks sufficient reproduction or evidence.
- **UNTESTED** — not yet examined or not yet run in the recorded environment.

## Repository map

- `docs/` — research process, roadmap, commercial strategy, and project profile.
- `tests/` — offline BIP conformance and regression tests.
- `reports/` — dated research reports.
- `quantum_research/` — quantum threat modeling and offline script exposure classifier.
- `bitcoin_core/` — source-review notes.
- `.github/workflows/` — automated test execution.

## Run the tests

Requires Python 3.11+.

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

GitHub Actions runs the same offline suite on pushes and pull requests to `main`.

The latest hosted run (#28) passed 25 tests in 0.22s on Python 3.11. It covers the current BIP39/BIP32/BIP44/BIP49/BIP84 vectors and synthetic script-classifier tests. This is limited conformance evidence, not a Bitcoin Core security audit.

## Offline quantum-risk utility

Classify a scriptPubKey that you explicitly provide:

```bash
python -m quantum_research.script_exposure 0014aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
```

See [usage and limitations](quantum_research/USAGE.md). The utility does not query Mainnet, scan addresses, or recover keys.

## Research reports

- [Alice & Bob and Google quantum resource estimates](reports/2026-12-05-quantum-risk-alice-bob-google.md)\n- [Bitcoin Core public disclosure patterns](reports/2026-12-05-bitcoin-core-disclosure-patterns.md)

See [the methodology](docs/methodology.md), [the roadmap](docs/research-roadmap.md), [the sponsorship brief](docs/sponsorship-brief.md), [contributing](CONTRIBUTING.md), and [security policy](SECURITY.md).

## Disclaimer

This repository is for defensive research and education. Findings must be tested only in environments and against assets for which the researcher has authorization.
