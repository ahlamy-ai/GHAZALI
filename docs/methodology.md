# Research methodology

## 1. Define a testable question

Every investigation begins with a narrow question, affected component, version range, and expected security property.

## 2. Use safe test material

Use published standards test vectors, freshly generated disposable test wallets, synthetic transactions, and local Bitcoin Core regtest nodes. Never use random seed phrases to search Mainnet for funded wallets.

## 3. Reproduce

A report must include:
- Operating system and architecture
- Tool and dependency versions
- Exact commands and configuration
- Input fixture or public test-vector identifier
- Expected and actual results
- Logs with secrets removed

## 4. Classify evidence

- **VERIFIED:** repeatable test demonstrates the stated behavior.
- **UNPROVEN:** evidence is incomplete or an alternative explanation remains.
- **UNTESTED:** no experiment has been performed.

A passing standards test establishes conformance for that test case only; it does not prove an implementation is free of defects.

## 5. Responsible disclosure

Do not exploit third-party systems, access funds, or publish weaponized details before maintainers have had a reasonable opportunity to respond. Follow each project's security policy.
