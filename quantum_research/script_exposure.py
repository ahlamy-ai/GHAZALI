"""Offline classifier for common Bitcoin scriptPubKey templates.

This tool only inspects script hex explicitly supplied by the user.
It performs no network access, blockchain scanning, key recovery, or wallet lookup.
"""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass

SECP256K1_P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F


@dataclass(frozen=True)
class Classification:
    script_type: str
    public_key_exposure: str
    explanation: str


def _valid_secp256k1_pubkey(key: bytes) -> bool:
    """Check SEC compressed/uncompressed encoding and secp256k1 curve membership."""
    if len(key) == 33 and key[0] in (0x02, 0x03):
        x = int.from_bytes(key[1:], "big")
        if x >= SECP256K1_P:
            return False
        rhs = (pow(x, 3, SECP256K1_P) + 7) % SECP256K1_P
        # secp256k1 p == 3 (mod 4), so this computes a square-root candidate.
        y = pow(rhs, (SECP256K1_P + 1) // 4, SECP256K1_P)
        if pow(y, 2, SECP256K1_P) != rhs:
            return False
        # The prefix encodes the required y parity.
        return (y & 1) == (key[0] & 1) or y == 0

    if len(key) == 65 and key[0] == 0x04:
        x = int.from_bytes(key[1:33], "big")
        y = int.from_bytes(key[33:65], "big")
        if x >= SECP256K1_P or y >= SECP256K1_P:
            return False
        return pow(y, 2, SECP256K1_P) == (pow(x, 3, SECP256K1_P) + 7) % SECP256K1_P

    return False


def classify_script_pubkey(script_hex: str) -> Classification:
    """Classify common output scripts and whether a public key is in the script."""
    if not isinstance(script_hex, str):
        raise TypeError("script_hex must be a string")

    value = re.sub(r"\s+", "", script_hex).lower()
    if value.startswith("0x"):
        value = value[2:]
    if not value or len(value) % 2 or not re.fullmatch(r"[0-9a-f]+", value):
        raise ValueError("provide non-empty, even-length hexadecimal script bytes")

    script = bytes.fromhex(value)

    # Pay-to-public-key: direct push of a compressed or uncompressed secp256k1 key.
    if len(script) in (35, 67) and script[-1] == 0xAC:
        key_len = script[0]
        key = script[1:-1]
        valid_shape = (
            (key_len == 33 and len(key) == 33 and key[0] in (0x02, 0x03))
            or (key_len == 65 and len(key) == 65 and key[0] == 0x04)
        )
        if valid_shape:
            if not _valid_secp256k1_pubkey(key):
                return Classification(
                    "P2PK",
                    "INVALID_PUBLIC_KEY_POINT",
                    "The script has a P2PK-like shape, but its public-key bytes are not a valid secp256k1 curve point.",
                )
            return Classification(
                "P2PK",
                "DIRECT_PUBLIC_KEY",
                "The output script directly contains a structurally valid secp256k1 public-key point.",
            )

    # Pay-to-public-key-hash.
    if len(script) == 25 and script[:3] == bytes.fromhex("76a914") and script[-2:] == bytes.fromhex("88ac"):
        return Classification(
            "P2PKH",
            "HASH_ONLY_IN_OUTPUT",
            "The output contains a 20-byte public-key hash, not the public key itself. A spend normally reveals the public key.",
        )

    # Pay-to-script-hash.
    if len(script) == 23 and script[:2] == bytes.fromhex("a914") and script[-1:] == b"\x87":
        return Classification(
            "P2SH",
            "NOT_DETERMINABLE_FROM_OUTPUT",
            "The output contains a redeem-script hash. Inspecting the redeem script and spend data is required.",
        )

    # Native SegWit v0: P2WPKH.
    if len(script) == 22 and script[:2] == bytes.fromhex("0014"):
        return Classification(
            "P2WPKH",
            "HASH_ONLY_IN_OUTPUT",
            "The output contains a 20-byte public-key hash. The spending witness normally reveals the public key.",
        )

    # Native SegWit v0: P2WSH.
    if len(script) == 34 and script[:2] == bytes.fromhex("0020"):
        return Classification(
            "P2WSH",
            "NOT_DETERMINABLE_FROM_OUTPUT",
            "The output contains a 32-byte witness-script hash. Inspecting the witness script and spend data is required.",
        )

    # Taproot witness v1 output: OP_1 PUSH32 <x-only output key>.
    if len(script) == 34 and script[:2] == bytes.fromhex("5120"):
        return Classification(
            "P2TR",
            "DIRECT_X_ONLY_OUTPUT_KEY",
            "The output directly contains a 32-byte x-only Taproot output key. This is not the corresponding private key.",
        )

    if script[:1] == b"\x6a":
        return Classification(
            "OP_RETURN",
            "NO_SPENDABLE_KEY",
            "This is an unspendable data-carrier output template; it does not represent a spendable wallet output.",
        )

    return Classification(
        "UNKNOWN_OR_UNSUPPORTED",
        "NOT_DETERMINED",
        "The script does not match a template supported by this initial classifier.",
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Classify a user-supplied Bitcoin scriptPubKey without network access."
    )
    parser.add_argument("script_hex", help="scriptPubKey bytes encoded as hexadecimal")
    args = parser.parse_args()
    print(json.dumps(asdict(classify_script_pubkey(args.script_hex)), indent=2))


if __name__ == "__main__":
    main()
