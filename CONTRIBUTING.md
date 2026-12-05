# Contributing to GHAZALI

Thank you for helping improve Bitcoin security research.

## Before opening a change

- Keep experiments reproducible and deterministic.
- Prefer published standards and official test vectors.
- Use disposable test data, testnet, regtest, or assets you are authorized to test.
- Never include real recovery phrases, private keys, tokens, or personal information.
- Keep dependencies minimal and explain why new dependencies are needed.

## Pull request checklist

- [ ] The change has a clear research or defensive purpose.
- [ ] Tests are included or the reason tests are not applicable is explained.
- [ ] Commands and environment details are documented.
- [ ] Claims are labeled VERIFIED, UNPROVEN, or UNTESTED.
- [ ] Limitations and possible false positives are documented.
- [ ] No real credentials or confidential information are included.

## Evidence labels

- **VERIFIED:** independently reproducible with recorded evidence.
- **UNPROVEN:** plausible but not sufficiently reproduced.
- **UNTESTED:** not yet examined.

Passing a test vector confirms only the behavior covered by that vector; it is not a general security certification.
