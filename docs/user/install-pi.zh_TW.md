# 安裝與設定樹莓派

使用者請用 **riserbot-os**：Buildroot 系統，開機自動啟動後端與觸控介面，支援雙分割區 OTA 與網頁控制台。支援的型號見下方[相容清單](#相容清單)。

!!! info "想從 Raspberry Pi OS Lite 自己編譯？"
    那是開發環境，見[開發者：安裝與設定](../dev/setup.md)。

## 1. 燒錄

取得 `riserbot-os-<date>-<commit>.img.xz`（[riserbot-os Releases](https://github.com/the-riser-bot/riserbot-os/releases)；也可[自己建置](../dev/os.md)），然後：

**balenaEtcher**（[點此下載](https://etcher.balena.io/#download-etcher)，支援 Windows / macOS / Linux）

1. 按 **Flash from file**，直接選 `.img.xz`（不用先解壓縮）。
2. 按 **Select target**，選你的 SD 卡（注意容量，避免選錯磁碟）。
3. 按 **Flash!**，等寫入與驗證完成。

![balenaEtcher 主畫面](../assets/etcher-main.png){ width="520" }

**Linux**

```bash
xzcat riserbot-os-<date>-<commit>.img.xz | sudo dd of=/dev/sdX bs=4M status=progress conv=fsync
```

## 2. Wi-Fi

在觸控螢幕 **設定 → 網路**，選 SSID 並輸入密碼。

![設定：網路](../assets/ui-settings-network-zh_TW.png){ width="420" }

選好網路後會跳出螢幕鍵盤輸入密碼（8～63 個字元；按 **Show** 可顯示輸入的內容）。

![Wi-Fi 密碼與螢幕鍵盤](../assets/ui-wifi-keyboard-zh_TW.png){ width="420" }

截圖來自電腦上的 mock 後端（Wi-Fi 清單為範例資料）。

## 3. 網頁控制台（8080）

開 `http://riserbot-os.local:8080`：

- **System Info**：版本、後端／前端的 Start／Stop／Restart

  ![網頁控制台：System Info](../assets/webconsole-info.png){ width="720" }

- **OTA**：上傳 `.swu` 後重新開機即更新；失敗會回復舊分割區（也可由 CatToolbox 上傳）

  ![網頁控制台：Firmware Update](../assets/webconsole-update.png){ width="720" }

- **Logs**：`/data/log` 下的日誌（保留 14 天，token／密碼已遮蔽）

  ![網頁控制台：Logs](../assets/webconsole-logs.png){ width="720" }

!!! danger "注意"
    8080 網頁沒有登入機制，只適合在可信任的家用／開發網路使用。

升級內容見[更新歷史](../changelog.md)。

## 螢幕設定（有需要才做）

官方 7 吋螢幕由 `display_auto_detect` 自動偵測，**通常不用改**。若螢幕沒亮（例如螢幕接在 **DSI0**），才需要編輯開機分割區的 `config.txt`，加入：

```ini
dtoverlay=vc4-kms-dsi-7inch,dsi0
```

改完重新開機。不需要改 `cmdline.txt`，也不用設觸控旋轉。

## 相容清單

| 型號 | 狀態 |
|---|---|
| Raspberry Pi 3A+ | 已實機測試（映像、OTA、天氣、日曆顯示、中文字型；使用者回報，2026-12-19） |
| Raspberry Pi CM4 | 已實機測試（顯示與觸控） |
| 其他型號（Pi 3B／3B+／4／5 等） | 映像宣稱支援，但**尚未正式驗證** |

!!! note
    清單只反映目前實機測試過的範圍，驗證到新型號時會更新。PCIe 開機尚未實作。
