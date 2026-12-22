# Build

## Backend riserbotd

Linux or WSL; needs a C compiler, CMake 3.20+, Python 3 (without Python two integration tests are skipped).

```bash
cd riserbot-backend
cmake -S . -B build && cmake --build build && ctest --test-dir build
```

The first configure downloads mbedTLS 3.6.4 (SHA256 verified, network required). The HTTPS tests also need the `openssl` command.

## Frontend riserbot-frontend

Needs CMake 3.21+, Ninja and the Slint C++ SDK 1.18 (prebuilt; without it CMake builds Slint from source, which needs Rust).

**Linux**

```bash
export SLINT_DIR=/path/to/slint-sdk   # optional
scripts/dev.sh                        # build and run (mock backend)
scripts/dev.sh -n                     # build only
scripts/dev.sh -- --lang zh_TW        # arguments after -- go to the app
```

**Windows (MSVC)**

```powershell
powershell -File scripts/build.ps1 -Sdk C:/Tools/slint-sdk
.\build\windows\riserbot-frontend.exe --lang zh_TW
```

Common run options: `--screen`, `--section`, `--quick`, `--dialog`, `--lang en|zh_TW|zh_CN`, `--backend socket[=path]`, `--snapshot <png>`, `--settings <json>`.

### Tests

```bash
ctest --test-dir build/linux --output-on-failure   # unit tests and headless UI checks
scripts/shot.sh build/a.png --screen weather       # one screenshot
scripts/check.sh                                   # tests + screenshots of every screen in both languages
```

## Build on the Pi

See [Install and setup](setup.md).

## Cross-compile and deploy

Needs `gcc-aarch64-linux-gnu`, CMake, Ninja, rsync.

```bash
# Backend: cross-compile, copy to ~/riserbot on the Pi and run
PI_HOST=riserbot.local scripts/deploy.sh --run

# Frontend: sync sources to the Pi, build there and run (linuxkms)
PI_HOST=riserbot.local PI_USER=pi scripts/deploy.sh --run
```

!!! note
    The frontend `deploy.sh` is not verified on hardware yet. Fonts and assets are currently embedded with absolute paths; switch to relative paths or embedded resources before deploying.
