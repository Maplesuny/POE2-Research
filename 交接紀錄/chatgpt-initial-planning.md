# POE2 Research — ChatGPT 初始規劃交接

日期：2026-12-09（Asia/Taipei）
狀態：規劃交接，尚未確認 Repository 初始化是否完成。
Repository：https://github.com/Maplesuny/POE2-Research.git

## 1. 目標與使用情境
- 建立 Path of Exile 2 長期研究知識庫，兼顧遊戲資料研究、Build 分析與程式開發。
- 家中使用 Windows 電腦、Codex 桌面版、POE2 遊戲及 PoB；公司使用個人 MacBook 與個人行動網路（須符合公司政策），主要使用 Codex 桌面版，也可使用 ChatGPT 網頁、Claude Code CLI、Gemini / Antigravity。
- 使用者已有多套 AI 訂閱資源，尤其希望保留 Claude Opus 作為複雜分析與交叉驗證的選項。無須綁定單一模型或強制使用 CLI。
- GitHub 私人 Repository 作為共同持久化知識來源。跨裝置同步研究資料、程式碼、重要決策與進度，而非假設不同 AI 可以自動共享完整對話 Session。
- 繁體中文為主要文件語言，遊戲術語保留英文原名。

## 2. 預定目錄架構

```text
POE2-Research/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── GEMINI.md
├── MEMORY.md
├── PROGRESS.md
├── TODO.md
├── .gitignore
├── research/
│   ├── official/
│   │   ├── README.md
│   │   ├── VERSION.md
│   │   ├── CHANGELOG.md
│   │   ├── patch-notes/
│   │   ├── hotfixes/
│   │   ├── announcements/
│   │   └── developer-updates/
│   ├── community/{youtube,reddit,forums,third-party}/
│   ├── analysis/{builds,classes,skills,passive-tree,equipment,crafting,currency,trading,mechanics,endgame,farming,bosses}/
│   └── experiments/{damage,equipment,mechanics}/
├── data/
│   ├── raw/
│   ├── processed/
│   ├── reference/
│   └── pob/{personal,community,decoded,calculated}/
├── integrations/pob/{parser,engine,mcp}/
├── tools/
├── scripts/
├── reports/
├── sessions/
├── assets/{images,screenshots}/
└── templates/{official-update.md,community-source.md,research-note.md,experiment.md,session-handoff.md}
```

以上是建議架構；花括號代表同層目錄或檔案，並非字面名稱。已存在的結構應先檢查並保留，不任意重構。空目錄可用 .gitkeep。PoB 整合目錄可以先預留，不代表已經實作。

## 3. 共用記憶與工作規則
- AGENTS.md：唯一共用核心工作規則，保持精簡。
- CLAUDE.md：以 `@AGENTS.md` 引入共同規則；GEMINI.md 依實際客戶端支援方式引入。Antigravity 相容性尚未驗證，不支援時明確要求閱讀。
- MEMORY.md：長期有效的決策、知識索引；PROGRESS.md：目前狀態與下一步；TODO.md：待辦與優先級。
- sessions/：有實質成果時記錄日期、Agent、任務、來源、結論、檔案變更、限制、未完成事項與下一步。建議命名 YYYY/MM/YYYY-MM-DD_HHMM_agent_topic.md。
- 新任務開始：檢查 Git 狀態、在不覆蓋未提交修改的前提下同步遠端、閱讀核心文件及相關研究，不盲目載入整個 Repository。
- 任務結束：更新研究文件與進度、必要時更新長期記憶及待辦、建立交接、檢查 diff 與敏感資訊，經使用者確認再 commit/push。
- 禁止擅自 reset --hard、clean、force push，避免多個 Agent 同時改相同檔案。
- 不提交憑證、.env、完整本機 AI Session、醫療或公司資料、無必要的大型檔案及快取。私人研究與院內環境分離。

