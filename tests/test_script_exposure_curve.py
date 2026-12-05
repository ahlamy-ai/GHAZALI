from script_exposure import classify_script_pubkey


def test_rejects_compressed_key_outside_field():
    script = "21" + "02" + "ff" * 32 + "ac"
    result = classify_script_pubkey(script)
    assert result.script_type == "P2PK"
    assert result.public_key_exposure == "INVALID_PUBLIC_KEY_POINT"


def test_rejects_uncompressed_coordinates_outside_field():
    script = "41" + "04" + "ff" * 64 + "ac"
    result = classify_script_pubkey(script)
    assert result.script_type == "P2PK"
    assert result.public_key_exposure == "INVALID_PUBLIC_KEY_POINT"


def test_accepts_compressed_generator_point():
    generator_x = "79be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798"
    script = "21" + "02" + generator_x + "ac"
    result = classify_script_pubkey(script)
    assert result.script_type == "P2PK"
    assert result.public_key_exposure == "DIRECT_PUBLIC_KEY"


def test_accepts_uncompressed_generator_point():
    generator = (
        "04"
        "79be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798"
        "483ada7726a3c4655da4fbfc0e1108a8fd17b448a68554199c47d08ffb10d4b8"
    )
    script = "41" + generator + "ac"
    result = classify_script_pubkey(script)
    assert result.script_type == "P2PK"
    assert result.public_key_exposure == "DIRECT_PUBLIC_KEY"
