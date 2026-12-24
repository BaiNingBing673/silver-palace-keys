# Silver Palace AES Keys（《银色宫殿 / Silver Palace》密钥库）

[English](README.md) | **简体中文** | [Tiếng Việt](README.vi.md)

[![Build](https://img.shields.io/badge/Build-1.0.1.21%20(Global)-2ea44f?style=flat-square)](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.21)
[![Keys](https://img.shields.io/badge/Dynamic%20Keys-740%20%2B%20Main-0969da?style=flat-square)](aes_endpoint.json)
[![Archives](https://img.shields.io/badge/Archives-1%2C883%20(100%25)-0969da?style=flat-square)](keys.txt)
[![Engine](https://img.shields.io/badge/Engine-UE%205.4%20(IoStore)-6e7681?style=flat-square)](https://github.com/FabianFG/CUE4Parse)
[![License](https://img.shields.io/badge/License-CC0--1.0-6e7681?style=flat-square)](LICENSE)

由 **[BaiNingBing673](https://github.com/BaiNingBing673)** 直接从《Silver Palace》（Elementa / Happy Elements，Unreal Engine 5.4）PC 正式服客户端提取并验证的 **Silver Palace AES Keys** 归档库，面向 **Silver Palace FModel** 解包、**Silver Palace datamining** 与 **UE5** 工具链集成。

> **仅包含密钥与元数据。** 本仓库不分发任何游戏本体文件、模型、贴图、音频或受版权保护的游戏资产。

---

## 支持状态与游戏版本

| 区服 | 游戏版本 | 资源包版本 | 更新日期 | 归档数（`.pak` / `.utoc`） | 动态密钥数 | 验证状态 | 归档快照 |
|---|---|---|---|---:|---:|---|---|
| **PC Global** (`glb_release`) | `1.0.1.21` | `1.0.1.0` | `2026-12-24` | `1,883`（`953` / `930`） | `740`（+ 主密钥） | 已验证（缺失 `0`） | [最新（根目录）](.) · [`builds/global/1.0.1.21`](builds/global/1.0.1.21) · [`v1.0.1.21`](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.21) |
| **PC Global** (`glb_release`) | `1.0.1.16` | `1.0.1.0` | `2026-12-20` | `1,691`（`855` / `836`） | `678`（+ 主密钥） | 已验证（缺失 `0`） | [`builds/global/1.0.1.16`](builds/global/1.0.1.16) · [`v1.0.1.16`](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.16) |
| **PC Global** | `1.0.1.3` | — | `2026-12-15` | `1,430`（`718` / `712`） | `593`（+ 主密钥） | 已验证（缺失 `0`） | [`builds/global/1.0.1.3`](builds/global/1.0.1.3) · [`v1.0.1.3-r2`](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.3-r2) |

机器可读版本索引：[`builds/index.json`](builds/index.json)。

### `1.0.1.21` 版本明细
- **归档总数：** `1,883`（`953` `.pak` + `930` `.utoc`）
- **加密分布：** `1,581` 个已验证加密归档（`650` 个使用静态主密钥，`1,233` 个使用分包动态密钥条目）· `302` 个未加密
- **唯一动态密钥 GUID：** `740` · **缺失 / 校验失败：** `0`

---

## 数据格式与稳定 URL

根目录文件始终镜像最新已验证的 Global 版本（`1.0.1.21`），确保现有 FModel 配置与脚本不会失效：

| 文件 | 格式 | 说明 | Raw URL（`main`） |
|---|---|---|---|
| [`aes_endpoint.json`](aes_endpoint.json) | `[mainKey, [{guid, key, name}, ...]]` | 静态主密钥 + `740` 条动态密钥，专供 FModel Dynamic AES | [`aes_endpoint.json`](https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/aes_endpoint.json) |
| [`fmodel_keys.json`](fmodel_keys.json) | `[{guid, key, name}, ...]` | 纯动态密钥数组（`740` 条，不含主密钥） | [`fmodel_keys.json`](https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/fmodel_keys.json) |
| [`keys.txt`](keys.txt) | `<file> \| <GUID> \| <key>` | `1,883` 个归档逐行完整对照表 | [`keys.txt`](https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/keys.txt) |

- **静态主密钥**（GUID `00000000000000000000000000000000`）：
  ```text
  0x3389B9E5E78537D4E1F2A5955DDB390DE62A20AF5AED733E52B1FC7C93E2F6BA
  ```
- **GUID 格式说明：** 采用 FModel 的 `FGuid.ToString()` 格式（32 位大写十六进制，每 4 字节小端序翻转）。转换示例见 [`docs/INTEGRATION.md`](docs/INTEGRATION.md)。

---

## FModel 使用教程

1. **请使用 `2026-12-14` 及之后编译的 FModel（`394a244` / CUE4Parse `cdfa8a2+`），并选择 `Silver Palace`（`GAME_SilverPalace`）。**
   - 更新后的 `GAME_SilverPalace` 使用标准 AES-256-ECB（不再使用内测期 Blake3+XOR），并兼容正式服 `FIoContainerHeader` 多出的 `8` 字节及自定义 Mesh/材质结构。
   - 直接选通用 `UE 5.4`（`GAME_UE5_4`）虽能挂载目录，但打开 `pakchunk >= 2`（如 `pakchunk19F`）内的资源时会报错 `Invalid bool value (19)`。
   - 早于 `2026-12-14` 的旧版 FModel（如 `nov-2026`）尚未包含正式服适配。
2. **目录选择：** 指向 `...\SilverPalace\Content\Paks`、`...\SilverPalace\Saved\PersistentDownloadDir\Paks\<patch>\`，或汇总了当前安装 `SilverPalace\` 目录下最新 `.pak`/`.utoc`/`.ucas` 硬链接的扁平目录（切勿混入 `Engine\Binaries\ThirdParty\CEF3\` 下的 Chromium `.pak`）。
3. **Settings → Endpoint Configuration → AES：**
   - **Type：** `Dynamic`（custom URL）
   - **URL：**
     ```text
     https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/aes_endpoint.json
     ```
   - **Expression (JSONPath)：** `$[*]`
4. 打开 **Directory → AES → Refresh**，随后按 **`F5`** 重载归档。

### 角色模型路径参考
```text
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Combat/SK_<Character>Default_C_Body01.uasset
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Combat/SK_<Character>Default_C_Face01.uasset
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Show/SK_<Character>Default_U_Face01.uasset
```
请进入 `Meshes/Combat/` 或 `Meshes/Show/` 子目录，直接双击 `SK_*.uasset`（不要对父目录 `Meshes/` 执行加载；忽略 `*_Skeleton`、`*_PhysicsAsset`、`*_Physics_Rendering`）。

---

## 常见问题排查

| 现象 | 原因与解决方法 |
|---|---|
| 打开资源报 `Invalid bool value (19)` (`ContainerHeader`) | 游戏版本选成了 `UE 5.4` 而非 `Silver Palace`（`GAME_SilverPalace`），或 FModel 版本早于 `2026-12-14`（`394a244`）。 |
| `pakchunk27AA` / `27AB` / `27BB` 共 4 个 `_P.utoc` 仍显示红点（已挂载 `1686/1691`） | `CUE4Parse` 已知限制：这 4 个场景补丁的 `mountPointLength` 达 `136–151` 字符，超过了 `AbstractVfsReader.IsValidIndex()` 硬编码的 `MAX_MOUNTPOINT_TEST_LENGTH = 128`。仓库密钥本身完全正确，可用 `retoc` 或 Python 脚本解出。 |
| `Failed to find any models in .../Meshes` | 请点进 `Meshes/Combat/` 或 `Meshes/Show/` 并直接双击 `SK_*.uasset`。 |
| `Could not load virtual paths, plugin manifest may not exist` | Shipping 包移除 `.upluginmanifest` 后的正常提示，可忽略。 |
| AES 列表中全红 / 未生效 | 检查 URL 是否为 `aes_endpoint.json`、Expression 是否为 `$[*]`，并执行 **AES → Refresh** 后按 **`F5`**。 |

---

## 开发者集成与贡献

- 详细 Schema、稳定 URL、多语言代码示例与署名规范见 [`docs/INTEGRATION.md`](docs/INTEGRATION.md)。
- 版本更新历史见 [`CHANGELOG.md`](CHANGELOG.md)；提交新版本或报错指南见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。
- **作者 / 密钥提取：** [BaiNingBing673](https://github.com/BaiNingBing673) · **协议：** [CC0 1.0 Universal](LICENSE)。与 Elementa Games、Happy Elements 或 Silver Studio 无任何关联。
