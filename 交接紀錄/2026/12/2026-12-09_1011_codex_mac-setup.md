# Session 交接紀錄 — Mac 工作區與官方版本基準

| 項目 | 內容 |
|---|---|
| Session 日期時間 | 2026-12-09 10:11（Asia/Taipei） |
| AI Agent | Codex 桌面版 |
| 裝置 | 個人 MacBook（Apple Silicon） |
| 適用遊戲版本 | `0.5.5h`（Early Access）。`1.0.0` 為預告 |

## 本次任務目標

- 接續 GitHub 上已建立的知識庫，整理 MacBook 主要工作環境、官方版本基準，以及 PoB 驗證的先後順序。

## 已完成事項

- 在原工作區檢出 GitHub 的 `main`（`ececa9c`），設定原先空缺的 `origin`，確認本機 `main` 追蹤 `origin/main`，並用預設 Git 設定驗證遠端可讀。
- 逐位元確認 [ChatGPT 規劃交接](../../chatgpt-initial-planning.md) 與附件一致，更新共用規則、研究進度和待辦。
- 依 GGG 原始來源建立首批官方紀錄及版本索引，檢視現有研究與工具目錄。當時只有目錄說明與佔位檔，沒有研究條目需要標記 `needs-review`。
- 調整官方更新模板，改版影響只連結分析文件與待辦。

## 重要研究結論

- 【官方】`0.5.5h` 是已上線的 Early Access 修正版本。後續同版 Restart 處理聯盟結束與進度遷移。`1.0.0` 應等官方確認上線再更新現行索引。 [官方版本索引](../../../research/official/VERSION.md)
- Mac PoB 可行性已查核發行檔與引擎來源，合成樣本已通過離線解碼。實際分享碼、Headless 計算對照及 MCP 仍待驗證。 [可行性調查](../../../reports/2026-12-09_pob-mac-feasibility.md)

## 研究資料來源

- GGG Patch Notes、Hotfix、Restart 與改版公告的原始 URL。 [官方更新歷史索引](../../../research/official/CHANGELOG.md)
- PoB 上游發行紀錄、原始碼與各 Mac 方案的發行來源。 [可行性調查的來源](../../../reports/2026-12-09_pob-mac-feasibility.md)

## 新增或修改的檔案

- `AGENTS.md`、`MEMORY.md`、`PROGRESS.md`、`TODO.md`、`templates/official-update.md`。
- `research/official/` 首批官方文件與索引、Mac PoB 可行性調查及本交接紀錄。研究修改保留在工作區，尚未提交。

## 尚未完成事項

- 回補 2024 年起其餘官方更新，以及家用 Windows 上的舊研究。
- 確認 `1.0.0` 正式上線、補入完整 Patch Notes、執行實際改版影響分析。
- 在 Mac 以可固定版本的 PoB 和可分享的 Build 驗證，再對照 Headless 計算並測試 MCP。

## 遇到的問題

- GGG 舊論壇可讀，且提供 `1.0.0` Patch Notes 搬遷連結。新社群站需要 JavaScript，此次未取得全文。
- 讀取公開 PoB 分享碼返回 `403 Forbidden`，已停止該網路測試。 [公開範例下載端點](https://pobb.in/OMzcWYx0-dMN/raw)
- 本機未找到既有 PoB App，Mac 候選方案與引擎尚未在本機執行驗證。

## 下一個 Agent 的建議操作

1. 依 [待辦](../../../TODO.md) P0 回補官方歷史，待 GGG 確認 `1.0.0` 上線再更新現行版本。
2. 取得可分享的 Build 與其 PoB 版本，依可行性報告驗證。
