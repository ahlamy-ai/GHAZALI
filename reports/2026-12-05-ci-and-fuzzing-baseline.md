# GHAZALI Research Note — 2026-12-05

## Scope

This note records verified results from the GHAZALI repository's offline tests and dependency audit. It does not claim a Bitcoin Core vulnerability.

## Verified repository results

- GitHub Actions run #39: success.
  - Commit: `2971748ee45fa8150b5cfa4e0b3c9528fb82ca3c`
  - Added deterministic mutation and arbitrary-input smoke tests for the local script classifier.
  - Pytest result: **34 passed in 0.18s**.
  - Run: https://github.com/ahlamy-ai/GHAZALI/actions/runs/47529352531
- GitHub Actions run #40: success.
  - Commit: `71ac0a6b410e39f9b2aefa0cd6c34b4f17ddd08c`
  - Added `pip-audit -r requirements.txt` to CI.
  - Audit result: **No known vulnerabilities found**.
  - Run: https://github.com/ahlamy-ai/GHAZALI/actions/runs/47529356162

## What these results establish

1. The repository's current Python test suite passes in GitHub Actions.
2. The tested script-classifier code handled the deterministic malformed/random inputs included in this suite without an exception.
3. The dependency audit did not identify a known vulnerability in the audited requirements at the time of the run.

## What these results do not establish

- No vulnerability in Bitcoin Core has been discovered or demonstrated by these tests.
- The Python classifier is not Bitcoin Core's C++ script interpreter or P2P implementation.
- The dependency audit does not audit Bitcoin Core, the operating system, or all transitive runtime components.
- This is not a full libFuzzer campaign and does not establish broad code coverage.

## Evidence-led next target

Bitcoin Core's official fuzzing documentation identifies `process_message` as a libFuzzer harness for P2P message processing and documents the Linux build/run flow. The official OSS-Fuzz coverage profile, last updated 2026-12-03 in the inspected result, listed these approximate coverage values:

| Harness | Reported coverage |
|---|---:|
| `process_message` | 7.45% |
| `process_messages` | 7.95% |
| `script` | 1.83% |

These figures are prioritization signals only. Low reported coverage is not itself a vulnerability and does not prove that uncovered code is reachable or exploitable.

## Next experiment

Run the official Bitcoin Core fuzz harnesses in an isolated Linux environment using the project's documented build configuration and seed corpus. Start with `process_message` and `process_messages`, preserve any crash input, reproduce it, minimize it, and verify whether it is a genuine defect before reporting it upstream.

## References

- Bitcoin Core fuzzing guide: https://github.com/bitcoin/bitcoin/blob/master/doc/fuzzing.md
- Bitcoin Core OSS-Fuzz profile: https://introspector.oss-fuzz.com/project-profile?project=bitcoin-core
- Bitcoin Core seed corpus repository: https://github.com/bitcoin-core/qa-assets
