# Bitcoin Core network backpressure review — 2026-12-05

## Scope

This is a source-level study of already-public, fixed Bitcoin Core changes. It is not a live-node test, exploit reproduction, or a claim that GHAZALI discovered a vulnerability.

Reviewed public material:
- Bitcoin Core PR [#36665](https://github.com/bitcoin/bitcoin/pull/36665), aligning exceptional-socket monitoring between `poll()` and `select()`.
- Bitcoin Core PR [#36667](https://github.com/bitcoin/bitcoin/pull/36667), enforcing a timeout interval for peers whose send buffers remain paused.
- Official advisories [CVE-2026-117350](https://bitcoincore.org/en/2026/10/28/disclose-tcp-oom/) and [CVE-2026-117349](https://bitcoincore.org/en/2026/10/28/disclose-fpausesend-oom/).

## Review notes

### 1. Cross-platform socket event mismatch

The public fix in PR #36665 changes the `select()` backend so exceptional conditions are monitored only for sockets that are also being monitored for reads. The review discussion explains an important platform distinction: Windows uses the exceptional set to detect failed non-blocking connection attempts, while out-of-band TCP data is also reported through exceptional readiness on relevant platforms.

The security lesson is not simply “remove exceptional monitoring.” It is to keep event semantics aligned across platform backends while preserving the Windows connection-failure behavior. The associated advisory explains that, before the fix, TCP urgent data could cause additional reads while a peer was paused, bypassing the intended receive-queue backpressure on non-Linux systems.

### 2. Paused send-buffer lifetime

PR #36667 records when a peer first becomes send-paused and disconnects a peer if that pause persists beyond the timeout interval. The change adds a timestamp for the transition into the paused state and checks its age during inactivity handling.

The defensive invariant is: a peer must not remain indefinitely in a paused-send state while retaining resources. Tests should cover the transition into pause, remaining paused below the timeout, expiration beyond the timeout, and resumption/reset behavior.

### 3. Why these are not GHAZALI discoveries

Both issues were publicly reported, fixed, and disclosed by Bitcoin Core. This review reads the public fix and derives testable invariants; it does not independently reproduce the original defects or establish an affected GHAZALI-discovered version.

## GHAZALI test plan (offline/local only)

1. Model the pause-state timestamp with a deterministic fake clock.
2. Verify that the timeout is not triggered before the configured interval.
3. Verify that the timeout is triggered after the interval.
4. Verify that a new pause transition refreshes the timestamp only when transitioning from unpaused to paused.
5. Review platform-specific event-selection logic as a source invariant; do not send crafted traffic to public nodes.
6. If implementing C++ regression tests, use Bitcoin Core's own test framework and a local build, then compare behavior against the fixed release.

## Current result

- Source review: **IN PROGRESS**.
- New vulnerability discovered by GHAZALI: **NONE**.
- Public fixed issues studied: **2 PRs / 2 advisories**.
- Next high-value review area: resource accounting and queue growth under paused peers, with particular attention to whether all enqueue paths respect the same backpressure invariant.
