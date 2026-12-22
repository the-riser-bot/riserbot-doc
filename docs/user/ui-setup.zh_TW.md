# 設定 RiserBot 介面

## 操作

| 手勢 | 效果 |
|---|---|
| 左右滑動 | 切換頂層頁：Home、PC、Apps、Modules、Others（會循環） |
| 從螢幕頂端往下滑 | 開啟快速面板（背光、音量、快捷磁貼）。首頁與全螢幕畫面都可用 |
| 在快速面板上往上滑，或點面板外 | 關閉快速面板 |
| 從螢幕底端往上滑（首頁） | 開啟頁面 Dock（直接跳到五個頁面之一，點外面關閉） |
| 返回箭頭 | 離開全螢幕畫面（天氣、日曆、待辦、設定…） |

下面的動畫是用 UI 的實際截圖（電腦上的 mock 後端）加上手指標記合成的，不是 Pi 實機錄影。

### 切換頁面

![左右滑動切換頁面](../assets/gesture-pages-zh_TW.gif){ width="420" }

### 頁面 Dock

![從底端往上滑開啟頁面 Dock](../assets/gesture-dock-zh_TW.gif){ width="420" }

### 快速面板

![從頂端往下滑開啟快速面板](../assets/gesture-quick-zh_TW.gif){ width="420" }

## 設定頁

從 **Others → 設定** 進入。每個分類各有一個畫面。截圖來自電腦上的 mock 後端（Wi-Fi 清單、版本等為範例資料），不是實機畫面。

### 網路

Wi-Fi 掃描、連線、忘記。

![設定：網路](../assets/ui-settings-network-zh_TW.png){ width="420" }

### 天氣

在電腦的 CatToolbox 設定位置，見[連接電腦](desktop.md#weather天氣)。

![設定：天氣](../assets/ui-settings-weather-zh_TW.png){ width="420" }

### 日曆與通知

事件前幾分鐘提醒。

![設定：日曆與通知](../assets/ui-settings-calendar-zh_TW.png){ width="420" }

### 電腦

`agent.token`、關機類動作是否二次確認。

![設定：電腦](../assets/ui-settings-pc-zh_TW.png){ width="420" }

### 外觀

主題與強調色，即時生效。

![設定：外觀](../assets/ui-settings-appearance-zh_TW.png){ width="420" }

### 系統

背光、夜間調暗、語言（繁中／簡中／English）、重設。

![設定：系統](../assets/ui-settings-system-zh_TW.png){ width="420" }

### 關於

版本與裝置資訊。

![設定：關於](../assets/ui-settings-about-zh_TW.png){ width="420" }

### 授權

第三方軟體、字型與圖示的授權；點一列可看完整授權文字。

![設定：授權](../assets/ui-settings-licences-zh_TW.png){ width="420" }

!!! note "已儲存但尚未生效的設定"
    有幾項設定目前只會儲存，還沒有作用。背光亮度低於 30% 時會被限制在 30%（實機低於此面板反而更暗）。

## 音樂控制

電腦正在播放的內容（Spotify、瀏覽器、媒體播放器…）會顯示在 Pi 上，也能直接從 Pi 控制。需要 CatToolbox 已連到 Pi（見[連接電腦](desktop.md#正在播放)）。

- **PC 頁**：狀態圓環下方的卡片。顯示封面、曲名與歌手，下面有**上一首**、**播放／暫停**、**下一首**三個按鈕，以及進度條與已播／總長度（直播沒有進度條）。
- **鎖定畫面**：有內容在播時，時鐘移到左邊、封面在中間、曲名與歌手在右邊。只顯示，按鈕在 PC 頁；暫停時封面會變暗。
- **沒有在播**：卡片顯示「Nothing is playing」（目前沒有播放）；電腦還沒回報過任何內容時，顯示「No data from the desktop app yet」。
- **電腦斷線**：畫面保留最後一首，但顯示為暫停、進度條停住；電腦重新連上之前按鈕沒有作用。

原本在 PC 頁的電腦名稱、CPU、GPU、記憶體與系統，現在移到**設定 → PC info**。

!!! note "限制"
    在電腦上拖曳進度條（seek）不會送到 Pi，所以 Pi 的進度條可能暫時有誤差，下次換歌或暫停時校正。Pi 上的卡片沒有拖曳進度與音量。尚未在 Pi 實機驗證。

## 天氣

資料來自 [Open-Meteo](https://open-meteo.com/)（免費、非商業用途、CC BY 4.0），每 15 分鐘更新；斷網時顯示快取與更新時間。位置在電腦上用 CatToolbox 的 Weather 分頁搜尋城市設定，座標會直接送到 Pi（見[連接電腦](desktop.md#weather天氣)），觸控螢幕上不用輸入。

## 語言

**設定 → 系統 → 語言**，切換後立即生效，不需重開。
