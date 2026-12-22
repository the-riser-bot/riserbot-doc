# Architecture

```mermaid
flowchart LR
    subgraph PI["RiserBot (Raspberry Pi)"]
        UI["riserbot-frontend<br/>C++17 + Slint"] <-->|"Unix socket<br/>NDJSON"| BE["riserbotd<br/>C + Mongoose"]
    end
    DESK["CatToolbox (Windows)"] <-->|"ws /ws/agent<br/>REST /api/*"| BE
    BE -.->|"PCIe power-on (planned)"| DESK
    BE --> CLOUD["Open-Meteo"]
    BE <-->|"USB 2.0 CDC"| MOD["STM32 module (planned)"]
```

## Design principles

1. **riserbotd is the hub.** The UI and the desktop app both connect to it. The UI is on the same Pi and uses a local Unix socket (no TCP port); the desktop app uses WebSocket / REST, the only entry the Pi opens to the LAN, and finds the Pi via mDNS.
2. **Works with the PC off.** Weather, cached calendar and Pomodoro run on their own.
3. **Centralized settings.** Settings and secrets live in `/etc/riserbot/config.json` (mode 600) on the Pi. The backend sends state codes only; translation happens in the UI.

## riserbotd (`riserbot-backend/src`)

Single-threaded event loop (`mg_mgr_poll`).

| File | Role |
|---|---|
| `main.c` | Startup, wires the modules together |
| `ipc_frontend` | UI Unix socket: pushes state, receives actions; one UI connection only |
| `ws_agent`, `pc`, `pc_ctl` | Desktop token auth, state → `pc.*`, command forwarding |
| `rest_api` | `/api/config` |
| `config` | Read/write and validate settings, mask secrets |
| `weather*` | Periodic Open-Meteo requests, cache |
| `calendar` | Receive and cache events from the desktop app |
| `todo` | Receive and cache the desktop app's unfinished todos (memory only) |
| `pomodoro` | Pomodoro state machine |
| `net*` | Wi-Fi scan / connect through `nmcli` |
| `backlight` | Backlight and night dimming |
| `ota*` | Follow SWUpdate progress for the update notice |
| `rblog` | Dated log files with secrets masked |

## riserbot-frontend (MVVM)

| Layer | Location | Role |
|---|---|---|
| View | `src/view/**/*.slint` | Screens; read ViewModel properties, fire callbacks |
| ViewModel | `src/viewmodel/` | Format data, turn callbacks into backend commands |
| Model | `src/model/` | `IBackend`: `MockBackend` (PC) and `SocketBackend` (Pi) |

Data flow: `View callback → ViewModel → IBackend.command()`; `IBackend listener → ViewModel → View`. The UI is designed at 800×480 and scales proportionally.

## Connection flow

UI connects → `hello` → `hello.ack` → a full state snapshot in fixed order → `sync.done` → only changes afterwards. So a backend restart never leaves the UI on stale data; the UI reconnects with backoff (0.5 → 1 → 2 → 5 s) and shows "backend offline" meanwhile.

## Why these choices

- **Slint + C++**: on the Pi it draws straight to the display through linuxkms, so no desktop environment is needed. The earlier Qt/QML version was removed.
- **C + Mongoose**: riserbotd is a WebSocket/REST server, an HTTPS client and a Unix socket server at once, and one single-threaded event loop is enough. Mongoose is GPL, which is compatible with Slint's GPL-3.0.
- **NDJSON**: one JSON object per line, so reading `ipc-*.log` shows exactly what the UI and the backend said to each other.
