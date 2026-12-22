# 疑難排解

| 症狀 | 檢查 |
|---|---|
| 螢幕全黑 | 確認 DSI 排線；螢幕接在 DSI0 時要加 `dtoverlay=vc4-kms-dsi-7inch,dsi0`（見[安裝](install-pi.md#螢幕設定有需要才做)） |
| 觸控方向或沒反應 | 官方螢幕不需改 `cmdline.txt` 也不需設觸控旋轉；確認使用者在 `input`、`video`、`render` 群組（開發環境） |
| 找不到 `riserbot-os.local` | 區網需支援 mDNS；改用路由器上看到的 IP。Windows 可能需安裝 Bonjour |
| 畫面一直顯示「後端離線」 | `riserbotd` 沒在跑：網頁控制台 8080 重啟後端，或看 `riserbotd-*.log` |
| 中文變方塊 | Raspberry Pi OS Lite 要裝 `fonts-noto-cjk`；riserbot-os 內建 wqy-microhei |
| CatToolbox 連不上 | token 兩邊是否相同、長度 8–63、Pi 的 8000 埠是否被防火牆擋；看 `riserbotd` log 是否有 `auth_failed` |
| 天氣沒更新 | 確認 CatToolbox 的 Weather 分頁位置有設定、Pi 有網路；斷網時只顯示快取 |

## 取得日誌

- riserbot-os：`http://riserbot-os.local:8080` 的 **Logs** 頁，或 `/data/log/`
- 開發環境：`~/.local/state/riserbot/*.log`
- UI 內：**Others → Debug log**

回報問題時請附上日誌（token／密碼已自動遮蔽）與版本（**設定 → 關於**）。
