# Set up the RiserBot UI

## Gestures

| Gesture | Effect |
|---|---|
| Swipe left / right | Switch top-level pages: Home, PC, Apps, Modules, Others (wraps around) |
| Swipe down from the top edge | Open the quick panel (backlight, now-playing controls, volume, tiles). Works on Home and on full-screen views |
| Swipe up on the quick panel, or tap outside it | Close the quick panel |
| Swipe up from the bottom edge (Home) | Open the page dock (jump straight to any of the five pages; tap outside to close) |
| Back arrow | Leave a full-screen view (weather, calendar, todo, settings…) |

### Switch pages

![Swipe left and right to switch pages](../assets/gesture-pages.gif){ width="800" }

### Page dock

![Swipe up from the bottom edge to open the page dock](../assets/gesture-dock.gif){ width="800" }

### Quick panel

![Swipe down from the top edge to open the quick panel](../assets/gesture-quick.gif){ width="800" }

While the PC is playing something, the panel has a small player (title, artist, previous / play-pause / next); see [Music control](#music-control).

## Settings

Open **Others → Settings**. Each category has its own screen.

### Network

Wi-Fi scan, connect, forget.

![Settings: Network](../assets/ui-settings-network.png){ width="800" }

### Weather

Set the location in CatToolbox on your PC, see [Connect your PC](desktop.md#weather) (no API key needed).

![Settings: Weather](../assets/ui-settings-weather.png){ width="800" }

### Calendar and notifications

Minutes before an event to remind.

![Settings: Calendar and notifications](../assets/ui-settings-calendar.png){ width="800" }

### PC

`agent.token`, confirm before shutdown-type actions.

![Settings: PC](../assets/ui-settings-pc.png){ width="800" }

### Appearance

Theme and accent colour, applied immediately. **Home card** chooses what the card under the clock on Home shows: **Calendar** (next events, the default) or **Todo** (unfinished todos from the desktop app). It switches immediately and is remembered after a reboot.

![Settings: Appearance](../assets/ui-settings-appearance.png){ width="800" }

### System

Backlight, night dimming, language (English / zh-CN / zh-TW), reset.

![Settings: System](../assets/ui-settings-system.png){ width="800" }

### About

Version and device information.

![Settings: About](../assets/ui-settings-about.png){ width="800" }

### Licences

Third-party software, fonts and icons; tap a row to read the full licence text.

![Settings: Licences](../assets/ui-settings-licences.png){ width="800" }

!!! note "Stored but not yet effective"
    A few settings are stored but have no effect yet. Brightness below 30% is clamped to 30% (the panel gets darker on hardware below that).

## Music control

Whatever the PC is playing (Spotify, a browser, a media player…) shows on the Pi, and you can control it from the Pi. It needs CatToolbox connected to the Pi (see [Connect your PC](desktop.md#now-playing)).

- **PC page**: the card below the status tiles. It shows the cover, title and artist, a **previous**, **play / pause** and **next** button.
- **Lock screen**: while something is playing, the cover shows in the bottom right corner with the title and artist right-aligned beside it; the clock stays where it is. The date, reminder, next event and Pomodoro timer share one line under the clock, separated by "|". It is display only: the buttons are on the PC page. When paused the cover is dimmed.
- **Nothing playing**: the card says "Nothing is playing"; before the PC has reported anything it says "No data from the desktop app yet".
- **PC disconnected**: the last track stays on screen but shows as paused; the buttons do nothing until the PC reconnects.

PC page:

![Music control card on the PC page](../assets/ui-pc-music.png){ width="800" }

Lock screen:

![Now playing in the bottom right of the lock screen](../assets/ui-lock-music.png){ width="800" }

!!! note "Limits"
    The Pi's card has no progress bar, seek or volume. Not yet verified on Pi hardware.

## Weather

Data comes from [Open-Meteo](https://open-meteo.com/) (free, non-commercial, CC BY 4.0), refreshed every 15 minutes; when offline the cache and its update time are shown. The location is set on the PC: search for a city in the Weather tab of CatToolbox and the coordinates are sent to the Pi (see [Connect your PC](desktop.md#weather)); nothing to type on the touch screen.

## Language

**Settings → System → Language** (English, Simplified Chinese, Traditional Chinese); it takes effect immediately, no reboot. English is the default until you choose one.
