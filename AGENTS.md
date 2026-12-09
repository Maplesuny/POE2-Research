# AGENTS.md — POE2 Research 共用工作規則

> 本文件是所有 AI Agent（Codex、Claude Code、Gemini CLI、Antigravity CLI、ChatGPT 等）的**唯一共用規則來源**。
> 各工具的入口檔（`CLAUDE.md`、`GEMINI.md`）只引用本文件，不重複維護規則。
> 本文件保持精簡；研究內容一律放在對應資料夾，不要寫進這裡。

## 0. 指示優先順序（僅限本專案）

1. 使用者在本專案下達的需求**最優先**，優先於各 AI 工具的全域 / 個人設定。
2. 這些需求**只對本 Repository 有效**，不得套用到其他專案或寫入任何全域設定。
3. 其次依本文件（`AGENTS.md`），再其次才是工具預設行為。

## 1. 專案背景與目標

- 長期維護的 Path of Exile 2（POE2）個人研究知識庫與工具開發專案。
- 由多台裝置、多個 AI Agent 共同使用，**以 Git Repository 內容為 Single Source of Truth**，不依賴任何 AI 的 Session、對話紀錄或本機記憶。
- 文件、說明和交接紀錄使用**繁體中文**。遊戲專有名詞依 §5 核對，簡介或摘要的首次出現使用「中文（英文）」。
- 裝置分工：以個人 MacBook 的 Codex 桌面版為主要研究與開發環境。家用 Windows 用於 POE2 遊戲實測與 PoB 對照。Claude Code、Gemini 等 Agent 可按需協作，各裝置透過 GitHub 同步。在公司使用個人裝置與行動網路時遵守公司政策。

### 網路存取

- 研究需要上網查證，不可以用記憶或推測代替查證。
- **任何網頁讀不到時（公司網路封鎖、防機器人頁面、Access Denied），立刻停止網路作業並回報使用者**，不要改試其他網站或鏡像繞過。
- 停止後把已完成的本機工作整理好、寫交接紀錄（含已找到的來源 URL 與停在哪一步），讓使用者改用筆電接續。

## 2. 資料夾分類

| 路徑 | 內容 | 可信度層級 |
|---|---|---|
| `research/official/` | 僅限 GGG 正式發布的 POE2 官方資訊及明確標示的摘要 | 官方 |
| `research/community/` | YouTube、Reddit、論壇、第三方 Wiki / 資料庫 / 攻略 | 社群（參考） |
| `research/analysis/` | AI 或使用者根據上述來源與實測產生的分析 | 推論（需引用） |
| `research/experiments/` | 使用者遊戲內實測紀錄 | 實測 |
| `data/raw/` · `data/processed/` · `data/reference/` | 原始資料 · 整理後資料 · 參考資料 | — |
| `tools/` | 獨立工具，每個工具一個子目錄，自帶 README、依賴管理、測試 | — |
| `scripts/` | 輔助腳本（擷取、轉換、版本比對） | — |
| `reports/` | 研究報告與分析結果 | — |
| `sessions/YYYY/MM/` | Session 交接紀錄 | — |
| `assets/images/` · `assets/screenshots/` | 研究用圖片、截圖 | — |
| `templates/` | 各類文件模板，新增文件時**必須**從模板複製 | — |

各資料夾的詳細規範見其 `README.md`。

## 3. 資料分類原則（官方 / 社群 / 分析 / 實測）

1. **官方**（`research/official/`）：只收 GGG 來源（pathofexile.com 公告、Patch Notes、官方論壇、官方開發者訪談 / 直播）。第三方轉述官方內容時，官方部分要追溯到**真正的官方 URL**；第三方觀點放 `research/community/`。
2. **社群**（`research/community/`）：只能作為參考，不得直接視為遊戲事實。
3. **分析**（`research/analysis/`）：必須引用來源；AI 推論必須明確標示為推論，**不得寫成官方結論**。
4. **實測**（`research/experiments/`）：與官方、社群資訊分開保存。
5. **嚴禁捏造**官方公告、版本號、來源 URL、數值或引文。查不到就寫「未確認」。

