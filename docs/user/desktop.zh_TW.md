# 連接電腦（CatToolbox）

要在 RiserBot 上看電腦狀態、控制電腦、快速啟動程式、看日曆，電腦端要先裝好 **CatToolbox**（Windows 10/11）。下載安裝後，照下面的步驟連上 Pi。

**[下載 CatToolbox](https://github.com/minexo79/CatToolbox/releases)**

```mermaid
sequenceDiagram
    participant C as CatToolbox（PC）
    participant P as riserbotd（Pi）
    C->>P: WebSocket /ws/agent + token
    P-->>C: hello.ack
    loop 每秒
        C->>P: status（CPU/GPU/RAM/磁碟/網路）
    end
```

## 設定流程

目前沒有配對碼，**兩邊填同一組 token** 就能連。

### 1. 在 Pi 設定 token

觸控螢幕上：**設定 → 電腦**，填入 `agent.token`。長度 8–63 個可列印 ASCII 字元，不能有空白。

### 2. 在 CatToolbox 開啟設定

點左側欄的 **Settings**（齒輪圖示）。

![CatToolbox 左側欄的 Settings](../assets/cattoolbox-settings-icon.png){ width="120" }

### 3. 填入 RiserBot 連線資料

在設定頁的 **RiserBot** 區塊：

![CatToolbox 的 RiserBot 設定](../assets/cattoolbox-settings.png)

| 欄位 | 填什麼 |
|---|---|
| Connect to the Pi | 打開。預設是關的；打開後 Pi 才能關機、送按鍵、開程式 |
| Host | `riserbot-os.local`（預設值 `riserbot.local` 是 Raspberry Pi OS 開發環境用的）；找不到名稱時填 Pi 的 IP |
| Port | `8000` |
| Update service port | `8080`，Firmware update 分頁用，通常不用改 |
| Token | 跟 Pi 上 `agent.token` 同一組：8–63 個可列印字元，不能有空白 |

這一區的補充：

- Host 欄位在你修改前會顯示 `riserbot.local`；用 RiserBot OS 映像請改填 `riserbot-os.local`。
- 連線沒有加密。Pi 一次只接受一台電腦，所以舊的 Qt 程式同時開著會把這邊踢掉。
- 設定頁再往下還有和 RiserBot 無關的區塊（例如 Post alerts: data），不用理它。

### 4. 確認連線

回到 CatToolbox 的 **RiserBot** 頁，看 **Status** 分頁的 Connection：

![CatToolbox 的 RiserBot 狀態頁](../assets/cattoolbox-status.png)

截圖是連線前的狀態：Connection 是 Off，所有數值都是 —。頁面上的 **Open settings** 可直接跳回上面的設定頁。

- 連上後 Connection 不再是 Off，Versions 與 This PC 會出現資料。
- Pi 的電腦頁數值每秒更新。
- 關掉 CatToolbox 後，Pi 會在 5 秒內顯示電腦已關機。

這頁還有 Quick launch、Calendar、Weather、Firmware update 四個分頁，見下一節。

!!! warning "注意"
    - token 是空的就一定連不上。
    - 同一個 token 只能給一台電腦用；兩台用同一組會互相踢掉。
    - 連線是區網內的明文 WebSocket，不要暴露到公網。
    - 打開 Connect to the Pi 等於讓 Pi 可以控制這台電腦，只在你信任的網路使用。

## 其他分頁

以下都在 CatToolbox 的 **RiserBot** 頁。畫面是英文介面。

### Quick launch（快速啟動）

決定 Pi 的「快速啟動」頁有哪些按鈕。Pi 上的按鈕只會送出 id，真正的路徑只留在這台電腦上，最多 24 項。

![Quick launch 分頁](../assets/cattoolbox-quicklaunch.png)

1. 按右上角 **New** 新增一項（**Import old list** 可匯入舊的清單）。
2. 在下方填寫：

    | 欄位 | 說明 |
    |---|---|
    | Name | 顯示名稱，最多 24 個字元 |
    | Id | 小寫英文字母、數字、`-`、`_` |
    | Icon | 按鈕圖示，預設 `apps` |
    | Path, shortcut or address | 程式路徑、捷徑或網址，例如 `steam://...` |
    | Arguments | 啟動參數（選填） |

3. 按 **Save** 儲存，**Test** 在這台電腦上試著開一次，**Delete** 刪除；上下箭頭調整順序。

### Calendar（日曆）

讓 CatToolbox 讀取你的行事曆並推給 Pi。兩者都是唯讀。

![Calendar 分頁](../assets/cattoolbox-calendar.png)

- **Google**：同步你在 Google Calendar 裡勾選的日曆。填入 Client ID 與 Client Secret 後按 **Connect**。Client Secret 加密存在這台電腦上，不會送到 Pi。
- **Outlook**：同步帳號的預設日曆。填入 Application (client) ID 後按 **Connect**。

未連線時兩邊都顯示 Not connected。往下捲還有 CalDAV 區塊。

### Weather（天氣）

在電腦上設定 Pi 的天氣位置，不用在觸控螢幕上輸入經緯度。

![Weather 分頁](../assets/cattoolbox-weather.png)

| 項目 | 說明 |
|---|---|
| Find a city | 用 Open-Meteo 搜尋城市，選一個結果後，城市名稱與座標會一起送到 Pi |
| City | 只是顯示用；實際是用座標查天氣 |
| Coordinates | 展開後可手動輸入座標 |
| Temperature unit | 溫度單位，預設 °C |
| Update every (minutes) | 更新間隔，預設 15 分鐘 |

頁面上方出現「The token is wrong, or no token is set on the Pi.」代表還沒連上 Pi：確認 Connect to the Pi 已打開、兩邊 token 相同，再按 **Reload**。

### Firmware update（韌體更新）

把 `.swu` 更新檔經 Pi 上 swupdate 的網頁服務（預設 8080 埠）裝進去，作用等同 `http://riserbot-os.local:8080` 的 OTA 上傳。

![Firmware update 分頁](../assets/cattoolbox-firmware.png)

1. **Choose file…** 選 `.swu` 檔。
2. 按 **Start update** 開始上傳；**Cancel upload** 可中途取消。
3. **Upload** 顯示上傳進度，下方 **Reported by the device** 展開可看裝置回報的訊息。

!!! danger "注意"
    這個通道沒有加密也沒有驗證，只能在你信任的網路使用。安裝過程中不要關掉裝置電源。

## 正在播放

連線之後，CatToolbox 會把電腦正在播放的內容（任何 Windows 媒體工作階段：Spotify、瀏覽器、媒體播放器…）送到 Pi：曲名、歌手、專輯、播放狀態、進度與一張小封面。Pi 會顯示在 PC 頁與鎖定畫面，Pi 上的**上一首／播放／暫停／下一首**按鈕則會對電腦目前的媒體工作階段按下相同的鍵。見[音樂控制](ui-setup.md#音樂控制)。

- 除了連線之外，電腦端不用另外設定；每次重新連線都會再送一次。
- Pi 只能按上一首／播放暫停／下一首，不能拖曳進度或調整單首音量。
- 曲目資訊只放在 Pi 的記憶體，不會寫進 log。

## 尚未支援

- **PCIe 開機**（從 Pi 喚醒電腦）：規劃中，需要自製轉接卡，UI 目前沒有開機按鈕。
- 筆電內建螢幕的亮度控制（亮度走 DDC/CI，只支援外接螢幕）。
