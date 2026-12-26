# PROGRESS.md — 目前研究狀態

| 項目 | 內容 |
|---|---|
| 最新更新日期 | 2026-12-27 02:32（Asia/Taipei） |
| 最近一次使用的 AI Agent | Codex（Windows 桌面版） |
| 目前遊戲版本 | `1.0.1`（官方角色回應已確認）。見 [版本索引](research/official/VERSION.md) |

## 目前正在進行的研究

- 2026-12-27 已核對 [1.0.1 五次熱修](research/analysis/mechanics/1.0.1_hotfixes-1-5.md)，待實測連鎖箭與指揮官。

- 收集 2024 年起的官方更新。MacBook 已接續 GGG 官方來源，首批資料見 [官方更新歷史索引](research/official/CHANGELOG.md)。已收錄截圖所列各主要版本的官方來源摘要，其他小版、Hotfix 與公告仍待分批回補。

- GGG 舊版 Patch Notes 版區已完成 50 頁盤點，定位 278 篇官方原文，其中 21 篇已寫成摘要，257 篇仍待摘要。另有開服 FAQ 和 1.0.0 新論壇正文。見 [來源索引](research/official/SOURCE-INDEX.md)。

## 最近完成的事項

- 2026-12-24：收錄 [1.0.1 更新](research/official/patch-notes/1.0.1_2026-12-24_patch-notes.md) 及 [前後對照](research/analysis/mechanics/1.0.1_2026-12-24_patch-comparison.md)，瘟疫之捷散播增加、十字弓耗魔降低。

- 2026-12-21：完成 Nicksunny 首份即時角色快照（Lv67），記錄裝備、武器 DPS、技能、天賦與 PoB 計算差異。見 [每日角色快照](research/experiments/character-snapshots/Nicksunny/README.md)。
- 2026-12-09：擴寫 [1.0.0 官方摘要](research/official/patch-notes/1.0.0_2026-12-08_full-release.md)，連結技能、職業、裝備及終局四份前後對照。回補 0.1.0e、0.1.1、0.2.0／0.2.1、0.3.0／0.3.1、0.4.0 及 0.5.0–0.5.5 的代表性差異。見 [版本比較入口](research/official/CHANGELOG.md#前後對照入口)。
- 2026-12-09：專案初始化——建立目錄架構、共用規則（`AGENTS.md`）、各 Agent 入口檔、模板、`.gitignore`。交接紀錄：[sessions/2026/12/2026-12-09_0926_claude-code_project-init.md](sessions/2026/12/2026-12-09_0926_claude-code_project-init.md)
- 2026-12-09：Mac 工作區已接上 `origin/main`，核對並保留 [ChatGPT 規劃交接原文](sessions/chatgpt-initial-planning.md)，更新主要裝置與 Agent 分工。
- 2026-12-09：完成 [Mac PoB 可行性調查](reports/2026-12-09_pob-mac-feasibility.md)，並用合成樣本驗證在 Mac 上可離線還原與讀取分享碼格式的 XML。

## 正在開發的工具

- 無。

## 尚未解決的問題

- `1.0.1` 的完整技能實測、PoB 更新及官方公告精確部署時間仍待確認。
- MacBook 尚待實測 PoB、實際匯出的分享碼與 Headless 計算。家用 Windows 端的既有研究尚未遷移。

## 建議下一步

1. 依 [待辦](TODO.md) P0 從 GGG 官方來源分批補齊歷史紀錄與 1.0.1 後續熱修。
2. 從家用 Windows 整理一份可分享的 POE2 Build 及其 PoB 版本，作為 Mac 解碼與日後 Headless 對照的樣本。

- 製裝案例、工藝流程與通貨速查已收錄於 [製裝研究](research/analysis/crafting/1.0.0_crafting-research.md)。（2026-12-15）

2026-12-27 · [四題筆記](research/analysis/README.md)已建立，依 Lv84 快照整理，尚未實測。
