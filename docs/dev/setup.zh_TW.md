# 安裝與設定（開發環境）

開發有兩種環境，可混用：

| | PC（Linux／WSL／Windows） | Pi 上直接開發 |
|---|---|---|
| 系統 | 任何；後端要 Linux／WSL | **Raspberry Pi OS Lite 64-bit（trixie）** |
| 前端 | mock 後端，不需 Pi | linuxkms 全螢幕、真實觸控 |
| 用途 | 日常開發、截圖、單元測試 | 實機驗證、效能、硬體 |

## Raspberry Pi OS Lite + setup-dev.sh

1. 用 Raspberry Pi Imager 燒錄 **Raspberry Pi OS Lite 64-bit（trixie）**，設定使用者、主機名稱（慣例 `riserbot`）、Wi-Fi，啟用 ssh 並加入公鑰。
2. 在 Pi 上**直接**執行（不透過 ssh、不要用 root）：
   ```bash
   sudo apt-get install -y git
   git clone https://github.com/the-riser-bot/riserbot.git
   cd riserbot
   ./scripts/setup-dev.sh
   ```
3. 登出再登入（或重開機），讓群組變更生效。
4. 螢幕沒亮才需要改 `config.txt`，見[螢幕設定](../user/install-pi.md#螢幕設定有需要才做)；腳本不會動開機設定。
5. 啟停：
   ```bash
   ./scripts/start-pi.sh    # 先啟動 riserbotd，再啟動 riserbot-frontend（背景）
   ./scripts/stop-pi.sh
   ```

### setup-dev.sh 做了什麼

```mermaid
flowchart TD
    A["1. 檢查環境<br/>Debian 系、非 root、有 sudo"] --> B["2. apt 安裝<br/>工具鏈與前後端函式庫"]
    B --> C["3. 下載 Slint C++ SDK 1.18"]
    C --> D["4. 建立 riserbot 群組<br/>/etc/riserbot、/run/riserbot"]
    D --> E["5. clone 前後端（含 submodule）"]
    E --> F["6. 建置 riserbotd"]
    F --> G["7. 建置 riserbot-frontend"]
```

可重複執行，已完成的步驟會略過。

| 選項 | 說明 |
|---|---|
| `--skip-build` | 不建置前後端 |
| `--skip-sdk` | 不下載 SDK（CMake 會從原始碼編 Slint，需要 Rust） |
| `--sdk-arch host\|x86_64\|arm64\|all` | 下載哪種 SDK；x64 PC 要交叉編譯到 Pi 時用 `all` |
| `--slint-version X.Y.Z` | 指定 Slint 版本（預設 1.18.1） |

| 環境變數（選用） | 預設 |
|---|---|
| `RISERBOT_WORKSPACE` | 前後端 clone 在 `riserbot` 旁邊 |
| `RISERBOT_SDK_DIR` | `~/.local/share/riserbot/slint-sdk` |
| `RISERBOT_SLINT_VERSION` | `1.18.1` |
| `RISERBOT_FRONTEND_DIR`／`RISERBOT_BACKEND_DIR` | 自訂各 repo 位置 |

log 與 pid 在 `~/.local/state/riserbot`。

!!! tip "setup-dev.sh 也能在 Debian／Ubuntu x64 PC 上跑"
    會警告「不是 aarch64」：linuxkms 與背光等 Pi 專屬功能在 PC 上不能用，但可以編譯與測試。

## 只在 PC 上開發

不需要 Pi：照[編譯](build.md)在 PC 建置前端（mock 後端）與後端（Linux／WSL）。Pi 之後用 `deploy.sh` 交叉編譯部署，見[編譯](build.md#交叉編譯並部署)與[除錯](debug.md)。

## Pi 與 PC 之間

- ssh 公鑰登入，方便 `deploy.sh`（rsync）與 gdbserver
- 主機名稱走 mDNS（`avahi-daemon`）：`<hostname>.local`
- 桌面端（CatToolbox）連 Pi 的 `8000` 埠，token 見[連接電腦](../user/desktop.md)
