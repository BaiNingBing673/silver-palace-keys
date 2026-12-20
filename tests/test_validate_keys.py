"""Unit tests for scripts/validate_keys.py."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import validate_keys  # noqa: E402

MAIN_KEY = "0x" + "A" * 64
DYN_GUID = "0123456789ABCDEF0123456789ABCDEF"
DYN_KEY = "0x" + "B" * 64
ZERO_GUID = "00000000000000000000000000000000"


def _write_bundle(
    directory: Path,
    *,
    main_key: str = MAIN_KEY,
    dyn_entries: list[dict[str, str]] | None = None,
    fmodel_entries: list[dict[str, str]] | None = None,
    keys_lines: list[str] | None = None,
) -> None:
    if dyn_entries is None:
        dyn_entries = [{"guid": DYN_GUID, "key": DYN_KEY, "name": "pakchunk1.pak"}]
    if fmodel_entries is None:
        fmodel_entries = dyn_entries
    if keys_lines is None:
        keys_lines = [
            f"pakchunk0.pak | {ZERO_GUID} | {main_key}",
            f"pakchunk1.pak | {DYN_GUID} | {DYN_KEY}",
        ]
    (directory / "aes_endpoint.json").write_text(
        json.dumps([main_key, dyn_entries]), encoding="utf-8"
    )
    (directory / "fmodel_keys.json").write_text(
        json.dumps(fmodel_entries), encoding="utf-8"
    )
    (directory / "keys.txt").write_text("\n".join(keys_lines) + "\n", encoding="utf-8")


class ValidateKeysTests(unittest.TestCase):
    def test_valid_bundle_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            _write_bundle(d)
            errors = validate_keys.validate_key_bundle(d, expected_archives=2, expected_dynamic_keys=1)
            self.assertEqual(errors, [])

    def test_duplicate_guid_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            _write_bundle(
                d,
                dyn_entries=[
                    {"guid": DYN_GUID, "key": DYN_KEY, "name": "a.pak"},
                    {"guid": DYN_GUID, "key": "0x" + "C" * 64, "name": "b.pak"},
                ],
            )
            errors = validate_keys.validate_key_bundle(d)
            self.assertTrue(any("duplicate guid" in e for e in errors), errors)

    def test_duplicate_aes_key_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            other_guid = "F" * 32
            _write_bundle(
                d,
                dyn_entries=[
                    {"guid": DYN_GUID, "key": DYN_KEY, "name": "a.pak"},
                    {"guid": other_guid, "key": DYN_KEY, "name": "b.pak"},
                ],
                keys_lines=[
                    f"a.pak | {DYN_GUID} | {DYN_KEY}",
                    f"b.pak | {other_guid} | {DYN_KEY}",
                ],
            )
            errors = validate_keys.validate_key_bundle(d)
            self.assertTrue(any("duplicate AES key" in e for e in errors), errors)

    def test_cross_format_mismatch_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            _write_bundle(
                d,
                keys_lines=[
                    f"pakchunk0.pak | {ZERO_GUID} | {MAIN_KEY}",
                    f"pakchunk1.pak | {DYN_GUID} | {'0x' + 'D' * 64}",
                ],
            )
            errors = validate_keys.validate_key_bundle(d)
            self.assertTrue(any("key mismatch" in e for e in errors), errors)

    def test_invalid_guid_format_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            _write_bundle(
                d,
                dyn_entries=[{"guid": "not_a_guid", "key": DYN_KEY, "name": "a.pak"}],
            )
            errors = validate_keys.validate_key_bundle(d)
            self.assertTrue(any("invalid guid" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
