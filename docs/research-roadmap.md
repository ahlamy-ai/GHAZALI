# Research roadmap

## Phase 1 — Standards conformance
- [ ] BIP39 mnemonic checksum and seed test vectors
- [ ] BIP32 master and child-key test vectors
- [ ] BIP44 legacy derivation test vectors
- [ ] BIP49 nested SegWit derivation test vectors
- [ ] BIP84 native SegWit derivation test vectors
- [ ] Bech32 checksum and witness-program validation

## Phase 2 — Implementation quality
- [ ] API error-state handling tests (zero balance must not mean request failure)
- [ ] Input validation and boundary tests
- [ ] Dependency and reproducible-build review

## Phase 3 — Bitcoin Core
- [ ] Identify review target and exact release/commit
- [ ] Map validation and consensus-critical code paths
- [ ] Run existing unit and functional tests
- [ ] Reproduce candidate issues only in local regtest/test environments

## Phase 4 — Post-quantum readiness
- [ ] Document current signature schemes and assumptions
- [ ] Review candidate post-quantum signature trade-offs
- [ ] Track upstream proposals and migration discussions

No phase is complete until evidence and limitations are recorded.
