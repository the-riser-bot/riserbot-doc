# 作業系統映像（riserbot-os）

Buildroot 系統，支援的型號見[相容清單](../user/install-pi.md#相容清單)。無 systemd，使用 SysV init（`S95riserbotd`、`S96riserbot-frontend`）；**當掉自動重啟尚未實作**。

## 建置

x86_64 Ubuntu／Debian／WSL2：

```bash
sudo apt-get install -y git build-essential bc bison flex libssl-dev cpio unzip rsync wget file xz-utils
./download.sh
./build.sh
```

產出在 `out/artifacts/`：

| 檔案 | 用途 |
|---|---|
| `riserbot-os-<date>-<commit>.img.xz` | SD 卡映像 |
| `riserbot-os-<date>-<commit>.swu` | OTA 更新檔 |

## OTA

SWUpdate 雙分割區。在 `http://riserbot-os.local:8080` 上傳 `.swu` 後重新開機，或由 CatToolbox 的 OTA 流程上傳。失敗會回復舊分割區。

## 登入

- 帳號：`root` / `riserbot99`（ssh 或序列埠）
- 主機名稱：`riserbot-os.local`
- 連上後可用 `nmcli device wifi connect "<SSID>" password "<PASSWORD>"` 設定 Wi-Fi

!!! danger "注意"
    `root/riserbot99` 與 8080 網頁都沒有額外的登入保護，只適合在可信任的家用／開發網路使用。

## 相關檔案

- 自訂套件與板級設定在 `external/`（`rpi_universal_defconfig`）
- 發行說明在 `release-notes/`（雙語，範本 `TEMPLATE.md`）
- 日誌在 `/data` 分區，保留 14 天
