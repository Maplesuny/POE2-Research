# scripts/ — 輔助腳本

資料擷取、格式轉換、版本比對、資料更新等輔助腳本。

- 檔頭註明用途、輸入、輸出、適用版本。
- 存取外部服務時遵守服務條款與速率限制；不得在腳本中寫入任何密鑰。

- `export_character_snapshot.py`：從本次官方角色匯入的本機 JSON、PoB XML 和相應版本的完整 PoB 天賦盤資料，產生 Markdown、去識別化 JSON 及原始 XML 快照。JSON 包含所有節點與角色分配狀態，並在資料吻合時提供既有繁中索引對照。使用方式見[角色快照說明](../research/experiments/character-snapshots/Nicksunny/README.md)。
