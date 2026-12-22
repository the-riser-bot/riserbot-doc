# RiserBot 文件

RiserBot 是以 Raspberry Pi 為核心的**螢幕增高架型桌面助手**：可以看天氣與日曆、跑番茄鐘、看電腦狀態並控制電腦（音量、亮度、關機、快速啟動程式）。

<div class="cards" markdown="1">

<div class="card" markdown="1">
<p class="t" markdown="1">[我想使用 RiserBot](user/index.md)</p>
燒錄映像、連上 Wi-Fi、設定介面、連接電腦。
</div>

<div class="card" markdown="1">
<p class="t" markdown="1">[我想開發或除錯](dev/index.md)</p>
系統架構、取得程式碼、編譯、除錯、通訊協定。
</div>

<div class="card" markdown="1">
<p class="t" markdown="1">[我想貢獻](contribute/index.md)</p>
程式碼風格，以及如何與 AI 協作開發。
</div>

<div class="card" markdown="1">
<p class="t" markdown="1">[Pi 支援清單](user/install-pi.md#相容清單)</p>
目前實機測試過的型號與項目。
</div>

</div>

## 功能一覽

| 功能 | 說明 |
|---|---|
| 天氣 | Open-Meteo，目前天氣、逐時、6 天預報、空氣品質 |
| 電腦控制 | 關機／睡眠／重開機、音量、麥克風、亮度、快捷鍵（經 CatToolbox 執行） |
| 日曆 | CatToolbox 抓 Google Calendar／Outlook／CalDAV 後推給 Pi，事件前提醒 |
| 待辦 | 電腦端未完成的待辦，唯讀顯示在 Others 頁 |
| 番茄鐘 | 專注／休息循環，時間可調 |
| 電腦狀態 | CPU／GPU／RAM／磁碟／網路 |
| 快速啟動 | 在 Pi 上點一下，開啟 PC 上的應用程式 |
| Wi-Fi、語言 | 直接在觸控螢幕設定；繁體中文／簡體中文／English |
| 擴充模組、PCIe 開機 | 規劃中，目前只有畫面或尚未實作 |

## 專案組成

```mermaid
flowchart LR
    subgraph PI["RiserBot（Raspberry Pi）"]
        UI["riserbot-frontend<br/>C++17 + Slint"] <-->|"Unix socket + NDJSON"| BE["riserbotd<br/>C + Mongoose"]
    end
    DESK["CatToolbox<br/>（Windows）"] <-->|"WebSocket /ws/agent"| BE
    BE --> CLOUD["Open-Meteo"]
```

| Repo | 內容 |
|---|---|
| [riserbot](https://github.com/the-riser-bot/riserbot) | 規劃、開發歷程、開發環境腳本 |
| [riserbot-frontend](https://github.com/the-riser-bot/riserbot-frontend) | Pi 觸控介面 |
| [riserbot-backend](https://github.com/the-riser-bot/riserbot-backend) | `riserbotd` 背景服務 |
| [riserbot-os](https://github.com/the-riser-bot/riserbot-os) | Buildroot 作業系統映像與 OTA |
| [riserbot-contracts](https://github.com/the-riser-bot/riserbot-contracts) | 通訊協定 JSON schema |
| [CatToolbox](https://github.com/minexo79/CatToolbox) | Windows 端程式，電腦端功能需要它 |
