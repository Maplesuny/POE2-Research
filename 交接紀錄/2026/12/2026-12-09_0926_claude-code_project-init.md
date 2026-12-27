# Session 交接紀錄：專案初始化

| 項目 | 內容 |
|---|---|
| Session 日期時間 | 2026-12-09 09:26（Asia/Taipei） |
| AI Agent | Claude Code（Opus 5.5） |
| 適用遊戲版本 | 尚未查證（本次未進行遊戲研究） |

## 本次任務目標

建立 POE2 Research 知識庫的初始架構、跨 AI Agent 共用規則、模板與交接機制。不進行遊戲研究、不開發工具。

## 已完成事項

- 檢查 Git 狀態：`main` 分支、工作區乾淨，遠端 `origin` 為 GitHub `Maplesuny/POE2-Research`（未修改 Remote）。
- 建立完整目錄架構；空目錄以 `.gitkeep` 或具用途的 `README.md` 保留。
- 建立根目錄核心文件：`README.md`、`AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`MEMORY.md`、`PROGRESS.md`、`TODO.md`、`.gitignore`。
- 建立 `research/official/` 的 `README.md`、`VERSION.md`（全部「尚未查證」）、`CHANGELOG.md`（尚無收錄）。
- 建立 5 個模板：`official-update.md`、`community-source.md`、`research-note.md`、`experiment.md`、`session-handoff.md`。

## 重要決策

- `AGENTS.md` 為唯一共用規則來源：Codex 原生讀取；`CLAUDE.md` 以 `@AGENTS.md` 匯入；`GEMINI.md` 以 `@./AGENTS.md` 匯入，並要求不支援匯入的工具（如 Antigravity CLI）主動讀取 `AGENTS.md`。
- ChatGPT 網頁版無法存取 Repository，由使用者手動提供 `AGENTS.md` 等文件（見 `README.md`）。
- 專案長期記憶以 Repository 的 `MEMORY.md` 為準，不依賴任何工具的本機記憶。
- 本 Repository 為個人研究用途，**刻意不套用**使用者公司專案的 AI 治理範本（`.ai/`、SonarQube、內部 CA 等），避免公司資產進入私人 Repository。
- `.gitignore` 排除 `.claude/`、`.codex/`、`.gemini/` 等 Agent 本機目錄，以及密鑰、Cookie、Log、Cache、venv、node_modules、大型資料。

## 研究資料來源

- 無（本次未進行遊戲研究）。

## 新增或修改的檔案

- 修改：`README.md`
- 新增：`AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`MEMORY.md`、`PROGRESS.md`、`TODO.md`、`.gitignore`
- 新增：`research/official/{README,VERSION,CHANGELOG}.md`、`research/{community,analysis,experiments}/README.md`
- 新增：`data/README.md`、`tools/README.md`、`scripts/README.md`、`reports/README.md`、`sessions/README.md`
- 新增：`templates/*.md`（5 個）、各空目錄 `.gitkeep`
- 新增：本交接紀錄

## 尚未完成事項

- 目前 POE2 正式版本 / Hotfix 未查證。
- 各 AI 工具載入規則的實際行為未驗證（特別是 Antigravity CLI）。

## 遇到的問題

- 無。

## 下一個 Agent 的建議操作

1. 依 `TODO.md` P0：從 GGG 官方來源查證目前版本，填寫 `research/official/VERSION.md`。
2. 收錄最新 Patch Notes（使用 `templates/official-update.md`），更新 `CHANGELOG.md`。
3. 在 Codex / Gemini CLI / Antigravity CLI 開啟專案，確認是否載入 `AGENTS.md`，結果記錄於 `MEMORY.md`。
