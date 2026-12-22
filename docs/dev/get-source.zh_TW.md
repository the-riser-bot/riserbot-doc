# 取得程式碼

| Repo | 說明 | submodule |
|---|---|---|
| `riserbot` | 規劃、文件、開發腳本 | — |
| `riserbot-frontend` | Pi UI | `external/contracts`、`external/ui-common` |
| `riserbot-backend` | riserbotd | `external/contracts` |
| `riserbot-os` | Buildroot 映像 | `external/` 內的 Buildroot 等 |

前後端使用 git submodule，clone 一定要加 `--recursive`：

```bash
git clone --recursive https://github.com/the-riser-bot/riserbot-frontend.git
git clone --recursive https://github.com/the-riser-bot/riserbot-backend.git
```

忘了加的話：

```bash
git submodule update --init --recursive
```

建議把各 repo 放在同一個工作區目錄下（`riserbot-ws/`）；VS Code 遠端除錯預期 `riserbot-frontend` 放在 `riserbot-backend` 旁邊。

!!! warning "不要複製共用資源"
    協定 schema 只改 `riserbot-contracts`；色盤、圖示、字型只改 `riserbot-ui-common`。改完更新 submodule，**不要**複製回各 repo。
