# RiserBot Docs

RiserBot is a **monitor-riser desktop assistant** built around a Raspberry Pi: it shows weather and calendar, runs a Pomodoro timer, shows your PC's status and controls it (volume, brightness, shutdown, launching apps).

<div class="cards" markdown="1">

<div class="card" markdown="1">
<p class="t" markdown="1">[I want to use RiserBot](user/index.md)</p>
Flash the image, connect Wi-Fi, set up the UI, connect your PC.
</div>

<div class="card" markdown="1">
<p class="t" markdown="1">[I want to develop or debug](dev/index.md)</p>
Architecture, source, build, debug, protocol.
</div>

<div class="card" markdown="1">
<p class="t" markdown="1">[I want to contribute](contribute/index.md)</p>
Coding style, and how to work with an AI assistant.
</div>

<div class="card" markdown="1">
<p class="t" markdown="1">[Pi compatibility](user/install-pi.md#compatibility)</p>
Models and items tested on real hardware.
</div>

</div>

## Features

| Feature | Description |
|---|---|
| Weather | Open-Meteo: current, hourly, 6-day forecast, air quality |
| PC control | Shutdown / sleep / restart, volume, microphone, brightness, hotkeys (executed by CatToolbox) |
| Calendar | CatToolbox fetches Google Calendar / Outlook / CalDAV and pushes it to the Pi; reminders before events |
| Todo | Unfinished todos from the desktop app, shown read-only on the Others page |
| Pomodoro | Focus / break cycles with adjustable times |
| PC status | CPU / GPU / RAM / disk / network |
| Quick launch | Tap on the Pi to open an app on the PC |
| Wi-Fi, language | Set on the touch screen; Traditional Chinese / Simplified Chinese / English |
| Expansion modules, PCIe power-on | Planned; currently UI mock-ups only or not implemented |

## Projects

```mermaid
flowchart LR
    subgraph PI["RiserBot (Raspberry Pi)"]
        UI["riserbot-frontend<br/>C++17 + Slint"] <-->|"Unix socket + NDJSON"| BE["riserbotd<br/>C + Mongoose"]
    end
    DESK["CatToolbox<br/>(Windows)"] <-->|"WebSocket /ws/agent"| BE
    BE --> CLOUD["Open-Meteo"]
```

| Repo | Content |
|---|---|
| [riserbot](https://github.com/the-riser-bot/riserbot) | Plan, history, dev scripts |
| [riserbot-frontend](https://github.com/the-riser-bot/riserbot-frontend) | Pi touch UI |
| [riserbot-backend](https://github.com/the-riser-bot/riserbot-backend) | `riserbotd` daemon |
| [riserbot-os](https://github.com/the-riser-bot/riserbot-os) | Buildroot OS image and OTA |
| [riserbot-contracts](https://github.com/the-riser-bot/riserbot-contracts) | Protocol JSON schemas |
| [CatToolbox](https://github.com/minexo79/CatToolbox) | Windows app that the PC features need |
