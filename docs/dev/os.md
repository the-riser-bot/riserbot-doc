# OS image (riserbot-os)

A Buildroot system. See the [compatibility list](../user/install-pi.md#compatibility) for supported models. No systemd: it uses SysV init (`S95riserbotd`, `S96riserbot-frontend`); **automatic restart after a crash is not implemented**.

## Build

x86_64 Ubuntu / Debian / WSL2:

```bash
sudo apt-get install -y git build-essential bc bison flex libssl-dev cpio unzip rsync wget file xz-utils
./download.sh
./build.sh
```

Output in `out/artifacts/`:

| File | Purpose |
|---|---|
| `riserbot-os-<date>-<commit>.img.xz` | SD card image |
| `riserbot-os-<date>-<commit>.swu` | OTA update file |

## OTA

SWUpdate with dual partitions. Upload a `.swu` at `http://riserbot-os.local:8080` and reboot, or upload from CatToolbox's OTA flow. A failed update rolls back to the old partition.

## Login

- Account: `root` / `riserbot99` (ssh or serial)
- Hostname: `riserbot-os.local`
- Once connected, set Wi-Fi with `nmcli device wifi connect "<SSID>" password "<PASSWORD>"`

!!! danger "Note"
    `root/riserbot99` and the port 8080 page have no extra login protection; use them only on a trusted home or lab network.

## Related files

- Custom packages and board config are under `external/` (`rpi_universal_defconfig`)
- Release notes are in `release-notes/` (bilingual, template `TEMPLATE.md`); see the [changelog](../changelog.md)
- Logs live on the `/data` partition, kept for 14 days
