# 通訊協定

RiserBot 有兩條訊息通道，都是一則訊息一個 JSON 物件，每則都有 `type` 欄位。JSON schema 在 [riserbot-contracts](https://github.com/the-riser-bot/riserbot-contracts)，**那裡是唯一依據**：本頁與 schema 不一致時，以 schema 為準。

| 通道 | 雙方 | 傳輸 | Schema |
|---|---|---|---|
| **UI 通道** | riserbot-frontend ↔ riserbotd（同一台 Pi） | Unix socket `/run/riserbot/frontend.sock`，NDJSON | `ipc`、`pc`、`weather`、`calendar`、`todo`、`media`、`launcher`、`module`、`pomodoro` |
| **桌面端通道** | CatToolbox（PC）↔ riserbotd | WebSocket `ws://<pi>:8000/ws/agent`，一個文字框一個 JSON；REST `/api/config` | `agent` |

riserbotd 在中間：PC 回報給它，它轉成 UI 看得懂的訊息；UI 的指令再由它轉給 PC。

```mermaid
flowchart LR
    PC["CatToolbox"] -- "agent 訊息" --> D["riserbotd"]
    D -- "pc.* weather.* calendar.* ..." --> UI["riserbot-frontend"]
    UI -- "pc.* pomodoro.* config.set ..." --> D
    D -- "power / volume / keys / app.launch ..." --> PC
```

## 通用規則

- **方向**寫成 `a → b`。`ui` 是 riserbot-frontend，`agent` 是 CatToolbox，`riserbotd` 是後端。
- **狀態一律用代碼與數字，不傳顯示文字**，翻譯在 UI 端。例外是來自外部的字串：天氣 `description`、日曆標題、PC 自己回報的 `pc.info`。
- **字串是原始 UTF-8**。非 ASCII 字元不可寫成 `\uXXXX`（Mongoose 不支援，日曆標題這樣寫會被拒絕）。
- **單位**：百分比、GB（1 GB = 1073741824 bytes）、°C、網路 MB/s（1 MB = 1048576 bytes）、時間用毫秒 Unix 時間（`...Ms`）、剩餘時間用秒。
- **Schema 很嚴格**（`additionalProperties: false`），多出的欄位算 `bad_args`。
- **協定版本**是 `proto: 1`，在 `hello` / `hello.ack` 交換。

### 錯誤碼

格式 `{"type":"error","code":"..."}`。

| 代碼 | 意思 | 連線 |
|---|---|---|
| `bad_json` | 不是 JSON 物件 | 保留 |
| `bad_type` | 沒有 `type` 或不認得 | 保留 |
| `bad_args` | 欄位缺少、型別錯、超出範圍，或多了未定義欄位 | 保留 |
| `not_ready` | 握手完成前就送了別的訊息 | 保留 |
| `proto_mismatch` | `proto` 不是 1 | 斷線 |
| `auth_failed` | token 缺少或錯誤（桌面端通道） | 斷線 |
| `too_large` | 超過上限（UI 每行 64 KiB、桌面端每框 4096 bytes） | 斷線 |

UI 通道只會出現 `bad_json`、`bad_type`、`bad_args`、`too_large`、`proto_mismatch`、`not_ready`；`auth_failed` 只有桌面端通道有。

---

## UI 通道（riserbot-frontend ↔ riserbotd）

- Socket `/run/riserbot/frontend.sock`，權限 0660、群組 `riserbot`。每則訊息以 `\n` 結尾，單行最多 64 KiB。
- 同時只有一個 UI，新連線取代舊連線。
- `hello` 之後後端先送完整狀態，之後只推變化。所以後端重啟時 UI 不會停在舊資料。

```mermaid
sequenceDiagram
    participant U as riserbot-frontend
    participant D as riserbotd
    U->>D: hello
    D->>U: hello.ack
    D->>U: 快照（config.snapshot ... module.attached）
    D->>U: sync.done
    Note over U,D: 之後只推變化
```

快照順序固定：`config.snapshot`、`network.status`、`pc.connection`、`pc.levels`、`pc.macros`、`pc.info`、`pc.stats`、`pc.history`、`pomodoro.state`、`weather.current`、`weather.forecast`、`weather.hourly`、`weather.sun`、`weather.air`、`weather.updated`、`calendar.events`、`todo.list`、`media.state`、`launcher.catalog`、`system.update`，接著每個在線的模組一則 `module.attached`，最後 `sync.done`。

### 連線

| 訊息 | 方向 | 作用 |
|---|---|---|
| `hello` | ui → riserbotd | 第一則。`proto`（1）、`client`（`"riserbot-frontend"`）、選填 `version`。 |
| `hello.ack` | riserbotd → ui | 接受連線。`proto`、選填 `version`（後端版本）。 |
| `sync.done` | riserbotd → ui | 快照結束。 |
| `error` | riserbotd → ui | `code`，見[錯誤碼](#錯誤碼)。 |

### 設定

設定鍵是用點分隔的名稱，例如 `pomodoro.focus`，另有 `locale`。機密不會送出：唯寫的 `agent.token` 可以用 `config.set` 寫入，快照只帶布林值 `agent.tokenSet`。

| 訊息 | 方向 | 作用 |
|---|---|---|
| `config.snapshot` | riserbotd → ui | 整份設定（`values`）。連上時送一次，`config.reset` 後再送。 |
| `config.changed` | riserbotd → ui | 被接受的變更（`values`）。桌面端經 `/api/config` 改設定時也會送。 |
| `config.set` | ui → riserbotd | `values`：要改的 `{鍵: 值}`。驗證後寫入 `/etc/riserbot/config.json`，回 `config.changed`，不合法則回 `error{bad_args}`。 |
| `config.reset` | ui → riserbotd | 還原預設值，再送 `config.snapshot`。機密保留。 |

部分鍵是列舉：`locale` 為 `en`（預設）、`zh_CN`、`zh_TW`；`system.lockAfter` 為 `0, 30, 60, 120, 180, 300`（秒，0 = 關閉）；`system.timezone` 是固定的 IANA 時區清單；`appearance.clockFont` 為 `system`、`lcd`、`pixel`、`aldrich`、`bungee`；`home.panel`（首頁時鐘下方的卡片）為 `calendar`（預設）或 `todo`。不認得的鍵回 `error{bad_args}`。

### 網路（Wi-Fi）

同一時間只做一件事，第二個會回 `busy`。

| 訊息 | 方向 | 作用 |
|---|---|---|
| `network.status` | riserbotd → ui | 目前連線：`connected`、`wired`（用有線網路時為 true，此時 `signal` 為 100）、`ssid`（或 null）、`signal` 0–100。 |
| `network.scan` | ui → riserbotd | 重新掃描 Wi-Fi。以 `network.result` 回覆，成功時再送 `network.list`。 |
| `network.list` | riserbotd → ui | 掃描結果。`networks`（最多 40 筆，使用中的在前，其餘依訊號）：`ssid`、`signal`、`security`（`open`／`psk`／`unsupported`）、`saved`、`active`。`scanning` 永遠是 false。不在快照內。 |
| `network.connect` | ui → riserbotd | 連線：`ssid`、選填 `password`（8–63 個可列印 ASCII，或 64 位十六進位）。開放網路與已儲存的網路可省略密碼。密碼不寫 log、不存進 `config.json`。 |
| `network.forget` | ui → riserbotd | 刪除這個 `ssid` 所有已儲存的設定。 |
| `network.result` | riserbotd → ui | 一次操作結束：`op`（`scan`／`connect`／`forget`）、`ssid`（scan 沒有）、`ok`、`code`（`ok`、`auth_failed`、`not_found`、`dhcp_failed`、`timeout`、`busy`、`unavailable`、`failed`）。 |

### 系統

| 訊息 | 方向 | 作用 |
|---|---|---|
| `system.update` | riserbotd → ui | 系統更新進度，來自 SWUpdate，所以網頁和 CatToolbox 發起的更新都會顯示。`state`：`idle`、`updating`、`done`（已安裝，重開機後生效）、`failed`（約 10 秒後回 `idle`）。`percent` 0–100（非 `updating` 時為 0，`done` 為 100）。 |
| `ui.lock` | ui → riserbotd | 鎖定畫面出現（`locked: true`）或解除。鎖定期間背光降到 10%，解鎖或 UI 斷線時還原。不在快照內。 |
| `pair.code` | riserbotd → ui | 顯示 6 位數配對碼 `code` 與 `expiresMs`。草案：配對尚未實作，目前 token 手動填。 |
| `pair.end` | riserbotd → ui | 隱藏配對碼。`reason`：`paired`、`expired`、`cancelled`。草案。 |

### 電腦（在 Pi 上顯示與控制）

riserbotd 依桌面端的回報組出這些訊息。電腦離線時 `pc.stats` 是全 0、溫度為 null。

| 訊息 | 方向 | 作用 |
|---|---|---|
| `pc.connection` | riserbotd → ui | `online`（桌面端已連上且還活著）、`waking`（已送出 Wake-on-LAN，等待中）。 |
| `pc.info` | riserbotd → ui | 靜態資訊，每次桌面端連上送一次：`name`、`cpu`、`gpu`、`os`。字串來自電腦本身，不翻譯。 |
| `pc.stats` | riserbotd → ui | 在線時約每秒一次：`cpu`、`gpu`（%）、`ramUsedGB`、`ramTotalGB`、`diskUsedGB`、`diskTotalGB`、`down`、`up`（MB/s）、`cpuTemp`、`gpuTemp`（°C 或 null）、選填 `cpuMHz`。 |
| `pc.history` | riserbotd → ui | `cpu`、`gpu` 最近 60 筆，只在快照中。之後由 UI 自己累積 `pc.stats`。 |
| `pc.levels` | riserbotd → ui | `volume`、`brightness`、`mic`（0–100）、`muted`、`micMuted`。 |
| `pc.macros` | riserbotd → ui | Pi 上定義的快捷鍵巨集：`macros`（最多 12 個），每個有 `id`、`name`。 |
| `pc.wake` | ui → riserbotd | 送 Wake-on-LAN，由 riserbotd 自己執行。尚未實作。 |
| `pc.shutdown`、`pc.sleep`、`pc.reboot`、`pc.logout`、`pc.lock` | ui → riserbotd | 電源指令，轉成 `power` 送給電腦。UI 在關機類操作前會先請使用者確認。 |
| `pc.volume`、`pc.brightness`、`pc.mic` | ui → riserbotd | `value` 0–100。音量或麥克風大於 0 時同時取消靜音。 |
| `pc.micMute` | ui → riserbotd | `muted`。喇叭靜音改用 `mute` 巨集。 |
| `pc.macro` | ui → riserbotd | 依 `pc.macros` 的 `id` 執行巨集。 |

### 天氣

riserbotd 每 15 分鐘向 Open-Meteo 查一次並快取。`condition`／`code` 是 `clear`、`partly`、`cloudy`、`rain`、`storm`、`snow`、`fog` 之一。溫度是 °C，設定為英制時由 UI 換算。

| 訊息 | 方向 | 作用 |
|---|---|---|
| `weather.current` | riserbotd → ui | `temp`、`feels`、`humidity`、`condition`、`description`（目前語言的文字）。 |
| `weather.forecast` | riserbotd → ui | `days`（最多 8 天，依日期）：`dayMs`（當地中午）、`code`、`hi`、`lo`。 |
| `weather.hourly` | riserbotd → ui | `hours`（最多 12 筆）：`tMs`、`temp`、`code`、`rain`（% 或 null）。來源沒有逐時資料時為空。 |
| `weather.sun` | riserbotd → ui | 今天的 `sunriseMs`、`sunsetMs`；沒有（極晝、極夜）時為 null。 |
| `weather.air` | riserbotd → ui | `aqi`（美國 AQI）、`pm25`、`pm10`（µg/m³ 或 null）。該地點沒有資料時不送。 |
| `weather.updated` | riserbotd → ui | `updatedMs`、`stale`（true 表示上次更新失敗，顯示的是快取）。 |
| `weather.refresh` | ui → riserbotd | 立刻更新。 |

### 日曆

| 訊息 | 方向 | 作用 |
|---|---|---|
| `calendar.events` | riserbotd → ui | 合併後的完整清單，取代舊的，依 `startMs` 排序。最多 200 筆：`title`、`startMs`、`endMs`、`source`（`google`／`outlook`／`caldav`）、`allDay`。提醒彈窗由 UI 依 `calendar.remind` 決定。 |

### 代辦

| 訊息 | 方向 | 作用 |
|---|---|---|
| `todo.list` | riserbotd → ui | 未完成代辦的完整清單，取代舊的。最多 50 筆：`title`、`priority`（`low`／`normal`／`high`／`urgent`）、`status`（`todo`／`inProgress`）、可省略的 `dueMs`。依收到的順序保留，不排序。即使是空的也會在快照中送出。不持久化：riserbotd 重新啟動後，清單會是空的，直到桌面端再送一次。 |

### 媒體（正在播放與音樂控制）

| 訊息 | 方向 | 作用 |
|---|---|---|
| `media.state` | riserbotd → ui | 電腦正在播放內容的完整狀態，取代舊的。`active:false` 表示沒有在播（沒有其他欄位）。否則有：`title`（原樣顯示，`-` 表示沒有標題）、可省略的 `app`、`artist`、`album`、`playing`（`false` 表示暫停）、可省略的 `durationMs`／`positionMs`（直播沒有）、可省略的 `stale`、可省略的 `art`（base64 的 JPEG，≤ 96 px、≤ 16 KB；省略表示沒有封面，絕不會是上一首的封面）。每次變動都推，快照也會送（桌面端曾經送過才有）。進度不會一直推：`playing` 時 UI 從 `positionMs` 自己往後計時。`stale:true` 表示桌面端已斷線，保留最後的內容但顯示為暫停、進度停住。不持久化，曲名也不會寫進 log。 |
| `media.control` | ui → riserbotd → agent | `action`：`previous`、`playPause`、`next`。riserbotd 原樣轉給桌面端，不回覆；結果會以新的 `media.state` 回來。沒有桌面端連線時丟棄；`action` 不認得則回 `error{bad_args}`。 |

### 快速啟動

應用程式清單與實際路徑都在桌面端，Pi 只看得到 `id`。

| 訊息 | 方向 | 作用 |
|---|---|---|
| `launcher.catalog` | agent → riserbotd → ui | 要顯示的程式，連上時與清單變動時送出。`apps`（最多 24 個）：`id`、`name`（最多 24 字）、`icon`。 |
| `app.launch` | ui → riserbotd → agent | 開啟這個 `id` 的程式。 |
| `app.launch.result` | agent → riserbotd → ui | `id`、`ok`，失敗時有 `error`：`unknown_id`、`not_found`、`spawn_failed`。 |

### 番茄鐘

狀態機在 riserbotd 內，UI 只送指令並畫出狀態。時間長度來自設定鍵 `pomodoro.focus`／`short`／`long`／`rounds`／`autoNext`。

| 訊息 | 方向 | 作用 |
|---|---|---|
| `pomodoro.state` | riserbotd → ui | 執行中每秒一次，狀態改變時也送：`state`（`idle`、`focus`、`paused`、`short_break`、`long_break`）、`remaining` 與 `total`（秒）、`round`、`today`（今天完成的專注次數）。 |
| `pomodoro.start`、`pomodoro.pause`、`pomodoro.resume`、`pomodoro.stop` | ui → riserbotd | 指令。與目前狀態不符的會被忽略。 |

### 擴充模組（規劃中）

每個 USB 模組有一個穩定的字串 `id`（最多 32 字），由 riserbotd 在模組插著期間保持不變，UI 不假設位置。

| 訊息 | 方向 | 作用 |
|---|---|---|
| `module.attached` | riserbotd → ui | `id`、`moduleType`（來自模組的 HELLO 回覆）、`fwVer`（`x.y.z`）。相同 `id` 會取代該模組的資料。快照中每個模組各一則。 |
| `module.detached` | riserbotd → ui | `id`。 |
| `module.update` | ui → riserbotd | 對 `id` 開始 DFU 韌體更新。別的更新進行中時忽略。 |
| `module.update.progress` | riserbotd → ui | `id`、`progress` 0–100。 |
| `module.update.result` | riserbotd → ui | `id`、`ok`，成功時有新的 `fwVer`，失敗時有 `error`：`no_firmware`、`dfu_failed`、`detached`。 |

---

## 桌面端通道（CatToolbox ↔ riserbotd）

- WebSocket `ws://<host>:8000/ws/agent`，其他路徑回 404。要改監聽位址用環境變數 `RISERBOT_AGENT_URL`。
- 一個文字框一個 JSON，最多 4096 bytes，不加密。
- 共用密鑰是設定鍵 `agent.token`（8–63 個可列印 ASCII，不含空白）。
- 同時只有一個桌面端：**通過驗證**的新連線會踢掉舊連線；驗證沒過的連線不影響現有連線。兩台電腦用同一個 token 會輪流互踢，這是配對做出來之前的已知限制。

```mermaid
sequenceDiagram
    participant A as CatToolbox
    participant D as riserbotd
    A->>D: hello（5 秒內）
    D->>A: hello.ack
    D->>A: ui.info
    A->>D: info（一次）
    A->>D: levels、launcher.catalog
    loop 每秒
        A->>D: status
    end
    D-->>A: power / volume / brightness / mic / micMute / keys / app.launch
```

### 時間限制

| 項目 | 數值 |
|---|---|
| 連上後送 `hello` | 5 秒內，否則斷線 |
| `status` | 每秒一次；5 秒沒有合法的就視為離線並斷線 |
| WebSocket ping | 桌面端每 5 秒 ping，10 秒沒收到 pong 就重連 |
| 重連退避 | 0.5、1、2、5 秒 |
| 收到 `auth_failed`、`proto_mismatch` 後 | 桌面端停止重試，等使用者手動重連 |

`hello` 的檢查順序：JSON 與 `type` → `proto` 不是 1 回 `proto_mismatch` → `client` 不符或缺欄位回 `bad_args` → token 錯回 `auth_failed`，後三者回完即斷線。握手前送 `hello` 以外的訊息回 `not_ready`；握手後再送 `hello` 會被忽略。Pi 上的 `agent.token` 是空字串時一律 `auth_failed`。

### 握手與心跳

| 訊息 | 方向 | 作用 |
|---|---|---|
| `hello` | agent → riserbotd | 第一則：`proto`（1）、`client`（`"riserbot-desktop"`）、`token`、選填 `version`。 |
| `hello.ack` | riserbotd → agent | 接受。`proto`、選填 `version`。 |
| `status` | agent → riserbotd | 每秒一次，同時當心跳。`cpu`、`gpu`（%）、`ramUsedGB`、`ramTotalGB`、`diskUsedGB`（所有固定磁碟加總）、`diskTotalGB`、`down`、`up`（MB/s）、`cpuTemp`、`gpuTemp`（整數，讀不到為 null）、選填 `cpuMHz`。riserbotd 轉成 `pc.stats`。 |
| `info` | agent → riserbotd | `hello.ack` 之後一次：`name`、`cpu`、`gpu`、`os`。空字串表示讀不到。轉成 `pc.info`。 |
| `levels` | agent → riserbotd | 連上時與數值改變時：`volume`、`brightness`、`mic`、`muted`、`micMuted`。讀不到亮度時回報 0。轉成 `pc.levels`。 |
| `ui.info` | riserbotd → agent | 目前接上的 UI 版本（最多 32 字，空字串表示沒有 UI）。`hello.ack` 之後與 UI 連上／斷線時送。 |
| `error` | riserbotd → agent | `code`，見[錯誤碼](#錯誤碼)。 |

### 電腦推送的資料

| 訊息 | 方向 | 作用 |
|---|---|---|
| `calendar.events` | agent → riserbotd | 一次同步是完整清單，分成多個框送。`seq` 從 0 起每框加 1，`last: true` 表示最後一框，這時清單才生效。`sources`（已連結的帳號，每框相同）、`events`（每次同步最多 100 筆）：`title`（1–80）、`startMs`、`endMs`（不含）、`source`、`allDay`。`seq` 斷號、`sources` 改變、斷線或有一框不合法，整批丟棄（回 `bad_args`，沿用舊清單）。沒有 ack。 |
| `todo.list` | agent → riserbotd | 一次同步是未完成代辦的完整清單，分成多個框送。`seq` 從 0 起，`last: true` 時才生效。每次同步合計最多 50 筆。`title`（1–80）、`priority`、`status`（不接受 `done`）、可省略的 `dueMs`。任一框不合法、`seq` 斷號或中途斷線，整批丟棄（回 `bad_args`，沿用舊清單）。`todos` 為空且 `last: true` 時清單會被清空。沒有 ack。 |
| `media.now` | agent → riserbotd | 電腦正在播放的內容，一則；連線時送，之後只要 Pi 看得到的內容變了（換歌、播放／暫停、封面、停止）才送。單純的播放進度與拖曳進度條都不會送。`active:false` 表示沒有在播。否則有 `title`（1–100，沒有時為 `-`）、可省略的 `app`（≤ 40）、`artist`／`album`（≤ 80）、`playing`、可省略的 `durationMs`、`positionMs`（≤ `durationMs`）、`artId`。字串必須是原始 UTF-8（含 `\u` 跳脫會被拒絕）。不合法的訊息回 `bad_args`，舊狀態不動。沒有 ack。 |
| `media.art` | agent → riserbotd | `media.now.artId` 的封面：JPEG（最長邊 ≤ 96 px、≤ 16 KB），切成每則最多 2700 bytes 原始資料（`data` 為 base64，≤ 3600 字元）。`seq` 從 0 開始，`last: true` 才生效，且 `media.now` 一定先到。`seq` 跳號、`artId` 對不上、斷線或有不合法的 frame，整批丟棄（回 `bad_args`，沿用舊封面）。同一條連線同一個 `artId` 只送一次。沒有 ack。 |
| `launcher.catalog` | agent → riserbotd | 快速啟動的程式清單，`hello.ack` 之後與清單變動時送。`apps`（最多 24 個）：`id`、`name`、`icon`。 |
| `app.launch.result` | agent → riserbotd | 一次 `app.launch` 的結果。 |

### 給電腦的指令

只會送給已通過驗證的桌面端；桌面端遇到不認得的指令就忽略。

| 訊息 | 作用 |
|---|---|
| `power` | `action`：`shutdown`、`sleep`、`reboot`、`logout`、`lock`。UI 已經先請使用者確認。 |
| `volume`、`brightness`、`mic` | `value` 0–100。音量或麥克風大於 0 時同時取消靜音。 |
| `micMute` | `muted`。 |
| `keys` | Pi 上定義的快捷鍵巨集，`keys` 例如 `ctrl+shift+m`：小寫按鍵名稱用 `+` 相連；修飾鍵 `ctrl shift alt win`，再接一個按鍵（`a`–`z`、`0`–`9`、`f1`–`f24`、`enter`、`esc`、`tab`、`space`、`printscreen`、`volumemute`、`volumeup`、`volumedown`、`mediaplaypause`、`medianext`、`mediaprev`）。 |
| `app.launch` | `launcher.catalog` 裡某個程式的 `id`。實際路徑由桌面端保管。 |
| `media.control` | `action`：`previous`、`playPause`、`next`。對電腦目前的媒體工作階段操作；沒有在播時桌面端會忽略，結果以 `media.now` 回報。 |

### REST：`/api/config`

與 WebSocket 同一個埠，給桌面端的設定頁用。每個請求都要帶標頭 `Authorization: Bearer <agent.token>`；Pi 上沒設 token 時一律回 401。

| 請求 | 回應 |
|---|---|
| `GET /api/config` | `200 {"values":{...}}`，全部設定。機密只以 `agent.tokenSet` 這類旗標出現。 |
| `POST /api/config`，內容 `{"values":{...}}` | `200 {"values":{...}}`，內容是被接受的非機密項目；UI 會收到 `config.changed`。值不合法或想改 `agent.token` 時回 `400 {"error":"bad_args"}`。 |
| 其他路徑／其他方法 | `404`／`405` |

---

## 修改協定

1. 先改 `riserbot-contracts` 的 schema。
2. 更新前後端的 `external/contracts` submodule。
3. 依 schema 實作；指令名稱要完全一致（例如 `pc.shutdown`，不是 `pc.power`）。
4. 更新本頁。
