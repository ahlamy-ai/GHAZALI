# Project Loupe case study: AI-assisted Bitcoin Core vulnerability discovery

**Date:** 2026-12-05  
**Status:** Public-source case study. GHAZALI has not reproduced or independently discovered the cited issue.

## Why this matters

Bitcoin Core's 20 November 2026 advisory for CVE-2026-117348 explicitly credits an automated LLM scan through Project Loupe at Spiral. The maintainers state that the finding was validated and surfaced to the security team by a Bitcoin Core developer. This is a concrete example of AI-assisted source review contributing to a real, responsibly disclosed security fix.

## Primary sources

- Project Loupe overview: https://www.projectloupe.org/about
- Bitcoin Core advisory: https://bitcoincore.org/en/2026/11/20/disclose-orphan-inv-stall/
- Bitcoin Core PR #35878: https://github.com/bitcoin/bitcoin/pull/35878
- Bitcoin Core v32.1 source, `src/net_processing.cpp`: https://github.com/bitcoin/bitcoin/blob/v32.1/src/net_processing.cpp
- Bitcoin Core v32.1 functional test, `test/functional/p2p_tx_download.py`: https://github.com/bitcoin/bitcoin/blob/v32.1/test/functional/p2p_tx_download.py
- GitHub Security Lab Taskflow methodology: https://blog.github.com/security/how-to-scan-for-vulnerabilities-with-github-security-labs-open-source-ai-powered-framework/

## What Project Loupe is

Project Loupe describes itself as a free AI-powered vulnerability scanner for open-source Bitcoin projects. Its stated goals are to find vulnerabilities, report them responsibly, and help maintainers eliminate them. The project says users can run it with their own model access and tokens, while its own scans are funded. It lists Bitcoin Core, BDK, LDK, rust-bitcoin, Cashu, Blockstream Jade, bitcoinj, and SRI among projects in its initial testing group.

This is a model to study, not a guarantee that any AI scanner will find vulnerabilities. A scan must be followed by source-level verification, a regression test, and maintainer triage.

## Case study: duplicate transaction announcements

The public Bitcoin Core advisory says an orphan-transaction announcement path could perform excessive repeated work when duplicate transaction announcements appeared in a single inventory message. The advisory states that the fix was to process each transaction announcement only once.

The advisory attributes initial discovery to Project Loupe's automated LLM scan. The maintainers' public timeline records a report in July 2026, an independent report in August, a merged fix, and later fixed releases.

The key lesson is not the attack sequence. It is the invariant:

> Repeated equivalent announcements inside one message must not cause the same expensive transaction-announcement work to be repeated.

## Source review of the fixed implementation

In Bitcoin Core v32.1 `src/net_processing.cpp`, the inventory-message handler:
- Rejects inventory messages exceeding `MAX_INV_SZ`.
- Creates per-message seen-hash sets for transaction IDs and witness transaction IDs.
- Filters transaction announcement types against the peer's negotiated `wtxidrelay` mode.
- Skips a repeated hash in the relevant set before performing the transaction-announcement work.
- Uses separate txid and wtxid sets to preserve their distinct semantics.

The v32.1 functional test `test/functional/p2p_tx_download.py` checks:
- Duplicate announcements are handled once within one inventory message.
- The duplicate filter does not persist across separate inventory messages.
- Transaction-ID and witness-transaction-ID namespaces are tested separately.
- Mismatched announcement types are ignored according to the negotiated relay mode.

This is a review of the fixed release, not a claim that the vulnerable behavior exists in v32.1.

## GHAZALI research implications

GHAZALI should adopt a verification-first process:

1. Map the repository's components and security boundaries.
2. Identify untrusted inputs and their entry points.
3. Trace input handling through parsing, state changes, queues, and resource use.
4. Ask focused questions about invariants rather than asking an AI to "find any bug".
5. Treat every AI output as a hypothesis.
6. Require exact source locations and a clear impact argument.
7. Confirm the behavior with a harmless local regression test or fuzz harness.
8. Compare against upstream fixes and existing issues before disclosure.
9. Send suspected vulnerabilities privately to maintainers.

## Important limitations

- GHAZALI did not run Project Loupe.
- GHAZALI did not test public Bitcoin nodes.
- GHAZALI did not reproduce CVE-2026-117348.
- Reading the fixed source and its tests is not a security audit of the current codebase.
- No new vulnerability is claimed.

## Next target

A pinned-source review of Bitcoin Core v32.1 should focus on bounded work and state consistency in peer message processing, with local-only tests and no live network probing.