## 4. 遊戲版本管理

- `research/official/VERSION.md` 是目前遊戲版本的**唯一索引**。未經官方來源查證，不得填寫版本號。
- 每份研究 / 實測文件都要標示適用版本（`game_version`）。
- 每次官方更新各自建立**獨立文件**，不得覆蓋歷史版本；`research/official/CHANGELOG.md` 只做索引。
- 預告（尚未上線）內容**不得覆蓋**目前正式版本的研究結論。

### 改版影響分析（新增 Patch Notes / Hotfix 後必做）

1. 逐項與前一個適用版本比對，記錄技能、寶石、職業與昇華、裝備、詞綴、機制和計算公式的舊效果、新效果及來源。數值按相同寶石等級、品質、觸發情境或裝備條件比較。新版原文缺舊值時查前版來源，仍無依據時標「前版待確認」。
2. 在 `research/analysis/` 判斷各項是增強、削弱、新增、移除或混合變動，交代受益或受影響的流派與條件。重製有增有減時分別說明，資料不足時標「無法判定」。官方摘要保留已核實的改動，並連結對應分析。整理職業時，把會影響該職業常見配置的共用機制、技能、裝備與天賦改動直接寫在該職業段落，列明前後效果、受影響的配法和例外；共用機制表保留完整規則。
3. 搜尋 Repository 中相關研究文件與工具（`grep` 關鍵字、tags）。
4. 將可能受影響的文件 `status` 改為 `needs-review`（不刪除、不直接判錯）。
5. 在 `TODO.md` 新增重新驗證項目。
6. 更新 `VERSION.md`、`CHANGELOG.md`、`PROGRESS.md`。
7. 確認改版實際上線後，再依可靠來源修正結論。

**不得因改版刪除歷史研究資料。**

## 5. 來源與引用規則

- 每個結論都要能追溯來源：優先使用 Repository 內**相對路徑**，必要時附外部 URL。
- 外部來源記錄：作者 / 頻道、平台、URL、發布日期、查詢日期、適用版本。
- 引用官方原文時保留英文關鍵術語。
- 遵守各網站服務條款；不大量轉貼受版權保護的全文，以摘要 + 連結為主。

### 遊戲名稱中英對照

