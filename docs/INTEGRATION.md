# Developer Integration Guide

This document describes the stable endpoints, file schemas, GUID byte-order rules, and attribution guidelines for integrating **BaiNingBing673/silver-palace-keys** into extractors, launchers, or datamining pipelines.

---

## Stable Endpoints

### 1. Latest Verified Build (`main` branch)

Root files always track the latest verified PC Global build (`1.0.1.16`) without breaking existing URLs:

- **FModel Dynamic AES Endpoint (`aes_endpoint.json`):**
  ```text
  https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/aes_endpoint.json
  ```
- **Dynamic Keys Array (`fmodel_keys.json`):**
  ```text
  https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/fmodel_keys.json
  ```
- **Flat Per-Archive Text List (`keys.txt`):**
  ```text
  https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/keys.txt
  ```
- **Build Registry (`builds/index.json`):**
  ```text
  https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/builds/index.json
  ```

### 2. Build-Pinned & Commit-Pinned URLs (Immutable)

For reproducible pipelines or historical builds, pin to a versioned folder under `builds/<region>/<build>/` or a release tag:

```text
https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/tags/v1.0.1.16/aes_endpoint.json
https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/builds/global/1.0.1.16/aes_endpoint.json
https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/builds/global/1.0.1.3/aes_endpoint.json
```

---

## File Schemas

### `aes_endpoint.json` (FModel Dynamic Endpoint)
2-element JSON array:
```json
[
  "0x3389B9E5E78537D4E1F2A5955DDB390DE62A20AF5AED733E52B1FC7C93E2F6BA",
  [
    {
      "guid": "D8610103461D4D02467DA2B1CD99622D",
      "key": "0xBEB19C36B51FE7545D46BA97151C13C091B97BB6BA8E40DA728F1E6223B17EC2",
      "name": "pakchunk8AA-MapsWPSP_OW_Main_Zero_And_One-WindowsClient_10_P.pak"
    }
  ]
]
```
- Index `0`: `^0x[0-9A-F]{64}$` (Main static key for GUID `00000000000000000000000000000000`)
- Index `1`: array of unique dynamic key objects:
  - `guid`: `^[0-9A-F]{32}$` (FModel `FGuid.ToString()` format)
  - `key`: `^0x[0-9A-Fa-f]{64}$` (AES-256-ECB key)
  - `name`: non-empty representative archive filename

### `fmodel_keys.json`
JSON array identical in structure to element `1` of `aes_endpoint.json` (`[{ "guid", "key", "name" }, ...]`), excluding the main static key.

### `keys.txt`
Pipe-delimited (`" | "`) plain text listing every archive individually:
```text
<archive_filename> | <32-hex FModel GUID> | <0x64-hex AES key>
```
*(Legacy `builds/global/1.0.1.3/keys.txt` includes a 2-line title banner at the top; `1.0.1.16` has entry lines only.)*

### `builds/<region>/<build>/metadata.json`
Per-build manifest recording `region`, `build`, `package_version`, `release_date`, `release_tag`, `verification_status`, `extractor`, archive/key counts, and `known_quirks`.

---

## FModel GUID Byte-Order Conversion

Unreal `.pak` / `.utoc` headers store `FGuid` as four 32-bit little-endian `uint32` fields (`A, B, C, D`), whereas FModel displays `FGuid.ToString()` in big-endian hex per 32-bit word:

```python
import struct

def raw_guid_to_fmodel(raw_16_bytes: bytes) -> str:
    a, b, c, d = struct.unpack("<4I", raw_16_bytes)
    return f"{a:08X}{b:08X}{c:08X}{d:08X}"

# Verified example from build 1.0.1.16:
assert raw_guid_to_fmodel(bytes.fromhex("0b0f2d96c755cd44a4d2980a486c2919")) == "962D0F0B44CD55C70A98D2A419296C48"
```

---

## Integration Examples

### curl + jq (Check Build & Fetch Keys)
```bash
curl -fsSL https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/builds/index.json | jq '.latest'
curl -fsSL https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/aes_endpoint.json | jq '{main: .[0], count: (.[1] | length)}'
```

### Node.js (Fetch & Map by GUID)
```javascript
const url = "https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/aes_endpoint.json";
const res = await fetch(url);
if (!res.ok) throw new Error(`HTTP ${res.status}`);
const [mainKey, dynamicEntries] = await res.json();

const keyByGuid = new Map([
  ["00000000000000000000000000000000", mainKey],
  ...dynamicEntries.map((e) => [e.guid, e.key]),
]);
console.log("Loaded keys:", keyByGuid.size);
```

### Python (Lookup Specific Archive from `keys.txt`)
```python
import urllib.request

url = "https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/keys.txt"
lines = urllib.request.urlopen(url).read().decode("utf-8").splitlines()
archive_map = {}
for line in lines:
    if " | " in line:
        name, guid, key = line.split(" | ")
        archive_map[name] = (guid, key)

print(archive_map.get("pakchunk19F-ArtResCharResHero-WindowsClient.utoc"))
```

---

## Attribution

All keys and JSON exports in this repository are dedicated under **[CC0 1.0 Universal](../LICENSE)**. While attribution is not legally required under CC0, crediting the extractor and linking back helps other researchers find verified updates:

```text
Silver Palace AES keys extracted by BaiNingBing673 (https://github.com/BaiNingBing673/silver-palace-keys)
```

Please do not imply endorsement or partnership unless explicitly agreed.
