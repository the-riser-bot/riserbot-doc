# 程式碼風格

本頁是 RiserBot 的程式碼風格，規則以本頁為準（各 repo 的 `AGENTS.md` 會連到這裡）。英文版與簡體中文版內容相同。

基於 [Google C++ Style Guide](https://github.com/SLMT/google-cpp-style-guide-zh-tw) 簡化。該繁中翻譯尚未涵蓋註解與格式章節，所以那兩部分是本專案自己的規則。適用 C 後端與 C++（Slint）程式；`.slint` 照既有檔案。

## 檔案配置

- C：`name.h` + `name.c`；C++：`Name.h` + `Name.cpp`。一個模組（C）或一個類別（C++）一組；`.cpp` 第一個 include 自己的 `.h`。
- 檔名：C 用 `snake_case`；C++ 用 `PascalCase`＝類別名（與 `riserbot-frontend` 現有 `src/` 一致）。
- `.h` 只放別人需要的：型別、宣告、每個公開函式的註解。其餘都 `static` 在 `.c`／`.cpp`。`.h` 不放函式本體或變數定義（簡單 inline／template 除外）。
- 每個 `.h` 有守衛 `RISERBOT_<DIR>_<FILE>_H_`，例如 `RISERBOT_BACKEND_CONFIG_H_`，以 `#endif  // RISERBOT_BACKEND_CONFIG_H_` 結尾（取代 `#pragma once`）。
- include 順序，組間空一行、組內字母序：自己的 `.h` → C 系統（`<stdio.h>`）→ C++ 標準庫（`<string>`）→ 第三方（`"mongoose.h"`、`<slint.h>`）→ 專案 `.h`。路徑不使用 `..`。
- 能 include 標頭就不要 forward-declare。
- `riserbot-frontend` 中仍用 `#pragma once` 等舊習慣的既有檔案，在下次修改時轉換，不做大量一次性改動。

## 命名

| 項目 | C | C++ |
|---|---|---|
| 函式 | `module_verb_noun()`，前綴＝模組（`config_set`、`pm_tick`） | `camelCase()` |
| 型別 | `snake_case`（`pm_state`、`pomodoro`） | `PascalCase` |
| 變數 | `snake_case` | `camelCase`；成員 `m_name` |
| 全域／檔案 static | `g_name` | 盡量避免；必要時 `g_name` |
| 常數、enum 值、巨集 | `UPPER_CASE`（enum 值加模組前綴：`PM_IDLE`） | 常數 `kPascalCase`、enum 值 `PascalCase` |

## 格式

- 4 空格、不用 tab；一行最多 120 欄（長字串字面值可超過）；大括號同一行（`if (x) {`）；單一敘述的 `if` 只有在整行放得下時才可省略大括號。
- 指標 `*` 靠名稱：`char *p`。

## 註解

用**繁體中文**寫，識別字維持英文。

- 每個 `.c`／`.cpp` 開頭有**檔頭**：一兩句說明檔案做什麼，接著是主要流程的**流程圖**（ASCII，方框與箭頭，約 25 行內），讓非工程師也看得懂。`.h` 的檔頭說明呼叫者能用這個模組做什麼。
- `.h` 中每個函式都要註解：做什麼、何時回傳 false／0、誰擁有記憶體。`static` 函式一行即可，原因不明顯時才多寫。
- 註解寫「為什麼」（規則、陷阱），不寫程式已經說明的「做什麼」。待辦用 `TODO(name): ...`。
- 行為改變時，同一個變更內更新檔頭流程圖。