1. 從原文取出英文原名。官方更新、社群論壇、資料庫與其他來源都用同一流程，適用於技能、技能與輔助寶石、物品、職業、昇華、詞綴及機制等遊戲條目。
2. 先到 [PoE2DB 英文版](https://poe2db.tw/us/) 用英文原名找到對應條目，再切換至 [繁中版](https://poe2db.tw/tw/) 核對同一條目的名稱。可用分類、英文頁面路徑或條目 ID 確認是同一項目。依條目類型使用對應分類，技能寶石可從[英文清單](https://poe2db.tw/us/Skill_Gems)及[繁中清單](https://poe2db.tw/tw/Skill_Gems)查起。
3. 在簡介、更新摘要或主要觀點摘要第一次提到時，直接寫「中文（英文）」，並將括號內的英文名稱連到已核對的 PoE2DB 英文個別條目，例如瘟疫（[Contagion](https://poe2db.tw/us/Contagion)）。條目改名時分別核對新舊名稱。查無可確認的繁中名稱時保留英文原名並標「繁中名稱待確認」。英文條目尚未確認時保留純文字，待確認後補連結。
4. PoE2DB 用來核對譯名。官方更新的數值、生效版本及改動內容仍引用 GGG 原始資料；強弱判斷引用可比較的版本資料並標明分析依據。

## 6. 研究文件格式與驗證

研究、分析、實測文件使用 YAML Front Matter（見 `templates/research-note.md`）：

```yaml
---
title: ""
game_version: ""
last_updated: ""          # YYYY-MM-DD
last_verified_at: ""      # YYYY-MM-DD
last_verified_version: ""
status: unverified        # verified | unverified | outdated | needs-review | conflicting
author: ""                # 使用者或 AI Agent 名稱
tags: []
sources: []
related_files: []
---
```

`status` 定義：

| 值 | 意義 |
|---|---|
| `verified` | 有充分依據：官方明確說明，或實測 + 至少一個獨立來源一致 |
| `unverified` | 預設值；尚未驗證 |
| `outdated` | 已確認因改版失效（保留作為歷史） |
| `needs-review` | 改版後可能受影響，待重新驗證 |
| `conflicting` | 來源之間互相矛盾 |

**只有存在充分驗證依據時，才能標記 `verified`。** AI 不得單憑自身推論標記 `verified`。

## 7. Session 交接流程

### 開始

1. `git status` 確認狀態；在**不覆蓋本機未提交變更**的前提下 `git pull --ff-only`。
2. 閱讀 `AGENTS.md`（本文件）。
3. 閱讀 `MEMORY.md`、`PROGRESS.md`、`TODO.md`。
4. 依本次任務**按需**閱讀相關研究資料與最近的 `sessions/` 交接紀錄。不要讀取整個 Repository。
5. 確認 `research/official/VERSION.md` 的遊戲版本與資料適用性。
6. 避免重複執行已完成的研究。

### 結束（有實質成果時）

1. 更新相關研究文件或程式碼。
2. 更新 `PROGRESS.md`、`TODO.md`；有長期有效資訊時更新 `MEMORY.md`。
3. 建立交接紀錄：`sessions/YYYY/MM/YYYY-MM-DD_HHMM_<agent>_<topic>.md`（時間使用 Asia/Taipei，模板 `templates/session-handoff.md`）。
4. 檢查 `git diff`；確認無敏感資料、無不必要大型檔案。
5. 提供建議 Commit Message，**經使用者確認後**才 Commit 與 Push。

交接紀錄只保留讓下一個 Agent 接續所需的上下文、決策與技術細節，不存完整對話。

## 8. Git 規則

- Commit Message 使用 Conventional Commits：`<type>(<scope>): <summary>`，type 為 `feat`、`fix`、`docs`、`refactor`、`test`、`chore` 等；summary 使用祈使語氣、不加句號。
  - 例：`docs(official): add 0.x.y patch notes summary`、`docs(analysis): mark skill notes needs-review after hotfix`
- **未經使用者確認不得 Commit / Push。**
- **禁止**：`git reset --hard`、`git clean`、force push、改寫已推送歷史、修改 Git Remote，或任何可能破壞既有資料的操作。
- 不刪除歷史研究資料；過時內容改標 `outdated`。

## 9. 資訊安全與敏感資料

- 不得提交 API Key、Access Token、帳號密碼、`.env`、POESESSID 等 Session Cookie、AI Agent 本機認證或 Session 目錄。
- **不得**放入任何公司專案、工作資料、醫療資料或公司憑證。本 Repository 僅限個人 POE2 研究。
- 截圖提交前確認沒有帳號名稱以外的私人資訊（如 Email、好友名單、聊天內容）。
- 大型資料（> 10 MB）不直接提交；放在 `data/` 下被忽略的位置，並在 README 記錄取得方式。

## 10. 程式開發與測試

- 目前**未指定**語言、框架、資料庫。有實際需求時再選型，並把決策記入 `MEMORY.md`。
- 每個工具位於 `tools/<tool-name>/`，自帶 `README.md`、依賴管理檔（鎖定版本）與測試。
- 腳本放 `scripts/`，檔頭註明用途、輸入、輸出。
- 存取外部服務時遵守官方服務條款與 API 規範（速率限制、User-Agent 要求），不爬取禁止抓取的頁面。
- 不安裝不必要的依賴；不建立未經要求的排程或背景服務。
- 工具計算結果若涉及遊戲數值，需標示依據的遊戲版本與資料來源。
