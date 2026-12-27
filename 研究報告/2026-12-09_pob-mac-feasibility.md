---
title: "PoE2 Path of Building 的 Mac 相容性與整合可行性"
game_version: "尚未確認適用的 POE2 遊戲版本"
last_updated: "2026-12-09"
last_verified_at: "2026-12-09"
last_verified_version: ""
status: unverified
author: "Codex"
tags: [pob, macos, headless, mcp]
sources:
  - "https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases/tag/v0.24.0"
  - "https://github.com/pobredux/pob-redux/releases/tag/v0.8.23"
  - "https://github.com/stevep51/PathOfBuilding-PoE2-MacOS/releases/tag/v0.20.0-macos.3"
  - "https://github.com/juddisjudd/pob-mcp"
related_files: ["sessions/chatgpt-initial-planning.md"]
---

# PoE2 Path of Building 的 Mac 相容性與整合可行性

截至 2026-12-09（Asia/Taipei），已核對發行資產、分享碼格式、Headless 入口及 MCP 候選的維護狀態。本機相容性與計算數值仍待實測。下列版本為 PoB 工具版本，適用遊戲版本須另外確認。 [初始規劃交接](../sessions/chatgpt-initial-planning.md)

## Apple Silicon 候選

| 工具 | 已核對的發行資訊 | 本機驗證狀態 |
| --- | --- | --- |
| Path of Building Community（PoE2） | `v0.24.0`，2026-12-08 23:37 發行。只有 Windows 安裝程式與 portable ZIP。上游的原生 macOS PR `#2213` 仍開啟。 [發行版](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases/tag/v0.24.0) · [macOS PR](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/pull/2213) | 作為 Windows 計算對照基準，版本待與家用端核對 |
| PoB Redux | `v0.8.23`，2026-12-09 06:23 發行，有 Apple Silicon DMG。內含的 PoE2 引擎為 `85a2b8dbe5`，與上游 `v0.24.0` 相隔一個發布提交，該提交只改動兩份變更紀錄與 `manifest.xml`。維護方文件記載 macOS App 尚未經 Apple 公證。 [發行版](https://github.com/pobredux/pob-redux/releases/tag/v0.8.23) · [上游提交差異](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/compare/85a2b8dbe5b4cfe7b9cd13f5b0e7bf61b64f3326...v0.24.0) · [macOS 文件](https://github.com/pobredux/pob-redux/blob/main/MACOS.md) | 尚未安裝或啟動 |
| `stevep51/PathOfBuilding-PoE2-MacOS` | 社群原生移植 `v0.20.0-macos.3`，2026-08-30 發行，有 arm64 ZIP 與 SHA-256 檔案。發行說明記載未經 Apple 公證，使用較早的 `0.20.0` 引擎。 [發行版](https://github.com/stevep51/PathOfBuilding-PoE2-MacOS/releases/tag/v0.20.0-macos.3) | 尚未安裝或啟動 |

本機確認為 `arm64`、macOS `27.2.1`，可使用 Python `3.12.3` 的 Base64、zlib 與 XML 標準函式庫。系統和使用者的 `Applications` 目錄內未發現 PoB App，候選工具文件列出的 Build 資料位置也未找到對應資料夾。`PATH` 中未找到 LuaJIT。

用合成的 POE2 Build XML 在本機完成 URL-safe Base64、zlib 與 XML 的離線往返驗證，解碼後可逐位元還原並讀取 `Build`、`Skills`、`Items`。公開分享碼的下載端點回傳 `403 Forbidden`，已停止該網路測試。實際由 PoB 匯出的分享碼仍待驗證。 [嘗試讀取的公開範例](https://pobb.in/OMzcWYx0-dMN/raw)

## 分享碼、Headless 與 MCP

- **分享碼**。上游 `v0.24.0` 會將 Build XML 壓縮後轉成 URL-safe Base64。讀取時反向解碼和解壓縮，再交給 Build 載入流程。此流程可用公開或去識別化的 PoE2 分享碼驗證讀取能力。 [上游匯出程式碼](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.24.0/src/Classes/ImportTab.lua#L130-L137) · [上游匯入程式碼](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.24.0/src/Classes/ImportTab.lua#L260-L274)
- **Headless**。同一版本的 `HeadlessWrapper.lua` 用替代函式處理圖形環境，並提供 `loadBuildFromXML()`。上游以 Ubuntu 與 LuaJIT 執行測試，發行打包清單則排除此檔。Mac 的執行相容性須以固定版本原始碼實測。 [上游 Headless 入口](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.24.0/src/HeadlessWrapper.lua#L3-L66) · [測試流程](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.24.0/.github/workflows/test.yml) · [打包清單](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.24.0/manifest.cfg)
- **MCP**。原交接中的 `juddisjudd/pob-mcp` 提供以 LuaJIT 執行 PoE2 計算引擎的橋接說明，該 Repository 已於 2026-12-01 封存。可作為介面參考。Mac 上的 Codex 客戶端連線和計算回傳仍待實測。 [MCP 專案與橋接說明](https://github.com/juddisjudd/pob-mcp)

## 驗證順序

1. 選定一份公開或去識別化的 PoE2 Build，核對分享碼解碼後的 XML 可讀，記錄原始快照、來源、遊戲版本及產生分享碼的 PoB 版本。可先用現有 Python 做這一步。
2. 以 Apple Silicon 發行檔評估 Mac 圖形版。若需要跨平台比較，先確認 Mac 與家中 Windows 端使用同一 PoE2 引擎版號或提交。
3. 以相同 Build、引擎提交、技能與技能組、敵方和增益設定執行 Headless，對照 Windows 圖形版的 DPS 與一項防禦數值，記錄差異和計算條件。
4. 確認 Headless 可重現後再驗證 MCP，先以 `load_build` 與讀取數值測試 Codex 客戶端，核對結果在相同設定下可重現。
