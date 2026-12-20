# Contributing to silver-palace-keys

Contributions that improve documentation, validation scripts, or verified build metadata are welcome.

## Strict Repository Rules

1. **Keys and metadata only.** Never upload game binaries, `.pak`/`.utoc`/`.ucas` archives, extracted `.uasset`s, models, textures, or audio.
2. **Verified dumps only.** Never fabricate, guess, or copy unverified keys from third-party repos without confirming extraction provenance and archive index decryption.
3. **Preserve history and stable URLs.** Do not overwrite historical snapshots under `builds/<region>/<build>/` or break root schemas (`aes_endpoint.json`, `fmodel_keys.json`, `keys.txt`).
4. **Honest attribution.** Credit the actual key extractor in `metadata.json` (`extractor`) and release notes.

---

## Reporting a New Build or Missing Key

- Use the **[New Game Build / Region](../../issues/new?template=new-build.yml)** template when a new patch drops and keys need updating.
- Use the **[Missing or Invalid Key](../../issues/new?template=key-issue.yml)** template if an archive fails decryption, noting your exact FModel build hash and profile (`GAME_SilverPalace` vs `GAME_UE5_4`).

---

## Adding or Updating a Build (Maintainer Release Checklist)

1. **Archive the snapshot under `builds/<region>/<build>/`:**
   - Copy `aes_endpoint.json`, `fmodel_keys.json`, and `keys.txt` into `builds/<region>/<build>/`.
   - Create `builds/<region>/<build>/metadata.json` with accurate `build`, `package_version`, `region`, `release_date`, `release_tag`, `verification_status`, `extractor`, archive/key counts, and `known_quirks`.
2. **Update `builds/index.json`:**
   - Add the new build entry at the top of `builds`, mark the previous build for that region `"status": "archived"`, and update `latest.<region>`.
3. **Mirror latest Global build to root:**
   - Update root `aes_endpoint.json`, `fmodel_keys.json`, `keys.txt` (do **not** alter key values).
   - Update badges, build tables, and counts in `README.md`, `README.zh-CN.md`, and `README.vi.md`.
   - Add a new entry in `CHANGELOG.md`.
4. **Run local validation before committing:**
   ```bash
   python scripts/validate_keys.py
   python -m unittest discover -s tests -v
   ```
5. **Commit, push to `main`, and tag release `v<build>`:**
   - Verify raw endpoints (`main` and commit-pinned) return HTTP `200` and match the expected key count.
   - Keep `LICENSE` (`CC0-1.0`) unchanged.
