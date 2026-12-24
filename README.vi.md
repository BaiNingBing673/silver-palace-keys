# Silver Palace AES Keys (Kho Lưu Trữ Key UE 5.4)

[English](README.md) | [简体中文](README.zh-CN.md) | **Tiếng Việt**

[![Build](https://img.shields.io/badge/Build-1.0.1.21%20(Global)-2ea44f?style=flat-square)](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.21)
[![Keys](https://img.shields.io/badge/Dynamic%20Keys-740%20%2B%20Main-0969da?style=flat-square)](aes_endpoint.json)
[![Archives](https://img.shields.io/badge/Archives-1%2C883%20(100%25)-0969da?style=flat-square)](keys.txt)
[![Engine](https://img.shields.io/badge/Engine-UE%205.4%20(IoStore)-6e7681?style=flat-square)](https://github.com/FabianFG/CUE4Parse)
[![License](https://img.shields.io/badge/License-CC0--1.0-6e7681?style=flat-square)](LICENSE)

Kho lưu trữ **Silver Palace AES Keys** dành cho **Silver Palace** (Elementa / Happy Elements, Unreal Engine 5.4), do **[BaiNingBing673](https://github.com/BaiNingBing673)** trực tiếp trích xuất và xác minh từ client PC Global đang chạy. Phục vụ **Silver Palace FModel**, **Silver Palace datamining** và các công cụ **UE5**.

> **Chỉ chứa AES key và metadata.** Repository không chứa file game, model, texture, âm thanh hay tài sản bản quyền nào.

---

## Trạng Thái Hỗ Trợ & Bảng Game Build

| Khu vực | Game Build | Pkg Ver | Cập nhật | Tổng Archive (`.pak` / `.utoc`) | Dynamic Keys | Trạng thái | Bản lưu |
|---|---|---|---|---:|---:|---|---|
| **PC Global** (`glb_release`) | `1.0.1.21` | `1.0.1.0` | `2026-12-24` | `1,883` (`953` / `930`) | `740` (+ main) | Đã xác minh (`0` thiếu) | [Mới nhất (`root`)](.) · [`builds/global/1.0.1.21`](builds/global/1.0.1.21) · [`v1.0.1.21`](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.21) |
| **PC Global** (`glb_release`) | `1.0.1.16` | `1.0.1.0` | `2026-12-20` | `1,691` (`855` / `836`) | `678` (+ main) | Đã xác minh (`0` thiếu) | [`builds/global/1.0.1.16`](builds/global/1.0.1.16) · [`v1.0.1.16`](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.16) |
| **PC Global** | `1.0.1.3` | — | `2026-12-15` | `1,430` (`718` / `712`) | `593` (+ main) | Đã xác minh (`0` thiếu) | [`builds/global/1.0.1.3`](builds/global/1.0.1.3) · [`v1.0.1.3-r2`](https://github.com/BaiNingBing673/silver-palace-keys/releases/tag/v1.0.1.3-r2) |

Danh mục build dạng JSON: [`builds/index.json`](builds/index.json).

### Chi tiết bản `1.0.1.21`
- **Tổng số archive:** `1,883` (`953` `.pak` + `930` `.utoc`)
- **Phân bổ mã hóa:** `1,581` archive có mã hóa đã kiểm chứng (`650` dùng main static key + `1,233` dùng key theo từng gói) · `302` archive không mã hóa
- **Số GUID động duy nhất:** `740` · **Thiếu / lỗi xác minh:** `0`

---

## Định Dạng Dữ Liệu & URL Ổn Định

Các file ở thư mục gốc luôn phản ánh bản mới nhất đã xác minh (`1.0.1.21`) để không làm hỏng URL tích hợp sẵn:

| File | Cấu trúc | Nội dung | Raw URL (`main`) |
|---|---|---|---|
| [`aes_endpoint.json`](aes_endpoint.json) | `[mainKey, [{guid, key, name}, ...]]` | Main static key + `740` dynamic keys cho FModel Dynamic AES | [`aes_endpoint.json`](https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/aes_endpoint.json) |
| [`fmodel_keys.json`](fmodel_keys.json) | `[{guid, key, name}, ...]` | Danh sách `740` dynamic keys (không kèm main key) | [`fmodel_keys.json`](https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/fmodel_keys.json) |
| [`keys.txt`](keys.txt) | `<file> \| <GUID> \| <key>` | Danh sách đầy đủ `1,883` dòng cho từng file `.pak`/`.utoc` | [`keys.txt`](https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/keys.txt) |

- **Main static key** (GUID `00000000000000000000000000000000`):
  ```text
  0x3389B9E5E78537D4E1F2A5955DDB390DE62A20AF5AED733E52B1FC7C93E2F6BA
  ```
- **Quy ước GUID:** định dạng `FGuid.ToString()` của FModel (32 ký tự hex IN HOA, đảo byte từng cụm 4 byte little-endian). Xem chi tiết chuyển đổi trong [`docs/INTEGRATION.md`](docs/INTEGRATION.md).

---

## Hướng Dẫn Dùng Với FModel

1. **Dùng FModel bản build từ `2026-12-14+` (`394a244` / CUE4Parse `cdfa8a2+`) và chọn profile `Silver Palace` (`GAME_SilverPalace`).**
   - `GAME_SilverPalace` mới dùng AES-256-ECB chuẩn (đã bỏ crypto Blake3+XOR thời CBT) và tự skip `8` byte custom trong `FIoContainerHeader` cùng các struct mesh/material riêng của bản release.
   - Nếu chọn nhầm `UE 5.4` (`GAME_UE5_4`), FModel vẫn mount được danh sách file nhưng khi mở asset trong `pakchunk >= 2` (như `pakchunk19F`) sẽ văng lỗi `Invalid bool value (19)` ở `ContainerHeader`.
   - Các bản FModel cũ hơn `2026-12-14` (ví dụ `nov-2026`) chưa có bản vá này.
2. **Thư mục game (Directory):** trỏ về `...\SilverPalace\Content\Paks`, `...\SilverPalace\Saved\PersistentDownloadDir\Paks\<patch>\`, hoặc thư mục hardlink gộp toàn bộ `.pak`/`.utoc`/`.ucas` nằm trong `SilverPalace\` (không gộp các file `.pak` của Chromium CEF3 trong `Engine\Binaries\ThirdParty\CEF3\`).
3. **Settings → Endpoint Configuration → AES:**
   - **Type:** `Dynamic` (custom URL)
   - **URL:**
     ```text
     https://raw.githubusercontent.com/BaiNingBing673/silver-palace-keys/refs/heads/main/aes_endpoint.json
     ```
   - **Expression (JSONPath):** `$[*]`
4. Mở **Directory → AES → Refresh**, sau đó nhấn **`F5`** để nạp lại toàn bộ archive.

### Vị Trí Mesh Nhân Vật
```text
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Combat/SK_<Character>Default_C_Body01.uasset
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Combat/SK_<Character>Default_C_Face01.uasset
SilverPalace/Content/ArtRes/CharRes/Hero/<Character>/Default/Role/Meshes/Show/SK_<Character>Default_U_Face01.uasset
```
Mở hẳn vào thư mục con `Meshes/Combat/` hoặc `Meshes/Show/` và double-click trực tiếp file `SK_*.uasset` (tránh mở ở thư mục cha `Meshes/`; bỏ qua `*_Skeleton`, `*_PhysicsAsset`, `*_Physics_Rendering`).

---

## Xử Lý Lỗi Thường Gặp (Troubleshooting)

| Triệu chứng | Nguyên nhân & Cách sửa |
|---|---|
| `Invalid bool value (19)` ở `ContainerHeader` | Đang chọn `UE 5.4` thay vì `Silver Palace` (`GAME_SilverPalace`), hoặc FModel cũ hơn `2026-12-14` (`394a244`). |
| 4 file `_P.utoc` của `pakchunk27AA` / `27AB` / `27BB` còn chấm đỏ (`1686/1691` mounted) | Lỗi giới hạn của `CUE4Parse`: 4 patch môi trường này có `mountPointLength` dài `136–151` ký tự, vượt quá `MAX_MOUNTPOINT_TEST_LENGTH = 128` trong `AbstractVfsReader.IsValidIndex()`. Key trong repo vẫn đúng 100% (giải mã bình thường qua `retoc` hoặc Python). |
| `Failed to find any models in .../Meshes` | Mở sâu vào `Meshes/Combat/` hoặc `Meshes/Show/` và double-click file `SK_*.uasset`. |
| `Could not load virtual paths, plugin manifest may not exist` | Cảnh báo bình thường của UE5 shipping build bị strip `.upluginmanifest`, bỏ qua. |
| Toàn bộ hàng trong AES Manager vẫn đỏ | Kiểm tra URL trỏ đúng `aes_endpoint.json`, Expression là `$[*]`, bấm **AES → Refresh** rồi **`F5`**. |

---

## Tích Hợp Dành Cho Developer & Đóng Góp

- Tài liệu schema, URL ổn định, ví dụ Python/Node.js/`curl` và cách ghi nguồn: [`docs/INTEGRATION.md`](docs/INTEGRATION.md).
- Lịch sử phiên bản: [`CHANGELOG.md`](CHANGELOG.md) · Hướng dẫn đóng góp & quy trình phát hành: [`CONTRIBUTING.md`](CONTRIBUTING.md).
- **Tác giả / Trích xuất key:** [BaiNingBing673](https://github.com/BaiNingBing673) · **Giấy phép:** [CC0 1.0 Universal](LICENSE). Không liên kết với Elementa Games, Happy Elements hay Silver Studio.
