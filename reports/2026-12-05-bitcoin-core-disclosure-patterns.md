# Defensive research leads from public Bitcoin Core disclosures

**Date:** 2026-12-05  
**Status:** Literature review only. GHAZALI has not reproduced any Bitcoin Core vulnerability.

## Why this review matters

Bitcoin Core publishes a coordinated security disclosure process and historical advisories. Those disclosures provide evidence-based categories for defensive code review. They do not authorize testing third-party nodes or imply that the same defects remain present in current versions.

## Primary sources

- Bitcoin Core security advisories: https://bitcoincore.org/en/security-advisories/
- Bitcoin Core security policy: https://github.com/bitcoin/bitcoin/security/
- Bitcoin Core fuzzing documentation: https://github.com/bitcoin/bitcoin/blob/master/doc/fuzzing.md
- Bitcoin Core issue reporting guidance: https://bitcoin.org/en/bitcoin-core/contribute/issues
- Bitcoin Development mailing-list discussion of the updated disclosure policy (22 October 2026): https://mirror.b10c.me/lists/bitcoindev/1ehBdwhbU-1cUjU5SjRxn75XNUBvIfNbkfqPCJRFPlOfsBu5gHWotmNRNxcMirTl1baT2H-zBfJMeWM6rl-XJG8zV6gHf8vQ9b_TRB9vnIk%3D%40antoinep.com/

## Defensive patterns visible in public advisories

The public advisory index includes examples in these broad classes:

1. **Peer-to-peer message handling:** malformed or adversarial network messages can expose parser, state-machine, and resource-management defects.
2. **Orphan transaction bookkeeping:** unbounded or poorly bounded bookkeeping can create availability risks.
3. **Resource exhaustion:** memory, CPU, disk, and queue growth need explicit limits and regression tests.
4. **Block and script processing:** memory lifetime, validation edge cases, and unusual input combinations require careful testing.
5. **Cross-platform behavior:** assumptions about operating-system networking and integer widths can create platform-specific defects.

Recent public advisories include CVE-2026-117348 (orphan announcement-related node stall), CVE-2026-117349 (memory growth involving paused pre-BIP31 peers), CVE-2026-117350 (TCP urgent-data-related memory growth on non-Linux platforms), and CVE-2026-117346 (undo-file overflow under extreme conditions). These identifiers are leads for reading the maintainers' advisories and affected-version information, not instructions to reproduce an attack against a live node.

## Signals from other research teams

### Google Quantum AI

Google's March 2026 paper recommends preparing post-quantum migration and describes a zero-knowledge-proof approach to substantiate resource estimates without publishing the underlying attack circuits. It also recommends reducing unnecessary public-key exposure and address reuse. GHAZALI should adopt the principle of publishing verifiable evidence while withholding operational attack material that could enable theft.

Source: https://research.google/blog/safeguarding-cryptocurrency-by-disclosing-quantum-vulnerabilities-responsibly/

### OSS-Fuzz

Bitcoin Core's own fuzzing documentation says the project participates in Google's OSS-Fuzz. This is a useful model for GHAZALI: deterministic harnesses, continuous fuzzing, corpus management, regression tests, and minimized crash cases in isolated builds.

Source: https://github.com/bitcoin/bitcoin/blob/master/doc/fuzzing.md

## GHAZALI's next safe experiments

1. Review a pinned Bitcoin Core release and record its exact commit.
2. Identify parsers and state transitions from source code, without probing public nodes.
3. Build or reuse local unit/fuzz harnesses from the project's documented workflow.
4. Start with synthetic malformed inputs and resource-bound invariants.
5. Preserve every crash as a minimized regression test.
6. Confirm whether an issue is already fixed or known before reporting.
7. Submit suspected security issues privately through the official process; do not publish exploit details prematurely.

## Disclosure path

Bitcoin Core's published security policy directs security reports to `security@bitcoincore.org`. Follow the current policy and do not place sensitive vulnerability details in public GitHub issues.

## Conclusion

The public advisories suggest productive defensive review themes, especially network message state handling and resource bounds. They do not establish a new vulnerability in the current Bitcoin Core release. GHAZALI's next milestone is a pinned-source review plus local regression/fuzz tests, not remote exploitation.
