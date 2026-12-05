# Bitcoin quantum-risk update: Alice & Bob and Google resource estimates

**Research date:** 2026-12-05  
**Status:** Literature review; no quantum attack reproduced by GHAZALI.

## Executive summary

A preprint by Alice & Bob, submitted to the IACR Cryptology ePrint Archive as Paper 2026/2665, estimates that solving the elliptic-curve discrete logarithm problem on secp256k1 could require at most about 30,000 superconducting cat qubits and about one hour under the paper's modeled assumptions. Alice & Bob's newsroom gives a more specific balanced configuration of 29,588 physical qubits and 61.8 minutes.

This is a resource estimate for a hypothetical fault-tolerant machine, not a demonstration that a Bitcoin key has been recovered. The paper's full end-to-end compilation is for RSA-2048; the secp256k1 estimate reuses operations compiled for RSA-2048.

## Primary sources

1. Alice & Bob / IACR ePrint, Paper 2026/2665: https://eprint.iacr.org/2026/2665
2. Alice & Bob newsroom, 29 October 2026: https://alice-bob.com/newsroom/alice-bob-sets-record-low-for-quantum-resources-required-to-break-internet-encryption/
3. Google Quantum AI / Google Research, 31 March 2026: https://research.google/blog/safeguarding-cryptocurrency-by-disclosing-quantum-vulnerabilities-responsibly/
4. Google whitepaper: https://quantumai.google/static/site-assets/downloads/cryptocurrency-whitepaper.pdf
5. CoinDesk coverage, 29 October 2026: https://www.coindesk.com/tech/2026/10/29/new-quantum-model-slashes-hardware-needed-to-break-bitcoin-keys-by-17-times

## What the Alice & Bob estimate actually says

The IACR preprint describes Shor's algorithm compiled for superconducting cat-qubit architectures. Its abstract states that, reusing operations compiled for RSA-2048, solving ECDLP on secp256k1 requires at most 30,000 cat qubits and about one hour.

The company's newsroom reports the balanced estimate as:
- 29,588 physical cat qubits.
- 61.8 minutes.
- A model with no bit-flips during computation.

The paper specifies a 1 microsecond error-correction cycle, a 10 microsecond reaction time, circuit-level phase-flip noise of 5 × 10^-4, and no bit-flips for its headline configuration. The paper relates the no-bit-flip assumption to a bit-flip time of about 100 years. It also discusses an additional error-correction layer that relaxes the bit-flip condition, with a higher resource cost in the RSA configuration.

These are demanding hardware assumptions. They are not capabilities of an available Bitcoin-breaking quantum computer.

## Comparison with Google (March 2026)

Google's public estimate for ECDLP-256 gives two circuit options:
- Fewer than 1,200 logical qubits and 90 million Toffoli gates.
- Fewer than 1,450 logical qubits and 70 million Toffoli gates.

Google estimates fewer than 500,000 physical superconducting qubits and execution in minutes under its hardware assumptions.

The Alice & Bob and Google numbers are not directly interchangeable:
- They use different physical-qubit architectures.
- They use different error-correction and hardware assumptions.
- Their circuit compilation and resource-accounting approaches differ.
- A physical-qubit count alone does not measure practical readiness; error rates, connectivity, cycle time, decoder latency, gate depth, and reliability matter.

Therefore, the ratio of roughly 17 is a comparison of headline physical-qubit estimates, not proof that a practical attack is 17 times closer.

## Bitcoin implications

Bitcoin's ECDSA and Schnorr signatures use secp256k1. Shor's algorithm, on a sufficiently capable fault-tolerant quantum computer, could solve the elliptic-curve discrete logarithm problem and recover a private scalar from a corresponding public key.

Risk depends on whether the public key is exposed:
- Some older output types place a public key directly in the locking script.
- Pay-to-public-key-hash and pay-to-witness-public-key-hash outputs generally reveal the public key when spent.
- Taproot outputs commit to an x-only public key in the output, so the public key is visible on-chain.

A roughly 62-minute estimate is longer than Bitcoin's approximately 10-minute average block interval. That makes the specific one-hour configuration unsuitable for a straightforward race against a newly broadcast transaction before its confirmation. It does not remove the longer-term concern for coins whose relevant public keys are already exposed and remain spendable.

The 10-minute comparison is not a complete security analysis: confirmation times vary, and the Alice & Bob paper also presents a faster, larger-qubit trade-off for other benchmark problems. Its newsroom table marks the secp256k1 fast configuration as not applicable in the reported table. Do not infer an unreported fast Bitcoin attack time.

## Evidence classification

| Claim | Status | Reason |
|---|---|---|
| Shor's algorithm can solve the elliptic-curve discrete logarithm problem in principle | VERIFIED (theory) | Established quantum algorithmic result |
| Bitcoin signatures rely on secp256k1 | VERIFIED | Bitcoin protocol and published specifications |
| Alice & Bob published a 2026 resource estimate for secp256k1 | VERIFIED | IACR ePrint 2026/2665 and company release |
| 29,588 cat qubits / 61.8 minutes is a practical demonstrated attack | UNPROVEN / NOT DEMONSTRATED | Resource estimate only; no such machine demonstrated |
| Google estimated under 500,000 physical qubits for ECDLP-256 | VERIFIED (published estimate) | Google Research, 31 March 2026 |
| Bitcoin is currently being broken by such a quantum machine | UNPROVEN | No demonstrated cryptographically relevant quantum computer |
| Early-2030s convergence is guaranteed | UNPROVEN | Forecast, not a guaranteed engineering schedule |

## GHAZALI research plan

1. Maintain a source-linked table of quantum resource estimates, including architecture and assumptions.
2. Build an educational threat model for public-key exposure by Bitcoin output type.
3. Create an offline checker that classifies user-provided scripts or descriptors without scanning for third-party targets.
4. Review post-quantum signature candidates and migration proposals from primary standards sources.
5. Track Bitcoin ecosystem proposals and wallet migration implications.
6. Have technical conclusions independently reviewed before presenting them as research findings.

## Scope and safety

GHAZALI will not attempt to recover private keys from third-party public keys, scan funded wallets, or build credential-discovery tooling. Research will use published data, synthetic examples, local test vectors, regtest/testnet, and explicitly authorized assets.

## Conclusion

The Alice & Bob result is a meaningful reduction in a theoretical resource estimate and strengthens the case for preparing migration plans. It is not evidence that Bitcoin has been cracked, nor does it establish a date when such an attack becomes practical. GHAZALI's contribution should be careful measurement, reproducible analysis, and defensive migration tooling—not claims of a break that has not occurred.
