# Tests

This directory is reserved for deterministic, offline conformance tests.

Use published BIP test vectors and disposable test fixtures. Tests must not query Bitcoin Mainnet using generated secrets or scan for funded wallets.

Each test should state:
1. The standard and vector identifier
2. Expected output
3. Actual output
4. Whether the result passed
5. Runtime and dependency versions

A passing test is evidence for that vector, not a general security guarantee.
