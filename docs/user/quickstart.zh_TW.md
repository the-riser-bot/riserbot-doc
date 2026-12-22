# 快速上手

用現成的 **riserbot-os** 映像，不用自己編譯。

## 需要的東西

| 項目 | 照片 | 說明 |
|---|---|---|
| Raspberry Pi 與 SD 卡或 eMMC | ![Raspberry Pi 開發板](../assets/raspberry-pi-board.png){ width="200" } | 相容型號見[相容清單](install-pi.md#相容清單) |
| 800×480 DSI 觸控螢幕（Waveshare，或官方 7 吋螢幕） | ![Waveshare DSI 觸控螢幕](../assets/waveshare-screen.png){ width="200" } | 接在 Pi 的 DSI 接口 |
| 同一個區網的 Windows 10/11 電腦 | | 要用電腦功能時才需要 |

## 步驟

1. **取得映像**：到 [riserbot-os Releases](https://github.com/the-riser-bot/riserbot-os/releases) 下載 `riserbot-os-<date>-<commit>.img.xz`，或照[開發者的方式自己建置](../dev/os.md)。
2. **燒錄**：開啟 [balenaEtcher](https://etcher.balena.io/#download-etcher)（點此下載），選 **Flash from file** 選 `.img.xz`，再選 SD 卡，按 **Flash!**。或在 Linux：
   ```bash
   xzcat riserbot-os-*.img.xz | sudo dd of=/dev/sdX bs=4M status=progress conv=fsync
   ```
3. **接上螢幕、通電**。開機後會自動啟動後端與觸控介面。
4. **連 Wi-Fi**：在觸控螢幕 **設定 → 網路** 掃描並輸入密碼。
5. **確認連線**：電腦瀏覽器開 `http://riserbot-os.local:8080`，能看到系統資訊頁就代表 Pi 在區網上。
6. **設定天氣與語言**：見[設定 RiserBot 介面](ui-setup.md)。
7. **連接電腦**（選用）：先[下載 CatToolbox](https://github.com/minexo79/CatToolbox/releases)，設定方式見[連接電腦](desktop.md)。

!!! note "驗證狀態"
    已驗證的型號與項目見[相容清單](install-pi.md#相容清單)。PCIe 開機尚未實作。
