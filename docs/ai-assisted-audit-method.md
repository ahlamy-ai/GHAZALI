# GHAZALI AI-assisted audit method

## Principle

AI can help generate hypotheses, but an AI statement is not a finding. Every candidate must be checked against source code, component intent, attacker-controlled inputs, and a reproducible local test.

Project Loupe's credited Bitcoin Core discovery and GitHub Security Lab's Taskflow approach show why focused component analysis and verification are more useful than broad prompts such as "find all vulnerabilities".

## Audit stages

### 1. Establish scope

Record:
- Repository and exact commit/tag.
- License and supported versions.
- Components and trust boundaries.
- Build/test environment.
- Explicitly authorized targets.

### 2. Map the component

For each component, identify:
- Purpose and expected behavior.
- Entry points.
- Untrusted inputs.
- Privileges and trust assumptions.
- Sensitive data and security-relevant state.
- Resource limits and cleanup paths.

### 3. Form narrow hypotheses

Examples of defensive questions:
- Is every attacker-controlled collection bounded before expensive processing?
- Can duplicate inputs cause repeated work or inconsistent state?
- Are identifiers from different namespaces kept distinct?
- Are state transitions valid under reordered, repeated, or interrupted inputs?
- Are integer conversions and allocation sizes safe on supported platforms?
- Do errors fail closed without corrupting state?

### 4. Verify with evidence

A candidate is not verified until the researcher has:
- Exact source file, function, and line range.
- A trace from attacker-controlled input to the affected operation.
- A violated security invariant.
- A bounded, harmless local regression test or fuzz case.
- A demonstrated impact in the isolated test environment.
- A check for existing fixes, duplicate reports, and intended behavior.

### 5. Triage

Label each candidate:
- **VERIFIED:** reproducible with evidence.
- **PLAUSIBLE:** source path suggests risk, but reproduction or impact is incomplete.
- **DISPROVEN:** test or source review shows the behavior is safe or intended.
- **DUPLICATE/FIXED:** already reported or fixed upstream.
- **UNTESTED:** insufficient evidence.

### 6. Disclose responsibly

Do not test public nodes without authorization. Do not publish exploit details for an unresolved issue. Follow the project's current security policy and use its private reporting channel.

## Candidate report template

- Project/version/commit:
- Component:
- Entry point:
- Untrusted input:
- Expected invariant:
- Observed behavior:
- Source evidence:
- Local test:
- Impact:
- Preconditions:
- Existing issue/fix check:
- Verdict:
- Private disclosure status:

## GHAZALI first source-review target

Bitcoin Core v32.1:
- `src/net_processing.cpp`
- `test/functional/p2p_tx_download.py`

The initial review note is in [the Project Loupe case study](../reports/2026-12-05-project-loupe-case-study.md). This is a study of a fixed public issue and the verification method, not a new vulnerability claim.
