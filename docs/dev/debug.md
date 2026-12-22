# Debug

## Find which layer is wrong first

```mermaid
flowchart TD
    A["Screen is wrong"] --> B{"Does the PC mock show it too?"}
    B -->|yes| C["View / ViewModel problem<br/>use --snapshot, ui_check"]
    B -->|no| D{"Read the ipc log: what did the backend send?"}
    D -->|backend sent wrong data| E["riserbotd problem<br/>test_ipc.py / gdb"]
    D -->|protocol fine, UI wrong| F["SocketBackend parsing<br/>tst_socketbackend"]
    D -->|only on the Pi| G["Platform problem<br/>linuxkms, fonts, permissions"]
```

## On PC: UI + real riserbotd

```bash
# Terminal 1: backend (WSL / Linux)
echo '{"agent.token":"dev-token-1234"}' > /tmp/rb.json
RISERBOT_SOCK=/tmp/rb.sock RISERBOT_CONFIG=/tmp/rb.json RISERBOT_DEBUG=1 ./build/riserbotd

# Terminal 2: UI connected to it
scripts/dev.sh --backend socket=/tmp/rb.sock
```

Then in CatToolbox use host `localhost` and token `dev-token-1234`. If WSL2 is unreachable, try `127.0.0.1` or make sure `.wslconfig` does not disable `localhostForwarding`.

### Useful environment variables

| Variable | Purpose |
|---|---|
| `RISERBOT_SOCK` / `RISERBOT_CONFIG` | UI socket and config file paths |
| `RISERBOT_AGENT_URL` | Desktop listen address (default `http://0.0.0.0:8000`) |
| `RISERBOT_DEBUG=1` | Verbose log |
| `RISERBOT_LOG_DIR` | Log directory (default `/data/log`) |
| `RISERBOT_WEATHER_URL` | Point the weather API to a local test server |

## On the Pi: gdbserver + VS Code

```bash
PI_HOST=riserbot.local scripts/deploy.sh --debug    # cross-compile and start under gdbserver (port 2345)
```

Run `scripts/setup-debug.sh <Pi address>` once first (needs `gdb-multiarch` and the C/C++ extension), then press F5. A template is in `scripts/launch.json.example`.

## Logs

| Location | Content |
|---|---|
| `/data/log/riserbotd-YYYY-MM-DD.log` | Backend |
| `/data/log/ipc-YYYY-MM-DD.log` | Every line between UI and backend (`token` / `password` / `psk` / `secret` / `apikey` masked as `"***"`) |
| `/data/log/frontend-*.log` | Frontend |
| `~/.local/state/riserbot/*.log` | When started with `start-pi.sh` |
| UI: Others → Debug log | Live log (one entry per line, follows the latest) |

On riserbot-os you can also download logs from the Logs page at `http://riserbot-os.local:8080`.

## Integration test notes

- Point every test to a dedicated `127.0.0.1` port with `RISERBOT_AGENT_URL`; a bind failure must fail the test so it never hits a riserbotd you are developing.
- Change the tests first when behaviour changes: `tst_mockbackend.cpp` is the spec of the mock.
