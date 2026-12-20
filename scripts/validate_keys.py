#!/usr/bin/env python3
"""Validate Silver Palace AES key files, build snapshots, and cross-format consistency."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

MAIN_KEY_RE = re.compile(r"^0x[0-9A-F]{64}$")
KEY_RE = re.compile(r"^0x[0-9A-Fa-f]{64}$")
GUID_RE = re.compile(r"^[0-9A-F]{32}$")
ZERO_GUID = "00000000000000000000000000000000"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _load_json(path: Path, errors: list[str]) -> Any:
    if not path.is_file():
        errors.append(f"{path}: missing file")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{path}: invalid JSON ({exc})")
        return None


def validate_key_bundle(
    bundle_dir: Path,
    *,
    allow_keys_banner: bool = False,
    expected_archives: int | None = None,
    expected_dynamic_keys: int | None = None,
) -> list[str]:
    """Validate aes_endpoint.json, fmodel_keys.json, and keys.txt in one directory."""
    errors: list[str] = []
    ep_path = bundle_dir / "aes_endpoint.json"
    fk_path = bundle_dir / "fmodel_keys.json"
    kt_path = bundle_dir / "keys.txt"

    ep = _load_json(ep_path, errors)
    fk = _load_json(fk_path, errors)
    if ep is None or fk is None:
        return errors

    if not isinstance(ep, list) or len(ep) != 2:
        errors.append(f"{ep_path}: root must be a 2-element array")
        return errors

    main_key, dyn_list = ep[0], ep[1]
    if not isinstance(main_key, str) or not MAIN_KEY_RE.match(main_key):
        errors.append(f"{ep_path}: element 0 must match ^0x[0-9A-F]{{64}}$, got {main_key!r}")
        return errors

    if not isinstance(dyn_list, list) or len(dyn_list) == 0:
        errors.append(f"{ep_path}: element 1 must be a non-empty array")
        return errors

    if expected_dynamic_keys is not None and len(dyn_list) != expected_dynamic_keys:
        errors.append(
            f"{ep_path}: expected {expected_dynamic_keys} dynamic keys, found {len(dyn_list)}"
        )

    ep_guid_to_key: dict[str, str] = {}
    seen_keys: dict[str, str] = {}
    seen_names: set[str] = set()

    for idx, entry in enumerate(dyn_list):
        if not isinstance(entry, dict):
            errors.append(f"{ep_path}[{idx}]: entry must be an object")
            continue
        if set(entry.keys()) != {"guid", "key", "name"}:
            errors.append(
                f"{ep_path}[{idx}]: expected keys {{guid, key, name}}, got {sorted(entry.keys())}"
            )
            continue
        guid, key, name = entry["guid"], entry["key"], entry["name"]
        if not isinstance(guid, str) or not GUID_RE.match(guid):
            errors.append(f"{ep_path}[{idx}]: invalid guid {guid!r}")
            continue
        if guid == ZERO_GUID:
            errors.append(f"{ep_path}[{idx}]: dynamic array must not contain zero GUID")
        if not isinstance(key, str) or not KEY_RE.match(key):
            errors.append(f"{ep_path}[{idx}]: invalid key {key!r}")
        if not isinstance(name, str) or not name.strip():
            errors.append(f"{ep_path}[{idx}]: name must be a non-empty string")
        elif name in seen_names:
            errors.append(f"{ep_path}[{idx}]: duplicate name {name!r}")
        else:
            seen_names.add(name)

        if guid in ep_guid_to_key:
            errors.append(f"{ep_path}[{idx}]: duplicate guid {guid}")
        else:
            ep_guid_to_key[guid] = key

        if isinstance(key, str):
            norm_key = key.upper()
            if norm_key in seen_keys:
                errors.append(
                    f"{ep_path}[{idx}]: duplicate AES key for {guid} (already used by {seen_keys[norm_key]})"
                )
            else:
                seen_keys[norm_key] = guid

    # Cross-check fmodel_keys.json == aes_endpoint.json[1]
    if not isinstance(fk, list):
        errors.append(f"{fk_path}: root must be an array")
    elif fk != dyn_list:
        errors.append(
            f"{fk_path}: content does not match aes_endpoint.json[1] (len={len(fk)} vs {len(dyn_list)})"
        )

    # Validate keys.txt
    if not kt_path.is_file():
        errors.append(f"{kt_path}: missing file")
        return errors

    raw_lines = [l.rstrip("\r\n") for l in kt_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    if (
        allow_keys_banner
        and len(raw_lines) >= 2
        and " | " not in raw_lines[0]
        and set(raw_lines[1]) == {"="}
    ):
        entry_lines = raw_lines[2:]
    else:
        entry_lines = raw_lines

    if expected_archives is not None and len(entry_lines) != expected_archives:
        errors.append(
            f"{kt_path}: expected {expected_archives} entry lines, found {len(entry_lines)}"
        )

    seen_archives: set[str] = set()
    kt_dyn_guids: set[str] = set()
    for line_no, line in enumerate(entry_lines, start=1):
        parts = line.split(" | ")
        if len(parts) != 3:
            errors.append(f"{kt_path}:{line_no}: expected 2 ' | ' separators, got {line!r}")
            continue
        arch_name, guid, key = parts
        if not arch_name or arch_name != arch_name.strip():
            errors.append(f"{kt_path}:{line_no}: invalid archive name {arch_name!r}")
        elif arch_name in seen_archives:
            errors.append(f"{kt_path}:{line_no}: duplicate archive {arch_name!r}")
        else:
            seen_archives.add(arch_name)

        if not GUID_RE.match(guid):
            errors.append(f"{kt_path}:{line_no}: invalid guid {guid!r}")
            continue
        if not KEY_RE.match(key):
            errors.append(f"{kt_path}:{line_no}: invalid key {key!r}")
            continue

        if guid == ZERO_GUID:
            if key != main_key:
                errors.append(f"{kt_path}:{line_no}: zero GUID key mismatch with main key")
        else:
            kt_dyn_guids.add(guid)
            expected_key = ep_guid_to_key.get(guid)
            if expected_key is None:
                errors.append(f"{kt_path}:{line_no}: GUID {guid} missing from aes_endpoint.json")
            elif key != expected_key:
                errors.append(f"{kt_path}:{line_no}: key mismatch for GUID {guid}")

    missing_in_kt = set(ep_guid_to_key.keys()) - kt_dyn_guids
    if missing_in_kt:
        errors.append(
            f"{kt_path}: {len(missing_in_kt)} endpoint GUID(s) absent from keys.txt (e.g. {sorted(missing_in_kt)[0]})"
        )

    return errors


def validate_repository(repo_root: Path) -> list[str]:
    """Validate root files, builds/index.json, and all archived build folders."""
    errors: list[str] = []

    index_path = repo_root / "builds" / "index.json"
    index = _load_json(index_path, errors)
    if index is None:
        return errors

    builds = index.get("builds")
    if not isinstance(builds, list) or not builds:
        errors.append(f"{index_path}: 'builds' must be a non-empty array")
        return errors

    root_mirror = index.get("root_mirrors", {})
    mirrored_dir: Path | None = None

    for item in builds:
        rel_path = item.get("path")
        if not isinstance(rel_path, str):
            errors.append(f"{index_path}: build entry missing 'path'")
            continue
        bdir = repo_root / rel_path
        meta_path = bdir / "metadata.json"
        meta = _load_json(meta_path, errors)
        if meta is None:
            continue

        for req_key in (
            "schema_version",
            "game",
            "engine",
            "region",
            "build",
            "release_date",
            "verification_status",
            "extractor",
            "archives",
            "keys",
        ):
            if req_key not in meta:
                errors.append(f"{meta_path}: missing required field '{req_key}'")

        arch_total = meta.get("archives", {}).get("total")
        dyn_count = meta.get("keys", {}).get("unique_dynamic")
        if arch_total != item.get("archive_count"):
            errors.append(f"{meta_path}: archive_count mismatch with builds/index.json")
        if dyn_count != item.get("dynamic_key_count"):
            errors.append(f"{meta_path}: dynamic_key_count mismatch with builds/index.json")

        errors.extend(
            validate_key_bundle(
                bdir,
                allow_keys_banner=True,
                expected_archives=arch_total,
                expected_dynamic_keys=dyn_count,
            )
        )

        if (
            meta.get("region") == root_mirror.get("region")
            and meta.get("build") == root_mirror.get("build")
        ):
            mirrored_dir = bdir

    # Validate root matches mirrored latest build
    if mirrored_dir is None:
        errors.append(f"{index_path}: root_mirrors target not found in builds list")
    else:
        errors.extend(validate_key_bundle(repo_root, allow_keys_banner=False))
        for fname in ("aes_endpoint.json", "fmodel_keys.json", "keys.txt"):
            if _sha256(repo_root / fname) != _sha256(mirrored_dir / fname):
                errors.append(f"{fname}: root file differs from {mirrored_dir / fname}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Path to the repository root",
    )
    args = parser.parse_args()

    errors = validate_repository(args.repo_root)
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    index = json.loads((args.repo_root / "builds" / "index.json").read_text(encoding="utf-8"))
    print(f"VALIDATION PASSED ({len(index['builds'])} archived build(s) + root verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
