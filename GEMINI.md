# GEMINI.md — Gemini CLI / Antigravity CLI 入口

@./AGENTS.md

## 必讀說明

- 本專案的共用規則**全部**定義在 `AGENTS.md`，本檔不重複維護。
- Gemini CLI 支援 `@檔案路徑` 匯入語法，上一行會自動載入 `AGENTS.md`。
- **若你的工具未自動載入 `AGENTS.md`**（例如 Antigravity CLI 或其他不支援 `@` 匯入的環境），請在開始任何工作前**主動讀取** Repository 根目錄的 `AGENTS.md`，並依其「Session 交接流程」執行。不可假設規則已自動載入。

## Gemini 特有補充

- 長期記憶以 Repository 內的 `MEMORY.md` 為準，不使用工具本機的 memory 功能保存專案知識。
- `.gemini/` 本機設定與 Session 資料不納入版本控制（見 `.gitignore`）。
