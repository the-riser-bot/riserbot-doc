# Protocol

RiserBot has two message channels. Both carry one JSON object per message, and every message has a `type` field. The JSON schemas in [riserbot-contracts](https://github.com/the-riser-bot/riserbot-contracts) are the only authority: if this page and a schema disagree, the schema is right.

| Channel | Between | Transport | Schemas |
|---|---|---|---|
| **UI channel** | riserbot-frontend ↔ riserbotd (same Pi) | Unix socket `/run/riserbot/frontend.sock`, NDJSON | `ipc`, `pc`, `weather`, `calendar`, `todo`, `media`, `launcher`, `module`, `pomodoro` |
| **Desktop channel** | CatToolbox (PC) ↔ riserbotd | WebSocket `ws://<pi>:8000/ws/agent`, one JSON per text frame; REST `/api/config` | `agent` |

riserbotd sits in the middle. The PC reports into it, it turns the reports into the messages the UI understands, and it forwards the UI's commands back to the PC.

```mermaid
flowchart LR
    PC["CatToolbox"] -- "agent messages" --> D["riserbotd"]
    D -- "pc.* weather.* calendar.* ..." --> UI["riserbot-frontend"]
    UI -- "pc.* pomodoro.* config.set ..." --> D
    D -- "power / volume / keys / app.launch ..." --> PC
```

## Conventions

- **Direction** is written `a → b`. `ui` is riserbot-frontend, `agent` is CatToolbox, `riserbotd` is the backend.
- **State is sent as codes and numbers, never display text.** The UI translates. The only display strings are the ones that come from outside: weather `description`, calendar and todo titles and the PC's own `pc.info` strings.
- **Strings are raw UTF-8.** Do not escape non-ASCII characters as `\uXXXX`; Mongoose does not support it, and calendar titles written that way are rejected.
- **Units**: percent, GB (1 GB = 1073741824 bytes), °C, network in MB/s (1 MB = 1048576 bytes), times as Unix time in milliseconds (`...Ms`), remaining time in seconds.
- **Schemas are strict** (`additionalProperties: false`). An unknown extra field counts as `bad_args`.
- **Protocol version** is `proto: 1`, exchanged in `hello` / `hello.ack`.

### Error codes

Sent as `{"type":"error","code":"..."}`.

| Code | Meaning | Connection |
|---|---|---|
| `bad_json` | Not a JSON object | kept |
| `bad_type` | `type` missing or unknown | kept |
| `bad_args` | A field is missing, has the wrong type, is out of range, or is an unknown extra field | kept |
| `not_ready` | Sent before the handshake finished | kept |
| `proto_mismatch` | `proto` is not 1 | closed |
| `auth_failed` | Token missing or wrong (desktop channel) | closed |
| `too_large` | Message over the limit (UI 64 KiB per line, desktop 4096 bytes per frame) | closed |

On the UI channel only `bad_json`, `bad_type`, `bad_args`, `too_large`, `proto_mismatch` and `not_ready` occur; `auth_failed` is desktop-channel only.

---

## UI channel (riserbot-frontend ↔ riserbotd)

- Socket `/run/riserbot/frontend.sock`, mode 0660, group `riserbot`. Messages end with `\n`; a line may be up to 64 KiB.
- One UI at a time. A new connection replaces the old one.
- After `hello` the backend sends the full state, then only changes. That is why a restarted backend never leaves the UI on old data.

```mermaid
sequenceDiagram
    participant U as riserbot-frontend
    participant D as riserbotd
    U->>D: hello
    D->>U: hello.ack
    D->>U: snapshot (config.snapshot ... module.attached)
    D->>U: sync.done
    Note over U,D: from here only changes are pushed
```

The snapshot order is fixed: `config.snapshot`, `network.status`, `pc.connection`, `pc.levels`, `pc.macros`, `pc.info`, `pc.stats`, `pc.history`, `pomodoro.state`, `weather.current`, `weather.forecast`, `weather.hourly`, `weather.sun`, `weather.air`, `weather.updated`, `calendar.events`, `todo.list`, `media.state`, `launcher.catalog`, `system.update`, then one `module.attached` per present module, then `sync.done`.

### Session

| Message | Direction | What it does |
|---|---|---|
| `hello` | ui → riserbotd | First message. `proto` (1), `client` (`"riserbot-frontend"`), optional `version`. |
| `hello.ack` | riserbotd → ui | Accepts the session. `proto`, optional `version` (backend version). |
| `sync.done` | riserbotd → ui | End of the snapshot. |
| `error` | riserbotd → ui | `code`, see [error codes](#error-codes). |

### Config

Setting keys are dotted names such as `pomodoro.focus`, plus `locale`. Secrets are never sent out: the write-only key `agent.token` is accepted by `config.set`, and the snapshot only carries a boolean `agent.tokenSet`.

| Message | Direction | What it does |
|---|---|---|
| `config.snapshot` | riserbotd → ui | Whole config as `values`. Sent on connect and again after `config.reset`. |
| `config.changed` | riserbotd → ui | The accepted changes as `values`. Also sent when the desktop changed a value through `/api/config`. |
| `config.set` | ui → riserbotd | `values`: `{key: value}` to change. Validated and saved to `/etc/riserbot/config.json`; the answer is `config.changed`, or `error{bad_args}`. |
| `config.reset` | ui → riserbotd | Restore the defaults, then send `config.snapshot`. Secrets are kept. |

Some keys are enumerations: `locale` is `en` (default), `zh_CN` or `zh_TW`; `system.lockAfter` is `0, 30, 60, 120, 180, 300` (seconds, 0 = off); `system.timezone` is a fixed list of IANA zones; `appearance.clockFont` is `system`, `lcd`, `pixel`, `aldrich` or `bungee`; `home.panel` (the card under the clock on Home) is `calendar` (default) or `todo`. An unknown key is answered with `error{bad_args}`.

### Network (Wi-Fi)

Only one operation runs at a time; a second one answers `busy`.

| Message | Direction | What it does |
|---|---|---|
| `network.status` | riserbotd → ui | Current link: `connected`, `wired` (LAN in use, then `signal` is 100), `ssid` (or null), `signal` 0–100. |
| `network.scan` | ui → riserbotd | Rescan Wi-Fi. Answered by `network.result` and, on success, `network.list`. |
| `network.list` | riserbotd → ui | Scan result. `networks` (max 40, active first, then by signal): `ssid`, `signal`, `security` (`open`/`psk`/`unsupported`), `saved`, `active`. `scanning` is always false. Not part of the snapshot. |
| `network.connect` | ui → riserbotd | Join a network: `ssid`, optional `password` (8–63 printable ASCII or 64 hex digits). Omit the password for an open network or a saved one. The password is never logged or stored in `config.json`. |
| `network.forget` | ui → riserbotd | Delete every saved profile of `ssid`. |
| `network.result` | riserbotd → ui | End of an operation: `op` (`scan`/`connect`/`forget`), `ssid` (not for scan), `ok`, `code` (`ok`, `auth_failed`, `not_found`, `dhcp_failed`, `timeout`, `busy`, `unavailable`, `failed`). |

### System

| Message | Direction | What it does |
|---|---|---|
| `system.update` | riserbotd → ui | OS update progress, taken from SWUpdate, so updates started from the web page and from CatToolbox both show. `state`: `idle`, `updating`, `done` (installed, takes effect after a reboot), `failed` (goes back to `idle` after about 10 s). `percent` 0–100 (0 unless `updating`, 100 when `done`). |
| `ui.lock` | ui → riserbotd | The lock screen was shown (`locked: true`) or dismissed. While locked the backlight drops to 10 %; it is restored on unlock or when the UI disconnects. Not part of the snapshot. |
| `pair.code` | riserbotd → ui | Show a 6-digit pairing `code` with its `expiresMs`. Draft; pairing is not implemented yet, the token is entered by hand. |
| `pair.end` | riserbotd → ui | Hide the code. `reason`: `paired`, `expired`, `cancelled`. Draft. |

### PC (shown and controlled from the Pi)

riserbotd builds these from the desktop agent's reports. When the PC is offline, `pc.stats` is all zeros with null temperatures.

| Message | Direction | What it does |
|---|---|---|
| `pc.connection` | riserbotd → ui | `online` (agent connected and alive), `waking` (Wake-on-LAN sent, waiting). |
| `pc.info` | riserbotd → ui | Static facts, once per agent connection: `name`, `cpu`, `gpu`, `os`. The strings come from the PC and are not translated. |
| `pc.stats` | riserbotd → ui | About once a second while online: `cpu`, `gpu` (%), `ramUsedGB`, `ramTotalGB`, `diskUsedGB`, `diskTotalGB`, `down`, `up` (MB/s), `cpuTemp`, `gpuTemp` (°C or null), optional `cpuMHz`. |
| `pc.history` | riserbotd → ui | Last 60 samples of `cpu` and `gpu`, only in the snapshot. Afterwards the UI appends `pc.stats` itself. |
| `pc.levels` | riserbotd → ui | `volume`, `brightness`, `mic` (0–100), `muted`, `micMuted`. |
| `pc.macros` | riserbotd → ui | Shortcut macros defined on the Pi: `macros` (max 12) of `id` and `name`. |
| `pc.wake` | ui → riserbotd | Send Wake-on-LAN. Run by riserbotd itself. Not implemented yet. |
| `pc.shutdown`, `pc.sleep`, `pc.reboot`, `pc.logout`, `pc.lock` | ui → riserbotd | Power commands, forwarded to the PC as `power`. The UI asks the user to confirm before shutdown-type actions. |
| `pc.volume`, `pc.brightness`, `pc.mic` | ui → riserbotd | `value` 0–100. A volume or mic value above 0 also unmutes that device. |
| `pc.micMute` | ui → riserbotd | `muted`. The speaker is muted with the `mute` macro instead. |
| `pc.macro` | ui → riserbotd | Run a macro by `id` from `pc.macros`. |

### Weather

riserbotd polls Open-Meteo every 15 minutes and keeps a cache. `condition` / `code` is one of `clear`, `partly`, `cloudy`, `rain`, `storm`, `snow`, `fog`. Temperatures are °C; the UI converts when the setting is imperial.

| Message | Direction | What it does |
|---|---|---|
| `weather.current` | riserbotd → ui | `temp`, `feels`, `humidity`, `condition`, `description` (text in the current locale). |
| `weather.forecast` | riserbotd → ui | `days` (max 8, in date order): `dayMs` (local noon), `code`, `hi`, `lo`. |
| `weather.hourly` | riserbotd → ui | `hours` (max 12): `tMs`, `temp`, `code`, `rain` (% or null). Empty when the source has no hourly data. |
| `weather.sun` | riserbotd → ui | `sunriseMs`, `sunsetMs` of today; null when there is none (polar day or night). |
| `weather.air` | riserbotd → ui | `aqi` (US AQI), `pm25`, `pm10` (µg/m³ or null). Not sent when the location has no data. |
| `weather.updated` | riserbotd → ui | `updatedMs`, `stale` (true = the last refresh failed, the data is cached). |
| `weather.refresh` | ui → riserbotd | Refresh now. |

### Calendar

| Message | Direction | What it does |
|---|---|---|
| `calendar.events` | riserbotd → ui | The whole merged list, replacing the old one, sorted by `startMs`. Max 200 events: `title`, `startMs`, `endMs`, `source` (`google`/`outlook`/`caldav`), `allDay`. Reminder toasts are decided by the UI from `calendar.remind`. |

### Todo

| Message | Direction | What it does |
|---|---|---|
| `todo.list` | riserbotd → ui | The whole list of unfinished todos, replacing the old one. Max 50: `title`, `priority` (`low`/`normal`/`high`/`urgent`), `status` (`todo`/`inProgress`), optional `dueMs`. Kept in the order received, not sorted. Sent in the snapshot even when empty. Not persisted: after a riserbotd restart the list is empty until the desktop app sends it again. |

### Media (now playing and music control)

| Message | Direction | What it does |
|---|---|---|
| `media.state` | riserbotd → ui | The whole state of what the PC is playing, replacing the old one. `active:false` = nothing is playing (no other field). Otherwise: `title` (shown as-is, `-` = no title), optional `app`, `artist`, `album`, `playing` (`false` = paused), optional `durationMs` / `positionMs` (absent for live streams), optional `stale`, optional `art` (base64 JPEG, ≤ 96 px, ≤ 16 KB; absent = no cover, never the previous track's). Sent on every change and in the snapshot (only if the desktop has ever sent anything). Progress is not pushed: while `playing` the UI counts on from `positionMs`. `stale:true` = the desktop app has disconnected; the last state is kept but shown paused and not advanced. Not persisted, and track names are never written to the log. |
| `media.control` | ui → riserbotd → agent | `action`: `previous`, `playPause` or `next`. riserbotd forwards it to the desktop and does not answer; the result comes back as a new `media.state`. Dropped when no desktop is connected; an unknown `action` is answered with `error{bad_args}`. |

### Quick launch

The desktop owns the app list and the real paths. The Pi only ever sees an `id`.

| Message | Direction | What it does |
|---|---|---|
| `launcher.catalog` | agent → riserbotd → ui | The apps to show, sent on connect and whenever the list changes. `apps` (max 24): `id`, `name` (max 24), `icon`. |
| `app.launch` | ui → riserbotd → agent | Open the app with this `id`. |
| `app.launch.result` | agent → riserbotd → ui | `id`, `ok`, and on failure `error`: `unknown_id`, `not_found`, `spawn_failed`. |

### Pomodoro

The state machine runs in riserbotd; the UI sends commands and draws the state. Durations come from the config keys `pomodoro.focus` / `short` / `long` / `rounds` / `autoNext`.

| Message | Direction | What it does |
|---|---|---|
| `pomodoro.state` | riserbotd → ui | Every second while running and on every change: `state` (`idle`, `focus`, `paused`, `short_break`, `long_break`), `remaining` and `total` (seconds), `round`, `today` (focus sessions finished today). |
| `pomodoro.start`, `pomodoro.pause`, `pomodoro.resume`, `pomodoro.stop` | ui → riserbotd | Commands. One that does not fit the current state is ignored. |

### Expansion modules (planned)

Each USB module has a stable string `id` (max 32) that riserbotd assigns while the module stays plugged in. The UI never assumes a position.

| Message | Direction | What it does |
|---|---|---|
| `module.attached` | riserbotd → ui | `id`, `moduleType` (from the module's HELLO reply), `fwVer` (`x.y.z`). A repeated `id` replaces that module's data. Sent per module in the snapshot. |
| `module.detached` | riserbotd → ui | `id`. |
| `module.update` | ui → riserbotd | Start a DFU firmware update for `id`. Ignored while another update runs. |
| `module.update.progress` | riserbotd → ui | `id`, `progress` 0–100. |
| `module.update.result` | riserbotd → ui | `id`, `ok`, new `fwVer` when ok, otherwise `error`: `no_firmware`, `dfu_failed`, `detached`. |

---

## Desktop channel (CatToolbox ↔ riserbotd)

- WebSocket `ws://<host>:8000/ws/agent`. Other paths answer 404. Set `RISERBOT_AGENT_URL` to change the listen address.
- One JSON per text frame, at most 4096 bytes. Not encrypted.
- The shared secret is the `agent.token` config key (8–63 printable ASCII characters, no spaces).
- One agent at a time: a new *authenticated* connection replaces the old one. A connection that fails authentication does not affect the current one. Two PCs with the same token kick each other out in turn; that is a known limitation until pairing exists.

```mermaid
sequenceDiagram
    participant A as CatToolbox
    participant D as riserbotd
    A->>D: hello (within 5 s)
    D->>A: hello.ack
    D->>A: ui.info
    A->>D: info (once)
    A->>D: levels, launcher.catalog
    loop every second
        A->>D: status
    end
    D-->>A: power / volume / brightness / mic / micMute / keys / app.launch
```

### Timing

| What | Value |
|---|---|
| `hello` after connecting | within 5 s, otherwise the connection is dropped |
| `status` | every second; 5 s without a valid one = offline, connection dropped |
| WebSocket ping | the agent pings every 5 s and reconnects after 10 s without a pong |
| Reconnect backoff | 0.5, 1, 2, 5 s |
| After `auth_failed` or `proto_mismatch` | the agent stops retrying until the user reconnects |

Check order for `hello`: JSON and `type` → `proto` ≠ 1 gives `proto_mismatch` → wrong `client` or a missing field gives `bad_args` → wrong token gives `auth_failed`. The last three close the connection. A message other than `hello` before the handshake gets `not_ready`; a second `hello` after it is ignored. An empty `agent.token` on the Pi always gives `auth_failed`.

### Handshake and heartbeat

| Message | Direction | What it does |
|---|---|---|
| `hello` | agent → riserbotd | First message: `proto` (1), `client` (`"riserbot-desktop"`), `token`, optional `version`. |
| `hello.ack` | riserbotd → agent | Accepted. `proto`, optional `version`. |
| `status` | agent → riserbotd | Every second, and it is the heartbeat. `cpu`, `gpu` (%), `ramUsedGB`, `ramTotalGB`, `diskUsedGB` (all fixed disks summed), `diskTotalGB`, `down`, `up` (MB/s), `cpuTemp`, `gpuTemp` (integer or null when unreadable), optional `cpuMHz`. riserbotd forwards it as `pc.stats`. |
| `info` | agent → riserbotd | Once after `hello.ack`: `name`, `cpu`, `gpu`, `os`. An empty string means it could not be read. Forwarded as `pc.info`. |
| `levels` | agent → riserbotd | On connect and whenever a value changes: `volume`, `brightness`, `mic`, `muted`, `micMuted`. The agent reports `brightness` 0 when it cannot read it. Forwarded as `pc.levels`. |
| `ui.info` | riserbotd → agent | Version of the attached UI (max 32 characters, empty = no UI). Sent after `hello.ack` and whenever the UI connects or disconnects. |
| `error` | riserbotd → agent | `code`, see [error codes](#error-codes). |

### Data the PC pushes

| Message | Direction | What it does |
|---|---|---|
| `calendar.events` | agent → riserbotd | One sync is the complete list, split into frames. `seq` starts at 0 and grows by 1 per frame; `last: true` marks the end and only then does the list take effect. `sources` (linked accounts, the same in every frame), `events` (max 100 per sync): `title` (1–80), `startMs`, `endMs` (exclusive), `source`, `allDay`. A gap in `seq`, a change of `sources`, a disconnect or an invalid frame discards the whole batch (answer `bad_args`, the old list stays). No ack. |
| `todo.list` | agent → riserbotd | One sync is the complete list of unfinished todos, split into frames (`seq` from 0, `last: true` makes it take effect). At most 50 in total per batch. `title` (1–80), `priority`, `status` (`done` is rejected), optional `dueMs`. Any invalid frame, a `seq` gap or a disconnect mid-batch discards the whole batch (answer `bad_args`, the old list stays). An empty `todos` with `last: true` clears the list. No ack. |
| `media.now` | agent → riserbotd | What the PC is playing, one frame, sent on connect and whenever what the Pi shows changes (track, play/pause, cover, stop). Plain progress is not sent, and neither is seeking. `active:false` = nothing is playing. Otherwise `title` (1–100, `-` when there is none), optional `app` (≤ 40), `artist` / `album` (≤ 80), `playing`, optional `durationMs`, `positionMs` (≤ `durationMs`), `artId`. Strings must be raw UTF-8 (`\u` escapes are rejected). An invalid frame is answered with `bad_args` and the old state stays. No ack. |
| `media.art` | agent → riserbotd | The cover for `media.now.artId`: a JPEG (longest side ≤ 96 px, ≤ 16 KB) cut into frames of at most 2700 raw bytes (`data` is base64, ≤ 3600 characters). `seq` starts at 0, `last: true` makes it take effect, and `media.now` always comes first. A `seq` gap, an `artId` that does not match, a disconnect or a bad frame discards the batch (answer `bad_args`, the old cover stays). Sent once per `artId` per connection. No ack. |
| `launcher.catalog` | agent → riserbotd | The apps for quick launch, sent after `hello.ack` and whenever the list changes. `apps` (max 24): `id`, `name`, `icon`. |
| `app.launch.result` | agent → riserbotd | Result of an `app.launch`. |

### Commands to the PC

Only sent to an authenticated agent. An agent ignores any command it does not recognise.

| Message | What it does |
|---|---|
| `power` | `action`: `shutdown`, `sleep`, `reboot`, `logout`, `lock`. The UI has already asked for confirmation. |
| `volume`, `brightness`, `mic` | `value` 0–100. A volume or mic value above 0 also unmutes. |
| `micMute` | `muted`. |
| `keys` | A shortcut macro defined on the Pi, `keys` such as `ctrl+shift+m`: lower-case names joined by `+`; modifiers `ctrl shift alt win`, then one key (`a`–`z`, `0`–`9`, `f1`–`f24`, `enter`, `esc`, `tab`, `space`, `printscreen`, `volumemute`, `volumeup`, `volumedown`, `mediaplaypause`, `medianext`, `mediaprev`). |
| `app.launch` | `id` of an app from `launcher.catalog`. The agent owns the real path. |
| `media.control` | `action`: `previous`, `playPause`, `next`. Applies to the PC's current media session; the agent ignores it when nothing is playing and reports the result as `media.now`. |

### REST: `/api/config`

On the same port, for the desktop's settings page. Every request needs the header `Authorization: Bearer <agent.token>`; with no token set on the Pi the answer is always 401.

| Request | Answer |
|---|---|
| `GET /api/config` | `200 {"values":{...}}`, all settings. Secrets appear only as flags such as `agent.tokenSet`. |
| `POST /api/config` with `{"values":{...}}` | `200 {"values":{...}}` with the accepted non-secret items; the UI gets a `config.changed`. `400 {"error":"bad_args"}` for an invalid value, and for any attempt to change `agent.token`. |
| other path / other method | `404` / `405` |

---

## Changing the protocol

1. Change the schema in `riserbot-contracts` first.
2. Update the `external/contracts` submodule in the frontend and the backend.
3. Implement against the schema. Command names must match exactly (`pc.shutdown`, not `pc.power`).
4. Update this page.