## 4. 官方版本資訊必須獨立
- research/official/ 只保存 GGG 官方公告、Patch Notes、Hotfix、開發者正式發布資訊及清楚標示的摘要。不得混入博主、Reddit、第三方攻略或 AI 推論。
- 每次改版獨立保存，不覆蓋歷史版本。記錄官方標題、版本、發布日期、生效日期、取得時間、來源 URL、上線或預告狀態、更新摘要。
- VERSION.md 記錄已核實的正式版本、最新修正及預告版本，區分兩者；CHANGELOG.md 保存歷史更新索引。未查證不得猜測版本。
- 新更新應比對既有研究及工具，可能受影響者標記 needs-review，新增驗證待辦。改版影響推論放在 analysis 或獨立研究紀錄，不當成官方原文。
- 未上線預告不覆蓋當前正式版本結論。
- 未來可開發官方 Patch Tracker（去重、索引、版本差異與影響分析），目前不要求建立排程或自動化服務。

## 5. 社群、分析、實測分離
- community：作者、平台、原始 URL、發布及查詢日期、適用版本、主要觀點、驗證及矛盾狀態。
- analysis：綜合官方、社群與實測的研究結論，引用原始來源與 Repository 相對路徑。不得把推論當作官方結論。
- experiments：記錄個人實際遊戲版本、日期、假設、角色/裝備/技能條件、方法、次數、結果、誤差及截圖。
- 研究文件可使用 YAML front matter：title、game_version、last_updated、last_verified_at、last_verified_version、status、author、tags、sources、related_files。
- 狀態統一為 verified / unverified / outdated / needs-review / conflicting。verified 必須有足夠證據及適用版本，不應無條件延用。
- 搜尋研究時優先官方來源，搭配玩家實測、社群、第三方資料庫（例如 PoE2DB），區分來源及時效。

## 6. PoB 跨平台與 AI 整合（待驗證）
- PoB（Path of Building）不需 POE2 遊戲本體即可獨立運作；遊戲內實測仍由家中電腦負責。
- MacBook 需確認處理器架構及實際相容性；可評估 PoB Redux、PoE2 社群 macOS 移植版、pobb.in 網頁預覽。這些選項尚未在使用者裝置實測。
- 讀取 Build 與重新計算 DPS 是不同能力。可先驗證 PoB 分享碼解碼（Base64 / zlib / XML），再評估 HeadlessWrapper.lua、PoB 計算引擎及 MCP。不要假設任一 PoB MCP 已支援 POE2 或所有客戶端。
- 候選專案（待核實版本、來源及支援功能）：https://pobredux.com/ 、https://pobb.in/ 、https://github.com/stevep51/PathOfBuilding-PoE2-MacOS 、https://github.com/juddisjudd/pob-mcp 。
- Build 資料區分 personal/community/decoded/calculated；記錄來源、遊戲版本、PoB 引擎版本、擷取日期、計算條件及原始快照。避免同步本機絕對路徑與敏感帳號資訊。
- 初期不指定程式語言、框架或資料庫，不安裝大型依賴；後續按真實需求逐步實作。

## 7. 當前任務
1. 檢查 Mac 上目前開啟的 POE2-Research 資料夾及 Git remote，確認是否為預期 Repository，是否已 clone 或初始化。
2. 如 Claude 已建立骨架，先閱讀既有文件，合併本交接規劃，不重複初始化；如尚未建立，提出缺少項目與初始化方案。
3. 將本交接保存於 sessions/chatgpt-initial-planning.md，必要時更新 PROGRESS.md、TODO.md 與 AGENTS.md 中的長期規則。
4. 回報目前實際狀態、與規劃差異、下一步；未經確認不 push，不更改 remote，不開始大量遊戲研究或 PoB 開發。
5. 家中 Codex 舊有研究資料尚未遷移，後續應由可讀取原本本機資料與 Session 的 Agent 整理後納入 Repository。

## 8. 交接限制
本文為目前 ChatGPT Session 的重點整理，不是逐字對話紀錄，也不是已完成的實作報告。先前的工具推薦及相容性主張需在實際採用時重新查證。ChatGPT 與 Codex 對話歷史分開管理： https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex 。
