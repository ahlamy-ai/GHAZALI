# Research roadmap

## Phase 1 — Standards conformance

- [x] BIP39 mnemonic checksum and seed test vectors
- [x] BIP32 master extended-key test vector
- [x] BIP44 first receiving address test vector
- [x] BIP49 first receiving address test vector
- [x] BIP84 first and second receiving address test vectors
- [ ] Bech32 checksum and witness-program boundary tests
- [ ] Expand BIP32 child derivation coverage, including hardened and non-hardened paths
- [ ] Run and record hosted CI against the latest repository head

Checked items mean test code has been committed; they do not mean every test has passed in hosted CI.

## Phase 2 — Implementation quality

- [ ] API error-state handling tests (zero balance must not mean request failure)
- [ ] Input validation and boundary tests
- [ ] Dependency and reproducible-build review
- [ ] Add test coverage reports and dependency vulnerability checks

## Phase 3 — Bitcoin Core

- [x] Identify review target and exact release/commit (Bitcoin Core v32.1)
- [x] Map initial transaction-inventory handling path and its regression tests
- [x] Document AI-assisted audit method and Project Loupe case study
- [ ] Expand review to adjacent peer-message handlers and resource-bound invariants
- [ ] Run existing unit and functional tests
- [ ] Reproduce candidate issues only in local regtest/test environments

## Phase 4 — Quantum threat modeling

- [x] Record Alice & Bob IACR ePrint 2026/2665 estimate and assumptions
- [x] Compare with Google Quantum AI March 2026 estimate
- [ ] Build a source-linked resource-estimate comparison table
- [ ] Implement offline script-type/public-key-exposure classification for user-provided data
- [ ] Review Bitcoin post-quantum migration proposals
- [ ] Evaluate candidate post-quantum signature schemes and trade-offs
- [ ] Publish a wallet migration threat-model report

## Phase 5 — Sustainable project and revenue

- [ ] Publish a concise project profile and technical portfolio
- [ ] Identify relevant research grants and sponsorship programs
- [ ] Identify security programs whose public scope matches the research
- [ ] Prepare a clearly scoped paid audit offering only after expertise and methodology are demonstrated

No phase is complete until evidence and limitations are recorded. Revenue is a target, not a guaranteed outcome.
