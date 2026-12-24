# Silver Palace AES Keys (`BaiNingBing673/silver-palace-keys`)

**English** | [简体中文](README.zh-CN.md) | [Tiếng Việt](README.vi.md)

[![Build](https://img.shields.io/badge/Build-1.0.1.21%20(Global)-2ea44f?style=flat-square)](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.21)
[![Keys](https://img.shields.io/badge/Dynamic%20Keys-740%20%2B%20Main-0969da?style=flat-square)](aes_endpoint.json)
[![Archives](https://img.shields.io/badge/Archives-1%2C883%20(100%25)-0969da?style=flat-square)](keys.txt)
[![Engine](https://img.shields.io/badge/Engine-UE%205.4%20(IoStore)-6e7681?style=flat-square)](https://github.com/FabianFG/CUE4Parse)
[![License](https://img.shields.io/badge/License-CC0--1.0-6e7681?style=flat-square)](LICENSE)

Verified **Silver Palace AES Keys** archive for **Silver Palace** (Elementa / Happy Elements, Unreal Engine 5.4). Maintained and extracted directly from the live PC Global client by **[BaiNingBing673](https://github.com/BaiNingBing673)** for **Silver Palace FModel** workflows, **Silver Palace datamining**, and **UE5** interoperability tools.

> **Keys & metadata only.** This repository hosts AES-256 decryption keys, FModel endpoints, and verification metadata. It does **not** distribute game binaries, models, textures, audio, or copyrighted assets.

---

## Support Status & Game Builds

| Region | Game Build | Pkg Ver | Updated | Archives (`.pak` / `.utoc`) | Dynamic Keys | Verification | Snapshot |
|---|---|---|---|---:|---:|---|---|
| **PC Global** (`glb_release`) | `1.0.1.21` | `1.0.1.0` | `2026-12-24` | `1,883` (`953` / `930`) | `740` (+ main) | Verified (`0` missing) | [Latest (`root`)](.) · [`builds/global/1.0.1.21`](builds/global/1.0.1.21) · [`v1.0.1.21`](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.21) |
| **PC Global** (`glb_release`) | `1.0.1.16` | `1.0.1.0` | `2026-12-20` | `1,691` (`855` / `836`) | `678` (+ main) | Verified (`0` missing) | [`builds/global/1.0.1.16`](builds/global/1.0.1.16) · [`v1.0.1.16`](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.16) |
| **PC Global** | `1.0.1.3` | — | `2026-12-15` | `1,430` (`718` / `712`) | `593` (+ main) | Verified (`0` missing) | [`builds/global/1.0.1.3`](builds/global/1.0.1.3) · [`v1.0.1.3-r2`](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.3-r2) |

Machine-readable build registry: [`builds/index.json`](builds/index.json).

### Build `1.0.1.21` Breakdown
- **Total archives:** `1,883` (`953` `.pak` + `930` `.utoc`)
- **Encryption split:** `1,581` verified encrypted (`650` main static key + `1,233` dynamic per-package entries) · `302` unencrypted
- **Unique dynamic key GUIDs:** `740` · **Missing / failed:** `0`

---

## Data Formats

Root files always mirror the latest verified Global build (`1.0.1.21`) at stable URLs so existing FModel configurations and scripts never break:

| File | Format | Contents | Raw URL (`main`) |
|---|---|---|---|
| [`aes_endpoint.json`](aes_endpoint.json) | `[mainKey, [{guid, key, name}, ...]]` | Main static key + `740` dynamic keys for FModel Dynamic AES | [`aes_endpoint.json`](https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/aes_endpoint.json) |
| [`fmodel_keys.json`](fmodel_keys.json) | `[{guid, key, name}, ...]` | Dynamic key list (`740` entries, without main key) | [`fmodel_keys.json`](https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/fmodel_keys.json) |
| [`keys.txt`](keys.txt) | `<file> \| <GUID> \| <key>` | Complete `1,883`-line per-archive reference | [`keys.txt`](https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/keys.txt) |
| [`builds/index.json`](builds/index.json) | JSON registry | Region, build, date, counts, and paths for all archived builds | [`builds/index.json`](https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/builds/index.json) |

- **Main static key** (GUID `00000000000000000000000000000000`):
  ```text
  0x3389B9E5E78537D4E1F2A5955DDB390DE62A20AF5AED733E52B1FC7C93E2F6BA
  ```
- **GUID convention:** FModel `FGuid.ToString()` format (32 uppercase hex characters, 4-byte little-endian groups swapped to big-endian display). See [`docs/INTEGRATION.md`](docs/INTEGRATION.md) for conversion code.

---

## FModel Setup

1. **Use FModel built `2026-12-14+` (`394a244` / CUE4Parse `cdfa8a2` or newer) and select `Silver Palace` (`GAME_SilverPalace`).**
   - Current `GAME_SilverPalace` uses standard AES-256-ECB (not the closed-beta Blake3+XOR crypto) and skips Silver Palace's extra `8` bytes in `FIoContainerHeader` along with custom mesh/material layouts.
   - Plain `UE 5.4` (`GAME_UE5_4`) mounts directory indices, but fails on asset open with `ParserException: Invalid bool value (19)` in `ContainerHeader` on `pakchunk >= 2` (such as `pakchunk19F`).
   - Pre-`2026-12-14` FModel builds (e.g., `nov-2026`) lack the release `GAME_SilverPalace` update.
2. **Directory:** point FModel to `...\SilverPalace\Content\Paks`, a specific `...\SilverPalace\Saved\PersistentDownloadDir\Paks\<patch>\` folder, or a consolidated hardlink directory of the current install's `SilverPalace\` `.pak`/`.utoc`/`.ucas` files.
   - Do **not** include Chromium CEF3 locale `.pak` files from `Engine\Binaries\ThirdParty\CEF3\`.
3. **Settings → Endpoint Configuration → AES:**
   - **Type:** `Dynamic` (custom URL)
   - **URL:**
     ```text
     https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/aes_endpoint.json
     ```
   - **Expression (JSONPath):** `$[*]`
4. Open **Directory → AES → Refresh**, then press **`F5`** to reload archives.

### Character Mesh Paths
```text
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Combat/SK_<Character>Default_C_Body01.uasset
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Combat/SK_<Character>Default_C_Face01.uasset
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Show/SK_<Character>Default_U_Face01.uasset
```
Open inside `Meshes/Combat/` or `Meshes/Show/` and double-click `SK_*.uasset` directly (not the parent `Meshes/` folder; ignore `*_Skeleton`, `*_PhysicsAsset`, `*_Physics_Rendering`).

---

## Troubleshooting

| Symptom | Cause & Fix |
|---|---|
| `Invalid bool value (19)` in `ContainerHeader` | Profile is set to `UE 5.4` instead of `Silver Palace` (`GAME_SilverPalace`), or FModel is older than `2026-12-14` (`394a244`). |
| 4 `pakchunk27AA` / `27AB` / `27BB` `_P.utoc` patches stay red (`1686/1691` mounted) | Known `CUE4Parse` bug: those 4 environment patches have `mountPointLength` of `136–151` chars, exceeding `MAX_MOUNTPOINT_TEST_LENGTH = 128` in `AbstractVfsReader.IsValidIndex()`. The AES keys in this repo are valid (they decrypt cleanly in Python/`retoc`). |
| `Failed to find any models in .../Meshes` | Open deeper into `Meshes/Combat/` or `Meshes/Show/` and open `SK_*.uasset` directly. |
| `Could not load virtual paths, plugin manifest may not exist` | Normal shipping-build warning when `.upluginmanifest` is stripped; safe to ignore. |
| Rows stay red in AES Manager | Verify URL points to `aes_endpoint.json`, Expression is `$[*]`, and click **AES → Refresh** then **`F5`**. |
| `404` on raw URL | Confirm branch is `main` (or use a commit-pinned URL from [Releases](https://github.com/BaiNingBing673/silver-palace-keys/releases)). |

---

## Developer Integration

Fetch the latest key endpoint directly (Python):

```python
import urllib.request, json

url = "https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/aes_endpoint.json"
main_key, dynamic_keys = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
print(f"Main: {main_key} | Dynamic keys: {len(dynamic_keys)}")
```

For full JSON schemas, historical build pinning, GUID byte-swapping helpers, Node.js/`curl` examples, and attribution guidelines, see **[`docs/INTEGRATION.md`](docs/INTEGRATION.md)**.

---

## Contributing & Repository Governance

- **Validation:** Every push and PR runs [`scripts/validate_keys.py`](scripts/validate_keys.py) and unit tests via [`.github/workflows/validate.yml`](.github/workflows/validate.yml).
- **Reporting & Updating:** See [`CONTRIBUTING.md`](CONTRIBUTING.md) and our [Issue Templates](.github/ISSUE_TEMPLATE) for submitting new builds, reporting missing keys, or following the release checklist.
- **History:** See [`CHANGELOG.md`](CHANGELOG.md). Historical builds are preserved in `builds/` and tagged releases.

---

## Attribution & Disclaimer

- **Author / Key Extractor:** [BaiNingBing673](https://github.com/BaiNingBing673)
- **License:** [CC0 1.0 Universal](LICENSE) (key lists and generated JSON files only)
- Not affiliated with Elementa Games, Happy Elements, or Silver Studio. Game names, trademarks, and game assets remain the property of their respective owners.
