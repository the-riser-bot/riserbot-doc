# 系統架構

```mermaid
flowchart LR
    subgraph PI["RiserBot（Raspberry Pi）"]
        UI["riserbot-frontend<br/>C++17 + Slint"] <-->|"Unix socket<br/>NDJSON"| BE["riserbotd<br/>C + Mongoose"]
    end
    DESK["CatToolbox（Windows）"] <-->|"ws /ws/agent<br/>REST /api/*"| BE
    BE -.->|"PCIe 開機（規劃中）"| DESK
    BE --> CLOUD["Open-Meteo"]
    BE <-->|"USB 2.0 CDC"| MOD["STM32 模組（規劃中）"]
```

## 設計原則

1. **riserbotd 是中樞**：UI 與桌面端都連它。UI 在同一台 Pi，走本機 Unix socket（不開 TCP 埠）；桌面端走 WebSocket／REST，是 Pi 唯一對區網開放的入口，經 mDNS 找到 Pi。
2. **PC 關機也能用**：天氣、日曆快取、番茄鐘獨立運作。
3. **設定集中**：設定與密鑰在 Pi 的 `/etc/riserbot/config.json`（權限 600）。後端只送狀態碼，翻譯在 UI 端。

## riserbotd（`riserbot-backend/src`）

單執行緒 event loop（`mg_mgr_poll`）。

| 檔案 | 職責 |
|---|---|
| `main.c` | 啟動、串起各模組 |
| `ipc_frontend` | UI 的 Unix socket：推狀態、收操作；只接受一個 UI 連線 |
| `ws_agent`、`pc`、`pc_ctl` | 桌面端 token 驗證、狀態轉 `pc.*`、控制指令轉送 |
| `rest_api` | `/api/config` |
| `config` | 設定讀寫與驗證、機密遮蔽 |
| `weather*` | 定時呼叫 Open-Meteo、快取 |
| `calendar` | 接收並快取桌面端行程 |
| `todo` | 接收並快取桌面端未完成待辦（只存在記憶體） |
| `pomodoro` | 番茄鐘狀態機 |
| `net*` | 用 `nmcli` 掃描／連接 Wi-Fi |
| `backlight` | 背光與夜間調暗 |
| `ota*` | 讀 SWUpdate 進度，顯示更新提示 |
| `rblog` | 依日期分檔的日誌，遮蔽機密 |

## riserbot-frontend（MVVM）

| 層 | 位置 | 負責 |
|---|---|---|
| View | `src/view/**/*.slint` | 畫面，只讀 ViewModel 屬性、觸發 callback |
| ViewModel | `src/viewmodel/` | 格式化資料、callback 轉後端指令 |
| Model | `src/model/` | `IBackend`：`MockBackend`（PC）與 `SocketBackend`（Pi） |

資料流：`View callback → ViewModel → IBackend.command()`；`IBackend listener → ViewModel → View`。畫面以 800×480 設計，其他尺寸等比縮放。

## 連線流程

UI 連上 → `hello` → `hello.ack` → 依固定順序推完整狀態快照 → `sync.done` → 之後只推變化。所以後端重啟時 UI 不會停在舊資料；UI 斷線以 0.5→1→2→5 秒退避重連，斷線期間顯示「後端離線」。

## 為什麼這樣選

- **Slint + C++**：Pi 上用 linuxkms 直接輸出到螢幕，不用裝桌面環境。之前的 Qt/QML 版已經移除。
- **C + Mongoose**：riserbotd 同時是 WebSocket/REST 伺服器、HTTPS 客戶端和 Unix socket 伺服器，一個單執行緒的 event loop 就夠用。Mongoose 是 GPL，和 Slint 的 GPL-3.0 相容。
- **NDJSON**：一行一個 JSON，直接看 `ipc-*.log` 就能知道 UI 和後端說了什麼。
