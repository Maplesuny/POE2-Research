@AGENTS.md

## Claude Code Notes

- 上方 `@AGENTS.md` 會自動載入共用規則；本檔只放 Claude Code 特有補充，不重複 AGENTS.md 內容。
- 專案的長期記憶以 Repository 內的 `MEMORY.md` 為準，不依賴 Claude Code 本機的 auto memory；跨 Session 需保留的資訊請寫入 `MEMORY.md` 並 Commit。
- 在本專案中，使用者的指示與 `AGENTS.md` 優先於使用者全域 `~/.claude/CLAUDE.md`（例如公司專案用的 AI 治理範本 `.ai/`、SonarQube、GitLab CI 規則**不適用**本私人 Repository）。本專案的指示也不得寫回全域設定。
- `.claude/settings.local.json` 等本機設定不納入版本控制（見 `.gitignore`）。
