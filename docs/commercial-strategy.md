# GHAZALI — Commercial Strategy

## Objective

Build a credible, independently verifiable Bitcoin security research project that can earn income through legitimate research, sponsorship, grants, and professional services.

Revenue is a goal, not a promise. No vulnerability, security break, customer, grant, or revenue claim may be published unless supported by evidence.

## Priority workstreams

1. **Technical credibility**
   - Implement offline conformance tests for BIP39, BIP32, BIP44, BIP49, BIP84, and Bech32.
   - Compare outputs with published standards and official test vectors.
   - Record environment, commands, expected output, actual output, and test status.
2. **Useful security tooling**
   - Build safe tools for validating derivation paths, address encodings, public-key handling, and wallet configuration.
   - Keep test fixtures deterministic and use test keys or keys explicitly supplied by the owner.
   - Never search for third-party wallet secrets or retain credentials discovered by scanning.
3. **Responsible vulnerability research**
   - Review public Bitcoin-related code and documented protocols.
   - Test only local environments, regtest/testnet, or targets explicitly authorized by their owners.
   - Follow each security program's published scope and disclosure rules.
4. **Public research**
   - Publish concise technical notes with reproducible evidence.
   - Label every claim VERIFIED, UNPROVEN, or UNTESTED.
   - Document limitations and negative results as carefully as positive results.

## Revenue paths

| Path | What GHAZALI must demonstrate |
|---|---|
| Research grants | A clear research question, milestones, public outputs, and a realistic budget |
| Sponsorship | Consistent useful work, transparent governance, and a public roadmap |
| Bug bounties | A valid in-scope vulnerability with reproducible impact and responsible disclosure |
| Paid audits | Demonstrable expertise, a defined audit method, sample reports, and clear service boundaries |
| Developer tools | A useful, maintained tool with documentation, tests, and real users |

## First milestones

- [ ] Add deterministic tests based on published BIP test vectors.
- [ ] Add continuous integration so tests run on every change.
- [ ] Publish the first evidence-based technical report.
- [ ] Prepare a concise project profile and sponsorship/grant brief.
- [ ] Identify legitimate security programs whose published scope matches the work.

## Evidence and integrity rules

- Do not claim that Bitcoin, a wallet, or an encryption system has been broken without independently reproducible evidence.
- Do not describe a failed request, timeout, or API error as a zero balance or a successful test.
- Do not publish private keys, recovery phrases, personal data, or confidential vulnerability details.
- Distinguish confirmed findings from hypotheses and untested ideas.
- Never promise a funder, sponsor, or client a result that research has not established.

## Initial status

All commercial paths are **UNTESTED**. The project has no verified revenue, sponsors, grants, paid clients, or confirmed Bitcoin vulnerabilities at this stage.
