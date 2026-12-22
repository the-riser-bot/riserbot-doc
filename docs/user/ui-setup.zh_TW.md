# 設定 RiserBot 介面

## 操作

| 手勢 | 效果 |
|---|---|
| 左右滑動 | 切換頂層頁：Home、PC、Apps、Modules、Others（會循環） |
| 從螢幕頂端往下滑 | 開啟快速面板（背光、播放控制、音量、快捷磁貼）。首頁與全螢幕畫面都可用 |
| 在快速面板上往上滑，或點面板外 | 關閉快速面板 |
| 從螢幕底端往上滑（首頁） | 開啟頁面 Dock（直接跳到五個頁面之一，點外面關閉） |
| 返回箭頭 | 離開全螢幕畫面（天氣、日曆、待辦、設定…） |

### 切換頁面

![左右滑動切換頁面](../assets/gesture-pages-zh_TW.gif){ width="800" }

### 頁面 Dock

![從底端往上滑開啟頁面 Dock](../assets/gesture-dock-zh_TW.gif){ width="800" }

### 快速面板

![從頂端往下滑開啟快速面板](../assets/gesture-quick-zh_TW.gif){ width="800" }

電腦有內容在播時，面板上會有小型播放器（曲名、歌手、上一首／播放暫停／下一首），見[音樂控制](#音樂控制)。

## 設定頁

從 **Others → 設定** 進入。每個分類各有一個畫面。

### 網路

Wi-Fi 掃描、連線、忘記。

![設定：網路](../assets/ui-settings-network-zh_TW.png){ width="800" }

### 天氣

在電腦的 CatToolbox 設定位置，見[連接電腦](desktop.md#weather天氣)。

![設定：天氣](../assets/ui-settings-weather-zh_TW.png){ width="800" }

### 日曆與通知

事件前幾分鐘提醒。

![設定：日曆與通知](../assets/ui-settings-calendar-zh_TW.png){ width="800" }

### 電腦

`agent.token`、關機類動作是否二次確認。

![設定：電腦](../assets/ui-settings-pc-zh_TW.png){ width="800" }

### 外觀

主題與強調色，即時生效。**主畫面卡片**決定首頁時鐘下方的卡片顯示什麼：**日曆**（接下來的行程，預設）或**待辦**（電腦端未完成的待辦）。切換後立即生效，重開機後保留。兩種選擇下，日曆與待辦頁面都還是能從 Dock 進入。

![設定：外觀](../assets/ui-settings-appearance-zh_TW.png){ width="800" }

### 系統

背光、夜間調暗、語言（English／簡中／繁中）、重設。

![設定：系統](../assets/ui-settings-system-zh_TW.png){ width="800" }

### 關於

版本與裝置資訊。

![設定：關於](../assets/ui-settings-about-zh_TW.png){ width="800" }

### 授權

第三方軟體、字型與圖示的授權；點一列可看完整授權文字。

![設定：授權](../assets/ui-settings-licences-zh_TW.png){ width="800" }

!!! note "已儲存但尚未生效的設定"
    有幾項設定目前只會儲存，還沒有作用。背光亮度低於 30% 時會被限制在 30%（實機低於此面板反而更暗）。

## 音樂控制

電腦正在播放的內容（Spotify、瀏覽器、媒體播放器…）會顯示在 Pi 上，也能直接從 Pi 控制。需要 CatToolbox 已連到 Pi（見[連接電腦](desktop.md#正在播放)）。

- **PC 頁**：狀態磁貼下方的卡片。顯示封面、曲名與歌手，下面有**上一首**、**播放／暫停**、**下一首**三個按鈕。
- **鎖定畫面**：有內容在播時，右下角顯示封面，左側是靠右對齊的曲名與歌手；時鐘位置不變。日期、提醒、下一個行程與番茄鐘排在時鐘下方同一行，以「|」分隔。只顯示，按鈕在 PC 頁；暫停時封面會變暗。
- **沒有在播**：卡片顯示「Nothing is playing」（目前沒有播放）；電腦還沒回報過任何內容時，顯示「No data from the desktop app yet」。
- **電腦斷線**：畫面保留最後一首，但顯示為暫停；電腦重新連上之前按鈕沒有作用。

PC 頁：

![PC 頁的音樂控制卡片](../assets/ui-pc-music-zh_TW.png){ width="800" }

鎖定畫面：

![鎖定畫面右下角的播放狀態](../assets/ui-lock-music-zh_TW.png){ width="800" }

!!! note "限制"
    Pi 上的卡片沒有進度條，也不能拖曳進度或調整音量。尚未在 Pi 實機驗證。

## 天氣

資料來自 [Open-Meteo](https://open-meteo.com/)（免費、非商業用途、CC BY 4.0），每 15 分鐘更新；斷網時顯示快取與更新時間。位置在電腦上用 CatToolbox 的 Weather 分頁搜尋城市設定，座標會直接送到 Pi（見[連接電腦](desktop.md#weather天氣)），觸控螢幕上不用輸入。

## 語言

**設定 → 系統 → 語言**（English、簡體中文、繁體中文），切換後立即生效，不需重開。沒設定過時預設是 English。
