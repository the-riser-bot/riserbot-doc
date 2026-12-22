# riserbot-doc

English | [繁體中文](README.zh-TW.md)

Documentation site for [RiserBot](https://github.com/the-riser-bot/riserbot), the Raspberry Pi based monitor-riser desktop assistant. Built with [MkDocs](https://www.mkdocs.org/) and the `readthedocs` theme (built into MkDocs). The site opens in English by default and is also available in Traditional Chinese and Simplified Chinese. English pages are `name.md`, Traditional Chinese pages are `name.zh_TW.md`. Simplified Chinese (`name.zh_CN.md`) is generated from the Traditional Chinese pages at build time with OpenCC (`scripts/gen_zh_cn.py`), so edit `name.zh_TW.md`, not `*.zh_CN.md`.

Three parts:

- **Users**: quick start, installing and configuring the Raspberry Pi and the RiserBot UI
- **Developers**: architecture, build, debug, protocol
- **Contributing**: coding style, how to work with an AI assistant

## Preview locally

Python 3.9 or newer is required.

```bash
python -m venv .venv
. .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
mkdocs serve                  # http://127.0.0.1:8000
mkdocs build --strict         # outputs to site/, fails on broken links
```

## Layout

| Path | Content |
|---|---|
| `mkdocs.yml` | Site config and navigation |
| `docs/user/` | User guide |
| `docs/dev/` | Developer guide |
| `docs/contribute/` | Contributing guide |
| `scripts/` | Build hooks (changelog, Simplified Chinese) and `serve.js` |
| `.github/workflows/docs.yml` | Builds on every push and PR; deploys to GitHub Pages from `main` / `master` (also weekly and on demand) |

## Rules

- Specs live in `docs/plan.md` of the `riserbot` repo and in `riserbot-contracts`. This site explains how to use and build things; it links to the specs instead of copying them.
- Every page says whether it was verified on real hardware, consistent with `history.md`.
- Diagrams use Mermaid (a code block tagged `mermaid`).

## Publishing

The workflow deploys with the official GitHub Pages actions. One-time setup in the repository: **Settings → Pages → Build and deployment → Source: GitHub Actions**. After that every push to `main` publishes the site at `https://the-riser-bot.github.io/riserbot-doc/`. The changelog needs the `riserbot-os` repository to be readable by the workflow (public, or add a token).
