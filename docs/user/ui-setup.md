# Set up the RiserBot UI

## Gestures

| Gesture | Effect |
|---|---|
| Swipe left / right | Switch top-level pages: Home, PC, Apps, Modules, Others (wraps around) |
| Swipe down from the top edge | Open the quick panel (backlight, volume, tiles). Works on Home and on full-screen views |
| Swipe up on the quick panel, or tap outside it | Close the quick panel |
| Swipe up from the bottom edge (Home) | Open the page dock (jump straight to any of the five pages; tap outside to close) |
| Back arrow | Leave a full-screen view (weather, calendar, todo, settings…) |

The animations below are composed from real screenshots of the UI (PC mock backend) with a finger marker added, not screen recordings of a Pi.

### Switch pages

![Swipe left and right to switch pages](../assets/gesture-pages.gif){ width="420" }

### Page dock

![Swipe up from the bottom edge to open the page dock](../assets/gesture-dock.gif){ width="420" }

### Quick panel

![Swipe down from the top edge to open the quick panel](../assets/gesture-quick.gif){ width="420" }

## Settings

Open **Others → Settings**. Each category has its own screen. Screenshots come from the PC mock backend (sample data such as the Wi-Fi list and version), not from real hardware.

### Network

Wi-Fi scan, connect, forget.

![Settings: Network](../assets/ui-settings-network.png){ width="420" }

### Weather

Set the location in CatToolbox on your PC, see [Connect your PC](desktop.md#weather) (no API key needed).

![Settings: Weather](../assets/ui-settings-weather.png){ width="420" }

### Calendar and notifications

Minutes before an event to remind.

![Settings: Calendar and notifications](../assets/ui-settings-calendar.png){ width="420" }

### PC

`agent.token`, confirm before shutdown-type actions.

![Settings: PC](../assets/ui-settings-pc.png){ width="420" }

### Appearance

Theme and accent colour, applied immediately.

![Settings: Appearance](../assets/ui-settings-appearance.png){ width="420" }

### System

Backlight, night dimming, language (zh-TW / zh-CN / English), reset.

![Settings: System](../assets/ui-settings-system.png){ width="420" }

### About

Version and device information.

![Settings: About](../assets/ui-settings-about.png){ width="420" }

### Licences

Third-party software, fonts and icons; tap a row to read the full licence text.

![Settings: Licences](../assets/ui-settings-licences.png){ width="420" }

!!! note "Stored but not yet effective"
    A few settings are stored but have no effect yet. Brightness below 30% is clamped to 30% (the panel gets darker on hardware below that).

## Music control

Whatever the PC is playing (Spotify, a browser, a media player…) shows on the Pi, and you can control it from the Pi. It needs CatToolbox connected to the Pi (see [Connect your PC](desktop.md#now-playing)).

- **PC page**: the card below the status dial. It shows the cover, title and artist, a **previous**, **play / pause** and **next** button, and a progress bar with the elapsed and total time (live streams have no bar).
- **Lock screen**: while something is playing, the clock moves to the left, the cover sits in the middle and the title and artist on the right. It is display only: the buttons are on the PC page. When paused the cover is dimmed.
- **Nothing playing**: the card says "Nothing is playing"; before the PC has reported anything it says "No data from the desktop app yet".
- **PC disconnected**: the last track stays on screen but shows as paused and the bar stops; the buttons do nothing until the PC reconnects.

The PC's name, CPU, GPU, memory and system, which used to be on the PC page, are now under **Settings → PC info**.

!!! note "Limits"
    Dragging the progress bar on the PC (seek) is not sent, so the Pi's bar can be a little off until the next track change or pause. There is no seek or volume on the Pi's card. Not yet verified on Pi hardware.

## Weather

Data comes from [Open-Meteo](https://open-meteo.com/) (free, non-commercial, CC BY 4.0), refreshed every 15 minutes; when offline the cache and its update time are shown. The location is set on the PC: search for a city in the Weather tab of CatToolbox and the coordinates are sent to the Pi (see [Connect your PC](desktop.md#weather)); nothing to type on the touch screen.

## Language

**Settings → System → Language**; it takes effect immediately, no reboot.
