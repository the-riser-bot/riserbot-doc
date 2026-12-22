# 前端開發（Slint）

列出常見的前端改動要動哪些檔案。先照[編譯](build.md)在 PC 上用 mock 後端跑起來，再動手。

列出常見的前端改動要動哪些檔案。先照[編譯](build.md)在 PC 上用 mock 後端跑起來，再動手。


## 新增或修改 UI

1. **外觀**：只改 `.slint`，顏色、間距用 `Theme` token（Material 3），不要寫死。
2. **圖示**：`Icons.xxx` 配 `Icon` 元件。
3. **新元件**：放 `src/view/components/`，先看有沒有可重用的（`Card`、`SettingItem`、`RbButton`…）。
4. **新頁面**：`src/view/pages/`；滑動頁在 `app.slint` 加並調整 `page-count`；全螢幕頁在 `nav.slint` 的 `Screen` 加項目。
5. **新字串**：都用 `@tr("...")`（C++ 用 `rb::tr`），再跑翻譯產生器。

## 新增一項功能

1. **協定**：先改 `riserbot-contracts` schema。
2. **Model**：`src/model/Backend.h` 加快照與 listener。
3. **Mock**：`MockBackend` 實作，PC 上不用 Pi 就能看。
4. **`viewmodels.slint`**：加 `export global XxxVM`。
5. **ViewModel**：新增 `XxxViewModel.{h,cpp}`（檔頭要有流程圖），加入 `CMakeLists.txt`、`main.cpp`、`test/ui_check.cpp`。
6. **View**：寫 `.slint` 並綁定。
7. **測試**：狀態機加 `tst_mockbackend.cpp`，操作加 `ui_check.cpp`。

## 翻譯

```bash
node scripts/gen-i18n.js    # 在 riserbot-frontend 根目錄
```

掃描 `@tr()` 與 `rb::tr()`，對照 `i18n/riserbot_zh_TW.ts` 產生 `.po` 與 `.inc`；沒翻譯的會列出 `MISSING`。簡體在 `i18n/zh_CN.json`。

## Slint 注意事項

- 由 C++ 建立的 struct 要用 `Xxx r{};` 初始化，否則 bool／float 是垃圾值。
- Layout 內的子元素不要寫互相依賴的 `x`、`y`、`height: parent.height`，會造成 binding loop。
- 要同時有點擊與滑動：把子元素放在 `SwipeGestureHandler` **裡面**。
- Slint 字串沒有 substring；要編輯的文字放 ViewModel。
- 顏色與圖示由 `scripts/gen-theme.js` 從 `external/ui-common` 產生，不要手改 `generated/`。
