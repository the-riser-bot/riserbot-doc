# Install and set up the Raspberry Pi

Users should use **riserbot-os**: a Buildroot system that starts the backend and touch UI at boot, with dual-partition OTA and a web console.

!!! info "Want to build from Raspberry Pi OS Lite?"
    That is the development setup; see [Developers: Install and setup](../dev/setup.md).

## 1. Flash

Get `riserbot-os-<date>-<commit>.img.xz` from [riserbot-os Releases](https://github.com/the-riser-bot/riserbot-os/releases) (or [build it yourself](../dev/os.md)), then:

**balenaEtcher** ([download](https://etcher.balena.io/#download-etcher), Windows / macOS / Linux)

1. Click **Flash from file** and select the `.img.xz` directly (no need to extract it).
2. Click **Select target** and pick your SD card (check the size so you do not wipe the wrong drive).
3. Click **Flash!** and wait for the write and verification to finish.

![balenaEtcher main window](../assets/etcher-main.png){ width="520" }

**Linux**

```bash
xzcat riserbot-os-<date>-<commit>.img.xz | sudo dd of=/dev/sdX bs=4M status=progress conv=fsync
```

## 2. Wi-Fi

On the touch screen: **Settings → Network**, pick the SSID and enter the password.

![Settings: Network](../assets/ui-settings-network.png){ width="420" }

After you pick the network, an on-screen keyboard opens for the password (8 to 63 characters; **Show** reveals what you typed).

![Wi-Fi password and on-screen keyboard](../assets/ui-wifi-keyboard.png){ width="420" }

The screenshots come from the PC mock backend (the Wi-Fi list is sample data).

## 3. Web console (port 8080)

Open `http://riserbot-os.local:8080`:

- **System Info**: version, Start / Stop / Restart for the backend and frontend

  ![Web console: System Info](../assets/webconsole-info.png){ width="720" }

- **OTA**: upload a `.swu` and reboot to update; a failed update rolls back to the old partition (CatToolbox can upload too)

  ![Web console: Firmware Update](../assets/webconsole-update.png){ width="720" }

- **Logs**: logs under `/data/log` (kept 14 days; tokens and passwords are masked)

  ![Web console: Logs](../assets/webconsole-logs.png){ width="720" }

!!! danger "Note"
    The port 8080 page has no login; use it only on a trusted home or lab network.

See the [changelog](../changelog.md) for what each update contains.

## Display setup (only if needed)

The official 7" screen is detected by `display_auto_detect`, so you **normally change nothing**. If the screen stays dark (for example when it is on **DSI0**), edit `config.txt` on the boot partition and add:

```ini
dtoverlay=vc4-kms-dsi-7inch,dsi0
```

Reboot afterwards. No change to `cmdline.txt` or touch rotation is needed.

## Compatibility

| Model | Status |
|---|---|
| Raspberry Pi 3A+ | Tested on hardware (image, OTA, weather, calendar display, Chinese fonts; user report, 2026-12-19) |
| Raspberry Pi CM4 | Tested on hardware (display and touch) |
| Others (Pi 3B / 3B+ / 4 / 5, …) | The riserbot-os image claims support, but they are **not formally verified** |

!!! note
    The list only reflects what has been tested on hardware; it is updated as more models are verified. PCIe power-on is not implemented.
