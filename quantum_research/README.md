# Quantum research workstream

This directory tracks defensive research on the long-term impact of quantum computing on Bitcoin.

## Current focus

- Shor's algorithm and the secp256k1 elliptic-curve discrete logarithm problem.
- Physical versus logical qubit accounting.
- Error-correction assumptions and hardware architecture.
- On-chain public-key exposure and wallet migration risk.
- Post-quantum signature schemes and protocol migration.

## First research report

See [Alice & Bob and Google resource-estimate analysis](../reports/2026-12-05-quantum-risk-alice-bob-google.md).

## Planned defensive tooling

An offline analyzer may classify Bitcoin script types and whether a public key is directly present in a user-supplied script or descriptor. It must not search for wallets, enumerate targets, recover private keys, or collect credentials.

## Evidence discipline

Every resource estimate must record:
- Source and publication date.
- Target mathematical problem.
- Physical and logical qubit counts, when provided.
- Gate counts and estimated runtime, when provided.
- Hardware architecture.
- Error rates and error-correction assumptions.
- Whether the result is a full compilation, partial compilation, or extrapolation.

Do not compare qubit counts without these assumptions.
