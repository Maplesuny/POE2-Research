# MEMORY.md — 長期記憶索引

> 只記錄**長期有效、值得跨 Session 保留**的資訊，每項一行，詳細內容連結到對應文件。
> 遊戲相關知識必須標示適用版本或連結至研究文件。不寫完整文章、不寫對話紀錄。
> 過時項目不要直接刪除，改標 `（已過時，見 …）` 或移到文末「歷史」。

## 使用者研究偏好

- 所有 POE2 來源的遊戲名稱先以英文原名查 PoE2DB 英文條目，再核對同一繁中條目，於簡介首次寫「中文（英文）」並將括號內英文連到該英文條目。改版逐項比對前版並判定影響。見 [共用規則](AGENTS.md#5-來源與引用規則)。（2026-12-09）
- 嚴格區分官方 / 社群 / 分析 / 實測；AI 推論不得寫成官方結論。（2026-12-09）
- 使用者在本專案的指示優先於各工具全域設定，且只對本專案有效。（2026-12-09）
- 裝置分工：個人 MacBook 的 Codex 桌面版負責主要研究與開發，家用 Windows 負責 POE2 遊戲實測與 PoB 對照，其他 Agent 按需協作。各裝置透過 GitHub 同步。（2026-12-09）
- 網頁讀不到就立刻停止並回報，不換網站繞過；研究一定要上網查證。（2026-12-09）
- 官方更新文件檔名以版號開頭，例：`0.4.0_YYYY-MM-DD_<slug>.md`。（2026-12-09）

## 已確認的重要遊戲機制

> 尚無。新增格式：`- <機制摘要>（適用版本：x.y.z；依據：[文件](相對路徑)）`

## 專案重要決策

- 以 Git Repository 作為所有 AI Agent 的 Single Source of Truth；`AGENTS.md` 為唯一共用規則來源，`CLAUDE.md` / `GEMINI.md` 只做引用。（2026-12-09）
- 研究文件 `status` 統一使用 `verified | unverified | outdated | needs-review | conflicting`。（2026-12-09）
- Session 交接紀錄存於 `sessions/YYYY/MM/YYYY-MM-DD_HHMM_<agent>_<topic>.md`，時間使用 Asia/Taipei。（2026-12-09）
- PoB 規劃依序驗證分享碼、Headless 計算對照與 MCP。資料保留來源、遊戲及引擎版本、計算條件和原始快照。規劃詳見 [ChatGPT 初始交接](sessions/chatgpt-initial-planning.md)。（2026-12-09）

## 已採用的技術方案

> 尚未選定程式語言、框架或資料庫；有實際工具需求時再決定並記錄於此。

## 重要研究文件索引

| 主題 | 文件 | 適用版本 | 狀態 |
|---|---|---|---|
| 目前遊戲版本 | [research/official/VERSION.md](research/official/VERSION.md) | 依版本索引 | 已依 GGG 查證 |
| 官方更新索引 | [research/official/CHANGELOG.md](research/official/CHANGELOG.md) | 依各條目 | 持續收錄 |

長期分題追蹤[換界石、戰爭地圖、碑牌和製裝](research/analysis/README.md)，製裝持續補案例，優先核對 Fubgun 與惡魔貓。
