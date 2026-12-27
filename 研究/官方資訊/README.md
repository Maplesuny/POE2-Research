# research/official/ — GGG 官方資訊

本目錄**只收** Grinding Gear Games（GGG）正式發布的 POE2 官方資訊，以及明確標示為摘要的整理。

## 允許的來源

- pathofexile.com 上的 POE2 公告、Patch Notes、Hotfix（含官方論壇 Announcements / Patch Notes 版區）。
- 官方賽季 / 版本公告、官方公布的未來更新規劃。
- GGG 開發者的公告、官方直播、訪談（需附原始連結與時間點）。

## 禁止

- YouTube 博主、實況主、Reddit、玩家論壇、第三方攻略或 AI 推論。這些放到 `research/community/` 或 `research/analysis/`。
- 第三方轉述官方內容時：本目錄只放**真正的官方 URL** 與官方內容摘要，第三方觀點另存 `research/community/`。
- 捏造或推測官方公告、版本號、日期、URL。

## 子目錄

| 目錄 | 內容 |
|---|---|
| `patch-notes/` | 正式改版 Patch Notes |
| `hotfixes/` | Hotfix 緊急修正 |
| `announcements/` | 官方公告、賽季資訊、未來更新規劃 |
| `developer-updates/` | 開發者公告、直播、訪談 |

## 規則

- 每次官方更新**獨立一份文件**，從 `templates/official-update.md` 複製，不覆蓋歷史。
- 檔名**以版號開頭**：`<版號>_<官方發布日期 YYYY-MM-DD>_<slug>.md`
  - Patch Notes：`patch-notes/0.4.0_2025-12-12_the-last-of-the-druids.md`
  - Hotfix：`hotfixes/0.4.0l_YYYY-MM-DD.md`
  - 無版號的公告 / 開發者訊息：`announcements/YYYY-MM-DD_<slug>.md`（日期開頭）
  - 以上僅為格式示意，版號與日期一律以官方頁面為準。
- 新增後同步更新 [`VERSION.md`](VERSION.md)、[`CHANGELOG.md`](CHANGELOG.md)，並依 `AGENTS.md` §4 執行改版影響分析。
- 摘要以繁體中文撰寫，保留重要英文原文術語。
