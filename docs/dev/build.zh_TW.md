# 編譯

## 後端 riserbotd

Linux 或 WSL；需要 C 編譯器、CMake 3.20+、Python 3（沒有 Python 會略過兩項整合測試）。

```bash
cd riserbot-backend
cmake -S . -B build && cmake --build build && ctest --test-dir build
```

第一次 configure 會下載 mbedTLS 3.6.4（驗證 SHA256，需要網路）。HTTPS 測試另需 `openssl` 指令。

## 前端 riserbot-frontend

需要 CMake 3.21+、Ninja、Slint C++ SDK 1.18（預編譯包；沒有的話 CMake 從原始碼編 Slint，需要 Rust）。

**Linux**

```bash
export SLINT_DIR=/path/to/slint-sdk   # 選用
scripts/dev.sh                        # 建置並執行（mock 後端）
scripts/dev.sh -n                     # 只建置
scripts/dev.sh -- --lang zh_TW        # -- 後面交給 app
```

**Windows（MSVC）**

```powershell
powershell -File scripts/build.ps1 -Sdk C:/Tools/slint-sdk
.\build\windows\riserbot-frontend.exe --lang zh_TW
```

常用執行參數：`--screen`、`--section`、`--quick`、`--dialog`、`--lang en|zh_TW|zh_CN`、`--backend socket[=path]`、`--snapshot <png>`、`--settings <json>`。

### 測試

```bash
ctest --test-dir build/linux --output-on-failure   # 單元測試與無視窗 UI 檢查
scripts/shot.sh build/a.png --screen weather       # 單張截圖
scripts/check.sh                                   # 測試 + 兩種語言所有畫面截圖
```

## 在 Pi 上直接編譯

見[安裝與設定](setup.md)。

## 交叉編譯並部署

需要 `gcc-aarch64-linux-gnu`、CMake、Ninja、rsync。

```bash
# 後端：交叉編譯、複製到 Pi 的 ~/riserbot 並執行
PI_HOST=riserbot.local scripts/deploy.sh --run

# 前端：同步原始碼到 Pi、在 Pi 上建置並執行（linuxkms）
PI_HOST=riserbot.local PI_USER=pi scripts/deploy.sh --run
```

!!! note
    前端的 `deploy.sh` 尚未在實機驗證。字型與資源目前以絕對路徑嵌入，部署前要改成相對路徑或內嵌資源。
