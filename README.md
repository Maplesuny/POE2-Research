# POE2 Research

Path of Exile 2（POE2）個人研究知識庫與工具開發專案。

## 專案目標

- 系統化整理 POE2 官方更新、社群攻略、個人分析與遊戲內實測。
- 明確區分**官方事實 / 社群觀點 / 分析推論 / 個人實測**，並標示每份資料的適用遊戲版本。
- 改版後能快速找出受影響的研究，標記待驗證而非直接刪除。
- 未來依實際需求開發分析工具（裝備、傷害、流派比較、市場等）。
- 讓不同裝置、不同 AI Agent 都能以本 Repository 為唯一知識來源接續工作。

## 目錄架構

```
POE2-Research/
├── README.md            專案說明（本文件）
├── AGENTS.md            所有 AI Agent 共用工作規則（唯一規則來源）
├── CLAUDE.md            Claude Code 入口（引用 AGENTS.md）
├── GEMINI.md            Gemini CLI / Antigravity CLI 入口（引用 AGENTS.md）
├── MEMORY.md            長期記憶索引（偏好、已確認機制、決策、重要文件）
├── PROGRESS.md          目前研究狀態
├── TODO.md              待辦任務
├── research/
│   ├── official/        GGG 官方資訊（Patch Notes、Hotfix、公告、開發者訪談）
│   ├── community/       社群與第三方資料（YouTube、Reddit、論壇、第三方網站）
│   ├── analysis/        研究分析（流派、職業、技能、天賦、裝備、製裝、通貨……）
│   └── experiments/     個人遊戲內實測
├── data/                raw / processed / reference 資料
├── tools/               獨立工具（每個工具一個子目錄）
├── scripts/             輔助腳本
├── reports/             研究報告
├── sessions/            跨 Session 交接紀錄（YYYY/MM/）
├── assets/              圖片與截圖
└── templates/           文件模板
```

## 使用方式

1. 新增文件時，從 `templates/` 複製對應模板：

   | 用途 | 模板 | 存放位置 |
   |---|---|---|
   | 官方更新 | `templates/official-update.md` | `research/official/<類型>/` |
   | 社群來源 | `templates/community-source.md` | `research/community/<平台>/` |
   | 研究分析 | `templates/research-note.md` | `research/analysis/<主題>/` |
   | 個人實測 | `templates/experiment.md` | `research/experiments/<類型>/` |
   | Session 交接 | `templates/session-handoff.md` | `sessions/YYYY/MM/` |

2. 檔名使用小寫英文 + 連字號（kebab-case）。官方更新以版號開頭：`<版號>_<YYYY-MM-DD>_<slug>.md`；其他文件日期前置：`YYYY-MM-DD_<slug>.md`。
3. 遊戲名稱依 [共用查名流程](AGENTS.md#5-來源與引用規則)核對，簡介首次使用「中文（英文）」，括號內英文連到 PoE2DB 英文條目。
4. 所有研究文件以 YAML Front Matter 標示 `game_version` 與 `status`（定義見 `AGENTS.md`）。

## 跨 AI Agent 工作流程

| 工具 | 如何載入規則 |
|---|---|
| Codex（Desktop / Cloud） | 原生讀取根目錄 `AGENTS.md` |
| Claude Code | `CLAUDE.md` 內以 `@AGENTS.md` 匯入 |
| Gemini CLI | `GEMINI.md` 內以 `@./AGENTS.md` 匯入 |
| Antigravity CLI | 讀取 `GEMINI.md` / `AGENTS.md`；若未自動載入，`GEMINI.md` 要求 Agent 主動讀取 `AGENTS.md` |
| ChatGPT 網頁版 | 無法直接存取 Repository：手動上傳或貼上 `AGENTS.md`、`MEMORY.md`、`PROGRESS.md` 及相關文件；產出結果由使用者放回 Repository |

每個 Session：

1. **開始**：同步 Git → 讀 `AGENTS.md` → 讀 `MEMORY.md`、`PROGRESS.md`、`TODO.md` → 按需讀相關研究與最近交接紀錄 → 確認 `research/official/VERSION.md`。
2. **結束**：更新研究文件 → 更新 `PROGRESS.md`、`TODO.md`（必要時 `MEMORY.md`）→ 建立 `sessions/` 交接紀錄 → 檢查 diff → 使用者確認後 Commit / Push。

詳細規則見 [`AGENTS.md`](AGENTS.md)。

## 維護知識庫

- **官方資料**只收 GGG 來源，每次更新獨立一份文件；`VERSION.md` 與 `CHANGELOG.md` 只做索引。
- **新增官方 Patch / Hotfix 後**執行改版影響分析（`AGENTS.md` §4），將可能受影響的研究標記 `needs-review` 並加入 `TODO.md`。
- **不刪除歷史資料**；失效內容標記 `outdated`。
- `MEMORY.md` 保持精簡，只放索引與長期有效結論，詳細內容連結到研究文件。
- 不提交任何密鑰、帳號資訊、公司或醫療資料。
