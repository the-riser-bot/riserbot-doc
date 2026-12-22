# Install and setup (development)

Two development setups, which can be mixed:

| | PC (Linux / WSL / Windows) | Develop on the Pi |
|---|---|---|
| System | Any; the backend needs Linux / WSL | **Raspberry Pi OS Lite 64-bit (trixie)** |
| Frontend | Mock backend, no Pi needed | linuxkms full screen, real touch |
| Use | Daily development, screenshots, unit tests | Hardware verification, performance |

## Raspberry Pi OS Lite + setup-dev.sh

1. Flash **Raspberry Pi OS Lite 64-bit (trixie)** with Raspberry Pi Imager; set the user, hostname (convention: `riserbot`), Wi-Fi, enable ssh and add your public key.
2. Run **directly on the Pi** (not over ssh, not as root):
   ```bash
   sudo apt-get install -y git
   git clone https://github.com/the-riser-bot/riserbot.git
   cd riserbot
   ./scripts/setup-dev.sh
   ```
3. Log out and in again (or reboot) so the group changes take effect.
4. Only if the screen stays dark, edit `config.txt`; see [Display setup](../user/install-pi.md#display-setup-only-if-needed). The script never touches boot settings.
5. Start and stop:
   ```bash
   ./scripts/start-pi.sh    # riserbotd first, then riserbot-frontend (background)
   ./scripts/stop-pi.sh
   ```

### What setup-dev.sh does

```mermaid
flowchart TD
    A["1. Check the environment<br/>Debian family, not root, sudo"] --> B["2. apt install<br/>toolchain and libraries"]
    B --> C["3. Download Slint C++ SDK 1.18"]
    C --> D["4. Create riserbot group<br/>/etc/riserbot, /run/riserbot"]
    D --> E["5. Clone frontend and backend (with submodules)"]
    E --> F["6. Build riserbotd"]
    F --> G["7. Build riserbot-frontend"]
```

Safe to re-run; finished steps are skipped.

| Option | Meaning |
|---|---|
| `--skip-build` | Do not build frontend and backend |
| `--skip-sdk` | Do not download the SDK (CMake then builds Slint from source, needs Rust) |
| `--sdk-arch host\|x86_64\|arm64\|all` | Which SDK to download; use `all` on an x64 PC that cross-compiles for the Pi |
| `--slint-version X.Y.Z` | Slint version (default 1.18.1) |

| Environment variable (optional) | Default |
|---|---|
| `RISERBOT_WORKSPACE` | Frontend and backend are cloned next to `riserbot` |
| `RISERBOT_SDK_DIR` | `~/.local/share/riserbot/slint-sdk` |
| `RISERBOT_SLINT_VERSION` | `1.18.1` |
| `RISERBOT_FRONTEND_DIR` / `RISERBOT_BACKEND_DIR` | Custom repo locations |

Logs and pid files are in `~/.local/state/riserbot`.

!!! tip "setup-dev.sh also runs on a Debian / Ubuntu x64 PC"
    It warns "not aarch64": Pi-only features (linuxkms, backlight) will not work, but you can build and test.

## PC-only development

No Pi needed: follow [Build](build.md) for the frontend (mock backend) and the backend (Linux / WSL). Later deploy to the Pi with `deploy.sh` ([Build](build.md#cross-compile-and-deploy), [Debug](debug.md)).

## Between the Pi and your PC

- ssh key login makes `deploy.sh` (rsync) and gdbserver convenient
- Hostnames resolve through mDNS (`avahi-daemon`): `<hostname>.local`
- The desktop app (CatToolbox) connects to port `8000` on the Pi; see [Connect your PC](../user/desktop.md) for the token
