# Get the source

| Repo | Description | Submodules |
|---|---|---|
| `riserbot` | Plan, docs, dev scripts | — |
| `riserbot-frontend` | Pi UI | `external/contracts`, `external/ui-common` |
| `riserbot-backend` | riserbotd | `external/contracts` |
| `riserbot-os` | Buildroot image | Buildroot etc. under `external/` |

Frontend and backend use git submodules, so always clone with `--recursive`:

```bash
git clone --recursive https://github.com/the-riser-bot/riserbot-frontend.git
git clone --recursive https://github.com/the-riser-bot/riserbot-backend.git
```

If you forgot:

```bash
git submodule update --init --recursive
```

Keep all repos in one workspace folder (`riserbot-ws/`); VS Code remote debugging expects `riserbot-frontend` next to `riserbot-backend`.

!!! warning "Never copy shared assets"
    Change protocol schemas only in `riserbot-contracts`, and palette / icons / fonts only in `riserbot-ui-common`. Then update the submodule; do **not** copy them back into repos.
