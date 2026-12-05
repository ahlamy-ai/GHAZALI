# GHAZALI Fuzzing Run — 2026-12-05

## Result

The deterministic mutation harness `quantum_research/fuzz_script_exposure.py` was run locally in Termux on an Android ARM 32-bit userspace.

Observed terminal output:

```text
PASS: 50000 deterministic inputs tested
Classified: 49878
Expected input rejections: 122
Unexpected exceptions: 0
Seed: 20261205
```

## Environment

- Reported kernel architecture: `armv8l`
- Android ABI: `armeabi-v7a`
- Python: `3.14.10`
- Clang: `21.1.8`
- libFuzzer smoke test: 1,000 runs completed without a crash

## Interpretation

This is a successful deterministic robustness smoke test of the Python script classifier against generated hexadecimal inputs and mutations of a small set of script-shaped seeds.

It establishes only that this run produced no unexpected Python exceptions for the tested inputs. It does **not** establish semantic correctness, absence of bugs, Bitcoin Core coverage, cryptographic security, or a vulnerability in Bitcoin.

The 122 rejected inputs were rejected through the classifier's expected `ValueError` path for empty, malformed, or odd-length hexadecimal data.

## Next validation

Add semantic assertions for valid and invalid script templates, then compare behavior against Bitcoin Core's script parser/interpreter in a supported local test environment. Keep this Python harness separate from official Bitcoin Core libFuzzer targets.
