# Session 交接紀錄：官方更新收集（因公司網路受阻而暫停）

| 項目 | 內容 |
|---|---|
| Session 日期時間 | 2026-12-09 09:45（Asia/Taipei） |
| AI Agent | Claude Code（Opus 5.5） |
| 裝置 | 公司電腦 |
| 適用遊戲版本 | 尚未查證 |

## 本次任務目標

1. 從 2024 年起收集**所有** POE2 官方更新公告，每版一份文件，檔名以版號開頭。
2. 記錄使用者的裝置分工與本專案專屬規則。

## 已完成事項

- 新增本專案規則（`AGENTS.md` §0、§1「網路存取」、`CLAUDE.md`）：
  - 使用者在本專案的指示最優先，只對本專案有效，不得套用到全域。
  - 網頁讀不到就立刻停止並回報，不換網站繞過。
  - 裝置分工：公司電腦（Claude Code CLI / Antigravity CLI）、筆電（上網研究）、家用（Codex 桌面版）。
- 官方文件檔名規則改為版號開頭（`research/official/README.md`）。
- 更新 `MEMORY.md`、`TODO.md`、`PROGRESS.md`。

## 重要研究結論

- 無已確認結論。以下皆為**搜尋結果摘要，尚未開啟官方頁面核對**，不得寫入 `VERSION.md`：
  - 【社群】1.0.0 Patch Notes 據第三方報導已發布，正式上線為美東 12/11 14:00（台北約 12/12 03:00），此前屬「預告」。
  - 【官方 URL，內容未讀】0.4.0「The Last of the Druids」主公告：https://www.pathofexile.com/forum/view-thread/3883495
  - 【官方 URL，內容未讀】0.4.0l Patch Notes：https://www.pathofexile.com/forum/view-thread/3933290
  - 使用者記得的「5.0、5.5」應是記錯；EA 版號為 0.x，有待官方確認。

## 研究資料來源

- 網頁搜尋結果（未開啟官方頁面）：上列兩個官方論壇 URL；第三方：exilesbase.com、gamefragger.com。

## 遇到的問題

- poe2wiki.net 在公司網路回傳防機器人頁面（Anubis，Access Denied），依使用者規則立即停止，沒有再嘗試官方論壇或其他網站。

## 尚未完成事項

- 官方更新文件一份都還沒寫；`VERSION.md`、`CHANGELOG.md` 仍為「尚未查證」。

## 下一個 Agent 的建議操作（筆電）

1. `git pull --ff-only`，閱讀 `AGENTS.md`、`MEMORY.md`、`PROGRESS.md`、`TODO.md`。
2. 從 pathofexile.com 官方論壇的 POE2 Patch Notes 版區，建立 2024 年起的完整版本清單（版號、標題、官方發布日期、URL），先寫入 `research/official/CHANGELOG.md`。
3. 依 `templates/official-update.md` 先寫主版本與小版本（0.1.0、0.1.1、0.2.0、0.3.0、0.4.0、1.0.0 等），再分批補 hotfix。
4. 依官方來源填寫 `research/official/VERSION.md`；1.0.0 在正式上線前只能填在「預告版本」欄。
