# Silver Palace — AES keys (PC Global)

AES-256 keys for the Unreal Engine 5.4 packages of **Silver Palace** (Elementa / Happy Elements), extracted from the live PC client and verified against every archive's directory index.

- **Game build:** 1.0.1.16 (2026-12-20)
- **Coverage:** 1,691 archives (855 `.pak` + 836 `.utoc`): 585 use the main static key, 1,106 use per-package keys (678 unique key GUIDs), including all `ArtResCharRes*`
- **Format:** FModel dynamic-key endpoint JSON

> Only keys are hosted here. No game assets, models, textures or code.

---

## FModel setup

1. **Add Game → UE 5.4.**
   Do **not** select the "Silver Palace" profile: it applies the closed-beta custom crypto (Blake3 + XOR) and will fail on release packages.
2. **Directory:** point to `...\SilverPalace\Content\Paks`, or to a specific
   `...\SilverPalace\Saved\PersistentDownloadDir\Paks\<version>\` folder.
3. **Settings → Endpoint Configuration → AES**
   - Type: Dynamic (custom URL)
   - URL:
     ```
     https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/aes_endpoint.json
     ```
   - Expression (JSONPath): `$[*]`
4. Open **AES Manager → Refresh**, then reload archives (F5).

Main static key (archives with GUID `00000000000000000000000000000000`):

```
0x3389B9E5E78537D4E1F2A5955DDB390DE62A20AF5AED733E52B1FC7C93E2F6BA
```

If you prefer manual entry, every package's key is in [`keys.txt`](keys.txt) as:

```
<pak file> | <GUID, FModel format> | <key>
```

> FModel GUIDs are uppercase and byte-swapped inside each 4-byte group (`FGuid.ToString()` format).

---

## Where the character meshes are

```
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Combat/SK_<Character>Default_C_Body01.uasset
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Combat/SK_<Character>Default_C_Face01.uasset
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Show/SK_<Character>Default_U_Face01.uasset
```

- Body meshes are mostly in `pakchunk1-BaseExtern*` (GUID `0000…`, main key).
- Face / hair / hats / weapons are in `pakchunk19E` and `pakchunk19F` (`Hero`, `HeroSplit01`).
- Textures and materials sit next to the meshes in `Role/Textures` and `Role/Materials`.

---

## Troubleshooting

| Symptom | Fix |
|---|---|
| Rows stay red in AES Manager | URL/Expression wrong. Expression must be `$[*]`, and the JSON must start with `["0x3389…", [ … ]]` |
| Everything locked / garbage assets | Game profile is "Silver Palace" — switch to **UE 5.4** |
| Some packages still red | They are not in this dump (new patch) — re-dump and update `aes_endpoint.json` |
| `404` on the URL | Repo must be public; branch must match (`main`) |

---

## Updates

Keys are tied to the build above. After a major game update the keychain can change.
When that happens this repository will be updated with a new `aes_endpoint.json` (same URL) and a new entry in the changelog.

### Changelog

- **2026-12-15** — initial dump, build 1.0.1.3 (336 `.utoc` keys).
- **2026-12-15 (v2)** — endpoint expanded to **593 dynamic keys** covering both `.pak` and `.utoc` GUIDs.
- **2026-12-20** — build 1.0.1.16: re-dumped from the running client, **678 dynamic keys**, 1,691 archives, 0 missing.

---

## Disclaimer

Not affiliated with Elementa Games, Happy Elements or Silver Studio.
Keys are provided for interoperability, personal modding and research. Game assets remain the property of their owners. Respect the game's Terms of Service.
