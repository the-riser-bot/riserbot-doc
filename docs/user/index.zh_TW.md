# 使用者指南

從拿到硬體到能日常使用，照下面的順序做。

```mermaid
flowchart LR
    A["1. 準備硬體"] --> B["2. 燒錄系統到 SD 卡"]
    B --> C["3. 開機、連 Wi-Fi"]
    C --> D["4. 設定介面<br/>（天氣、語言…）"]
    D --> E["5. 在 PC 安裝 CatToolbox<br/>並填入 token"]
```

| 頁面 | 內容 |
|---|---|
| [快速上手](quickstart.md) | 最快的做法，約 10 分鐘 |
| [安裝與設定樹莓派](install-pi.md) | 燒錄 riserbot-os、Wi-Fi、網頁控制台、螢幕設定 |
| [設定 RiserBot 介面](ui-setup.md) | 天氣、語言、亮度、番茄鐘、操作手勢 |
| [連接電腦](desktop.md) | CatToolbox、token、電腦控制、日曆與待辦 |
| [疑難排解](troubleshooting.md) | 常見問題 |

!!! tip "沒有電腦也能用"
    天氣、番茄鐘、Wi-Fi 設定都在 Pi 上獨立運作；電腦狀態、電腦控制、日曆與待辦才需要 PC 端的 CatToolbox。
