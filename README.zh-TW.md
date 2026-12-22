# riserbot-doc

[English](README.md) | 繁體中文

[RiserBot](https://github.com/the-riser-bot/riserbot)（以 Raspberry Pi 做成的螢幕增高架桌面助手）的文件網站，用 [MkDocs](https://www.mkdocs.org/) 與內建的 `readthedocs` 主題建置。網站預設顯示英文，另有繁體中文與簡體中文。英文頁是 `name.md`，繁體頁是 `name.zh_TW.md`。簡體中文是建置時由繁體頁面用 OpenCC 自動轉出的（`scripts/gen_zh_cn.py`），所以只要改 `name.zh_TW.md`，不要改 `*.zh_CN.md`。

分三部分：

- **使用者**：快速上手、安裝並設定樹莓派與 RiserBot 介面
- **開發者**：架構、編譯、除錯、通訊協定
- **貢獻**：程式碼風格、如何與 AI 協作

## 本機預覽

需要 Python 3.9 以上。

```bash
python -m venv .venv
. .venv/bin/activate          # Windows：.venv\Scripts\activate
pip install -r requirements.txt
mkdocs serve                  # http://127.0.0.1:8000
mkdocs build --strict         # 輸出到 site/，有壞連結會失敗
```

## 目錄
| 路徑 | 內容 |
|---|---|
| `mkdocs.yml` | 網站設定與導覽 |
| `docs/user/` | 使用者指南 |
| `docs/dev/` | 開發者指南 |
| `docs/contribute/` | 貢獻指南 |
| `scripts/` | 建置用的 hook（更新歷史、簡體中文）與 `serve.js` |
| `.github/workflows/docs.yml` | 每次 push／PR 都會建置；`main`／`master` 的 push 會部署到 GitHub Pages（每週與手動觸發也會） |

## 維護原則

- 規格以 `riserbot` repo 的 `docs/plan.md` 與 `riserbot-contracts` 為準；本站說明怎麼用、怎麼建，只連到規格，不複製。
- 每頁寫明「已在實機驗證」或「尚未驗證」，與 `history.md` 一致。
- 圖用 Mermaid（程式碼區塊標 `mermaid`）。

## 發佈

工作流程用官方的 GitHub Pages actions 部署。repo 只需要設定一次：**Settings → Pages → Build and deployment → Source 選 GitHub Actions**。之後每次 push 到 `main` 就會發佈到 `https://the-riser-bot.github.io/riserbot-doc/`。「更新歷史」需要工作流程讀得到 `riserbot-os` repo（公開，或另外加 token）。
