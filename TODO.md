# TODO.md — 待辦任務

> 依優先程度分區；新增前先搜尋是否已有相同任務，避免重複。
> 狀態標記：`[ ]` 未開始、`[~]` 進行中（請在項目後註明 Agent 與日期）、`[x]` 已完成（完成後移到「最近完成」，定期清理）。
> 格式：`- [ ] <任務>（新增：YYYY-MM-DD；相關：路徑）`

## P0 — 最高優先

- [~] 收集 2024 年起**所有**官方更新公告，每次更新獨立成檔，檔名規則見 [官方資料說明](research/official/README.md)，逐筆補入 [歷史索引](research/official/CHANGELOG.md)（進行：Codex，2026-12-09）
  - GGG 舊論壇 Patch Notes 版區已盤點 278 篇，見 [來源索引](research/official/SOURCE-INDEX.md)。依缺漏逐篇核對正文與摘要，並盤點其他官方公告版區及新論壇。
  - 較舊的待查證 URL 與公司網路受阻紀錄留在 [Claude Code 前次交接](sessions/2026/12/2026-12-09_0945_claude-code_official-updates-blocked.md)。

## P1 — 高優先

- [ ] 複驗 1.0.1 瘟疫之捷散播、冰噴耗魔、陷阱、戒指詞綴、碑牌減效及深淵選項；新版寶石與 PoB 天賦資料待確認（新增：2026-12-24；相關：[前後對照](research/analysis/mechanics/1.0.1_2026-12-24_patch-comparison.md)）。

- [ ] 核對 Nicksunny 角色快照與遊戲面板的抗性、精魂、劇情獎勵、PoB 未匯入技能及未解析天賦節點（新增：2026-12-21；相關：[角色快照](research/experiments/character-snapshots/Nicksunny/README.md)）。
- [ ] 1.0.0 正式上線後，核對新條目繁中名稱、未公布的數值、舊裝轉換與實際技能表現，回寫四份改版對照（新增：2026-12-09）

## P2 — 一般

- [ ] 決定第一個研究主題（例如目前使用的職業 / 流派），從 `templates/research-note.md` 建立研究文件（新增：2026-12-09）
- [ ] 從家用 Windows 整理可存取的舊研究、Build 與實測資料，保留原始來源和適用版本，檢查敏感資料後匯入對應目錄（新增：2026-12-09；需由可存取原始資料的裝置接續）

## P3 — 未來 / 構想

- [ ] 有實際工具需求時，再選定語言與框架並記錄於 `MEMORY.md`（新增：2026-12-09）
- [ ] 評估可固定版本的 Mac PoB 方案，並用一份可分享的 POE2 Build 驗證分享碼解碼與 XML 欄位，記錄來源與遊戲版本（新增：2026-12-09；相關：[Mac PoB 可行性調查](reports/2026-12-09_pob-mac-feasibility.md)）
- [ ] 用同一份 Build、遊戲版本、PoB 引擎版本與戰鬥設定，比對 Windows PoB 與 Headless 計算結果並保存差異（新增：2026-12-09；在分享碼驗證後）
- [ ] Headless 計算結果通過對照後，再驗證 MCP 的 POE2、引擎與客戶端相容性（新增：2026-12-09）

## 最近完成

- [x] 確認正式版已上線，更新至 [1.0.1 版本索引](research/official/VERSION.md)（完成：2026-12-24，Codex）。
- [x] 專案初始化（完成：2026-12-09，Claude Code）
- [x] Mac 工作區接上 `origin/main` 並核對 [ChatGPT 規劃原文](sessions/chatgpt-initial-planning.md)（完成：2026-12-09，Codex）
- [x] 從 GGG 官方來源核對現行版本及最新已收錄的 Hotfix、Restart 和 `1.0.0` 預告，更新 [版本索引](research/official/VERSION.md)（完成：2026-12-09，Codex）
- [x] 從 GGG 新社群網站核對並收錄 [1.0.0 Patch Notes](research/official/patch-notes/1.0.0_2026-12-08_full-release.md)（完成：2026-12-09，Codex）
- [x] 擴寫 1.0.0 官方摘要及四份逐項對照，並回補搶先體驗主要版次與數字小版的代表性比較（完成：2026-12-09，Codex；相關：[版本比較入口](research/official/CHANGELOG.md#前後對照入口)）

- [ ] 用實際底材驗證 1.0 預兆和褻瀆的候選詞，記錄成本（新增：2026-12-15；相關：[製裝流程](research/analysis/crafting/1.0.0_crafting-workflows.md)）

- [ ] 2026-12-27 補舊製裝對話、核對影片完整詞條與失敗分支，記錄 T15 腐化、召喚和碑牌對照樣本。見[研究索引](research/analysis/README.md)。

- [ ] 1.0.1 熱修後複驗燃焰漩渦複製連鎖箭、指揮官換界石回收，追蹤神殿額度恢復。
