# Nicksunny 每日角色快照

每日台灣時間 06:00 由本機的 PoB 備份排程匯入官方角色，將原始 PoB XML 和官方回應 JSON 留在本機歷史備份。匯入成功後同步原始 PoB XML、Markdown 和結構化 JSON，三個檔案使用相同的日期時間及等級。XML 可直接在 PoB 開啟。

- Markdown 適合直接閱讀裝備、抗性、武器 DPS、技能以及天賦。
- JSON 保存官方物品與技能完整屬性、詞綴、插槽、珠寶、天賦節點及 PoB 計算數值與設定，可供程式比較。
- 結構化 JSON 移除官方角色及物品唯一識別碼。原始 PoB XML 保留匯入及物品資料，以便完整重現角色配置。提交前確認資料沒有登入憑證或私人登入資訊。
- PoB 有時未匯入裝備授予的技能、支援或劇情獎勵。每份快照列出差異，模擬結果須以遊戲面板核對。

## 第一份快照

- 2026-12-21 10:42:29（Lv67） [Markdown](2026-12-21_104229_Lv67.md) · [JSON](2026-12-21_104229_Lv67.json) · [PoB XML](2026-12-21_104229_Lv67.xml)

## 產生方式

從最新 `origin/main` 的隔離工作樹根目錄執行腳本。`--xml` 和 `--api` 指向同次成功匯入並已保存的本機檔案，`--tree` 指向該 PoB 天賦盤版本的 `tree.lua`。`--captured-at` 為實際匯入時間（台灣 +08:00），`--pob-version` 為當次 PoB 版本。

```powershell
python scripts/export_character_snapshot.py `
  --xml <本次匯出的XML> `
  --api <本次官方角色JSON> `
  --tree <本機PoB相應版本的tree.lua> `
  --captured-at '2026-12-21T10:42:29+08:00' `
  --pob-version '0.25.0' `
  --output-dir research/experiments/character-snapshots/Nicksunny
```

腳本同時輸出原始 PoB XML，提交前核對與本機備份的 SHA256。檔名依時間排序即可重建每日角色成長史。腳本拒絕覆蓋已有的同名快照。
