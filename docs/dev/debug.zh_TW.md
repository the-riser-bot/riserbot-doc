# 除錯

## 先判斷問題出在哪一層

```mermaid
flowchart TD
    A["畫面不對"] --> B{"PC mock 也會嗎？"}
    B -->|是| C["View / ViewModel 問題<br/>用 --snapshot 截圖、ui_check"]
    B -->|否| D{"看 ipc log：後端送了什麼？"}
    D -->|後端送錯| E["riserbotd 問題<br/>test_ipc.py / gdb"]
    D -->|協定對、UI 不對| F["SocketBackend 解析<br/>tst_socketbackend"]
    D -->|只在 Pi| G["平台問題<br/>linuxkms、字型、權限"]
```

## PC 上：UI + 真的 riserbotd

```bash
# 終端 1：後端（WSL / Linux）
echo '{"agent.token":"dev-token-1234"}' > /tmp/rb.json
RISERBOT_SOCK=/tmp/rb.sock RISERBOT_CONFIG=/tmp/rb.json RISERBOT_DEBUG=1 ./build/riserbotd

# 終端 2：UI 連到它
scripts/dev.sh --backend socket=/tmp/rb.sock
```

接著在 CatToolbox 填主機 `localhost`、token `dev-token-1234`。WSL2 連不到時改 `127.0.0.1`，或確認 `.wslconfig` 沒關掉 `localhostForwarding`。

### 常用環境變數

| 變數 | 用途 |
|---|---|
| `RISERBOT_SOCK` / `RISERBOT_CONFIG` | UI socket、設定檔路徑 |
| `RISERBOT_AGENT_URL` | 桌面端監聽位址（預設 `http://0.0.0.0:8000`） |
| `RISERBOT_DEBUG=1` | 詳細 log |
| `RISERBOT_LOG_DIR` | 日誌目錄（預設 `/data/log`） |
| `RISERBOT_WEATHER_URL` | 把天氣 API 指到本機測試伺服器 |

## Pi 上：gdbserver + VS Code

```bash
PI_HOST=riserbot.local scripts/deploy.sh --debug    # 交叉編譯並以 gdbserver 啟動（埠 2345）
```

第一次先執行 `scripts/setup-debug.sh <Pi 位址>`（需要 `gdb-multiarch` 與 C/C++ 擴充），之後按 F5。範本在 `scripts/launch.json.example`。

## 日誌

| 位置 | 內容 |
|---|---|
| `/data/log/riserbotd-YYYY-MM-DD.log` | 後端 |
| `/data/log/ipc-YYYY-MM-DD.log` | UI 與後端往來的每一行（`token`／`password`／`psk`／`secret`／`apikey` 遮成 `"***"`） |
| `/data/log/frontend-*.log` | 前端 |
| `~/.local/state/riserbot/*.log` | `start-pi.sh` 啟動時 |
| UI：Others → Debug log | 即時日誌（一行一筆，永遠跟最新） |

riserbot-os 也可從 `http://riserbot-os.local:8080` 的 Logs 頁下載。

## 整合測試要注意

- 每個測試用 `RISERBOT_AGENT_URL` 指到專用的 `127.0.0.1` 埠；綁定失敗要視為測試失敗，避免打到開發中的 riserbotd。
- 行為變更時先改測試：`tst_mockbackend.cpp` 是 mock 的規格。
