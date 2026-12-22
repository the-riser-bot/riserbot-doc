# Quick start

Use the ready-made **riserbot-os** image, no compiling needed.

## What you need

| Item | Photo | Notes |
|---|---|---|
| Raspberry Pi and an SD card or eMMC | ![Raspberry Pi board](../assets/raspberry-pi-board.png){ width="200" } | See the [compatibility list](install-pi.md#compatibility) |
| 800×480 DSI touch screen (Waveshare, or the official 7" screen) | ![Waveshare DSI touch screen](../assets/waveshare-screen.png){ width="200" } | Connects to the Pi's DSI port |
| Windows 10/11 PC on the same network | | Only for PC features |

## Steps

1. **Get the image**: download `riserbot-os-<date>-<commit>.img.xz` from [riserbot-os Releases](https://github.com/the-riser-bot/riserbot-os/releases), or [build it yourself](../dev/os.md).
2. **Flash**: open [balenaEtcher](https://etcher.balena.io/#download-etcher) (download), choose **Flash from file**, select the `.img.xz`, select the SD card, then **Flash!**. Or on Linux:
   ```bash
   xzcat riserbot-os-*.img.xz | sudo dd of=/dev/sdX bs=4M status=progress conv=fsync
   ```
3. **Connect the screen and power on.** The backend and touch UI start automatically.
4. **Connect Wi-Fi**: on the touch screen, **Settings → Network**, scan and enter the password.
5. **Check the connection**: open `http://riserbot-os.local:8080` in a browser; the System Info page means the Pi is on your network.
6. **Set weather and language**: see [Set up the RiserBot UI](ui-setup.md).
7. **Connect your PC** (optional): [download CatToolbox](https://github.com/minexo79/CatToolbox/releases) first, then see [Connect your PC](desktop.md).

!!! note "Verification status"
    Verified models and items are listed in the [compatibility list](install-pi.md#compatibility). PCIe power-on is not implemented yet.
