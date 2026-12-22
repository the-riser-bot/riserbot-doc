# Connect your PC (CatToolbox)

To see PC status, control the PC, launch apps and view the calendar on RiserBot, install **CatToolbox** on the PC first (Windows 10/11). Download and install it, then follow the steps below to connect to the Pi.

**[Download CatToolbox](https://github.com/minexo79/CatToolbox/releases)**

```mermaid
sequenceDiagram
    participant C as CatToolbox (PC)
    participant P as riserbotd (Pi)
    C->>P: WebSocket /ws/agent + token
    P-->>C: hello.ack
    loop every second
        C->>P: status (CPU/GPU/RAM/disk/network)
    end
```

## Setup

There is no pairing code yet; **enter the same token on both sides** and it connects.

### 1. Set the token on the Pi

On the touch screen: **Settings → PC**, set `agent.token`. 8–63 printable ASCII characters, no spaces.

### 2. Open CatToolbox settings

Click **Settings** (the gear icon) in the left sidebar.

![Settings in the CatToolbox sidebar](../assets/cattoolbox-settings-icon.png){ width="120" }

### 3. Enter the RiserBot connection details

In the **RiserBot** section of the settings page:

![RiserBot settings in CatToolbox](../assets/cattoolbox-settings.png)

| Field | What to enter |
|---|---|
| Connect to the Pi | Turn it on. It is off by default; only when on can the Pi shut the PC down, press keys and open programs |
| Host | `riserbot-os.local` (the default `riserbot.local` is for a Raspberry Pi OS dev setup); use the Pi's IP if the name does not resolve |
| Port | `8000` |
| Update service port | `8080`, used by the Firmware update tab; usually leave it |
| Token | The same as `agent.token` on the Pi: 8–63 printable characters, no spaces |

Notes on this section:

- The Host box shows `riserbot.local` until you change it. Type `riserbot-os.local` for the RiserBot OS image.
- The connection is not encrypted. The Pi accepts one desktop at a time, so the old Qt app running at the same time kicks this one off.
- The settings page also has unrelated sections further down (for example Post alerts: data); you can leave them alone.

### 4. Check the connection

Go to the **RiserBot** page in CatToolbox and look at Connection on the **Status** tab:

![RiserBot status page in CatToolbox](../assets/cattoolbox-status.png)

The screenshot shows the state before connecting: Connection is Off and every value is —. **Open settings** on this page jumps back to the settings page above.

- Once connected, Connection is no longer Off, and Versions and This PC fill in.
- The PC page on the Pi updates every second.
- If you close CatToolbox, the Pi shows the PC as off within 5 seconds.

The page also has four more tabs: Quick launch, Calendar, Weather and Firmware update; see the next section.

!!! warning "Note"
    - An empty token never connects.
    - One token works for one PC; two PCs sharing it kick each other off.
    - The link is plain WebSocket on your LAN; do not expose it to the internet.
    - Turning on Connect to the Pi lets the Pi control this PC; only do it on a network you trust.

## Other tabs

All of these are on the **RiserBot** page in CatToolbox.

### Quick launch

Decides which buttons appear on the Pi's quick-launch page. The Pi's buttons only send an id; the real paths stay on this PC. Up to 24 entries.

![Quick launch tab](../assets/cattoolbox-quicklaunch.png)

1. Click **New** at the top right to add an entry (**Import old list** imports an older list).
2. Fill in the form below:

    | Field | Meaning |
    |---|---|
    | Name | Display name, up to 24 characters |
    | Id | Lower-case letters, digits, `-` and `_` |
    | Icon | Button icon, `apps` by default |
    | Path, shortcut or address | A program path, shortcut or address such as `steam://...` |
    | Arguments | Launch arguments (optional) |

3. **Save** stores it, **Test** tries to open it on this PC, **Delete** removes it; the arrows change the order.

### Calendar

Lets CatToolbox read your calendars and push them to the Pi. Both are read-only.

![Calendar tab](../assets/cattoolbox-calendar.png)

- **Google**: syncs the calendars you have ticked in Google Calendar. Enter the Client ID and Client Secret, then click **Connect**. The Client Secret is stored encrypted on this PC and never sent to the Pi.
- **Outlook**: syncs the account's default calendar. Enter the Application (client) ID, then click **Connect**.

Both show Not connected until you connect. Scroll down for a CalDAV section.

### Weather

Set the Pi's weather location from the PC instead of typing coordinates on the touch screen.

![Weather tab](../assets/cattoolbox-weather.png)

| Item | Meaning |
|---|---|
| Find a city | Searches with Open-Meteo; after you pick a result, the city name and its coordinates are sent to the Pi together |
| City | Display only; the weather is looked up by the coordinates |
| Coordinates | Expand to enter them by hand |
| Temperature unit | Defaults to °C |
| Update every (minutes) | Defaults to 15 |

If the page says "The token is wrong, or no token is set on the Pi.", it is not connected to the Pi yet: check that Connect to the Pi is on and both tokens match, then click **Reload**.

### Firmware update

Installs a `.swu` update through the Pi's swupdate web server (port 8080 by default), the same as uploading on `http://riserbot-os.local:8080`.

![Firmware update tab](../assets/cattoolbox-firmware.png)

1. **Choose file…** and pick the `.swu`.
2. **Start update** begins the upload; **Cancel upload** stops it.
3. **Upload** shows progress; expand **Reported by the device** to see what the device reports.

!!! danger "Note"
    This channel is neither encrypted nor authenticated: use it only on a network you trust, and do not switch the device off while it installs.

## Now playing

Once connected, CatToolbox sends what the PC is playing (any Windows media session: Spotify, a browser, a media player…) to the Pi: title, artist, album, play state, progress and a small cover. The Pi shows it on the PC page and the lock screen, and its **previous / play / pause / next** buttons press the same keys on the PC's current media session. See [Music control](ui-setup.md#music-control).

- Nothing to set up on the PC beyond the connection; it is sent again every time it reconnects.
- The Pi can only press previous / play-pause / next; it cannot seek or change the volume of a track.
- Track information is kept in the Pi's memory only and is never written to its log.

## Not supported yet

- **PCIe power-on** (waking the PC from the Pi): planned, needs a custom adapter card; the UI has no power-on button.
- Brightness on a laptop's built-in display (brightness uses DDC/CI, external monitors only).
