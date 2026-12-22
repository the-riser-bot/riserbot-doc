# Troubleshooting

| Symptom | Check |
|---|---|
| Screen stays black | Check the DSI cable; for a screen on DSI0 add `dtoverlay=vc4-kms-dsi-7inch,dsi0` (see [Install](install-pi.md#display-setup-only-if-needed)) |
| Touch not working or wrong direction | The official screen needs no `cmdline.txt` change or touch rotation; in the dev setup make sure the user is in the `input`, `video`, `render` groups |
| `riserbot-os.local` not found | The network must support mDNS; use the IP from your router instead. Windows may need Bonjour |
| UI keeps saying "backend offline" | `riserbotd` is not running: restart the backend from the 8080 console, or read `riserbotd-*.log` |
| Chinese shows as boxes | Raspberry Pi OS Lite needs `fonts-noto-cjk`; riserbot-os ships wqy-microhei |
| CatToolbox cannot connect | Same token on both sides, 8–63 characters, port 8000 not blocked; look for `auth_failed` in the `riserbotd` log |
| Weather not updating | Check that a location is set in the Weather tab of CatToolbox and that the Pi is online; offline it only shows the cache |

## Getting logs

- riserbot-os: the **Logs** page at `http://riserbot-os.local:8080`, or `/data/log/`
- Dev setup: `~/.local/state/riserbot/*.log`
- In the UI: **Others → Debug log**

When reporting a problem, attach logs (tokens and passwords are masked automatically) and the version (**Settings → About**).
