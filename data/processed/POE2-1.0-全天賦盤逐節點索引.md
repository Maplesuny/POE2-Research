# POE2 1.0.0 全天賦盤逐節點索引

資料版本為 1.0.0，整理日期為 2026-12-12。由本機 PoB v0.25.0 的 TreeData/1_0/tree.lua 經一段一次性 Node.js 腳本逐筆掃描，並與 PobTools-zh data-29 繁中詞典比對。 [研究筆記](../../research/analysis/passive-tree/POE2-1.0-全天賦盤研究筆記.md)

以本機 PoB 0.25.0 的 1_0 天賦樹為準。表中的節點 ID、效果數字與連線都來自這份資料，同名節點分列。此表包含主盤與昇華，並保留職業起點和純圖示。

繁中主要對照 PobTools-zh data-29 的 zh-rTW 資料。可一對一配對的詞綴與使用同句型替換數值的條目分別標示。缺詞保留英文以供回查。連線欄是原始圖的相鄰 ID，職業、昇華和解鎖條件仍由遊戲判定。

## 小天賦（3000）

| 節點 ID | 名稱 | 詞綴 | 昇華／選項／附註 | 相鄰節點 ID |
| --- | --- | --- | --- | --- |
| 1144 | 命中 (Accuracy) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 19942, 22270, 42070 |
| 6010 | 命中 (Accuracy) | 增加12%命中值〔套用數值〕 (12% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 13367, 38969, 50588 |
| 10277 | 命中 (Accuracy) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 35477, 64064 |
| 11855 | 命中 (Accuracy) | 增加10%命中值〔套用數值〕 (10% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 30829, 44014 |
| 13367 | 命中 (Accuracy) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 6010, 21713, 38969 |
| 21713 | 命中 (Accuracy) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 11604, 13367, 50588 |
| 22270 | 命中 (Accuracy) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 1144, 11248, 12471 |
| 29582 | 命中 (Accuracy) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | Huntress：招架期間的暈眩門檻 (Stun Threshold during Parry)／招架期間增加20% 暈眩門檻〔套用數值〕 (20% increased Stun Threshold while Parrying)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、攻擊、武器與投射物、中毒、流血與其他異常 | 19104, 35987 |
| 30219 | 命中 (Accuracy) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 39732, 45177 |
| 30829 | 命中 (Accuracy) | 增加10%命中值〔套用數值〕 (10% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 11855, 56999 |
| 37414 | 命中 (Accuracy) | 增加10%命中值〔套用數值〕 (10% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 34308, 65193 |
| 39732 | 命中 (Accuracy) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 13241, 30219 |
| 43183 | 命中 (Accuracy) | 增加10%命中值〔套用數值〕 (10% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 11153, 49231 |
| 43923 | 命中 (Accuracy) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | Huntress：招架期間的暈眩門檻 (Stun Threshold during Parry)／招架期間增加20% 暈眩門檻〔套用數值〕 (20% increased Stun Threshold while Parrying)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、攻擊、武器與投射物、中毒、流血與其他異常 | 19104, 28992 |
| 44014 | 命中 (Accuracy) | 增加10%命中值〔套用數值〕 (10% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 11855, 42250 |
| 50588 | 命中 (Accuracy) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 6010, 21713, 38969 |
| 64064 | 命中 (Accuracy) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 10277, 15301, 35696 |
| 4378 | 命中和攻擊傷害 (Accuracy and Attack Damage) | 增加 8% 攻擊傷害 (8% increased Attack Damage)<br>增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 6330, 24786, 59503 |
| 6330 | 命中和攻擊傷害 (Accuracy and Attack Damage) | 增加 8% 攻擊傷害 (8% increased Attack Damage)<br>增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 4378, 15207 |
| 15207 | 命中和攻擊傷害 (Accuracy and Attack Damage) | 增加 8% 攻擊傷害 (8% increased Attack Damage)<br>增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 6330, 22208, 60034 |
| 5704 | 命中和攻擊速度 (Accuracy and Attack Speed) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>增加5%命中值〔套用數值〕 (5% increased Accuracy Rating) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 9275, 62166 |
| 9275 | 命中和攻擊速度 (Accuracy and Attack Speed) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>增加5%命中值〔套用數值〕 (5% increased Accuracy Rating) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 5704, 63888 |
| 62166 | 命中和攻擊速度 (Accuracy and Attack Speed) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>增加5%命中值〔套用數值〕 (5% increased Accuracy Rating) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 5704, 19337 |
| 60891 | 命中值 (Accuracy Rating) | 增加8%命中值〔套用數值〕 (8% increased Accuracy Rating) | 主題 攻擊、武器與投射物 | 53185, 64990 |
| 42339 | 額外痕跡機率 (Additional Remnant Chance) | 有5%機率額外創造一道痕跡〔套用數值〕 (5% chance to create an additional Remnant) | 主題 藥劑、護符與資源層數 | 4059, 60974 |
| 60974 | 額外痕跡機率 (Additional Remnant Chance) | 有5%機率額外創造一道痕跡〔套用數值〕 (5% chance to create an additional Remnant) | 主題 藥劑、護符與資源層數 | 1506, 42339 |
| 22682 | 額外法術投射物 (Additional Spell Projectiles) | 6% chance for Spell Skills to fire 2 additional Projectiles〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 51565, 65310 |
| 25827 | 額外法術投射物 (Additional Spell Projectiles) | 4% chance for Spell Skills to fire 2 additional Projectiles〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 41029, 55241 |
| 27662 | 額外法術投射物 (Additional Spell Projectiles) | 6% chance for Spell Skills to fire 2 additional Projectiles〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 38614 |
| 44201 | 額外法術投射物 (Additional Spell Projectiles) | 6% chance for Spell Skills to fire 2 additional Projectiles〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 38614 |
| 51565 | 額外法術投射物 (Additional Spell Projectiles) | 6% chance for Spell Skills to fire 2 additional Projectiles〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 2335, 22682 |
| 55241 | 額外法術投射物 (Additional Spell Projectiles) | 4% chance for Spell Skills to fire 2 additional Projectiles〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 25827, 38614 |
| 65310 | 額外法術投射物 (Additional Spell Projectiles) | 6% chance for Spell Skills to fire 2 additional Projectiles〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 22682, 35564 |
| 15738 | Aftershock Chance〔繁中待核對〕 | 5% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 12418, 52403 |
| 40539 | Aftershock Chance〔繁中待核對〕 | 5% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 50444, 56959 |
| 50444 | Aftershock Chance〔繁中待核對〕 | 5% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 38345, 40539 |
| 52403 | Aftershock Chance〔繁中待核對〕 | 5% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 15738, 26278 |
| 11882 | 異常狀態機率 (Ailment Chance) | 造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments) | 主題 中毒、流血與其他異常 | 42460, 63888 |
| 13783 | 異常狀態機率 (Ailment Chance) | 造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments) | Huntress：命中 (Accuracy)／增加8%命中值〔套用數值〕 (8% increased Accuracy Rating)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、中毒、流血與其他異常 | 28992, 30695 |
| 15838 | 異常狀態機率 (Ailment Chance) | 造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments) | 主題 中毒、流血與其他異常 | 15969, 33242 |
| 19808 | 異常狀態機率 (Ailment Chance) | 造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments) | Huntress：命中 (Accuracy)／增加8%命中值〔套用數值〕 (8% increased Accuracy Rating)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、中毒、流血與其他異常 | 30695, 60505 |
| 29328 | 異常狀態機率 (Ailment Chance) | 造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments) | Duelist：異常狀態機率 (Ailment Chance)／造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments)<br>Mercenary：異常狀態機率 (Ailment Chance)／造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments)<br>旗標 isSwitchable<br>主題 中毒、流血與其他異常 | 43201, 56910 |
| 33242 | 異常狀態機率 (Ailment Chance) | 造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments) | 主題 中毒、流血與其他異常 | 15838, 48581 |
| 37450 | 異常狀態機率 (Ailment Chance) | 造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments) | Duelist：異常狀態機率 (Ailment Chance)／造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments)<br>Mercenary：異常狀態機率 (Ailment Chance)／造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments)<br>旗標 isSwitchable<br>主題 中毒、流血與其他異常 | 28370, 43383 |
| 42460 | 異常狀態機率 (Ailment Chance) | 造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments) | 主題 中毒、流血與其他異常 | 11882, 46182 |
| 43201 | 異常狀態機率 (Ailment Chance) | 造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments) | Duelist：異常狀態機率 (Ailment Chance)／造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments)<br>Mercenary：異常狀態機率 (Ailment Chance)／造成巽常狀熊的機率增加10% (10% increased chance to inflict Ailments)<br>旗標 isSwitchable<br>主題 中毒、流血與其他異常 | 29328, 43383 |
| 33838 | 異常狀態機率和持續時間 (Ailment Chance and Duration) | 造成巽常狀熊的機率增加6%〔套用數值〕 (6% increased chance to inflict Ailments)<br>增加6%敵人身上的傷害型異常狀態持續時間〔套用數值〕 (6% increased Duration of Damaging Ailments on Enemies) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 46182, 60735, 64747 |
| 64747 | 異常狀態機率和持續時間 (Ailment Chance and Duration) | 造成巽常狀熊的機率增加6%〔套用數值〕 (6% increased chance to inflict Ailments)<br>增加6%敵人身上的傷害型異常狀態持續時間〔套用數值〕 (6% increased Duration of Damaging Ailments on Enemies) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 33838, 51213 |
| 27262 | 異常狀態機率和效果 (Ailment Chance and Effect) | 造成巽常狀熊的機率增加6%〔套用數值〕 (6% increased chance to inflict Ailments)<br>增加6%你所施加之傷害型異常狀態的幅度〔套用數值〕 (6% increased Magnitude of Damaging Ailments you inflict) | 主題 中毒、流血與其他異常 | 17702, 49110 |
| 49110 | 異常狀態機率和效果 (Ailment Chance and Effect) | 造成巽常狀熊的機率增加6%〔套用數值〕 (6% increased chance to inflict Ailments)<br>增加6%你所施加之傷害型異常狀態的幅度〔套用數值〕 (6% increased Magnitude of Damaging Ailments you inflict) | 主題 中毒、流血與其他異常 | 27262, 54746 |
| 54746 | 異常狀態機率和效果 (Ailment Chance and Effect) | 造成巽常狀熊的機率增加6%〔套用數值〕 (6% increased chance to inflict Ailments)<br>增加6%你所施加之傷害型異常狀態的幅度〔套用數值〕 (6% increased Magnitude of Damaging Ailments you inflict) | 主題 中毒、流血與其他異常 | 14343, 49110 |
| 28859 | 異常狀態機率和元素傷害 (Ailment Chance and Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage)<br>造成巽常狀熊的機率增加6%〔套用數值〕 (6% increased chance to inflict Ailments) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 15671, 45382 |
| 45382 | 異常狀態機率和元素傷害 (Ailment Chance and Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage)<br>造成巽常狀熊的機率增加6%〔套用數值〕 (6% increased chance to inflict Ailments) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 28859, 53265 |
| 15839 | 異常狀態持續時間 (Ailment Duration) | 增加10%野獸身上的異常狀態持續時間〔套用數值〕 (10% increased duration of Ailments on Beasts) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 48617, 60085 |
| 13856 | 異常狀態效果 (Ailment Effect) | 增加12%你所施加之異常狀態的幅度〔套用數值〕 (12% increased Magnitude of Ailments you inflict) | 主題 中毒、流血與其他異常 | 18496, 49952 |
| 36298 | 異常狀態效果 (Ailment Effect) | 增加10%你所施加之異常狀態的幅度〔套用數值〕 (10% increased Magnitude of Ailments you inflict) | 主題 中毒、流血與其他異常 | 8510, 40918, 61976 |
| 49952 | 異常狀態效果 (Ailment Effect) | 增加12%你所施加之異常狀態的幅度〔套用數值〕 (12% increased Magnitude of Ailments you inflict) | 主題 中毒、流血與其他異常 | 13856, 18073 |
| 1773 | 異常狀態效果和持續時間 (Ailment Effect and Duration) | 增加5%你所施加之異常狀態的幅度〔套用數值〕 (5% increased Magnitude of Ailments you inflict)<br>增加5%敵人身上的傷害型異常狀態持續時間〔套用數值〕 (5% increased Duration of Damaging Ailments on Enemies) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 40918, 51213 |
| 40918 | 異常狀態效果和持續時間 (Ailment Effect and Duration) | 增加5%你所施加之異常狀態的幅度〔套用數值〕 (5% increased Magnitude of Ailments you inflict)<br>增加5%敵人身上的傷害型異常狀態持續時間〔套用數值〕 (5% increased Duration of Damaging Ailments on Enemies) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 1773, 36298 |
| 12174 | 異常狀態幅度 (Ailment Magnitude) | 增加10%你所施加之異常狀態的幅度〔套用數值〕 (10% increased Magnitude of Ailments you inflict) | 主題 中毒、流血與其他異常 | 18864, 49485 |
| 18864 | 異常狀態幅度 (Ailment Magnitude) | 增加10%你所施加之異常狀態的幅度〔套用數值〕 (10% increased Magnitude of Ailments you inflict) | 主題 中毒、流血與其他異常 | 2745, 12174 |
| 9112 | 異常狀態門檻 (Ailment Threshold) | 增加25%元素異常狀態門檻〔套用數值〕 (25% increased Elemental Ailment Threshold) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 41538, 44612, 55598 |
| 9825 | 異常狀態門檻 (Ailment Threshold) | 增加10% 暈眩門檻〔套用數值〕 (10% increased Stun Threshold)<br>增加10%元素異常狀態門檻〔套用數值〕 (10% increased Elemental Ailment Threshold) | 主題 防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常 | 934, 21755 |
| 12526 | 異常狀態門檻 (Ailment Threshold) | 增加10% 暈眩門檻〔套用數值〕 (10% increased Stun Threshold)<br>增加10%元素異常狀態門檻〔套用數值〕 (10% increased Elemental Ailment Threshold) | 主題 防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常 | 934, 15182 |
| 30463 | 異常狀態門檻 (Ailment Threshold) | 增加15%元素異常狀態門檻〔套用數值〕 (15% increased Elemental Ailment Threshold) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 9968, 12998, 38678, 58971 |
| 38678 | 異常狀態門檻 (Ailment Threshold) | 增加15%元素異常狀態門檻〔套用數值〕 (15% increased Elemental Ailment Threshold) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 9968, 30463, 43044, 58971, 60464 |
| 41538 | 異常狀態門檻 (Ailment Threshold) | 增加15%元素異常狀態門檻〔套用數值〕 (15% increased Elemental Ailment Threshold) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 9112, 15644, 30047 |
| 55598 | 異常狀態門檻 (Ailment Threshold) | 增加15%元素異常狀態門檻〔套用數值〕 (15% increased Elemental Ailment Threshold) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 9112, 15644, 28050 |
| 58971 | 異常狀態門檻 (Ailment Threshold) | 增加15%元素異常狀態門檻〔套用數值〕 (15% increased Elemental Ailment Threshold) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 12998, 30463, 38678, 60464 |
| 10041 | 異常狀態門檻和盟友抗性 (Ailment Threshold and Companion Resistance) | 增加8%元素異常狀態門檻〔套用數值〕 (8% increased Elemental Ailment Threshold)<br>Companions have +12% to all Elemental Resistances〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 17600, 32799 |
| 23961 | 異常狀態門檻和盟友抗性 (Ailment Threshold and Companion Resistance) | 增加8%元素異常狀態門檻〔套用數值〕 (8% increased Elemental Ailment Threshold)<br>Companions have +12% to all Elemental Resistances〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 8791, 32799 |
| 63246 | 異常狀態門檻和盟友抗性 (Ailment Threshold and Companion Resistance) | 增加8%元素異常狀態門檻〔套用數值〕 (8% increased Elemental Ailment Threshold)<br>Companions have +12% to all Elemental Resistances〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 33585, 34702 |
| 33045 | 異常狀態門檻和你身上的緩速效果 (Ailment Threshold and Slow Effect on You) | 增加10%元素異常狀態門檻〔套用數值〕 (10% increased Elemental Ailment Threshold)<br>減少5%你身上的減益效果緩速程度〔套用數值〕 (5% reduced Slowing Potency of Debuffs on You) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 39710, 62303 |
| 62303 | 異常狀態門檻和你身上的緩速效果 (Ailment Threshold and Slow Effect on You) | 增加10%元素異常狀態門檻〔套用數值〕 (10% increased Elemental Ailment Threshold)<br>減少5%你身上的減益效果緩速程度〔套用數值〕 (5% reduced Slowing Potency of Debuffs on You) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 33045, 59938 |
| 59798 | 能量護盾的異常狀態門檻 (Ailment Threshold from Energy Shield) | Add 12% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 5335, 17602 |
| 364 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 2847, 6287, 49285, 57816 |
| 3685 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 32151, 44983 |
| 10273 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 45272, 49696 |
| 21205 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 42280, 44176 |
| 24511 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 16618, 49696 |
| 34813 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 472, 2847, 7218, 62505 |
| 42280 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 21205, 45272 |
| 44176 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 21205, 57047 |
| 44983 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 3685, 55700 |
| 45272 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 2847, 10273, 42280 |
| 49696 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 10273, 24511 |
| 55700 | 全部能力值 (All Attributes) | +3 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | 44983, 54099 |
| 13108 | 友方攻擊和施法速度 (Ally Attack and Cast Speed) | 減少3%技能速度〔套用數值〕 (3% reduced Skill Speed)<br>處於你存在範圍中的友方增加6% 攻擊速度〔套用數值〕 (Allies in your Presence have 6% increased Attack Speed)<br>處於你存在範圍中的友方增加6% 施放速度〔套用數值〕 (Allies in your Presence have 6% increased Cast Speed) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度、攻擊、武器與投射物 | 37778, 49543 |
| 49543 | 友方攻擊和施法速度 (Ally Attack and Cast Speed) | 減少3%技能速度〔套用數值〕 (3% reduced Skill Speed)<br>處於你存在範圍中的友方增加6% 攻擊速度〔套用數值〕 (Allies in your Presence have 6% increased Attack Speed)<br>處於你存在範圍中的友方增加6% 施放速度〔套用數值〕 (Allies in your Presence have 6% increased Cast Speed) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度、攻擊、武器與投射物 | 13108, 63243 |
| 45586 | 友方攻擊傷害 (Ally Attack Damage) | 增加16%處於你存在範圍中的友方所造成的傷害〔套用數值〕 (Allies in your Presence deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 10305, 14761 |
| 48160 | 友方傷害 (Ally Damage) | 增加20%處於你存在範圍中的友方所造成的傷害〔套用數值〕 (Allies in your Presence deal 20% increased Damage)<br>減少 10% 傷害 (10% reduced Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 37778, 63243 |
| 63243 | 友方傷害 (Ally Damage) | 增加20%處於你存在範圍中的友方所造成的傷害〔套用數值〕 (Allies in your Presence deal 20% increased Damage)<br>減少 10% 傷害 (10% reduced Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 20115, 48160, 49543 |
| 52630 | Ambush Critical Damage〔繁中待核對〕 | Opening Blows have 30% increased Critical Damage Bonus〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 28371, 61800 |
| 61800 | Ambush Critical Damage〔繁中待核對〕 | Opening Blows have 30% increased Critical Damage Bonus〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 29527, 52630 |
| 535 | Ambush Damage〔繁中待核對〕 | 15% increased Damage with Ambushing Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 20677, 34621 |
| 2024 | Ambush Damage〔繁中待核對〕 | 15% increased Damage with Ambushing Skills〔繁中待核對〕 | 解鎖資料 nodes={ [1]=10451 }<br>主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 35965, 49819 |
| 2802 | Ambush Damage〔繁中待核對〕 | 15% increased Damage with Ambushing Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 162, 60184 |
| 4346 | Ambush Damage〔繁中待核對〕 | 15% increased Damage with Ambushing Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 4519, 20236, 20677 |
| 4519 | Ambush Damage〔繁中待核對〕 | 15% increased Damage with Ambushing Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 4346, 13724 |
| 9782 | Ambush Damage〔繁中待核對〕 | 15% increased Damage with Ambushing Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 20677, 28021 |
| 27955 | Ambush Damage〔繁中待核對〕 | 15% increased Damage with Ambushing Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 24647, 32654, 51477 |
| 35965 | Ambush Damage〔繁中待核對〕 | 15% increased Damage with Ambushing Skills〔繁中待核對〕 | 解鎖資料 nodes={ [1]=10451 }<br>主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 2024, 10451, 20445 |
| 51477 | Ambush Damage〔繁中待核對〕 | 15% increased Damage with Ambushing Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 27955, 44914 |
| 60184 | Ambush Damage〔繁中待核對〕 | 15% increased Damage with Ambushing Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 2802, 50587, 57821 |
| 162 | Ambush Damage and Maximum Darkness〔繁中待核對〕 | 8% increased Damage with Ambushing Skills〔繁中待核對〕<br>+2 to Maximum Darkness〔繁中待核對〕 | 主題 暴擊與傷害條件、藥劑、護符與資源層數、陷阱、擲彈、潛行與伏擊 | 2802, 47569, 50587 |
| 32654 | Ambush Immobilisation Buildup〔繁中待核對〕 | 20% increased Immobilisation Buildup with Ambushing Skills〔繁中待核對〕 | 主題 陷阱、擲彈、潛行與伏擊 | 27955, 44914 |
| 28021 | Ambushing Damage〔繁中待核對〕 | 15% increased Damage with Ambushing Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 3463, 9782, 44420 |
| 18207 | 先祖強化範圍及傷害 (Ancestral Boosted Area and Damage) | 被先祖強化的攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect of Ancestrally Boosted Attacks)<br>被先祖強化的攻擊增加8% 傷害〔套用數值〕 (Ancestrally Boosted Attacks deal 8% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 14511, 53261 |
| 30780 | 先祖強化範圍及傷害 (Ancestral Boosted Area and Damage) | 被先祖強化的攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect of Ancestrally Boosted Attacks)<br>被先祖強化的攻擊增加8% 傷害〔套用數值〕 (Ancestrally Boosted Attacks deal 8% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 5410, 17112, 53261 |
| 53261 | 先祖強化範圍及傷害 (Ancestral Boosted Area and Damage) | 被先祖強化的攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect of Ancestrally Boosted Attacks)<br>被先祖強化的攻擊增加8% 傷害〔套用數值〕 (Ancestrally Boosted Attacks deal 8% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 18207, 30780 |
| 17112 | 先祖強化攻擊傷害及暈眩 (Ancestral Boosted Attack Damage and Stun) | 10% increased Stun Buildup〔繁中待核對〕<br>被先祖強化的攻擊增加16% 傷害〔套用數值〕 (Ancestrally Boosted Attacks deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 4331, 30780, 64900 |
| 54999 | 先祖強化攻擊傷害及暈眩 (Ancestral Boosted Attack Damage and Stun) | 10% increased Stun Buildup〔繁中待核對〕<br>被先祖強化的攻擊增加16% 傷害〔套用數值〕 (Ancestrally Boosted Attacks deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 14511, 64900 |
| 64900 | 先祖強化攻擊傷害及暈眩 (Ancestral Boosted Attack Damage and Stun) | 10% increased Stun Buildup〔繁中待核對〕<br>被先祖強化的攻擊增加16% 傷害〔套用數值〕 (Ancestrally Boosted Attacks deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 17112, 54999 |
| 2336 | 秘能波動效果 (Arcane Surge Effect) | 增加你身上秘能波動15% 效果〔套用數值〕 (15% increased effect of Arcane Surge on you) | — | 20499, 63402 |
| 15628 | 秘能波動效果 (Arcane Surge Effect) | 增加你身上秘能波動15% 效果〔套用數值〕 (15% increased effect of Arcane Surge on you) | — | 27626, 36880 |
| 20499 | 秘能波動效果 (Arcane Surge Effect) | 增加你身上秘能波動15% 效果〔套用數值〕 (15% increased effect of Arcane Surge on you) | — | 2336, 28002, 34327 |
| 36880 | 秘能波動效果 (Arcane Surge Effect) | 增加你身上秘能波動15% 效果〔套用數值〕 (15% increased effect of Arcane Surge on you) | — | 15628, 43036 |
| 63402 | 秘能波動效果 (Arcane Surge Effect) | 增加你身上秘能波動15% 效果〔套用數值〕 (15% increased effect of Arcane Surge on you) | — | 2336, 29881 |
| 11572 | 秘能波動效果和生命回復 (Arcane Surge Effect and Life Regeneration) | 增加 5% 生命回復率 (5% increased Life Regeneration rate)<br>增加你身上秘能波動 10% 效果 (10% increased effect of Arcane Surge on you) | 主題 生命與回復 | 23825, 32923 |
| 32923 | 秘能波動效果和生命回復 (Arcane Surge Effect and Life Regeneration) | 增加 5% 生命回復率 (5% increased Life Regeneration rate)<br>增加你身上秘能波動 10% 效果 (10% increased effect of Arcane Surge on you) | 主題 生命與回復 | 11572, 58215 |
| 2244 | 暴擊時秘能波動 (Arcane Surge on Critical Hit) | 當你暴撃時，有 5% 機率獲得秘能波動 (5% chance to Gain Arcane Surge when you deal a Critical Hit) | 主題 暴擊與傷害條件 | 43036, 54067 |
| 54067 | 暴擊時秘能波動 (Arcane Surge on Critical Hit) | 當你暴撃時，有 5% 機率獲得秘能波動 (5% chance to Gain Arcane Surge when you deal a Critical Hit) | 主題 暴擊與傷害條件 | 2244, 27626 |
| 32078 | 秘能波動法術傷害 (Arcane Surge Spell Damage) | 擁有【秘術增強】時法術傷害增加15%〔套用數值〕 (15% increased Spell Damage while you have Arcane Surge) | 主題 法術、元素與穿透、暴擊與傷害條件 | 16940, 34327 |
| 34327 | 秘能波動法術傷害 (Arcane Surge Spell Damage) | 擁有【秘術增強】時法術傷害增加15%〔套用數值〕 (15% increased Spell Damage while you have Arcane Surge) | 主題 法術、元素與穿透、暴擊與傷害條件 | 20499, 32078 |
| 17061 | 統治者延遲 (Archon Delay) | 統治者增益效果恢復期加快10%〔套用數值〕 (Archon recovery period expires 10% faster) | 主題 生命與回復 | 28092, 31773 |
| 28092 | 統治者延遲 (Archon Delay) | 統治者增益效果恢復期加快10%〔套用數值〕 (Archon recovery period expires 10% faster) | 主題 生命與回復 | 17061, 43842, 44344 |
| 5695 | 統治者持續時間 (Archon Duration) | 增加15% 統治者持續時間〔套用數值〕 (15% increased Archon Buff duration) | 主題 冷卻、範圍、持續時間與觸發 | 32309, 43842, 50104 |
| 32309 | 統治者持續時間 (Archon Duration) | 增加15% 統治者持續時間〔套用數值〕 (15% increased Archon Buff duration) | 主題 冷卻、範圍、持續時間與觸發 | 5695, 59070 |
| 40929 | 統治者持續時間 (Archon Duration) | 增加15% 統治者持續時間〔套用數值〕 (15% increased Archon Buff duration) | 主題 冷卻、範圍、持續時間與觸發 | 43633, 56844 |
| 56844 | 統治者持續時間 (Archon Duration) | 增加15% 統治者持續時間〔套用數值〕 (15% increased Archon Buff duration) | 主題 冷卻、範圍、持續時間與觸發 | 40313, 40929 |
| 23436 | 執政官持續時間和暴擊傷害 (Archon Duration and Critical Damage) | 增加10%暴擊傷害加成〔套用數值〕 (10% increased Critical Damage Bonus)<br>增加10% 統治者持續時間〔套用數值〕 (10% increased Archon Buff duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 26300, 29197 |
| 26300 | 執政官持續時間和暴擊傷害 (Archon Duration and Critical Damage) | 增加10%暴擊傷害加成〔套用數值〕 (10% increased Critical Damage Bonus)<br>增加10% 統治者持續時間〔套用數值〕 (10% increased Archon Buff duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 21568, 23436 |
| 29197 | 執政官持續時間和暴擊傷害 (Archon Duration and Critical Damage) | 增加10%暴擊傷害加成〔套用數值〕 (10% increased Critical Damage Bonus)<br>增加10% 統治者持續時間〔套用數值〕 (10% increased Archon Buff duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 11428, 23436 |
| 43842 | 統治者效果 (Archon Effect) | 增加10%你的統治者增益效果〔套用數值〕 (10% increased effect of Archon Buffs on you) | — | 5695, 28092 |
| 45333 | 統治者效果 (Archon Effect) | 增加15%你的統治者增益效果〔套用數值〕 (15% increased effect of Archon Buffs on you) | — | 26926, 59781 |
| 50535 | 統治者效果 (Archon Effect) | 增加15%你的統治者增益效果〔套用數值〕 (15% increased effect of Archon Buffs on you) | — | 10612, 42045 |
| 51234 | 統治者效果 (Archon Effect) | 增加15%你的統治者增益效果〔套用數值〕 (15% increased effect of Archon Buffs on you) | — | 15991, 27434 |
| 55938 | 統治者效果 (Archon Effect) | 增加10%你的統治者增益效果〔套用數值〕 (10% increased effect of Archon Buffs on you) | — | 41394, 58363 |
| 58363 | 統治者效果 (Archon Effect) | 增加10%你的統治者增益效果〔套用數值〕 (10% increased effect of Archon Buffs on you) | — | 40313, 55938 |
| 40313 | 統治者效果及持續時間 (Archon Effect and Duration) | 增加8% 統治者持續時間〔套用數值〕 (8% increased Archon Buff duration)<br>增加5%你的統治者增益效果〔套用數值〕 (5% increased effect of Archon Buffs on you) | 主題 冷卻、範圍、持續時間與觸發 | 3251, 56844, 58363 |
| 9018 | 範圍和存在範圍 (Area and Presence) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect)<br>減少 3% 範圍效果 (3% reduced Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 35918, 48614 |
| 23364 | 範圍和存在範圍 (Area and Presence) | 增加9%存在範圍的效果範圍〔套用數值〕 (9% increased Presence Area of Effect)<br>增加 3% 範圍效果 (3% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 33781, 48614, 50423 |
| 33781 | 範圍和存在範圍 (Area and Presence) | 減少15%存在範圍的效果範圍〔套用數值〕 (15% reduced Presence Area of Effect)<br>增加 6% 範圍效果 (6% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 23364, 65493 |
| 48614 | 範圍和存在範圍 (Area and Presence) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect)<br>減少 3% 範圍效果 (3% reduced Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 9018, 23364 |
| 65493 | 範圍和存在範圍 (Area and Presence) | 減少15%存在範圍的效果範圍〔套用數值〕 (15% reduced Presence Area of Effect)<br>增加 6% 範圍效果 (6% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 33781, 43854 |
| 1170 | 範圍傷害 (Area Damage) | 增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 41126, 53785, 58295 |
| 3980 | 範圍傷害 (Area Damage) | 增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 1466, 55058 |
| 3999 | 範圍傷害 (Area Damage) | 增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 4577, 36522, 37665, 57863, 59480 |
| 9918 | 範圍傷害 (Area Damage) | 增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 16626, 41126, 53089 |
| 19277 | 範圍傷害 (Area Damage) | 法術範圍傷害增加10%〔套用數值〕 (10% increased Spell Area Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 10029, 44783 |
| 20645 | 範圍傷害 (Area Damage) | 增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage) | Warrior：範圍傷害 (Area Damage)／增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 59767, 64284 |
| 36737 | 範圍傷害 (Area Damage) | 增加 10% 範圍傷害 (10% increased Area Damage) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 7542, 61362 |
| 41126 | 範圍傷害 (Area Damage) | 增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 1170, 9918, 64443 |
| 44783 | 範圍傷害 (Area Damage) | 法術範圍傷害增加10%〔套用數值〕 (10% increased Spell Area Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 19277, 22949 |
| 53443 | 範圍傷害 (Area Damage) | 增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage) | Warrior：範圍傷害 (Area Damage)／增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 5710, 59767 |
| 57405 | 範圍傷害 (Area Damage) | 增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 5642, 64807 |
| 59480 | 範圍傷害 (Area Damage) | 增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 3999, 9737, 54818 |
| 61362 | 範圍傷害 (Area Damage) | 增加 10% 範圍傷害 (10% increased Area Damage) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 15913, 36737 |
| 37665 | 範圍傷害和護甲破壞 (Area Damage and Armour Break) | 增加10%護甲值破壞〔套用數值〕 (Break 10% increased Armour)<br>增加6%攻擊範圍傷害〔套用數值〕 (6% increased Attack Area Damage) | 主題 防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 3999, 35739 |
| 42410 | 範圍傷害和護甲破壞 (Area Damage and Armour Break) | 增加10%護甲值破壞〔套用數值〕 (Break 10% increased Armour)<br>增加6%攻擊範圍傷害〔套用數值〕 (6% increased Attack Area Damage) | 主題 防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 9737, 35739 |
| 12893 | 範圍傷害和盟友影響範圍 (Area Damage and Companion Area of Effect) | 增加6% 範圍傷害〔套用數值〕 (6% increased Area Damage)<br>增加10%盟友的範圍效果〔套用數值〕 (Companions have 10% increased Area of Effect) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 24786, 65167 |
| 65167 | 範圍傷害和盟友影響範圍 (Area Damage and Companion Area of Effect) | 增加6% 範圍傷害〔套用數值〕 (6% increased Area Damage)<br>增加10%盟友的範圍效果〔套用數值〕 (Companions have 10% increased Area of Effect) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 712, 12893 |
| 17517 | 影響範圍 (Area of Effect) | 增加 5% 範圍效果 (5% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 6898, 13233, 17655 |
| 19873 | 影響範圍 (Area of Effect) | 增加 5% 範圍效果 (5% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 13233, 17655, 28950 |
| 28516 | 影響範圍 (Area of Effect) | 增加 6% 範圍效果 (6% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 7542, 32599 |
| 32599 | 影響範圍 (Area of Effect) | 增加 6% 範圍效果 (6% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 15913, 28516 |
| 15913 | 範圍效果和傷害 (Area of Effect and Damage) | 增加 4% 範圍效果 (4% increased Area of Effect)<br>增加 5% 範圍傷害 (5% increased Area Damage) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 32599, 49734, 61362 |
| 35270 | Area with Totem〔繁中待核對〕 | 當你有圖騰時增加8% 範圍效果〔套用數值〕 (8% increased Area of Effect while you have a Totem) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 48294, 54503 |
| 48294 | Area with Totem〔繁中待核對〕 | 當你有圖騰時增加8% 範圍效果〔套用數值〕 (8% increased Area of Effect while you have a Totem) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 28095, 31927, 35270, 51718 |
| 1887 | 護甲 (Armour) | 靜止時增加 30% 護甲 (30% increased Armour while stationary) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷 | 10713, 56174 |
| 1913 | 護甲 (Armour) | +20 點護甲 (+20 to Armour) | Warrior：護甲 (Armour)／+20 點護甲 (+20 to Armour)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 4665, 36709, 38646 |
| 4128 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 21286, 54283, 54811 |
| 6529 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | Warrior：護甲 (Armour)／增加15%[Armour\|護甲值] (15% increased Armour)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 5710, 32416 |
| 7716 | 護甲 (Armour) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+5% of Armour also applies to Elemental Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 11786, 62498 |
| 9163 | 護甲 (Armour) | 增加18%[Armour\|護甲值] (18% increased Armour) | 主題 防禦、抗性與承傷 | 10362, 44952 |
| 10362 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 6153, 9163, 10830, 52659, 59777 |
| 10713 | 護甲 (Armour) | 靜止時增加 30% 護甲 (30% increased Armour while stationary) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷 | 1887, 16615 |
| 10830 | 護甲 (Armour) | 增加18%[Armour\|護甲值] (18% increased Armour) | 主題 防禦、抗性與承傷 | 10362, 59589 |
| 11786 | 護甲 (Armour) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+5% of Armour also applies to Elemental Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 7716, 29447 |
| 13293 | 護甲 (Armour) | 若你近期沒有被擊中，增加20% 護甲〔套用數值〕 (20% increased Armour if you haven't been Hit Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 30457, 60274 |
| 13942 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 18186, 65023 |
| 18186 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 13942, 46475 |
| 21286 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 4128, 45992 |
| 26324 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 27950, 46023, 54283 |
| 26532 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 36629, 41657, 46023 |
| 27726 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | Warrior：護甲 (Armour)／增加15%[Armour\|護甲值] (15% increased Armour)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 7721, 32416 |
| 29447 | 護甲 (Armour) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+5% of Armour also applies to Elemental Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 11786, 18157 |
| 30457 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 13293, 18448, 54416 |
| 38646 | 護甲 (Armour) | +20 點護甲 (+20 to Armour) | Warrior：護甲 (Armour)／+20 點護甲 (+20 to Armour)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 1913, 23570, 47175 |
| 41657 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 26532, 45992 |
| 45992 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 17029, 21286, 41657, 60620 |
| 46023 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 26324, 26532 |
| 54283 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 4128, 26324 |
| 54416 | 護甲 (Armour) | 若你近期有擊中，增加20% 護甲〔套用數值〕 (20% increased Armour if you have been Hit Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 30457, 60274 |
| 56174 | 護甲 (Armour) | 靜止時增加 30% 護甲 (30% increased Armour while stationary) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷 | 1887, 28201 |
| 60274 | 護甲 (Armour) | 增加15%[Armour\|護甲值] (15% increased Armour) | 主題 防禦、抗性與承傷 | 13293, 19236, 54416 |
| 23797 | 護甲值也會套用至閃電傷害 (Armour and  Applies to Lightning Damage) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+10% of Armour also applies to Lightning Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 31370, 41147 |
| 31370 | 護甲值也會套用至閃電傷害 (Armour and  Applies to Lightning Damage) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+10% of Armour also applies to Lightning Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 23797, 32448 |
| 41147 | 護甲值也會套用至閃電傷害 (Armour and  Applies to Lightning Damage) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+10% of Armour also applies to Lightning Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 3446, 23797 |
| 19820 | 護甲值也會套用至冰冷傷害 (Armour and Applies to Cold Damage) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+10% of Armour also applies to Cold Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 5686, 25315 |
| 25315 | 護甲值也會套用至冰冷傷害 (Armour and Applies to Cold Damage) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+10% of Armour also applies to Cold Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 19820, 25591 |
| 25591 | 護甲值也會套用至冰冷傷害 (Armour and Applies to Cold Damage) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+10% of Armour also applies to Cold Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 4527, 25315 |
| 14655 | 護甲值也會套用至火焰傷害 (Armour and Applies to Fire Damage) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+10% of Armour also applies to Fire Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 372, 34090 |
| 34090 | 護甲值也會套用至火焰傷害 (Armour and Applies to Fire Damage) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+10% of Armour also applies to Fire Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 14655, 64870 |
| 64870 | 護甲值也會套用至火焰傷害 (Armour and Applies to Fire Damage) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+10% of Armour also applies to Fire Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 27439, 34090 |
| 28201 | 護甲和格擋機率 (Armour and Block Chance) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance)<br>靜止時，增加15% 護甲值〔套用數值〕 (15% increased Armour while stationary) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷 | 10636, 29611, 56174 |
| 506 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 6416, 64357 |
| 6416 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 506, 51821 |
| 10452 | 護甲和能量護盾 (Armour and Energy Shield) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>增加 10% 最大能量護盾 (10% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 1878, 31238, 44213 |
| 10635 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 31724, 51183 |
| 10824 | 護甲和能量護盾 (Armour and Energy Shield) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 25648, 49734 |
| 12777 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 28950, 32597 |
| 13855 | 護甲和能量護盾 (Armour and Energy Shield) | +10 護甲 (+10 to Armour)<br>+5最大能量護盾〔套用數值〕 (+5 to maximum Energy Shield) | 主題 防禦、抗性與承傷 | 50626, 54708, 61525, 64370 |
| 14342 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 23940, 49256 |
| 14439 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 5728, 49256 |
| 21081 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 25745, 38856 |
| 25648 | 護甲和能量護盾 (Armour and Energy Shield) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 10824, 45736, 58894 |
| 25745 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 21081, 31890 |
| 26592 | 護甲和能量護盾 (Armour and Energy Shield) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 15825, 43077, 58894 |
| 31290 | 護甲和能量護盾 (Armour and Energy Shield) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 32474, 32764, 37609, 60332 |
| 31890 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 25745, 38827 |
| 32597 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 12777, 50626 |
| 32764 | 護甲和能量護盾 (Armour and Energy Shield) | +8% of Armour also applies to Elemental Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 21213, 31290, 37609 |
| 37609 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 21213, 31290, 32764, 60332 |
| 38827 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 1546, 31890 |
| 43077 | 護甲和能量護盾 (Armour and Energy Shield) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 26592, 43250, 60234 |
| 45736 | 護甲和能量護盾 (Armour and Energy Shield) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 15825, 25648 |
| 49256 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 14342, 14439, 55888 |
| 50626 | 護甲和能量護盾 (Armour and Energy Shield) | +10 護甲 (+10 to Armour)<br>+5最大能量護盾〔套用數值〕 (+5 to maximum Energy Shield) | 主題 防禦、抗性與承傷 | 13855, 32597 |
| 51183 | 護甲和能量護盾 (Armour and Energy Shield) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>增加 10% 最大能量護盾 (10% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 10635, 45301, 51052 |
| 55888 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 440, 18746, 32474, 49256 |
| 60332 | 護甲和能量護盾 (Armour and Energy Shield) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 21213, 31290, 37609 |
| 64357 | 護甲和能量護盾 (Armour and Energy Shield) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 506, 50062 |
| 869 | 護甲和能量護盾延遲 (Armour and Energy Shield Delay) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 18959, 44213 |
| 44213 | 護甲和能量護盾延遲 (Armour and Energy Shield Delay) | 增加12%[Armour\|護甲值] (12% increased Armour)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 869, 10452 |
| 1019 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 21274, 21438, 45037 |
| 1221 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 35743, 59281, 62237 |
| 6626 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 32354, 46475 |
| 7390 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 17150, 23888 |
| 11311 | 護甲和閃避 (Armour and Evasion) | +10 護甲 (+10 to Armour)<br>+8點閃避值〔套用數值〕 (+8 to Evasion Rating) | Duelist：護甲和閃避 (Armour and Evasion)／+10 護甲 (+10 to Armour)<br>+8點閃避值〔套用數值〕 (+8 to Evasion Rating)<br>Mercenary：護甲和閃避 (Armour and Evasion)／+10 護甲 (+10 to Armour)<br>+8點閃避值〔套用數值〕 (+8 to Evasion Rating)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 38057, 59779 |
| 14394 | 護甲和閃避 (Armour and Evasion) | +2% 閃電抗性〔套用數值〕 (+2% to Lightning Resistance)<br>增加8% 護甲值和閃避值〔套用數值〕 (8% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 35743, 59281 |
| 21438 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 1019, 10998 |
| 23888 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 7390, 29399, 54099 |
| 24009 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 16744, 21755, 34433 |
| 24256 | 護甲和閃避 (Armour and Evasion) | 增加 10% 閃避值 (10% increased Evasion Rating)<br>+5% of Armour also applies to Elemental Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 26648, 63541 |
| 28693 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 45969, 49280 |
| 29399 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 23888, 51446 |
| 34061 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | Duelist：護甲和閃避 (Armour and Evasion)／增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating)<br>Mercenary：護甲和閃避 (Armour and Evasion)／增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 38057, 52442, 56910 |
| 34433 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 24009, 32354 |
| 36170 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 7628, 49280, 53853 |
| 38057 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | Duelist：護甲和閃避 (Armour and Evasion)／增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating)<br>Mercenary：護甲和閃避 (Armour and Evasion)／增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 11311, 34061 |
| 38779 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | Duelist：暈眩門檻 (Stun Threshold)／增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold)<br>Mercenary：護甲和閃避 (Armour and Evasion)／增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 44605, 44836 |
| 45037 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 1019, 9736 |
| 46475 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 6626, 18186, 51299 |
| 47150 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | Duelist：暈眩門檻 (Stun Threshold)／增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold)<br>Mercenary：護甲和閃避 (Armour and Evasion)／增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 44836, 56910 |
| 49280 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 28693, 36170 |
| 50124 | 護甲和閃避 (Armour and Evasion) | +2% 冰冷抗性〔套用數值〕 (+2% to Cold Resistance)<br>增加8% 護甲值和閃避值〔套用數值〕 (8% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 59281, 62237 |
| 53647 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 17150, 51446 |
| 59281 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 1221, 14394, 50124, 58109 |
| 59779 | 護甲和閃避 (Armour and Evasion) | +10 護甲 (+10 to Armour)<br>+8點閃避值〔套用數值〕 (+8 to Evasion Rating) | Duelist：護甲和閃避 (Armour and Evasion)／+10 護甲 (+10 to Armour)<br>+8點閃避值〔套用數值〕 (+8 to Evasion Rating)<br>Mercenary：護甲和閃避 (Armour and Evasion)／+10 護甲 (+10 to Armour)<br>+8點閃避值〔套用數值〕 (+8 to Evasion Rating)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 97, 11311, 42350, 50986 |
| 61318 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 2843, 9736, 61396 |
| 61396 | 護甲和閃避 (Armour and Evasion) | 增加12% 護甲值和閃避值〔套用數值〕 (12% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷 | 2843, 10998, 61318 |
| 29914 | 遭包圍時的護甲和閃避 (Armour and Evasion while Surrounded) | 被包圍時，增加20%護甲值〔套用數值〕 (20% increased Armour while Surrounded)<br>被包圍時，增加20%閃避值〔套用數值〕 (20% increased Evasion Rating while Surrounded) | 主題 防禦、抗性與承傷 | 46931, 55617 |
| 45585 | 遭包圍時的護甲和閃避 (Armour and Evasion while Surrounded) | 被包圍時，增加20%護甲值〔套用數值〕 (20% increased Armour while Surrounded)<br>被包圍時，增加20%閃避值〔套用數值〕 (20% increased Evasion Rating while Surrounded) | 主題 防禦、抗性與承傷 | 3339, 17825, 37258, 55617 |
| 55617 | 遭包圍時的護甲和閃避 (Armour and Evasion while Surrounded) | 被包圍時，增加20%護甲值〔套用數值〕 (20% increased Armour while Surrounded)<br>被包圍時，增加20%閃避值〔套用數值〕 (20% increased Evasion Rating while Surrounded) | 主題 防禦、抗性與承傷 | 19546, 29914, 45585 |
| 675 | 護甲和身上的緩速效果 (Armour and Slow Effect on You) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>減少5%你身上的減益效果緩速程度〔套用數值〕 (5% reduced Slowing Potency of Debuffs on You) | 主題 防禦、抗性與承傷 | 13489, 32836 |
| 21291 | 護甲和身上的緩速效果 (Armour and Slow Effect on You) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>減少5%你身上的減益效果緩速程度〔套用數值〕 (5% reduced Slowing Potency of Debuffs on You) | 主題 防禦、抗性與承傷 | 32836, 59785 |
| 32836 | 護甲和身上的緩速效果 (Armour and Slow Effect on You) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>減少5%你身上的減益效果緩速程度〔套用數值〕 (5% reduced Slowing Potency of Debuffs on You) | 主題 防禦、抗性與承傷 | 675, 21291 |
| 6872 | 護甲值套用於冰冷傷害擊中 (Armour Applies to Cold Damage Hits) | +15% of Armour also applies to Cold Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 18448, 33939 |
| 33939 | 護甲值套用於冰冷傷害擊中 (Armour Applies to Cold Damage Hits) | +15% of Armour also applies to Cold Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 6872, 62034 |
| 658 | 護甲套用至元素傷害和偏斜 (Armour applies to Elemental Damage and Deflection) | +6% of Armour also applies to Elemental Damage〔繁中待核對〕<br>獲得等同4% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 4% of Evasion Rating) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 1861, 17750 |
| 3191 | 護甲套用至元素傷害和偏斜 (Armour applies to Elemental Damage and Deflection) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 9863, 24736 |
| 17750 | 護甲套用至元素傷害和偏斜 (Armour applies to Elemental Damage and Deflection) | +6% of Armour also applies to Elemental Damage〔繁中待核對〕<br>獲得等同4% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 4% of Evasion Rating) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 658, 61657 |
| 35623 | 護甲套用至元素傷害和偏斜 (Armour applies to Elemental Damage and Deflection) | +4% of Armour also applies to Elemental Damage〔繁中待核對〕<br>獲得等同6% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 6% of Evasion Rating) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 24736, 45808 |
| 45808 | 護甲套用至元素傷害和偏斜 (Armour applies to Elemental Damage and Deflection) | +4% of Armour also applies to Elemental Damage〔繁中待核對〕<br>獲得等同6% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 6% of Evasion Rating) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 35623, 61657 |
| 61657 | 護甲套用至元素傷害和偏斜 (Armour applies to Elemental Damage and Deflection) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 2864, 13279, 17750, 45808 |
| 65324 | 護甲套用至元素傷害和偏斜 (Armour applies to Elemental Damage and Deflection) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 1861, 9863 |
| 32964 | 護甲套用至元素傷害和能量護盾延遲 (Armour Applies to Elemental Damage and Energy Shield Delay) | +6% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快3%〔套用數值〕 (3% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 34617, 46318 |
| 40377 | 護甲套用至元素傷害和能量護盾延遲 (Armour Applies to Elemental Damage and Energy Shield Delay) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 7554, 46318, 46628 |
| 41384 | 護甲套用至元素傷害和能量護盾延遲 (Armour Applies to Elemental Damage and Energy Shield Delay) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 51672, 65509 |
| 46318 | 護甲套用至元素傷害和能量護盾延遲 (Armour Applies to Elemental Damage and Energy Shield Delay) | +6% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快3%〔套用數值〕 (3% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 32964, 40377 |
| 51672 | 護甲套用至元素傷害和能量護盾延遲 (Armour Applies to Elemental Damage and Energy Shield Delay) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 31955, 41384 |
| 65509 | 護甲套用至元素傷害和能量護盾延遲 (Armour Applies to Elemental Damage and Energy Shield Delay) | +5% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 41384, 51821 |
| 55931 | 護甲值套用於火焰傷害擊中 (Armour Applies to Fire Damage Hits) | +15% of Armour also applies to Fire Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 62034, 62313 |
| 62313 | 護甲值套用於火焰傷害擊中 (Armour Applies to Fire Damage Hits) | +15% of Armour also applies to Fire Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 1200, 55931 |
| 4442 | 護甲值套用於閃電傷害擊中 (Armour Applies to Lightning Damage Hits) | +15% of Armour also applies to Lightning Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 59886, 62034 |
| 59886 | 護甲值套用於閃電傷害擊中 (Armour Applies to Lightning Damage Hits) | +15% of Armour also applies to Lightning Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 4442, 23307 |
| 4948 | 護甲破壞 (Armour Break) | 增加20%護甲值破壞〔套用數值〕 (Break 20% increased Armour) | 主題 防禦、抗性與承傷 | 20350, 62785 |
| 12465 | 護甲破壞 (Armour Break) | 增加10%護甲值破壞〔套用數值〕 (Break 10% increased Armour)<br>增加6% 物理傷害〔套用數值〕 (6% increased Physical Damage) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 30040, 58814 |
| 20350 | 護甲破壞 (Armour Break) | 增加20%對完全破甲敵人造成的傷害〔套用數值〕 (20% increased Damage against Enemies with Fully Broken Armour) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 4948, 47006, 51921 |
| 25300 | 護甲破壞 (Armour Break) | 增加20%護甲值破壞〔套用數值〕 (Break 20% increased Armour) | 主題 防禦、抗性與承傷 | 10100, 38066, 61796 |
| 26437 | 護甲破壞 (Armour Break) | 增加20%護甲值破壞〔套用數值〕 (Break 20% increased Armour) | 主題 防禦、抗性與承傷 | 42111, 51129 |
| 28860 | 護甲破壞 (Armour Break) | 增加20%護甲值破壞〔套用數值〕 (Break 20% increased Armour) | 主題 防禦、抗性與承傷 | 14091, 56104 |
| 30040 | 護甲破壞 (Armour Break) | 增加10%護甲值破壞〔套用數值〕 (Break 10% increased Armour)<br>增加6% 物理傷害〔套用數值〕 (6% increased Physical Damage) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 12465, 56016 |
| 42111 | 護甲破壞 (Armour Break) | 增加20%護甲值破壞〔套用數值〕 (Break 20% increased Armour) | 主題 防禦、抗性與承傷 | 21387, 26437, 45227 |
| 45227 | 護甲破壞 (Armour Break) | 增加20%護甲值破壞〔套用數值〕 (Break 20% increased Armour) | 主題 防禦、抗性與承傷 | 22626, 42111 |
| 56104 | 護甲破壞 (Armour Break) | 增加20%護甲值破壞〔套用數值〕 (Break 20% increased Armour) | 主題 防禦、抗性與承傷 | 28860, 42981 |
| 62785 | 護甲破壞 (Armour Break) | 增加20%護甲值破壞〔套用數值〕 (Break 20% increased Armour) | 主題 防禦、抗性與承傷 | 4948, 28542 |
| 65498 | 護甲破壞 (Armour Break) | 增加20%護甲值破壞〔套用數值〕 (Break 20% increased Armour) | 主題 防禦、抗性與承傷 | 7294, 37026 |
| 10286 | 護甲破壞和護甲 (Armour Break and Armour) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>增加15%護甲值破壞〔套用數值〕 (Break 15% increased Armour) | 主題 防禦、抗性與承傷 | 21453, 38066 |
| 38066 | 護甲破壞和護甲 (Armour Break and Armour) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>增加15%護甲值破壞〔套用數值〕 (Break 15% increased Armour) | 主題 防禦、抗性與承傷 | 10286, 25300 |
| 7294 | 護甲破壞和物理傷害 (Armour Break and Physical Damage) | 增加10%護甲值破壞〔套用數值〕 (Break 10% increased Armour)<br>增加6% 物理傷害〔套用數值〕 (6% increased Physical Damage) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 39307, 41017, 65498 |
| 14091 | 護甲破壞和物理傷害 (Armour Break and Physical Damage) | 增加10%護甲值破壞〔套用數值〕 (Break 10% increased Armour)<br>增加6% 物理傷害〔套用數值〕 (6% increased Physical Damage) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 23993, 28860, 36449, 41646 |
| 37026 | 護甲破壞和物理傷害 (Armour Break and Physical Damage) | 增加10%護甲值破壞〔套用數值〕 (Break 10% increased Armour)<br>增加6% 物理傷害〔套用數值〕 (6% increased Physical Damage) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 27513, 39307, 65498 |
| 8260 | 護甲破壞持續時間 (Armour Break Duration) | 增加20%護甲破壞持續時間〔套用數值〕 (20% increased Armour Break Duration) | 主題 防禦、抗性與承傷、冷卻、範圍、持續時間與觸發 | 21453, 61796 |
| 61796 | 護甲破壞持續時間 (Armour Break Duration) | 增加20%護甲破壞持續時間〔套用數值〕 (20% increased Armour Break Duration) | 主題 防禦、抗性與承傷、冷卻、範圍、持續時間與觸發 | 8260, 25300 |
| 26830 | 破甲效果 (Armour Break Effect) | 增加10%護甲值破壞〔套用數值〕 (Break 10% increased Armour)<br>增加6% 物理傷害〔套用數值〕 (6% increased Physical Damage) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 58814 |
| 35594 | 破甲效果 (Armour Break Effect) | 增加10%完全破甲的效果〔套用數值〕 (10% increased effect of Fully Broken Armour) | 主題 防禦、抗性與承傷 | 56016 |
| 43174 | 破甲效果 (Armour Break Effect) | 增加10%完全破甲的效果〔套用數值〕 (10% increased effect of Fully Broken Armour) | 主題 防禦、抗性與承傷 | 28542, 47006 |
| 43964 | 破甲效果 (Armour Break Effect) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 14082, 41645 |
| 47006 | 破甲效果 (Armour Break Effect) | 增加10%完全破甲的效果〔套用數值〕 (10% increased effect of Fully Broken Armour) | 主題 防禦、抗性與承傷 | 20350, 43174 |
| 65149 | 破甲效果 (Armour Break Effect) | 增加10%完全破甲的效果〔套用數值〕 (10% increased effect of Fully Broken Armour) | 主題 防禦、抗性與承傷 | 56016 |
| 19122 | 消耗耐力球時獲得護甲 (Armour if Consumed Endurance Charge) | 20% increased Armour if you've consumed an Endurance Charge in the past 8 seconds〔繁中待核對〕 | 主題 防禦、抗性與承傷、藥劑、護符與資源層數 | 22616, 23062, 28432 |
| 23062 | 消耗耐力球時獲得護甲 (Armour if Consumed Endurance Charge) | 20% increased Armour if you've consumed an Endurance Charge in the past 8 seconds〔繁中待核對〕 | 主題 防禦、抗性與承傷、藥劑、護符與資源層數 | 19122, 28432 |
| 28432 | 消耗耐力球時獲得護甲 (Armour if Consumed Endurance Charge) | 20% increased Armour if you've consumed an Endurance Charge in the past 8 seconds〔繁中待核對〕 | 主題 防禦、抗性與承傷、藥劑、護符與資源層數 | 19122, 20416, 23062 |
| 28589 | 擊中時獲得護甲 (Armour if Hit) | 若你近期有擊中，增加20% 護甲〔套用數值〕 (20% increased Armour if you have been Hit Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 30300, 38670 |
| 38670 | 擊中時獲得護甲 (Armour if Hit) | 若你近期有擊中，增加20% 護甲〔套用數值〕 (20% increased Armour if you have been Hit Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 3188, 28589 |
| 8693 | 流血時護甲 (Armour while Bleeding) | 流血時，增加30% 護甲值〔套用數值〕 (30% increased Armour while Bleeding) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 35393, 53405 |
| 23708 | 流血時護甲 (Armour while Bleeding) | 流血時，增加30% 護甲值〔套用數值〕 (30% increased Armour while Bleeding) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 3896, 35393 |
| 35393 | 流血時護甲 (Armour while Bleeding) | 流血時，增加30% 護甲值〔套用數值〕 (30% increased Armour while Bleeding) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 8693, 23708 |
| 7049 | 遭包圍時的護甲 (Armour while Surrounded) | 被包圍時，增加30%護甲值〔套用數值〕 (30% increased Armour while Surrounded) | 主題 防禦、抗性與承傷 | 22556, 31566 |
| 31566 | 遭包圍時的護甲 (Armour while Surrounded) | 被包圍時，增加30%護甲值〔套用數值〕 (30% increased Armour while Surrounded) | 主題 防禦、抗性與承傷 | 7049, 13279, 24766, 58038 |
| 48935 | 攻擊附加閃電傷害 (Attack Added Lighting Damage) | Adds 1 to 7 Lightning damage to Attacks〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 26291, 61367 |
| 61367 | 攻擊附加閃電傷害 (Attack Added Lighting Damage) | Adds 1 to 7 Lightning damage to Attacks〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 48935, 64239 |
| 3723 | 攻擊和召喚物傷害 (Attack and Minion Damage) | 增加 8% 攻擊傷害 (8% increased Attack Damage)<br>召喚物增加 8% 傷害 (Minions deal 8% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 16413, 17092, 38707 |
| 16413 | 攻擊和召喚物傷害 (Attack and Minion Damage) | 增加 8% 攻擊傷害 (8% increased Attack Damage)<br>召喚物增加 8% 傷害 (Minions deal 8% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 3723, 42660 |
| 511 | 攻擊和法術傷害 (Attack and Spell Damage) | 增加 8% 法術傷害 (8% increased Spell Damage)<br>增加 8% 攻擊傷害 (8% increased Attack Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 38923, 44902, 49734 |
| 29098 | 攻擊和法術傷害 (Attack and Spell Damage) | 增加 8% 法術傷害 (8% increased Spell Damage)<br>增加 8% 攻擊傷害 (8% increased Attack Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 10727, 32549, 43588 |
| 32549 | 攻擊和法術傷害 (Attack and Spell Damage) | 增加 8% 法術傷害 (8% increased Spell Damage)<br>增加 8% 攻擊傷害 (8% increased Attack Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 29098, 32474, 61835 |
| 43588 | 攻擊和法術傷害 (Attack and Spell Damage) | 增加 8% 法術傷害 (8% increased Spell Damage)<br>增加 8% 攻擊傷害 (8% increased Attack Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 29098, 39131, 61835 |
| 44902 | 攻擊和法術傷害 (Attack and Spell Damage) | 增加 8% 法術傷害 (8% increased Spell Damage)<br>增加 8% 攻擊傷害 (8% increased Attack Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 511, 61429 |
| 61429 | 攻擊和法術傷害 (Attack and Spell Damage) | 增加 8% 法術傷害 (8% increased Spell Damage)<br>增加 8% 攻擊傷害 (8% increased Attack Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 38923, 44902, 61404 |
| 61835 | 攻擊和法術傷害 (Attack and Spell Damage) | 增加 8% 法術傷害 (8% increased Spell Damage)<br>增加 8% 攻擊傷害 (8% increased Attack Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 32549, 43588, 56237 |
| 4577 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 3999, 20397 |
| 6952 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 750, 64489 |
| 9352 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 31295, 32071 |
| 9737 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 15590, 24813, 36522, 42410, 59480 |
| 10474 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 52348, 53089, 53785, 64443 |
| 11252 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 25070, 39911 |
| 17584 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | Druid：法術和攻擊傷害 (Spell and Attack Damage)／增加 8% 法術傷害 (8% increased Spell Damage)<br>增加 8% 攻擊傷害 (8% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 6898, 12430 |
| 21142 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 7054, 55829 |
| 24813 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 9737, 20397 |
| 25070 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 11252, 32903, 57821 |
| 25162 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 59785, 64489 |
| 28446 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | Druid：法術和攻擊傷害 (Spell and Attack Damage)／增加 10% 法術傷害 (10% increased Spell Damage)<br>增加 10% 攻擊傷害 (10% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 12430, 50084 |
| 31295 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 9352, 28982 |
| 31991 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 9472, 36070 |
| 32903 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 25070, 25361 |
| 35921 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 5642, 46674 |
| 36070 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 14045, 31991 |
| 36522 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 3999, 9737, 54099 |
| 46674 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 35921, 64807 |
| 53089 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 9918, 10474, 16626 |
| 53785 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 1170, 10474, 23307 |
| 55829 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 1420, 21142 |
| 64489 | 攻擊範圍 (Attack Area) | 攻擊增加6% 效果範圍〔套用數值〕 (6% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 6952, 25162 |
| 24883 | 攻擊範圍和連擊 (Attack Area and Combo) | 攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks)<br>擊中時有5% 機率額外累積一個連擊〔套用數值〕 (5% Chance to build an additional Combo on Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 26211, 44573 |
| 26211 | 攻擊範圍和連擊 (Attack Area and Combo) | 攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks)<br>擊中時有5% 機率額外累積一個連擊〔套用數值〕 (5% Chance to build an additional Combo on Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 24883, 55377 |
| 55377 | 攻擊範圍和連擊 (Attack Area and Combo) | 攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks)<br>擊中時有5% 機率額外累積一個連擊〔套用數值〕 (5% Chance to build an additional Combo on Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 26211, 33463 |
| 31626 | 攻擊範圍和易燃幅度 (Attack Area and Flammability Magnitude) | 增加15%易燃幅度〔套用數值〕 (15% increased Flammability Magnitude)<br>攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 26952, 50516, 58814 |
| 41447 | 攻擊範圍和易燃幅度 (Attack Area and Flammability Magnitude) | 增加15%易燃幅度〔套用數值〕 (15% increased Flammability Magnitude)<br>攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 2814, 13610 |
| 50516 | 攻擊範圍和易燃幅度 (Attack Area and Flammability Magnitude) | 增加15%易燃幅度〔套用數值〕 (15% increased Flammability Magnitude)<br>攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 2814, 31626 |
| 37250 | 攻擊範圍傷害 (Attack Area Damage) | 增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 1420, 47009 |
| 47009 | 攻擊範圍傷害 (Attack Area Damage) | 增加10%攻擊範圍傷害〔套用數值〕 (10% increased Attack Area Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 7054, 37250 |
| 5920 | 攻擊範圍傷害和範圍 (Attack Area Damage and Area) | 增加6%攻擊範圍傷害〔套用數值〕 (6% increased Attack Area Damage)<br>攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 51921, 52574 |
| 7054 | 攻擊範圍傷害和範圍 (Attack Area Damage and Area) | 增加6%攻擊範圍傷害〔套用數值〕 (6% increased Attack Area Damage)<br>攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 17088, 21142, 47009 |
| 19674 | 攻擊範圍傷害和範圍 (Attack Area Damage and Area) | 增加8%攻擊範圍傷害〔套用數值〕 (8% increased Attack Area Damage)<br>攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 41493, 57703 |
| 41493 | 攻擊範圍傷害和範圍 (Attack Area Damage and Area) | 增加8%攻擊範圍傷害〔套用數值〕 (8% increased Attack Area Damage)<br>攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 19674, 50253 |
| 52574 | 攻擊範圍傷害和範圍 (Attack Area Damage and Area) | 增加6%攻擊範圍傷害〔套用數值〕 (6% increased Attack Area Damage)<br>攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 5920, 55478 |
| 55478 | 攻擊範圍傷害和範圍 (Attack Area Damage and Area) | 增加6%攻擊範圍傷害〔套用數值〕 (6% increased Attack Area Damage)<br>攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 16168, 48006, 52574 |
| 64807 | 攻擊範圍傷害和範圍 (Attack Area Damage and Area) | 增加6%攻擊範圍傷害〔套用數值〕 (6% increased Attack Area Damage)<br>攻擊增加4% 效果範圍〔套用數值〕 (4% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 46674, 57405, 59945 |
| 3543 | 攻擊冰冷傷害 (Attack Cold Damage) | 增加12%攻擊冰冷傷害〔套用數值〕 (12% increased Attack Cold Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 27705, 31825 |
| 31825 | 攻擊冰冷傷害 (Attack Cold Damage) | 增加12%攻擊冰冷傷害〔套用數值〕 (12% increased Attack Cold Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 3543, 16142 |
| 8456 | 攻擊冰冷傷害和冰凍累積 (Attack Cold Damage and Freeze Buildup) | 增加8% 冰凍累積〔套用數值〕 (8% increased Freeze Buildup)<br>增加8%攻擊冰冷傷害〔套用數值〕 (8% increased Attack Cold Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 10267, 38329 |
| 10267 | 攻擊冰冷傷害和冰凍累積 (Attack Cold Damage and Freeze Buildup) | 增加8% 冰凍累積〔套用數值〕 (8% increased Freeze Buildup)<br>增加8%攻擊冰冷傷害〔套用數值〕 (8% increased Attack Cold Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 8456, 35696 |
| 61263 | Attack Cost Efficiency〔繁中待核對〕 | 增加5%攻擊消耗效率〔套用數值〕 (5% increased Cost Efficiency of Attacks) | 主題 魔力、精魂與成本、攻擊、武器與投射物 | 4544, 22115 |
| 3436 | 攻擊暴擊傷害 (Attack Critical Damage) | 增加15%攻擊傷害的暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus for Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 32562, 54254 |
| 26176 | 攻擊暴擊傷害 (Attack Critical Damage) | 增加15%攻擊傷害的暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus for Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 43650, 63114 |
| 32562 | 攻擊暴擊傷害 (Attack Critical Damage) | 增加15%攻擊傷害的暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus for Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3436, 19802, 28722 |
| 40097 | 攻擊暴擊傷害 (Attack Critical Damage) | 增加15%攻擊傷害的暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus for Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 54254, 64321 |
| 53386 | 攻擊暴擊傷害 (Attack Critical Damage) | 增加15%攻擊傷害的暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus for Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 43650, 57388 |
| 54254 | 攻擊暴擊傷害 (Attack Critical Damage) | 增加15%攻擊傷害的暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus for Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3436, 40097 |
| 244 | 攻擊傷害 (Attack Damage) | 增加16%對稀有或傳奇敵人的攻擊傷害〔套用數值〕 (16% increased Attack Damage against Rare or Unique Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 52354, 58814, 63731 |
| 7251 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 29270, 44419 |
| 7576 | 攻擊傷害 (Attack Damage) | 增加 8% 攻擊傷害 (8% increased Attack Damage) | Monk：攻擊傷害 (Attack Damage)／增加 8% 攻擊傷害 (8% increased Attack Damage)<br>Shadow：攻擊傷害 (Attack Damage)／增加 8% 攻擊傷害 (8% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 33866, 42857 |
| 10364 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | Monk：攻擊傷害 (Attack Damage)／增加 10% 攻擊傷害 (10% increased Attack Damage)<br>Shadow：攻擊傷害 (Attack Damage)／增加 10% 攻擊傷害 (10% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 42857, 44683, 55342 |
| 10671 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 5740, 23419, 53719 |
| 17101 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 7888, 17724, 25362 |
| 17724 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3640, 17101 |
| 18073 | 攻擊傷害 (Attack Damage) | 增加 12% 攻擊傷害 (12% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 36027, 49952, 63114 |
| 19223 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 21755, 25213, 53166 |
| 21314 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 18818, 50912 |
| 26068 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 37389, 63888 |
| 27910 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 38676, 53938, 64056 |
| 29270 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 7251, 46060 |
| 33866 | 攻擊傷害 (Attack Damage) | 增加 8% 攻擊傷害 (8% increased Attack Damage) | Monk：攻擊傷害 (Attack Damage)／增加 8% 攻擊傷害 (8% increased Attack Damage)<br>Shadow：攻擊傷害 (Attack Damage)／增加 8% 攻擊傷害 (8% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 7576, 49220 |
| 36027 | 攻擊傷害 (Attack Damage) | 增加 12% 攻擊傷害 (12% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 18073, 45090 |
| 36478 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 32194, 43014, 48714 |
| 36576 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 13799, 25055, 54984 |
| 37389 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 26068, 28061, 37644 |
| 37691 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 9050, 42750, 56453 |
| 38676 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 27910, 56045 |
| 42750 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 9050, 17088, 37691, 50635 |
| 42857 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | Monk：攻擊傷害 (Attack Damage)／增加 10% 攻擊傷害 (10% increased Attack Damage)<br>Shadow：攻擊傷害 (Attack Damage)／增加 10% 攻擊傷害 (10% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 7576, 10364, 20024 |
| 43014 | 攻擊傷害 (Attack Damage) | 增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage)<br>增加8%禁錮累積〔套用數值〕 (8% increased Immobilisation Buildup) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 34308, 36478 |
| 45012 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 8246, 41017, 64462 |
| 45090 | 攻擊傷害 (Attack Damage) | 增加 12% 攻擊傷害 (12% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 18505, 36027 |
| 46782 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 21746, 53698 |
| 52354 | 攻擊傷害 (Attack Damage) | 增加16%對稀有或傳奇敵人的攻擊傷害〔套用數值〕 (16% increased Attack Damage against Rare or Unique Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 244, 41171 |
| 53698 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 20916, 46782 |
| 53938 | 攻擊傷害 (Attack Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 27910, 36931 |
| 63731 | 攻擊傷害 (Attack Damage) | 增加16%對稀有或傳奇敵人的攻擊傷害〔套用數值〕 (16% increased Attack Damage against Rare or Unique Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 244, 37767 |
| 10576 | Attack Damage against Bleeding Enemies〔繁中待核對〕 | 增加對流血中敵人12% 攻擊傷害〔套用數值〕 (12% increased Attack Damage against Bleeding Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 58644, 58848 |
| 19796 | Attack Damage against Bleeding Enemies〔繁中待核對〕 | 增加對流血中敵人12% 攻擊傷害〔套用數值〕 (12% increased Attack Damage against Bleeding Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 18308, 21627, 55066 |
| 55066 | Attack Damage against Bleeding Enemies〔繁中待核對〕 | 增加對流血中敵人12% 攻擊傷害〔套用數值〕 (12% increased Attack Damage against Bleeding Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 19129, 19796, 21721 |
| 58644 | Attack Damage against Bleeding Enemies〔繁中待核對〕 | 增加對流血中敵人12% 攻擊傷害〔套用數值〕 (12% increased Attack Damage against Bleeding Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 10576, 42714 |
| 58848 | Attack Damage against Bleeding Enemies〔繁中待核對〕 | 增加對流血中敵人12% 攻擊傷害〔套用數值〕 (12% increased Attack Damage against Bleeding Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 10576, 22962, 24786, 30657 |
| 24525 | Attack Damage against Maimed Enemies〔繁中待核對〕 | 對癱瘓的敵人增加15% 攻擊傷害〔套用數值〕 (15% increased Attack Damage against Maimed Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 56270, 63086 |
| 56270 | Attack Damage against Maimed Enemies〔繁中待核對〕 | 對癱瘓的敵人增加15% 攻擊傷害〔套用數值〕 (15% increased Attack Damage against Maimed Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 24525, 57517 |
| 5800 | 攻擊傷害和命中 (Attack Damage and Accuracy) | 增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage)<br>增加6%命中值〔套用數值〕 (6% increased Accuracy Rating) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 22975, 43149 |
| 33974 | 攻擊傷害和命中 (Attack Damage and Accuracy) | 增加 8% 攻擊傷害 (8% increased Attack Damage)<br>增加5%命中值〔套用數值〕 (5% increased Accuracy Rating) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 31189, 51847 |
| 43149 | 攻擊傷害和命中 (Attack Damage and Accuracy) | 增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage)<br>增加6%命中值〔套用數值〕 (6% increased Accuracy Rating) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 5800, 40292 |
| 43507 | 攻擊傷害和命中 (Attack Damage and Accuracy) | 增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage)<br>增加6%命中值〔套用數值〕 (6% increased Accuracy Rating) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 40292, 45075 |
| 45075 | 攻擊傷害和命中 (Attack Damage and Accuracy) | 增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage)<br>增加6%命中值〔套用數值〕 (6% increased Accuracy Rating) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 27439, 43507 |
| 51847 | 攻擊傷害和命中 (Attack Damage and Accuracy) | 增加 8% 攻擊傷害 (8% increased Attack Damage)<br>增加5%命中值〔套用數值〕 (5% increased Accuracy Rating) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 21871, 33974, 64665 |
| 64665 | 攻擊傷害和命中 (Attack Damage and Accuracy) | 增加 8% 攻擊傷害 (8% increased Attack Damage)<br>增加5%命中值〔套用數值〕 (5% increased Accuracy Rating) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 51847, 56978 |
| 3640 | 攻擊傷害和連擊 (Attack Damage and Combo) | 增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage)<br>擊中時有5% 機率額外累積一個連擊〔套用數值〕 (5% Chance to build an additional Combo on Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 14267, 17724, 37780 |
| 28414 | 攻擊傷害和盟友額外混沌傷害 (Attack Damage and Companion Damage as Chaos) | 攻擊傷害增加 6% (6% increased Attack Damage)<br>Companions gain 4% Damage as Extra Chaos Damage〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 47853, 62096 |
| 43064 | 攻擊傷害和盟友額外混沌傷害 (Attack Damage and Companion Damage as Chaos) | 攻擊傷害增加 6% (6% increased Attack Damage)<br>Companions gain 4% Damage as Extra Chaos Damage〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 34478, 47853 |
| 62096 | 攻擊傷害和盟友額外混沌傷害 (Attack Damage and Companion Damage as Chaos) | 攻擊傷害增加 6% (6% increased Attack Damage)<br>Companions gain 4% Damage as Extra Chaos Damage〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 28414, 63192 |
| 63192 | 攻擊傷害和盟友額外混沌傷害 (Attack Damage and Companion Damage as Chaos) | 攻擊傷害增加 6% (6% increased Attack Damage)<br>Companions gain 4% Damage as Extra Chaos Damage〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 48116, 62096 |
| 3665 | 攻擊傷害和盟友額外冰冷傷害 (Attack Damage and Companion Damage as Cold) | 攻擊傷害增加 6% (6% increased Attack Damage)<br>Companions gain 2% Damage as Extra Cold Damage〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 32185, 52568 |
| 20766 | 攻擊傷害和盟友額外冰冷傷害 (Attack Damage and Companion Damage as Cold) | 攻擊傷害增加 6% (6% increased Attack Damage)<br>Companions gain 2% Damage as Extra Cold Damage〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 26432, 32185 |
| 32185 | 攻擊傷害和盟友額外冰冷傷害 (Attack Damage and Companion Damage as Cold) | 攻擊傷害增加 6% (6% increased Attack Damage)<br>Companions gain 2% Damage as Extra Cold Damage〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 3665, 20766 |
| 25055 | 攻擊傷害和移動速度 (Attack Damage and Movement Speed) | 增加 2% 移動速度 (2% increased Movement Speed)<br>增加 8% 攻擊傷害 (8% increased Attack Damage) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 36576, 41580 |
| 24801 | 攻擊傷害和存在範圍 (Attack Damage and Presence Area) | 增加10%存在範圍的效果範圍〔套用數值〕 (10% increased Presence Area of Effect)<br>攻擊傷害增加 6% (6% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 40736, 45162 |
| 31545 | 攻擊傷害和存在範圍 (Attack Damage and Presence Area) | 增加10%存在範圍的效果範圍〔套用數值〕 (10% increased Presence Area of Effect)<br>攻擊傷害增加 6% (6% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 8171, 45162 |
| 25170 | 攻擊傷害和技能持續時間 (Attack Damage and Skill Duration) | 增加 8% 攻擊傷害 (8% increased Attack Damage)<br>增加 8% 技能效果持續時間 (8% increased Skill Effect Duration) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 19442, 30820 |
| 30820 | 攻擊傷害和技能持續時間 (Attack Damage and Skill Duration) | 增加 8% 攻擊傷害 (8% increased Attack Damage)<br>增加 8% 技能效果持續時間 (8% increased Skill Effect Duration) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 25170, 26786 |
| 13799 | 攻擊傷害和緩速效果 (Attack Damage and Slow Effect) | 增加 8% 攻擊傷害 (8% increased Attack Damage)<br>你施加的減益效果增加4% 緩速幅度〔套用數值〕 (Debuffs you inflict have 4% increased Slow Magnitude) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 36576, 41580 |
| 18818 | 攻擊傷害和速度 (Attack Damage and Speed) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 21314, 29517, 49461 |
| 5324 | 近期被暈眩的攻擊傷害 (Attack Damage if Stunned Recently) | 若你近期被沉重暈眩，增加20% 攻擊傷害〔套用數值〕 (20% increased Attack Damage if you have been Heavy Stunned Recently) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 2397, 46268, 54437 |
| 54437 | 貧血狀態時的攻擊傷害 (Attack Damage on Low Life) | 貧血時增加20%攻擊傷害〔套用數值〕 (20% increased Attack Damage while on Low Life) | 主題 生命與回復、攻擊、武器與投射物、暴擊與傷害條件 | 2397, 5324, 8493, 16111 |
| 17077 | 移動時攻擊傷害 (Attack Damage while Moving) | 移動時增加12% 攻擊傷害〔套用數值〕 (12% increased Attack Damage while moving) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 24922, 36114, 51463 |
| 18221 | 移動時攻擊傷害 (Attack Damage while Moving) | 移動時增加15% 攻擊傷害〔套用數值〕 (15% increased Attack Damage while moving) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 23643, 37258 |
| 23643 | 移動時攻擊傷害 (Attack Damage while Moving) | 移動時增加15% 攻擊傷害〔套用數值〕 (15% increased Attack Damage while moving) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 15435, 18221 |
| 36114 | 移動時攻擊傷害 (Attack Damage while Moving) | 移動時增加12% 攻擊傷害〔套用數值〕 (12% increased Attack Damage while moving) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 17077, 23360 |
| 51463 | 移動時攻擊傷害 (Attack Damage while Moving) | 移動時增加12% 攻擊傷害〔套用數值〕 (12% increased Attack Damage while moving) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 4364, 17077 |
| 57619 | 移動時攻擊傷害 (Attack Damage while Moving) | 移動時增加15% 攻擊傷害〔套用數值〕 (15% increased Attack Damage while moving) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3608, 15435 |
| 46268 | 沒有剩餘生命藥劑的攻擊傷害 (Attack Damage while no remaining Life Flasks) | 若你沒有剩餘的生命藥劑使用次數，增加20% 攻擊傷害〔套用數值〕 (20% increased Attack Damage while you have no Life Flask uses left) | 主題 生命與回復、攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 2397, 5324, 16111 |
| 3339 | 遭包圍時的攻擊傷害 (Attack Damage while Surrounded) | 被包圍時，增加25%攻擊傷害〔套用數值〕 (25% increased Attack Damage while Surrounded) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 23036, 45585 |
| 10271 | 遭包圍時的攻擊傷害 (Attack Damage while Surrounded) | 被包圍時，增加25%攻擊傷害〔套用數值〕 (25% increased Attack Damage while Surrounded) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 11257, 58038 |
| 16111 | 遭包圍時的攻擊傷害 (Attack Damage while Surrounded) | 被包圍時，增加20%攻擊傷害〔套用數值〕 (20% increased Attack Damage while Surrounded) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 2397, 46268, 54099, 54437 |
| 23036 | 遭包圍時的攻擊傷害 (Attack Damage while Surrounded) | 被包圍時，增加25%攻擊傷害〔套用數值〕 (25% increased Attack Damage while Surrounded) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3339, 46931, 59208 |
| 46931 | 遭包圍時的攻擊傷害 (Attack Damage while Surrounded) | 被包圍時，增加25%攻擊傷害〔套用數值〕 (25% increased Attack Damage while Surrounded) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 17825, 23036, 28175, 29914 |
| 58038 | 遭包圍時的攻擊傷害 (Attack Damage while Surrounded) | 被包圍時，增加25%攻擊傷害〔套用數值〕 (25% increased Attack Damage while Surrounded) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 10271, 25711, 31566 |
| 10305 | 和友方的攻擊傷害 (Attack Damage with Ally) | 增加8%處於你存在範圍中的友方所造成的傷害〔套用數值〕 (Allies in your Presence deal 8% increased Damage)<br>當你的存在範圍中有一名友方時，增加8%攻擊傷害〔套用數值〕 (8% increased Attack Damage while you have an Ally in your Presence) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 35011, 45586, 61490 |
| 35011 | 和友方的攻擊傷害 (Attack Damage with Ally) | 當你的存在範圍中有一名友方時，增加16%攻擊傷害〔套用數值〕 (16% increased Attack Damage while you have an Ally in your Presence) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 10305, 53187 |
| 45215 | 和友方的攻擊傷害 (Attack Damage with Ally) | 增加8%處於你存在範圍中的友方所造成的傷害〔套用數值〕 (Allies in your Presence deal 8% increased Damage)<br>當你的存在範圍中有一名友方時，增加8%攻擊傷害〔套用數值〕 (8% increased Attack Damage while you have an Ally in your Presence) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 14761, 53187 |
| 21871 | 和附近友方的攻擊傷害 (Attack Damage with nearby Ally) | 當你的存在範圍中有一名友方時，增加16%攻擊傷害〔套用數值〕 (16% increased Attack Damage while you have an Ally in your Presence) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 25213, 37872, 51847 |
| 25213 | 和附近友方的攻擊傷害 (Attack Damage with nearby Ally) | 當你的存在範圍中有一名友方時，增加16%攻擊傷害〔套用數值〕 (16% increased Attack Damage while you have an Ally in your Presence) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 19223, 21871 |
| 12471 | 攻擊元素傷害 (Attack Elemental Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 19942, 22270 |
| 19942 | 攻擊元素傷害 (Attack Elemental Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 1144, 12471 |
| 97 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | Duelist：攻擊速度 (Attack Speed)／增加 3% 攻擊速度 (3% increased Attack Speed)<br>Mercenary：攻擊速度 (Attack Speed)／增加 3% 攻擊速度 (3% increased Attack Speed)<br>旗標 isSwitchable<br>主題 移動、攻速與施法速度、攻擊、武器與投射物 | 14254, 52442, 59779, 59915 |
| 6596 | 攻擊速度 (Attack Speed) | 你的存在範圍內有稀有或傳奇敵人時，增加4% 攻擊速度〔套用數值〕 (4% increased Attack Speed while a Rare or Unique Enemy is in your Presence) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 37767, 41171 |
| 9050 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 24958, 37691, 42750, 50635 |
| 14254 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | Duelist：攻擊速度 (Attack Speed)／增加 3% 攻擊速度 (3% increased Attack Speed)<br>Mercenary：攻擊速度 (Attack Speed)／增加 3% 攻擊速度 (3% increased Attack Speed)<br>旗標 isSwitchable<br>主題 移動、攻速與施法速度、攻擊、武器與投射物 | 97, 13081 |
| 18548 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 28992, 35660 |
| 20820 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 40166, 44628 |
| 23702 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 55802, 57196, 63445 |
| 24871 | 攻擊速度 (Attack Speed) | 持單手武器時增加3% 攻擊速度〔套用數值〕 (3% increased Attack Speed with One Handed Weapons) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 10602, 57552 |
| 24880 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 27108, 38501, 47796 |
| 32399 | 攻擊速度 (Attack Speed) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>增加5%消耗效率〔套用數值〕 (5% increased Cost Efficiency) | 主題 魔力、精魂與成本、移動、攻速與施法速度、攻擊、武器與投射物 | 22613, 40166 |
| 35660 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 18548, 35234 |
| 35863 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 10774, 51732 |
| 37767 | 攻擊速度 (Attack Speed) | 你的存在範圍內有稀有或傳奇敵人時，增加4% 攻擊速度〔套用數值〕 (4% increased Attack Speed while a Rare or Unique Enemy is in your Presence) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 6596, 9020, 63731 |
| 38501 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 24880, 62640 |
| 41171 | 攻擊速度 (Attack Speed) | 你的存在範圍內有稀有或傳奇敵人時，增加4% 攻擊速度〔套用數值〕 (4% increased Attack Speed while a Rare or Unique Enemy is in your Presence) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 6596, 36341, 52354 |
| 43562 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 3660, 25619, 63445 |
| 43877 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 32701, 47895, 51522 |
| 44628 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 4328, 20820 |
| 46961 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 5191, 28142 |
| 47796 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 24880, 62640 |
| 48714 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 36478, 65193 |
| 49231 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 5049, 43183, 51048 |
| 49461 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 18818, 50912 |
| 50635 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 9050, 25971, 42750 |
| 51522 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 43877, 56493 |
| 51732 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 26568, 35863 |
| 52442 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | Duelist：攻擊速度 (Attack Speed)／增加 3% 攻擊速度 (3% increased Attack Speed)<br>Mercenary：攻擊速度 (Attack Speed)／增加 3% 攻擊速度 (3% increased Attack Speed)<br>旗標 isSwitchable<br>主題 移動、攻速與施法速度、攻擊、武器與投射物 | 97, 34061 |
| 62640 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 35265, 38501, 47796 |
| 63445 | 攻擊速度 (Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 23702, 43562 |
| 11153 | 攻擊速度和命中 (Attack Speed and Accuracy) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>增加5%命中值〔套用數值〕 (5% increased Accuracy Rating) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 5049, 23788, 42177, 43183 |
| 28142 | 攻擊速度和盟友攻擊速度 (Attack Speed and Companion Attack Speed) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>增加3%盟友的攻擊速度〔套用數值〕 (Companions have 3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 20952, 44684, 46961 |
| 11504 | 攻擊速度和敏捷 (Attack Speed and Dexterity) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>+5 敏捷 (+5 to Dexterity) | 主題 屬性與門檻、移動、攻速與施法速度、攻擊、武器與投射物 | 30839, 35696 |
| 30839 | 攻擊速度和敏捷 (Attack Speed and Dexterity) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>+5 敏捷 (+5 to Dexterity) | 主題 屬性與門檻、移動、攻速與施法速度、攻擊、武器與投射物 | 11504, 35671 |
| 35671 | 攻擊速度和敏捷 (Attack Speed and Dexterity) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>+5 敏捷 (+5 to Dexterity) | 主題 屬性與門檻、移動、攻速與施法速度、攻擊、武器與投射物 | 30839, 31172 |
| 45100 | 攻擊速度和藥劑持續時間 (Attack Speed and Flask Duration) | 增加 5% 藥劑效果持續時間 (5% increased Flask Effect Duration)<br>增加 2% 攻擊速度 (2% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 7163, 56928 |
| 56928 | 攻擊速度和藥劑持續時間 (Attack Speed and Flask Duration) | 增加 5% 藥劑效果持續時間 (5% increased Flask Effect Duration)<br>增加 2% 攻擊速度 (2% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 45100, 62350 |
| 62350 | 攻擊速度和藥劑持續時間 (Attack Speed and Flask Duration) | 增加 5% 藥劑效果持續時間 (5% increased Flask Effect Duration)<br>增加 2% 攻擊速度 (2% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 56928, 63566 |
| 30258 | 攻擊速度和召喚物攻擊速度 (Attack Speed and Minion Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed)<br>召喚物增加 3% 攻擊速度 (Minions have 3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 20115, 40105 |
| 40105 | 攻擊速度和召喚物攻擊速度 (Attack Speed and Minion Attack Speed) | 增加 3% 攻擊速度 (3% increased Attack Speed)<br>召喚物增加 3% 攻擊速度 (Minions have 3% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 20558, 30258 |
| 30197 | 盟友存在範圍攻擊速度 (Attack Speed with Companion in Presence) | 當你的盟友位於你的存在範圍內時，增加3%攻擊速度〔套用數值〕 (3% increased Attack Speed while your Companion is in your Presence) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 43102, 52415 |
| 52415 | 盟友存在範圍攻擊速度 (Attack Speed with Companion in Presence) | 當你的盟友位於你的存在範圍內時，增加3%攻擊速度〔套用數值〕 (3% increased Attack Speed while your Companion is in your Presence) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 30197, 32655 |
| 16051 | Attack Speed with Totem〔繁中待核對〕 | 4% increased Attack Speed while you have a Totem〔繁中待核對〕 | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 31650, 62609 |
| 24259 | Attack Speed with Totem〔繁中待核對〕 | 4% increased Attack Speed while you have a Totem〔繁中待核對〕 | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 25312, 62609 |
| 12462 | 光環效果 (Aura Effect) | 光環技能增加5% 幅度〔套用數值〕 (Aura Skills have 5% increased Magnitudes) | Druid：傷害 (Damage)／增加 8% 傷害 (8% increased Damage)<br>旗標 isSwitchable<br>主題 暴擊與傷害條件 | 50558, 64299 |
| 17655 | 光環效果 (Aura Effect) | 光環技能增加5% 幅度〔套用數值〕 (Aura Skills have 5% increased Magnitudes) | Druid：傷害 (Damage)／增加 8% 傷害 (8% increased Damage)<br>旗標 isSwitchable<br>主題 暴擊與傷害條件 | 17517, 19873, 50216, 63209, 64299 |
| 45354 | 光環效果 (Aura Effect) | 光環技能增加5% 幅度〔套用數值〕 (Aura Skills have 5% increased Magnitudes) | — | 21568, 64948 |
| 48264 | 光環效果 (Aura Effect) | 光環技能增加5% 幅度〔套用數值〕 (Aura Skills have 5% increased Magnitudes) | — | 12964, 64948 |
| 50558 | 光環效果 (Aura Effect) | 光環技能增加5% 幅度〔套用數值〕 (Aura Skills have 5% increased Magnitudes) | Druid：傷害 (Damage)／增加 8% 傷害 (8% increased Damage)<br>旗標 isSwitchable<br>主題 暴擊與傷害條件 | 12462, 32194, 39540, 58651 |
| 61836 | 光環效果 (Aura Effect) | 光環技能增加5% 幅度〔套用數值〕 (Aura Skills have 5% increased Magnitudes) | — | 52807, 65243 |
| 64948 | 光環效果 (Aura Effect) | 光環技能增加5% 幅度〔套用數值〕 (Aura Skills have 5% increased Magnitudes) | — | 45354, 48264 |
| 12066 | 光環幅度 (Aura Magnitude) | 光環技能增加5% 幅度〔套用數值〕 (Aura Skills have 5% increased Magnitudes) | — | 34892, 48734 |
| 34892 | 光環幅度 (Aura Magnitude) | 光環技能增加5% 幅度〔套用數值〕 (Aura Skills have 5% increased Magnitudes) | — | 12066, 42226 |
| 6269 | 斧攻擊速度 (Axe Attack Speed) | 使用斧類武器時增加 3% 攻擊速度 (3% increased Attack Speed with Axes) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 45990, 57880 |
| 39448 | 斧攻擊速度 (Axe Attack Speed) | 使用斧類武器時增加 3% 攻擊速度 (3% increased Attack Speed with Axes) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 11178, 54258 |
| 45990 | 斧攻擊速度 (Axe Attack Speed) | 使用斧類武器時增加 4% 攻擊速度 (4% increased Attack Speed with Axes) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 6269, 11178 |
| 57880 | 斧傷害 (Axe Damage) | 斧類攻擊的傷害增加 12% (12% increased Damage with Axes) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 6269, 11306, 27082 |
| 11306 | 斧擊中盛怒 (Axe Rage on Hit) | 以斧近戰擊中時，獲得1層盛怒〔套用數值〕 (Gain 1 Rage on Melee Axe Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 53440, 57880 |
| 52300 | 斧擊中盛怒 (Axe Rage on Hit) | 以斧近戰擊中時，獲得1層盛怒〔套用數值〕 (Gain 1 Rage on Melee Axe Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 54258, 62439 |
| 53440 | 斧擊中盛怒 (Axe Rage on Hit) | 以斧近戰擊中時，獲得2層盛怒〔套用數值〕 (Gain 2 Rage on Melee Axe Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 11306, 62439 |
| 40597 | 砲塔攻擊速度 (Ballista Attack Speed) | 砲塔使用的攻擊增加4% 攻擊速度〔套用數值〕 (Attacks used by Ballistas have 4% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 24368, 53607, 58817 |
| 56897 | 砲塔暴擊傷害 (Ballista Critical Damage) | 增加15%砲塔暴擊傷害加成〔套用數值〕 (15% increased Ballista Critical Damage Bonus) | 主題 暴擊與傷害條件 | 57785 |
| 63828 | 砲塔暴擊傷害 (Ballista Critical Damage) | 增加15%砲塔暴擊傷害加成〔套用數值〕 (15% increased Ballista Critical Damage Bonus) | 主題 暴擊與傷害條件 | 23996 |
| 23153 | 砲塔傷害 (Ballista Damage) | 增加15%砲塔傷害〔套用數值〕 (15% increased Ballista damage) | 主題 暴擊與傷害條件 | 23996, 39298 |
| 23996 | 砲塔傷害 (Ballista Damage) | 增加15%砲塔傷害〔套用數值〕 (15% increased Ballista damage) | 主題 暴擊與傷害條件 | 23153, 57785, 63828 |
| 24368 | 砲塔傷害 (Ballista Damage) | 增加15%砲塔傷害〔套用數值〕 (15% increased Ballista damage) | 主題 暴擊與傷害條件 | 37302, 40597, 40975 |
| 40975 | 砲塔傷害 (Ballista Damage) | 增加15%砲塔傷害〔套用數值〕 (15% increased Ballista damage) | 主題 暴擊與傷害條件 | 24368, 52860 |
| 52860 | 砲塔傷害 (Ballista Damage) | 增加15%砲塔傷害〔套用數值〕 (15% increased Ballista damage) | 主題 暴擊與傷害條件 | 3282, 40975, 45494 |
| 3282 | 砲塔禁錮累積 (Ballista Immobilisation Buildup) | 增加20%砲塔的禁錮累積〔套用數值〕 (20% increased Ballista Immobilisation buildup) | — | 52860, 55802 |
| 45494 | 砲塔禁錮累積 (Ballista Immobilisation Buildup) | 增加20%砲塔的禁錮累積〔套用數值〕 (20% increased Ballista Immobilisation buildup) | — | 52860, 58814 |
| 5098 | 鬥旗範圍 (Banner Area) | 鬥旗技能增加 12% 範圍效果 (Banner Skills have 12% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 41651, 43791 |
| 20842 | 鬥旗範圍 (Banner Area) | 鬥旗技能增加 12% 範圍效果 (Banner Skills have 12% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 4661, 48026 |
| 21096 | 鬥旗範圍 (Banner Area) | 鬥旗技能增加 12% 範圍效果 (Banner Skills have 12% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 56388, 62258 |
| 41651 | 鬥旗範圍 (Banner Area) | 鬥旗技能增加 12% 範圍效果 (Banner Skills have 12% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 5098, 16385 |
| 6623 | 鬥旗光環效果 (Banner Aura Effect) | 旗幟技能增加12% 光環幅度〔套用數值〕 (Banner Skills have 12% increased Aura Magnitudes) | — | 12821, 48026 |
| 65439 | 鬥旗光環效果 (Banner Aura Effect) | 旗幟技能增加12% 光環幅度〔套用數值〕 (Banner Skills have 12% increased Aura Magnitudes) | — | 12821, 48026 |
| 10835 | 鬥旗持續時間 (Banner Duration) | 鬥旗技能增加 20% 持續時間 (Banner Skills have 20% increased Duration) | 主題 冷卻、範圍、持續時間與觸發 | 48026, 53367 |
| 11752 | 鬥旗持續時間 (Banner Duration) | 鬥旗技能增加 20% 持續時間 (Banner Skills have 20% increased Duration) | 主題 冷卻、範圍、持續時間與觸發 | 18801, 57616, 62258, 62455 |
| 18801 | 鬥旗持續時間 (Banner Duration) | 鬥旗技能增加 20% 持續時間 (Banner Skills have 20% increased Duration) | 主題 冷卻、範圍、持續時間與觸發 | 11752, 15182, 63360 |
| 57616 | 鬥旗持續時間 (Banner Duration) | 鬥旗技能增加 20% 持續時間 (Banner Skills have 20% increased Duration) | 主題 冷卻、範圍、持續時間與觸發 | 11752, 56388 |
| 12821 | 鬥旗獲得榮耀 (Banner Glory Gained) | 旗幟技能增加20% 生成的榮耀〔套用數值〕 (20% increased Glory generation for Banner Skills) | 主題 藥劑、護符與資源層數 | 4661, 6623, 53367, 65439 |
| 16385 | 鬥旗獲得榮耀 (Banner Glory Gained) | 旗幟技能增加15% 生成的榮耀〔套用數值〕 (15% increased Glory generation for Banner Skills) | 主題 藥劑、護符與資源層數 | 38876, 41651, 53320 |
| 48026 | 鬥旗獲得榮耀 (Banner Glory Gained) | 旗幟技能增加20% 生成的榮耀〔套用數值〕 (20% increased Glory generation for Banner Skills) | 主題 藥劑、護符與資源層數 | 6623, 10835, 20842, 28175, 65439 |
| 53320 | 鬥旗獲得榮耀 (Banner Glory Gained) | 旗幟技能增加15% 生成的榮耀〔套用數值〕 (15% increased Glory generation for Banner Skills) | 主題 藥劑、護符與資源層數 | 16385, 43791 |
| 62258 | 鬥旗獲得榮耀 (Banner Glory Gained) | 旗幟技能增加20% 生成的榮耀〔套用數值〕 (20% increased Glory generation for Banner Skills) | 主題 藥劑、護符與資源層數 | 11752, 21096, 62455, 63360 |
| 63360 | 鬥旗獲得榮耀 (Banner Glory Gained) | 旗幟技能增加20% 生成的榮耀〔套用數值〕 (20% increased Glory generation for Banner Skills) | 主題 藥劑、護符與資源層數 | 18801, 54818, 62258 |
| 8248 | 流血持續時間 (Bleed Duration) | 增加 10% 流血持續時間 (10% increased Bleeding Duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 37629, 48079 |
| 48079 | 流血持續時間 (Bleed Duration) | 增加 10% 流血持續時間 (10% increased Bleeding Duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 8248, 60014 |
| 21721 | 流血傷害 (Bleeding Damage) | 增加對流血中敵人12% 攻擊傷害〔套用數值〕 (12% increased Attack Damage against Bleeding Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 15899, 52125, 55066, 62194 |
| 28268 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 29941, 36630, 61104 |
| 35015 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 33216, 58718 |
| 37361 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 40043, 55231 |
| 38971 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 23537, 40318 |
| 40043 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 37361, 54990 |
| 48811 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 7094, 23537 |
| 55231 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 9857, 37361, 41646 |
| 55724 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 22817, 42714 |
| 56330 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 33391, 39570 |
| 57517 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 33342, 56270, 65059 |
| 58718 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 35015, 65322 |
| 65059 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 35901, 57517 |
| 65322 | 流血傷害 (Bleeding Damage) | 你所施加之流血的幅度增加10%〔套用數值〕 (10% increased Magnitude of Bleeding you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 13425, 15182, 58718 |
| 315 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 6655, 13425 |
| 9857 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 54990, 55231 |
| 10587 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 665, 43834 |
| 13425 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 315, 65322 |
| 15899 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 21627, 21721 |
| 16210 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 33065, 43834 |
| 19129 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 9290, 55066, 62194 |
| 21627 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 15899, 19796 |
| 29941 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 18882, 28268, 60829 |
| 33065 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 16210, 64471, 65523 |
| 43834 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 4560, 10587, 16210, 65523 |
| 60829 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 29941, 36630 |
| 62194 | 流血持續時間 (Bleeding Duration) | 增加5% 流血持續時間〔套用數值〕 (5% increased Bleeding Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 19129, 21721 |
| 544 | Bleeding Speed〔繁中待核對〕 | 你造成的流血傷害加速 5% (Bleeding you inflict deals damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 19183, 33342 |
| 22962 | Bleeding Speed〔繁中待核對〕 | 你造成的流血傷害加速 5% (Bleeding you inflict deals damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 22817, 58848 |
| 33342 | Bleeding Speed〔繁中待核對〕 | 你造成的流血傷害加速 5% (Bleeding you inflict deals damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 544, 57517 |
| 40336 | Bleeding Speed〔繁中待核對〕 | 你造成的流血傷害加速 5% (Bleeding you inflict deals damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 6655, 47709 |
| 47709 | Bleeding Speed〔繁中待核對〕 | 你造成的流血傷害加速 5% (Bleeding you inflict deals damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 40336, 59740, 63814 |
| 63814 | Bleeding Speed〔繁中待核對〕 | 你造成的流血傷害加速 5% (Bleeding you inflict deals damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 33216, 47709 |
| 60 | 致盲效果 (Blind Effect) | 增加 20% 致盲效果 (20% increased Blind Effect) | — | 1801, 19338, 58426 |
| 1801 | 致盲效果 (Blind Effect) | 增加 20% 致盲效果 (20% increased Blind Effect) | — | 60, 41017 |
| 8115 | 致盲效果 (Blind Effect) | 增加 10% 致盲效果 (10% increased Blind Effect) | — | 36449, 52684 |
| 36449 | 致盲效果 (Blind Effect) | 增加 10% 致盲效果 (10% increased Blind Effect) | — | 8115, 14091 |
| 40110 | 致盲效果 (Blind Effect) | 增加 10% 致盲效果 (10% increased Blind Effect) | — | 42347, 46152 |
| 42974 | 致盲效果 (Blind Effect) | 增加 10% 致盲效果 (10% increased Blind Effect) | — | 8302, 30808, 46152 |
| 46152 | 致盲效果 (Blind Effect) | 增加 10% 致盲效果 (10% increased Blind Effect) | — | 40110, 42974 |
| 49326 | 致盲效果 (Blind Effect) | 增加 15% 致盲效果 (15% increased Blind Effect) | — | 7094, 43370 |
| 60831 | 致盲效果 (Blind Effect) | 增加 15% 致盲效果 (15% increased Blind Effect) | — | 40318, 43370 |
| 63610 | 致盲效果 (Blind Effect) | 增加 10% 致盲效果 (10% increased Blind Effect) | — | 38459, 61373 |
| 10011 | Blinded Enemies Critical Chance〔繁中待核對〕 | 被你致盲的敵人減少15% 暴擊率〔套用數值〕 (Enemies Blinded by you have 15% reduced Critical Hit Chance) | 主題 暴擊與傷害條件 | 28441, 32721 |
| 24570 | Blinded Enemies Critical Chance〔繁中待核對〕 | 被你致盲的敵人減少15% 暴擊率〔套用數值〕 (Enemies Blinded by you have 15% reduced Critical Hit Chance) | 主題 暴擊與傷害條件 | 28441, 47235 |
| 47235 | Blinded Enemies Critical Chance〔繁中待核對〕 | 被你致盲的敵人減少15% 暴擊率〔套用數值〕 (Enemies Blinded by you have 15% reduced Critical Hit Chance) | 主題 暴擊與傷害條件 | 11871, 24570 |
| 11980 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 20504, 52836 |
| 18629 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | Warrior：格擋 (Block)／增加5%格擋機率〔套用數值〕 (5% increased Block chance)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 7721, 64327 |
| 18831 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 39658, 49545, 60505 |
| 20504 | 格擋 (Block) | 你格擋時恢復5生命〔套用數值〕 (Recover 5 Life when you Block) | 主題 生命與回復、防禦、抗性與承傷 | 11980, 16484, 62341 |
| 23192 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 33452, 42578 |
| 30143 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 22057, 33445, 34201 |
| 30390 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 33978, 36163 |
| 33445 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 30143, 37244 |
| 33452 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 23192, 52796, 59785 |
| 36163 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 30390, 31609, 54811 |
| 39517 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | Warrior：格擋 (Block)／增加5%格擋機率〔套用數值〕 (5% increased Block chance)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 53373, 64327 |
| 39658 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 15030, 18831 |
| 42578 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 23192, 57471 |
| 52836 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 11980, 56806, 62341 |
| 62341 | 格擋 (Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 20504, 52836 |
| 58088 | 舉盾時格擋以及移動懲罰 (Block and Movement Penalty with Raised Shield) | 增加4%格擋機率〔套用數值〕 (4% increased Block chance)<br>5% reduced Movement Speed Penalty while Blocking〔繁中待核對〕 | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 3446, 16620, 41442 |
| 1214 | 格擋和盾牌防禦 (Block and Shield Defences) | 增加4%格擋機率〔套用數值〕 (4% increased Block chance)<br>增加15%來自裝備盾牌的護甲、閃避與能量護盾〔套用數值〕 (15% increased Armour, Evasion and Energy Shield from Equipped Shield) | 主題 防禦、抗性與承傷 | 21684, 53823 |
| 21684 | 格擋和盾牌防禦 (Block and Shield Defences) | 增加4%格擋機率〔套用數值〕 (4% increased Block chance)<br>增加15%來自裝備盾牌的護甲、閃避與能量護盾〔套用數值〕 (15% increased Armour, Evasion and Energy Shield from Equipped Shield) | 主題 防禦、抗性與承傷 | 1214, 10508, 59945 |
| 41442 | 格擋和暈眩門檻 (Block and Stun Threshold) | 增加5% 暈眩門檻〔套用數值〕 (5% increased Stun Threshold)<br>增加4%格擋機率〔套用數值〕 (4% increased Block chance) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 58088, 64324 |
| 64324 | 格擋和暈眩門檻 (Block and Stun Threshold) | 增加5% 暈眩門檻〔套用數值〕 (5% increased Stun Threshold)<br>增加4%格擋機率〔套用數值〕 (4% increased Block chance) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 26479, 41442 |
| 10636 | 格擋機率 (Block Chance) | 增加8%格擋機率〔套用數值〕 (8% increased Block chance) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷 | 28201, 38697 |
| 20391 | 格擋機率 (Block Chance) | 增加8%格擋機率〔套用數值〕 (8% increased Block chance) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷 | 16947, 38697 |
| 38697 | 格擋機率 (Block Chance) | 增加8%格擋機率〔套用數值〕 (8% increased Block chance) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷 | 10636, 20391 |
| 34076 | 格擋恢復 (Block Recovery) | 增加25% 格擋恢復〔套用數值〕 (25% increased Block Recovery) | 主題 生命與回復、防禦、抗性與承傷 | 36808, 37244 |
| 54985 | 弩箭速度 (Bolt Speed) | 增加 8% 弩箭速度 (8% increased Bolt Speed) | — | 14602, 48635 |
| 60191 | 弩箭速度 (Bolt Speed) | 增加 8% 弩箭速度 (8% increased Bolt Speed) | — | 14602, 63526 |
| 40121 | Boosted Skill Area of Effect〔繁中待核對〕 | Boosted Skills have 8% increased Area of Effect〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 40321, 60598 |
| 60598 | Boosted Skill Area of Effect〔繁中待核對〕 | Boosted Skills have 8% increased Area of Effect〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 40121, 44424 |
| 37739 | Boosted Skill Damage〔繁中待核對〕 | Boosted Skills deal 15% increased Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | 40321, 53739 |
| 40321 | Boosted Skill Damage〔繁中待核對〕 | Boosted Skills deal 15% increased Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | 22200, 37739, 40121, 51561 |
| 53739 | Boosted Skill Damage〔繁中待核對〕 | Boosted Skills deal 15% increased Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | 37739, 47490 |
| 22200 | Boosted Skill Intimidate Chance〔繁中待核對〕 | Boosted Skills have a 25% chance to Intimidate on hit〔繁中待核對〕 | 主題 暴擊與傷害條件 | 40321, 52028 |
| 52028 | Boosted Skill Intimidate Chance〔繁中待核對〕 | Boosted Skills have a 25% chance to Intimidate on hit〔繁中待核對〕 | 主題 暴擊與傷害條件 | 16981, 22200 |
| 328 | 弓類：命中值 (Bow Accuracy Rating) | 使用弓類武器時增加 10% 命中值 (10% increased Accuracy Rating with Bows) | 主題 攻擊、武器與投射物 | 21112, 25992, 60764 |
| 25992 | 弓類：命中值 (Bow Accuracy Rating) | 使用弓類武器時增加 10% 命中值 (10% increased Accuracy Rating with Bows) | 主題 攻擊、武器與投射物 | 328 |
| 7066 | 弓類攻擊速度 (Bow Attack Speed) | 使用弓類武器時增加 5% 攻擊速度 (5% increased Attack Speed with Bows) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度、攻擊、武器與投射物 | 21218, 23932 |
| 8423 | 弓類攻擊速度 (Bow Attack Speed) | 使用弓類武器時增加 5% 攻擊速度 (5% increased Attack Speed with Bows) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度、攻擊、武器與投射物 | 23932, 60708 |
| 23932 | 弓類攻擊速度 (Bow Attack Speed) | 使用弓類武器時增加 5% 攻擊速度 (5% increased Attack Speed with Bows) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度、攻擊、武器與投射物 | 7066, 8423 |
| 25586 | 弓類：暴擊傷害 (Bow Critical Damage) | 增加15%使用弓時暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus with Bows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 38993 |
| 38993 | 弓類：暴擊傷害 (Bow Critical Damage) | 增加15%使用弓時暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus with Bows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 11526, 21112, 25586 |
| 8573 | 弓類傷害 (Bow Damage) | 持弓類武器時增加 12% 傷害 (12% increased Damage with Bows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 11526, 21788 |
| 21112 | 弓類傷害 (Bow Damage) | 持弓類武器時增加 10% 傷害 (10% increased Damage with Bows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 328, 31055, 38993, 48116 |
| 21218 | 弓類傷害 (Bow Damage) | 持弓類武器時增加 16% 傷害 (16% increased Damage with Bows) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 7066, 13950, 45226 |
| 21788 | 弓類傷害 (Bow Damage) | 持弓類武器時增加 12% 傷害 (12% increased Damage with Bows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 7651, 8573, 34612, 44141 |
| 34612 | 弓類傷害 (Bow Damage) | 持弓類武器時增加 12% 傷害 (12% increased Damage with Bows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 21788, 60764 |
| 45226 | 弓類傷害 (Bow Damage) | 持弓類武器時增加 16% 傷害 (16% increased Damage with Bows) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 21218, 28982 |
| 60708 | 弓類傷害 (Bow Damage) | 持弓類武器時增加 16% 傷害 (16% increased Damage with Bows) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 8423, 11666, 17894 |
| 18969 | 弓類：速度 (Bow Speed) | 使用弓類武器時增加 3% 攻擊速度 (3% increased Attack Speed with Bows) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 31055, 44141 |
| 31055 | 弓類：速度 (Bow Speed) | 使用弓類武器時增加 3% 攻擊速度 (3% increased Attack Speed with Bows) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 18969, 21112 |
| 44141 | 弓類：速度 (Bow Speed) | 使用弓類武器時增加 3% 攻擊速度 (3% increased Attack Speed with Bows) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 18969, 21788 |
| 19245 | Buried Blade Limit〔繁中待核對〕 | +1 to Buried Blade Limit〔繁中待核對〕 | — | 32979, 57376 |
| 57376 | Buried Blade Limit〔繁中待核對〕 | +1 to Buried Blade Limit〔繁中待核對〕 | — | 6523, 19245 |
| 1543 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 14096, 59376 |
| 4847 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 6294, 19240 |
| 6294 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 4847, 52429 |
| 14096 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 1543, 44293 |
| 15304 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 16466, 22152 |
| 17505 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 23382, 28774, 52106 |
| 22152 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 10382, 15304 |
| 25729 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 33093, 37876 |
| 26596 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 5766, 17254, 51416 |
| 28774 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 2999, 10295, 17505 |
| 28839 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 56703, 56762 |
| 29502 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 36302, 51184 |
| 47307 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 2254, 36302 |
| 51416 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 5766, 17088, 26596, 32016 |
| 52106 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 10295, 17505, 44005 |
| 52429 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 6294, 58930 |
| 56703 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 15782, 28839 |
| 56762 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 20032, 28839 |
| 58930 | 施法速度 (Cast Speed) | 增加3%施法速度 (3% increased Cast Speed) | 主題 移動、攻速與施法速度 | 14934, 52429 |
| 3128 | 冰冷技能施法速度 (Cast Speed with Cold Skills) | 增加4% 冰冷技能施放速度〔套用數值〕 (4% increased Cast Speed with Cold Skills) | 主題 移動、攻速與施法速度、法術、元素與穿透 | 19003, 19722, 26331, 56914 |
| 12166 | 冰冷技能施法速度 (Cast Speed with Cold Skills) | 增加4% 冰冷技能施放速度〔套用數值〕 (4% increased Cast Speed with Cold Skills) | 主題 移動、攻速與施法速度、法術、元素與穿透 | 4959, 19003, 26331 |
| 33037 | 連鎖投射物 (Chaining Projectiles) | 投射物有5% 機率從地形額外連鎖一次〔套用數值〕 (Projectiles have 5% chance to Chain an additional time from terrain) | 主題 攻擊、武器與投射物 | 47683, 55060 |
| 45331 | 連鎖投射物 (Chaining Projectiles) | 投射物有5% 機率從地形額外連鎖一次〔套用數值〕 (Projectiles have 5% chance to Chain an additional time from terrain) | 主題 攻擊、武器與投射物 | 23221, 33245, 42302, 60323 |
| 47683 | 連鎖投射物 (Chaining Projectiles) | 投射物有5% 機率從地形額外連鎖一次〔套用數值〕 (Projectiles have 5% chance to Chain an additional time from terrain) | 主題 攻擊、武器與投射物 | 33037, 51944 |
| 8987 | Chance for Additional Fissures〔繁中待核對〕 | 10% Surpassing Chance to create an additional Fissure〔繁中待核對〕 | — | 21426, 30118 |
| 20989 | Chance for Additional Fissures〔繁中待核對〕 | 10% Surpassing Chance to create an additional Fissure〔繁中待核對〕 | — | 30141, 42984 |
| 21184 | Chance for Additional Fissures〔繁中待核對〕 | 10% Surpassing Chance to create an additional Fissure〔繁中待核對〕 | — | 20251, 42984 |
| 21426 | Chance for Additional Fissures〔繁中待核對〕 | 10% Surpassing Chance to create an additional Fissure〔繁中待核對〕 | — | 8987, 29646, 43235 |
| 29646 | Chance for Additional Fissures〔繁中待核對〕 | 10% Surpassing Chance to create an additional Fissure〔繁中待核對〕 | — | 1155, 21426 |
| 42984 | Chance for Additional Fissures〔繁中待核對〕 | 10% Surpassing Chance to create an additional Fissure〔繁中待核對〕 | — | 20989, 21184 |
| 33496 | Chance for Branching Fissures〔繁中待核對〕 | 12% Surpassing Chance for Fissures to Branch an additional time〔繁中待核對〕 | — | 35220, 43235 |
| 43235 | Chance for Branching Fissures〔繁中待核對〕 | 12% Surpassing Chance for Fissures to Branch an additional time〔繁中待核對〕 | — | 901, 21426, 33496 |
| 10260 | 引導傷害 (Channelling Damage) | 引導施放技能增加12% 傷害〔套用數值〕 (Channelling Skills deal 12% increased Damage) | 主題 暴擊與傷害條件 | 19203, 33730 |
| 11087 | 引導傷害 (Channelling Damage) | 引導施放技能增加12% 傷害〔套用數值〕 (Channelling Skills deal 12% increased Damage) | 主題 暴擊與傷害條件 | 12232, 42635 |
| 19203 | 引導傷害 (Channelling Damage) | 引導施放技能增加12% 傷害〔套用數值〕 (Channelling Skills deal 12% increased Damage) | 主題 暴擊與傷害條件 | 2653, 10260 |
| 42635 | 引導傷害 (Channelling Damage) | 引導施放技能增加12% 傷害〔套用數值〕 (Channelling Skills deal 12% increased Damage) | 主題 暴擊與傷害條件 | 1502, 11087 |
| 12232 | 引導傷害和防禦 (Channelling Damage and Defences) | 引導施放技能增加6% 傷害〔套用數值〕 (Channelling Skills deal 6% increased Damage)<br>4% increased Armour, Evasion and Energy Shield while Channelling〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 872, 11087, 39710 |
| 2653 | 引導傷害和速度 (Channelling Damage and Speed) | 持續吟導技能傷害增加 8% (Channelling Skills deal 8% increased Damage)<br>增加2%引導技能的技能速度〔套用數值〕 (2% increased Skill Speed with Channelling Skills) | 主題 移動、攻速與施法速度、暴擊與傷害條件 | 19203, 28002, 30896 |
| 872 | 引導防禦 (Channelling Defences) | 8% increased Armour, Evasion and Energy Shield while Channelling〔繁中待核對〕 | 主題 防禦、抗性與承傷 | 12232, 36556 |
| 36556 | 引導防禦 (Channelling Defences) | 8% increased Armour, Evasion and Energy Shield while Channelling〔繁中待核對〕 | 主題 防禦、抗性與承傷 | 872, 1502 |
| 6874 | 引導時生命補償 (Channelling Life Recoup) | 引導時所受傷害的10% 補償為生命〔套用數值〕 (10% of Damage taken Recouped as Life while Channelling) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 17059, 34940 |
| 55033 | 引導時生命補償 (Channelling Life Recoup) | 引導時所受傷害的10% 補償為生命〔套用數值〕 (10% of Damage taken Recouped as Life while Channelling) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 17059, 33203 |
| 30896 | 引導速度 (Channelling Speed) | 增加3%引導技能的技能速度〔套用數值〕 (3% increased Skill Speed with Channelling Skills) | 主題 移動、攻速與施法速度 | 2653, 49172 |
| 49172 | 引導速度 (Channelling Speed) | 增加3%引導技能的技能速度〔套用數值〕 (3% increased Skill Speed with Channelling Skills) | 主題 移動、攻速與施法速度 | 30896, 33730 |
| 17059 | 引導時暈眩門檻 (Channelling Stun Threshold) | 引導時增加25%暈眩門檻〔套用數值〕 (25% increased Stun Threshold while Channelling) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 6874, 55033 |
| 33203 | 引導時暈眩門檻 (Channelling Stun Threshold) | 引導時增加25%暈眩門檻〔套用數值〕 (25% increased Stun Threshold while Channelling) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 38707, 55033 |
| 858 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3041, 58387 |
| 4925 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 19779, 42999 |
| 5186 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 6800, 58022 |
| 6800 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5186, 32438 |
| 12367 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 15885, 36358 |
| 19112 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3492, 36358 |
| 19779 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4925, 63891 |
| 20782 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 42361, 52191, 59775 |
| 26885 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3463, 59775 |
| 27572 | 混沌傷害 (Chaos Damage) | 增加 20% 混沌傷害 (20% increased Chaos Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 12940, 25570 |
| 32438 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 6800, 47055, 55149 |
| 35095 | 混沌傷害 (Chaos Damage) | 增加 10% 混沌傷害 (10% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 19359, 41886 |
| 36358 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 12367, 19112 |
| 42999 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4925, 46554 |
| 46604 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 2138, 52454 |
| 52454 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 46604, 58387 |
| 54883 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 34473, 57724 |
| 57724 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 52191, 54883 |
| 58022 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5186, 14446, 26762 |
| 58387 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 858, 52454 |
| 59775 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 20782, 26885 |
| 63891 | 混沌傷害 (Chaos Damage) | 增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 19779, 63074 |
| 12419 | 混沌傷害和持續時間 (Chaos Damage and Duration) | 增加7%混沌傷害〔套用數值〕 (7% increased Chaos Damage)<br>增加 5% 技能效果持續時間 (5% increased Skill Effect Duration) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 18913, 56063 |
| 18913 | 混沌傷害和持續時間 (Chaos Damage and Duration) | 增加7%混沌傷害〔套用數值〕 (7% increased Chaos Damage)<br>增加 5% 技能效果持續時間 (5% increased Skill Effect Duration) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 12419, 39987 |
| 39987 | 混沌傷害和持續時間 (Chaos Damage and Duration) | 增加7%混沌傷害〔套用數值〕 (7% increased Chaos Damage)<br>增加 5% 技能效果持續時間 (5% increased Skill Effect Duration) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 18913, 47177 |
| 19359 | 混沌傷害和抗性 (Chaos Damage and Resistance) | 增加5%混沌傷害〔套用數值〕 (5% increased Chaos Damage)<br>+3% 混沌抗性 (+3% to Chaos Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 9663, 35095, 52245 |
| 41886 | 混沌傷害和抗性 (Chaos Damage and Resistance) | 增加5%混沌傷害〔套用數值〕 (5% increased Chaos Damage)<br>+3% 混沌抗性 (+3% to Chaos Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 9663, 31765, 35095 |
| 9663 | 混沌抗性 (Chaos Resistance) | +5% 混沌抗性〔套用數值〕 (+5% to Chaos Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 19359, 41886 |
| 19027 | 能量球持續時間 (Charge Duration) | 增加 15% 耐力球、狂怒球、以及暴擊球的持續時間 (15% increased Endurance, Frenzy and Power Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 7847, 21156, 40471 |
| 21156 | 能量球持續時間 (Charge Duration) | 增加 15% 耐力球、狂怒球、以及暴擊球的持續時間 (15% increased Endurance, Frenzy and Power Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 19027, 34623 |
| 34623 | 能量球持續時間和敏捷 (Charge Duration and Dexterity) | 增加10% 耐力球、狂怒球、以及暴擊球的持續時間〔套用數值〕 (10% increased Endurance, Frenzy and Power Charge Duration)<br>+5 敏捷 (+5 to Dexterity) | 主題 屬性與門檻、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 14262, 14769, 21156 |
| 21111 | 護符啟動機率 (Charm Activation Chance) | 使用一個護符時，有10% 機率使用另一個護符且不消耗充能〔套用數值〕 (10% chance when a Charm is used to use another Charm without consuming Charges) | 主題 藥劑、護符與資源層數 | 28823, 33099, 38463 |
| 28823 | 護符啟動機率 (Charm Activation Chance) | 使用一個護符時，有10% 機率使用另一個護符且不消耗充能〔套用數值〕 (10% chance when a Charm is used to use another Charm without consuming Charges) | 主題 藥劑、護符與資源層數 | 21111, 59303 |
| 20049 | 護符充能 (Charm Charges) | 增加10% 護符充能獲取〔套用數值〕 (10% increased Charm Charges gained) | 主題 藥劑、護符與資源層數 | 30252, 32818, 42250 |
| 32818 | 護符充能 (Charm Charges) | 增加10% 護符充能獲取〔套用數值〕 (10% increased Charm Charges gained) | 主題 藥劑、護符與資源層數 | 20049, 48135 |
| 48135 | 護符充能 (Charm Charges) | 增加10% 護符充能獲取〔套用數值〕 (10% increased Charm Charges gained) | 主題 藥劑、護符與資源層數 | 12750, 30252, 32818 |
| 50420 | 護符充能 (Charm Charges) | 增加10% 護符充能獲取〔套用數值〕 (10% increased Charm Charges gained) | 主題 藥劑、護符與資源層數 | 31364, 51241, 55118 |
| 51241 | 護符充能 (Charm Charges) | 增加10% 護符充能獲取〔套用數值〕 (10% increased Charm Charges gained) | 主題 藥劑、護符與資源層數 | 50420, 55118 |
| 55118 | 護符充能 (Charm Charges) | 增加10% 護符充能獲取〔套用數值〕 (10% increased Charm Charges gained) | 主題 藥劑、護符與資源層數 | 50420, 51241, 54984 |
| 14001 | 護符充能消耗 (Charm Charges Used) | 減少6% 護符充能使用〔套用數值〕 (6% reduced Charm Charges used) | 主題 藥劑、護符與資源層數 | 1631, 56893 |
| 38497 | 護符充能消耗 (Charm Charges Used) | 減少6% 護符充能使用〔套用數值〕 (6% reduced Charm Charges used) | 主題 藥劑、護符與資源層數 | 43522, 62803 |
| 43522 | 護符充能消耗 (Charm Charges Used) | 減少6% 護符充能使用〔套用數值〕 (6% reduced Charm Charges used) | 主題 藥劑、護符與資源層數 | 33099, 38463, 38497 |
| 1631 | 護符持續時間 (Charm Duration) | 增加10% 護符效果持續時間〔套用數值〕 (10% increased Charm Effect Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 14001, 14658, 29049 |
| 29049 | 護符持續時間 (Charm Duration) | 增加10% 護符效果持續時間〔套用數值〕 (10% increased Charm Effect Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 1631, 56893 |
| 11094 | 護符效果 (Charm Effect) | 增加10%對你生效的護符效果〔套用數值〕 (Charms applied to you have 10% increased Effect) | 主題 藥劑、護符與資源層數 | 34483, 59303 |
| 30252 | 護符效果 (Charm Effect) | 增加10%對你生效的護符效果〔套用數值〕 (Charms applied to you have 10% increased Effect) | 主題 藥劑、護符與資源層數 | 20049, 48135 |
| 48462 | 護符效果 (Charm Effect) | 增加10%對你生效的護符效果〔套用數值〕 (Charms applied to you have 10% increased Effect) | 主題 藥劑、護符與資源層數 | 34483, 62803 |
| 1091 | 你身上的冰緩效果 (Chill Effect on You) | 減少10% 你所承受的冰緩效果〔套用數值〕 (10% reduced Effect of Chill on you) | 主題 中毒、流血與其他異常 | 13333, 48699 |
| 5692 | 冰緩幅度 (Chill Magnitude) | 增加12%你所施加之冰緩的幅度〔套用數值〕 (12% increased Magnitude of Chill you inflict) | 主題 中毒、流血與其他異常 | 8406, 35708, 41154 |
| 11337 | 冰緩幅度 (Chill Magnitude) | 增加15%你所施加之[Chill\|冰緩]的[BuffMagnitude\|幅度] (15% increased Magnitude of Chill you inflict) | 主題 中毒、流血與其他異常 | 23427, 29369, 44455 |
| 29369 | 冰緩幅度 (Chill Magnitude) | 增加15%你所施加之[Chill\|冰緩]的[BuffMagnitude\|幅度] (15% increased Magnitude of Chill you inflict) | 主題 中毒、流血與其他異常 | 11337, 41669 |
| 35708 | 冰緩幅度 (Chill Magnitude) | 增加12%你所施加之冰緩的幅度〔套用數值〕 (12% increased Magnitude of Chill you inflict) | 主題 中毒、流血與其他異常 | 2863, 5692, 33601 |
| 14890 | 冰緩幅度和持續時間 (Chill Magnitude and Duration) | 敵人被冰緩的持續時間延長10%〔套用數值〕 (10% increased Chill Duration on Enemies)<br>增加10%你所施加之冰緩的幅度〔套用數值〕 (10% increased Magnitude of Chill you inflict) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 21080, 27095 |
| 55572 | 冰冷和火焰傷害 (Cold and Fire Damage) | 增加 10% 火焰傷害 (10% increased Fire Damage)<br>增加 10% 冰冷傷害 (10% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4627, 57626 |
| 57626 | 冰冷和火焰傷害 (Cold and Fire Damage) | 增加 10% 火焰傷害 (10% increased Fire Damage)<br>增加 10% 冰冷傷害 (10% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 36782, 55572 |
| 17044 | 冰冷和閃電傷害 (Cold and Lightning Damage) | 增加 8% 冰冷傷害 (8% increased Cold Damage)<br>增加 8% 閃電傷害 (8% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 23907, 60878 |
| 21560 | 冰冷和閃電傷害 (Cold and Lightning Damage) | 增加 8% 冰冷傷害 (8% increased Cold Damage)<br>增加 8% 閃電傷害 (8% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 35387, 44405, 49512 |
| 22851 | 冰冷和閃電傷害 (Cold and Lightning Damage) | 增加 8% 冰冷傷害 (8% increased Cold Damage)<br>增加 8% 閃電傷害 (8% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 50268, 63400 |
| 50268 | 冰冷和閃電傷害 (Cold and Lightning Damage) | 增加 8% 冰冷傷害 (8% increased Cold Damage)<br>增加 8% 閃電傷害 (8% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 2446, 22851 |
| 1700 | 冰冷傷害 (Cold Damage) | 增加 10% 冰冷傷害 (10% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 13333, 48699 |
| 4833 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 12099, 33852 |
| 8553 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 13693, 37415 |
| 12099 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4833, 44191 |
| 13333 | 冰冷傷害 (Cold Damage) | 增加 10% 冰冷傷害 (10% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 1091, 1700, 45497 |
| 14310 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 32340, 45377 |
| 19003 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3128, 12166, 22713 |
| 22713 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4959, 19003, 19722, 50121 |
| 23455 | 冰冷傷害 (Cold Damage) | 增加 10% 冰冷傷害 (10% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 47754, 49740, 55847 |
| 32340 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 14310, 24721 |
| 35387 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 21560, 23907 |
| 37415 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 8553, 51328 |
| 41669 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 29369, 44455, 55250, 59362 |
| 43653 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 26518, 48171 |
| 44191 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 12099, 50104 |
| 44455 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 11337, 41669, 52799, 56649, 60515, 62914 |
| 44560 | 冰冷傷害 (Cold Damage) | 增加 20% 冰冷傷害 (20% increased Cold Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 12940, 25570 |
| 45377 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 14310, 61403 |
| 47754 | 冰冷傷害 (Cold Damage) | 增加 10% 冰冷傷害 (10% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 17672, 23455 |
| 48171 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3218, 43653 |
| 50121 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 14446, 22713 |
| 51328 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 37415, 49938 |
| 60515 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 19955, 41972, 44455 |
| 62914 | 冰冷傷害 (Cold Damage) | 增加 12% 冰冷傷害 (12% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 23427, 44455, 47270 |
| 4806 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 336, 32183, 49388 |
| 20909 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 44891, 55835 |
| 28086 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 144, 57088 |
| 30959 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 296, 31778 |
| 31778 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 2344, 30959 |
| 32427 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 4456, 62844 |
| 44891 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 15775, 20909, 52537 |
| 52537 | 冰冷穿透 (Cold Penetration) | 增加10%你所施加之冰緩的幅度〔套用數值〕 (10% increased Magnitude of Chill you inflict) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 44891, 55835 |
| 54557 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 9421, 57088 |
| 55250 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 41669, 56649 |
| 56649 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 41972, 44455, 55250 |
| 57088 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 28086, 54557 |
| 62844 | 冰冷穿透 (Cold Penetration) | 傷害穿透 6% 冰冷抗性 (Damage Penetrates 6% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 18086, 32427 |
| 8421 | 冰冷抗性 (Cold Resistance) | +5% 冰冷抗性〔套用數值〕 (+5% to Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 35404, 53123 |
| 35404 | 冰冷抗性 (Cold Resistance) | +5% 冰冷抗性〔套用數值〕 (+5% to Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 8421, 43250 |
| 41414 | 冰冷抗性 (Cold Resistance) | +5% 冰冷抗性〔套用數值〕 (+5% to Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 4547, 62518 |
| 7888 | 連擊獲得 (Combo Gain) | 擊中時有10% 機率額外累積一個連擊〔套用數值〕 (10% Chance to build an additional Combo on Hit) | 主題 暴擊與傷害條件 | 17101, 28963, 37780 |
| 37780 | 連擊獲得 (Combo Gain) | 擊中時有10% 機率額外累積一個連擊〔套用數值〕 (10% Chance to build an additional Combo on Hit) | 主題 暴擊與傷害條件 | 3640, 7888 |
| 761 | 指令技能冷卻時間 (Command Skill Cooldown) | 召喚物增加25%號令技能 冷卻時間恢復率〔套用數值〕 (Minions have 25% increased Cooldown Recovery Rate for Command Skills) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 22133, 51052 |
| 6077 | 指令技能冷卻時間 (Command Skill Cooldown) | 召喚物增加20%號令技能 冷卻時間恢復率〔套用數值〕 (Minions have 20% increased Cooldown Recovery Rate for Command Skills) | 主題 生命與回復、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 8737, 35645 |
| 22133 | 指令技能冷卻時間 (Command Skill Cooldown) | 召喚物增加25%號令技能 冷卻時間恢復率〔套用數值〕 (Minions have 25% increased Cooldown Recovery Rate for Command Skills) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 761, 39857 |
| 35645 | 指令技能冷卻時間 (Command Skill Cooldown) | 召喚物增加20%號令技能 冷卻時間恢復率〔套用數值〕 (Minions have 20% increased Cooldown Recovery Rate for Command Skills) | 主題 生命與回復、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 6077 |
| 25927 | 指令技能傷害 (Command Skill Damage) | 增加20%[Minion\|召喚物]的[Command\|號令]技能造成的傷害〔套用數值〕 (Minions deal 20% increased Damage with Command Skills) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 8737, 32847 |
| 32847 | 指令技能傷害 (Command Skill Damage) | 增加20%[Minion\|召喚物]的[Command\|號令]技能造成的傷害〔套用數值〕 (Minions deal 20% increased Damage with Command Skills) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 25927 |
| 41511 | 指令技能傷害 (Command Skill Damage) | 增加15%[Minion\|召喚物]的[Command\|號令]技能造成的傷害〔套用數值〕 (Minions deal 15% increased Damage with Command Skills) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 8737, 35560 |
| 44684 | 盟友攻擊速度 (Companion Attack Speed) | 增加5%盟友的攻擊速度〔套用數值〕 (Companions have 5% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 5191, 28142 |
| 39495 | 盟友傷害 (Companion Damage) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 27048, 27705, 46386 |
| 39986 | 盟友傷害 (Companion Damage) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 46386, 57933 |
| 44309 | 盟友傷害 (Companion Damage) | 增加15%盟友造成的傷害〔套用數值〕 (Companions deal 15% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 36025, 44485 |
| 44485 | 盟友傷害 (Companion Damage) | 增加15%盟友造成的傷害〔套用數值〕 (Companions deal 15% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 7553, 44309 |
| 46386 | 盟友傷害 (Companion Damage) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 39495, 39986 |
| 57933 | 盟友傷害 (Companion Damage) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 16150, 39986 |
| 8789 | 盟友傷害和盟友生命 (Companion Damage and Companion Life) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage)<br>增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 16938, 18923, 63182 |
| 29930 | 盟友傷害和盟友生命 (Companion Damage and Companion Life) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage)<br>增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 16938, 22368, 32943, 37266, 47088, 63182 |
| 44699 | 盟友保留 (Companion Reservation) | 盟友技能增加8% 保留效率〔套用數值〕 (8% increased Reservation Efficiency of Companion Skills) | 主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 10315, 16150 |
| 50118 | 盟友抗性和生命 (Companion Resistance and Life) | Companions have +12% to all Elemental Resistances〔繁中待核對〕<br>增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life) | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 21784, 55450 |
| 12451 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加5% 冷卻恢復速度〔套用數值〕 (5% increased Cooldown Recovery Rate) | 主題 生命與回復、冷卻、範圍、持續時間與觸發 | 24922, 33751 |
| 14572 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加5% 冷卻恢復速度〔套用數值〕 (5% increased Cooldown Recovery Rate) | Duelist：Block and Parry Debuff Magnitude〔繁中待核對〕／增加3%格擋機率〔套用數值〕 (3% increased Block chance)<br>增加5%受招架減益效果的幅度〔套用數值〕 (5% increased Parried Debuff Magnitude)<br>Mercenary：冷卻時間恢復率 (Cooldown Recovery Rate)／增加5% 冷卻恢復速度〔套用數值〕 (5% increased Cooldown Recovery Rate)<br>旗標 isSwitchable<br>主題 生命與回復、防禦、抗性與承傷、冷卻、範圍、持續時間與觸發 | 11037, 49657 |
| 17796 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加5% 冷卻恢復速度〔套用數值〕 (5% increased Cooldown Recovery Rate) | 主題 生命與回復、冷卻、範圍、持續時間與觸發 | 12412, 22185, 55412 |
| 27405 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加6% 冷卻恢復速度〔套用數值〕 (6% increased Cooldown Recovery Rate) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、冷卻、範圍、持續時間與觸發 | 11464, 30781 |
| 33751 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加5% 冷卻恢復速度〔套用數值〕 (5% increased Cooldown Recovery Rate) | 主題 生命與回復、冷卻、範圍、持續時間與觸發 | 8810, 12451 |
| 57039 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加5% 冷卻恢復速度〔套用數值〕 (5% increased Cooldown Recovery Rate) | Duelist：Block and Parry Debuff Magnitude〔繁中待核對〕／增加3%格擋機率〔套用數值〕 (3% increased Block chance)<br>增加5%受招架減益效果的幅度〔套用數值〕 (5% increased Parried Debuff Magnitude)<br>Mercenary：冷卻時間恢復率 (Cooldown Recovery Rate)／增加5% 冷卻恢復速度〔套用數值〕 (5% increased Cooldown Recovery Rate)<br>旗標 isSwitchable<br>主題 生命與回復、防禦、抗性與承傷、冷卻、範圍、持續時間與觸發 | 11037, 44605 |
| 63772 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加6% 冷卻恢復速度〔套用數值〕 (6% increased Cooldown Recovery Rate) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、冷卻、範圍、持續時間與觸發 | 30781, 37888 |
| 26804 | 屍體 (Corpses) | 若你近期有消耗屍體，增加15% 傷害〔套用數值〕 (15% increased Damage if you have Consumed a Corpse Recently) | 主題 暴擊與傷害條件 | 25557, 55405, 59909 |
| 30539 | 屍體 (Corpses) | 5% chance to not destroy Corpses when Consuming them〔繁中待核對〕 | — | 25620, 59909 |
| 55405 | 屍體 (Corpses) | 若你近期有消耗屍體，增加15% 傷害〔套用數值〕 (15% increased Damage if you have Consumed a Corpse Recently) | 主題 暴擊與傷害條件 | 25620, 26804 |
| 59909 | 屍體 (Corpses) | 5% chance to not destroy Corpses when Consuming them〔繁中待核對〕 | — | 26804, 30539 |
| 27256 | Corrupted Blood Reduction〔繁中待核對〕 | 20% reduced additional Life Loss from Corrupted Blood〔繁中待核對〕 | 主題 生命與回復 | 29453, 32314 |
| 29453 | Corrupted Blood Reduction〔繁中待核對〕 | 20% reduced additional Life Loss from Corrupted Blood〔繁中待核對〕 | 主題 生命與回復 | 27256, 52880 |
| 9706 | Corrupted Blood Reduction and Physical Damage〔繁中待核對〕 | 10% reduced additional Life Loss from Corrupted Blood〔繁中待核對〕<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 生命與回復、暴擊與傷害條件 | 52880, 55958 |
| 19802 | Critical Armour Break〔繁中待核對〕 | Critical Hits Break 25% increased Armour〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 32562, 51299, 64399 |
| 28722 | Critical Armour Break〔繁中待核對〕 | Critical Hits Break 25% increased Armour〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 2511, 32562, 64399 |
| 64399 | Critical Armour Break〔繁中待核對〕 | Critical Hits Break 25% increased Armour〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 19802, 28722 |
| 23786 | Critical Bleeding Damage〔繁中待核對〕 | 增加15%你以暴擊施加之流血的幅度〔套用數值〕 (15% increased Magnitude of Bleeding you inflict with Critical Hits) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 33391, 49394 |
| 39570 | Critical Bleeding Damage〔繁中待核對〕 | 增加15%你以暴擊施加之流血的幅度〔套用數值〕 (15% increased Magnitude of Bleeding you inflict with Critical Hits) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 18923, 49394, 56330 |
| 49394 | Critical Bleeding Damage〔繁中待核對〕 | 增加15%你以暴擊施加之流血的幅度〔套用數值〕 (15% increased Magnitude of Bleeding you inflict with Critical Hits) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 23786, 39570 |
| 33391 | Critical Bleeding Damage and Bleeding Damage〔繁中待核對〕 | 你所施加之流血的幅度增加8%〔套用數值〕 (8% increased Magnitude of Bleeding you inflict)<br>增加10%你以暴擊施加之流血的幅度〔套用數值〕 (10% increased Magnitude of Bleeding you inflict with Critical Hits) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 23786, 49661, 56330 |
| 630 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 13419, 17548 |
| 3458 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 39569, 45609 |
| 4157 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | Monk：暴擊傷害 (Critical Damage)／增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus)<br>Shadow：暴擊傷害 (Critical Damage)／增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus)<br>旗標 isSwitchable<br>主題 暴擊與傷害條件 | 34168, 49220 |
| 6100 | 暴擊傷害 (Critical Damage) | 增加20%暴擊傷害加成〔套用數值〕 (20% increased Critical Damage Bonus) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 20963, 28223 |
| 6891 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 29959, 56265 |
| 8631 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 30979, 32660, 59256 |
| 13419 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 630, 14958, 61196 |
| 14958 | 暴擊傷害 (Critical Damage) | 若你近期未造成暴擊，暴撃傷害加成增加 20% (20% increased Critical Damage Bonus if you haven't dealt a Critical Hit Recently) | 主題 暴擊與傷害條件 | 13419, 17548 |
| 20024 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | Monk：暴擊傷害 (Critical Damage)／增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus)<br>Shadow：暴擊傷害 (Critical Damage)／增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus)<br>旗標 isSwitchable<br>主題 暴擊與傷害條件 | 42857, 44223 |
| 21017 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 14654, 26969, 55789 |
| 23915 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 26598, 41529 |
| 26319 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 14340, 30990 |
| 28223 | 暴擊傷害 (Critical Damage) | 增加20%暴擊傷害加成〔套用數值〕 (20% increased Critical Damage Bonus) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 6100, 59039 |
| 29959 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 722, 6891, 60362 |
| 32660 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 8631, 24483 |
| 34621 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 535, 16705, 38541 |
| 36602 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | Druid：變身狀態下的技能速度 (Skill Speed while Shapeshifted)／你變形期間，增加3%技能速度〔套用數值〕 (3% increased Skill Speed while Shapeshifted)<br>旗標 isSwitchable<br>主題 移動、攻速與施法速度、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 18465, 63209 |
| 38541 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 34621, 61601 |
| 39540 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | Druid：變身狀態下的技能速度 (Skill Speed while Shapeshifted)／你變形期間，增加3%技能速度〔套用數值〕 (3% increased Skill Speed while Shapeshifted)<br>旗標 isSwitchable<br>主題 移動、攻速與施法速度、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 18465, 50558, 55933 |
| 39569 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 3458, 7353, 48773 |
| 41529 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 21380, 23915 |
| 41665 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 50562, 55789 |
| 44223 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | Monk：暴擊傷害 (Critical Damage)／增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus)<br>Shadow：暴擊傷害 (Critical Damage)／增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus)<br>旗標 isSwitchable<br>主題 暴擊與傷害條件 | 20024, 49220 |
| 44420 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 28021, 61601 |
| 45609 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 3458, 56776 |
| 55088 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | Monk：暴擊傷害 (Critical Damage)／增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus)<br>Shadow：暴擊傷害 (Critical Damage)／增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus)<br>旗標 isSwitchable<br>主題 暴擊與傷害條件 | 34168, 61196 |
| 55596 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 8509, 39131, 45569 |
| 55789 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 21017, 41665 |
| 59039 | 暴擊傷害 (Critical Damage) | 增加20%暴擊傷害加成〔套用數值〕 (20% increased Critical Damage Bonus) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 18448, 28223 |
| 59256 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 8531, 8631 |
| 60362 | 暴擊傷害 (Critical Damage) | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 29959, 56265 |
| 7465 | Critical Damage against Enemies exited your Presence Recently〔繁中待核對〕 | 敵人若近期進入你的存在範圍，增加15%對其暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus against Enemies that have exited your Presence Recently) | 主題 暴擊與傷害條件 | 11509, 17664 |
| 11509 | Critical Damage against Enemies exited your Presence Recently〔繁中待核對〕 | 敵人若近期進入你的存在範圍，增加15%對其暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus against Enemies that have exited your Presence Recently) | 主題 暴擊與傷害條件 | 7465, 42118 |
| 21070 | Critical Damage against Stunned Enemies〔繁中待核對〕 | 15% increased Critical Damage Bonus against Stunned Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 43650, 57388 |
| 35048 | Critical Damage against Stunned Enemies〔繁中待核對〕 | 15% increased Critical Damage Bonus against Stunned Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 43650, 63114 |
| 43650 | Critical Damage and Critical Damage against Stunned Enemies〔繁中待核對〕 | 增加10%暴擊傷害加成〔套用數值〕 (10% increased Critical Damage Bonus)<br>10% increased Critical Damage Bonus against Stunned Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 21070, 26176, 35048, 53386 |
| 7353 | Critical Damage and reduced Armour, Evasion and Energy Shield〔繁中待核對〕 | 增加20%暴擊傷害加成〔套用數值〕 (20% increased Critical Damage Bonus)<br>減少10%護甲值、閃避和能量護盾〔套用數值〕 (10% reduced Armour, Evasion and Energy Shield) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 9046, 39569 |
| 9046 | Critical Damage and reduced Armour, Evasion and Energy Shield〔繁中待核對〕 | 增加20%暴擊傷害加成〔套用數值〕 (20% increased Critical Damage Bonus)<br>減少10%護甲值、閃避和能量護盾〔套用數值〕 (10% reduced Armour, Evasion and Energy Shield) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 7353, 56776 |
| 8509 | 對你的暴擊傷害加成 (Critical Damage Bonus on You) | 對你的擎中减少15% 暴擎傷害加成〔套用數值〕 (Hits against you have 15% reduced Critical Damage Bonus) | 主題 暴擊與傷害條件 | 55596, 59061 |
| 59061 | 對你的暴擊傷害加成 (Critical Damage Bonus on You) | 對你的擎中减少15% 暴擎傷害加成〔套用數值〕 (Hits against you have 15% reduced Critical Damage Bonus) | 主題 暴擊與傷害條件 | 8509, 28267 |
| 3336 | 消耗暴擊球時的暴擊傷害 (Critical Damage when consuming a Power Charge) | 20% increased Critical Damage Bonus if you've consumed a Power Charge in the past 8 seconds〔繁中待核對〕 | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 30615, 36231 |
| 30615 | 消耗暴擊球時的暴擊傷害 (Critical Damage when consuming a Power Charge) | 20% increased Critical Damage Bonus if you've consumed a Power Charge in the past 8 seconds〔繁中待核對〕 | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 3336, 65204 |
| 36231 | 消耗暴擊球時的暴擊傷害 (Critical Damage when consuming a Power Charge) | 20% increased Critical Damage Bonus if you've consumed a Power Charge in the past 8 seconds〔繁中待核對〕 | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 3336, 31765 |
| 38663 | Critical Damage while Readied〔繁中待核對〕 | Skills used while Readied have 20% increased Critical Damage Bonus〔繁中待核對〕 | 主題 暴擊與傷害條件 | 3516, 39564, 49618 |
| 30990 | Critical Hit Damage〔繁中待核對〕 | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 26319, 58939 |
| 33946 | Critical Hit Damage〔繁中待核對〕 | 增加 15% 暴擊傷害加成 (15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件 | 34074, 51048, 57227 |
| 57227 | Critical Hit Damage against Bleeding Enemies〔繁中待核對〕 | 增加15%對流血敵人的暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus against Bleeding Enemies) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 23259, 33946 |
| 11836 | 對受致盲者的暴擊 (Critical vs Blinded) | 增加15%對被致盲敵人的擊中傷害〔套用數值〕 (15% increased Damage with Hits against Blinded Enemies) | 主題 暴擊與傷害條件 | 32721, 53471 |
| 53471 | 對受致盲者的暴擊 (Critical vs Blinded) | 增加15%對被致盲敵人的擊中傷害〔套用數值〕 (15% increased Damage with Hits against Blinded Enemies) | 主題 暴擊與傷害條件 | 11836, 11871 |
| 31763 | Crossbow Critical Damage〔繁中待核對〕 | 增加15% 十字弓暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus with Crossbows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 33415, 54127 |
| 33415 | Crossbow Critical Damage〔繁中待核對〕 | 增加15% 十字弓暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus with Crossbows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 6178, 31763 |
| 3717 | 十字弓：傷害 (Crossbow Damage) | 增加12% 十字弓傷害〔套用數值〕 (12% increased Damage with Crossbows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 19998, 35653, 55802 |
| 19998 | 十字弓：傷害 (Crossbow Damage) | 增加12% 十字弓傷害〔套用數值〕 (12% increased Damage with Crossbows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3717, 44430 |
| 44430 | 十字弓：傷害 (Crossbow Damage) | 增加12% 十字弓傷害〔套用數值〕 (12% increased Damage with Crossbows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 7062, 19998 |
| 3995 | 十字弓：重新裝填速度 (Crossbow Reload Speed) | 增加15% 十字弓裝填速度〔套用數值〕 (15% increased Crossbow Reload speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 12311, 21274 |
| 12311 | 十字弓：重新裝填速度 (Crossbow Reload Speed) | 增加15% 十字弓裝填速度〔套用數值〕 (15% increased Crossbow Reload speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 3995, 64119 |
| 16680 | 十字弓：重新裝填速度 (Crossbow Reload Speed) | 增加15% 十字弓裝填速度〔套用數值〕 (15% increased Crossbow Reload speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 7062, 48137 |
| 25807 | 十字弓：重新裝填速度 (Crossbow Reload Speed) | 增加15% 十字弓裝填速度〔套用數值〕 (15% increased Crossbow Reload speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 53683, 65468 |
| 30082 | 十字弓：重新裝填速度 (Crossbow Reload Speed) | 增加15% 十字弓裝填速度〔套用數值〕 (15% increased Crossbow Reload speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 53683, 54127 |
| 48137 | 十字弓：重新裝填速度 (Crossbow Reload Speed) | 增加15% 十字弓裝填速度〔套用數值〕 (15% increased Crossbow Reload speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 16680, 33887 |
| 20467 | 撲殺門檻 (Culling Strike Threshold) | 增加5%撲殺門檻〔套用數值〕 (5% increased Culling Strike Threshold) | 主題 攻擊、武器與投射物 | 16786, 17702, 58312 |
| 49497 | 撲殺門檻 (Culling Strike Threshold) | 增加5%撲殺門檻〔套用數值〕 (5% increased Culling Strike Threshold) | 主題 攻擊、武器與投射物 | 23244, 58312 |
| 58312 | 撲殺門檻 (Culling Strike Threshold) | 增加5%撲殺門檻〔套用數值〕 (5% increased Culling Strike Threshold) | 主題 攻擊、武器與投射物 | 20467, 49497 |
| 21208 | 詛咒啟動速度和效果 (Curse Activation Speed and Effect) | 增加3% 詛咒幅度〔套用數值〕 (3% increased Curse Magnitudes)<br>詛咒啟動速度加快10%〔套用數值〕 (10% faster Curse Activation) | 主題 詛咒、印記、捷與戰吼 | 4328, 56336 |
| 54725 | 詛咒啟動速度和效果 (Curse Activation Speed and Effect) | 增加3% 詛咒幅度〔套用數值〕 (3% increased Curse Magnitudes)<br>詛咒啟動速度加快10%〔套用數值〕 (10% faster Curse Activation) | 主題 詛咒、印記、捷與戰吼 | 21748, 56336 |
| 56336 | 詛咒啟動速度和效果 (Curse Activation Speed and Effect) | 增加3% 詛咒幅度〔套用數值〕 (3% increased Curse Magnitudes)<br>詛咒啟動速度加快10%〔套用數值〕 (10% faster Curse Activation) | 主題 詛咒、印記、捷與戰吼 | 21208, 54725 |
| 8540 | 詛咒範圍 (Curse Area) | 增加10%詛咒效果範圍〔套用數值〕 (10% increased Area of Effect of Curses) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 8569, 45230 |
| 28229 | 詛咒範圍 (Curse Area) | 增加10%詛咒效果範圍〔套用數值〕 (10% increased Area of Effect of Curses) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 45230, 50485 |
| 45230 | 詛咒範圍 (Curse Area) | 增加10%詛咒效果範圍〔套用數值〕 (10% increased Area of Effect of Curses) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 8540, 28229 |
| 22710 | 詛咒持續時間 (Curse Duration) | 增加20% 詛咒的持續時間〔套用數值〕 (20% increased Curse Duration) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 26268, 45111 |
| 26268 | 詛咒持續時間 (Curse Duration) | 增加20% 詛咒的持續時間〔套用數值〕 (20% increased Curse Duration) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 22710, 59214 |
| 32009 | 詛咒持續時間 (Curse Duration) | 增加20% 詛咒的持續時間〔套用數值〕 (20% increased Curse Duration) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 36639, 36814 |
| 36639 | 詛咒持續時間 (Curse Duration) | 增加20% 詛咒的持續時間〔套用數值〕 (20% increased Curse Duration) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 32009, 62677 |
| 36814 | 詛咒持續時間 (Curse Duration) | 增加20% 詛咒的持續時間〔套用數值〕 (20% increased Curse Duration) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 16499, 32009 |
| 45111 | 詛咒持續時間 (Curse Duration) | 增加20% 詛咒的持續時間〔套用數值〕 (20% increased Curse Duration) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 14446, 22710 |
| 30061 | 詛咒效果 (Curse Effect) | 增加6% 詛咒幅度〔套用數值〕 (6% increased Curse Magnitudes) | 主題 詛咒、印記、捷與戰吼 | 31908, 55420 |
| 31908 | 詛咒效果 (Curse Effect) | 增加6% 詛咒幅度〔套用數值〕 (6% increased Curse Magnitudes) | 主題 詛咒、印記、捷與戰吼 | 5594, 30061 |
| 37991 | 詛咒效果 (Curse Effect) | 增加6% 詛咒幅度〔套用數值〕 (6% increased Curse Magnitudes) | 主題 詛咒、印記、捷與戰吼 | 40345, 52254 |
| 42290 | 詛咒效果 (Curse Effect) | 增加6% 詛咒幅度〔套用數值〕 (6% increased Curse Magnitudes) | 主題 詛咒、印記、捷與戰吼 | 38732, 52254 |
| 52254 | 詛咒效果 (Curse Effect) | 增加6% 詛咒幅度〔套用數值〕 (6% increased Curse Magnitudes) | 主題 詛咒、印記、捷與戰吼 | 37991, 42290 |
| 55420 | 詛咒效果 (Curse Effect) | 增加6% 詛咒幅度〔套用數值〕 (6% increased Curse Magnitudes) | 主題 詛咒、印記、捷與戰吼 | 30061, 50881, 55668 |
| 36474 | 對自己的詛咒效果 (Curse Effect on Self) | 減少在你身上的詛咒效果 15% (15% reduced effect of Curses on you) | 主題 詛咒、印記、捷與戰吼 | 24767, 31925 |
| 38596 | 對自己的詛咒效果 (Curse Effect on Self) | 減少在你身上的詛咒效果 15% (15% reduced effect of Curses on you) | 主題 詛咒、印記、捷與戰吼 | 31925, 35408 |
| 50107 | 對自己的詛咒效果 (Curse Effect on Self) | 減少在你身上的詛咒效果 15% (15% reduced effect of Curses on you) | 主題 詛咒、印記、捷與戰吼 | 5594, 50881 |
| 50881 | 對自己的詛咒效果 (Curse Effect on Self) | 減少在你身上的詛咒效果 15% (15% reduced effect of Curses on you) | 主題 詛咒、印記、捷與戰吼 | 50107, 55420 |
| 5066 | 你身上的詛咒效果 (Curse Effect on you) | 減少在你身上的詛咒效果 10% (10% reduced effect of Curses on you) | 主題 詛咒、印記、捷與戰吼 | 6714, 51788 |
| 51788 | 你身上的詛咒效果 (Curse Effect on you) | 減少在你身上的詛咒效果 10% (10% reduced effect of Curses on you) | 主題 詛咒、印記、捷與戰吼 | 5066, 10499 |
| 6714 | 自身詛咒效果和生命回復 (Curse Effect on you and Life Regeneration Rate) | 增加 5% 生命回復率 (5% increased Life Regeneration rate)<br>減少在你身上的詛咒效果 5% (5% reduced effect of Curses on you) | 主題 生命與回復、詛咒、印記、捷與戰吼 | 5066, 14340, 42583 |
| 35755 | 匕首：暴擊傷害 (Dagger Critical Damage) | 增加20%匕首的暴擊傷害加成〔套用數值〕 (20% increased Critical Damage Bonus with Daggers) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 54058, 56366 |
| 54058 | 匕首：暴擊傷害 (Dagger Critical Damage) | 增加20%匕首的暴擊傷害加成〔套用數值〕 (20% increased Critical Damage Bonus with Daggers) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 4423, 35755, 62001 |
| 3419 | 匕首傷害 (Dagger Damage) | 增加 12% 匕首的傷害 (12% increased Damage with Daggers) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 722, 20429, 30973 |
| 30973 | 匕首傷害 (Dagger Damage) | 增加 12% 匕首的傷害 (12% increased Damage with Daggers) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3419, 49320 |
| 49320 | 匕首傷害 (Dagger Damage) | 增加 12% 匕首的傷害 (12% increased Damage with Daggers) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 30973, 52215 |
| 52215 | 匕首傷害 (Dagger Damage) | 增加 12% 匕首的傷害 (12% increased Damage with Daggers) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 49320, 56366 |
| 632 | 匕首：速度 (Dagger Speed) | 使用匕首類武器時增加 3% 攻擊速度 (3% increased Attack Speed with Daggers) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 28797, 56366 |
| 20429 | 匕首：速度 (Dagger Speed) | 使用匕首類武器時增加 3% 攻擊速度 (3% increased Attack Speed with Daggers) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 3419, 28797 |
| 28797 | 匕首：速度 (Dagger Speed) | 使用匕首類武器時增加 3% 攻擊速度 (3% increased Attack Speed with Daggers) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 632, 20429 |
| 1915 | 傷害 (Damage) | 增加20%對不死敵人的傷害〔套用數值〕 (20% increased damage against Undead enemies) | 主題 暴擊與傷害條件 | 48617, 60085 |
| 2200 | 傷害 (Damage) | 增加 10% 傷害 (10% increased Damage) | 主題 暴擊與傷害條件 | 35689, 61976 |
| 6266 | 傷害 (Damage) | 擊中惡魔時增加20% 傷害〔套用數值〕 (20% increased damage against Demons) | 主題 暴擊與傷害條件 | 48617, 60085 |
| 18822 | 傷害 (Damage) | 增加 10% 傷害 (10% increased Damage) | 主題 暴擊與傷害條件 | 21567, 47790, 49938 |
| 25570 | 傷害 (Damage) | 增加 12% 傷害 (12% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 21549, 27572, 37694, 44495, 44560, 64083 |
| 35689 | 傷害 (Damage) | 增加 10% 傷害 (10% increased Damage) | 主題 暴擊與傷害條件 | 2200, 34543 |
| 60085 | 傷害 (Damage) | 增加 10% 傷害 (10% increased Damage) | 主題 暴擊與傷害條件 | 1915, 6266, 11667, 15839, 38463 |
| 8938 | Damage after Consuming a Corpse〔繁中待核對〕 | 若你近期有消耗屍體，增加15% 傷害〔套用數值〕 (15% increased Damage if you have Consumed a Corpse Recently) | 主題 暴擊與傷害條件 | 4810, 61905 |
| 6660 | 對異常狀態者造成傷害 (Damage against Ailments) | 增加12%對受元素異常狀態影響的敵人的擊中傷害〔套用數值〕 (12% increased Damage with Hits against Enemies affected by Elemental Ailments) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 21572, 39050 |
| 15969 | 對異常狀態者造成傷害 (Damage against Ailments) | 增加12%對受元素異常狀態影響的敵人的擊中傷害〔套用數值〕 (12% increased Damage with Hits against Enemies affected by Elemental Ailments) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 15838, 41129, 59376 |
| 21572 | 對異常狀態者造成傷害 (Damage against Ailments) | 增加12%對受元素異常狀態影響的敵人的擊中傷害〔套用數值〕 (12% increased Damage with Hits against Enemies affected by Elemental Ailments) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 6660, 7526 |
| 24338 | 對異常狀態者造成傷害 (Damage against Ailments) | 增加12%對受元素異常狀態影響的敵人的擊中傷害〔套用數值〕 (12% increased Damage with Hits against Enemies affected by Elemental Ailments) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 41129, 48581 |
| 41129 | 對異常狀態者造成傷害 (Damage against Ailments) | 增加12%對受元素異常狀態影響的敵人的擊中傷害〔套用數值〕 (12% increased Damage with Hits against Enemies affected by Elemental Ailments) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 15969, 24338 |
| 51369 | 對燃燒敵人的傷害 (Damage against Burning Enemies) | 對燃燒敵人的擊中傷害增加14%〔套用數值〕 (14% increased Damage with Hits against Burning Enemies) | 主題 暴擊與傷害條件 | 27373, 45503, 56061 |
| 56061 | 對燃燒敵人的傷害 (Damage against Burning Enemies) | 對燃燒敵人的擊中傷害增加14%〔套用數值〕 (14% increased Damage with Hits against Burning Enemies) | 主題 暴擊與傷害條件 | 6544, 51369 |
| 17924 | 對貧血敵人造成的傷害 (Damage against Enemies on Low Life) | 對貧血的敵人增加24% 擊中傷害〔套用數值〕 (24% increased Damage with Hits against Enemies that are on Low Life) | 主題 生命與回復、暴擊與傷害條件 | 51867, 64995 |
| 64995 | 對貧血敵人造成的傷害 (Damage against Enemies on Low Life) | 對貧血的敵人增加24% 擊中傷害〔套用數值〕 (24% increased Damage with Hits against Enemies that are on Low Life) | 主題 生命與回復、暴擊與傷害條件 | 17924, 48670 |
| 13696 | Damage against Pinned Enemies〔繁中待核對〕 | 15% increased Damage with Hits against Pinned Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 10382, 32367, 64756 |
| 28087 | Damage against Pinned Enemies〔繁中待核對〕 | 15% increased Damage with Hits against Pinned Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 31820, 44733, 46572 |
| 46572 | Damage against Pinned Enemies〔繁中待核對〕 | 15% increased Damage with Hits against Pinned Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 28087, 52977 |
| 16938 | 傷害和盟友傷害 (Damage and Companion Damage) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage)<br>當你的盟友位於你的存在範圍內時，增加10%傷害〔套用數值〕 (10% increased Damage while your Companion is in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 8789, 29930, 32943 |
| 30910 | 傷害和盟友傷害 (Damage and Companion Damage) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage)<br>當你的盟友位於你的存在範圍內時，增加10%傷害〔套用數值〕 (10% increased Damage while your Companion is in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 18519, 51048, 59647 |
| 32943 | 傷害和盟友傷害 (Damage and Companion Damage) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage)<br>當你的盟友位於你的存在範圍內時，增加10%傷害〔套用數值〕 (10% increased Damage while your Companion is in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 16938, 29930 |
| 34702 | 傷害和盟友傷害 (Damage and Companion Damage) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage)<br>當你的盟友位於你的存在範圍內時，增加10%傷害〔套用數值〕 (10% increased Damage while your Companion is in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 16568, 54984, 55664, 63246 |
| 52440 | 傷害和盟友傷害 (Damage and Companion Damage) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage)<br>當你的盟友位於你的存在範圍內時，增加10%傷害〔套用數值〕 (10% increased Damage while your Companion is in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 53893, 55635 |
| 53893 | 傷害和盟友傷害 (Damage and Companion Damage) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage)<br>當你的盟友位於你的存在範圍內時，增加10%傷害〔套用數值〕 (10% increased Damage while your Companion is in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 21784, 52440 |
| 55635 | 傷害和盟友傷害 (Damage and Companion Damage) | 增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage)<br>當你的盟友位於你的存在範圍內時，增加10%傷害〔套用數值〕 (10% increased Damage while your Companion is in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 33722, 51807, 52440 |
| 15580 | 傷害和召喚物傷害 (Damage and Minion Damage) | 增加 15% 傷害 (15% increased Damage)<br>增加 15% 召喚物所造成的傷害 (Minions deal 15% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 49938, 61977 |
| 61471 | 傷害和召喚物傷害 (Damage and Minion Damage) | 增加 15% 傷害 (15% increased Damage)<br>增加 15% 召喚物所造成的傷害 (Minions deal 15% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 49153, 61977 |
| 61977 | 傷害和召喚物傷害 (Damage and Minion Damage) | 增加 15% 傷害 (15% increased Damage)<br>增加 15% 召喚物所造成的傷害 (Minions deal 15% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 15580, 61471 |
| 6748 | 魔力傷害 (Damage from Mana) | 生命值所受的 4% 傷害由魔力扣除 (4% of Damage is taken from Mana before Life) | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 48618, 62122 |
| 49976 | 魔力傷害 (Damage from Mana) | 生命值所受的 4% 傷害由魔力扣除 (4% of Damage is taken from Mana before Life) | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 47976, 62936 |
| 50817 | 魔力傷害 (Damage from Mana) | 生命值所受的 4% 傷害由魔力扣除 (4% of Damage is taken from Mana before Life) | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 4552, 61355 |
| 61355 | 魔力傷害 (Damage from Mana) | 生命值所受的 4% 傷害由魔力扣除 (4% of Damage is taken from Mana before Life) | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 29306, 50817 |
| 62122 | 魔力傷害 (Damage from Mana) | 生命值所受的 4% 傷害由魔力扣除 (4% of Damage is taken from Mana before Life) | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 4295, 6748 |
| 62936 | 魔力傷害 (Damage from Mana) | 生命值所受的 4% 傷害由魔力扣除 (4% of Damage is taken from Mana before Life) | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 49976, 51891 |
| 11472 | Damage if Consumed Frenzy Charge〔繁中待核對〕 | 15% increased Damage if you've consumed a Frenzy Charge in the past 8 seconds〔繁中待核對〕 | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 19880, 40270, 59390 |
| 19880 | Damage if Consumed Frenzy Charge〔繁中待核對〕 | 15% increased Damage if you've consumed a Frenzy Charge in the past 8 seconds〔繁中待核對〕 | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 11472, 26598, 59390 |
| 27078 | Damage if Consumed Frenzy Charge〔繁中待核對〕 | 15% increased Damage if you've consumed a Frenzy Charge in the past 8 seconds〔繁中待核對〕 | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 17118, 30323, 35604 |
| 35604 | Damage if Consumed Frenzy Charge〔繁中待核對〕 | 15% increased Damage if you've consumed a Frenzy Charge in the past 8 seconds〔繁中待核對〕 | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 9005, 27078 |
| 59390 | Damage if Consumed Frenzy Charge〔繁中待核對〕 | 15% increased Damage if you've consumed a Frenzy Charge in the past 8 seconds〔繁中待核對〕 | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 11472, 19880 |
| 4981 | Damage Redirection to Totem〔繁中待核對〕 | 擊中傷害在扣除你的生命前，其5% 傷害先從距離你最近的圖騰扣除生命〔套用數值〕 (5% of Damage from Hits is taken from your nearest Totem's Life before you) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 26397, 60938 |
| 41010 | Damage Redirection to Totem〔繁中待核對〕 | 擊中傷害在扣除你的生命前，其10% 傷害先從距離你最近的圖騰扣除生命〔套用數值〕 (10% of Damage from Hits is taken from your nearest Totem's Life before you) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 5660, 25823 |
| 15892 | 對破甲敵人的傷害 (Damage vs Armour Broken Enemies) | 增加20%對完全破甲敵人造成的傷害〔套用數值〕 (20% increased Damage against Enemies with Fully Broken Armour) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 13482, 51129 |
| 30136 | 對破甲敵人的傷害 (Damage vs Armour Broken Enemies) | 增加20%對完全破甲敵人造成的傷害〔套用數值〕 (20% increased Damage against Enemies with Fully Broken Armour) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 13482, 22626 |
| 4467 | 對受致盲者傷害 (Damage vs Blinded) | 增加15%對被致盲敵人的擊中傷害〔套用數值〕 (15% increased Damage with Hits against Blinded Enemies) | 主題 暴擊與傷害條件 | 8302, 42347 |
| 5988 | 對受致盲者傷害 (Damage vs Blinded) | 增加15%對被致盲敵人的擊中傷害〔套用數值〕 (15% increased Damage with Hits against Blinded Enemies) | 主題 暴擊與傷害條件 | 38459, 61373 |
| 8302 | 對受致盲者傷害 (Damage vs Blinded) | 增加15%對被致盲敵人的擊中傷害〔套用數值〕 (15% increased Damage with Hits against Blinded Enemies) | 主題 暴擊與傷害條件 | 4467, 42974 |
| 11871 | 對受致盲者傷害 (Damage vs Blinded) | 增加15%對被致盲敵人的擊中傷害〔套用數值〕 (15% increased Damage with Hits against Blinded Enemies) | 主題 暴擊與傷害條件 | 17088, 47235, 53471 |
| 61373 | 對受致盲者傷害 (Damage vs Blinded) | 增加15%對被致盲敵人的擊中傷害〔套用數值〕 (15% increased Damage with Hits against Blinded Enemies) | 主題 暴擊與傷害條件 | 5988, 63610, 65009 |
| 21945 | 擊中時目眩 (Damage vs Dazed Enemies) | 增加15%對目眩敵人的傷害〔套用數值〕 (15% increased Damage against Dazed Enemies) | 主題 暴擊與傷害條件 | 14262, 26572, 39128, 54545, 61718 |
| 61718 | 擊中時目眩 (Damage vs Dazed Enemies) | 增加15%對目眩敵人的傷害〔套用數值〕 (15% increased Damage against Dazed Enemies) | 主題 暴擊與傷害條件 | 21945, 38342 |
| 52576 | 對禁錮者的傷害 (Damage vs Immobilised) | 20% increased Damage against Immobilised Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件 | 27853, 64550 |
| 64550 | 對禁錮者的傷害 (Damage vs Immobilised) | 20% increased Damage against Immobilised Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件 | 22532, 52576 |
| 27853 | 對禁錮者的傷害和累積 (Damage vs Immobilised and Buildup) | 10% increased Damage against Immobilised Enemies〔繁中待核對〕<br>增加8%禁錮累積〔套用數值〕 (8% increased Immobilisation Buildup) | 主題 暴擊與傷害條件 | 3365, 42250, 52576 |
| 2993 | Damage while Buried Blade in Presence〔繁中待核對〕 | 12% increased Damage while a Buried Blade is in your Presence〔繁中待核對〕 | 主題 暴擊與傷害條件 | 9675, 53600 |
| 6523 | Damage while Buried Blade in Presence〔繁中待核對〕 | 12% increased Damage while a Buried Blade is in your Presence〔繁中待核對〕 | 主題 暴擊與傷害條件 | 9675, 37612, 57376 |
| 9675 | Damage while Buried Blade in Presence〔繁中待核對〕 | 12% increased Damage while a Buried Blade is in your Presence〔繁中待核對〕 | 主題 暴擊與傷害條件 | 2993, 6523 |
| 40396 | Damage while Buried Blade in Presence〔繁中待核對〕 | 12% increased Damage while a Buried Blade is in your Presence〔繁中待核對〕 | 主題 暴擊與傷害條件 | 43857, 49444 |
| 43857 | Damage while Buried Blade in Presence〔繁中待核對〕 | 12% increased Damage while a Buried Blade is in your Presence〔繁中待核對〕 | 主題 暴擊與傷害條件 | 40396, 53237 |
| 49444 | Damage while Buried Blade in Presence〔繁中待核對〕 | 12% increased Damage while a Buried Blade is in your Presence〔繁中待核對〕 | 主題 暴擊與傷害條件 | 28304, 40396 |
| 16691 | Damage while Leeching〔繁中待核對〕 | 偷取生命時，增加15% 傷害〔套用數值〕 (15% increased Damage while Leeching Life) | 主題 生命與回復、暴擊與傷害條件 | 8827, 21716 |
| 24178 | 盟友存在範圍傷害 (Damage with Companion in Presence) | 當你的盟友位於你的存在範圍內時，增加12%傷害〔套用數值〕 (12% increased Damage while your Companion is in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 32655, 40333 |
| 40333 | 盟友存在範圍傷害 (Damage with Companion in Presence) | 當你的盟友位於你的存在範圍內時，增加12%傷害〔套用數值〕 (12% increased Damage while your Companion is in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 24178, 42998 |
| 42998 | 盟友存在範圍傷害 (Damage with Companion in Presence) | 當你的盟友位於你的存在範圍內時，增加12%傷害〔套用數值〕 (12% increased Damage while your Companion is in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 40333, 43102 |
| 43102 | 盟友存在範圍傷害 (Damage with Companion in Presence) | 當你的盟友位於你的存在範圍內時，增加12%傷害〔套用數值〕 (12% increased Damage while your Companion is in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 30197, 42118, 42998 |
| 26572 | 目眩幅度 (Daze Magnitude) | 增加15%目眩幅度〔套用數值〕 (15% increased Magnitude of Daze) | — | 21945, 47514 |
| 39128 | 目眩幅度 (Daze Magnitude) | 增加15%目眩幅度〔套用數值〕 (15% increased Magnitude of Daze) | — | 21945, 47514 |
| 54545 | 目眩幅度 (Daze Magnitude) | 增加15%目眩幅度〔套用數值〕 (15% increased Magnitude of Daze) | — | 21945, 38342 |
| 11764 | 減益效果失效 (Debuff Expiry) | 加速減益效果失效10%〔套用數值〕 (Debuffs on you expire 10% faster) | — | 24240, 38878 |
| 34898 | 減益效果失效 (Debuff Expiry) | 加速減益效果失效10%〔套用數值〕 (Debuffs on you expire 10% faster) | — | 38463, 38878 |
| 38878 | 減益效果失效 (Debuff Expiry) | 加速減益效果失效10%〔套用數值〕 (Debuffs on you expire 10% faster) | — | 11764, 34898 |
| 11330 | 減益效果失效速度 (Debuff Expiry Rate) | 加速減益效果失效10%〔套用數值〕 (Debuffs on you expire 10% faster) | — | 22185, 25211 |
| 22185 | 減益效果失效速度 (Debuff Expiry Rate) | 加速減益效果失效10%〔套用數值〕 (Debuffs on you expire 10% faster) | — | 11330, 17796, 54521 |
| 3437 | 腐化輔助 (Decay) | 17% increased Decay inflicted〔繁中待核對〕 | — | 8480, 46643 |
| 8480 | 腐化輔助 (Decay) | 17% increased Decay inflicted〔繁中待核對〕 | — | 3437, 11679 |
| 21377 | 腐化輔助 (Decay) | 17% increased Decay inflicted〔繁中待核對〕 | — | 45922, 53756 |
| 33104 | 腐化輔助 (Decay) | 17% increased Decay inflicted〔繁中待核對〕 | — | 14799, 56176 |
| 42064 | 腐化輔助 (Decay) | 17% increased Decay inflicted〔繁中待核對〕 | — | 47177, 56176 |
| 45922 | 腐化輔助 (Decay) | 17% increased Decay inflicted〔繁中待核對〕 | — | 2226, 21377 |
| 46643 | 腐化輔助 (Decay) | 17% increased Decay inflicted〔繁中待核對〕 | — | 3437, 7706 |
| 53756 | 腐化輔助 (Decay) | 17% increased Decay inflicted〔繁中待核對〕 | — | 14446, 21377 |
| 56176 | 腐化輔助 (Decay) | 17% increased Decay inflicted〔繁中待核對〕 | — | 33104, 42064 |
| 16568 | 防禦和盟友生命 (Defences and Companion Life) | 增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life)<br>當你的盟友在你的存在範圍內時，增加10%護甲、閃避與能量護盾〔套用數值〕 (10% increased Armour, Evasion and Energy Shield while your Companion is in your Presence) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 34702, 60992 |
| 22368 | 防禦和盟友生命 (Defences and Companion Life) | 增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life)<br>當你的盟友在你的存在範圍內時，增加10%護甲、閃避與能量護盾〔套用數值〕 (10% increased Armour, Evasion and Energy Shield while your Companion is in your Presence) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 29930, 63182 |
| 27048 | 防禦和盟友生命 (Defences and Companion Life) | 增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life)<br>當你的盟友在你的存在範圍內時，增加10%護甲、閃避與能量護盾〔套用數值〕 (10% increased Armour, Evasion and Energy Shield while your Companion is in your Presence) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 39495, 47375 |
| 47375 | 防禦和盟友生命 (Defences and Companion Life) | 增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life)<br>當你的盟友在你的存在範圍內時，增加10%護甲、閃避與能量護盾〔套用數值〕 (10% increased Armour, Evasion and Energy Shield while your Companion is in your Presence) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 27048, 63618 |
| 51807 | 防禦和盟友生命 (Defences and Companion Life) | 增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life)<br>當你的盟友在你的存在範圍內時，增加10%護甲、閃避與能量護盾〔套用數值〕 (10% increased Armour, Evasion and Energy Shield while your Companion is in your Presence) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 55635, 57089 |
| 57089 | 防禦和盟友生命 (Defences and Companion Life) | 增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life)<br>當你的盟友在你的存在範圍內時，增加10%護甲、閃避與能量護盾〔套用數值〕 (10% increased Armour, Evasion and Energy Shield while your Companion is in your Presence) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 51807, 55450 |
| 59647 | 防禦和盟友生命 (Defences and Companion Life) | 增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life)<br>當你的盟友在你的存在範圍內時，增加10%護甲、閃避與能量護盾〔套用數值〕 (10% increased Armour, Evasion and Energy Shield while your Companion is in your Presence) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 8791, 30910 |
| 63182 | 防禦和盟友生命 (Defences and Companion Life) | 增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life)<br>當你的盟友在你的存在範圍內時，增加10%護甲、閃避與能量護盾〔套用數值〕 (10% increased Armour, Evasion and Energy Shield while your Companion is in your Presence) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 8789, 22368, 29930 |
| 63618 | 防禦和盟友生命 (Defences and Companion Life) | 增加12%盟友的最大生命〔套用數值〕 (Companions have 12% increased maximum Life)<br>當你的盟友在你的存在範圍內時，增加10%護甲、閃避與能量護盾〔套用數值〕 (10% increased Armour, Evasion and Energy Shield while your Companion is in your Presence) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 31129, 47375 |
| 2560 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 20044, 53272 |
| 3170 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 22811, 65161 |
| 3994 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 9089, 37951 |
| 17994 | 偏斜 (Deflection) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating) | 主題 防禦、抗性與承傷 | 22565, 63541 |
| 20044 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 2560, 30736 |
| 20779 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 43431, 50239 |
| 22329 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 32891, 38463, 58526 |
| 22565 | 偏斜 (Deflection) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating) | 主題 防禦、抗性與承傷 | 17994, 26648 |
| 24963 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 21274, 32555, 42169 |
| 26648 | 偏斜 (Deflection) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating) | 主題 防禦、抗性與承傷 | 22565, 24256, 52125 |
| 30736 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 20044, 52180 |
| 32555 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 9535, 24963, 43431 |
| 37951 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 3994, 41020, 54984 |
| 40632 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 48889, 49993 |
| 41020 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 9089, 37951 |
| 42169 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 24963, 61309 |
| 43431 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 20779, 32555, 38814 |
| 44522 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 47831, 63762 |
| 48889 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 28038, 40632, 56488 |
| 49993 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 7526, 40632, 64434 |
| 53272 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 2560, 2582 |
| 58526 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 22329, 50673 |
| 63762 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 34541, 44522 |
| 65161 | 偏斜 (Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating) | 主題 防禦、抗性與承傷 | 3170, 15625 |
| 3203 | 偏斜和能量護盾延遲 (Deflection and Energy Shield Delay) | 獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 28464, 30562 |
| 15343 | 偏斜和能量護盾延遲 (Deflection and Energy Shield Delay) | 獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 15775, 58692, 60239 |
| 21227 | 偏斜和能量護盾延遲 (Deflection and Energy Shield Delay) | 獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 36290, 52971 |
| 23046 | 偏斜和能量護盾延遲 (Deflection and Energy Shield Delay) | 獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 36290, 47976 |
| 26556 | 偏斜和能量護盾延遲 (Deflection and Energy Shield Delay) | 獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 58593, 58692, 59657 |
| 28464 | 偏斜和能量護盾延遲 (Deflection and Energy Shield Delay) | 獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 3203, 8908 |
| 36290 | 偏斜和能量護盾延遲 (Deflection and Energy Shield Delay) | 獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 21227, 23046 |
| 47831 | 偏斜和能量護盾延遲 (Deflection and Energy Shield Delay) | 獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 8734, 44522, 49996 |
| 51040 | 偏斜和能量護盾延遲 (Deflection and Energy Shield Delay) | 獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 9652, 58779 |
| 58692 | 偏斜和能量護盾延遲 (Deflection and Energy Shield Delay) | 獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 15343, 26556 |
| 58779 | 偏斜和能量護盾延遲 (Deflection and Energy Shield Delay) | 獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 327, 23822, 47976, 51040 |
| 331 | 偏斜及閃避 (Deflection and Evasion) | 增加 8% 閃避值 (8% increased Evasion Rating)<br>獲得等同4% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 4% of Evasion Rating) | 主題 防禦、抗性與承傷 | 32891, 42103 |
| 14539 | 偏斜及閃避 (Deflection and Evasion) | 增加 8% 閃避值 (8% increased Evasion Rating)<br>獲得等同4% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 4% of Evasion Rating) | 主題 防禦、抗性與承傷 | 38728, 44776 |
| 32891 | 偏斜及閃避 (Deflection and Evasion) | 增加 8% 閃避值 (8% increased Evasion Rating)<br>獲得等同4% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 4% of Evasion Rating) | 主題 防禦、抗性與承傷 | 331, 22329, 30657 |
| 38728 | 偏斜及閃避 (Deflection and Evasion) | 增加 8% 閃避值 (8% increased Evasion Rating)<br>獲得等同4% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 4% of Evasion Rating) | 主題 防禦、抗性與承傷 | 14539, 51707 |
| 62427 | 偏斜值 (Deflection Rating) | 增加4% 偏斜值〔套用數值〕 (4% increased Deflection Rating) | 主題 防禦、抗性與承傷 | 41263, 42103, 50673 |
| 15590 | 引爆器範圍 (Detonator Area) | 引爆器技能增加8% 效果範圍〔套用數值〕 (Detonator skills have 8% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 9737, 26356 |
| 57863 | 引爆器範圍 (Detonator Area) | 引爆器技能增加8% 效果範圍〔套用數值〕 (Detonator skills have 8% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 3999, 26356 |
| 472 | 敏捷 (Dexterity) | +8敏捷〔套用數值〕 (+8 to Dexterity) | 主題 屬性與門檻 | 3744, 34813 |
| 2334 | 敏捷 (Dexterity) | +8敏捷〔套用數值〕 (+8 to Dexterity) | 主題 屬性與門檻 | 3209, 58397, 65091 |
| 3744 | 敏捷 (Dexterity) | +8敏捷〔套用數值〕 (+8 to Dexterity) | 主題 屬性與門檻 | 472, 5332 |
| 14769 | 敏捷 (Dexterity) | +8敏捷〔套用數值〕 (+8 to Dexterity) | 主題 屬性與門檻 | 34623, 40471 |
| 19338 | 敏捷 (Dexterity) | +8敏捷〔套用數值〕 (+8 to Dexterity) | 主題 屬性與門檻 | 60, 58397 |
| 24070 | 敏捷 (Dexterity) | +8敏捷〔套用數值〕 (+8 to Dexterity) | 主題 屬性與門檻 | 35696, 58397 |
| 31647 | 敏捷 (Dexterity) | +8敏捷〔套用數值〕 (+8 to Dexterity) | 主題 屬性與門檻 | 23305, 58397 |
| 38776 | 敏捷 (Dexterity) | +8敏捷〔套用數值〕 (+8 to Dexterity) | 主題 屬性與門檻 | 32976, 57816 |
| 40471 | 敏捷 (Dexterity) | +8敏捷〔套用數值〕 (+8 to Dexterity) | 主題 屬性與門檻 | 7847, 14769, 19027 |
| 49485 | 敏捷 (Dexterity) | +8敏捷〔套用數值〕 (+8 to Dexterity) | 主題 屬性與門檻 | 12174, 42118, 49107 |
| 57816 | 敏捷 (Dexterity) | +8敏捷〔套用數值〕 (+8 to Dexterity) | 主題 屬性與門檻 | 364, 38776 |
| 4377 | 雙持武器：命中 (Dual Wielding Accuracy) | 雙持時增加10% 攻擊傷害〔套用數值〕 (10% increased Attack Damage while Dual Wielding) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 45488, 50273 |
| 50273 | 雙持武器：傷害 (Dual Wielding Damage) | 雙持時增加10% 攻擊傷害〔套用數值〕 (10% increased Attack Damage while Dual Wielding) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3131, 4377, 47893, 63267 |
| 63267 | 雙持武器：傷害 (Dual Wielding Damage) | 雙持時增加10% 攻擊傷害〔套用數值〕 (10% increased Attack Damage while Dual Wielding) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 50273, 65424 |
| 65424 | 雙持武器：傷害 (Dual Wielding Damage) | 雙持時增加10% 攻擊傷害〔套用數值〕 (10% increased Attack Damage while Dual Wielding) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 58109, 63267 |
| 3131 | 雙持武器：速度 (Dual Wielding Speed) | 雙持武器時增加 3% 攻擊速度 (3% increased Attack Speed while Dual Wielding) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 2394, 50273 |
| 47893 | 雙持武器：速度 (Dual Wielding Speed) | 雙持武器時增加 3% 攻擊速度 (3% increased Attack Speed while Dual Wielding) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 50273, 57774 |
| 57774 | 雙持武器：速度 (Dual Wielding Speed) | 雙持武器時增加 3% 攻擊速度 (3% increased Attack Speed while Dual Wielding) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 47893, 49657 |
| 13294 | 持續時間 (Duration) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 20718, 39990 |
| 20718 | 持續時間 (Duration) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 13294, 30979 |
| 4046 | 觸電累積 (Electrocute Buildup) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 29402, 38270 |
| 5564 | 觸電累積 (Electrocute Buildup) | 增加15%觸電累積〔套用數值〕 (15% increased Electrocute Buildup) | 主題 中毒、流血與其他異常 | 48833, 63585 |
| 8875 | 觸電累積 (Electrocute Buildup) | 增加15%觸電累積〔套用數值〕 (15% increased Electrocute Buildup) | 主題 中毒、流血與其他異常 | 7275, 23724 |
| 23724 | 觸電累積 (Electrocute Buildup) | 增加15%觸電累積〔套用數值〕 (15% increased Electrocute Buildup) | 主題 中毒、流血與其他異常 | 8875, 38270 |
| 29402 | 觸電累積 (Electrocute Buildup) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 4046, 50687 |
| 62998 | 觸電累積 (Electrocute Buildup) | 增加15%觸電累積〔套用數值〕 (15% increased Electrocute Buildup) | 主題 中毒、流血與其他異常 | 20649, 63600 |
| 63600 | 觸電累積 (Electrocute Buildup) | 增加15%觸電累積〔套用數值〕 (15% increased Electrocute Buildup) | 主題 中毒、流血與其他異常 | 36364, 62998 |
| 5088 | 元素 (Elemental) | 元素技能增加3% 攻擊和施放速度〔套用數值〕 (3% increased Attack and Cast Speed with Elemental Skills) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透 | 16596, 49537, 59093 |
| 37304 | 元素 (Elemental) | 增加10%你所施加之冰緩的幅度〔套用數值〕 (10% increased Magnitude of Chill you inflict)<br>你所施加之感電的幅度增加 10% (10% increased Magnitude of Shock you inflict) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 336, 49388, 61921, 64543 |
| 49388 | 元素 (Elemental) | 增加10%你所施加之冰緩的幅度〔套用數值〕 (10% increased Magnitude of Chill you inflict)<br>你所施加之感電的幅度增加 10% (10% increased Magnitude of Shock you inflict) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 4806, 37304, 38215 |
| 38068 | 元素異常機率 (Elemental Ailment Chance) | 增加24%易燃幅度〔套用數值〕 (24% increased Flammability Magnitude)<br>增加 12% 冰凍累積 (12% increased Freeze Buildup)<br>增加 12% 感電機率 (12% increased chance to Shock) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 39752, 43139, 44498 |
| 51968 | 元素異常機率 (Elemental Ailment Chance) | 增加20%易燃幅度〔套用數值〕 (20% increased Flammability Magnitude)<br>增加10% 冰凍累積〔套用數值〕 (10% increased Freeze Buildup)<br>增加10% 感電機率〔套用數值〕 (10% increased chance to Shock) | Witch：物理傷害 (Physical Damage)／增加 12% 物理傷害 (12% increased Physical Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 22314, 51335 |
| 56409 | 元素異常機率 (Elemental Ailment Chance) | 增加24%易燃幅度〔套用數值〕 (24% increased Flammability Magnitude)<br>增加 12% 冰凍累積 (12% increased Freeze Buildup)<br>增加 12% 感電機率 (12% increased chance to Shock) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 25101, 43139, 65248 |
| 58362 | 元素異常機率 (Elemental Ailment Chance) | 增加20%易燃幅度〔套用數值〕 (20% increased Flammability Magnitude)<br>增加10% 冰凍累積〔套用數值〕 (10% increased Freeze Buildup)<br>增加10% 感電機率〔套用數值〕 (10% increased chance to Shock) | Witch：物理傷害 (Physical Damage)／增加 10% 物理傷害 (10% increased Physical Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 51335, 60230 |
| 39752 | 元素異常狀態持續時間 (Elemental Ailment Duration) | 敵人身上的點燃、感電和冰缓持續時間增加 10% (10% increased Duration of Ignite, Shock and Chill on Enemies) | 主題 法術、元素與穿透、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 5936, 38068 |
| 65248 | 元素異常狀態持續時間 (Elemental Ailment Duration) | 敵人身上的點燃、感電和冰缓持續時間增加 10% (10% increased Duration of Ignite, Shock and Chill on Enemies) | 主題 法術、元素與穿透、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 5936, 56409 |
| 8697 | 元素攻擊傷害 (Elemental Attack Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 30905, 38895, 62510 |
| 21495 | 元素攻擊傷害 (Elemental Attack Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 31433, 43044 |
| 28061 | 元素攻擊傷害 (Elemental Attack Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 35878, 37389 |
| 30905 | 元素攻擊傷害 (Elemental Attack Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 8697, 34201, 64140 |
| 35878 | 元素攻擊傷害 (Elemental Attack Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 28061, 50884 |
| 42794 | 元素攻擊傷害 (Elemental Attack Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 11825, 31433 |
| 51336 | 元素攻擊傷害 (Elemental Attack Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 53965, 56818, 64140 |
| 56818 | 元素攻擊傷害 (Elemental Attack Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 43423, 51336, 62510 |
| 62510 | 元素攻擊傷害 (Elemental Attack Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 8697, 17118, 56818 |
| 64140 | 元素攻擊傷害 (Elemental Attack Damage) | 增加12%攻擊元素傷害〔套用數值〕 (12% increased Elemental Damage with Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 3985, 30905, 51336 |
| 2446 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4059, 37164, 50268 |
| 3218 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 40803, 48171, 50629 |
| 5936 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 22439, 39752, 49512, 65248 |
| 9141 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5703, 13748, 35760 |
| 9414 | 元素傷害 (Elemental Damage) | 元素傷害增加 16% (16% increased Elemental Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 49734, 52993 |
| 10192 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | Witch：召喚物傷害 (Minion Damage)／增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 3823, 60230 |
| 13748 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 9141, 38338, 41029 |
| 16367 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5257, 5703, 60692 |
| 22314 | 元素傷害 (Elemental Damage) | 增加 8% 元素傷害 (8% increased Elemental Damage) | Witch：法術及召喚物傷害 (Spell and Minion Damage)／增加 8% 法術傷害 (8% increased Spell Damage)<br>召喚物增加 8% 傷害 (Minions deal 8% increased Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 22821, 45522, 51184, 51968 |
| 22359 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 35760, 55507, 60692 |
| 22439 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5936, 25101, 44498 |
| 22821 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | Witch：召喚物傷害 (Minion Damage)／增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 3823, 22314 |
| 23930 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 45383, 46024, 50629, 58295 |
| 24035 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 40783, 49804, 60741 |
| 24430 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3601, 38707, 50629, 63037 |
| 26739 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 7777, 43893 |
| 35760 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 9141, 22359 |
| 38338 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5257, 13748, 55507 |
| 43893 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 1433, 26739, 55101 |
| 45497 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 13333, 17057, 45885, 61170 |
| 50629 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3218, 23930, 24430 |
| 52993 | 元素傷害 (Elemental Damage) | 元素傷害增加 16% (16% increased Elemental Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 9414, 18081, 57242 |
| 55101 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 43893, 58016 |
| 55507 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 8569, 22359, 38338 |
| 60230 | 元素傷害 (Elemental Damage) | 增加 8% 元素傷害 (8% increased Elemental Damage) | Witch：法術及召喚物傷害 (Spell and Minion Damage)／增加 8% 法術傷害 (8% increased Spell Damage)<br>召喚物增加 8% 傷害 (Minions deal 8% increased Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 10192, 55909, 56935, 58362 |
| 60741 | 元素傷害 (Elemental Damage) | 增加 10% 元素傷害 (10% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 24035, 33922 |
| 8382 | 元素傷害和能量護盾延遲 (Elemental Damage and Energy Shield Delay) | 能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 31943, 61863 |
| 13359 | 元素傷害和能量護盾延遲 (Elemental Damage and Energy Shield Delay) | 能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 31943, 45885 |
| 31943 | 元素傷害和能量護盾延遲 (Elemental Damage and Energy Shield Delay) | 能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 8382, 13359 |
| 61863 | 元素傷害和能量護盾延遲 (Elemental Damage and Energy Shield Delay) | 能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 8382, 42045 |
| 33729 | 元素傷害和點燃幅度 (Elemental Damage and Flammability Magnitude) | 增加20%易燃幅度〔套用數值〕 (20% increased Flammability Magnitude)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 44204, 45712 |
| 44204 | 元素傷害和點燃幅度 (Elemental Damage and Flammability Magnitude) | 增加20%易燃幅度〔套用數值〕 (20% increased Flammability Magnitude)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 12611, 33729 |
| 45712 | 元素傷害和點燃幅度 (Elemental Damage and Flammability Magnitude) | 增加20%易燃幅度〔套用數值〕 (20% increased Flammability Magnitude)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 12887, 33729, 65009 |
| 144 | 元素傷害和冰凍累積 (Elemental Damage and Freeze Buildup) | 增加10% 冰凍累積〔套用數值〕 (10% increased Freeze Buildup)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 26098, 26598, 28086, 55208, 61246 |
| 61246 | 元素傷害和冰凍累積 (Elemental Damage and Freeze Buildup) | 增加10% 冰凍累積〔套用數值〕 (10% increased Freeze Buildup)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 144, 64213 |
| 64213 | 元素傷害和冰凍累積 (Elemental Damage and Freeze Buildup) | 增加10% 冰凍累積〔套用數值〕 (10% increased Freeze Buildup)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 12611, 61246 |
| 11873 | 元素傷害和魔力回復 (Elemental Damage and Mana Regeneration) | 增加 8% 魔力回復率 (8% increased Mana Regeneration Rate)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 50150, 62677 |
| 37279 | 元素傷害和魔力回復 (Elemental Damage and Mana Regeneration) | 增加 8% 魔力回復率 (8% increased Mana Regeneration Rate)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 41159, 50150 |
| 41159 | 元素傷害和魔力回復 (Elemental Damage and Mana Regeneration) | 增加 8% 魔力回復率 (8% increased Mana Regeneration Rate)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 27434, 37279 |
| 50150 | 元素傷害和魔力回復 (Elemental Damage and Mana Regeneration) | 增加 8% 魔力回復率 (8% increased Mana Regeneration Rate)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 11873, 37279 |
| 25700 | 元素傷害和感電機率 (Elemental Damage and Shock Chance) | 增加10% 感電機率〔套用數值〕 (10% increased chance to Shock)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 32155, 41096 |
| 32155 | 元素傷害和感電機率 (Elemental Damage and Shock Chance) | 增加10% 感電機率〔套用數值〕 (10% increased chance to Shock)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 12611, 25700 |
| 41096 | 元素傷害和感電機率 (Elemental Damage and Shock Chance) | 增加10% 感電機率〔套用數值〕 (10% increased chance to Shock)<br>增加 8% 元素傷害 (8% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 25700, 31345, 35901 |
| 296 | 元素穿透 (Elemental Penetration) | 傷害穿透敵人 3% 的元素抗性 (Damage Penetrates 3% of Enemy Elemental Resistances) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4140, 8145, 12992, 30959 |
| 22873 | 元素穿透 (Elemental Penetration) | 傷害穿透敵人 4% 的元素抗性 (Damage Penetrates 4% of Enemy Elemental Resistances) | 主題 法術、元素與穿透、暴擊與傷害條件 | 7777, 64318 |
| 61063 | 元素穿透 (Elemental Penetration) | 傷害穿透敵人 4% 的元素抗性 (Damage Penetrates 4% of Enemy Elemental Resistances) | 主題 法術、元素與穿透、暴擊與傷害條件 | 38535, 64318 |
| 64318 | 元素穿透 (Elemental Penetration) | 傷害穿透敵人 4% 的元素抗性 (Damage Penetrates 4% of Enemy Elemental Resistances) | 主題 法術、元素與穿透、暴擊與傷害條件 | 22873, 61063 |
| 3681 | 元素異常門檻 (Elemental Threshold) | 增加17%元素異常狀態門檻〔套用數值〕 (17% increased Elemental Ailment Threshold) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、中毒、流血與其他異常 | 8723, 57386 |
| 57386 | 元素異常門檻 (Elemental Threshold) | 增加17%元素異常狀態門檻〔套用數值〕 (17% increased Elemental Ailment Threshold) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、中毒、流血與其他異常 | 3681, 4621 |
| 3988 | 強化攻擊傷害 (Empowered Attack Damage) | 增加16%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 12418, 21387, 51832 |
| 12418 | 強化攻擊傷害 (Empowered Attack Damage) | 增加16%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3988, 15738, 50561, 51832 |
| 15247 | 強化攻擊傷害 (Empowered Attack Damage) | 增加16%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3949, 46683 |
| 21982 | 強化攻擊傷害 (Empowered Attack Damage) | 增加15%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 15% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 37612, 47371 |
| 42059 | 強化攻擊傷害 (Empowered Attack Damage) | 增加16%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 36333, 56112 |
| 47371 | 強化攻擊傷害 (Empowered Attack Damage) | 增加15%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 15% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 7668, 21982 |
| 50561 | 強化攻擊傷害 (Empowered Attack Damage) | 增加16%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 12418, 31373 |
| 59466 | 強化攻擊傷害 (Empowered Attack Damage) | 增加16%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 4015, 14777 |
| 62216 | 強化攻擊傷害 (Empowered Attack Damage) | 增加16%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 26070, 38130 |
| 62360 | 強化攻擊傷害 (Empowered Attack Damage) | 增加16%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 16% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 25014, 36333 |
| 3949 | 強化攻擊傷害和計算強度 (Empowered Attack Damage and Power Counted) | 增加8%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 8% increased Damage)<br>增加 5% 戰吼計算的總強度 (5% increased total Power counted by Warcries) | 主題 攻擊、武器與投射物、暴擊與傷害條件、詛咒、印記、捷與戰吼 | 15247, 27296, 39598 |
| 39598 | 強化攻擊傷害和計算強度 (Empowered Attack Damage and Power Counted) | 增加8%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 8% increased Damage)<br>增加 5% 戰吼計算的總強度 (5% increased total Power counted by Warcries) | 主題 攻擊、武器與投射物、暴擊與傷害條件、詛咒、印記、捷與戰吼 | 3949, 28613 |
| 52501 | 強化攻擊冰凍累積 (Empowered Attack Freeze Buildup) | 強化攻擊增加20% 冰凍冰凍累積〔套用數值〕 (20% increased Freeze Buildup with Empowered Attacks) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 12253, 60700 |
| 60700 | 強化攻擊冰凍累積 (Empowered Attack Freeze Buildup) | 強化攻擊增加20% 冰凍冰凍累積〔套用數值〕 (20% increased Freeze Buildup with Empowered Attacks) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 44974, 52501 |
| 7972 | 耐力球持續 (Endurance Charge Duration) | 增加 20% 耐力球持續時間 (20% increased Endurance Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 5663, 21390, 25229 |
| 21390 | 耐力球持續 (Endurance Charge Duration) | 增加 20% 耐力球持續時間 (20% increased Endurance Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 7972, 25229, 62498 |
| 25229 | 耐力球持續 (Endurance Charge Duration) | 增加 20% 耐力球持續時間 (20% increased Endurance Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 7972, 21390 |
| 11027 | 耐力球持續時間和護甲 (Endurance Charge Duration and Armour) | 耐力球持續時間延長 10% (10% increased Endurance Charge Duration)<br>10% increased Armour if you've consumed an Endurance Charge in the past 8 seconds〔繁中待核對〕 | 主題 防禦、抗性與承傷、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 41701, 59433 |
| 41701 | 耐力球持續時間和護甲 (Endurance Charge Duration and Armour) | 耐力球持續時間延長 10% (10% increased Endurance Charge Duration)<br>10% increased Armour if you've consumed an Endurance Charge in the past 8 seconds〔繁中待核對〕 | 主題 防禦、抗性與承傷、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 11027, 11741 |
| 4873 | 能量 (Energy) | 增加20%主要技能獲得能量〔套用數值〕 (Meta Skills gain 20% increased Energy) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 } | 12610, 12683 |
| 8522 | 能量 (Energy) | 增加8%主要技能獲得能量〔套用數值〕 (Meta Skills gain 8% increased Energy) | — | 20861, 26236 |
| 12610 | 能量 (Energy) | 增加20%主要技能獲得能量〔套用數值〕 (Meta Skills gain 20% increased Energy) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 } | 4873, 30979 |
| 16121 | 能量 (Energy) | 增加8%主要技能獲得能量〔套用數值〕 (Meta Skills gain 8% increased Energy) | — | 41753, 56334, 61421 |
| 25304 | 能量 (Energy) | 增加8%主要技能獲得能量〔套用數值〕 (Meta Skills gain 8% increased Energy) | — | 40453, 61056 |
| 26236 | 能量 (Energy) | 增加8%主要技能獲得能量〔套用數值〕 (Meta Skills gain 8% increased Energy) | — | 8522, 38069 |
| 38069 | 能量 (Energy) | 增加8%主要技能獲得能量〔套用數值〕 (Meta Skills gain 8% increased Energy) | — | 338, 26236 |
| 40453 | 能量 (Energy) | 增加8%主要技能獲得能量〔套用數值〕 (Meta Skills gain 8% increased Energy) | — | 14231, 25304 |
| 52260 | 能量 (Energy) | 增加8%主要技能獲得能量〔套用數值〕 (Meta Skills gain 8% increased Energy) | — | 3688, 52351 |
| 52351 | 能量 (Energy) | 增加8%主要技能獲得能量〔套用數值〕 (Meta Skills gain 8% increased Energy) | — | 22219, 52260 |
| 56334 | 能量 (Energy) | 增加8%主要技能獲得能量〔套用數值〕 (Meta Skills gain 8% increased Energy) | — | 16121, 46171 |
| 61056 | 能量 (Energy) | 增加8%主要技能獲得能量〔套用數值〕 (Meta Skills gain 8% increased Energy) | — | 25304, 40399 |
| 61421 | 能量 (Energy) | 增加8%主要技能獲得能量〔套用數值〕 (Meta Skills gain 8% increased Energy) | — | 16121, 46171 |
| 4061 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 27491, 29432, 44098 |
| 6006 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 38105, 47168 |
| 7424 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 1823, 11679, 36994 |
| 13537 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 49455, 54521 |
| 15408 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 2254, 6338, 34006 |
| 19355 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 50755, 62230 |
| 29432 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 4061, 44733 |
| 30346 | 能量護盾 (Energy Shield) | +10 最大能量護盾 (+10 to maximum Energy Shield) | 主題 防禦、抗性與承傷 | 29695, 34006, 44871 |
| 34006 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 15408, 30346 |
| 36994 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 7424, 27491 |
| 37974 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 50816, 62230 |
| 38105 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 6006, 44299 |
| 44871 | 能量護盾 (Energy Shield) | +10 最大能量護盾 (+10 to maximum Energy Shield) | 主題 防禦、抗性與承傷 | 30346, 54447, 56216 |
| 48030 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 11672, 41372, 62436 |
| 49455 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 13537, 44299 |
| 62436 | 能量護盾 (Energy Shield) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 3215, 48030 |
| 1878 | 能量護盾和護甲套用至元素擊中傷害 (Energy Shield and Armour applies to Elemental Damage Hits) | 增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>+5% of Armour also applies to Elemental Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 10452, 14328 |
| 14328 | 能量護盾和護甲套用至元素擊中傷害 (Energy Shield and Armour applies to Elemental Damage Hits) | 增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>+5% of Armour also applies to Elemental Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 1878, 18959 |
| 6715 | 能量護盾和魔力回復 (Energy Shield and Mana Regeneration) | 增加 10% 最大能量護盾 (10% increased maximum Energy Shield)<br>增加 6% 魔力回復率 (6% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷 | 116, 41372 |
| 41372 | 能量護盾和魔力回復 (Energy Shield and Mana Regeneration) | 增加 10% 最大能量護盾 (10% increased maximum Energy Shield)<br>增加 6% 魔力回復率 (6% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷 | 6715, 48030 |
| 7947 | 能量護盾作為凍結門檻 (Energy Shield as Freeze Threshold) | Add 15% of maximum Energy Shield to your Freeze Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 15876, 26061 |
| 15876 | 能量護盾作為凍結門檻 (Energy Shield as Freeze Threshold) | Add 15% of maximum Energy Shield to your Freeze Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 7947, 46554 |
| 26061 | 能量護盾作為凍結門檻 (Energy Shield as Freeze Threshold) | Add 15% of maximum Energy Shield to your Freeze Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 4579, 7947 |
| 3628 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 3251, 64474 |
| 4748 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | Witch：召喚物生命 (Minion Life)／召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life)<br>旗標 isSwitchable<br>主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 2254, 17973 |
| 8734 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 47831, 52743 |
| 14739 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 31644, 49235 |
| 21404 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 4931, 42825 |
| 22691 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | Witch：召喚物生命 (Minion Life)／召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life)<br>旗標 isSwitchable<br>主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 17973, 39037, 61027 |
| 25893 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 40691, 51169 |
| 27671 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 5188, 32681 |
| 27674 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 34840, 44082 |
| 29695 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | Witch：魔力回復 (Mana Regeneration)／增加 10% 魔力回復率 (10% increased Mana Regeneration Rate)<br>旗標 isSwitchable<br>主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷 | 30346, 43736 |
| 30634 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | Monk：能量護盾延遲 (Energy Shield Delay)／能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge)<br>Shadow：閃避 (Evasion)／增加 15% 閃避值 (15% increased Evasion Rating)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 24647, 63064 |
| 31630 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 36623, 64474 |
| 31644 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 8349, 14739, 34058 |
| 36746 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 8616, 40691 |
| 40691 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 25893, 36746 |
| 42825 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 21404, 31238 |
| 43736 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | Witch：魔力回復 (Mana Regeneration)／增加 10% 魔力回復率 (10% increased Mana Regeneration Rate)<br>旗標 isSwitchable<br>主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷 | 2254, 29695 |
| 44082 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 4931, 27674 |
| 49235 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 14739, 42077 |
| 52743 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 8734, 34541 |
| 64474 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 3628, 31630 |
| 65437 | 能量護盾延遲 (Energy Shield Delay) | 能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge) | Monk：能量護盾延遲 (Energy Shield Delay)／能量護盾開始充能速度加快6%〔套用數值〕 (6% faster start of Energy Shield Recharge)<br>Shadow：閃避 (Evasion)／增加 15% 閃避值 (15% increased Evasion Rating)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 48198, 63064 |
| 7554 | 能量護盾延遲和護甲套用至元素傷害 (Energy Shield Delay and Armour Applies to Elemental Damage) | +3% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快5%〔套用數值〕 (5% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 23039, 40377 |
| 23039 | 能量護盾延遲和護甲套用至元素傷害 (Energy Shield Delay and Armour Applies to Elemental Damage) | +3% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快5%〔套用數值〕 (5% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 7554, 64770 |
| 31673 | 變形狀態能量護盾充能延遲 (Energy Shield Delay while Shapeshifted) | 你變形期間，能量護盾開始充能速度加快10%。〔套用數值〕 (10% faster start of Energy Shield Recharge while Shapeshifted) | 主題 防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 41338, 48649 |
| 9510 | 能量護盾補償 (Energy Shield Recoup) | 承受元素傷害的5% 補價為能量護盾〔套用數值〕 (5% of Elemental Damage taken Recouped as Energy Shield) | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 4059, 16695 |
| 16695 | 能量護盾補償 (Energy Shield Recoup) | 承受元素傷害的5% 補價為能量護盾〔套用數值〕 (5% of Elemental Damage taken Recouped as Energy Shield) | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 9510, 61926 |
| 61926 | 能量護盾補償 (Energy Shield Recoup) | 承受元素傷害的5% 補價為能量護盾〔套用數值〕 (5% of Elemental Damage taken Recouped as Energy Shield) | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 1603, 16695 |
| 1841 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 9405, 44776 |
| 3209 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 2334, 59720, 65091 |
| 3893 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 28038, 64434 |
| 9405 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 1841, 59720 |
| 11813 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 30456, 37695 |
| 13828 | 閃避 (Evasion) | +16點閃避值〔套用數值〕 (+16 to Evasion Rating) | 主題 防禦、抗性與承傷 | 1140, 49691, 50459 |
| 14418 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 16602, 58513 |
| 15625 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 23253, 24287, 65161 |
| 16602 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 14418, 29285, 30657 |
| 16744 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 24009, 24748 |
| 23253 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 15625, 22811 |
| 24748 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 4716, 16744 |
| 28038 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 3893, 48889, 56488 |
| 31409 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 49691, 50437 |
| 37220 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 17955, 46402 |
| 37695 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 11813, 26598, 38044 |
| 38044 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 30456, 37695 |
| 38668 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 5188, 32681 |
| 44776 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 1841, 14539, 48773 |
| 46402 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 18923, 37220, 50342 |
| 49691 | 閃避 (Evasion) | +16點閃避值〔套用數值〕 (+16 to Evasion Rating) | 主題 防禦、抗性與承傷 | 13828, 31409, 61106 |
| 50342 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 5227, 46402 |
| 50437 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 31409, 35987 |
| 55275 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 12890, 17854 |
| 62464 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 17854, 35901 |
| 64434 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 3893, 9411, 49993 |
| 65091 | 閃避 (Evasion) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 2334, 3209, 51707 |
| 6530 | 閃避和盟友移動速度 (Evasion and Companion Movement Speed) | 增加 10% 閃避值 (10% increased Evasion Rating)<br>Companions have 8% increased Movement Speed〔繁中待核對〕 | 主題 防禦、抗性與承傷、移動、攻速與施法速度、召喚、同伴、圖騰與變形 | 1448, 11825 |
| 24269 | 閃避和盟友移動速度 (Evasion and Companion Movement Speed) | 增加 10% 閃避值 (10% increased Evasion Rating)<br>Companions have 8% increased Movement Speed〔繁中待核對〕 | 主題 防禦、抗性與承傷、移動、攻速與施法速度、召喚、同伴、圖騰與變形 | 1448, 42118 |
| 327 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 9652, 58779 |
| 8908 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 13711, 24165, 28464 |
| 10944 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 33366, 55193 |
| 12249 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 12761, 19156 |
| 12761 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 12249, 17367 |
| 13711 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 8908, 30562 |
| 15975 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | Monk：閃避和能量護盾 (Evasion and Energy Shield)／增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>Shadow：閃避和能量護盾 (Evasion and Energy Shield)／增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 48198, 62984 |
| 17366 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | Monk：閃避和能量護盾 (Evasion and Energy Shield)／增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>Shadow：閃避和能量護盾 (Evasion and Energy Shield)／增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 18970, 29361 |
| 17367 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 11604, 12761, 53941, 62841 |
| 18314 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 58593, 60239 |
| 18970 | 閃避和能量護盾 (Evasion and Energy Shield) | +8點閃避值〔套用數值〕 (+8 to Evasion Rating)<br>+5最大能量護盾〔套用數值〕 (+5 to maximum Energy Shield) | Monk：閃避和能量護盾 (Evasion and Energy Shield)／+8點閃避值〔套用數值〕 (+8 to Evasion Rating)<br>+5最大能量護盾〔套用數值〕 (+5 to maximum Energy Shield)<br>Shadow：閃避和能量護盾 (Evasion and Energy Shield)／+8點閃避值〔套用數值〕 (+8 to Evasion Rating)<br>+5最大能量護盾〔套用數值〕 (+5 to maximum Energy Shield)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 11938, 17366, 52980 |
| 21336 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | Monk：閃避和能量護盾 (Evasion and Energy Shield)／增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>Shadow：閃避和能量護盾 (Evasion and Energy Shield)／增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 49220, 62984 |
| 26034 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 42805, 45631, 57821 |
| 29361 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | Monk：閃避和能量護盾 (Evasion and Energy Shield)／增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>Shadow：閃避和能量護盾 (Evasion and Energy Shield)／增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 17366, 48198 |
| 33366 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 10944, 26598 |
| 42805 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 26034, 56838 |
| 52980 | 閃避和能量護盾 (Evasion and Energy Shield) | +8點閃避值〔套用數值〕 (+8 to Evasion Rating)<br>+5最大能量護盾〔套用數值〕 (+5 to maximum Energy Shield) | Monk：閃避和能量護盾 (Evasion and Energy Shield)／+8點閃避值〔套用數值〕 (+8 to Evasion Rating)<br>+5最大能量護盾〔套用數值〕 (+5 to maximum Energy Shield)<br>Shadow：閃避和能量護盾 (Evasion and Energy Shield)／+8點閃避值〔套用數值〕 (+8 to Evasion Rating)<br>+5最大能量護盾〔套用數值〕 (+5 to maximum Energy Shield)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 18970, 44343, 44683 |
| 56838 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 34324, 42805, 62624 |
| 58593 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 18314, 26556, 33463 |
| 60239 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 15343, 18314, 49356 |
| 62624 | 閃避和能量護盾 (Evasion and Energy Shield) | +30 點閃避值 (+30 to Evasion Rating)<br>+15 最大能量護盾 (+15 to maximum Energy Shield) | 主題 防禦、抗性與承傷 | 3630, 56838 |
| 62841 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield) | 主題 防禦、抗性與承傷 | 17367, 53941, 56045 |
| 3630 | 閃避和能量護盾延遲 (Evasion and Energy Shield Delay) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 13457, 45631, 62624 |
| 5188 | 閃避和能量護盾延遲 (Evasion and Energy Shield Delay) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 27671, 38668, 58329 |
| 32681 | 閃避和能量護盾延遲 (Evasion and Energy Shield Delay) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 27671, 32664, 38668 |
| 45631 | 閃避和能量護盾延遲 (Evasion and Energy Shield Delay) | 增加 12% 閃避值 (12% increased Evasion Rating)<br>能量護盾開始充能速度加快4%〔套用數值〕 (4% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 3630, 26034 |
| 58513 | 閃避和移動速度 (Evasion and Movement Speed) | 增加 1% 移動速度 (1% increased Movement Speed)<br>增加 8% 閃避值 (8% increased Evasion Rating) | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 9745, 11774, 14418 |
| 24656 | 衝刺時的閃避和移動速度 (Evasion and Movement Speed while Sprinting) | 衝刺期間增加15% 閃避值〔套用數值〕 (15% increased Evasion Rating while Sprinting)<br>衝刺時增加 2% 移動速度 (2% increased Movement Speed while Sprinting) | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 12253, 15814, 54152 |
| 29843 | 閃避和減少移動速度懲罰 (Evasion and Reduced Movement Penalty) | 增加 10% 閃避值 (10% increased Evasion Rating)<br>在移動時使用技能會減少 2% 移動速度懲罰 (2% reduced Movement Speed Penalty from using Skills while moving) | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 20831, 35987 |
| 48585 | 閃避和減少移動速度懲罰 (Evasion and Reduced Movement Penalty) | 增加 10% 閃避值 (10% increased Evasion Rating)<br>在移動時使用技能會減少 2% 移動速度懲罰 (2% reduced Movement Speed Penalty from using Skills while moving) | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 20831, 56325 |
| 56325 | 閃避和減少移動速度懲罰 (Evasion and Reduced Movement Penalty) | 增加 10% 閃避值 (10% increased Evasion Rating)<br>在移動時使用技能會減少 2% 移動速度懲罰 (2% reduced Movement Speed Penalty from using Skills while moving) | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 21280, 48585 |
| 24843 | 招架期間閃避 (Evasion during Parry) | 招架期間增加25% 閃避值〔套用數值〕 (25% increased Evasion Rating while Parrying) | 主題 防禦、抗性與承傷 | 1680, 17447, 43044, 56860 |
| 9089 | 閃避值 (Evasion Rating) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 3994, 34908, 41020 |
| 18897 | 閃避值 (Evasion Rating) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 53185, 64990 |
| 30210 | 閃避值 (Evasion Rating) | 增加 15% 閃避值 (15% increased Evasion Rating) | 主題 防禦、抗性與承傷 | 38966, 64650 |
| 47895 | 近期擊中增加閃避值 (Evasion Rating on Hit Recently) | 若你近期擊中過一名敵人，增加20% 閃避〔套用數值〕 (20% increased Evasion Rating if you have Hit an Enemy Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 43877, 56493 |
| 5049 | Evasion Rating while Moving〔繁中待核對〕 | 移動時增加20% 閃避值〔套用數值〕 (20% increased Evasion Rating while moving) | 主題 防禦、抗性與承傷 | 11153, 49231 |
| 26308 | 移動時閃避 (Evasion while Moving) | 移動時增加20% 閃避值〔套用數值〕 (20% increased Evasion Rating while moving) | 主題 防禦、抗性與承傷 | 27017, 56729 |
| 27017 | 移動時閃避 (Evasion while Moving) | 移動時增加20% 閃避值〔套用數值〕 (20% increased Evasion Rating while moving) | 主題 防禦、抗性與承傷 | 21349, 26308 |
| 56729 | 移動時閃避 (Evasion while Moving) | 移動時增加20% 閃避值〔套用數值〕 (20% increased Evasion Rating while moving) | 主題 防禦、抗性與承傷 | 26308, 34201 |
| 12800 | 衝刺時的閃避 (Evasion while Sprinting) | 衝刺期間增加25% 閃避值〔套用數值〕 (25% increased Evasion Rating while Sprinting) | 主題 防禦、抗性與承傷 | 8896, 15814 |
| 15814 | 衝刺時的閃避 (Evasion while Sprinting) | 衝刺期間增加25% 閃避值〔套用數值〕 (25% increased Evasion Rating while Sprinting) | 主題 防禦、抗性與承傷 | 12800, 24656 |
| 11257 | 遭包圍時的閃避值 (Evasion while Surrounded) | 被包圍時，增加30%閃避值〔套用數值〕 (30% increased Evasion Rating while Surrounded) | 主題 防禦、抗性與承傷 | 10271, 22556, 24766, 51299 |
| 22556 | 遭包圍時的閃避值 (Evasion while Surrounded) | 被包圍時，增加30%閃避值〔套用數值〕 (30% increased Evasion Rating while Surrounded) | 主題 防禦、抗性與承傷 | 7049, 11257, 35028 |
| 6950 | 曝曬效果 (Exposure Effect) | 增加15% 曝曬效果〔套用數值〕 (15% increased Exposure Effect) | 主題 法術、元素與穿透 | 33922, 49804 |
| 25101 | 曝曬效果 (Exposure Effect) | 增加15% 曝曬效果〔套用數值〕 (15% increased Exposure Effect) | 主題 法術、元素與穿透 | 22439, 44498, 52199, 56409 |
| 44498 | 曝曬效果 (Exposure Effect) | 增加15% 曝曬效果〔套用數值〕 (15% increased Exposure Effect) | 主題 法術、元素與穿透 | 22439, 25101, 38068, 52199 |
| 49804 | 曝曬效果 (Exposure Effect) | 增加15% 曝曬效果〔套用數值〕 (15% increased Exposure Effect) | 主題 法術、元素與穿透 | 6950, 24035 |
| 17867 | 曝曬效果和緩速效果 (Exposure Effect and Slow Effect) | 你施加的減益效果增加7% 緩速幅度〔套用數值〕 (Debuffs you inflict have 7% increased Slow Magnitude)<br>增加10% 曝曬效果〔套用數值〕 (10% increased Exposure Effect) | 主題 法術、元素與穿透 | 37092, 54282 |
| 37092 | 曝曬效果和緩速效果 (Exposure Effect and Slow Effect) | 你施加的減益效果增加7% 緩速幅度〔套用數值〕 (Debuffs you inflict have 7% increased Slow Magnitude)<br>增加10% 曝曬效果〔套用數值〕 (10% increased Exposure Effect) | 主題 法術、元素與穿透 | 17867, 55817 |
| 8510 | 加速異常狀態 (Faster Ailments) | 傷害型異常狀態造成傷害加速 5% (Damaging Ailments deal damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 13030, 36298 |
| 13030 | 加速異常狀態 (Faster Ailments) | 傷害型異常狀態造成傷害加速 5% (Damaging Ailments deal damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 55, 8510 |
| 12293 | Faster Ignites〔繁中待核對〕 | 你造成的點燃傷害加速6%〔套用數值〕 (Ignites you inflict deal Damage 6% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 24367, 58713 |
| 17717 | Faster Ignites〔繁中待核對〕 | 你造成的點燃傷害加速6%〔套用數值〕 (Ignites you inflict deal Damage 6% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 55449, 58713 |
| 36325 | Faster Ignites〔繁中待核對〕 | 你造成的點燃傷害加速6%〔套用數值〕 (Ignites you inflict deal Damage 6% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 54148, 62310 |
| 58713 | Faster Ignites〔繁中待核對〕 | 你造成的點燃傷害加速6%〔套用數值〕 (Ignites you inflict deal Damage 6% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 12293, 17717 |
| 13610 | 更快點燃和易燃幅度 (Faster Ignites and Flammability Magnitude) | 增加15%易燃幅度〔套用數值〕 (15% increased Flammability Magnitude)<br>你造成的點燃傷害加速4%〔套用數值〕 (Ignites you inflict deal Damage 4% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 12245, 41447 |
| 59661 | 更快點燃和易燃幅度 (Faster Ignites and Flammability Magnitude) | 增加15%易燃幅度〔套用數值〕 (15% increased Flammability Magnitude)<br>你造成的點燃傷害加速4%〔套用數值〕 (Ignites you inflict deal Damage 4% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 12245, 26952 |
| 2500 | Faster Poison〔繁中待核對〕 | 你造成的中毒傷害加速 5% (Poisons you inflict deal Damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 6030, 23374 |
| 6030 | Faster Poison〔繁中待核對〕 | 你造成的中毒傷害加速 5% (Poisons you inflict deal Damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 2500, 9703, 15986 |
| 6078 | Faster Poison〔繁中待核對〕 | 你造成的中毒傷害加速 5% (Poisons you inflict deal Damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 45304, 61119 |
| 23374 | Faster Poison〔繁中待核對〕 | 你造成的中毒傷害加速 5% (Poisons you inflict deal Damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 2500, 28976 |
| 32896 | Faster Poison〔繁中待核對〕 | 你造成的中毒傷害加速 5% (Poisons you inflict deal Damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 22517, 42959 |
| 40462 | Faster Poison〔繁中待核對〕 | 你造成的中毒傷害加速 5% (Poisons you inflict deal Damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 41601, 58915 |
| 45193 | Faster Poison〔繁中待核對〕 | 你造成的中毒傷害加速 5% (Poisons you inflict deal Damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 4083, 35644 |
| 58915 | Faster Poison〔繁中待核對〕 | 你造成的中毒傷害加速 5% (Poisons you inflict deal Damage 5% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 40462, 44360 |
| 34331 | 火焰和冰冷傷害 (Fire and Cold Damage) | 增加 10% 火焰傷害 (10% increased Fire Damage)<br>增加 10% 冰冷傷害 (10% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 13693, 37619 |
| 290 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 19936, 37619 |
| 558 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 11366, 23450 |
| 1040 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 19936, 21568 |
| 2617 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 1200, 13326 |
| 3601 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 24430, 47191 |
| 4525 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 24367, 28876 |
| 6752 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 968, 7378, 29148 |
| 7378 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 6752, 65016 |
| 9884 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 23382, 38696 |
| 11433 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 24630, 42390, 44753 |
| 13326 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 2617, 55188 |
| 19936 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 290, 1040 |
| 23091 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 39515, 45885, 63021 |
| 23450 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 558, 39515 |
| 24367 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4525, 12293, 56978 |
| 25763 | 火焰傷害 (Fire Damage) | 增加 10% 火焰傷害 (10% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 61170, 62963 |
| 28876 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4525, 64326 |
| 32845 | 火焰傷害 (Fire Damage) | 增加 10% 火焰傷害 (10% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 28982, 31746, 64819 |
| 33397 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 38292, 39594, 53294 |
| 37694 | 火焰傷害 (Fire Damage) | 增加 20% 火焰傷害 (20% increased Fire Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 12940, 25570 |
| 38696 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 9884, 54868 |
| 39515 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 23091, 23450 |
| 47191 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3601, 8554 |
| 50228 | 火焰傷害 (Fire Damage) | 增加 10% 火焰傷害 (10% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 20511, 25014 |
| 51248 | 火焰傷害 (Fire Damage) | 增加 10% 火焰傷害 (10% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 6015, 38292, 39594 |
| 52746 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 9796, 54148, 54282 |
| 53632 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 28482, 51795 |
| 53804 | 火焰傷害 (Fire Damage) | 增加 10% 火焰傷害 (10% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 20511, 56112 |
| 54868 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 14265, 38696 |
| 55188 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 13326, 52669 |
| 61170 | 火焰傷害 (Fire Damage) | 增加 10% 火焰傷害 (10% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 25763, 27186, 45497 |
| 63021 | 火焰傷害 (Fire Damage) | 增加 12% 火焰傷害 (12% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 23091, 39228, 46300 |
| 968 | 火焰傷害和範圍 (Fire Damage and Area) | 火焰傷害增加 6% (6% increased Fire Damage)<br>增加 5% 範圍效果 (5% increased Area of Effect) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 6752, 45899 |
| 45899 | 火焰傷害和範圍 (Fire Damage and Area) | 火焰傷害增加 6% (6% increased Fire Damage)<br>增加 5% 範圍效果 (5% increased Area of Effect) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 968, 21206 |
| 41012 | 火焰傷害及護甲 (Fire Damage and Armour ) | 火焰傷害增加 6% (6% increased Fire Damage)<br>增加10%[Armour\|護甲值] (10% increased Armour) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 11392, 31746 |
| 64819 | 火焰傷害及護甲 (Fire Damage and Armour ) | 火焰傷害增加 6% (6% increased Fire Damage)<br>增加10%[Armour\|護甲值] (10% increased Armour) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 32845, 47753 |
| 25990 | 火焰傷害和攻擊傷害 (Fire Damage and Attack Damage) | 增加 8% 火焰傷害 (8% increased Fire Damage)<br>增加 8% 攻擊傷害 (8% increased Attack Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 25753, 43461 |
| 43461 | 火焰傷害和攻擊傷害 (Fire Damage and Attack Damage) | 增加 8% 火焰傷害 (8% increased Fire Damage)<br>增加 8% 攻擊傷害 (8% increased Attack Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 25990, 51299 |
| 1865 | Fire Damage if Consumed Endurance Charge〔繁中待核對〕 | 18% increased Fire Damage if you've consumed an Endurance Charge in the past 8 seconds〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 15494, 51921, 54934 |
| 15494 | Fire Damage if Consumed Endurance Charge〔繁中待核對〕 | 18% increased Fire Damage if you've consumed an Endurance Charge in the past 8 seconds〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 1865, 43584, 54934 |
| 54934 | Fire Damage if Consumed Endurance Charge〔繁中待核對〕 | 18% increased Fire Damage if you've consumed an Endurance Charge in the past 8 seconds〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 1865, 15494 |
| 8145 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 296, 23331 |
| 11275 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 13893, 17348, 27296 |
| 12887 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 14044, 45712 |
| 14044 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 12887, 40709 |
| 23331 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 2344, 8145 |
| 28101 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 18923, 43867, 57571 |
| 31746 | 火焰穿透 (Fire Penetration) | 傷害穿透8% 火焰抗性〔套用數值〕 (Damage Penetrates 8% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 32845, 41012 |
| 39228 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 62603, 63021 |
| 39594 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 33397, 51248, 53294 |
| 40709 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 14044, 19391 |
| 41573 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 24655, 42127 |
| 42127 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 4456, 41573 |
| 43867 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 10423, 28101 |
| 47753 | 火焰穿透 (Fire Penetration) | 傷害穿透8% 火焰抗性〔套用數值〕 (Damage Penetrates 8% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 51868, 64819 |
| 62603 | 火焰穿透 (Fire Penetration) | 傷害穿透 6% 火焰抗性 (Damage Penetrates 6% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 19715, 39228 |
| 13893 | 火焰穿透和暈眩累積 (Fire Penetration and Stun Buildup) | 10% increased Stun Buildup〔繁中待核對〕<br>傷害穿透 5% 火焰抗性 (Damage Penetrates 5% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 11275, 42390 |
| 34818 | 火焰抗性 (Fire Resistance) | +5% 火焰抗性〔套用數值〕 (+5% to Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 43250, 54982 |
| 54982 | 火焰抗性 (Fire Resistance) | +5% 火焰抗性〔套用數值〕 (+5% to Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 34818, 53123 |
| 62518 | 火焰抗性 (Fire Resistance) | +5% 火焰抗性〔套用數值〕 (+5% to Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 41363, 41414 |
| 901 | Fissure Damage〔繁中待核對〕 | Skills which create Fissures deal 12% increased Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | 33438, 43235 |
| 14790 | Fissure Damage〔繁中待核對〕 | Skills which create Fissures deal 12% increased Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | 18394, 62498 |
| 18394 | Fissure Damage〔繁中待核對〕 | Skills which create Fissures deal 12% increased Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | 14790, 35289 |
| 33438 | Fissure Damage〔繁中待核對〕 | Skills which create Fissures deal 12% increased Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | 901, 54603 |
| 35289 | Fissure Damage〔繁中待核對〕 | Skills which create Fissures deal 12% increased Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | 18394, 40926, 53628 |
| 20850 | Fissure Duration〔繁中待核對〕 | Skills which create Fissures have 10% increased Duration〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 53628, 60955 |
| 30118 | Fissure Duration〔繁中待核對〕 | Skills which create Fissures have 10% increased Duration〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 8987, 27296 |
| 53628 | Fissure Duration〔繁中待核對〕 | Skills which create Fissures have 10% increased Duration〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 20850, 35289 |
| 1130 | 鏈錘：傷害 (Flail Damage) | 增加10% 鏈錘傷害〔套用數值〕 (10% increased Damage with Flails) | 主題 暴擊與傷害條件 | 32474, 50847 |
| 33393 | 鏈錘：傷害 (Flail Damage) | 增加10% 鏈錘傷害〔套用數值〕 (10% increased Damage with Flails) | 主題 暴擊與傷害條件 | 41747, 42914 |
| 41747 | 鏈錘：傷害 (Flail Damage) | 增加10% 鏈錘傷害〔套用數值〕 (10% increased Damage with Flails) | 主題 暴擊與傷害條件 | 26196, 33393 |
| 43443 | 鏈錘：傷害 (Flail Damage) | 增加15% 鏈錘傷害〔套用數值〕 (15% increased Damage with Flails) | 主題 暴擊與傷害條件 | 8535, 26196, 32148, 49370 |
| 50847 | 鏈錘：傷害 (Flail Damage) | 增加10% 鏈錘傷害〔套用數值〕 (10% increased Damage with Flails) | 主題 暴擊與傷害條件 | 1130, 42914 |
| 11525 | 易燃幅度 (Flammability and Ignite Magnitude) | 增加15%易燃幅度〔套用數值〕 (15% increased Flammability Magnitude)<br>增加8%點燃幅度〔套用數值〕 (8% increased Ignite Magnitude) | 主題 中毒、流血與其他異常 | 53030, 64724 |
| 53329 | 易燃幅度 (Flammability and Ignite Magnitude) | 增加15%易燃幅度〔套用數值〕 (15% increased Flammability Magnitude)<br>增加8%點燃幅度〔套用數值〕 (8% increased Ignite Magnitude) | 主題 中毒、流血與其他異常 | 47931, 64724 |
| 64724 | 易燃幅度 (Flammability and Ignite Magnitude) | 增加15%易燃幅度〔套用數值〕 (15% increased Flammability Magnitude)<br>增加8%點燃幅度〔套用數值〕 (8% increased Ignite Magnitude) | 主題 中毒、流血與其他異常 | 11525, 53329 |
| 5084 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 35324, 52774 |
| 9796 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 52746, 62310 |
| 21409 | 易燃幅度 (Flammability Magnitude) | 增加20%易燃幅度〔套用數值〕 (20% increased Flammability Magnitude) | — | 23162, 47957 |
| 23162 | 易燃幅度 (Flammability Magnitude) | 增加20%易燃幅度〔套用數值〕 (20% increased Flammability Magnitude) | — | 21409, 29530, 38463, 46671 |
| 26952 | 易燃幅度 (Flammability Magnitude) | 增加20%易燃幅度〔套用數值〕 (20% increased Flammability Magnitude) | — | 31626, 58814, 59661 |
| 32271 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 51795, 54311 |
| 37746 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 6544, 45503 |
| 37905 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 10423, 57571 |
| 38292 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 33397, 51248 |
| 38300 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 39716, 57373 |
| 39716 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 31326, 38300, 54911 |
| 45503 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 37746, 51369 |
| 46300 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 52774, 57832, 63021 |
| 46671 | 易燃幅度 (Flammability Magnitude) | 增加20%易燃幅度〔套用數值〕 (20% increased Flammability Magnitude) | — | 23162, 48535 |
| 52774 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 5084, 46300 |
| 54311 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 28482, 32271 |
| 57373 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 38300, 44733 |
| 57571 | 易燃幅度 (Flammability Magnitude) | 增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude) | — | 28101, 37905 |
| 51795 | 易燃幅度和火焰傷害 (Flammability Magnitude and Fire Damage) | 增加 8% 火焰傷害 (8% increased Fire Damage)<br>增加15%易燃幅度〔套用數值〕 (15% increased Flammability Magnitude) | 主題 法術、元素與穿透、暴擊與傷害條件 | 32271, 49938, 53632 |
| 12322 | 藥劑和護符充能獲取 (Flask and Charm Charges Gained) | 增加8% 藥劑與護符充能獲取〔套用數值〕 (8% increased Flask and Charm Charges gained) | 主題 藥劑、護符與資源層數 | 32135, 53196 |
| 53196 | 藥劑和護符充能獲取 (Flask and Charm Charges Gained) | 增加8% 藥劑與護符充能獲取〔套用數值〕 (8% increased Flask and Charm Charges gained) | 主題 藥劑、護符與資源層數 | 12322, 46692 |
| 1494 | Flask Charges〔繁中待核對〕 | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 藥劑、護符與資源層數 | 14262, 42014 |
| 1835 | Flask Charges〔繁中待核對〕 | 增加15% 生命藥劑充能獲取〔套用數值〕 (15% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 21553, 43147 |
| 10554 | Flask Charges〔繁中待核對〕 | 增加15% 生命藥劑充能獲取〔套用數值〕 (15% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 50362, 55279 |
| 11946 | Flask Charges〔繁中待核對〕 | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 藥劑、護符與資源層數 | 28787, 56156 |
| 18055 | Flask Charges〔繁中待核對〕 | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 藥劑、護符與資源層數 | 54984, 62438 |
| 18757 | Flask Charges〔繁中待核對〕 | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 藥劑、護符與資源層數 | 7526, 28787 |
| 21553 | Flask Charges〔繁中待核對〕 | 增加15% 生命藥劑充能獲取〔套用數值〕 (15% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 1835, 29274 |
| 28787 | Flask Charges〔繁中待核對〕 | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 藥劑、護符與資源層數 | 4914, 11946, 18757, 51999 |
| 42014 | Flask Charges〔繁中待核對〕 | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 藥劑、護符與資源層數 | 1494, 57858 |
| 43147 | Flask Charges〔繁中待核對〕 | 增加15% 生命藥劑充能獲取〔套用數值〕 (15% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 1835, 42118 |
| 51999 | Flask Charges〔繁中待核對〕 | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 藥劑、護符與資源層數 | 19195, 28787 |
| 4743 | Flask Charges and Physical Damage〔繁中待核對〕 | 增加8% 藥劑充能獲取〔套用數值〕 (8% increased Flask Charges gained)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 10733, 44553 |
| 10733 | Flask Charges and Physical Damage〔繁中待核對〕 | 增加8% 藥劑充能獲取〔套用數值〕 (8% increased Flask Charges gained)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 4743, 38025, 42118 |
| 34282 | Flask Charges and Physical Damage〔繁中待核對〕 | 增加8% 藥劑充能獲取〔套用數值〕 (8% increased Flask Charges gained)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 1594, 62438 |
| 44553 | Flask Charges and Physical Damage〔繁中待核對〕 | 增加8% 藥劑充能獲取〔套用數值〕 (8% increased Flask Charges gained)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 1594, 4743 |
| 2559 | 獲得藥劑充能 (Flask Charges Gained) | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 藥劑、護符與資源層數 | 39607, 62542 |
| 32135 | 獲得藥劑充能 (Flask Charges Gained) | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 藥劑、護符與資源層數 | 12322, 28625, 43044 |
| 39607 | 獲得藥劑充能 (Flask Charges Gained) | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 藥劑、護符與資源層數 | 2559, 16329, 45713 |
| 40630 | 獲得藥劑充能 (Flask Charges Gained) | 增加 15% 藥劑充能獲取 (15% increased Flask Charges gained) | Huntress：異常狀態門檻 (Ailment Threshold)／增加15%元素異常狀態門檻〔套用數值〕 (15% increased Elemental Ailment Threshold)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、中毒、流血與其他異常、藥劑、護符與資源層數 | 21280, 44527 |
| 55397 | 獲得藥劑充能 (Flask Charges Gained) | 增加 15% 藥劑充能獲取 (15% increased Flask Charges gained) | Huntress：異常狀態門檻 (Ailment Threshold)／增加15%元素異常狀態門檻〔套用數值〕 (15% increased Elemental Ailment Threshold)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、中毒、流血與其他異常、藥劑、護符與資源層數 | 35987, 44527 |
| 62542 | 獲得藥劑充能 (Flask Charges Gained) | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 藥劑、護符與資源層數 | 2559, 16329, 57821 |
| 16329 | 藥劑充能使用 (Flask Charges Used) | 減少 5% 藥劑充能使用 (5% reduced Flask Charges used) | 主題 藥劑、護符與資源層數 | 39607, 62542 |
| 7183 | 藥劑持續時間 (Flask Duration) | 增加 10% 藥劑效果持續時間 (10% increased Flask Effect Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 7922, 48589 |
| 7922 | 藥劑持續時間 (Flask Duration) | 增加 10% 藥劑效果持續時間 (10% increased Flask Effect Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 7183, 45962, 51299 |
| 1990 | Flask Effect Duration and Physical Damage〔繁中待核對〕 | 增加 8% 藥劑效果持續時間 (8% increased Flask Effect Duration)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 28272, 38025 |
| 3597 | Flask Effect Duration and Physical Damage〔繁中待核對〕 | 增加 8% 藥劑效果持續時間 (8% increased Flask Effect Duration)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 28272, 62438 |
| 38025 | Flask Effect Duration and Physical Damage〔繁中待核對〕 | 增加 8% 藥劑效果持續時間 (8% increased Flask Effect Duration)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 1990, 10733 |
| 62438 | Flask Effect Duration and Physical Damage〔繁中待核對〕 | 增加 5% 藥劑效果持續時間 (5% increased Flask Effect Duration)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 3597, 18055, 34282 |
| 28625 | 藥劑回復 (Flask Recovery) | 增加15%藥劑的生命和魔力恢復〔套用數值〕 (15% increased Life and Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 32135, 35848 |
| 35848 | 藥劑回復 (Flask Recovery) | 增加15%藥劑的生命和魔力恢復〔套用數值〕 (15% increased Life and Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 28625, 51509 |
| 10881 | 法器能量護盾 (Focus Energy Shield) | 自自已装備法器的能量護盾增加 40% (40% increased Energy Shield from Equipped Focus) | 主題 防禦、抗性與承傷 | 29240, 33112, 36450 |
| 24767 | 法器能量護盾 (Focus Energy Shield) | 自自已装備法器的能量護盾增加 40% (40% increased Energy Shield from Equipped Focus) | 主題 防禦、抗性與承傷 | 35408, 36474 |
| 33112 | 法器能量護盾 (Focus Energy Shield) | 自自已装備法器的能量護盾增加 40% (40% increased Energy Shield from Equipped Focus) | 主題 防禦、抗性與承傷 | 10881, 11838 |
| 35408 | 法器能量護盾 (Focus Energy Shield) | 自自已装備法器的能量護盾增加 40% (40% increased Energy Shield from Equipped Focus) | 主題 防禦、抗性與承傷 | 23382, 24767, 38596 |
| 9151 | 分裂投射物 (Forking Projectiles) | 投射物分裂時有 25% 機率有 1 個額外投射物 (Projectiles have 25% chance for an additional Projectile when Forking) | 主題 攻擊、武器與投射物 | 33245, 42302 |
| 18737 | Fragment Freeze Buildup〔繁中待核對〕 | Fragment Skills have 15% increased Freeze Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 17725, 33829 |
| 33829 | Fragment Freeze Buildup〔繁中待核對〕 | Fragment Skills have 15% increased Freeze Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 18737, 24420 |
| 14391 | Fragment Skill Area of Effect〔繁中待核對〕 | Fragment Skills have 8% increased Area of Effect〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 11645, 19094 |
| 19094 | Fragment Skill Area of Effect〔繁中待核對〕 | Fragment Skills have 8% increased Area of Effect〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 14391, 49830 |
| 49830 | Fragment Skill Area of Effect〔繁中待核對〕 | Fragment Skills have 8% increased Area of Effect〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 13918, 19094, 29611 |
| 9442 | Fragment Skill Damage〔繁中待核對〕 | Fragment Skills deal 10% increased Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | 24420, 37260 |
| 24420 | Fragment Skill Damage〔繁中待核對〕 | Fragment Skills deal 10% increased Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | 9442, 20115, 33829 |
| 37260 | Fragment Skill Damage〔繁中待核對〕 | Fragment Skills deal 10% increased Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | 9442, 30395 |
| 6842 | Fragment Skill Detonation Time〔繁中待核對〕 | Fragment Skills have 10% reduced Detonation Time〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 3700, 18472, 30657 |
| 6949 | Fragment Skill Detonation Time〔繁中待核對〕 | Fragment Skills have 10% increased Detonation Time〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 13918, 32094 |
| 13918 | Fragment Skill Detonation Time〔繁中待核對〕 | Fragment Skills have 10% increased Detonation Time〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 6949, 49830 |
| 18472 | Fragment Skill Detonation Time〔繁中待核對〕 | Fragment Skills have 10% reduced Detonation Time〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 6842, 46533 |
| 46533 | Fragment Skill Detonation Time〔繁中待核對〕 | Fragment Skills have 10% reduced Detonation Time〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 18472, 31356 |
| 3700 | Fragment Skill Freeze Buildup〔繁中待核對〕 | Fragment Skills have 15% increased Freeze Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 6842, 36723 |
| 36723 | Fragment Skill Freeze Buildup〔繁中待核對〕 | Fragment Skills have 15% increased Freeze Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 3700, 28329 |
| 13701 | 冰凍和冰緩抗性 (Freeze and Chill Resistance) | 增加10%冰凍門檻〔套用數值〕 (10% increased Freeze Threshold)<br>減少5% 你所承受的冰緩效果〔套用數值〕 (5% reduced Effect of Chill on you) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 17871, 59538 |
| 17871 | 冰凍和冰緩抗性 (Freeze and Chill Resistance) | 增加10%冰凍門檻〔套用數值〕 (10% increased Freeze Threshold)<br>減少5% 你所承受的冰緩效果〔套用數值〕 (5% reduced Effect of Chill on you) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 13701, 32672 |
| 32672 | 冰凍和冰緩抗性 (Freeze and Chill Resistance) | 增加10%冰凍門檻〔套用數值〕 (10% increased Freeze Threshold)<br>減少5% 你所承受的冰緩效果〔套用數值〕 (5% reduced Effect of Chill on you) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 4031, 9928, 17871, 23362 |
| 65 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 15698, 36504 |
| 1151 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 4113, 36782 |
| 1869 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 21080, 27095 |
| 4113 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 1151, 4627 |
| 5390 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 16142, 20787 |
| 15698 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 65, 28982, 55260 |
| 20787 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 5390, 27705 |
| 21080 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 1869, 14890, 31950 |
| 23209 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 20952, 37973, 48535, 53835 |
| 27095 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 1869, 14890, 48658 |
| 33601 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 2863, 35708, 41154 |
| 36504 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 65, 35618 |
| 36782 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 1151, 3025, 57626 |
| 37973 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 23209, 49778 |
| 40068 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | Monk：冰凍累積 (Freeze Buildup)／增加 15% 冰凍累積 (15% increased Freeze Buildup)<br>Shadow：禁錮累積 (Immobilisation Buildup)／增加15%禁錮累積〔套用數值〕 (15% increased Immobilisation Buildup)<br>旗標 isSwitchable<br>主題 中毒、流血與其他異常 | 32683, 48198 |
| 41154 | 冰凍累積 (Freeze Buildup) | 增加 20% 冰凍累積 (20% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 5692, 33601 |
| 48535 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 23209, 46671 |
| 52799 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 19955, 44455, 47270 |
| 53149 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | Monk：冰凍累積 (Freeze Buildup)／增加 15% 冰凍累積 (15% increased Freeze Buildup)<br>Shadow：禁錮累積 (Immobilisation Buildup)／增加15%禁錮累積〔套用數值〕 (15% increased Immobilisation Buildup)<br>旗標 isSwitchable<br>主題 中毒、流血與其他異常 | 24647, 32683 |
| 58926 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 8982, 64572 |
| 64572 | 冰凍累積 (Freeze Buildup) | 增加 15% 冰凍累積 (15% increased Freeze Buildup) | 主題 中毒、流血與其他異常 | 48925, 58926 |
| 5797 | 冰凍累積和冰冷傷害 (Freeze Buildup and Cold Damage) | 增加 8% 冰冷傷害 (8% increased Cold Damage)<br>增加8% 冰凍累積〔套用數值〕 (8% increased Freeze Buildup) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 22063, 59538 |
| 22063 | 冰凍累積和冰冷傷害 (Freeze Buildup and Cold Damage) | 增加 8% 冰冷傷害 (8% increased Cold Damage)<br>增加8% 冰凍累積〔套用數值〕 (8% increased Freeze Buildup) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 5797, 64415 |
| 8982 | 冰凍累積和技能效果持續時間 (Freeze Buildup and Skill Effect Duration) | 增加10% 冰凍累積〔套用數值〕 (10% increased Freeze Buildup)<br>增加 6% 技能效果持續時間 (6% increased Skill Effect Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 14952, 23382, 58926 |
| 19751 | 冰凍門檻 (Freeze Threshold) | 增加15%冰凍門檻〔套用數值〕 (15% increased Freeze Threshold) | 主題 中毒、流血與其他異常 | 35618, 55260 |
| 55260 | 冰凍門檻 (Freeze Threshold) | 增加15%冰凍門檻〔套用數值〕 (15% increased Freeze Threshold) | 主題 中毒、流血與其他異常 | 15698, 19751 |
| 151 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加 20% 狂怒球持續時間 (20% increased Frenzy Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 6274, 24753, 34747 |
| 6274 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加 20% 狂怒球持續時間 (20% increased Frenzy Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 151, 34747 |
| 13341 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加 20% 狂怒球持續時間 (20% increased Frenzy Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 18451, 56841, 63255 |
| 18451 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加 20% 狂怒球持續時間 (20% increased Frenzy Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 13341, 30047, 56841 |
| 24210 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加 20% 狂怒球持續時間 (20% increased Frenzy Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 7526, 26932 |
| 26932 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加 20% 狂怒球持續時間 (20% increased Frenzy Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 24210, 34543 |
| 34747 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加 20% 狂怒球持續時間 (20% increased Frenzy Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 151, 6274, 31903 |
| 41873 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加 20% 狂怒球持續時間 (20% increased Frenzy Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 48773, 55995 |
| 55995 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加 20% 狂怒球持續時間 (20% increased Frenzy Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 41873, 57970 |
| 56841 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加 20% 狂怒球持續時間 (20% increased Frenzy Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 13341, 18451, 61312 |
| 57970 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加 20% 狂怒球持續時間 (20% increased Frenzy Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 21537, 55995 |
| 483 | 獲得耐力球時增加耐力球上限 (Gain Maximum Endurance Charges on Gaining Endurance Charge) | 獲得耐力球時有2% 機率直接獲得你的最大上限耐力球數量〔套用數值〕 (2% chance that if you would gain Endurance Charges, you instead gain up to maximum Endurance Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 6744, 12601, 35745 |
| 12601 | 獲得耐力球時增加耐力球上限 (Gain Maximum Endurance Charges on Gaining Endurance Charge) | 獲得耐力球時有2% 機率直接獲得你的最大上限耐力球數量〔套用數值〕 (2% chance that if you would gain Endurance Charges, you instead gain up to maximum Endurance Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 483, 35745, 50908 |
| 35745 | 獲得耐力球時增加耐力球上限 (Gain Maximum Endurance Charges on Gaining Endurance Charge) | 獲得耐力球時有2% 機率直接獲得你的最大上限耐力球數量〔套用數值〕 (2% chance that if you would gain Endurance Charges, you instead gain up to maximum Endurance Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 483, 12601 |
| 4681 | 獲得狂怒球時增加狂怒球上限 (Gain Maximum Frenzy Charges on Gaining Frenzy Charge) | 若你會獲得狂怒球，有2% 的機率改為獲得最大數量的狂怒球〔套用數值〕 (2% chance that if you would gain Frenzy Charges, you instead gain up to your maximum number of Frenzy Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 25058, 26228, 48828 |
| 25058 | 獲得狂怒球時增加狂怒球上限 (Gain Maximum Frenzy Charges on Gaining Frenzy Charge) | 若你會獲得狂怒球，有2% 的機率改為獲得最大數量的狂怒球〔套用數值〕 (2% chance that if you would gain Frenzy Charges, you instead gain up to your maximum number of Frenzy Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 4681, 31238, 48828 |
| 48828 | 獲得狂怒球時增加狂怒球上限 (Gain Maximum Frenzy Charges on Gaining Frenzy Charge) | 若你會獲得狂怒球，有2% 的機率改為獲得最大數量的狂怒球〔套用數值〕 (2% chance that if you would gain Frenzy Charges, you instead gain up to your maximum number of Frenzy Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 4681, 25058, 34840 |
| 13228 | 獲得暴擊球時增加暴擊球上限 (Gain Maximum Power Charges on Gaining Power Charge) | 若你會獲得暴擊球，有2% 的機率改為獲得〔套用數值〕 (2% chance that if you would gain Power Charges, you instead gain up to)<br>最大數量的暴擊球 (your maximum number of Power Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 39102, 43486 |
| 39102 | 獲得暴擊球時增加暴擊球上限 (Gain Maximum Power Charges on Gaining Power Charge) | 若你會獲得暴擊球，有2% 的機率改為獲得〔套用數值〕 (2% chance that if you would gain Power Charges, you instead gain up to)<br>最大數量的暴擊球 (your maximum number of Power Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 13228, 43486, 51821 |
| 43486 | 獲得暴擊球時增加暴擊球上限 (Gain Maximum Power Charges on Gaining Power Charge) | 若你會獲得暴擊球，有2% 的機率改為獲得〔套用數值〕 (2% chance that if you would gain Power Charges, you instead gain up to)<br>最大數量的暴擊球 (your maximum number of Power Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 13228, 39102, 54289 |
| 8107 | 產生榮耀 (Glory Generation) | 增加20% 生成的榮耀〔套用數值〕 (20% increased Glory generation) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 18081, 32768 |
| 23419 | 產生榮耀 (Glory Generation) | 增加15% 生成的榮耀〔套用數值〕 (15% increased Glory generation) | 主題 藥劑、護符與資源層數 | 10671, 55930 |
| 32768 | 產生榮耀 (Glory Generation) | 增加20% 生成的榮耀〔套用數值〕 (20% increased Glory generation) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 8107, 49734 |
| 50820 | 產生榮耀 (Glory Generation) | 增加15% 生成的榮耀〔套用數值〕 (15% increased Glory generation) | 主題 藥劑、護符與資源層數 | 46399, 65472 |
| 54923 | 產生榮耀 (Glory Generation) | 增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage)<br>增加8% 生成的榮耀〔套用數值〕 (8% increased Glory generation) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 27638, 38876 |
| 55930 | 產生榮耀 (Glory Generation) | 增加15% 生成的榮耀〔套用數值〕 (15% increased Glory generation) | 主題 藥劑、護符與資源層數 | 23419, 40687 |
| 65472 | 產生榮耀 (Glory Generation) | 增加15% 生成的榮耀〔套用數值〕 (15% increased Glory generation) | 主題 藥劑、護符與資源層數 | 9323, 50820 |
| 27638 | 榮耀生成及攻擊傷害 (Glory Generation and Attack Damage) | 增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage)<br>增加8% 生成的榮耀〔套用數值〕 (8% increased Glory generation) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 38010, 54923 |
| 34305 | 榮耀生成及攻擊傷害 (Glory Generation and Attack Damage) | 增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage)<br>增加8% 生成的榮耀〔套用數值〕 (8% increased Glory generation) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 8171, 40736 |
| 38010 | 榮耀生成及攻擊傷害 (Glory Generation and Attack Damage) | 增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage)<br>增加8% 生成的榮耀〔套用數值〕 (8% increased Glory generation) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 13524, 27638 |
| 40736 | 榮耀生成及攻擊傷害 (Glory Generation and Attack Damage) | 增加5%攻擊傷害〔套用數值〕 (5% increased Attack Damage)<br>增加8% 生成的榮耀〔套用數值〕 (8% increased Glory generation) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 15606, 24801, 34305 |
| 3109 | 擲彈範圍 (Grenade Area) | 增加10% 擲彈效果範圍〔套用數值〕 (10% increased Grenade Area of Effect) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 29514, 52274 |
| 36169 | 擲彈範圍 (Grenade Area) | 增加10% 擲彈效果範圍〔套用數值〕 (10% increased Grenade Area of Effect) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 29514, 48429 |
| 354 | 擲彈冷卻時間恢復率 (Grenade Cooldown Recovery Rate) | 增加15%擲彈技能冷卻時間恢復率〔套用數值〕 (15% increased Cooldown Recovery Rate for Grenade Skills) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 21077, 48429 |
| 17026 | 擲彈冷卻時間恢復率 (Grenade Cooldown Recovery Rate) | 增加15%擲彈技能冷卻時間恢復率〔套用數值〕 (15% increased Cooldown Recovery Rate for Grenade Skills) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 17303, 23373 |
| 21077 | 擲彈冷卻時間恢復率 (Grenade Cooldown Recovery Rate) | 增加15%擲彈技能冷卻時間恢復率〔套用數值〕 (15% increased Cooldown Recovery Rate for Grenade Skills) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 354, 52274 |
| 48429 | 擲彈冷卻時間恢復率 (Grenade Cooldown Recovery Rate) | 增加15%擲彈技能冷卻時間恢復率〔套用數值〕 (15% increased Cooldown Recovery Rate for Grenade Skills) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 354, 36169, 58714 |
| 18115 | 擲彈傷害 (Grenade Damage) | 增加12%擲彈傷害〔套用數值〕 (12% increased Grenade Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 21274, 48856 |
| 23373 | 擲彈傷害 (Grenade Damage) | 增加12%擲彈傷害〔套用數值〕 (12% increased Grenade Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 8493, 17026, 23428 |
| 23428 | 擲彈傷害 (Grenade Damage) | 增加12%擲彈傷害〔套用數值〕 (12% increased Grenade Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 23373, 47623 |
| 35653 | 擲彈傷害 (Grenade Damage) | 增加12%擲彈傷害〔套用數值〕 (12% increased Grenade Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 3717, 35653, 65468 |
| 47623 | 擲彈傷害 (Grenade Damage) | 增加12%擲彈傷害〔套用數值〕 (12% increased Grenade Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 23428, 38570 |
| 48856 | 擲彈傷害 (Grenade Damage) | 增加12%擲彈傷害〔套用數值〕 (12% increased Grenade Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 17882, 18115 |
| 52274 | 擲彈傷害 (Grenade Damage) | 增加12%擲彈傷害〔套用數值〕 (12% increased Grenade Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 3109, 21077, 21755 |
| 53895 | 擲彈引信時間 (Grenade Fuse Duration) | 減少15%擲彈引爆時間〔套用數值〕 (15% reduced Grenade Detonation Time) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 17303, 38570 |
| 2128 | 危險區域 (Hazard Area) | 危險增加10% 效果範圍〔套用數值〕 (10% increased Hazard Area of Effect) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 46431, 65256 |
| 34845 | 危險區域 (Hazard Area) | 危險增加10% 效果範圍〔套用數值〕 (10% increased Hazard Area of Effect) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 60273, 65256 |
| 1709 | Hazard Area of Effect〔繁中待核對〕 | 危險增加6% 效果範圍〔套用數值〕 (6% increased Hazard Area of Effect) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 1403, 46656, 47994 |
| 28637 | Hazard Area of Effect〔繁中待核對〕 | 危險增加6% 效果範圍〔套用數值〕 (6% increased Hazard Area of Effect) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 39167, 55114 |
| 37890 | Hazard Area of Effect〔繁中待核對〕 | 危險增加6% 效果範圍〔套用數值〕 (6% increased Hazard Area of Effect) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 1403, 31471 |
| 39167 | Hazard Area of Effect〔繁中待核對〕 | 危險增加6% 效果範圍〔套用數值〕 (6% increased Hazard Area of Effect) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 28637, 49652 |
| 49652 | Hazard Area of Effect〔繁中待核對〕 | 危險增加6% 效果範圍〔套用數值〕 (6% increased Hazard Area of Effect) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 20380, 24958, 39167 |
| 29474 | Hazard Area of Effect and Trap Cooldown Recovery Rate〔繁中待核對〕 | 增加6%陷阱冷卻時間恢復率〔套用數值〕 (6% increased Cooldown Recovery Rate for throwing Traps)<br>危險增加4% 效果範圍〔套用數值〕 (4% increased Hazard Area of Effect) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 53287, 55114 |
| 31471 | Hazard Area of Effect and Trap Cooldown Recovery Rate〔繁中待核對〕 | 增加6%陷阱冷卻時間恢復率〔套用數值〕 (6% increased Cooldown Recovery Rate for throwing Traps)<br>危險增加4% 效果範圍〔套用數值〕 (4% increased Hazard Area of Effect) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 30808, 37890, 46656, 51844 |
| 11015 | 危險傷害 (Hazard Damage) | 增加12%危險的傷害〔套用數值〕 (12% increased Hazard Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 45329, 46431 |
| 12329 | 危險傷害 (Hazard Damage) | 增加12%危險的傷害〔套用數值〕 (12% increased Hazard Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 17523, 18624 |
| 17523 | 危險傷害 (Hazard Damage) | 增加12%危險的傷害〔套用數值〕 (12% increased Hazard Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 12329, 42032, 43238 |
| 18624 | 危險傷害 (Hazard Damage) | 增加12%危險的傷害〔套用數值〕 (12% increased Hazard Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 12329, 39608, 48116 |
| 46431 | 危險傷害 (Hazard Damage) | 增加12%危險的傷害〔套用數值〕 (12% increased Hazard Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 2128, 11015, 14267, 15671 |
| 39608 | 危險持續時間 (Hazard Duration) | 增加20%危險持續時間〔套用數值〕 (20% increased Hazard Duration) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 18624, 43238 |
| 28199 | 危險禁錮累積 (Hazard Immobilisation Buildup) | 增加20%危險的禁錮累積〔套用數值〕 (20% increased Hazard Immobilisation buildup) | 主題 陷阱、擲彈、潛行與伏擊 | 45329, 60273 |
| 43238 | 危險重新佈署機率 (Hazard Rearm Chance) | Hazards have 5% Surpassing Chance to Rearm〔繁中待核對〕 | 主題 陷阱、擲彈、潛行與伏擊 | 17523, 30408, 39608 |
| 2211 | 捷光環傷害 (Herald Damage) | 捷技能增加 20% 傷害 (Herald Skills deal 20% increased Damage) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 7473, 38398 |
| 7473 | 捷光環傷害 (Herald Damage) | 捷技能增加 20% 傷害 (Herald Skills deal 20% increased Damage) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 2211, 30808 |
| 27859 | 捷光環傷害 (Herald Damage) | 捷技能增加 20% 傷害 (Herald Skills deal 20% increased Damage) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 38694, 38763, 57190 |
| 28835 | 捷光環傷害 (Herald Damage) | 被捷光環影響時，增加 12% 傷害 (12% increased Damage while affected by a Herald) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 8157, 28044, 43088, 56847, 60480 |
| 38694 | 捷光環傷害 (Herald Damage) | 捷技能增加 20% 傷害 (Herald Skills deal 20% increased Damage) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 22188, 27859 |
| 56847 | 捷光環傷害 (Herald Damage) | 被捷光環影響時，增加 12% 傷害 (12% increased Damage while affected by a Herald) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 2582, 28835 |
| 178 | 保留捷光環 (Herald Reservation) | 捷光環技能增加8% 保留效率〔套用數值〕 (8% increased Reservation Efficiency of Herald Skills) | 主題 魔力、精魂與成本、詛咒、印記、捷與戰吼 | 28044, 43088 |
| 8157 | 保留捷光環 (Herald Reservation) | 捷光環技能增加8% 保留效率〔套用數值〕 (8% increased Reservation Efficiency of Herald Skills) | 主題 魔力、精魂與成本、詛咒、印記、捷與戰吼 | 28835 |
| 22188 | 保留捷光環 (Herald Reservation) | 捷光環技能增加6% 保留效率〔套用數值〕 (6% increased Reservation Efficiency of Herald Skills) | 主題 魔力、精魂與成本、詛咒、印記、捷與戰吼 | 38694, 38763, 38814 |
| 31898 | 保留捷光環 (Herald Reservation) | 捷光環技能增加6% 保留效率〔套用數值〕 (6% increased Reservation Efficiency of Herald Skills) | 主題 魔力、精魂與成本、詛咒、印記、捷與戰吼 | 3921, 35284 |
| 35284 | 保留捷光環 (Herald Reservation) | 捷光環技能增加6% 保留效率〔套用數值〕 (6% increased Reservation Efficiency of Herald Skills) | 主題 魔力、精魂與成本、詛咒、印記、捷與戰吼 | 30808, 31898 |
| 38763 | 保留捷光環 (Herald Reservation) | 捷光環技能增加6% 保留效率〔套用數值〕 (6% increased Reservation Efficiency of Herald Skills) | 主題 魔力、精魂與成本、詛咒、印記、捷與戰吼 | 22188, 27859 |
| 60480 | 保留捷光環 (Herald Reservation) | 捷光環技能增加8% 保留效率〔套用數值〕 (8% increased Reservation Efficiency of Herald Skills) | 主題 魔力、精魂與成本、詛咒、印記、捷與戰吼 | 28835 |
| 9324 | 點燃持續時間 (Ignite Duration) | 增加 8% 敵人點燃持續時間 (8% increased Ignite Duration on Enemies) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 30334, 47931 |
| 30334 | 點燃持續時間 (Ignite Duration) | 增加 8% 敵人點燃持續時間 (8% increased Ignite Duration on Enemies) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 9324, 56214 |
| 56214 | 點燃持續時間 (Ignite Duration) | 增加 8% 敵人點燃持續時間 (8% increased Ignite Duration on Enemies) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 30334, 43939 |
| 27186 | 你身上的點燃效果 (Ignite Effect on You) | 減少10%你身上的點燃效果〔套用數值〕 (10% reduced Magnitude of Ignite on you) | 主題 中毒、流血與其他異常 | 61170, 62963 |
| 15522 | 點燃幅度 (Ignite Magnitude) | 增加12%點燃幅度〔套用數值〕 (12% increased Ignite Magnitude) | 主題 中毒、流血與其他異常 | 17348, 24630 |
| 17348 | 點燃幅度 (Ignite Magnitude) | 增加12%點燃幅度〔套用數值〕 (12% increased Ignite Magnitude) | 主題 中毒、流血與其他異常 | 11275, 15522 |
| 32364 | 點燃幅度 (Ignite Magnitude) | 增加12%點燃幅度〔套用數值〕 (12% increased Ignite Magnitude) | 主題 中毒、流血與其他異常 | 32858, 59083 |
| 34290 | 點燃幅度 (Ignite Magnitude) | 增加12%點燃幅度〔套用數值〕 (12% increased Ignite Magnitude) | 主題 中毒、流血與其他異常 | 35324, 57832 |
| 44487 | 點燃幅度 (Ignite Magnitude) | 增加12%點燃幅度〔套用數值〕 (12% increased Ignite Magnitude) | 主題 中毒、流血與其他異常 | 39884, 45137 |
| 45137 | 點燃幅度 (Ignite Magnitude) | 增加12%點燃幅度〔套用數值〕 (12% increased Ignite Magnitude) | 主題 中毒、流血與其他異常 | 31903, 44487 |
| 57832 | 點燃幅度 (Ignite Magnitude) | 增加12%點燃幅度〔套用數值〕 (12% increased Ignite Magnitude) | 主題 中毒、流血與其他異常 | 34290, 46300 |
| 59083 | 點燃幅度 (Ignite Magnitude) | 增加12%點燃幅度〔套用數值〕 (12% increased Ignite Magnitude) | 主題 中毒、流血與其他異常 | 32364, 34015 |
| 1073 | 點燃幅度和中毒幅度 (Ignite Magnitude and Poison Magnitude) | 增加6%點燃幅度〔套用數值〕 (6% increased Ignite Magnitude)<br>增加6%你所施加之中毒的幅度〔套用數值〕 (6% increased Magnitude of Poison you inflict) | 主題 中毒、流血與其他異常 | 261, 32858 |
| 17885 | 你身上的點燃幅度 (Ignite Magnitude on You) | 減少15%你身上的點燃效果〔套用數值〕 (15% reduced Magnitude of Ignite on you) | 主題 中毒、流血與其他異常 | 11392, 16878, 23630 |
| 19794 | 你身上的點燃幅度 (Ignite Magnitude on You) | 減少15%你身上的點燃效果〔套用數值〕 (15% reduced Magnitude of Ignite on you) | 主題 中毒、流血與其他異常 | 16878, 23630, 51868 |
| 3365 | 禁錮累積 (Immobilisation Buildup) | 增加15%禁錮累積〔套用數值〕 (15% increased Immobilisation Buildup) | — | 27853, 59289 |
| 11667 | 禁錮累積 (Immobilisation Buildup) | 增加10%對創造物的禁錮累積〔套用數值〕 (10% increased Immobilisation buildup against Constructs) | — | 48617, 60085 |
| 16786 | 禁錮累積 (Immobilisation Buildup) | 增加15%禁錮累積〔套用數值〕 (15% increased Immobilisation Buildup) | — | 19001, 20467 |
| 19001 | 禁錮累積 (Immobilisation Buildup) | 增加15%禁錮累積〔套用數值〕 (15% increased Immobilisation Buildup) | — | 16786, 29899 |
| 59289 | 禁錮累積 (Immobilisation Buildup) | 增加15%禁錮累積〔套用數值〕 (15% increased Immobilisation Buildup) | — | 3365, 22532 |
| 3418 | Impale Magnitude〔繁中待核對〕 | 增加12% 穿刺幅度〔套用數值〕 (12% increased Impale Magnitude) | 主題 攻擊、武器與投射物 | 12237, 55982 |
| 12398 | Impale Magnitude〔繁中待核對〕 | 增加12% 穿刺幅度〔套用數值〕 (12% increased Impale Magnitude) | 主題 攻擊、武器與投射物 | 31288, 63365 |
| 16109 | Impale Magnitude〔繁中待核對〕 | 增加12% 穿刺幅度〔套用數值〕 (12% increased Impale Magnitude) | 主題 攻擊、武器與投射物 | 17246, 32443, 50359 |
| 31288 | Impale Magnitude〔繁中待核對〕 | 增加12% 穿刺幅度〔套用數值〕 (12% increased Impale Magnitude) | 主題 攻擊、武器與投射物 | 12398, 13890, 43691 |
| 32443 | Impale Magnitude〔繁中待核對〕 | 增加12% 穿刺幅度〔套用數值〕 (12% increased Impale Magnitude) | 主題 攻擊、武器與投射物 | 16109, 47976 |
| 5655 | Impale Magnitude and Poison Damage〔繁中待核對〕 | 增加6% 穿刺幅度〔套用數值〕 (6% increased Impale Magnitude)<br>增加6%你所施加之中毒的幅度〔套用數值〕 (6% increased Magnitude of Poison you inflict) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 12237, 51741 |
| 12237 | Impale Magnitude and Poison Damage〔繁中待核對〕 | 增加6% 穿刺幅度〔套用數值〕 (6% increased Impale Magnitude)<br>增加6%你所施加之中毒的幅度〔套用數值〕 (6% increased Magnitude of Poison you inflict) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 3418, 5655, 64667 |
| 64667 | Impale Magnitude and Poison Damage〔繁中待核對〕 | 增加6% 穿刺幅度〔套用數值〕 (6% increased Impale Magnitude)<br>增加6%你所施加之中毒的幅度〔套用數值〕 (6% increased Magnitude of Poison you inflict) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 12237, 44360, 55982 |
| 31419 | 增加持續時間 (Increased Duration) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 35787, 53405 |
| 31554 | 增加持續時間 (Increased Duration) | 增加 15% 技能效果持續時間 (15% increased Skill Effect Duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 冷卻、範圍、持續時間與觸發 | 19162, 49929 |
| 31805 | 增加持續時間 (Increased Duration) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 44461, 52298 |
| 35787 | 增加持續時間 (Increased Duration) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 31419, 42813 |
| 39280 | 增加持續時間 (Increased Duration) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 32951, 44669 |
| 44461 | 增加持續時間 (Increased Duration) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 31805, 54998 |
| 44669 | 增加持續時間 (Increased Duration) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 10131, 39280 |
| 38103 | 增加持續時間和暈眩門檻 (Increased Duration and Stun Threshold) | 增加8% 暈眩門檻〔套用數值〕 (8% increased Stun Threshold)<br>增加 8% 技能效果持續時間 (8% increased Skill Effect Duration) | 主題 防禦、抗性與承傷、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 6898, 25429 |
| 41838 | 增加持續時間和暈眩門檻 (Increased Duration and Stun Threshold) | 增加8% 暈眩門檻〔套用數值〕 (8% increased Stun Threshold)<br>增加 8% 技能效果持續時間 (8% increased Skill Effect Duration) | 主題 防禦、抗性與承傷、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 25429, 28950 |
| 3091 | 灌注法術傷害 (Infused Spell Damage) | 若你近期消耗元素灌注，增加15%法術傷害〔套用數值〕 (15% increased Spell Damage if you have consumed an Elemental Infusion Recently) | 主題 法術、元素與穿透、暴擊與傷害條件 | 8782, 24060 |
| 24060 | 灌注法術傷害 (Infused Spell Damage) | 若你近期消耗元素灌注，增加15%法術傷害〔套用數值〕 (15% increased Spell Damage if you have consumed an Elemental Infusion Recently) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3091, 51194 |
| 29391 | 灌注法術傷害 (Infused Spell Damage) | 若你近期消耗元素灌注，增加15%法術傷害〔套用數值〕 (15% increased Spell Damage if you have consumed an Elemental Infusion Recently) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5314, 29009, 29800, 50715, 61354 |
| 45522 | 灌注法術傷害 (Infused Spell Damage) | 若你近期消耗元素灌注，增加15%法術傷害〔套用數值〕 (15% increased Spell Damage if you have consumed an Elemental Infusion Recently) | Witch：混沌傷害 (Chaos Damage)／增加 10% 混沌傷害 (10% increased Chaos Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件 | 22314, 64046 |
| 50336 | 灌注法術傷害 (Infused Spell Damage) | 技能有5% 機率不會移除元素灌注，但仍視為將其消耗〔套用數值〕 (Skills have 5% chance to not remove Elemental Infusions but still count as consuming them) | 主題 法術、元素與穿透、暴擊與傷害條件 | 10641, 41029 |
| 55909 | 灌注法術傷害 (Infused Spell Damage) | 若你近期消耗元素灌注，增加15%法術傷害〔套用數值〕 (15% increased Spell Damage if you have consumed an Elemental Infusion Recently) | Witch：混沌傷害 (Chaos Damage)／增加 10% 混沌傷害 (10% increased Chaos Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件 | 60230, 64046 |
| 44188 | 灌注和暴擊球持續時間 (Infusion and Power Charge Duration) | 暴擊球的持續時間延長 10% (10% increased Power Charge Duration)<br>增加10%元素灌注持續時間〔套用數值〕 (10% increased Elemental Infusion duration) | 主題 法術、元素與穿透、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 51892, 64427 |
| 51892 | 灌注和暴擊球持續時間 (Infusion and Power Charge Duration) | 暴擊球的持續時間延長 10% (10% increased Power Charge Duration)<br>增加10%元素灌注持續時間〔套用數值〕 (10% increased Elemental Infusion duration) | 主題 法術、元素與穿透、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 44188, 59387, 64427 |
| 64427 | 灌注和暴擊球持續時間 (Infusion and Power Charge Duration) | 暴擊球的持續時間延長 10% (10% increased Power Charge Duration)<br>增加10%元素灌注持續時間〔套用數值〕 (10% increased Elemental Infusion duration) | 主題 法術、元素與穿透、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 17672, 44188, 51892 |
| 12324 | 灌注機率 (Infusion Chance) | 拾取元素灌注時,有5%機率 (5% chance when collecting an Elemental Infusion to gain an)<br>獲得額外一個同類型的元素灌注 (additional Elemental Infusion of the same type) | 主題 法術、元素與穿透 | 24764, 30985 |
| 30985 | 灌注機率 (Infusion Chance) | 拾取元素灌注時,有5%機率 (5% chance when collecting an Elemental Infusion to gain an)<br>獲得額外一個同類型的元素灌注 (additional Elemental Infusion of the same type) | 主題 法術、元素與穿透 | 11284, 12324 |
| 18793 | 灌注消耗機率 (Infusion Consumption Chance) | 技能有5% 機率不會移除元素灌注，但仍視為將其消耗〔套用數值〕 (Skills have 5% chance to not remove Elemental Infusions but still count as consuming them) | 主題 法術、元素與穿透 | 33639, 51194 |
| 33639 | 灌注消耗機率 (Infusion Consumption Chance) | 技能有5% 機率不會移除元素灌注，但仍視為將其消耗〔套用數值〕 (Skills have 5% chance to not remove Elemental Infusions but still count as consuming them) | 主題 法術、元素與穿透 | 18793, 24087 |
| 10641 | 灌注持續時間 (Infusion Duration) | 技能有5% 機率不會移除元素灌注，但仍視為將其消耗〔套用數值〕 (Skills have 5% chance to not remove Elemental Infusions but still count as consuming them) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 683, 49581, 50336 |
| 11284 | 灌注持續時間 (Infusion Duration) | 增加10%元素灌注持續時間〔套用數值〕 (10% increased Elemental Infusion duration) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 30985, 31697, 50104 |
| 31697 | 灌注持續時間 (Infusion Duration) | 增加10%元素灌注持續時間〔套用數值〕 (10% increased Elemental Infusion duration) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 11284, 51303 |
| 51194 | 灌注持續時間 (Infusion Duration) | 增加10%元素灌注持續時間〔套用數值〕 (10% increased Elemental Infusion duration) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 18793, 24060, 49512 |
| 51303 | 灌注持續時間 (Infusion Duration) | 增加10%元素灌注持續時間〔套用數值〕 (10% increased Elemental Infusion duration) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 31697, 38965 |
| 6287 | 智慧 (Intelligence) | +8智慧〔套用數值〕 (+8 to Intelligence) | 主題 屬性與門檻 | 364, 14428 |
| 8349 | 智慧 (Intelligence) | +8智慧〔套用數值〕 (+8 to Intelligence) | 主題 屬性與門檻 | 31644, 56564 |
| 9620 | 智慧 (Intelligence) | +8智慧〔套用數值〕 (+8 to Intelligence) | 主題 屬性與門檻 | 26098, 35356 |
| 14428 | 智慧 (Intelligence) | +8智慧〔套用數值〕 (+8 to Intelligence) | 主題 屬性與門檻 | 6287, 32976 |
| 32436 | 智慧 (Intelligence) | +8智慧〔套用數值〕 (+8 to Intelligence) | 主題 屬性與門檻 | 5332, 62505 |
| 42226 | 智慧 (Intelligence) | +10 智慧 (+10 to Intelligence) | 主題 屬性與門檻 | 17792, 34892, 48773 |
| 50755 | 智慧 (Intelligence) | +8智慧〔套用數值〕 (+8 to Intelligence) | 主題 屬性與門檻 | 10131, 19355, 39567 |
| 50816 | 智慧 (Intelligence) | +8智慧〔套用數值〕 (+8 to Intelligence) | 主題 屬性與門檻 | 37974, 39567, 46554 |
| 56564 | 智慧 (Intelligence) | +8智慧〔套用數值〕 (+8 to Intelligence) | 主題 屬性與門檻 | 8349, 42077 |
| 62505 | 智慧 (Intelligence) | +8智慧〔套用數值〕 (+8 to Intelligence) | 主題 屬性與門檻 | 32436, 34813 |
| 64990 | 智慧 (Intelligence) | +8智慧〔套用數值〕 (+8 to Intelligence) | 主題 屬性與門檻 | 18897, 27705, 60891 |
| 16024 | 祈願暴擊傷害 (Invocation Critical Damage) | 祈願法術增加20% 暴擊傷害加成〔套用數值〕 (Invocation Spells have 20% increased Critical Damage Bonus) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 29288, 42245 |
| 3438 | 祈願法術傷害 (Invocation Spell Damage) | 祈願法術增加15% 造成的傷害〔套用數值〕 (Invocated Spells deal 15% increased Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 18856, 45350 |
| 18856 | 祈願法術傷害 (Invocation Spell Damage) | 祈願法術增加15% 造成的傷害〔套用數值〕 (Invocated Spells deal 15% increased Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 3438, 24491, 50864 |
| 20861 | 祈願法術傷害 (Invocation Spell Damage) | 祈願法術增加15% 造成的傷害〔套用數值〕 (Invocated Spells deal 15% increased Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 8522, 17672, 45350 |
| 45350 | 祈願法術傷害 (Invocation Spell Damage) | 祈願法術增加15% 造成的傷害〔套用數值〕 (Invocated Spells deal 15% increased Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 3438, 20861 |
| 33137 | Jagged Ground Duration〔繁中待核對〕 | 增加10%碎裂地面持續時間〔套用數值〕 (10% increased Jagged Ground Duration) | 主題 冷卻、範圍、持續時間與觸發 | 3698, 17330, 36894 |
| 36894 | Jagged Ground Duration〔繁中待核對〕 | 增加10%碎裂地面持續時間〔套用數值〕 (10% increased Jagged Ground Duration) | 主題 冷卻、範圍、持續時間與觸發 | 33137, 43778, 61938 |
| 43778 | Jagged Ground Duration〔繁中待核對〕 | 增加10%碎裂地面持續時間〔套用數值〕 (10% increased Jagged Ground Duration) | 主題 冷卻、範圍、持續時間與觸發 | 8600, 14515, 36894 |
| 14515 | 碎裂地面效果 (Jagged Ground Effect) | 增加15%你創造之碎裂地面的幅度〔套用數值〕 (15% increased Magnitude of Jagged Ground you create) | — | 43778, 61927, 61938 |
| 21744 | 碎裂地面效果 (Jagged Ground Effect) | 增加15%你創造之碎裂地面的幅度〔套用數值〕 (15% increased Magnitude of Jagged Ground you create) | — | 38345, 56959 |
| 61927 | 碎裂地面效果 (Jagged Ground Effect) | 增加15%你創造之碎裂地面的幅度〔套用數值〕 (15% increased Magnitude of Jagged Ground you create) | — | 3698, 14515, 17330 |
| 61938 | 碎裂地面效果 (Jagged Ground Effect) | 增加15%你創造之碎裂地面的幅度〔套用數值〕 (15% increased Magnitude of Jagged Ground you create) | — | 14515, 36894, 62498 |
| 5163 | 擊退和暈眩累積 (Knockback and Stun Buildup) | 10% increased Stun Buildup〔繁中待核對〕<br>增加10%擊退距離〔套用數值〕 (10% increased Knockback Distance) | 主題 中毒、流血與其他異常 | 24958, 26726 |
| 26726 | 擊退和暈眩累積 (Knockback and Stun Buildup) | 10% increased Stun Buildup〔繁中待核對〕<br>增加10%擊退距離〔套用數值〕 (10% increased Knockback Distance) | 主題 中毒、流血與其他異常 | 5163, 48103 |
| 14176 | 最大盛怒 (Later Rage Loss Start) | 失去固有盛怒的時間延緩 1 秒 (Inherent Rage loss starts 1 second later) | 主題 藥劑、護符與資源層數 | 18004, 39621 |
| 18004 | 最大盛怒 (Later Rage Loss Start) | 失去固有盛怒的時間延緩 1 秒 (Inherent Rage loss starts 1 second later) | 主題 藥劑、護符與資源層數 | 8881, 14176 |
| 37869 | 最大盛怒 (Later Rage Loss Start) | 失去固有盛怒的時間延緩 1 秒 (Inherent Rage loss starts 1 second later) | 主題 藥劑、護符與資源層數 | 21413, 60068 |
| 39621 | 最大盛怒 (Later Rage Loss Start) | 失去固有盛怒的時間延緩 1 秒 (Inherent Rage loss starts 1 second later) | 主題 藥劑、護符與資源層數 | 14176, 57703 |
| 21413 | 最大盛怒 (Later Rage Loss Start ) | 失去固有盛怒的時間延緩 1 秒 (Inherent Rage loss starts 1 second later) | 主題 藥劑、護符與資源層數 | 28408, 37869 |
| 13311 | 生命 (Life) | 增加2% 最大生命〔套用數值〕 (2% increased maximum Life) | 主題 生命與回復 | 38489, 55613 |
| 38489 | 生命 (Life) | 增加2% 最大生命〔套用數值〕 (2% increased maximum Life) | 主題 生命與回復 | 13311, 49467 |
| 55613 | 生命 (Life) | 增加2% 最大生命〔套用數值〕 (2% increased maximum Life) | 主題 生命與回復 | 13311, 61197 |
| 19470 | 生命和魔力藥劑回復 (Life and Mana Flask Recovery) | 增加15%藥劑的生命和魔力恢復〔套用數值〕 (15% increased Life and Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 10053, 35987 |
| 50328 | 生命和魔力藥劑回復 (Life and Mana Flask Recovery) | 增加15%藥劑的生命和魔力恢復〔套用數值〕 (15% increased Life and Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 10053, 28992 |
| 21792 | 擊殺時回復生命和魔力 (Life and Mana on Kill) | 擊殺時恢復 1% 生命 (Recover 1% of maximum Life on Kill)<br>擊殺時恢復 1% 魔力 (Recover 1% of maximum Mana on Kill) | 主題 生命與回復、魔力、精魂與成本 | 23244, 29899 |
| 4970 | 生命及魔力回復率 (Life and Mana Regeneration Rate) | 增加 10% 生命回復率 (10% increased Life Regeneration rate)<br>增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 23195, 44872 |
| 23195 | 生命及魔力回復率 (Life and Mana Regeneration Rate) | 增加 10% 生命回復率 (10% increased Life Regeneration rate)<br>增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 4970, 55375 |
| 16090 | 生命消耗 (Life Costs) | 6% 技能魔力消耗轉換為生命消耗〔套用數值〕 (6% of Skill Mana Costs Converted to Life Costs) | 主題 生命與回復、魔力、精魂與成本 | 50302, 53405 |
| 43324 | 生命消耗 (Life Costs) | 8% 技能魔力消耗轉換為生命消耗〔套用數值〕 (8% of Skill Mana Costs Converted to Life Costs) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本 | 51618, 57596 |
| 50302 | 生命消耗 (Life Costs) | 6% 技能魔力消耗轉換為生命消耗〔套用數值〕 (6% of Skill Mana Costs Converted to Life Costs) | 主題 生命與回復、魔力、精魂與成本 | 16090, 63470 |
| 57596 | 生命消耗 (Life Costs) | 8% 技能魔力消耗轉換為生命消耗〔套用數值〕 (8% of Skill Mana Costs Converted to Life Costs) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本 | 13468, 43324 |
| 63470 | 生命消耗 (Life Costs) | 6% 技能魔力消耗轉換為生命消耗〔套用數值〕 (6% of Skill Mana Costs Converted to Life Costs) | 主題 生命與回復、魔力、精魂與成本 | 9908, 50302 |
| 9554 | 生命消耗和混沌傷害 (Life Costs and Chaos Damage) | 增加21%混沌傷害〔套用數值〕 (21% increased Chaos Damage)<br>增加 11% 技能生命消耗 (11% increased Life Cost of Skills)<br>3% 技能魔力消耗轉換為生命消耗〔套用數值〕 (3% of Skill Mana Costs Converted to Life Costs) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 1628, 8723 |
| 24993 | 生命消耗和混沌傷害 (Life Costs and Chaos Damage) | 增加21%混沌傷害〔套用數值〕 (21% increased Chaos Damage)<br>增加 11% 技能生命消耗 (11% increased Life Cost of Skills)<br>3% 技能魔力消耗轉換為生命消耗〔套用數值〕 (3% of Skill Mana Costs Converted to Life Costs) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 43721, 54297 |
| 25678 | 生命消耗和混沌傷害 (Life Costs and Chaos Damage) | 增加21%混沌傷害〔套用數值〕 (21% increased Chaos Damage)<br>增加 11% 技能生命消耗 (11% increased Life Cost of Skills)<br>3% 技能魔力消耗轉換為生命消耗〔套用數值〕 (3% of Skill Mana Costs Converted to Life Costs) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 49258, 54297 |
| 43721 | 生命消耗和混沌傷害 (Life Costs and Chaos Damage) | 增加21%混沌傷害〔套用數值〕 (21% increased Chaos Damage)<br>增加 11% 技能生命消耗 (11% increased Life Cost of Skills)<br>3% 技能魔力消耗轉換為生命消耗〔套用數值〕 (3% of Skill Mana Costs Converted to Life Costs) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 11160, 24993 |
| 49258 | 生命消耗和混沌傷害 (Life Costs and Chaos Damage) | 增加21%混沌傷害〔套用數值〕 (21% increased Chaos Damage)<br>增加 11% 技能生命消耗 (11% increased Life Cost of Skills)<br>3% 技能魔力消耗轉換為生命消耗〔套用數值〕 (3% of Skill Mana Costs Converted to Life Costs) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 16332, 25678, 49769 |
| 54297 | 生命消耗和混沌傷害 (Life Costs and Chaos Damage) | 增加21%混沌傷害〔套用數值〕 (21% increased Chaos Damage)<br>增加 11% 技能生命消耗 (11% increased Life Cost of Skills)<br>3% 技能魔力消耗轉換為生命消耗〔套用數值〕 (3% of Skill Mana Costs Converted to Life Costs) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 23382, 24993, 25678 |
| 51618 | 生命消耗和回復率 (Life Costs and Regeneration) | 增加 15% 生命回復率 (15% increased Life Regeneration rate)<br>6% 技能魔力消耗轉換為生命消耗〔套用數值〕 (6% of Skill Mana Costs Converted to Life Costs) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本 | 11580, 43324, 49357 |
| 3775 | 生命藥劑充能 (Life Flask Charges) | 增加12% 生命藥劑充能獲取〔套用數值〕 (12% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 23788, 28106, 45244 |
| 7412 | 生命藥劑充能 (Life Flask Charges) | 增加15% 生命藥劑充能獲取〔套用數值〕 (15% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 52803, 57945 |
| 13619 | 生命藥劑充能 (Life Flask Charges) | 增加15% 生命藥劑充能獲取〔套用數值〕 (15% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 12208, 23685, 59600 |
| 14448 | 生命藥劑充能 (Life Flask Charges) | 增加10% 生命藥劑充能獲取〔套用數值〕 (10% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 63725, 64446 |
| 23343 | 生命藥劑充能 (Life Flask Charges) | 增加12% 生命藥劑充能獲取〔套用數值〕 (12% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 45244, 58388 |
| 28106 | 生命藥劑充能 (Life Flask Charges) | 增加12% 生命藥劑充能獲取〔套用數值〕 (12% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 3775, 30392 |
| 45709 | 生命藥劑充能 (Life Flask Charges) | 增加 15% 來自藥劑的生命恢復 (15% increased Life Recovery from Flasks)<br>增加10% 生命藥劑充能獲取〔套用數值〕 (10% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 26363, 38296, 52803 |
| 63725 | 生命藥劑充能 (Life Flask Charges) | 增加10% 生命藥劑充能獲取〔套用數值〕 (10% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 14448, 28175, 64757 |
| 64446 | 生命藥劑充能 (Life Flask Charges) | 增加10% 生命藥劑充能獲取〔套用數值〕 (10% increased Life Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 14448, 16330 |
| 989 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 12255, 26416 |
| 7060 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 24339, 53131 |
| 12208 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 13619, 30871, 32813 |
| 12255 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 989, 27740, 62498 |
| 13157 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 30392, 58388 |
| 16358 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 6475, 64757 |
| 24339 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 7060, 58295 |
| 26416 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 989, 35792 |
| 30871 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 12208, 49466, 63566 |
| 31855 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 37408, 65009 |
| 32813 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 12208, 35809, 59600 |
| 45962 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 7922, 48589 |
| 48589 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 7183, 15617, 45962 |
| 49291 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 26363, 57945 |
| 49466 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 9411, 30871 |
| 53464 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 50362, 55279 |
| 55279 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 10554, 34015, 53464 |
| 57858 | 生命藥劑恢復 (Life Flask Recovery) | 增加 10% 藥劑充能獲取 (10% increased Flask Charges gained) | 主題 生命與回復、藥劑、護符與資源層數 | 5780, 42014 |
| 57945 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 7412, 14658, 49291 |
| 58388 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 13157, 17702, 23343 |
| 60738 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 24825, 37408 |
| 64757 | 生命藥劑恢復 (Life Flask Recovery) | 增加 20% 藥劑回復生命 (20% increased Life Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 16358, 63725 |
| 9411 | 生命藥劑 (Life Flasks) | 貧血狀態時，使用藥劑增加40% 生命恢復〔套用數值〕 (40% increased Life Recovery from Flasks used when on Low Life) | 主題 生命與回復、藥劑、護符與資源層數 | 49466, 59600, 64434 |
| 59600 | 生命藥劑 (Life Flasks) | 貧血狀態時，使用藥劑增加40% 生命恢復〔套用數值〕 (40% increased Life Recovery from Flasks used when on Low Life) | 主題 生命與回復、藥劑、護符與資源層數 | 9411, 13619, 32813 |
| 2119 | 生命偷取 (Life Leech) | 增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched) | 主題 生命與回復 | 10772, 39274, 53505 |
| 2888 | 生命偷取 (Life Leech) | 增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched) | 主題 生命與回復 | 8827, 47316 |
| 21468 | 生命偷取 (Life Leech) | 增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched) | 主題 生命與回復 | 39274, 53505, 54818 |
| 21716 | 生命偷取 (Life Leech) | 增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched) | 主題 生命與回復 | 9583, 16691, 28175 |
| 26520 | 生命偷取 (Life Leech) | 增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched) | 主題 生命與回復 | 7628, 37190, 58783 |
| 29788 | 生命偷取 (Life Leech) | 增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched) | 主題 生命與回復 | 44419, 46060 |
| 37190 | 生命偷取 (Life Leech) | 增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched) | 主題 生命與回復 | 26520, 35855 |
| 39274 | 生命偷取 (Life Leech) | 生命偷取速度減慢8%〔套用數值〕 (Leech Life 8% slower) | 主題 生命與回復 | 2119, 21468 |
| 44419 | 生命偷取 (Life Leech) | 增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched) | 主題 生命與回復 | 7251, 29788, 51299 |
| 53505 | 生命偷取 (Life Leech) | 生命偷取速度加快8%〔套用數值〕 (Leech Life 8% faster) | 主題 生命與回復 | 2119, 21468 |
| 18519 | 生命偷取和盟友傷害 (Life Leech and Companion Damage) | 增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched)<br>增加12%盟友造成的傷害〔套用數值〕 (Companions deal 12% increased Damage) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 17600, 30910 |
| 9583 | Life Leech and Life〔繁中待核對〕 | 增加1% 最大生命〔套用數值〕 (1% increased maximum Life)<br>增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched) | 主題 生命與回復 | 21716, 47316 |
| 8852 | 生命偷取和偷取速度減慢 (Life Leech and Slower Leech) | 增加12%生命偷取量〔套用數值〕 (12% increased amount of Life Leeched)<br>生命偷取速度減慢5%〔套用數值〕 (Leech Life 5% slower) | 主題 生命與回復 | 51535, 59785 |
| 51535 | 生命偷取和偷取速度減慢 (Life Leech and Slower Leech) | 增加12%生命偷取量〔套用數值〕 (12% increased amount of Life Leeched)<br>生命偷取速度減慢5%〔套用數值〕 (Leech Life 5% slower) | 主題 生命與回復 | 8852, 55063 |
| 55063 | 生命偷取和偷取速度減慢 (Life Leech and Slower Leech) | 增加12%生命偷取量〔套用數值〕 (12% increased amount of Life Leeched)<br>生命偷取速度減慢5%〔套用數值〕 (Leech Life 5% slower) | 主題 生命與回復 | 18397, 51535 |
| 48583 | 生命偷取、偷取時的護甲和閃避 (Life Leech, Armour and Evasion while Leeching) | 增加6%生命偷取量〔套用數值〕 (6% increased amount of Life Leeched)<br>偷取時護甲值和閃避值提高8%〔套用數值〕 (8% increased Armour and Evasion Rating while Leeching) | 主題 生命與回復、防禦、抗性與承傷 | 35855, 58783 |
| 58783 | 生命偷取、偷取時的護甲和閃避 (Life Leech, Armour and Evasion while Leeching) | 增加6%生命偷取量〔套用數值〕 (6% increased amount of Life Leeched)<br>偷取時護甲值和閃避值提高8%〔套用數值〕 (8% increased Armour and Evasion Rating while Leeching) | 主題 生命與回復、防禦、抗性與承傷 | 26520, 48583 |
| 4560 | 擊殺時回復生命 (Life on Kill) | 擊殺時恢復 1% 生命 (Recover 1% of maximum Life on Kill) | 主題 生命與回復 | 665, 43834 |
| 24239 | 擊殺時回復生命 (Life on Kill) | 每個被擊殺的敵人，獲得 5 生命 (Gain 5 Life per enemy killed) | 主題 生命與回復 | 34136, 55846 |
| 26931 | 擊殺時回復生命 (Life on Kill) | 每個被擊殺的敵人，獲得 3 生命 (Gain 3 Life per enemy killed) | Monk：擊殺時回復生命 (Life on Kill)／每個被擊殺的敵人，獲得 3 生命 (Gain 3 Life per enemy killed)<br>Shadow：擊殺時回復生命 (Life on Kill)／每個被擊殺的敵人，獲得 3 生命 (Gain 3 Life per enemy killed)<br>旗標 isSwitchable<br>主題 生命與回復 | 7344, 48198 |
| 52464 | 擊殺時回復生命 (Life on Kill) | 擊殺時恢復 1% 生命 (Recover 1% of maximum Life on Kill) | 主題 生命與回復 | 8045, 24958, 54351, 64927 |
| 54351 | 擊殺時回復生命 (Life on Kill) | 擊殺時恢復 1% 生命 (Recover 1% of maximum Life on Kill) | 主題 生命與回復 | 24062, 52464, 64927 |
| 55846 | 擊殺時回復生命 (Life on Kill) | 每個被擊殺的敵人，獲得 5 生命 (Gain 5 Life per enemy killed) | 主題 生命與回復 | 24239, 40213 |
| 58182 | 擊殺時回復生命 (Life on Kill) | 每個被擊殺的敵人，獲得 3 生命 (Gain 3 Life per enemy killed) | Monk：擊殺時回復生命 (Life on Kill)／每個被擊殺的敵人，獲得 3 生命 (Gain 3 Life per enemy killed)<br>Shadow：擊殺時回復生命 (Life on Kill)／每個被擊殺的敵人，獲得 3 生命 (Gain 3 Life per enemy killed)<br>旗標 isSwitchable<br>主題 生命與回復 | 7344, 49220 |
| 65523 | 擊殺時回復生命 (Life on Kill) | 擊殺時恢復 1% 生命 (Recover 1% of maximum Life on Kill) | 主題 生命與回復 | 33065, 43834 |
| 2508 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 47168, 59425 |
| 6079 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 10242, 25557 |
| 10242 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 6079, 38111 |
| 21540 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 27658, 40783, 58090 |
| 22141 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 51797, 54521 |
| 23822 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 9652, 58779 |
| 27658 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 13542, 21540 |
| 34367 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 48774, 58090 |
| 38212 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 57683, 57821 |
| 51797 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 22141, 23939 |
| 54288 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 35966, 41105 |
| 57683 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 35031, 38212 |
| 58090 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 21540, 34367, 57710 |
| 59413 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 18101, 61615 |
| 59425 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 2508, 23939 |
| 59603 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 4203, 62159 |
| 62159 | 生命受創回復 (Life Recoup) | 承受 4% 傷害補償為生命 (4% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 57110, 59603 |
| 38368 | Life Recoup and Recoup Speed〔繁中待核對〕 | 承受的3% 傷害補償為生命〔套用數值〕 (3% of Damage taken Recouped as Life)<br>增加6%補償效果速度〔套用數值〕 (6% increased speed of Recoup Effects) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 4091, 35966 |
| 41105 | Life Recoup and Recoup Speed〔繁中待核對〕 | 承受的2% 傷害補償為生命〔套用數值〕 (2% of Damage taken Recouped as Life)<br>增加5%補償效果速度〔套用數值〕 (5% increased speed of Recoup Effects) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 21568, 38835, 54288 |
| 15801 | 生命補償速度 (Life Recoup Speed) | 增加8%補償效果速度〔套用數值〕 (8% increased speed of Recoup Effects) | 主題 生命與回復 | 4140, 28580, 45880 |
| 1499 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 33830, 57821 |
| 4665 | 生命回復 (Life Regeneration) | 每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second) | Warrior：生命回復 (Life Regeneration)／每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second)<br>旗標 isSwitchable<br>主題 生命與回復 | 1913, 61534 |
| 6153 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 10362, 44952 |
| 11329 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 39759, 48035, 48670 |
| 11916 | 生命回復 (Life Regeneration) | 每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second) | Duelist：生命回復 (Life Regeneration)／每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second)<br>Mercenary：生命回復 (Life Regeneration)／每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second)<br>旗標 isSwitchable<br>主題 生命與回復 | 28370, 50609 |
| 14926 | 生命回復 (Life Regeneration) | 每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second) | Duelist：生命回復 (Life Regeneration)／每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second)<br>Mercenary：生命回復 (Life Regeneration)／每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second)<br>旗標 isSwitchable<br>主題 生命與回復 | 50609, 56910 |
| 16311 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 14654, 32600 |
| 17294 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 19330, 35265, 45916 |
| 19330 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 17294, 27501 |
| 20303 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 9908, 32600 |
| 22045 | 生命回復 (Life Regeneration) | 每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second) | 主題 生命與回復 | 13505, 30704, 63209 |
| 27501 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 19330, 34340, 45916 |
| 32600 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 6304, 16311, 20303 |
| 33830 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 1499, 35031 |
| 39759 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 11329, 15374, 48035 |
| 45916 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 17294, 27501 |
| 48035 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 11329, 15374, 39759 |
| 52659 | 生命回復 (Life Regeneration) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 10362, 59589 |
| 61534 | 生命回復 (Life Regeneration) | 每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second) | Warrior：生命回復 (Life Regeneration)／每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second)<br>旗標 isSwitchable<br>主題 生命與回復 | 4665, 7721 |
| 30704 | 生命回復及傷害 (Life Regeneration and Damage) | 增加 5% 傷害 (5% increased Damage)<br>每秒回復 0.1% 生命 (Regenerate 0.1% of maximum Life per second) | 主題 生命與回復、暴擊與傷害條件 | 6898, 22045, 63209 |
| 63209 | 生命回復及傷害 (Life Regeneration and Damage) | 增加 5% 傷害 (5% increased Damage)<br>每秒回復 0.1% 生命 (Regenerate 0.1% of maximum Life per second) | 主題 生命與回復、暴擊與傷害條件 | 17655, 22045, 30704, 36602 |
| 13562 | 貧血時的生命回復 (Life Regeneration on Low Life) | 貧血狀態時，使用藥劑增加20% 生命恢復〔套用數值〕 (20% increased Life Recovery from Flasks used when on Low Life) | 主題 生命與回復、藥劑、護符與資源層數 | 23650, 56616 |
| 23650 | 貧血時的生命回復 (Life Regeneration on Low Life) | 貧血狀態時增加15% 的生命回復率〔套用數值〕 (15% increased Life Regeneration Rate while on Low Life) | 主題 生命與回復 | 7628, 13562, 43895 |
| 43895 | 貧血時的生命回復 (Life Regeneration on Low Life) | 貧血狀態時增加15% 的生命回復率〔套用數值〕 (15% increased Life Regeneration Rate while on Low Life) | 主題 生命與回復 | 23650, 56616 |
| 11580 | 生命回復率 (Life Regeneration Rate) | 增加 25% 生命回復率 (25% increased Life Regeneration rate) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復 | 34769, 51618 |
| 23825 | 生命回復率 (Life Regeneration Rate) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 11572, 24325, 48552 |
| 34769 | 生命回復率 (Life Regeneration Rate) | 增加 25% 生命回復率 (25% increased Life Regeneration rate) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復 | 11580, 52115 |
| 42583 | 生命回復率 (Life Regeneration Rate) | 增加 10% 生命回復率 (10% increased Life Regeneration rate) | 主題 生命與回復 | 6714, 10499 |
| 24325 | 生命回復率和存在範圍 (Life Regeneration Rate and Presence) | 增加 5% 生命回復率 (5% increased Life Regeneration rate)<br>增加10%存在範圍的效果範圍〔套用數值〕 (10% increased Presence Area of Effect) | 主題 生命與回復、冷卻、範圍、持續時間與觸發 | 23825, 40006 |
| 40006 | 生命回復率和存在範圍 (Life Regeneration Rate and Presence) | 增加 5% 生命回復率 (5% increased Life Regeneration rate)<br>增加10%存在範圍的效果範圍〔套用數值〕 (10% increased Presence Area of Effect) | 主題 生命與回復、冷卻、範圍、持續時間與觸發 | 292, 9896, 24325 |
| 31159 | 靜止不動時的生命回復 (Life Regeneration while Stationary) | 靜止不動時增加 15% 的生命回復率 (15% increased Life Regeneration Rate while stationary) | 主題 生命與回復 | 11741, 46017 |
| 46017 | 靜止不動時的生命回復 (Life Regeneration while Stationary) | 靜止不動時增加 15% 的生命回復率 (15% increased Life Regeneration Rate while stationary) | 主題 生命與回復 | 31159, 54962 |
| 54962 | 靜止不動時的生命回復 (Life Regeneration while Stationary) | 靜止不動時增加 15% 的生命回復率 (15% increased Life Regeneration Rate while stationary) | 主題 生命與回復 | 35849, 46017 |
| 4623 | 生命法術消耗 (Life Spell Costs) | 15% 法術魔力消耗轉換為生命消耗〔套用數值〕 (15% of Spell Mana Cost Converted to Life Cost) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透 | 48524, 48530 |
| 39130 | 生命法術傷害 (Life Spell Damage) | 消耗生命的法術增加12% 法術傷害〔套用數值〕 (12% increased Spell Damage with Spells that cost Life) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 14294, 48530 |
| 48530 | 生命法術傷害和消耗 (Life Spell Damage and Costs) | 消耗生命的法術增加6% 法術傷害〔套用數值〕 (6% increased Spell Damage with Spells that cost Life)<br>8% 法術魔力消耗轉換為生命消耗〔套用數值〕 (8% of Spell Mana Cost Converted to Life Cost) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 1433, 4623, 39130 |
| 19461 | 擊中時目眩 (Lightning and Cold Damage) | 增加 8% 冰冷傷害 (8% increased Cold Damage)<br>增加 8% 閃電傷害 (8% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 56767, 64415 |
| 3544 | 閃電傷害 (Lightning Damage) | 增加 15% 閃電傷害 (15% increased Lightning Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 18353, 19953 |
| 4784 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 54099, 54200 |
| 5961 | 閃電傷害 (Lightning Damage) | 增加 10% 閃電傷害 (10% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5295, 11315, 54675 |
| 8821 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 26905, 55554, 63863 |
| 11315 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5961, 48846 |
| 11736 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 18651, 62677 |
| 17025 | 閃電傷害 (Lightning Damage) | 增加 10% 閃電傷害 (10% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 13515, 17057 |
| 17057 | 閃電傷害 (Lightning Damage) | 增加 10% 閃電傷害 (10% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 17025, 22784, 45497 |
| 17420 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 15356, 18717, 25565 |
| 18593 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 47080, 47387 |
| 18651 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 11736, 63863 |
| 18717 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 17420, 60483 |
| 19953 | 閃電傷害 (Lightning Damage) | 增加 15% 閃電傷害 (15% increased Lightning Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 3544, 50142 |
| 20649 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 2582, 62998, 65290 |
| 25565 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 722, 8273, 17420 |
| 26905 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 8821, 28975, 61419 |
| 30662 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 26291, 45383 |
| 32123 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 27875, 54678 |
| 33292 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3251, 57928 |
| 37113 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 28982, 47080 |
| 38270 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4046, 23724, 54282 |
| 43303 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 50498, 57928 |
| 44345 | 閃電傷害 (Lightning Damage) | 增加 10% 閃電傷害 (10% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 48833, 64352 |
| 44405 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 21560, 60878 |
| 45383 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 23930, 30662 |
| 47080 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 18593, 37113 |
| 48833 | 閃電傷害 (Lightning Damage) | 增加 10% 閃電傷害 (10% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4, 5564, 44345 |
| 48846 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 11315, 44566 |
| 50142 | 閃電傷害 (Lightning Damage) | 增加 15% 閃電傷害 (15% increased Lightning Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 19953, 58197 |
| 54176 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 26598, 55463 |
| 54200 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 4784, 22937, 62323 |
| 54675 | 閃電傷害 (Lightning Damage) | 增加 10% 閃電傷害 (10% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5961, 58814 |
| 54678 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 32123, 41877 |
| 55463 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 27875, 54176 |
| 57928 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 33292, 43303 |
| 60483 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 7809, 18717, 36540 |
| 62323 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 21816, 54200 |
| 63863 | 閃電傷害 (Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 8821, 18651, 27785 |
| 64083 | 閃電傷害 (Lightning Damage) | 增加 20% 閃電傷害 (20% increased Lightning Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 12940, 25570 |
| 64352 | 閃電傷害 (Lightning Damage) | 增加 10% 閃電傷害 (10% increased Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 26786, 44345 |
| 16401 | 閃電傷害和觸電積累 (Lightning Damage and Electrocute Buildup) | 增加 8% 閃電傷害 (8% increased Lightning Damage)<br>增加10%觸電累積〔套用數值〕 (10% increased Electrocute Buildup) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 12253, 44490 |
| 44490 | 閃電傷害和觸電積累 (Lightning Damage and Electrocute Buildup) | 增加 8% 閃電傷害 (8% increased Lightning Damage)<br>增加10%觸電累積〔套用數值〕 (10% increased Electrocute Buildup) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 16401, 43090 |
| 57069 | 閃電傷害和抗性 (Lightning Damage and Resistance) | 增加5% 閃電傷害〔套用數值〕 (5% increased Lightning Damage)<br>+3% 閃電抗性〔套用數值〕 (+3% to Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 52257, 65290 |
| 65290 | 閃電傷害和抗性 (Lightning Damage and Resistance) | 增加5% 閃電傷害〔套用數值〕 (5% increased Lightning Damage)<br>+3% 閃電抗性〔套用數值〕 (+3% to Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 20649, 57069 |
| 4776 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 4456, 14363 |
| 5295 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 5961, 12337 |
| 12992 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 296, 16485 |
| 14363 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 4776, 61338 |
| 15356 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 17420, 18815 |
| 16485 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 2344, 12992 |
| 18815 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 15356, 40990 |
| 27785 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 36293, 63863 |
| 29763 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 25557, 39423 |
| 30372 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 42065, 55400 |
| 31345 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 41096, 55400 |
| 36293 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 27785, 55708 |
| 38215 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 49388, 49996, 61921 |
| 39423 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 29763, 53207 |
| 53207 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 39423, 47635, 56914 |
| 53965 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 12337, 51336 |
| 55400 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 30372, 31345 |
| 56914 | 閃電穿透 (Lightning Penetration) | 傷害穿透 6% 閃電抗性 (Damage Penetrates 6% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 3128, 53207 |
| 5862 | 閃電抗性 (Lightning Resistance) | +5% 閃電抗性〔套用數值〕 (+5% to Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 22697, 53123 |
| 22697 | 閃電抗性 (Lightning Resistance) | +5% 閃電抗性〔套用數值〕 (+5% to Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 5862, 43250 |
| 36540 | 閃電抗性 (Lightning Resistance) | +5% 閃電抗性〔套用數值〕 (+5% to Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 56988, 60483 |
| 41363 | 閃電抗性 (Lightning Resistance) | +5% 閃電抗性〔套用數值〕 (+5% to Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 62498, 62518 |
| 46157 | 閃電技能連鎖機率 (Lightning Skill Chain Chance) | 閃電技能有 20% 機率額外連鎖一次 (20% chance for Lightning Skills to Chain an additional time) | 主題 法術、元素與穿透 | 37806, 53560 |
| 53560 | 閃電技能連鎖機率 (Lightning Skill Chain Chance) | 閃電技能有 20% 機率額外連鎖一次 (20% chance for Lightning Skills to Chain an additional time) | 主題 法術、元素與穿透 | 46157, 53266 |
| 13576 | 閃電技能速度 (Lightning Skill Speed) | 閃電技能增加3% 攻擊和施放速度〔套用數值〕 (3% increased Attack and Cast Speed with Lightning Skills) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透 | 17024, 53266 |
| 17024 | 閃電技能速度 (Lightning Skill Speed) | 閃電技能增加3% 攻擊和施放速度〔套用數值〕 (3% increased Attack and Cast Speed with Lightning Skills) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透 | 13576, 37372 |
| 37372 | 閃電技能速度 (Lightning Skill Speed) | 閃電技能增加3% 攻擊和施放速度〔套用數值〕 (3% increased Attack and Cast Speed with Lightning Skills) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透 | 13738, 17024 |
| 53266 | 閃電技能速度 (Lightning Skill Speed) | 閃電技能增加3% 攻擊和施放速度〔套用數值〕 (3% increased Attack and Cast Speed with Lightning Skills) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透 | 13576, 20387, 35896, 53560 |
| 12276 | 錘餘震機率 (Mace Aftershock Chance) | 8% Surpassing chance for Mace Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 13980, 26725 |
| 13937 | 錘餘震機率 (Mace Aftershock Chance) | 8% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 14693, 17791, 59777 |
| 14693 | 錘餘震機率 (Mace Aftershock Chance) | 8% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 13937, 13980 |
| 52829 | Mace Aftershock Chance and Stun Buildup〔繁中待核對〕 | 12% increased Stun Buildup〔繁中待核對〕<br>5% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 2645, 26725 |
| 526 | 錘暈眩累積 (Mace Stun Buildup) | 使用錘時，增加18%暈眩累積〔套用數值〕 (18% increased Stun Buildup with Maces) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 2645, 17791 |
| 17791 | 錘暈眩累積 (Mace Stun Buildup) | 使用錘時，增加18%暈眩累積〔套用數值〕 (18% increased Stun Buildup with Maces) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 526, 13937, 59777 |
| 49473 | Maim Chance〔繁中待核對〕 | 攻擊擊中流血的敵人時，有5% 的機率造成癱瘓〔套用數值〕 (5% chance for Attacks to Maim on Hit against Bleeding Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 36630, 61104 |
| 2732 | 魔力消耗效率 (Mana Cost Efficiency) | 增加8%魔力消耗效率〔套用數值〕 (8% increased Mana Cost Efficiency) | 主題 魔力、精魂與成本 | 16790, 65393 |
| 29408 | 魔力消耗效率 (Mana Cost Efficiency) | 增加8%魔力消耗效率〔套用數值〕 (8% increased Mana Cost Efficiency) | 主題 魔力、精魂與成本 | 11604, 31888 |
| 31888 | 魔力消耗效率 (Mana Cost Efficiency) | 增加8%魔力消耗效率〔套用數值〕 (8% increased Mana Cost Efficiency) | 主題 魔力、精魂與成本 | 29408, 34300 |
| 65393 | 魔力消耗效率 (Mana Cost Efficiency) | 增加8%魔力消耗效率〔套用數值〕 (8% increased Mana Cost Efficiency) | 主題 魔力、精魂與成本 | 2732, 11672 |
| 17687 | 魔力藥劑充能 (Mana Flask Charges) | 增加15% 魔力藥劑充能獲取〔套用數值〕 (15% increased Mana Flask Charges gained) | 主題 魔力、精魂與成本、藥劑、護符與資源層數 | 2021, 10472 |
| 17706 | 使用的魔力藥劑充能 (Mana Flask Charges Used) | 魔力藥劑充能使用減少4%〔套用數值〕 (4% reduced Flask Charges used from Mana Flasks) | 主題 魔力、精魂與成本、藥劑、護符與資源層數 | 42076, 46972 |
| 23839 | 使用的魔力藥劑充能 (Mana Flask Charges Used) | 魔力藥劑充能使用減少4%〔套用數值〕 (4% reduced Flask Charges used from Mana Flasks) | 主題 魔力、精魂與成本、藥劑、護符與資源層數 | 47418, 51006 |
| 42076 | 使用的魔力藥劑充能 (Mana Flask Charges Used) | 魔力藥劑充能使用減少4%〔套用數值〕 (4% reduced Flask Charges used from Mana Flasks) | 主題 魔力、精魂與成本、藥劑、護符與資源層數 | 4203, 17706 |
| 51006 | 使用的魔力藥劑充能 (Mana Flask Charges Used) | 魔力藥劑充能使用減少4%〔套用數值〕 (4% reduced Flask Charges used from Mana Flasks) | 主題 魔力、精魂與成本、藥劑、護符與資源層數 | 23839, 41877, 53958 |
| 683 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 30% 來自藥劑的魔力恢復 (30% increased Mana Recovery from Flasks)<br>若你近期消耗元素灌注，增加10%法術傷害〔套用數值〕 (10% increased Spell Damage if you have consumed an Elemental Infusion Recently) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 10641, 15740 |
| 1973 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 8607, 28214 |
| 10472 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 17687, 27422, 34015 |
| 17258 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 54425, 56987 |
| 22115 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 29517, 59446, 61263 |
| 24045 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 18882, 46224 |
| 27422 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 2021, 10472 |
| 28214 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 1973, 58295 |
| 49581 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 10641, 15740 |
| 49799 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 16489, 46224 |
| 52704 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 9426, 61716 |
| 53958 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 41877, 51006, 63517 |
| 56987 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 17258, 41437 |
| 59446 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 4544, 22115 |
| 61716 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 28195, 52704 |
| 63517 | 魔力藥劑回復 (Mana Flask Recovery) | 增加 25% 藥劑回復魔力 (25% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 48974, 53958 |
| 6695 | Mana Flask Recovery and Damage from Mana〔繁中待核對〕 | 增加 20% 藥劑回復魔力 (20% increased Mana Recovery from Flasks)<br>2% of Damage is taken from Mana before Life if you've〔繁中待核對〕<br>used a Mana Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件、藥劑、護符與資源層數 | 29875, 38545 |
| 37787 | Mana Flask Recovery and Damage from Mana〔繁中待核對〕 | 增加 20% 藥劑回復魔力 (20% increased Mana Recovery from Flasks)<br>2% of Damage is taken from Mana before Life if you've〔繁中待核對〕<br>used a Mana Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件、藥劑、護符與資源層數 | 10382, 38545 |
| 38545 | Mana Flask Recovery and Damage from Mana〔繁中待核對〕 | 增加 20% 藥劑回復魔力 (20% increased Mana Recovery from Flasks)<br>2% of Damage is taken from Mana before Life if you've〔繁中待核對〕<br>used a Mana Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件、藥劑、護符與資源層數 | 6695, 37787 |
| 7432 | Mana Flask Recovery and Fire Damage〔繁中待核對〕 | 增加 10% 火焰傷害 (10% increased Fire Damage)<br>增加 20% 藥劑回復魔力 (20% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 143, 42818 |
| 28256 | Mana Flask Recovery and Fire Damage〔繁中待核對〕 | 增加 10% 火焰傷害 (10% increased Fire Damage)<br>增加 20% 藥劑回復魔力 (20% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 42818, 62677 |
| 42818 | Mana Flask Recovery and Fire Damage〔繁中待核對〕 | 增加 10% 火焰傷害 (10% increased Fire Damage)<br>增加 20% 藥劑回復魔力 (20% increased Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 7432, 28256 |
| 8045 | 魔力偷取 (Mana Leech) | 增加10%魔力偷取量〔套用數值〕 (10% increased amount of Mana Leeched) | 主題 生命與回復、魔力、精魂與成本 | 51871, 52464, 64927 |
| 18568 | 魔力偷取 (Mana Leech) | 增加12%魔力偷取量〔套用數值〕 (12% increased amount of Mana Leeched) | 主題 生命與回復、魔力、精魂與成本 | 46601, 46887 |
| 46146 | 魔力偷取 (Mana Leech) | 增加10%魔力偷取量〔套用數值〕 (10% increased amount of Mana Leeched) | 主題 生命與回復、魔力、精魂與成本 | 15829, 43691 |
| 46601 | 魔力偷取 (Mana Leech) | 增加12%魔力偷取量〔套用數值〕 (12% increased amount of Mana Leeched) | 主題 生命與回復、魔力、精魂與成本 | 14383, 18568, 43720 |
| 46887 | 魔力偷取 (Mana Leech) | 增加12%魔力偷取量〔套用數值〕 (12% increased amount of Mana Leeched) | 主題 生命與回復、魔力、精魂與成本 | 18568, 43720, 54818 |
| 55227 | 魔力偷取 (Mana Leech) | 增加10%魔力偷取量〔套用數值〕 (10% increased amount of Mana Leeched) | 主題 生命與回復、魔力、精魂與成本 | 15829, 29479 |
| 64927 | 魔力偷取 (Mana Leech) | 增加10%魔力偷取量〔套用數值〕 (10% increased amount of Mana Leeched) | 主題 生命與回復、魔力、精魂與成本 | 8045, 51741, 52464, 54351 |
| 43720 | 魔力偷取和冰冷抗性 (Mana Leech and Cold Resistance) | 加快8%魔力[ManaLeech\|偷取]速度〔套用數值〕 (Leech Mana 8% faster) | 主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷、法術、元素與穿透 | 46601, 46887 |
| 52241 | 擊殺時回復魔力 (Mana on Kill) | 擊殺時恢復 1% 魔力 (Recover 1% of maximum Mana on Kill) | 主題 魔力、精魂與成本 | 94, 58115 |
| 58115 | 擊殺時回復魔力 (Mana on Kill) | 擊殺時恢復 1% 魔力 (Recover 1% of maximum Mana on Kill) | 主題 魔力、精魂與成本 | 11672, 52241 |
| 13500 | 魔力補償 (Mana Recoup) | 3% 的承受傷害補償為魔力〔套用數值〕 (3% of Damage taken Recouped as Mana) | 主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷、暴擊與傷害條件 | 41044, 44733 |
| 41044 | 魔力補償 (Mana Recoup) | 3% 的承受傷害補償為魔力〔套用數值〕 (3% of Damage taken Recouped as Mana) | 主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷、暴擊與傷害條件 | 13500, 47591 |
| 47591 | 魔力補償 (Mana Recoup) | 3% 的承受傷害補償為魔力〔套用數值〕 (3% of Damage taken Recouped as Mana) | 主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷、暴擊與傷害條件 | 9226, 41044 |
| 1459 | 魔力回復 (Mana Regeneration) | 站立時，增加 16% 魔力回復率 (16% increased Mana Regeneration Rate while stationary) | 主題 生命與回復、魔力、精魂與成本 | 35369, 47252 |
| 1468 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 7971, 14324 |
| 2071 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 38420, 38856 |
| 3242 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 51184, 59636 |
| 3918 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 54708, 59695 |
| 4017 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 10079, 12918 |
| 4552 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 17215, 42379, 50817 |
| 4828 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 19044, 31977 |
| 6686 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | Witch：召喚物生命 (Minion Life)／召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life)<br>旗標 isSwitchable<br>主題 生命與回復、魔力、精魂與成本、召喚、同伴、圖騰與變形 | 51184, 55807 |
| 7971 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 1468, 43576 |
| 10079 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 4017, 5314 |
| 10159 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 3567, 31977 |
| 10314 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 16256, 31977 |
| 11938 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | Monk：魔力回復 (Mana Regeneration)／增加 10% 魔力回復率 (10% increased Mana Regeneration Rate)<br>Shadow：魔力回復 (Mana Regeneration)／增加 10% 魔力回復率 (10% increased Mana Regeneration Rate)<br>旗標 isSwitchable<br>主題 生命與回復、魔力、精魂與成本 | 18970, 39964 |
| 12918 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 4017, 26447 |
| 13769 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 2254, 59636 |
| 17282 | 魔力回復 (Mana Regeneration) | 站立時，增加 16% 魔力回復率 (16% increased Mana Regeneration Rate while stationary) | 主題 生命與回復、魔力、精魂與成本 | 11741, 47252 |
| 25026 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 3567, 36379 |
| 25503 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 27068, 45632 |
| 27068 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 25503, 35831 |
| 30834 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 50216, 57967, 63469 |
| 31977 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 4828, 10159, 10314, 29240 |
| 33345 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 10131, 61923 |
| 34248 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 4295, 37327 |
| 35831 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 904, 11248, 27068 |
| 36379 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 25026, 46554 |
| 37327 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 34248, 48618 |
| 38420 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 2071, 37543 |
| 39964 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | Monk：魔力回復 (Mana Regeneration)／增加 10% 魔力回復率 (10% increased Mana Regeneration Rate)<br>Shadow：魔力回復 (Mana Regeneration)／增加 10% 魔力回復率 (10% increased Mana Regeneration Rate)<br>旗標 isSwitchable<br>主題 生命與回復、魔力、精魂與成本 | 11938, 48198 |
| 41437 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 55668, 56987, 57424 |
| 43036 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 2244, 36880, 48552 |
| 43576 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 7971, 8616 |
| 45481 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 34300, 52765 |
| 47252 | 魔力回復 (Mana Regeneration) | 站立時，增加 16% 魔力回復率 (16% increased Mana Regeneration Rate while stationary) | 主題 生命與回復、魔力、精魂與成本 | 1459, 17282 |
| 48618 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 6748, 34840, 37327 |
| 52053 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 14048, 14658, 24120 |
| 52765 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 11604, 45481 |
| 54708 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 3918, 13855 |
| 55807 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | Witch：召喚物生命 (Minion Life)／召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life)<br>旗標 isSwitchable<br>主題 生命與回復、魔力、精魂與成本、召喚、同伴、圖騰與變形 | 6686, 18845 |
| 57424 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 41437, 54425 |
| 59695 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 3918, 28950 |
| 61923 | 魔力回復 (Mana Regeneration) | 增加 10% 魔力回復率 (10% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 16256, 33345 |
| 904 | Mana Regeneration and Arcane Surge Effect〔繁中待核對〕 | 增加 8% 魔力回復率 (8% increased Mana Regeneration Rate)<br>增加你身上秘能波動8% 效果〔套用數值〕 (8% increased effect of Arcane Surge on you) | 主題 生命與回復、魔力、精魂與成本 | 28578, 35831 |
| 28578 | Mana Regeneration and Arcane Surge Effect〔繁中待核對〕 | 增加 8% 魔力回復率 (8% increased Mana Regeneration Rate)<br>增加你身上秘能波動8% 效果〔套用數值〕 (8% increased effect of Arcane Surge on you) | 主題 生命與回復、魔力、精魂與成本 | 904, 27388 |
| 17215 | 魔力回復及攻擊速度 (Mana Regeneration and Attack Speed) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>增加 5% 魔力回復率 (5% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本、移動、攻速與施法速度、攻擊、武器與投射物 | 4552, 17668 |
| 17668 | 魔力回復及攻擊速度 (Mana Regeneration and Attack Speed) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>增加 5% 魔力回復率 (5% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本、移動、攻速與施法速度、攻擊、武器與投射物 | 17215, 29306 |
| 50216 | 魔力回復 (Mana Regeneration and Skill Speed) | 增加2%技能速度〔套用數值〕 (2% increased Skill Speed)<br>增加 5% 魔力回復率 (5% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本、移動、攻速與施法速度 | 17655, 30834, 44951, 63469 |
| 63469 | 魔力回復 (Mana Regeneration and Skill Speed) | 增加2%技能速度〔套用數值〕 (2% increased Skill Speed)<br>增加 5% 魔力回復率 (5% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本、移動、攻速與施法速度 | 28950, 30834, 50216 |
| 14048 | 非貧魔狀態下的魔力回復 (Mana Regeneration while not on Low Mana) | 非處於貧魔狀態時，增加16%魔力回復率〔套用數值〕 (16% increased Mana Regeneration Rate while not on Low Mana) | 主題 生命與回復、魔力、精魂與成本 | 34717, 52053 |
| 34717 | 非貧魔狀態下的魔力回復 (Mana Regeneration while not on Low Mana) | 非處於貧魔狀態時，增加16%魔力回復率〔套用數值〕 (16% increased Mana Regeneration Rate while not on Low Mana) | 主題 生命與回復、魔力、精魂與成本 | 14048, 24120, 32183 |
| 25226 | Mana Regeneration while Stealthed〔繁中待核對〕 | 20% increased Mana Regeneration rate while in Stealth〔繁中待核對〕 | 解鎖資料 nodes={ [1]=20677 }<br>主題 生命與回復、魔力、精魂與成本、陷阱、擲彈、潛行與伏擊 | 12080, 20677, 40171 |
| 40171 | Mana Regeneration while Stealthed〔繁中待核對〕 | 20% increased Mana Regeneration rate while in Stealth〔繁中待核對〕 | 解鎖資料 nodes={ [1]=20677 }<br>主題 生命與回復、魔力、精魂與成本、陷阱、擲彈、潛行與伏擊 | 10451, 25226 |
| 13624 | 印記持續時間 (Mark Duration) | 印記技能增加25% 技能效果持續時間〔套用數值〕 (Mark Skills have 25% increased Skill Effect Duration) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 28258, 45390, 63830 |
| 44841 | 印記持續時間 (Mark Duration) | 印記技能增加25% 技能效果持續時間〔套用數值〕 (Mark Skills have 25% increased Skill Effect Duration) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 28258, 36927, 44756 |
| 21279 | 印記效果 (Mark Effect) | 增加10%你的印記技能效果〔套用數值〕 (10% increased Effect of your Mark Skills) | 主題 詛咒、印記、捷與戰吼 | 23305, 35534 |
| 28258 | 印記效果 (Mark Effect) | 增加10%你的印記技能效果〔套用數值〕 (10% increased Effect of your Mark Skills) | 主題 詛咒、印記、捷與戰吼 | 13624, 36927, 36976, 44841, 45390, 59064 |
| 44280 | 印記效果 (Mark Effect) | 增加10%你的印記技能效果〔套用數值〕 (10% increased Effect of your Mark Skills) | 主題 詛咒、印記、捷與戰吼 | 23305, 35534 |
| 59064 | 印記效果 (Mark Effect) | 增加10%你的印記技能效果〔套用數值〕 (10% increased Effect of your Mark Skills) | 主題 詛咒、印記、捷與戰吼 | 28258, 30657 |
| 23305 | 印記施法速度 (Mark Use Speed) | 增加10%印記技能的施放速度〔套用數值〕 (Mark Skills have 10% increased Use Speed) | 主題 詛咒、印記、捷與戰吼 | 21279, 31647, 44280, 51602 |
| 35534 | 印記施法速度 (Mark Use Speed) | 增加10%印記技能的施放速度〔套用數值〕 (Mark Skills have 10% increased Use Speed) | 主題 詛咒、印記、捷與戰吼 | 2408, 21279, 44280 |
| 36927 | 印記施法速度 (Mark Use Speed) | 增加10%印記技能的施放速度〔套用數值〕 (Mark Skills have 10% increased Use Speed) | 主題 詛咒、印記、捷與戰吼 | 28258, 44756, 44841 |
| 45390 | 印記施法速度 (Mark Use Speed) | 增加10%印記技能的施放速度〔套用數值〕 (Mark Skills have 10% increased Use Speed) | 主題 詛咒、印記、捷與戰吼 | 13624, 28258, 63830 |
| 20445 | Maximum Darkness〔繁中待核對〕 | +3 to Maximum Darkness〔繁中待核對〕 | 解鎖資料 nodes={ [1]=10451 }<br>主題 藥劑、護符與資源層數 | 35965, 49819 |
| 50587 | Maximum Darkness〔繁中待核對〕 | +3 to Maximum Darkness〔繁中待核對〕 | 主題 藥劑、護符與資源層數 | 162, 60184 |
| 18286 | Maximum Impales〔繁中待核對〕 | You can apply +2 Maximum Impales on targets〔繁中待核對〕 | — | 31755, 50359 |
| 50359 | Maximum Impales〔繁中待核對〕 | You can apply +2 Maximum Impales on targets〔繁中待核對〕 | — | 16109, 18286, 57538 |
| 10484 | 最大盛怒 (Maximum Rage) | 增加+2最大怒氣 (+2 to Maximum Rage) | 主題 藥劑、護符與資源層數 | 17092, 42660 |
| 16347 | 最大盛怒 (Maximum Rage) | 增加+2最大怒氣 (+2 to Maximum Rage) | 主題 藥劑、護符與資源層數 | 52373, 52556 |
| 17092 | 最大盛怒 (Maximum Rage) | 增加+2最大怒氣 (+2 to Maximum Rage) | 主題 藥劑、護符與資源層數 | 3723, 10484 |
| 18441 | 最大盛怒 (Maximum Rage) | 增加+3最大怒氣 (+3 to Maximum Rage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 28002, 34181 |
| 34181 | 最大盛怒 (Maximum Rage) | 增加+3最大怒氣 (+3 to Maximum Rage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 18441, 45422 |
| 52373 | 最大盛怒 (Maximum Rage) | 增加+2最大怒氣 (+2 to Maximum Rage) | 主題 藥劑、護符與資源層數 | 16347, 37276, 56342 |
| 52556 | 最大盛怒 (Maximum Rage) | 增加+2最大怒氣 (+2 to Maximum Rage) | 主題 藥劑、護符與資源層數 | 16347, 28304 |
| 37290 | 盛怒損失較晚開始 (Maximum Rage while Shapeshifted) | +3 to maximum Rage while Shapeshifted〔繁中待核對〕 | 主題 召喚、同伴、圖騰與變形、藥劑、護符與資源層數 | 28892, 55925 |
| 55925 | 盛怒損失較晚開始 (Maximum Rage while Shapeshifted) | +3 to maximum Rage while Shapeshifted〔繁中待核對〕 | 主題 召喚、同伴、圖騰與變形、藥劑、護符與資源層數 | 37290, 60068 |
| 9941 | Melee Accuracy〔繁中待核對〕 | 10% increased Accuracy Rating with Melee Weapons〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 28556, 38888, 53996 |
| 14511 | 近戰和暈眩 (Melee and Stun) | 10% increased Stun Buildup〔繁中待核對〕<br>增加 10% 近戰傷害 (10% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 18207, 53719, 54999 |
| 13987 | 近戰攻擊速度 (Melee Attack Speed) | 增加3% 近戰攻擊速度〔套用數值〕 (3% increased Melee Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 7604, 48531 |
| 48531 | 近戰攻擊速度 (Melee Attack Speed) | 增加3% 近戰攻擊速度〔套用數值〕 (3% increased Melee Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 13987, 56761 |
| 3936 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | Warrior：近戰傷害 (Melee Damage)／增加 10% 近戰傷害 (10% increased Melee Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 13397, 46325, 47175 |
| 8560 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 31273, 56761 |
| 8800 | 近戰傷害 (Melee Damage) | 15% increased Melee Damage with Hits on targets within 2 metres〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 28982, 39190 |
| 12430 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | Druid：法術和攻擊傷害 (Spell and Attack Damage)／增加 8% 法術傷害 (8% increased Spell Damage)<br>增加 8% 攻擊傷害 (8% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 17584, 28446 |
| 15427 | 近戰傷害 (Melee Damage) | 增加 12% 近戰傷害 (12% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 32071, 57379 |
| 17138 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 51903, 53308 |
| 19011 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | Warrior：近戰傷害 (Melee Damage)／增加 10% 近戰傷害 (10% increased Melee Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 45363, 64284 |
| 31273 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 8560, 17372 |
| 33556 | 近戰傷害 (Melee Damage) | 增加8% 近戰傷害〔套用數值〕 (8% increased Melee Damage) | Warrior：近戰傷害 (Melee Damage)／增加8% 近戰傷害〔套用數值〕 (8% increased Melee Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 46325, 55473 |
| 35985 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 7604, 17372 |
| 39190 | 近戰傷害 (Melee Damage) | 15% increased Melee Damage with Hits on targets within 2 metres〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 8800, 57379 |
| 43164 | 近戰傷害 (Melee Damage) | 增加8% 近戰傷害〔套用數值〕 (8% increased Melee Damage) | Warrior：近戰傷害 (Melee Damage)／增加8% 近戰傷害〔套用數值〕 (8% increased Melee Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 5710, 55473 |
| 46325 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | Warrior：近戰傷害 (Melee Damage)／增加 10% 近戰傷害 (10% increased Melee Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 3936, 33556, 39581 |
| 51903 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 17138, 39347, 55058 |
| 53308 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 17138, 52298 |
| 53996 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 9941, 17686 |
| 55473 | 近戰傷害 (Melee Damage) | 增加8% 近戰傷害〔套用數值〕 (8% increased Melee Damage) | Warrior：近戰傷害 (Melee Damage)／增加8% 近戰傷害〔套用數值〕 (8% increased Melee Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 33556, 43164 |
| 56761 | 近戰傷害 (Melee Damage) | 增加8% 近戰傷害〔套用數值〕 (8% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 2408, 8560, 48531 |
| 58528 | 近戰傷害 (Melee Damage) | 增加 10% 近戰傷害 (10% increased Melee Damage) | Warrior：近戰傷害 (Melee Damage)／增加 10% 近戰傷害 (10% increased Melee Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 5710, 45363 |
| 64284 | 近戰傷害 (Melee Damage) | 增加8% 近戰傷害〔套用數值〕 (8% increased Melee Damage) | Warrior：近戰傷害 (Melee Damage)／增加8% 近戰傷害〔套用數值〕 (8% increased Melee Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 19011, 20645, 27373 |
| 17686 | 近戰傷害 (Melee Damage ) | 增加 10% 近戰傷害 (10% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 43575, 53996, 58109 |
| 43575 | 近戰傷害 (Melee Damage ) | 增加 10% 近戰傷害 (10% increased Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 17686, 41512 |
| 55058 | 對禁錮敵人的近戰傷害 (Melee Damage against Immobilised) | 增加20%對禁錮敵人的近戰傷害〔套用數值〕 (20% increased Melee Damage against Immobilised Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3980, 51903, 63790 |
| 63790 | 對禁錮敵人的近戰傷害 (Melee Damage against Immobilised) | 增加20%對禁錮敵人的近戰傷害〔套用數值〕 (20% increased Melee Damage against Immobilised Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 48014, 55058 |
| 9572 | 投射物擊中時為近戰傷害 (Melee Damage if Projectile Hit) | 如果你在過去 8 秒內以投射物攻擊擊中，增加15%近戰傷害〔套用數值〕 (15% increased Melee Damage if you've dealt a Projectile Attack Hit in the past eight seconds) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 12822, 45650 |
| 45650 | 投射物擊中時為近戰傷害 (Melee Damage if Projectile Hit) | 如果你在過去 8 秒內以投射物攻擊擊中，增加15%近戰傷害〔套用數值〕 (15% increased Melee Damage if you've dealt a Projectile Attack Hit in the past eight seconds) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 9572, 30047, 36997 |
| 36596 | 近戰暈眩累積 (Melee Stun Buildup) | 增加15%近戰傷害的暈眩累積〔套用數值〕 (15% increased Stun Buildup with Melee Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 45013, 61487, 64345 |
| 45343 | 召喚物範圍 (Minion Area) | 召喚生物的範圍效果擴大 8% (Minions have 8% increased Area of Effect) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 50483, 57021 |
| 50483 | 召喚物範圍 (Minion Area) | 召喚生物的範圍效果擴大 8% (Minions have 8% increased Area of Effect) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 45343, 61842 |
| 57021 | 召喚物範圍 (Minion Area) | 召喚生物的範圍效果擴大 8% (Minions have 8% increased Area of Effect) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 8957, 45343 |
| 1928 | 召喚物攻擊和施法速度 (Minion Attack and Cast Speed) | 召喚物增加5% 攻擊和施放速度〔套用數值〕 (Minions have 5% increased Attack and Cast Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 56284 |
| 56284 | 召喚物攻擊和施法速度 (Minion Attack and Cast Speed) | 召喚物增加5% 攻擊和施放速度〔套用數值〕 (Minions have 5% increased Attack and Cast Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 1928, 8737 |
| 3332 | 召喚物冰冷抗性 (Minion Cold Resistance) | Minions have +20% to Cold Resistance〔繁中待核對〕<br>Minions have +3% to Maximum Cold Resistances〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 47284 |
| 47284 | 召喚物冰冷抗性 (Minion Cold Resistance) | Minions have +20% to Cold Resistance〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 2606, 3332 |
| 61768 | 召喚物冰冷抗性 (Minion Cold Resistance) | Minions have +20% to Cold Resistance〔繁中待核對〕<br>Minions have +3% to Maximum Cold Resistances〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 4271 |
| 15809 | 召喚物暴擊傷害 (Minion Critical Damage) | 召喚物增加 15% 暴擊傷害加成 (Minions have 15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 26945, 31175, 54036 |
| 18160 | 召喚物暴擊傷害 (Minion Critical Damage) | 召喚物增加 15% 暴擊傷害加成 (Minions have 15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 22783, 26945 |
| 26945 | 召喚物暴擊傷害 (Minion Critical Damage) | 召喚物增加 15% 暴擊傷害加成 (Minions have 15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 15809, 18160 |
| 34199 | 召喚物暴擊傷害 (Minion Critical Damage) | 召喚物增加 15% 暴擊傷害加成 (Minions have 15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 50720 |
| 43557 | 召喚物暴擊傷害 (Minion Critical Damage) | 召喚物增加 15% 暴擊傷害加成 (Minions have 15% increased Critical Damage Bonus) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 50720 |
| 95 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 1433, 8737 |
| 1447 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 14945, 22393 |
| 3443 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 14548, 55180, 63545 |
| 8737 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 95, 6077, 25927, 41511, 56284 |
| 8983 | 召喚物傷害 (Minion Damage) | 增加 12% 召喚物所造成的傷害 (Minions deal 12% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 22331, 33612, 37594 |
| 9065 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 752, 23382 |
| 17501 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 22783, 54036 |
| 22221 | 召喚物傷害 (Minion Damage) | 增加 15% 召喚物所造成的傷害 (Minions deal 15% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 57079, 64139 |
| 22393 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 1447, 28458 |
| 22783 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 15885, 17501, 18160 |
| 28458 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 22393, 38972 |
| 29985 | 召喚物傷害 (Minion Damage) | 增加 15% 召喚物所造成的傷害 (Minions deal 15% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 17229, 61113 |
| 33612 | 召喚物傷害 (Minion Damage) | 增加 12% 召喚物所造成的傷害 (Minions deal 12% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 8983, 40200 |
| 36025 | 召喚物傷害 (Minion Damage) | 增加 12% 召喚物所造成的傷害 (Minions deal 12% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 829, 32474, 44309 |
| 37594 | 召喚物傷害 (Minion Damage) | 增加 12% 召喚物所造成的傷害 (Minions deal 12% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 8983, 50104 |
| 40200 | 召喚物傷害 (Minion Damage) | 增加 12% 召喚物所造成的傷害 (Minions deal 12% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 22331, 33612, 61842 |
| 43385 | 召喚物傷害 (Minion Damage) | 增加 15% 召喚物所造成的傷害 (Minions deal 15% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 7553, 64139 |
| 44951 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | Druid：護甲和能量護盾 (Armour and Energy Shield)／增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 5777, 50216 |
| 47155 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 17394, 35896, 63545 |
| 50720 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 11376, 30523, 34199, 43557, 59362 |
| 54036 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 15809, 17501, 30720 |
| 58651 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | Druid：護甲和能量護盾 (Armour and Energy Shield)／增加12%[Armour\|護甲值] (12% increased Armour)<br>增加 12% 最大能量護盾 (12% increased maximum Energy Shield)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 5777, 49357, 50558 |
| 61113 | 召喚物傷害 (Minion Damage) | 增加 15% 召喚物所造成的傷害 (Minions deal 15% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 29985, 53910 |
| 61842 | 召喚物傷害 (Minion Damage) | 增加 12% 召喚物所造成的傷害 (Minions deal 12% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 14712, 33240, 40200, 50483 |
| 63545 | 召喚物傷害 (Minion Damage) | 增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 3443, 34520, 47155 |
| 64653 | 召喚物傷害 (Minion Damage) | 增加 16% 召喚物所造成的傷害 (Minions deal 16% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 47420 |
| 43979 | 召喚物傷害和指令技能冷卻時間 (Minion Damage and Command Skill Cooldown) | 召喚物增加 6% 傷害 (Minions deal 6% increased Damage)<br>召喚物增加8%號令技能 冷卻時間恢復率〔套用數值〕 (Minions have 8% increased Cooldown Recovery Rate for Command Skills) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 26926, 50837 |
| 4345 | 召喚物傷害和指令速度 (Minion Damage and Command Speed) | 召喚物增加 6% 傷害 (Minions deal 6% increased Damage)<br>召喚物增加8%號令技能 冷卻時間恢復率〔套用數值〕 (Minions have 8% increased Cooldown Recovery Rate for Command Skills) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 14598, 45885 |
| 14598 | 召喚物傷害和指令速度 (Minion Damage and Command Speed) | 召喚物增加 6% 傷害 (Minions deal 6% increased Damage)<br>召喚物增加8%號令技能 冷卻時間恢復率〔套用數值〕 (Minions have 8% increased Cooldown Recovery Rate for Command Skills) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 4345, 50837 |
| 50837 | 召喚物傷害和指令速度 (Minion Damage and Command Speed) | 召喚物增加 6% 傷害 (Minions deal 6% increased Damage)<br>召喚物增加8%號令技能 冷卻時間恢復率〔套用數值〕 (Minions have 8% increased Cooldown Recovery Rate for Command Skills) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 14598, 43979 |
| 752 | 召喚物傷害及持續時間 (Minion Damage and Duration) | 召喚物增加 6% 傷害 (Minions deal 6% increased Damage)<br>增加 6% 召喚物持續時間 (6% increased Minion Duration) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 9065, 47420, 53444 |
| 11048 | 召喚物傷害及持續時間 (Minion Damage and Duration) | 召喚物增加 8% 傷害 (Minions deal 8% increased Damage)<br>增加 8% 召喚物持續時間 (8% increased Minion Duration) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 47420 |
| 229 | 召喚物傷害及生命 (Minion Damage and Life) | 召喚物增加6% 最大生命〔套用數值〕 (Minions have 6% increased maximum Life)<br>召喚物增加 6% 傷害 (Minions deal 6% increased Damage) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 29123, 39461, 46365 |
| 19006 | 召喚物傷害及生命 (Minion Damage and Life) | 召喚物增加6% 最大生命〔套用數值〕 (Minions have 6% increased maximum Life)<br>召喚物增加 6% 傷害 (Minions deal 6% increased Damage) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 39461, 54453 |
| 39461 | 召喚物傷害及生命 (Minion Damage and Life) | 召喚物增加6% 最大生命〔套用數值〕 (Minions have 6% increased maximum Life)<br>召喚物增加 6% 傷害 (Minions deal 6% increased Damage) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 229, 19006 |
| 54453 | 召喚物傷害及生命 (Minion Damage and Life) | 召喚物增加6% 最大生命〔套用數值〕 (Minions have 6% increased maximum Life)<br>召喚物增加 6% 傷害 (Minions deal 6% increased Damage) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 19006, 61042 |
| 829 | 召喚物持續時間 (Minion Duration) | 增加 25% 召喚物持續時間 (25% increased Minion Duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 19966, 36025 |
| 19966 | 召喚物持續時間 (Minion Duration) | 增加 25% 召喚物持續時間 (25% increased Minion Duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 829, 57079 |
| 52676 | 召喚物持續時間 (Minion Duration) | 增加 16% 召喚物持續時間 (16% increased Minion Duration) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 47420 |
| 53444 | 召喚物持續時間 (Minion Duration) | 增加 12% 召喚物持續時間 (12% increased Minion Duration) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 752, 59093 |
| 15194 | 召喚物火焰抗性 (Minion Fire Resistance) | Minions have +20% to Fire Resistance〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 2606, 25303 |
| 25303 | 召喚物火焰抗性 (Minion Fire Resistance) | Minions have +3% to Maximum Fire Resistances〔繁中待核對〕<br>Minions have +20% to Fire Resistance〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 15194 |
| 33225 | 召喚物火焰抗性 (Minion Fire Resistance) | Minions have +3% to Maximum Fire Resistances〔繁中待核對〕<br>Minions have +20% to Fire Resistance〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 4271 |
| 1218 | 召喚物生命 (Minion Life) | 召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 14945, 40894 |
| 2606 | 召喚物生命 (Minion Life) | 召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 3414, 15194, 20388, 21606, 43366, 47284 |
| 3363 | 召喚物生命 (Minion Life) | 召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 38433, 44872 |
| 3866 | 召喚物生命 (Minion Life) | 召喚物增加 12% 最大生命 (Minions have 12% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 14712, 32258 |
| 14712 | 召喚物生命 (Minion Life) | 召喚物增加 12% 最大生命 (Minions have 12% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 3866, 61842 |
| 17378 | 召喚物生命 (Minion Life) | 召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 40894, 61026 |
| 21606 | 召喚物生命 (Minion Life) | 召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 2606, 29148 |
| 28573 | 召喚物生命 (Minion Life) | 召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 44255, 59541 |
| 30554 | 召喚物生命 (Minion Life) | 召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 10055, 18245, 29611 |
| 32258 | 召喚物生命 (Minion Life) | 召喚物增加 12% 最大生命 (Minions have 12% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 3866, 19644 |
| 38433 | 召喚物生命 (Minion Life) | 召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 3363, 55375 |
| 40511 | 召喚物生命 (Minion Life) | 召喚物增加 12% 最大生命 (Minions have 12% increased maximum Life) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、召喚、同伴、圖騰與變形 | 55375, 58368 |
| 40894 | 召喚物生命 (Minion Life) | 召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 1218, 17378, 46628 |
| 44255 | 召喚物生命 (Minion Life) | 召喚物增加 10% 最大生命 (Minions have 10% increased maximum Life) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 15358, 28573 |
| 58368 | 召喚物生命 (Minion Life) | 召喚物增加 12% 最大生命 (Minions have 12% increased maximum Life) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、召喚、同伴、圖騰與變形 | 40511, 53910 |
| 10055 | 召喚物生命和混沌抗性 (Minion Life and Chaos Resistance) | 召喚物增加 8% 最大生命 (Minions have 8% increased maximum Life)<br>Minions have +7% to Chaos Resistance〔繁中待核對〕 | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 30554, 41497 |
| 41497 | 召喚物生命和混沌抗性 (Minion Life and Chaos Resistance) | 召喚物增加 8% 最大生命 (Minions have 8% increased maximum Life)<br>Minions have +7% to Chaos Resistance〔繁中待核對〕 | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 10055, 21164 |
| 54632 | 召喚物生命和混沌抗性 (Minion Life and Chaos Resistance) | 召喚物增加 8% 最大生命 (Minions have 8% increased maximum Life)<br>Minions have +7% to Chaos Resistance〔繁中待核對〕 | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 36507, 56956 |
| 56956 | 召喚物生命和混沌抗性 (Minion Life and Chaos Resistance) | 召喚物增加 8% 最大生命 (Minions have 8% increased maximum Life)<br>Minions have +7% to Chaos Resistance〔繁中待核對〕 | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 15885, 54632 |
| 15358 | 召喚物生命和召喚物復甦速度 (Minion Life and Minion Revive Speed) | 召喚物增加 8% 最大生命 (Minions have 8% increased maximum Life)<br>召喚物的復甦速度加快8%〔套用數值〕 (Minions Revive 8% faster) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 10320, 40783, 44255 |
| 18245 | 召喚物生命和物理傷害減免 (Minion Life and Physical Damage Reduction) | 召喚物增加 8% 最大生命 (Minions have 8% increased maximum Life)<br>召喚物有 8% 額外物理傷害減免 (Minions have 8% additional Physical Damage Reduction) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 21164, 30554 |
| 3414 | 召喚物閃電抗性 (Minion Lightning Resistance) | 召喚物具有 +20% 閃電抗性 (Minions have +20% to Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 2606, 14575 |
| 14575 | 召喚物閃電抗性 (Minion Lightning Resistance) | 召喚物具有 +20% 閃電抗性 (Minions have +20% to Lightning Resistance)<br>Minions have +3% to Maximum Lightning Resistances〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 3414 |
| 63926 | 召喚物閃電抗性 (Minion Lightning Resistance) | 召喚物具有 +20% 閃電抗性 (Minions have +20% to Lightning Resistance)<br>Minions have +3% to Maximum Lightning Resistances〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 4271 |
| 4407 | 召喚物物理傷害減免 (Minion Physical Damage Reduction) | 召喚物有12% 額外物理傷害減免〔套用數值〕 (Minions have 12% additional Physical Damage Reduction)<br>增加25%召喚物的閃避值〔套用數值〕 (Minions have 25% increased Evasion Rating) | 主題 防禦、抗性與承傷、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 43366 |
| 43366 | 召喚物物理傷害減免 (Minion Physical Damage Reduction) | 召喚物有12% 額外物理傷害減免〔套用數值〕 (Minions have 12% additional Physical Damage Reduction) | 主題 防禦、抗性與承傷、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 2606, 4407 |
| 4271 | 召喚物抗性 (Minion Resistances) | 召喚物有 +8% 全部元素抗性 (Minions have +8% to all Elemental Resistances) | 主題 法術、元素與穿透、召喚、同伴、圖騰與變形 | 33225, 48611, 61768, 62887, 63926 |
| 22331 | 召喚物抗性 (Minion Resistances) | 召喚物有 +8% 全部元素抗性 (Minions have +8% to all Elemental Resistances) | 主題 法術、元素與穿透、召喚、同伴、圖騰與變形 | 8983, 40200 |
| 48611 | 召喚物抗性 (Minion Resistances) | 召喚物有 +8% 全部元素抗性 (Minions have +8% to all Elemental Resistances) | 主題 法術、元素與穿透、召喚、同伴、圖騰與變形 | 4271, 46554 |
| 8357 | 召喚物復活速度 (Minion Revive Speed) | 召喚物的復甦速度加快10%〔套用數值〕 (Minions Revive 10% faster) | 主題 召喚、同伴、圖騰與變形 | 10742, 38972 |
| 10320 | 召喚物復活速度 (Minion Revive Speed) | 召喚物的復甦速度加快10%〔套用數值〕 (Minions Revive 10% faster) | 主題 召喚、同伴、圖騰與變形 | 14548, 15358, 41905 |
| 10742 | 召喚物復活速度 (Minion Revive Speed) | 召喚物的復甦速度加快10%〔套用數值〕 (Minions Revive 10% faster) | 主題 召喚、同伴、圖騰與變形 | 8357, 41991, 44733 |
| 14548 | 召喚物復活速度 (Minion Revive Speed) | 召喚物的復甦速度加快10%〔套用數值〕 (Minions Revive 10% faster) | 主題 召喚、同伴、圖騰與變形 | 3443, 10320, 34520, 59541 |
| 41991 | 召喚物復活速度 (Minion Revive Speed) | 召喚物的復甦速度加快10%〔套用數值〕 (Minions Revive 10% faster) | 主題 召喚、同伴、圖騰與變形 | 10742, 61026 |
| 17394 | 召喚物暈眩累積 (Minion Stun Buildup) | 增加15%召喚物造成的暈眩累積〔套用數值〕 (Minions cause 15% increased Stun Buildup) | 主題 中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 45530, 47155, 49088 |
| 45530 | 召喚物暈眩累積 (Minion Stun Buildup) | 增加15%召喚物造成的暈眩累積〔套用數值〕 (Minions cause 15% increased Stun Buildup) | 主題 中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 17394, 55180 |
| 16620 | 舉盾時移動懲罰 (Movement Penalty with Raised Shield) | 10% reduced Movement Speed Penalty while Blocking〔繁中待核對〕 | 主題 移動、攻速與施法速度 | 21161, 58088 |
| 21161 | 舉盾時移動懲罰 (Movement Penalty with Raised Shield) | 10% reduced Movement Speed Penalty while Blocking〔繁中待核對〕 | 主題 移動、攻速與施法速度 | 10500, 16620 |
| 9745 | 移動速度 (Movement Speed) | 增加 2% 移動速度 (2% increased Movement Speed) | 主題 移動、攻速與施法速度 | 29285, 58513 |
| 11464 | 移動速度 (Movement Speed) | 增加 3% 移動速度 (3% increased Movement Speed) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度 | 27405, 38707 |
| 29285 | 移動速度 (Movement Speed) | 增加 2% 移動速度 (2% increased Movement Speed) | 主題 移動、攻速與施法速度 | 9745, 16602, 38463 |
| 30781 | 移動速度 (Movement Speed) | 增加 3% 移動速度 (3% increased Movement Speed) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度 | 27405, 63772 |
| 40341 | 移動速度 (Movement Speed) | 近期內你若有擊敗敵人，則移動速度增加3%〔套用數值〕 (3% increased Movement Speed if you've Killed Recently) | 主題 移動、攻速與施法速度、暴擊與傷害條件 | 17340, 56978 |
| 59653 | 移動速度 (Movement Speed) | 增加 2% 移動速度 (2% increased Movement Speed) | 主題 移動、攻速與施法速度 | 35987, 61106 |
| 61106 | 移動速度 (Movement Speed) | 增加 2% 移動速度 (2% increased Movement Speed) | 主題 移動、攻速與施法速度 | 49691, 59653 |
| 62051 | 移動速度 (Movement Speed) | 近期內你若有擊敗敵人，則移動速度增加3%〔套用數值〕 (3% increased Movement Speed if you've Killed Recently) | 主題 移動、攻速與施法速度、暴擊與傷害條件 | 17340, 21755 |
| 32564 | 移動速度和你身上的緩速效果 (Movement Speed and Slow Effect on You) | 增加 1% 移動速度 (1% increased Movement Speed)<br>減少4%你身上的減益效果緩速程度〔套用數值〕 (4% reduced Slowing Potency of Debuffs on You) | 主題 移動、攻速與施法速度 | 2864, 37519 |
| 37519 | 移動速度和你身上的緩速效果 (Movement Speed and Slow Effect on You) | 增加 1% 移動速度 (1% increased Movement Speed)<br>減少4%你身上的減益效果緩速程度〔套用數值〕 (4% reduced Slowing Potency of Debuffs on You) | 主題 移動、攻速與施法速度 | 32564, 55131 |
| 12080 | Movement Speed while Stealthed〔繁中待核對〕 | 3% increased Movement Speed while in Stealth〔繁中待核對〕 | 解鎖資料 nodes={ [1]=20677 }<br>主題 移動、攻速與施法速度、陷阱、擲彈、潛行與伏擊 | 10451, 25226 |
| 20236 | Movement Speed while Stealthed〔繁中待核對〕 | 3% increased Movement Speed while in Stealth〔繁中待核對〕 | 主題 移動、攻速與施法速度、陷阱、擲彈、潛行與伏擊 | 4346, 13724 |
| 16861 | Non-Damaging Ailment Effect with Critical Hits〔繁中待核對〕 | 增加15%你以暴擊施加之非傷害型異常狀態的幅度〔套用數值〕 (15% increased Magnitude of Non-Damaging Ailments you inflict with Critical Hits) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 26969, 27303 |
| 23259 | Non-Damaging Ailment Effect with Critical Hits〔繁中待核對〕 | 增加15%你以暴擊施加之非傷害型異常狀態的幅度〔套用數值〕 (15% increased Magnitude of Non-Damaging Ailments you inflict with Critical Hits) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 22864, 34074, 57227 |
| 26969 | Non-Damaging Ailment Effect with Critical Hits〔繁中待核對〕 | 增加15%你以暴擊施加之非傷害型異常狀態的幅度〔套用數值〕 (15% increased Magnitude of Non-Damaging Ailments you inflict with Critical Hits) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 16861, 21017 |
| 34074 | Non-Damaging Ailment Effect with Critical Hits〔繁中待核對〕 | 增加15%你以暴擊施加之非傷害型異常狀態的幅度〔套用數值〕 (15% increased Magnitude of Non-Damaging Ailments you inflict with Critical Hits) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 23259, 33946 |
| 419 | 非傷害型異常狀態幅度 (Non-Damaging Ailment Magnitude) | 你所施加之非傷害型異常狀態的幅度增加10%〔套用數值〕 (10% increased Magnitude of Non-Damaging Ailments you inflict) | 主題 中毒、流血與其他異常 | 37164, 63400 |
| 37164 | 非傷害型異常狀態幅度 (Non-Damaging Ailment Magnitude) | 你所施加之非傷害型異常狀態的幅度增加10%〔套用數值〕 (10% increased Magnitude of Non-Damaging Ailments you inflict) | 主題 中毒、流血與其他異常 | 419, 2446 |
| 43713 | 奉獻區域 (Offering Area) | 獻祭技能增加 20% 效果範圍 (Offering Skills have 20% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 3051, 27009, 35602, 45570 |
| 45570 | 奉獻區域 (Offering Area) | 獻祭技能增加 20% 效果範圍 (Offering Skills have 20% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 29009, 43713 |
| 13634 | 奉獻持續時間 (Offering Duration) | 奉獻技能增加30% 持續時間〔套用數值〕 (Offering Skills have 30% increased Duration) | 主題 冷卻、範圍、持續時間與觸發 | 34030 |
| 42614 | 奉獻持續時間 (Offering Duration) | 奉獻技能減少30% 持續時間〔套用數值〕 (Offering Skills have 30% reduced Duration) | 主題 冷卻、範圍、持續時間與觸發 | 34030 |
| 59651 | 奉獻持續時間 (Offering Duration) | 奉獻技能增加 20% 持續時間 (Offering Skills have 20% increased Duration) | 主題 冷卻、範圍、持續時間與觸發 | 25557, 41654, 47821 |
| 47821 | 奉獻效果 (Offering Effect) | 增加15% 奉獻效果〔套用數值〕 (Offering Skills have 15% increased Buff effect) | — | 41033, 59651 |
| 55872 | 奉獻效果 (Offering Effect) | 增加15% 奉獻效果〔套用數值〕 (Offering Skills have 15% increased Buff effect) | — | 41033 |
| 3051 | 奉獻生命 (Offering Life) | 獻祭增加 30% 最大生命 (Offerings have 30% increased Maximum Life) | 主題 生命與回復 | 43713 |
| 25594 | 奉獻生命 (Offering Life) | 獻祭增加 15% 最大生命 (Offerings have 15% increased Maximum Life) | 主題 生命與回復 | 3025, 34030, 38732 |
| 34030 | 奉獻生命 (Offering Life) | 獻祭增加 15% 最大生命 (Offerings have 15% increased Maximum Life) | 主題 生命與回復 | 13634, 25594, 42614, 47441 |
| 35602 | 奉獻生命 (Offering Life) | 獻祭減少 30% 最大生命 (Offerings have 30% reduced Maximum Life) | 主題 生命與回復 | 43713 |
| 41654 | 奉獻生命 (Offering Life) | 獻祭增加 15% 最大生命 (Offerings have 15% increased Maximum Life) | 主題 生命與回復 | 41033, 59651 |
| 13356 | 單手武器命中 (One Handed Accuracy) | 單手近戰武器增加15% 命中值〔套用數值〕 (15% increased Accuracy Rating with One Handed Melee Weapons) | 主題 攻擊、武器與投射物 | 12751 |
| 26490 | 單手武器命中 (One Handed Accuracy) | 單手近戰武器增加15% 命中值〔套用數值〕 (15% increased Accuracy Rating with One Handed Melee Weapons) | 主題 攻擊、武器與投射物 | 12751 |
| 60173 | 單手武器命中 (One Handed Accuracy) | 單手近戰武器增加12% 命中值〔套用數值〕 (12% increased Accuracy Rating with One Handed Melee Weapons) | 主題 攻擊、武器與投射物 | 4238, 62986 |
| 62986 | 單手武器命中 (One Handed Accuracy) | 單手近戰武器增加12% 命中值〔套用數值〕 (12% increased Accuracy Rating with One Handed Melee Weapons) | 主題 攻擊、武器與投射物 | 17316, 60173 |
| 5108 | 單手異常狀態機率 (One Handed Ailment Chance) | 以單手武器施展的攻擊增加15% 造成異常狀態的機率〔套用數值〕 (Attacks with One-Handed Weapons have 15% increased Chance to inflict Ailments) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 9217 |
| 47733 | 單手異常狀態機率 (One Handed Ailment Chance) | 以單手武器施展的攻擊增加15% 造成異常狀態的機率〔套用數值〕 (Attacks with One-Handed Weapons have 15% increased Chance to inflict Ailments) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 9217 |
| 46688 | 單手武器攻擊速度 (One Handed Attack Speed) | 單手近戰武器增加3% 攻擊速度〔套用數值〕 (3% increased Attack Speed with One Handed Melee Weapons) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 4238, 64492 |
| 64492 | 單手武器攻擊速度 (One Handed Attack Speed) | 單手近戰武器增加3% 攻擊速度〔套用數值〕 (3% increased Attack Speed with One Handed Melee Weapons) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 43263, 46688 |
| 9217 | 單手武器傷害 (One Handed Damage) | 持單手武器時增加 10% 傷害 (10% increased Damage with One Handed Weapons) | 主題 暴擊與傷害條件 | 5108, 16538, 47733, 61281 |
| 12751 | 單手武器傷害 (One Handed Damage) | 增加10%單手近戰武器傷害〔套用數值〕 (10% increased Damage with One Handed Melee Weapons) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 13356, 18489, 26490, 27435 |
| 13474 | 單手武器傷害 (One Handed Damage) | 持單手武器時增加 10% 傷害 (10% increased Damage with One Handed Weapons) | 主題 暴擊與傷害條件 | 16084, 16725 |
| 16084 | 單手武器傷害 (One Handed Damage) | 持單手武器時增加 10% 傷害 (10% increased Damage with One Handed Weapons) | 主題 暴擊與傷害條件 | 13474, 57552 |
| 16538 | 單手武器傷害 (One Handed Damage) | 持單手武器時增加 10% 傷害 (10% increased Damage with One Handed Weapons) | 主題 暴擊與傷害條件 | 9217, 44330 |
| 17316 | 單手武器傷害 (One Handed Damage) | 持單手武器時增加 10% 傷害 (10% increased Damage with One Handed Weapons) | 主題 暴擊與傷害條件 | 34201, 40244, 62986 |
| 18489 | 單手武器傷害 (One Handed Damage) | 增加10%單手近戰武器傷害〔套用數值〕 (10% increased Damage with One Handed Melee Weapons) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 12751, 37258 |
| 27435 | 單手武器傷害 (One Handed Damage) | 增加10%單手近戰武器傷害〔套用數值〕 (10% increased Damage with One Handed Melee Weapons) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 6229, 12751 |
| 40244 | 單手武器傷害 (One Handed Damage) | 持單手武器時增加 10% 傷害 (10% increased Damage with One Handed Weapons) | 主題 暴擊與傷害條件 | 17316, 43263 |
| 43263 | 單手武器傷害 (One Handed Damage) | 持單手武器時增加 10% 傷害 (10% increased Damage with One Handed Weapons) | 主題 暴擊與傷害條件 | 40244, 64492 |
| 57552 | 單手武器傷害 (One Handed Damage) | 持單手武器時增加 10% 傷害 (10% increased Damage with One Handed Weapons) | 主題 暴擊與傷害條件 | 16084, 24871, 46696 |
| 61281 | 單手武器傷害 (One Handed Damage) | 持單手武器時增加 10% 傷害 (10% increased Damage with One Handed Weapons) | 主題 暴擊與傷害條件 | 9217, 21755 |
| 28371 | Opening Strike Damage〔繁中待核對〕 | Opening Blows deal 24% increased Damage〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 32183, 52630, 60560 |
| 60560 | Opening Strike Damage〔繁中待核對〕 | Opening Blows deal 24% increased Damage〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 28371, 29527 |
| 29246 | 受招架持續時間 (Parried Debuff Magnitude) | 增加10%受招架減益效果的幅度〔套用數值〕 (10% increased Parried Debuff Magnitude) | — | 22927, 35043 |
| 35043 | 受招架持續時間 (Parried Debuff Magnitude) | 增加10%受招架減益效果的幅度〔套用數值〕 (10% increased Parried Debuff Magnitude) | — | 20414, 29246 |
| 22927 | 護盾閃避值 (Parried Debuff Magnitude and Duration) | 增加6%受招架減益效果的幅度〔套用數值〕 (6% increased Parried Debuff Magnitude)<br>增加8%受招架減益效果持續時間〔套用數值〕 (8% increased Parried Debuff Duration) | 主題 冷卻、範圍、持續時間與觸發 | 20582, 29246, 34015 |
| 20582 | 格擋 (Parried Duration) | 增加15%受招架減益效果持續時間〔套用數值〕 (15% increased Parried Debuff Duration) | 主題 冷卻、範圍、持續時間與觸發 | 22927, 55329 |
| 55329 | 格擋 (Parried Duration) | 增加15%受招架減益效果持續時間〔套用數值〕 (15% increased Parried Debuff Duration) | 主題 冷卻、範圍、持續時間與觸發 | 20582, 42036 |
| 5077 | 格擋及承受自被格擋攻擊的傷害 (Parry Area) | 增加15%招架 擊中 的範圍效果〔套用數值〕 (15% increased Parry Hit Area of Effect) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 9441, 33400 |
| 9441 | 格擋及承受自被格擋攻擊的傷害 (Parry Area) | 增加15%招架 擊中 的範圍效果〔套用數值〕 (15% increased Parry Hit Area of Effect) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 5077, 41770 |
| 12116 | 格擋及承受自被格擋攻擊的傷害 (Parry Area) | 增加20%招架 擊中 的範圍效果〔套用數值〕 (20% increased Parry Hit Area of Effect) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 42036, 52410 |
| 41770 | 招架範圍和減益幅度 (Parry Area and Debuff Magnitude) | 增加6%受招架減益效果的幅度〔套用數值〕 (6% increased Parried Debuff Magnitude)<br>增加8%招架 擊中 的範圍效果〔套用數值〕 (8% increased Parry Hit Area of Effect) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 9441, 16484, 33080 |
| 17146 | 招架傷害 (Parry Damage) | 增加20% 招架傷害〔套用數值〕 (20% increased Parry Damage) | 主題 暴擊與傷害條件 | 3843, 57518, 65265 |
| 49545 | 招架傷害 (Parry Damage) | 增加20% 招架傷害〔套用數值〕 (20% increased Parry Damage) | 主題 暴擊與傷害條件 | 18831, 64851 |
| 57518 | 招架傷害 (Parry Damage) | 增加20% 招架傷害〔套用數值〕 (20% increased Parry Damage) | 主題 暴擊與傷害條件 | 17146, 31366, 42118 |
| 29558 | Parry Debuff Duration〔繁中待核對〕 | 增加10%受招架減益效果持續時間〔套用數值〕 (10% increased Parried Debuff Duration) | 主題 冷卻、範圍、持續時間與觸發 | 20827, 63526 |
| 31869 | Parry Debuff Duration〔繁中待核對〕 | 增加10%受招架減益效果持續時間〔套用數值〕 (10% increased Parried Debuff Duration) | 主題 冷卻、範圍、持續時間與觸發 | 20827, 48635 |
| 33080 | 招架減益幅度 (Parry Debuff Magnitude) | 增加10%受招架減益效果的幅度〔套用數值〕 (10% increased Parried Debuff Magnitude) | — | 41770, 43254 |
| 43254 | 招架減益幅度 (Parry Debuff Magnitude) | 增加10%受招架減益效果的幅度〔套用數值〕 (10% increased Parried Debuff Magnitude) | — | 33080, 33400 |
| 3843 | 招架暈眩累積 (Parry Stun Buildup) | 增加25%招架的暈眩累積〔套用數值〕 (Parry has 25% increased Stun Buildup) | 主題 中毒、流血與其他異常 | 17146, 31366, 65265 |
| 31366 | 招架暈眩累積 (Parry Stun Buildup) | 增加20%招架的暈眩累積〔套用數值〕 (Parry has 20% increased Stun Buildup) | 主題 中毒、流血與其他異常 | 3843, 57518, 65265 |
| 18353 | 物理和閃電傷害 (Physical and Lightning Damage) | 增加 12% 閃電傷害 (12% increased Lightning Damage)<br>增加 12% 物理傷害 (12% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 1200, 3544, 20496 |
| 45086 | 物理轉化為額外混沌傷害 (Physical as Extra Chaos Damage) | 獲得3% 物理傷害的混沌傷害〔套用數值〕 (Gain 3% of Physical Damage as extra Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 34520, 58002 |
| 55575 | 物理轉化為額外混沌傷害 (Physical as Extra Chaos Damage) | 獲得3% 物理傷害的混沌傷害〔套用數值〕 (Gain 3% of Physical Damage as extra Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 34520, 58002 |
| 37644 | 物理攻擊傷害 (Physical Attack Damage) | 增加 12% 物理攻擊傷害 (12% increased Attack Physical Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 37389, 46874 |
| 46874 | 物理攻擊傷害 (Physical Attack Damage) | 增加 12% 物理攻擊傷害 (12% increased Attack Physical Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 7449, 37644, 53696 |
| 976 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 34291, 55958 |
| 1599 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 31286, 35173 |
| 3027 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 54228, 60064 |
| 3660 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 42354, 43562, 57196 |
| 6490 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 14082, 41645 |
| 11984 | 物理傷害 (Physical Damage) | 增加15% 物理傷害〔套用數值〕 (15% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 20496, 42762 |
| 12778 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 4810, 61905 |
| 12851 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 29123, 32507, 32727, 52973 |
| 14082 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 6490, 8831, 43964 |
| 16452 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 49379, 61197 |
| 19426 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 15443, 50574 |
| 20496 | 物理傷害 (Physical Damage) | 增加15% 物理傷害〔套用數值〕 (15% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 11984, 18353 |
| 21549 | 物理傷害 (Physical Damage) | 增加 20% 物理傷害 (20% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 12940, 25570 |
| 23993 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 14091, 42981, 52684 |
| 31286 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 1599, 16140, 33463 |
| 32314 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 21762, 27256, 34291 |
| 32745 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 40276, 50104, 61179 |
| 33613 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 9512, 15182, 39972 |
| 34143 | 物理傷害 (Physical Damage) | 增加 16% 物理傷害 (16% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 19162, 36408 |
| 34291 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 976, 32314 |
| 34415 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 48387, 55422 |
| 34520 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 14548, 23738, 45086, 55575, 63545 |
| 35173 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 1599, 39881, 41811 |
| 35359 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 20952, 49379 |
| 37608 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 53524, 57555, 61042 |
| 38345 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 21744, 47263, 50444 |
| 39307 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 7294, 37026 |
| 40276 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 32745, 60241 |
| 41645 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 6490, 10382, 43964 |
| 42762 | 物理傷害 (Physical Damage) | 增加15% 物理傷害〔套用數值〕 (15% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 11984, 58197 |
| 48387 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 11248, 34415 |
| 48805 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 4810, 7782, 26563 |
| 49379 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 12085, 16452, 35359 |
| 52695 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 25851, 57230, 60138 |
| 54228 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 3027, 64240 |
| 55422 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 34415, 54640 |
| 57196 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 3660, 23702 |
| 57230 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 25851, 36270, 51741, 52695 |
| 58002 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 45086, 55575, 55668 |
| 60064 | 物理傷害 (Physical Damage) | 增加 10% 物理傷害 (10% increased Physical Damage) | 主題 暴擊與傷害條件 | 3027, 47263 |
| 60241 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 40276, 57178, 58183 |
| 61905 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 3251, 8938, 12778 |
| 64996 | 物理傷害 (Physical Damage) | 增加 12% 物理傷害 (12% increased Physical Damage) | 主題 暴擊與傷害條件 | 4810, 7782, 33229 |
| 27999 | 物理傷害和異常狀態機率 (Physical Damage and Ailment Chance) | 投射物每穿透1次，增加5%造成的擊中傷害〔套用數值〕 (Projectiles deal 5% increased Damage with Hits for each time they have Pierced) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 17417, 45777 |
| 6356 | 物理傷害和增加持續時間 (Physical Damage and Increased Duration) | 增加 4% 技能效果持續時間 (4% increased Skill Effect Duration)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 15114, 27900 |
| 19162 | 物理傷害和增加持續時間 (Physical Damage and Increased Duration) | 增加 5% 技能效果持續時間 (5% increased Skill Effect Duration)<br>增加 12% 物理傷害 (12% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 15141, 21809, 31554, 34143 |
| 21809 | 物理傷害和增加持續時間 (Physical Damage and Increased Duration) | 增加 5% 技能效果持續時間 (5% increased Skill Effect Duration)<br>增加 12% 物理傷害 (12% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 19162, 44452 |
| 27900 | 物理傷害和增加持續時間 (Physical Damage and Increased Duration) | 增加 4% 技能效果持續時間 (4% increased Skill Effect Duration)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 6356, 54640, 60028 |
| 44452 | 物理傷害和增加持續時間 (Physical Damage and Increased Duration) | 增加 5% 技能效果持續時間 (5% increased Skill Effect Duration)<br>增加 12% 物理傷害 (12% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 21809, 61811 |
| 61811 | 物理傷害和增加持續時間 (Physical Damage and Increased Duration) | 增加 5% 技能效果持續時間 (5% increased Skill Effect Duration)<br>增加 12% 物理傷害 (12% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 33722, 44452 |
| 50574 | 物理傷害和生命補償 (Physical Damage and Life Recoup) | 3% 承受的物理傷害補償為生命〔套用數值〕 (3% of Physical Damage taken Recouped as Life)<br>增加5% 物理傷害〔套用數值〕 (5% increased Physical Damage) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 19426, 31928, 46034 |
| 71 | 物理傷害和減少持續時間 (Physical Damage and Reduced Duration) | 減少 4% 技能效果持續時間 (4% reduced Skill Effect Duration)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 15114, 60028, 62376 |
| 62376 | 物理傷害和減少持續時間 (Physical Damage and Reduced Duration) | 減少 4% 技能效果持續時間 (4% reduced Skill Effect Duration)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 71, 54640 |
| 28580 | 物理傷害和生命補償 (Physical Life Recoup) | 6% 承受的物理傷害補償為生命〔套用數值〕 (6% of Physical Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 15801, 49694 |
| 31928 | 物理傷害和生命補償 (Physical Life Recoup) | 6% 承受的物理傷害補償為生命〔套用數值〕 (6% of Physical Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 15443, 50574 |
| 49694 | 物理傷害和生命補償 (Physical Life Recoup) | 6% 承受的物理傷害補償為生命〔套用數值〕 (6% of Physical Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 16820, 28580 |
| 6505 | 穿透機率 (Pierce Chance) | 有15% 機率穿透一個敵人〔套用數值〕 (15% chance to Pierce an Enemy) | — | 51728, 55060 |
| 31918 | 穿透機率 (Pierce Chance) | 有15% 機率穿透一個敵人〔套用數值〕 (15% chance to Pierce an Enemy) | — | 4534, 33245, 42302, 60323 |
| 51728 | 穿透機率 (Pierce Chance) | 有15% 機率穿透一個敵人〔套用數值〕 (15% chance to Pierce an Enemy) | — | 6505, 51944 |
| 18470 | 釘身累積 (Pin Buildup) | 增加15%釘身累積〔套用數值〕 (15% increased Pin Buildup) | 主題 中毒、流血與其他異常 | 4447, 10927 |
| 32367 | 釘身累積 (Pin Buildup) | 增加10%釘身累積〔套用數值〕 (10% increased Pin Buildup) | 主題 中毒、流血與其他異常 | 13696, 15287 |
| 44239 | 釘身累積 (Pin Buildup) | 增加15%釘身累積〔套用數值〕 (15% increased Pin Buildup) | 主題 中毒、流血與其他異常 | 29479, 60083 |
| 55270 | 釘身累積 (Pin Buildup) | 增加15%釘身累積〔套用數值〕 (15% increased Pin Buildup) | 主題 中毒、流血與其他異常 | 43691, 60083 |
| 3234 | 釘身持續時間 (Pin Duration) | 增加15%釘身持續時間〔套用數值〕 (15% increased Pin Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 4447, 12906, 31745 |
| 9272 | 釘身持續時間 (Pin Duration) | 增加10%釘身持續時間〔套用數值〕 (10% increased Pin Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 10927, 12906 |
| 10927 | 釘身持續時間 (Pin Duration) | 增加10%釘身持續時間〔套用數值〕 (10% increased Pin Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 9272, 16484, 18470 |
| 31169 | 釘身持續時間 (Pin Duration) | 增加10%釘身持續時間〔套用數值〕 (10% increased Pin Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 46554, 57917 |
| 31730 | 釘身持續時間 (Pin Duration) | 增加10%釘身持續時間〔套用數值〕 (10% increased Pin Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 31820, 52977 |
| 31820 | 釘身持續時間 (Pin Duration) | 增加10%釘身持續時間〔套用數值〕 (10% increased Pin Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 28087, 31730 |
| 36383 | 釘身持續時間 (Pin Duration) | 增加10%釘身持續時間〔套用數值〕 (10% increased Pin Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 15287, 64756 |
| 45993 | 釘身持續時間 (Pin Duration) | 增加10%釘身持續時間〔套用數值〕 (10% increased Pin Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 2967, 57917 |
| 57917 | 釘身持續時間 (Pin Duration) | 增加10%釘身持續時間〔套用數值〕 (10% increased Pin Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 31169, 45993 |
| 64756 | 釘身持續時間 (Pin Duration) | 增加10%釘身持續時間〔套用數值〕 (10% increased Pin Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 13696, 36383 |
| 12189 | 植物技能傷害 (Plant Skill Damage) | 植物技能增加12% 傷害〔套用數值〕 (12% increased Damage with Plant Skills) | 主題 暴擊與傷害條件 | 32859, 56547 |
| 15141 | 植物技能傷害 (Plant Skill Damage) | 植物技能增加20% 傷害〔套用數值〕 (20% increased Damage with Plant Skills) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 19162 |
| 16721 | 植物技能傷害 (Plant Skill Damage) | 植物技能增加12% 傷害〔套用數值〕 (12% increased Damage with Plant Skills) | 主題 暴擊與傷害條件 | 18270, 20848, 32239, 34187 |
| 18270 | 植物技能傷害 (Plant Skill Damage) | 植物技能增加12% 傷害〔套用數值〕 (12% increased Damage with Plant Skills) | 主題 暴擊與傷害條件 | 16721, 45874 |
| 20848 | 植物技能傷害 (Plant Skill Damage) | 植物技能增加12% 傷害〔套用數值〕 (12% increased Damage with Plant Skills) | 主題 暴擊與傷害條件 | 16721, 46628 |
| 32239 | 植物技能傷害 (Plant Skill Damage) | 植物技能增加12% 傷害〔套用數值〕 (12% increased Damage with Plant Skills) | 主題 暴擊與傷害條件 | 9009, 16721 |
| 32859 | 植物技能傷害 (Plant Skill Damage) | 植物技能增加12% 傷害〔套用數值〕 (12% increased Damage with Plant Skills) | 主題 暴擊與傷害條件 | 12189, 15114 |
| 34187 | 植物技能傷害 (Plant Skill Damage) | 植物技能增加12% 傷害〔套用數值〕 (12% increased Damage with Plant Skills) | 主題 暴擊與傷害條件 | 7128, 16721 |
| 56547 | 植物技能傷害 (Plant Skill Damage) | 植物技能增加12% 傷害〔套用數值〕 (12% increased Damage with Plant Skills) | 主題 暴擊與傷害條件 | 12189, 50423 |
| 17729 | Poison and Spell Damage〔繁中待核對〕 | 增加 12% 法術傷害 (12% increased Spell Damage)<br>增加8%你所施加之中毒的幅度〔套用數值〕 (8% increased Magnitude of Poison you inflict) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 56466, 59136 |
| 56090 | Poison and Spell Damage〔繁中待核對〕 | 增加 12% 法術傷害 (12% increased Spell Damage)<br>增加8%你所施加之中毒的幅度〔套用數值〕 (8% increased Magnitude of Poison you inflict) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 38856, 59136 |
| 59136 | Poison and Spell Damage〔繁中待核對〕 | 增加 12% 法術傷害 (12% increased Spell Damage)<br>增加8%你所施加之中毒的幅度〔套用數值〕 (8% increased Magnitude of Poison you inflict) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 17729, 56090 |
| 4083 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 33815, 43677, 45193 |
| 5048 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 261, 14882 |
| 6951 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 23608, 35901 |
| 14882 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 5048, 34015 |
| 22517 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 14658, 32896, 59644 |
| 23608 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 6951, 24401, 61741 |
| 24401 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 23608, 63759 |
| 28976 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 14267, 23374, 29458 |
| 29458 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 28976, 53595 |
| 35644 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 33815, 45193, 65009 |
| 44360 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 41601, 58915, 64667 |
| 46069 | 中毒傷害 (Poison Damage) | 增加12%你所施加之中毒的幅度〔套用數值〕 (12% increased Magnitude of Poison you inflict) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、中毒、流血與其他異常 | 6088, 50184 |
| 50184 | 中毒傷害 (Poison Damage) | 增加12%你所施加之中毒的幅度〔套用數值〕 (12% increased Magnitude of Poison you inflict) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、中毒、流血與其他異常 | 15114, 46069 |
| 53595 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 1723, 29458, 38628 |
| 59644 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 22517, 42959 |
| 64325 | 中毒傷害 (Poison Damage) | 增加10%你所施加之中毒的幅度〔套用數值〕 (10% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 45304, 61119 |
| 64462 | 中毒傷害 (Poison Damage) | 增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 8246, 17589, 45012, 53150 |
| 1723 | 中毒持續時間 (Poison Duration) | 增加8% 中毒持續時間〔套用數值〕 (8% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 2134, 53595 |
| 2091 | 中毒持續時間 (Poison Duration) | 增加8% 中毒持續時間〔套用數值〕 (8% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 12890, 40024 |
| 9703 | 中毒持續時間 (Poison Duration) | 增加8% 中毒持續時間〔套用數值〕 (8% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 2134, 6030 |
| 17589 | 中毒持續時間 (Poison Duration) | 增加 10% 中毒持續時間 (10% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 36085, 37548, 53150, 64462 |
| 25337 | 中毒持續時間 (Poison Duration) | 增加12% 中毒持續時間〔套用數值〕 (12% increased Poison Duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 34990, 54640 |
| 26565 | 中毒持續時間 (Poison Duration) | 增加8% 中毒持續時間〔套用數值〕 (8% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 40024, 63759 |
| 32984 | 中毒持續時間 (Poison Duration) | 增加8% 中毒持續時間〔套用數值〕 (8% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 33387, 39105 |
| 33387 | 中毒持續時間 (Poison Duration) | 增加8% 中毒持續時間〔套用數值〕 (8% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 32984, 33755 |
| 33815 | 中毒持續時間 (Poison Duration) | 增加8% 中毒持續時間〔套用數值〕 (8% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 4083, 35644 |
| 34990 | 中毒持續時間 (Poison Duration) | 增加12% 中毒持續時間〔套用數值〕 (12% increased Poison Duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 6088, 25337 |
| 39105 | 中毒持續時間 (Poison Duration) | 增加8% 中毒持續時間〔套用數值〕 (8% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 4328, 32984 |
| 40024 | 中毒持續時間 (Poison Duration) | 增加8% 中毒持續時間〔套用數值〕 (8% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 2091, 26565, 61741 |
| 45304 | 中毒持續時間 (Poison Duration) | 增加8% 中毒持續時間〔套用數值〕 (8% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 6078, 33463, 64325 |
| 61119 | 中毒持續時間 (Poison Duration) | 增加8% 中毒持續時間〔套用數值〕 (8% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 6078, 63431, 64325 |
| 13777 | 暴擊球持續 (Power Charge Duration) | 增加 20% 暴擊球持續時間 (20% increased Power Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 20791, 38532 |
| 20791 | 暴擊球持續 (Power Charge Duration) | 增加 20% 暴擊球持續時間 (20% increased Power Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 11741, 13777 |
| 21327 | 暴擊球持續 (Power Charge Duration) | 增加 20% 暴擊球持續時間 (20% increased Power Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 46380, 56876 |
| 24812 | 暴擊球持續 (Power Charge Duration) | 增加 20% 暴擊球持續時間 (20% increased Power Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 56360, 64643 |
| 46380 | 暴擊球持續 (Power Charge Duration) | 增加 20% 暴擊球持續時間 (20% increased Power Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 11248, 21327, 56876 |
| 56360 | 暴擊球持續 (Power Charge Duration) | 增加 20% 暴擊球持續時間 (20% increased Power Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 24812, 58329, 64643 |
| 56876 | 暴擊球持續 (Power Charge Duration) | 增加 20% 暴擊球持續時間 (20% increased Power Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 1104, 21327, 46380 |
| 64643 | 暴擊球持續 (Power Charge Duration) | 增加 20% 暴擊球持續時間 (20% increased Power Charge Duration) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 24812, 27176, 56360 |
| 5740 | 存在範圍 (Presence Area) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 10671, 40687 |
| 8171 | 存在範圍 (Presence Area) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 3446, 31545, 34305 |
| 11463 | 存在範圍 (Presence Area) | 減少25%存在範圍的效果範圍〔套用數值〕 (25% reduced Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 17664 |
| 17792 | 存在範圍 (Presence Area) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 42226, 48734 |
| 21861 | 存在範圍 (Presence Area) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 60551, 65243 |
| 26194 | 存在範圍 (Presence Area) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 37872, 53166 |
| 33348 | 存在範圍 (Presence Area) | 增加25%存在範圍的效果範圍〔套用數值〕 (25% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 17664 |
| 45162 | 存在範圍 (Presence Area) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 24801, 31545, 63031 |
| 52807 | 存在範圍 (Presence Area) | 增加15%存在範圍的效果範圍〔套用數值〕 (15% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 14654, 60551, 61836 |
| 53166 | 存在範圍 (Presence Area) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 19223, 26194 |
| 53675 | 存在範圍 (Presence Area) | 增加15%存在範圍的效果範圍〔套用數值〕 (15% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 15782, 59498 |
| 59498 | 存在範圍 (Presence Area) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 53675, 54814 |
| 60551 | 存在範圍 (Presence Area) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 21861, 52807 |
| 55664 | 存在範圍區域和盟友區域 (Presence Area and Companion Area) | 增加10%存在範圍的效果範圍〔套用數值〕 (10% increased Presence Area of Effect)<br>增加10%盟友的範圍效果〔套用數值〕 (Companions have 10% increased Area of Effect) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 31826, 34702 |
| 1995 | 投射物異常狀態機率 (Projectile Ailment Chance) | 增加20%投射物造成異常狀態的機率〔套用數值〕 (20% increased chance to inflict Ailments with Projectiles) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 30341 |
| 2455 | 投射物傷害 (Projectile Damage) | 增加 8% 投射物傷害 (8% increased Projectile Damage) | Duelist：攻擊傷害 (Attack Damage)／增加 8% 攻擊傷害 (8% increased Attack Damage)<br>Mercenary：投射物傷害 (Projectile Damage)／增加 8% 投射物傷害 (8% increased Projectile Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 48588, 59915 |
| 2955 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 28002, 28800 |
| 4313 | 投射物傷害 (Projectile Damage) | 增加 8% 投射物傷害 (8% increased Projectile Damage) | Huntress：攻擊傷害 (Attack Damage)／增加 8% 攻擊傷害 (8% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 6789, 28992 |
| 4844 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 33053, 58013 |
| 6789 | 投射物傷害 (Projectile Damage) | 增加 8% 投射物傷害 (8% increased Projectile Damage) | Huntress：攻擊傷害 (Attack Damage)／增加 8% 攻擊傷害 (8% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 4313, 35234 |
| 6792 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 2408, 33245 |
| 8092 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | Duelist：近戰傷害 (Melee Damage)／增加 10% 近戰傷害 (10% increased Melee Damage)<br>Mercenary：投射物傷害 (Projectile Damage)／增加 10% 投射物傷害 (10% increased Projectile Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 44605, 59028 |
| 10648 | 投射物傷害 (Projectile Damage) | Projectiles deal 15% increased Damage with Hits against Enemies further than 6m〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 11825, 26400 |
| 12078 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 41877, 53771, 57462 |
| 13081 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | Duelist：攻擊傷害 (Attack Damage)／增加 10% 攻擊傷害 (10% increased Attack Damage)<br>Mercenary：投射物傷害 (Projectile Damage)／增加 10% 投射物傷害 (10% increased Projectile Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 14254, 44605, 48588 |
| 14045 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 33848, 36070, 65176 |
| 18049 | 投射物傷害 (Projectile Damage) | Projectiles deal 15% increased Damage with Hits against Enemies within 2m〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 5802, 47374 |
| 19342 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 17553, 19573, 27493, 46296 |
| 22049 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | Huntress：近戰和投射物傷害 (Melee and Projectile Damage)／增加 10% 近戰傷害 (10% increased Melee Damage)<br>增加 10% 投射物傷害 (10% increased Projectile Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 55429, 60505 |
| 22795 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | Huntress：近戰和投射物傷害 (Melee and Projectile Damage)／增加 10% 近戰傷害 (10% increased Melee Damage)<br>增加 10% 投射物傷害 (10% increased Projectile Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 28992, 42781 |
| 26400 | 投射物傷害 (Projectile Damage) | Projectiles deal 15% increased Damage with Hits against Enemies further than 6m〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 8904, 10648 |
| 27493 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 17118, 19342 |
| 28800 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 2955, 55308 |
| 33053 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 4844, 10909, 17726 |
| 33245 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 6792, 9151, 31918, 45331 |
| 35234 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | Huntress：攻擊傷害 (Attack Damage)／增加 10% 攻擊傷害 (10% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 6789, 35660, 56651 |
| 43578 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | Duelist：近戰傷害 (Melee Damage)／增加 10% 近戰傷害 (10% increased Melee Damage)<br>Mercenary：投射物傷害 (Projectile Damage)／增加 10% 投射物傷害 (10% increased Projectile Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 41210, 49657 |
| 47374 | 投射物傷害 (Projectile Damage) | Projectiles deal 15% increased Damage with Hits against Enemies within 2m〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 11825, 18049 |
| 48588 | 投射物傷害 (Projectile Damage) | 增加 8% 投射物傷害 (8% increased Projectile Damage) | Duelist：攻擊傷害 (Attack Damage)／增加 8% 攻擊傷害 (8% increased Attack Damage)<br>Mercenary：投射物傷害 (Projectile Damage)／增加 8% 投射物傷害 (8% increased Projectile Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 2455, 13081 |
| 49406 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 51944, 52125 |
| 51944 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 43829, 47683, 49406, 51728 |
| 52361 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 26107, 53771 |
| 53771 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 12078, 52361 |
| 55429 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | Huntress：近戰和投射物傷害 (Melee and Projectile Damage)／增加 10% 近戰傷害 (10% increased Melee Damage)<br>增加 10% 投射物傷害 (10% increased Projectile Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 22049, 42781 |
| 56651 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | Huntress：攻擊傷害 (Attack Damage)／增加 10% 攻擊傷害 (10% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 35234, 38143, 50459 |
| 58013 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 4844, 50795 |
| 59028 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | Duelist：近戰傷害 (Melee Damage)／增加 10% 近戰傷害 (10% increased Melee Damage)<br>Mercenary：投射物傷害 (Projectile Damage)／增加 10% 投射物傷害 (10% increased Projectile Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 8092, 41210 |
| 59915 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | Duelist：攻擊傷害 (Attack Damage)／增加 10% 攻擊傷害 (10% increased Attack Damage)<br>Mercenary：投射物傷害 (Projectile Damage)／增加 10% 投射物傷害 (10% increased Projectile Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 97, 2455, 7741, 50986 |
| 61347 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 47157, 64488 |
| 64488 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 7201, 24922, 61347 |
| 65176 | 投射物傷害 (Projectile Damage) | 增加 10% 投射物傷害 (10% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 14045, 42250 |
| 516 | Projectile Damage against Enemies at Distance〔繁中待核對〕 | Projectiles deal 15% increased Damage with Hits against Enemies further than 6m〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 7201, 47157 |
| 7201 | Projectile Damage against Enemies at Distance〔繁中待核對〕 | Projectiles deal 15% increased Damage with Hits against Enemies further than 6m〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 516, 34201, 64488 |
| 47157 | Projectile Damage against Enemies at Distance〔繁中待核對〕 | Projectiles deal 15% increased Damage with Hits against Enemies further than 6m〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 516, 48215, 61347 |
| 46705 | 近戰擊中時為投射物傷害 (Projectile Damage if Melee Hit) | 如果你在過去 8 秒內以近戰擊中，增加15%則投射物傷害〔套用數值〕 (15% increased Projectile Damage if you've dealt a Melee Hit in the past eight seconds) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 12822, 53539 |
| 53539 | 近戰擊中時為投射物傷害 (Projectile Damage if Melee Hit) | 如果你在過去 8 秒內以近戰擊中，增加15%則投射物傷害〔套用數值〕 (15% increased Projectile Damage if you've dealt a Melee Hit in the past eight seconds) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 13379, 28050, 46705 |
| 1680 | 投射物招架範圍 (Projectile Parry Range) | 增加20% 招架距離〔套用數值〕 (20% increased Parry Range) | 主題 攻擊、武器與投射物 | 24843, 29320 |
| 17553 | 投射物穿透 (Projectile Pierce) | 25% chance for Projectiles to Pierce Enemies within 3m distance of you〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 19342, 38479 |
| 19573 | 投射物穿透 (Projectile Pierce) | 25% chance for Projectiles to Pierce Enemies within 3m distance of you〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 19342, 38479 |
| 33713 | 投射物速度 (Projectile Speed) | 增加 8% 投射物速度 (8% increased Projectile Speed) | 主題 攻擊、武器與投射物 | 26107, 57462 |
| 33848 | 投射物速度 (Projectile Speed) | 增加 8% 投射物速度 (8% increased Projectile Speed) | 主題 攻擊、武器與投射物 | 14045, 47677 |
| 38313 | 投射物速度 (Projectile Speed) | 增加 10% 投射物速度 (10% increased Projectile Speed) | 主題 攻擊、武器與投射物 | 55308 |
| 47677 | 投射物速度 (Projectile Speed) | 增加 8% 投射物速度 (8% increased Projectile Speed) | 主題 攻擊、武器與投射物 | 9472, 33848 |
| 57462 | 投射物速度 (Projectile Speed) | 增加 8% 投射物速度 (8% increased Projectile Speed) | 主題 攻擊、武器與投射物 | 12078, 33713 |
| 58416 | 投射物速度 (Projectile Speed) | 增加 10% 投射物速度 (10% increased Projectile Speed) | 主題 攻擊、武器與投射物 | 30132 |
| 3652 | 投射物速度和物理傷害 (Projectile Speed and Physical Damage) | 增加 5% 投射物速度 (5% increased Projectile Speed)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 17417, 56714 |
| 17417 | 投射物速度和物理傷害 (Projectile Speed and Physical Damage) | 增加 5% 投射物速度 (5% increased Projectile Speed)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3652, 27999, 43843 |
| 43843 | 投射物速度和物理傷害 (Projectile Speed and Physical Damage) | 增加 5% 投射物速度 (5% increased Projectile Speed)<br>增加 8% 物理傷害 (8% increased Physical Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 17417, 51048 |
| 22976 | 投射物暈眩累積 (Projectile Stun Buildup) | 增加15%投射物暈眩累積〔套用數值〕 (15% increased Projectile Stun Buildup) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 42250, 64345 |
| 37946 | 投射物暈眩累積 (Projectile Stun Buildup) | 增加20%投射物暈眩累積〔套用數值〕 (20% increased Projectile Stun Buildup) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 30341 |
| 63679 | 投射物暈眩累積 (Projectile Stun Buildup) | 增加15%投射物暈眩累積〔套用數值〕 (15% increased Projectile Stun Buildup) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 20008, 61487, 64345 |
| 64345 | 投射物暈眩累積 (Projectile Stun Buildup) | 增加15%投射物暈眩累積〔套用數值〕 (15% increased Projectile Stun Buildup) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 22976, 36596, 63679 |
| 13123 | 魁儡大師機率 (Puppet Master Chance) | 每當你使用號令技能時，有15%滿溢機率獲得一層傀儡大師〔套用數值〕 (15% Surpassing Chance to gain a Puppet Master stack whenever you use a Command Skill) | — | 14258, 62723 |
| 14686 | 魁儡大師機率 (Puppet Master Chance) | 每當你使用號令技能時，有15%滿溢機率獲得一層傀儡大師〔套用數值〕 (15% Surpassing Chance to gain a Puppet Master stack whenever you use a Command Skill) | — | 48552, 53795 |
| 53324 | 魁儡大師機率 (Puppet Master Chance) | 每當你使用號令技能時，有15%滿溢機率獲得一層傀儡大師〔套用數值〕 (15% Surpassing Chance to gain a Puppet Master stack whenever you use a Command Skill) | — | 53795 |
| 53795 | 魁儡大師機率 (Puppet Master Chance) | 每當你使用號令技能時，有15%滿溢機率獲得一層傀儡大師〔套用數值〕 (15% Surpassing Chance to gain a Puppet Master stack whenever you use a Command Skill) | — | 14686, 19318, 53324, 62210, 64804 |
| 62723 | 魁儡大師機率 (Puppet Master Chance) | 每當你使用號令技能時，有15%滿溢機率獲得一層傀儡大師〔套用數值〕 (15% Surpassing Chance to gain a Puppet Master stack whenever you use a Command Skill) | — | 13123, 38732 |
| 64804 | Puppet Master Duration〔繁中待核對〕 | 25% increased Duration of each Puppet Master stack〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 53795 |
| 7104 | Puppet Master Effect〔繁中待核對〕 | 15% increased Effect of Puppet Master〔繁中待核對〕 | — | 14258, 54733 |
| 19318 | Puppet Master Effect〔繁中待核對〕 | 20% increased Effect of Puppet Master〔繁中待核對〕 | — | 53795 |
| 54733 | Puppet Master Effect〔繁中待核對〕 | 15% increased Effect of Puppet Master〔繁中待核對〕 | — | 5314, 7104 |
| 326 | Quarterstaff Area of Effect〔繁中待核對〕 | 裝備細杖時，增加8%攻擊效果範圍〔套用數值〕 (8% increased Attack Area of Effect while wielding a Quarterstaff) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 2113, 51396 |
| 59694 | 細杖：暴擊傷害 (Quarterstaff Critical Damage) | 增加15%細杖的暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus with Quarterstaves) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 2113, 51396 |
| 61632 | 細杖冰凍和目眩累積 (Quarterstaff Freeze and Daze Buildup) | 增加20%目眩幅度〔套用數值〕 (20% increased Magnitude of Daze)<br>增加20%細杖的冰凍累積〔套用數值〕 (20% increased Freeze Buildup with Quarterstaves) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 34316, 64700 |
| 64700 | 細杖冰凍和目眩累積 (Quarterstaff Freeze and Daze Buildup) | 增加20%目眩幅度〔套用數值〕 (20% increased Magnitude of Daze)<br>增加20%細杖的冰凍累積〔套用數值〕 (20% increased Freeze Buildup with Quarterstaves) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 37514, 61632 |
| 4536 | 細杖：速度 (Quarterstaff Speed) | 增加3%細杖攻擊速度〔套用數值〕 (3% increased Attack Speed with Quarterstaves) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 11598, 37514 |
| 11598 | 細杖：速度 (Quarterstaff Speed) | 增加3%細杖攻擊速度〔套用數值〕 (3% increased Attack Speed with Quarterstaves) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 4536, 15775, 44516 |
| 44516 | 細杖：速度 (Quarterstaff Speed) | 增加3%細杖攻擊速度〔套用數值〕 (3% increased Attack Speed with Quarterstaves) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 2113, 11598 |
| 2361 | 細杖：暈眩和擊退 (Quarterstaff Stun and Knockback) | 增加20%擊退距離〔套用數值〕 (20% increased Knockback Distance)<br>增加20%細杖的暈眩累積〔套用數值〕 (20% increased Stun Buildup with Quarterstaves) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 32442, 34316 |
| 32442 | 細杖：暈眩和擊退 (Quarterstaff Stun and Knockback) | 增加20%擊退距離〔套用數值〕 (20% increased Knockback Distance)<br>增加20%細杖的暈眩累積〔套用數值〕 (20% increased Stun Buildup with Quarterstaves) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 2361, 37514 |
| 1020 | 箭袋效果 (Quiver Effect) | 增加6%從已裝備箭袋獲得的加成〔套用數值〕 (6% increased bonuses gained from Equipped Quiver) | — | 35696, 54631 |
| 12498 | 箭袋效果 (Quiver Effect) | 增加6%從已裝備箭袋獲得的加成〔套用數值〕 (6% increased bonuses gained from Equipped Quiver) | — | 30341, 61356 |
| 54631 | 箭袋效果 (Quiver Effect) | 增加6%從已裝備箭袋獲得的加成〔套用數值〕 (6% increased bonuses gained from Equipped Quiver) | — | 1020, 30132 |
| 61356 | 箭袋效果 (Quiver Effect) | 增加6%從已裝備箭袋獲得的加成〔套用數值〕 (6% increased bonuses gained from Equipped Quiver) | — | 12498, 63888 |
| 270 | 盛怒的固有損失減慢 (Rage Decay) | 失去固有的盛怒比平常慢15%〔套用數值〕 (Inherent loss of Rage is 15% slower) | 主題 藥劑、護符與資源層數 | 27980, 56219 |
| 56219 | 盛怒的固有損失減慢 (Rage Decay) | 失去固有的盛怒比平常慢15%〔套用數值〕 (Inherent loss of Rage is 15% slower) | 主題 藥劑、護符與資源層數 | 270, 52764 |
| 9005 | Rage Decay Rate〔繁中待核對〕 | 失去固有的盛怒比平常慢 10% (Inherent loss of Rage is 10% slower) | 主題 藥劑、護符與資源層數 | 10201, 30323, 35604 |
| 22208 | Rage Decay Rate〔繁中待核對〕 | 失去固有的盛怒比平常慢 10% (Inherent loss of Rage is 10% slower) | 主題 藥劑、護符與資源層數 | 15207, 59503, 60034 |
| 30323 | Rage Decay Rate〔繁中待核對〕 | 失去固有的盛怒比平常慢 10% (Inherent loss of Rage is 10% slower) | 主題 藥劑、護符與資源層數 | 9005, 27078 |
| 59503 | Rage Decay Rate〔繁中待核對〕 | 失去固有的盛怒比平常慢 10% (Inherent loss of Rage is 10% slower) | 主題 藥劑、護符與資源層數 | 4378, 22208 |
| 4624 | 擊中時獲得盛怒 (Rage on Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 49550, 61935 |
| 17625 | 擊中時獲得盛怒 (Rage on Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 10873, 47790 |
| 27740 | 擊中時獲得盛怒 (Rage on Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 12255, 35792 |
| 36389 | 擊中時獲得盛怒 (Rage on Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 53989, 61472 |
| 47790 | 擊中時獲得盛怒 (Rage on Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 17625, 18822 |
| 53989 | 擊中時獲得盛怒 (Rage on Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 29372, 36389 |
| 55746 | 擊中時獲得盛怒 (Rage on Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 13241, 61935 |
| 60068 | 擊中時獲得盛怒 (Rage on Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 37869, 47263, 55925 |
| 61935 | 擊中時獲得盛怒 (Rage on Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 4624, 55746 |
| 5524 | Rage on Hit with Buried Blades in Presence〔繁中待核對〕 | Gain 1 Rage on Melee Hit while a Buried Blade is in your Presence〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 4788, 16194, 53237 |
| 16194 | Rage on Hit with Buried Blades in Presence〔繁中待核對〕 | Gain 1 Rage on Melee Hit while a Buried Blade is in your Presence〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 5524, 33882 |
| 33882 | Rage on Hit with Buried Blades in Presence〔繁中待核對〕 | Gain 1 Rage on Melee Hit while a Buried Blade is in your Presence〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 16194, 37258 |
| 7720 | 點燃時獲得盛怒 (Rage on Ignite) | 你的擊中每點燃一個目標獲得1點盛怒〔套用數值〕 (Gain 1 Rage when your Hit Ignites a target) | 主題 暴擊與傷害條件、中毒、流血與其他異常、藥劑、護符與資源層數 | 19598, 29372, 32932 |
| 14205 | 點燃時獲得盛怒 (Rage on Ignite) | 你的擊中每點燃一個目標獲得1點盛怒〔套用數值〕 (Gain 1 Rage when your Hit Ignites a target) | 主題 暴擊與傷害條件、中毒、流血與其他異常、藥劑、護符與資源層數 | 19598, 25753, 32932 |
| 589 | 近戰擊中獲得盛怒 (Rage on Melee Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 14509, 46399 |
| 14509 | 近戰擊中獲得盛怒 (Rage on Melee Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 589, 9323 |
| 46399 | 近戰擊中獲得盛怒 (Rage on Melee Hit) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 589, 41768, 50820 |
| 9106 | 擊中時獲得盛怒 (Rage when Hit) | 被敵人擊中時獲得2層盛怒〔套用數值〕 (Gain 2 Rage when Hit by an Enemy) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 11656, 54937 |
| 11656 | 擊中時獲得盛怒 (Rage when Hit) | 被敵人擊中時獲得2層盛怒〔套用數值〕 (Gain 2 Rage when Hit by an Enemy) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 9106, 53822 |
| 27980 | 擊中時獲得盛怒 (Rage when Hit) | 被敵人擊中時獲得2層盛怒〔套用數值〕 (Gain 2 Rage when Hit by an Enemy) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 270, 28981, 33722 |
| 28981 | 擊中時獲得盛怒 (Rage when Hit) | 被敵人擊中時獲得2層盛怒〔套用數值〕 (Gain 2 Rage when Hit by an Enemy) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 27980, 34871 |
| 34871 | 擊中時獲得盛怒 (Rage when Hit) | 被敵人擊中時獲得2層盛怒〔套用數值〕 (Gain 2 Rage when Hit by an Enemy) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 28981, 52764 |
| 53822 | 擊中時獲得盛怒 (Rage when Hit) | 被敵人擊中時獲得2層盛怒〔套用數值〕 (Gain 2 Rage when Hit by an Enemy) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 1200, 11656 |
| 56342 | 擊中時獲得盛怒 (Rage when Hit) | 被敵人擊中時獲得2層盛怒〔套用數值〕 (Gain 2 Rage when Hit by an Enemy) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 7341, 52373 |
| 3516 | Readied Stance Damage〔繁中待核對〕 | 15% increased Damage if you have used a skill from Ready Stance Recently〔繁中待核對〕 | 主題 暴擊與傷害條件 | 23227, 38663, 62039 |
| 7094 | Readied Stance Damage〔繁中待核對〕 | 15% increased Damage if you have used a skill from Ready Stance Recently〔繁中待核對〕 | 主題 暴擊與傷害條件 | 48811, 49326, 64471 |
| 16234 | Readied Stance Damage〔繁中待核對〕 | 15% increased Damage if you have used a skill from Ready Stance Recently〔繁中待核對〕 | 主題 暴擊與傷害條件 | 23537, 43370 |
| 21507 | Readied Stance Damage〔繁中待核對〕 | 15% increased Damage if you have used a skill from Ready Stance Recently〔繁中待核對〕 | 主題 暴擊與傷害條件 | 43370 |
| 40318 | Readied Stance Damage〔繁中待核對〕 | 15% increased Damage if you have used a skill from Ready Stance Recently〔繁中待核對〕 | 主題 暴擊與傷害條件 | 38971, 55483, 60831 |
| 51422 | Readied Stance Damage〔繁中待核對〕 | 15% increased Damage if you have used a skill from Ready Stance Recently〔繁中待核對〕 | 主題 暴擊與傷害條件 | 23537 |
| 62039 | Readied Stance Damage〔繁中待核對〕 | 15% increased Damage if you have used a skill from Ready Stance Recently〔繁中待核對〕 | 主題 暴擊與傷害條件 | 3516, 39564, 49618 |
| 39564 | Readied Stance Damage and Critical Damage while Readied〔繁中待核對〕 | Skills used while Readied have 10% increased Critical Damage Bonus〔繁中待核對〕<br>10% increased Damage if you have used a skill from Ready Stance Recently〔繁中待核對〕 | 主題 暴擊與傷害條件 | 2864, 38663, 62039 |
| 7527 | Recoup Speed〔繁中待核對〕 | 增加8%補償效果速度〔套用數值〕 (8% increased speed of Recoup Effects) | 主題 生命與回復 | 16820, 45880 |
| 18101 | Recoup Speed〔繁中待核對〕 | 增加8%補償效果速度〔套用數值〕 (8% increased speed of Recoup Effects) | 主題 生命與回復 | 32128, 59413, 59438, 61615 |
| 38835 | Recoup Speed〔繁中待核對〕 | 增加8%補償效果速度〔套用數值〕 (8% increased speed of Recoup Effects) | 主題 生命與回復 | 4091, 41105 |
| 45880 | Recoup Speed〔繁中待核對〕 | 增加8%補償效果速度〔套用數值〕 (8% increased speed of Recoup Effects) | 主題 生命與回復 | 7527, 15801 |
| 59442 | Recoup Speed〔繁中待核對〕 | 增加8%補償效果速度〔套用數值〕 (8% increased speed of Recoup Effects) | 主題 生命與回復 | 32128, 59438 |
| 61615 | Recoup Speed〔繁中待核對〕 | 增加8%補償效果速度〔套用數值〕 (8% increased speed of Recoup Effects) | 主題 生命與回復 | 18101, 46358, 59413 |
| 34626 | 消耗耐力球時恢復生命 (Recover Life on consuming Endurance Charge) | 每消耗一顆耐力球，恢復1% 生命〔套用數值〕 (Recover 1% of maximum Life for each Endurance Charge consumed) | 主題 生命與回復、藥劑、護符與資源層數 | 4527, 38365, 61142 |
| 38365 | 消耗耐力球時恢復生命 (Recover Life on consuming Endurance Charge) | 每消耗一顆耐力球，恢復1% 生命〔套用數值〕 (Recover 1% of maximum Life for each Endurance Charge consumed) | 主題 生命與回復、藥劑、護符與資源層數 | 34626, 46499, 61142 |
| 61142 | 消耗耐力球時恢復生命 (Recover Life on consuming Endurance Charge) | 每消耗一顆耐力球，恢復1% 生命〔套用數值〕 (Recover 1% of maximum Life for each Endurance Charge consumed) | 主題 生命與回復、藥劑、護符與資源層數 | 34626, 38365 |
| 25890 | 消耗暴擊球的魔力回復 (Recover Mana on consuming Power Charge) | 你消耗暴擊球時，回復1%的最大魔力〔套用數值〕 (Recover 1% of maximum Mana when you consume a Power Charge) | 主題 魔力、精魂與成本、藥劑、護符與資源層數 | 26863, 54378, 59093 |
| 26863 | 消耗暴擊球的魔力回復 (Recover Mana on consuming Power Charge) | 你消耗暴擊球時，回復1%的最大魔力〔套用數值〕 (Recover 1% of maximum Mana when you consume a Power Charge) | 主題 魔力、精魂與成本、藥劑、護符與資源層數 | 25890, 54378, 58198 |
| 54378 | 消耗暴擊球的魔力回復 (Recover Mana on consuming Power Charge) | 你消耗暴擊球時，回復1%的最大魔力〔套用數值〕 (Recover 1% of maximum Mana when you consume a Power Charge) | 主題 魔力、精魂與成本、藥劑、護符與資源層數 | 25890, 26863 |
| 15301 | Reduced Accuracy〔繁中待核對〕 | 減少8%命中值〔套用數值〕 (8% reduced Accuracy Rating) | 主題 攻擊、武器與投射物 | 4709, 64064 |
| 35688 | 減少能力值需求 (Reduced Attribute Requirements) | 減少4%裝備與技能寶石的能力值需求〔套用數值〕 (Equipment and Skill Gems have 4% reduced Attribute Requirements) | 主題 屬性與門檻 | 16618, 63132 |
| 45278 | 減少能力值需求 (Reduced Attribute Requirements) | 減少4%裝備與技能寶石的能力值需求〔套用數值〕 (Equipment and Skill Gems have 4% reduced Attribute Requirements) | 主題 屬性與門檻 | 57047, 63132 |
| 14127 | 減少持續時間 (Reduced Duration) | 減少 8% 技能效果持續時間 (8% reduced Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 10131, 44690 |
| 37956 | 減少持續時間 (Reduced Duration) | 減少 8% 技能效果持續時間 (8% reduced Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 35581, 59006 |
| 44690 | 減少持續時間 (Reduced Duration) | 減少 8% 技能效果持續時間 (8% reduced Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 14127, 55568 |
| 59006 | 減少持續時間 (Reduced Duration) | 減少 8% 技能效果持續時間 (8% reduced Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 37956, 48631 |
| 11666 | 減少移動懲罰 (Reduced Movement Penalty) | 在移動時使用技能會減少 6% 移動速度懲罰 (6% reduced Movement Speed Penalty from using Skills while moving) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度 | 13950, 60708 |
| 13950 | 減少移動懲罰 (Reduced Movement Penalty) | 在移動時使用技能會減少 6% 移動速度懲罰 (6% reduced Movement Speed Penalty from using Skills while moving) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度 | 11666, 21218 |
| 20749 | 減少移動懲罰 (Reduced Movement Penalty) | 在移動時使用技能會減少 3% 移動速度懲罰 (3% reduced Movement Speed Penalty from using Skills while moving) | 主題 移動、攻速與施法速度 | 3608, 55131 |
| 27240 | 減少移動懲罰 (Reduced Movement Penalty) | 在移動時使用技能會減少 3% 移動速度懲罰 (3% reduced Movement Speed Penalty from using Skills while moving) | 主題 移動、攻速與施法速度 | 8493, 58827 |
| 58539 | 減少移動懲罰 (Reduced Movement Penalty) | 在移動時使用技能會減少 3% 移動速度懲罰 (3% reduced Movement Speed Penalty from using Skills while moving) | 主題 移動、攻速與施法速度 | 60899, 65212 |
| 58827 | 減少移動懲罰 (Reduced Movement Penalty) | 在移動時使用技能會減少 3% 移動速度懲罰 (3% reduced Movement Speed Penalty from using Skills while moving) | 主題 移動、攻速與施法速度 | 3608, 27240 |
| 60899 | 減少移動懲罰 (Reduced Movement Penalty) | 在移動時使用技能會減少 3% 移動速度懲罰 (3% reduced Movement Speed Penalty from using Skills while moving) | 主題 移動、攻速與施法速度 | 32543, 58539 |
| 4364 | 減少移動懲罰和移動時攻擊傷害 (Reduced Movement Penalty and Attack Damage while Moving) | 移動時增加8% 攻擊傷害〔套用數值〕 (8% increased Attack Damage while moving)<br>在移動時使用技能會減少 2% 移動速度懲罰 (2% reduced Movement Speed Penalty from using Skills while moving) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 23736, 51463 |
| 23360 | 減少移動懲罰和移動時攻擊傷害 (Reduced Movement Penalty and Attack Damage while Moving) | 移動時增加8% 攻擊傷害〔套用數值〕 (8% increased Attack Damage while moving)<br>在移動時使用技能會減少 2% 移動速度懲罰 (2% reduced Movement Speed Penalty from using Skills while moving) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 36114, 53566 |
| 30701 | 減少投射物速度 (Reduced Projectile Speed) | 減少6% 投射物速度〔套用數值〕 (6% reduced Projectile Speed) | 主題 攻擊、武器與投射物 | 55308 |
| 49130 | 減少投射物速度 (Reduced Projectile Speed) | 減少6% 投射物速度〔套用數值〕 (6% reduced Projectile Speed) | 主題 攻擊、武器與投射物 | 30132 |
| 29675 | Reduced Readied Movement Penalty〔繁中待核對〕 | 10% reduced Movement Speed Penalty while Readied〔繁中待核對〕 | 主題 移動、攻速與施法速度 | 38737, 54282 |
| 35225 | Reduced Readied Movement Penalty〔繁中待核對〕 | 10% reduced Movement Speed Penalty while Readied〔繁中待核對〕 | 主題 移動、攻速與施法速度 | 15182, 38737 |
| 38737 | Reduced Readied Movement Penalty〔繁中待核對〕 | 10% reduced Movement Speed Penalty while Readied〔繁中待核對〕 | 主題 移動、攻速與施法速度 | 29675, 35225, 52308 |
| 11066 | Reduced Slows on You〔繁中待核對〕 | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 26663, 54282 |
| 22533 | Reduced Slows on You〔繁中待核對〕 | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 26663, 56978 |
| 26663 | Reduced Slows on You〔繁中待核對〕 | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 11066, 22533, 44765 |
| 31037 | 痕跡效果 (Remnant Effect) | 增加10%你產生的痕跡效果〔套用數值〕 (Remnants you create have 10% increased effect) | 主題 藥劑、護符與資源層數 | 13909, 34866 |
| 34866 | 痕跡效果 (Remnant Effect) | 增加10%你產生的痕跡效果〔套用數值〕 (Remnants you create have 10% increased effect) | 主題 藥劑、護符與資源層數 | 31037, 40985 |
| 13909 | 痕跡拾取範圍 (Remnant Pickup Range) | 痕跡可從20% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 20% further away) | 主題 藥劑、護符與資源層數 | 31037, 46819, 62679 |
| 18744 | 痕跡拾取範圍 (Remnant Pickup Range) | 痕跡可從20% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 20% further away) | 主題 藥劑、護符與資源層數 | 4059, 60324 |
| 37593 | 痕跡拾取範圍 (Remnant Pickup Range) | 痕跡可從20% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 20% further away) | 主題 藥劑、護符與資源層數 | 46124, 63009, 63739 |
| 60324 | 痕跡拾取範圍 (Remnant Pickup Range) | 痕跡可從20% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 20% further away) | 主題 藥劑、護符與資源層數 | 1506, 18744 |
| 62679 | 痕跡拾取範圍 (Remnant Pickup Range) | 痕跡可從20% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 20% further away) | 主題 藥劑、護符與資源層數 | 13909, 40985 |
| 63009 | 痕跡拾取範圍 (Remnant Pickup Range) | 痕跡可從20% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 20% further away) | 主題 藥劑、護符與資源層數 | 37593, 40783 |
| 9512 | Sand Disk Area〔繁中待核對〕 | Sand Disks have 6% increased Area of Effect〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 23715, 33613 |
| 23715 | Sand Disk Area〔繁中待核對〕 | Sand Disks have 6% increased Area of Effect〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 9512, 40904 |
| 39972 | Sand Disk Travel Distance〔繁中待核對〕 | 5% increased Sand Disk Travel Distance〔繁中待核對〕 | 主題 移動、攻速與施法速度 | 33613, 43592 |
| 43592 | Sand Disk Travel Distance〔繁中待核對〕 | 5% increased Sand Disk Travel Distance〔繁中待核對〕 | 主題 移動、攻速與施法速度 | 24387, 39972 |
| 11722 | 法術 (Seal Generation Frequency) | 增加10%被封印的技能獲取封印的頻率〔套用數值〕 (Sealed Skills have 10% increased Seal gain frequency) | — | 31517, 62431 |
| 31517 | 法術 (Seal Generation Frequency) | 增加10%被封印的技能獲取封印的頻率〔套用數值〕 (Sealed Skills have 10% increased Seal gain frequency) | — | 11722, 46034 |
| 4725 | 守望 (Sentinels) | 增加 10% 傷害 (10% increased Damage)<br>增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 4140, 49593 |
| 34493 | 守望 (Sentinels) | 增加 10% 傷害 (10% increased Damage)<br>增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 17229, 49593, 54964, 65328 |
| 49593 | 守望 (Sentinels) | 增加 10% 傷害 (10% increased Damage)<br>增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 4725, 34493 |
| 54964 | 守望 (Sentinels) | 增加 10% 傷害 (10% increased Damage)<br>增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 23078, 34493 |
| 65328 | 守望 (Sentinels) | 增加 10% 傷害 (10% increased Damage)<br>增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 34493, 48565 |
| 1022 | Shade Damage〔繁中待核對〕 | 12% increased damage with Shades〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 17236, 64705 |
| 17236 | Shade Damage〔繁中待核對〕 | 12% increased damage with Shades〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 1022, 36776, 44896 |
| 55901 | Shade Damage〔繁中待核對〕 | 12% increased damage with Shades〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 24165, 33711, 64340 |
| 64340 | Shade Damage〔繁中待核對〕 | 12% increased damage with Shades〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 21877, 55901 |
| 64705 | Shade Damage〔繁中待核對〕 | 12% increased damage with Shades〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 1022, 11556, 14446, 61403 |
| 6238 | Shade Duration〔繁中待核對〕 | 15% increased Shade duration〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 21877, 33711 |
| 7207 | Shade Duration〔繁中待核對〕 | 15% increased Shade duration〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 19206, 52533, 53065 |
| 33711 | Shade Duration〔繁中待核對〕 | 15% increased Shade duration〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 6238, 55901 |
| 34814 | Shade Duration〔繁中待核對〕 | 15% increased Shade duration〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 31840, 63084 |
| 53065 | Shade Duration〔繁中待核對〕 | 15% increased Shade duration〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 7207, 46442 |
| 63084 | Shade Duration〔繁中待核對〕 | 15% increased Shade duration〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 5207, 14715, 34814 |
| 11556 | Shade Life〔繁中待核對〕 | Shades have 15% increased maximum Life〔繁中待核對〕 | 主題 生命與回復、陷阱、擲彈、潛行與伏擊 | 44896, 64705 |
| 13864 | Shade Life〔繁中待核對〕 | Shades have 15% increased maximum Life〔繁中待核對〕 | 主題 生命與回復、陷阱、擲彈、潛行與伏擊 | 18255, 41017 |
| 14715 | Shade Life〔繁中待核對〕 | Shades have 15% increased maximum Life〔繁中待核對〕 | 主題 生命與回復、陷阱、擲彈、潛行與伏擊 | 31840, 63084 |
| 18255 | Shade Life〔繁中待核對〕 | Shades have 15% increased maximum Life〔繁中待核對〕 | 主題 生命與回復、陷阱、擲彈、潛行與伏擊 | 13864, 44322 |
| 31840 | Shade Life〔繁中待核對〕 | Shades have 15% increased maximum Life〔繁中待核對〕 | 主題 生命與回復、陷阱、擲彈、潛行與伏擊 | 14715, 31765, 34814 |
| 44896 | Shade Life〔繁中待核對〕 | Shades have 15% increased maximum Life〔繁中待核對〕 | 主題 生命與回復、陷阱、擲彈、潛行與伏擊 | 11556, 17236, 36776 |
| 46442 | Shade Life〔繁中待核對〕 | Shades have 15% increased maximum Life〔繁中待核對〕 | 主題 生命與回復、陷阱、擲彈、潛行與伏擊 | 33463, 52533, 53065 |
| 52533 | Shade Life〔繁中待核對〕 | Shades have 15% increased maximum Life〔繁中待核對〕 | 主題 生命與回復、陷阱、擲彈、潛行與伏擊 | 7207, 46442 |
| 53123 | 薩滿 (Shaman) | +3% 全部元素抗性 (+3% to all Elemental Resistances) | 主題 法術、元素與穿透 | 5862, 8421, 41768, 54982 |
| 32186 | 變形狀態命中值 (Shapeshifted Accuracy Rating) | 變形時增加10%命中值〔套用數值〕 (10% increased Accuracy Rating while Shapeshifted) | 主題 攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 26104 |
| 55672 | 變形狀態命中值 (Shapeshifted Accuracy Rating) | 變形時增加10%命中值〔套用數值〕 (10% increased Accuracy Rating while Shapeshifted) | 主題 攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 17820, 26104 |
| 34490 | 變形狀態餘震機率 (Shapeshifted Aftershock Chance) | 10% Surpassing chance for Shapeshift Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 18972, 63085 |
| 6735 | 變形狀態護甲 (Shapeshifted Armour) | 變形時增加10% 護甲〔套用數值〕 (10% increased Armour while Shapeshifted)<br>+5% of Armour also applies to Elemental Damage while Shapeshifted〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 19563, 41935, 43460 |
| 43460 | 變形狀態護甲 (Shapeshifted Armour) | 變形時增加10% 護甲〔套用數值〕 (10% increased Armour while Shapeshifted)<br>+5% of Armour also applies to Elemental Damage while Shapeshifted〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 6735, 63085, 63678 |
| 63678 | 變形狀態護甲 (Shapeshifted Armour) | 變形時增加10% 護甲〔套用數值〕 (10% increased Armour while Shapeshifted)<br>+5% of Armour also applies to Elemental Damage while Shapeshifted〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 43460 |
| 6222 | 型態幻型傷害 (Shapeshifted Damage) | 變形期間增加10%傷害〔套用數值〕 (10% increased Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 14654, 57608, 65189 |
| 19563 | 型態幻型傷害 (Shapeshifted Damage) | 變形期間增加12%傷害〔套用數值〕 (12% increased Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 6735, 47931, 58496 |
| 25915 | 型態幻型傷害 (Shapeshifted Damage) | 變形期間增加12%傷害〔套用數值〕 (12% increased Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 8916, 34412 |
| 33562 | 型態幻型傷害 (Shapeshifted Damage) | 變形期間增加12%傷害〔套用數值〕 (12% increased Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 27216, 27611, 57273 |
| 34412 | 型態幻型傷害 (Shapeshifted Damage) | 變形期間增加12%傷害〔套用數值〕 (12% increased Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 20547, 25915 |
| 42452 | 型態幻型傷害 (Shapeshifted Damage) | 變形期間增加12%傷害〔套用數值〕 (12% increased Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 28002, 51743 |
| 51743 | 型態幻型傷害 (Shapeshifted Damage) | 變形期間增加12%傷害〔套用數值〕 (12% increased Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 42452, 57617 |
| 57273 | 型態幻型傷害 (Shapeshifted Damage) | 變形期間增加12%傷害〔套用數值〕 (12% increased Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 4140, 33562 |
| 57617 | 型態幻型傷害 (Shapeshifted Damage) | 變形期間增加12%傷害〔套用數值〕 (12% increased Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 14996, 16506, 23879, 37509, 51743 |
| 61393 | 型態幻型傷害 (Shapeshifted Damage) | 變形期間增加12%傷害〔套用數值〕 (12% increased Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 29611, 43941, 56368 |
| 63085 | 型態幻型傷害 (Shapeshifted Damage) | 變形期間增加12%傷害〔套用數值〕 (12% increased Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 34490, 36100, 37187, 43460 |
| 14026 | 變形狀態對被定身者傷害 (Shapeshifted Damage against Immobilised) | 變形時增加20%對禁錮的敵人造成的傷害〔套用數值〕 (20% increased Damage against Immobilised Enemies while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 37187 |
| 37187 | 變形狀態對被定身者傷害 (Shapeshifted Damage against Immobilised) | 變形時增加20%對禁錮的敵人造成的傷害〔套用數值〕 (20% increased Damage against Immobilised Enemies while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 14026, 58496, 63085 |
| 58496 | 變形狀態對被定身者傷害 (Shapeshifted Damage against Immobilised) | 變形時增加20%對禁錮的敵人造成的傷害〔套用數值〕 (20% increased Damage against Immobilised Enemies while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 9328, 19563, 37187 |
| 8850 | 變形傷害 (Shapeshifted Elemental Damage) | 你變形期間，增加12%元素傷害。〔套用數值〕 (12% increased Elemental Damage while Shapeshifted) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 61896 |
| 27611 | 變形傷害 (Shapeshifted Elemental Damage) | 你變形期間，增加12%元素傷害。〔套用數值〕 (12% increased Elemental Damage while Shapeshifted) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 26104, 28489, 30546, 33562 |
| 28770 | 變形傷害 (Shapeshifted Elemental Damage) | 你變形期間，增加12%元素傷害。〔套用數值〕 (12% increased Elemental Damage while Shapeshifted) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 479, 35417 |
| 29126 | 變形傷害 (Shapeshifted Elemental Damage) | 你變形期間，增加12%元素傷害。〔套用數值〕 (12% increased Elemental Damage while Shapeshifted) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 479, 32353 |
| 43282 | 變形傷害 (Shapeshifted Elemental Damage) | 你變形期間，增加12%元素傷害。〔套用數值〕 (12% increased Elemental Damage while Shapeshifted) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 26104 |
| 61896 | 變形傷害 (Shapeshifted Elemental Damage) | 你變形期間，增加12%元素傷害。〔套用數值〕 (12% increased Elemental Damage while Shapeshifted) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 8850, 20289, 48314, 53354 |
| 65189 | 變形元素穿透 (Shapeshifted Elemental Penetration) | 你變形期間，傷害穿透6%敵人的 元素抗性〔套用數值〕 (Damage Penetrates 6% of Enemy Elemental Resistances while Shapeshifted) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 6222, 17260 |
| 27216 | 變形狀態能量護盾充能延遲 (Shapeshifted Energy Shield Delay) | 你變形期間，能量護盾開始充能速度加快10%。〔套用數值〕 (10% faster start of Energy Shield Recharge while Shapeshifted) | 主題 防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 28489, 30546, 33562, 60619 |
| 31010 | 變形狀態能量護盾充能延遲 (Shapeshifted Energy Shield Delay) | 你變形期間，能量護盾開始充能速度加快10%。〔套用數值〕 (10% faster start of Energy Shield Recharge while Shapeshifted) | 主題 防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 60619 |
| 541 | 變形狀態能量護盾充能 (Shapeshifted Energy Shield Recharge) | 你變形期間，增加15%能量護盾充能率。〔套用數值〕 (15% increased Energy Shield Recharge Rate while Shapeshifted) | 主題 防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 60619 |
| 41609 | 變形狀態能量護盾充能 (Shapeshifted Energy Shield Recharge) | 你變形期間，增加15%能量護盾充能率。〔套用數值〕 (15% increased Energy Shield Recharge Rate while Shapeshifted) | 主題 防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 60619 |
| 33408 | 變形狀態生命偷取 (Shapeshifted Life Leech) | 當你變形時，增加10% 生命偷取量〔套用數值〕 (10% increased amount of Life Leeched while Shapeshifted) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 53354 |
| 53354 | 變形狀態生命偷取 (Shapeshifted Life Leech) | 當你變形時，增加10% 生命偷取量〔套用數值〕 (10% increased amount of Life Leeched while Shapeshifted) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 20289, 33408, 36250, 61896 |
| 36250 | 變形狀態生命回復 (Shapeshifted Life Regeneration) | 你變形期間，增加15%施加生命回復率〔套用數值〕 (15% increased Life Regeneration rate while Shapeshifted) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 49214, 53354, 55897, 56368 |
| 56368 | 變形狀態生命回復 (Shapeshifted Life Regeneration) | 你變形期間，增加15%施加生命回復率〔套用數值〕 (15% increased Life Regeneration rate while Shapeshifted) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 36250, 61393 |
| 55897 | 變形狀態魔力再生 (Shapeshifted Mana Regeneration) | 當你變形時，增加20%魔力回復率〔套用數值〕 (20% increased Mana Regeneration Rate while Shapeshifted) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本、召喚、同伴、圖騰與變形 | 14432, 36250, 48314 |
| 57608 | 型態幻型物理傷害 (Shapeshifted Physical Damage) | 你變形期間，增加12%物理傷害〔套用數值〕 (12% increased Physical Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 6222, 61703 |
| 28489 | 變形狀態技能效果持續時間 (Shapeshifted Skill Effect Duration) | 變形技能增加15%技能持續時間 (Shapeshift Skills have 15% increased Skill Effect Duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 27216, 27611, 56890 |
| 9037 | 型態幻型技能速度 (Shapeshifted Skill Speed) | 你變形期間，增加3%技能速度〔套用數值〕 (3% increased Skill Speed while Shapeshifted) | 主題 移動、攻速與施法速度、召喚、同伴、圖騰與變形 | 17260, 32353, 61703 |
| 43941 | 型態幻型技能速度 (Shapeshifted Skill Speed) | 你變形期間，增加3%技能速度〔套用數值〕 (3% increased Skill Speed while Shapeshifted) | 主題 移動、攻速與施法速度、召喚、同伴、圖騰與變形 | 48314, 61393 |
| 48314 | 型態幻型技能速度 (Shapeshifted Skill Speed) | 你變形期間，增加3%技能速度〔套用數值〕 (3% increased Skill Speed while Shapeshifted) | 主題 移動、攻速與施法速度、召喚、同伴、圖騰與變形 | 3348, 43941, 55897, 61896 |
| 41338 | 變形護甲同時套用至元素擊中傷害 (Shapeshifting Armour applies to Elemental Damage Hits) | +8% of Armour also applies to Elemental Damage while Shapeshifted〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 31673, 37629 |
| 37509 | Shapeshifting Damage〔繁中待核對〕 | 如果你近期變形成動物型態，增加15%攻擊傷害〔套用數值〕 (15% increased Attack Damage if you have Shapeshifted to an Animal form Recently) | 主題 攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 57242, 57617, 57921 |
| 16506 | 變形 (Shapeshifting Elemental Ailment Chance) | 20% increased Elemental Ailment Application if you have Shapeshifted to an Animal form Recently〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 35417, 57617 |
| 21567 | 變形法術傷害 (Shapeshifting Spell Damage) | 如果你 近期變形回人類，增加12%法術傷害〔套用數值〕 (12% increased Spell Damage if you have Shapeshifted to Human form Recently) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 18822, 59710 |
| 59710 | 變形法術傷害 (Shapeshifting Spell Damage) | 如果你 近期變形回人類，增加12%法術傷害〔套用數值〕 (12% increased Spell Damage if you have Shapeshifted to Human form Recently) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 21567, 52618 |
| 14996 | 變形 (Shapeshifting Stun Buildup) | 如果你 近期變形成動物形態，增加20% 暈眩 累積〔套用數值〕 (20% increased Stun buildup if you have Shapeshifted to an Animal form Recently) | 主題 暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 41620, 57617 |
| 10508 | 盾牌：攻擊速度 (Shield Attack Speed) | 持盾時增加 3% 攻擊速度 (3% increased Attack Speed while holding a Shield) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 21684, 53823 |
| 440 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 6133, 55888 |
| 7878 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 48745, 53901 |
| 18746 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 46384, 55888 |
| 27581 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 10681, 50510 |
| 32885 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 6689, 45599, 54785 |
| 33402 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 6133, 58125 |
| 48745 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 7878, 22558, 34375 |
| 49023 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 12817, 22975, 49198 |
| 49198 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 22967, 49023 |
| 50510 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 27581, 46384 |
| 53901 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 7878, 34375, 45612 |
| 54785 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 32885, 44707 |
| 58125 | 盾牌：格擋 (Shield Block) | 增加5%格擋機率〔套用數值〕 (5% increased Block chance) | 主題 防禦、抗性與承傷 | 10681, 33402 |
| 6689 | 盾牌傷害 (Shield Damage) | 持盾時攻擊技能增加 10% 傷害 (Attack Skills deal 10% increased Damage while holding a Shield) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 32885, 45599, 51735 |
| 30371 | 盾牌傷害 (Shield Damage) | 持盾時攻擊技能增加 10% 傷害 (Attack Skills deal 10% increased Damage while holding a Shield) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 27687, 52796 |
| 44707 | 盾牌傷害 (Shield Damage) | 持盾時攻擊技能增加 10% 傷害 (Attack Skills deal 10% increased Damage while holding a Shield) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 51735, 54785, 61490 |
| 51735 | 盾牌傷害 (Shield Damage) | 持盾時攻擊技能增加 10% 傷害 (Attack Skills deal 10% increased Damage while holding a Shield) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 6689, 44707 |
| 52796 | 盾牌傷害 (Shield Damage) | 持盾時攻擊技能增加 10% 傷害 (Attack Skills deal 10% increased Damage while holding a Shield) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 30371, 33452 |
| 12817 | 盾牌防禦 (Shield Defences) | 增加25%來自裝備盾牌的護甲、閃避與能量護盾〔套用數值〕 (25% increased Armour, Evasion and Energy Shield from Equipped Shield) | 主題 防禦、抗性與承傷 | 22967, 49023 |
| 22057 | 盾牌防禦 (Shield Defences) | 增加25%來自裝備盾牌的護甲、閃避與能量護盾〔套用數值〕 (25% increased Armour, Evasion and Energy Shield from Equipped Shield) | 主題 防禦、抗性與承傷 | 30143, 36808 |
| 31609 | 盾牌防禦 (Shield Defences) | 增加25%來自裝備盾牌的護甲、閃避與能量護盾〔套用數值〕 (25% increased Armour, Evasion and Energy Shield from Equipped Shield) | 主題 防禦、抗性與承傷 | 33978, 36163 |
| 34375 | 盾牌防禦 (Shield Defences) | 增加25%來自裝備盾牌的護甲、閃避與能量護盾〔套用數值〕 (25% increased Armour, Evasion and Energy Shield from Equipped Shield) | 主題 防禦、抗性與承傷 | 48745, 53901 |
| 45693 | 盾牌防禦 (Shield Defences) | 增加25%來自裝備盾牌的護甲、閃避與能量護盾〔套用數值〕 (25% increased Armour, Evasion and Energy Shield from Equipped Shield) | 主題 防禦、抗性與承傷 | 15030, 64851 |
| 4 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | 主題 中毒、流血與其他異常 | 11578, 48833 |
| 10354 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | 主題 中毒、流血與其他異常 | 22937, 49770 |
| 12925 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | Monk：感電機率 (Shock Chance)／增加 15% 感電機率 (15% increased chance to Shock)<br>Shadow：攻擊傷害 (Attack Damage)／增加 10% 攻擊傷害 (10% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 36479, 61196 |
| 20387 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | 主題 中毒、流血與其他異常 | 53266, 57810 |
| 22271 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | 主題 中毒、流血與其他異常 | 15083, 55554 |
| 22937 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | 主題 中毒、流血與其他異常 | 10354, 54200 |
| 36778 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | Monk：感電機率 (Shock Chance)／增加 15% 感電機率 (15% increased chance to Shock)<br>Shadow：攻擊傷害 (Attack Damage)／增加 10% 攻擊傷害 (10% increased Attack Damage)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 36479, 49220 |
| 47939 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | 主題 中毒、流血與其他異常 | 24344, 47957, 49778 |
| 47957 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | 主題 中毒、流血與其他異常 | 21409, 47939 |
| 49778 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | 主題 中毒、流血與其他異常 | 37973, 47939 |
| 55554 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | 主題 中毒、流血與其他異常 | 8821, 22271 |
| 57810 | 感電機率 (Shock Chance) | 增加 15% 感電機率 (15% increased chance to Shock) | 主題 中毒、流血與其他異常 | 20387, 40073 |
| 38944 | 感電機率和閃電傷害 (Shock Chance and Lightning Damage) | 增加 8% 閃電傷害 (8% increased Lightning Damage)<br>增加8% 感電機率〔套用數值〕 (8% increased chance to Shock) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 43338, 59538 |
| 43338 | 感電機率和閃電傷害 (Shock Chance and Lightning Damage) | 增加 8% 閃電傷害 (8% increased Lightning Damage)<br>增加8% 感電機率〔套用數值〕 (8% increased chance to Shock) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 38944, 56767 |
| 14724 | 感電持續時間 (Shock Duration) | 感電持續時間增加20%〔套用數值〕 (20% increased Shock Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 37813, 62185 |
| 37813 | 感電持續時間 (Shock Duration) | 感電持續時間增加20%〔套用數值〕 (20% increased Shock Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 14724, 50701 |
| 1953 | 感電效果 (Shock Effect) | 你所施加之感電的幅度增加15%〔套用數值〕 (15% increased Magnitude of Shock you inflict) | 主題 中毒、流血與其他異常 | 23905, 40480 |
| 23905 | 感電效果 (Shock Effect) | 你所施加之感電的幅度增加15%〔套用數值〕 (15% increased Magnitude of Shock you inflict) | 主題 中毒、流血與其他異常 | 1953, 27875 |
| 44932 | 感電效果 (Shock Effect) | 你所施加之感電的幅度增加15%〔套用數值〕 (15% increased Magnitude of Shock you inflict) | 主題 中毒、流血與其他異常 | 50701, 54984 |
| 50277 | 感電效果 (Shock Effect) | 你所施加之感電的幅度增加15%〔套用數值〕 (15% increased Magnitude of Shock you inflict) | 主題 中毒、流血與其他異常 | 32301, 50701 |
| 50701 | 感電效果 (Shock Effect) | 你所施加之感電的幅度增加15%〔套用數值〕 (15% increased Magnitude of Shock you inflict) | 主題 中毒、流血與其他異常 | 37813, 44932, 50277 |
| 4850 | 感電效果和魔力回復 (Shock Effect and Mana Regeneration) | 增加 6% 魔力回復率 (6% increased Mana Regeneration Rate)<br>你所施加之感電的幅度增加 10% (10% increased Magnitude of Shock you inflict) | 主題 生命與回復、魔力、精魂與成本、中毒、流血與其他異常 | 7405, 35503 |
| 7405 | 感電效果和魔力回復 (Shock Effect and Mana Regeneration) | 增加 6% 魔力回復率 (6% increased Mana Regeneration Rate)<br>你所施加之感電的幅度增加 10% (10% increased Magnitude of Shock you inflict) | 主題 生命與回復、魔力、精魂與成本、中毒、流血與其他異常 | 4850, 8569 |
| 35503 | 感電效果和魔力回復 (Shock Effect and Mana Regeneration) | 增加 6% 魔力回復率 (6% increased Mana Regeneration Rate)<br>你所施加之感電的幅度增加 10% (10% increased Magnitude of Shock you inflict) | 主題 生命與回復、魔力、精魂與成本、中毒、流血與其他異常 | 4850, 23764 |
| 22784 | 你身上的感電效果 (Shock Effect on You) | 減少10% 你身上的感電效果〔套用數值〕 (10% reduced effect of Shock on you) | 主題 中毒、流血與其他異常 | 13515, 17057 |
| 12085 | 技能效果持續時間 (Skill Effect Duration) | 增加 8% 技能效果持續時間 (8% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 49379, 61197 |
| 14952 | 技能效果持續時間 (Skill Effect Duration) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 8982, 21985 |
| 19746 | 技能效果持續時間 (Skill Effect Duration) | 增加 8% 技能效果持續時間 (8% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 29518, 61197 |
| 21985 | 技能效果持續時間 (Skill Effect Duration) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 14952, 48925 |
| 29518 | 技能效果持續時間 (Skill Effect Duration) | 增加 8% 技能效果持續時間 (8% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 19746, 36719 |
| 36719 | 技能效果持續時間 (Skill Effect Duration) | 增加 8% 技能效果持續時間 (8% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 29518, 49467 |
| 3431 | 技能速度 (Skill Speed) | 增加3%技能速度〔套用數值〕 (3% increased Skill Speed) | 主題 移動、攻速與施法速度 | 5305, 43082 |
| 5305 | 技能速度 (Skill Speed) | 增加3%技能速度〔套用數值〕 (3% increased Skill Speed) | 主題 移動、攻速與施法速度 | 3431, 24287 |
| 9638 | 技能速度 (Skill Speed) | 增加3%技能速度〔套用數值〕 (3% increased Skill Speed) | 主題 移動、攻速與施法速度 | 26798, 39083 |
| 14725 | 技能速度 (Skill Speed) | 增加3%技能速度〔套用數值〕 (3% increased Skill Speed) | Monk：技能速度 (Skill Speed)／增加3%技能速度〔套用數值〕 (3% increased Skill Speed)<br>Shadow：技能速度 (Skill Speed)／增加3%技能速度〔套用數值〕 (3% increased Skill Speed)<br>旗標 isSwitchable<br>主題 移動、攻速與施法速度 | 34233, 49220 |
| 26798 | 技能速度 (Skill Speed) | 增加3%技能速度〔套用數值〕 (3% increased Skill Speed) | 主題 移動、攻速與施法速度 | 9638, 53405 |
| 32545 | 技能速度 (Skill Speed) | 增加3%技能速度〔套用數值〕 (3% increased Skill Speed) | Monk：技能速度 (Skill Speed)／增加3%技能速度〔套用數值〕 (3% increased Skill Speed)<br>Shadow：技能速度 (Skill Speed)／增加3%技能速度〔套用數值〕 (3% increased Skill Speed)<br>旗標 isSwitchable<br>主題 移動、攻速與施法速度 | 34233, 61196 |
| 38923 | 技能速度 (Skill Speed) | 增加3%技能速度〔套用數值〕 (3% increased Skill Speed) | 主題 移動、攻速與施法速度 | 511, 61429 |
| 26772 | 緩速效果 (Slow Effect) | 你施加的減益效果增加5% 緩速幅度〔套用數值〕 (Debuffs you inflict have 5% increased Slow Magnitude) | — | 24240, 45774 |
| 45774 | 緩速效果 (Slow Effect) | 你施加的減益效果增加5% 緩速幅度〔套用數值〕 (Debuffs you inflict have 5% increased Slow Magnitude) | — | 26772, 54975 |
| 54975 | 緩速效果 (Slow Effect) | 你施加的減益效果增加5% 緩速幅度〔套用數值〕 (Debuffs you inflict have 5% increased Slow Magnitude) | — | 7526, 45774 |
| 44563 | 緩速效果和阻礙持續時間 (Slow Effect and Hinder Duration) | 你施加的減益效果增加4% 緩速幅度〔套用數值〕 (Debuffs you inflict have 4% increased Slow Magnitude)<br>增加20%阻礙持續時間〔套用數值〕 (20% increased Hinder Duration) | 主題 冷卻、範圍、持續時間與觸發 | 41029, 59053 |
| 59053 | 緩速效果和阻礙持續時間 (Slow Effect and Hinder Duration) | 你施加的減益效果增加4% 緩速幅度〔套用數值〕 (Debuffs you inflict have 4% increased Slow Magnitude)<br>增加20%阻礙持續時間〔套用數值〕 (20% increased Hinder Duration) | 主題 冷卻、範圍、持續時間與觸發 | 44563, 54805 |
| 12120 | 你身上的緩速效果 (Slow Effect on You) | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 35901, 51606 |
| 22538 | 你身上的緩速效果 (Slow Effect on You) | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 55412, 64659 |
| 29041 | 你身上的緩速效果 (Slow Effect on You) | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 31388, 52298 |
| 31388 | 你身上的緩速效果 (Slow Effect on You) | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 29041, 51394 |
| 34968 | 你身上的緩速效果 (Slow Effect on You) | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 64637, 65212 |
| 45301 | 你身上的緩速效果 (Slow Effect on You) | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 31724, 51183 |
| 55412 | 你身上的緩速效果 (Slow Effect on You) | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 17796, 22538, 47168 |
| 59367 | 你身上的緩速效果 (Slow Effect on You) | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 10774, 26568 |
| 64637 | 你身上的緩速效果 (Slow Effect on You) | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 32543, 34968 |
| 65207 | 你身上的緩速效果 (Slow Effect on You) | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 51606, 63566 |
| 65212 | 你身上的緩速效果 (Slow Effect on You) | 減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | — | 27705, 34968, 58539 |
| 26568 | 你身上的緩速效果和攻擊速度 (Slow Effect on You and Attack Speed) | 增加 2% 攻擊速度 (2% increased Attack Speed)<br>減少4%你身上的減益效果緩速程度〔套用數值〕 (4% reduced Slowing Potency of Debuffs on You) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 8600, 51732, 59367 |
| 3355 | 你身上的緩速效果及減益效果衰減率 (Slow Effect on You and Debuff Expiry Rate) | 減少4%你身上的減益效果緩速程度〔套用數值〕 (4% reduced Slowing Potency of Debuffs on You)<br>加速減益效果失效3%〔套用數值〕 (Debuffs on you expire 3% faster) | — | 25211, 64659 |
| 35223 | 長矛：攻擊速度 (Spear Attack Speed) | 增加3%長矛攻擊速度〔套用數值〕 (3% increased Attack Speed with Spears) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 9227, 19767, 55680 |
| 55680 | 長矛：攻擊速度 (Spear Attack Speed) | 增加3%長矛攻擊速度〔套用數值〕 (3% increased Attack Speed with Spears) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 35223, 61112 |
| 18910 | Spear Critical Damage〔繁中待核對〕 | 增加15%使用長矛時暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus with Spears) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 10265, 38369 |
| 38369 | Spear Critical Damage〔繁中待核對〕 | 增加15%使用長矛時暴擊傷害加成〔套用數值〕 (15% increased Critical Damage Bonus with Spears) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 18910, 21225 |
| 9240 | 長矛：傷害 (Spear Damage) | 增加12%長矛傷害〔套用數值〕 (12% increased Damage with Spears) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 21225, 36677 |
| 19767 | 長矛：傷害 (Spear Damage) | 增加12%長矛傷害〔套用數值〕 (12% increased Damage with Spears) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 13895, 35223 |
| 21225 | 長矛：傷害 (Spear Damage) | 增加12%長矛傷害〔套用數值〕 (12% increased Damage with Spears) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 9240, 24786, 38369 |
| 36677 | 長矛：傷害 (Spear Damage) | 增加12%長矛傷害〔套用數值〕 (12% increased Damage with Spears) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 9227, 9240 |
| 16596 | 元素技能的速度 (Speed with Elemental Skills) | 元素技能增加3% 攻擊和施放速度〔套用數值〕 (3% increased Attack and Cast Speed with Elemental Skills) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透 | 5088, 38535 |
| 49537 | 元素技能的速度 (Speed with Elemental Skills) | 元素技能增加3% 攻擊和施放速度〔套用數值〕 (3% increased Attack and Cast Speed with Elemental Skills) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透 | 5088, 58016 |
| 50084 | 法術和攻擊傷害 (Spell and Attack Damage) | 增加 10% 法術傷害 (10% increased Spell Damage)<br>增加 10% 攻擊傷害 (10% increased Attack Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 1143, 28446, 45923, 61525 |
| 14033 | 法術及召喚物傷害 (Spell and Minion Damage) | 增加 10% 法術傷害 (10% increased Spell Damage)<br>增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 34553, 36286 |
| 36286 | 法術及召喚物傷害 (Spell and Minion Damage) | 增加 10% 法術傷害 (10% increased Spell Damage)<br>增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 14033, 34058, 41130 |
| 41130 | 法術及召喚物傷害 (Spell and Minion Damage) | 增加 10% 法術傷害 (10% increased Spell Damage)<br>增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 8397, 36286 |
| 11788 | 法術範圍傷害 (Spell Area Damage) | 法術範圍傷害增加10%〔套用數值〕 (10% increased Spell Area Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 14355, 17107 |
| 14355 | 法術範圍傷害 (Spell Area Damage) | 法術範圍傷害增加10%〔套用數值〕 (10% increased Spell Area Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 8483, 11788 |
| 17107 | 法術範圍傷害 (Spell Area Damage) | 法術範圍傷害增加10%〔套用數值〕 (10% increased Spell Area Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 11788, 38732 |
| 17711 | 法術範圍效果 (Spell Area of Effect) | 法術技能增加6% 範圍效果〔套用數值〕 (Spell Skills have 6% increased Area of Effect) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 40783, 46989 |
| 18846 | 法術範圍效果 (Spell Area of Effect) | 法術技能增加6% 範圍效果〔套用數值〕 (Spell Skills have 6% increased Area of Effect) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 8660, 35171 |
| 22949 | 法術範圍效果 (Spell Area of Effect) | 法術技能增加6% 範圍效果〔套用數值〕 (Spell Skills have 6% increased Area of Effect) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 35171, 44783, 44872 |
| 33180 | 法術範圍效果 (Spell Area of Effect) | 法術技能增加6% 範圍效果〔套用數值〕 (Spell Skills have 6% increased Area of Effect) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 46989, 60269 |
| 35171 | 法術範圍效果 (Spell Area of Effect) | 法術技能增加6% 範圍效果〔套用數值〕 (Spell Skills have 6% increased Area of Effect) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 18846, 22949 |
| 46989 | 法術範圍效果 (Spell Area of Effect) | 法術技能增加6% 範圍效果〔套用數值〕 (Spell Skills have 6% increased Area of Effect) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 17711, 33180 |
| 52615 | 法術範圍效果 (Spell Area of Effect) | 法術技能增加6% 範圍效果〔套用數值〕 (Spell Skills have 6% increased Area of Effect) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 7302, 37876 |
| 1143 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | Druid：生命回復 (Life Regeneration)／每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second)<br>旗標 isSwitchable<br>主題 生命與回復、法術、元素與穿透、暴擊與傷害條件 | 50084, 58170 |
| 2672 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | 主題 法術、元素與穿透、暴擊與傷害條件 | 28267, 45569 |
| 15618 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | 主題 法術、元素與穿透、暴擊與傷害條件 | 32404, 48821, 57710 |
| 21245 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | 主題 法術、元素與穿透、暴擊與傷害條件 | 57178, 58183, 61179 |
| 26682 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3472, 10398, 56640 |
| 45569 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | 主題 法術、元素與穿透、暴擊與傷害條件 | 2672, 55596 |
| 48821 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5501, 15618, 22290 |
| 52973 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | 主題 法術、元素與穿透、暴擊與傷害條件 | 12851, 57555 |
| 56640 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3472, 10398, 26682 |
| 57178 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5284, 21245, 60241 |
| 57555 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | 主題 法術、元素與穿透、暴擊與傷害條件 | 37608, 52973 |
| 61067 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | Druid：生命回復 (Life Regeneration)／每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second)<br>旗標 isSwitchable<br>主題 生命與回復、法術、元素與穿透、暴擊與傷害條件 | 6898, 58170 |
| 61179 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加 15% (15% increased Critical Spell Damage Bonus) | 主題 法術、元素與穿透、暴擊與傷害條件 | 21245, 32745 |
| 1755 | 法術傷害 (Spell Damage) | 增加 8% 法術傷害 (8% increased Spell Damage) | Witch：法術及召喚物傷害 (Spell and Minion Damage)／增加 8% 法術傷害 (8% increased Spell Damage)<br>召喚物增加 8% 傷害 (Minions deal 8% increased Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 18845, 41965 |
| 4739 | 法術傷害 (Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage) | Witch：法術及召喚物傷害 (Spell and Minion Damage)／增加 10% 法術傷害 (10% increased Spell Damage)<br>增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 18845, 22419, 54447 |
| 6008 | 法術傷害 (Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 29652, 58096 |
| 18845 | 法術傷害 (Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage) | Witch：法術及召喚物傷害 (Spell and Minion Damage)／增加 10% 法術傷害 (10% increased Spell Damage)<br>增加 10% 召喚物所造成的傷害 (Minions deal 10% increased Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 1755, 4739, 55807 |
| 29652 | 法術傷害 (Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 6008, 15180, 32194 |
| 33254 | 法術傷害 (Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 53975, 55104 |
| 34096 | 法術傷害 (Spell Damage) | 增加 12% 法術傷害 (12% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 58096, 61444 |
| 37876 | 法術傷害 (Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 10131, 25729, 52615 |
| 41965 | 法術傷害 (Spell Damage) | 增加 8% 法術傷害 (8% increased Spell Damage) | Witch：法術及召喚物傷害 (Spell and Minion Damage)／增加 8% 法術傷害 (8% increased Spell Damage)<br>召喚物增加 8% 傷害 (Minions deal 8% increased Damage)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 1755, 51184 |
| 45319 | 法術傷害 (Spell Damage) | 增加 8% 法術傷害 (8% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3251, 26135, 55041 |
| 53975 | 法術傷害 (Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 33254, 57710 |
| 55104 | 法術傷害 (Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 19125, 33254 |
| 58170 | 法術傷害 (Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage) | Druid：生命回復 (Life Regeneration)／每秒回復 0.2% 生命 (Regenerate 0.2% of maximum Life per second)<br>旗標 isSwitchable<br>主題 生命與回復、法術、元素與穿透、暴擊與傷害條件 | 1143, 61067 |
| 25829 | 法術傷害和施法速度 (Spell Damage and Cast Speed) | 增加 6% 法術傷害 (6% increased Spell Damage)<br>增加2%施法速度 (2% increased Cast Speed) | 主題 移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件 | 44372, 57791 |
| 44372 | 法術傷害和施法速度 (Spell Damage and Cast Speed) | 增加 6% 法術傷害 (6% increased Spell Damage)<br>增加2%施法速度 (2% increased Cast Speed) | 主題 移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件 | 11679, 25829 |
| 57791 | 法術傷害和施法速度 (Spell Damage and Cast Speed) | 增加 6% 法術傷害 (6% increased Spell Damage)<br>增加2%施法速度 (2% increased Cast Speed) | 主題 移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件 | 25829, 52229 |
| 9426 | Spell Damage and Mana Flask Recovery〔繁中待核對〕 | 增加 15% 來自藥劑的魔力恢復 (15% increased Mana Recovery from Flasks)<br>12% increased Spell Damage if you've used a Mana Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 11679, 52704, 57397 |
| 57397 | Spell Damage and Mana Flask Recovery〔繁中待核對〕 | 增加 15% 來自藥劑的魔力恢復 (15% increased Mana Recovery from Flasks)<br>12% increased Spell Damage if you've used a Mana Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 9426, 28195 |
| 26135 | 法術傷害和投射物速度 (Spell Damage and Projectile Speed) | 增加 8% 法術傷害 (8% increased Spell Damage)<br>增加8%法術技能的投射物速度〔套用數值〕 (8% increased Projectile Speed for Spell Skills) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 2335, 45319 |
| 55041 | 法術傷害和投射物速度 (Spell Damage and Projectile Speed) | 增加 8% 法術傷害 (8% increased Spell Damage)<br>減少5%法術技能的投射物速度〔套用數值〕 (5% reduced Projectile Speed for Spell Skills) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 35564, 45319 |
| 3472 | Spell Damage if Critically Hit recently〔繁中待核對〕 | 若你近期造成暴擊，法術傷害增加 15% (15% increased Spell Damage if you've dealt a Critical Hit Recently) | 主題 法術、元素與穿透、暴擊與傷害條件 | 26682, 46819, 56640 |
| 22290 | Spell Damage if Critically Hit recently〔繁中待核對〕 | 若你近期造成暴擊，法術傷害增加 15% (15% increased Spell Damage if you've dealt a Critical Hit Recently) | 主題 法術、元素與穿透、暴擊與傷害條件 | 32404, 36302, 48821 |
| 32404 | Spell Damage if Critically Hit recently〔繁中待核對〕 | 若你近期造成暴擊，法術傷害增加 15% (15% increased Spell Damage if you've dealt a Critical Hit Recently) | 主題 法術、元素與穿透、暴擊與傷害條件 | 5501, 15618, 22290 |
| 36450 | 能量護盾全滿時的法術傷害 (Spell Damage on full Energy Shield) | 滿能量護盾時，增加12%法術傷害〔套用數值〕 (12% increased Spell Damage while on Full Energy Shield) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 10881, 11838 |
| 5766 | Spell Damage with Martial Weapons〔繁中待核對〕 | 15% increased Spell Damage while wielding a Martial Weapon〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 16705, 26596, 32016, 51416 |
| 26098 | Spell Damage with Martial Weapons〔繁中待核對〕 | 15% increased Spell Damage while wielding a Martial Weapon〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 144, 9620, 51725 |
| 32016 | Spell Damage with Martial Weapons〔繁中待核對〕 | 15% increased Spell Damage while wielding a Martial Weapon〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 5766, 49984, 51416 |
| 51725 | Spell Damage with Martial Weapons〔繁中待核對〕 | 15% increased Spell Damage while wielding a Martial Weapon〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 26098, 35356 |
| 15180 | 釋放封印產生 (Spell Hinder) | 法術擊中時有10% 機率阻礙敵人〔套用數值〕 (10% chance to Hinder Enemies on Hit with Spells) | 主題 法術、元素與穿透、暴擊與傷害條件 | 29652, 61444 |
| 32727 | Spell Impale Magnitude〔繁中待核對〕 | 增加15%法術所造成之穿刺的幅度〔套用數值〕 (15% increased Magnitude of Impales inflicted with Spells) | 主題 攻擊、武器與投射物、法術、元素與穿透 | 12851, 53524 |
| 53524 | Spell Impale Magnitude〔繁中待核對〕 | 增加15%法術所造成之穿刺的幅度〔套用數值〕 (15% increased Magnitude of Impales inflicted with Spells) | 主題 攻擊、武器與投射物、法術、元素與穿透 | 32727, 37608 |
| 46171 | Spirit Reservation Efficiency〔繁中待核對〕 | 技能增加2% 精魂保留效率。〔套用數值〕 (2% increased Spirit Reservation Efficiency of Skills) | 主題 魔力、精魂與成本 | 15775, 56334, 61421 |
| 49107 | Spirit Reservation Efficiency〔繁中待核對〕 | 技能增加2% 精魂保留效率。〔套用數值〕 (2% increased Spirit Reservation Efficiency of Skills) | 主題 魔力、精魂與成本 | 49485, 54562 |
| 54562 | Spirit Reservation Efficiency〔繁中待核對〕 | 技能增加2% 精魂保留效率。〔套用數值〕 (2% increased Spirit Reservation Efficiency of Skills) | 主題 魔力、精魂與成本 | 2745, 49107 |
| 43453 | 衝刺移動速度 (Sprint Movement Speed) | 衝刺時增加 3% 移動速度 (3% increased Movement Speed while Sprinting) | 主題 移動、攻速與施法速度 | 54152, 64050 |
| 54152 | 衝刺移動速度 (Sprint Movement Speed) | 衝刺時增加 3% 移動速度 (3% increased Movement Speed while Sprinting) | 主題 移動、攻速與施法速度 | 24656, 43453 |
| 7218 | 力量 (Strength) | +8力量〔套用數值〕 (+8 to Strength) | 主題 屬性與門檻 | 34813, 60203 |
| 13075 | 力量 (Strength) | +12力量〔套用數值〕 (+12 to Strength) | 主題 屬性與門檻 | 50392, 61409 |
| 24646 | 力量 (Strength) | +12力量〔套用數值〕 (+12 to Strength) | 主題 屬性與門檻 | 27082, 61409 |
| 34202 | 力量 (Strength) | +8力量〔套用數值〕 (+8 to Strength) | 主題 屬性與門檻 | 32976, 49285 |
| 49285 | 力量 (Strength) | +8力量〔套用數值〕 (+8 to Strength) | 主題 屬性與門檻 | 364, 34202 |
| 51702 | 力量 (Strength) | +8力量〔套用數值〕 (+8 to Strength) | 主題 屬性與門檻 | 22975, 25482 |
| 54485 | 力量 (Strength) | +8力量〔套用數值〕 (+8 to Strength) | 主題 屬性與門檻 | 25482, 57703 |
| 60203 | 力量 (Strength) | +8力量〔套用數值〕 (+8 to Strength) | 主題 屬性與門檻 | 5332, 7218 |
| 60620 | 力量 (Strength) | +8力量〔套用數值〕 (+8 to Strength) | 主題 屬性與門檻 | 25482, 45992 |
| 61409 | 力量 (Strength) | +12力量〔套用數值〕 (+12 to Strength) | 主題 屬性與門檻 | 13075, 24646 |
| 61472 | 力量 (Strength) | +8力量〔套用數值〕 (+8 to Strength) | 主題 屬性與門檻 | 25482, 36389 |
| 25458 | 力量和對你的暴擊傷害加成 (Strength and Critical Damage Bonus on You) | 對你的擎中减少5% 暴擎傷害加成〔套用數值〕 (Hits against you have 5% reduced Critical Damage Bonus)<br>+5 力量 (+5 to Strength) | 主題 屬性與門檻、暴擊與傷害條件 | 34853, 37568 |
| 34853 | 力量和對你的暴擊傷害加成 (Strength and Critical Damage Bonus on You) | 對你的擎中减少5% 暴擎傷害加成〔套用數值〕 (Hits against you have 5% reduced Critical Damage Bonus)<br>+5 力量 (+5 to Strength) | 主題 屬性與門檻、暴擊與傷害條件 | 25458, 45370 |
| 37568 | 力量和對你的暴擊傷害加成 (Strength and Critical Damage Bonus on You) | 對你的擎中减少5% 暴擎傷害加成〔套用數值〕 (Hits against you have 5% reduced Critical Damage Bonus)<br>+5 力量 (+5 to Strength) | 主題 屬性與門檻、暴擊與傷害條件 | 25458, 42658 |
| 9532 | 力量和敏捷 (Strength and Dexterity) | +4力量〔套用數值〕 (+4 to Strength)<br>+4敏捷〔套用數值〕 (+4 to Dexterity) | 主題 屬性與門檻 | 16871, 59368 |
| 16871 | 力量和敏捷 (Strength and Dexterity) | +4力量〔套用數值〕 (+4 to Strength)<br>+4敏捷〔套用數值〕 (+4 to Dexterity) | 主題 屬性與門檻 | 9532, 37242 |
| 7258 | 力量和法術傷害 (Strength and Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage)<br>+10 力量 (+10 to Strength) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 屬性與門檻、法術、元素與穿透、暴擊與傷害條件 | 11861, 35720 |
| 11861 | 力量和法術傷害 (Strength and Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage)<br>+10 力量 (+10 to Strength) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 屬性與門檻、法術、元素與穿透、暴擊與傷害條件 | 7258, 59795 |
| 35720 | 力量和法術傷害 (Strength and Spell Damage) | 增加 10% 法術傷害 (10% increased Spell Damage)<br>+10 力量 (+10 to Strength) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 屬性與門檻、法術、元素與穿透、暴擊與傷害條件 | 3281, 7258 |
| 517 | 能量護盾的暈眩和異常狀態門檻 (Stun and Ailment Threshold from Energy Shield) | Add 8% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 8% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 9642, 39037, 61027 |
| 13307 | 能量護盾的暈眩和異常狀態門檻 (Stun and Ailment Threshold from Energy Shield) | Add 8% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 8% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 3894, 58789 |
| 14666 | 能量護盾的暈眩和異常狀態門檻 (Stun and Ailment Threshold from Energy Shield) | Add 8% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 8% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 2254, 9642 |
| 17602 | 能量護盾的暈眩和異常狀態門檻 (Stun and Ailment Threshold from Energy Shield) | Add 8% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 8% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 59798, 59799, 61403 |
| 25363 | 能量護盾的暈眩和異常狀態門檻 (Stun and Ailment Threshold from Energy Shield) | Add 8% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 8% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 1823, 34531, 44098 |
| 26614 | 能量護盾的暈眩和異常狀態門檻 (Stun and Ailment Threshold from Energy Shield) | Add 8% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 8% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 44344, 46275 |
| 44098 | 能量護盾的暈眩和異常狀態門檻 (Stun and Ailment Threshold from Energy Shield) | Add 8% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 8% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 4061, 25363, 34531 |
| 46275 | 能量護盾的暈眩和異常狀態門檻 (Stun and Ailment Threshold from Energy Shield) | Add 8% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 8% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 3894, 26614 |
| 58789 | 能量護盾的暈眩和異常狀態門檻 (Stun and Ailment Threshold from Energy Shield) | Add 8% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 8% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 13307, 54521 |
| 4621 | 暈眩和元素異常門檻 (Stun and Elemental Threshold) | 增加11% 暈眩門檻〔套用數值〕 (11% increased Stun Threshold)<br>增加11%元素異常狀態門檻〔套用數值〕 (11% increased Elemental Ailment Threshold) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常 | 57202, 57386, 59093 |
| 6839 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | Warrior：暈眩累積 (Stun Buildup)／15% increased Stun Buildup〔繁中待核對〕<br>旗標 isSwitchable<br>主題 中毒、流血與其他異常 | 5710, 39581 |
| 7204 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 4985, 10251, 53527, 64525 |
| 10047 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 4673, 62757 |
| 10251 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 7204, 45327 |
| 16013 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 16140, 39881, 41811 |
| 16140 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 16013, 31286 |
| 17726 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 11826, 33053 |
| 20547 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 22558, 33340, 34412 |
| 20691 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 41739, 60404 |
| 21670 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 3446, 29358 |
| 25851 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 16705, 36270, 52695, 57230 |
| 29358 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 917, 21670, 44069 |
| 33340 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 20547, 51267 |
| 36270 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 5009, 25851, 57230 |
| 39581 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | Warrior：暈眩累積 (Stun Buildup)／15% increased Stun Buildup〔繁中待核對〕<br>旗標 isSwitchable<br>主題 中毒、流血與其他異常 | 6839, 46325 |
| 41739 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 20691, 22975 |
| 44069 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 29358, 65160 |
| 44406 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 8600, 63451 |
| 45327 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 10251, 59945 |
| 46741 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 49734, 62757 |
| 51267 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 11886, 33340 |
| 57846 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 38876, 63451 |
| 62757 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 10047, 46741 |
| 64056 | 暈眩累積 (Stun Buildup) | 15% increased Stun Buildup〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 27910, 36931 |
| 58157 | 暈眩恢復 (Stun Recovery) | 暈眩恢復增加 20% (20% increased Stun Recovery) | 主題 生命與回復、中毒、流血與其他異常 | 15424, 61149 |
| 59213 | 暈眩恢復 (Stun Recovery) | 暈眩恢復增加 20% (20% increased Stun Recovery) | 主題 生命與回復、中毒、流血與其他異常 | 48240, 60886 |
| 60886 | 暈眩恢復 (Stun Recovery) | 暈眩恢復增加 20% (20% increased Stun Recovery) | 主題 生命與回復、中毒、流血與其他異常 | 55933, 59213 |
| 61149 | 暈眩恢復 (Stun Recovery) | 暈眩恢復增加 20% (20% increased Stun Recovery) | 主題 生命與回復、中毒、流血與其他異常 | 42760, 58157 |
| 917 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 29358, 65160 |
| 1628 | 暈眩門檻 (Stun Threshold) | 增加17% 暈眩門檻〔套用數值〕 (17% increased Stun Threshold) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 9554, 49769, 57202 |
| 7392 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 10571, 40325 |
| 10372 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 36191, 55933 |
| 10571 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 7392, 48240 |
| 15424 | 暈眩門檻 (Stun Threshold) | 增加 15% 暈眩門檻 (15% increased Stun Threshold) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 35151, 51741, 58157 |
| 16332 | 暈眩門檻 (Stun Threshold) | 增加17% 暈眩門檻〔套用數值〕 (17% increased Stun Threshold) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 11160, 49258 |
| 18742 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | Warrior：暈眩門檻 (Stun Threshold)／增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 7721, 62732 |
| 35151 | 暈眩門檻 (Stun Threshold) | 增加 15% 暈眩門檻 (15% increased Stun Threshold) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 15424, 44453 |
| 36191 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 10372, 40325 |
| 36709 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | Warrior：暈眩門檻 (Stun Threshold)／增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 1913, 63393 |
| 37242 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 16871, 54031, 61215 |
| 44453 | 暈眩門檻 (Stun Threshold) | 增加 15% 暈眩門檻 (15% increased Stun Threshold) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 35151, 42760 |
| 53373 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | Warrior：暈眩門檻 (Stun Threshold)／增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 36629, 39517, 64192 |
| 57202 | 暈眩門檻 (Stun Threshold) | 增加17% 暈眩門檻〔套用數值〕 (17% increased Stun Threshold) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 1628, 4621 |
| 59368 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 9532, 48116, 61215 |
| 61215 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 37242, 59368 |
| 63393 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | Warrior：暈眩門檻 (Stun Threshold)／增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 7721, 36709 |
| 64192 | 暈眩門檻 (Stun Threshold) | 增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold) | Warrior：暈眩門檻 (Stun Threshold)／增加12% 暈眩門檻〔套用數值〕 (12% increased Stun Threshold)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 53373, 62732 |
| 38966 | 暈眩門檻和閃避值 (Stun Threshold and Evasion Rating) | 增加 8% 閃避值 (8% increased Evasion Rating)<br>若你近期未遭暈眩，暈眩門檻增加12%〔套用數值〕 (12% increased Stun Threshold if you haven't been Stunned Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 30210, 35058, 61976 |
| 21885 | 暈眩門檻和力量 (Stun Threshold and Strength) | 增加10% 暈眩門檻〔套用數值〕 (10% increased Stun Threshold)<br>+5 力量 (+5 to Strength) | 主題 屬性與門檻、防禦、抗性與承傷、中毒、流血與其他異常 | 1352, 52126 |
| 24477 | 暈眩門檻和力量 (Stun Threshold and Strength) | 增加10% 暈眩門檻〔套用數值〕 (10% increased Stun Threshold)<br>+5 力量 (+5 to Strength) | 主題 屬性與門檻、防禦、抗性與承傷、中毒、流血與其他異常 | 34671, 63114 |
| 34671 | 暈眩門檻和力量 (Stun Threshold and Strength) | 增加10% 暈眩門檻〔套用數值〕 (10% increased Stun Threshold)<br>+5 力量 (+5 to Strength) | 主題 屬性與門檻、防禦、抗性與承傷、中毒、流血與其他異常 | 22975, 24477, 48418 |
| 52126 | 暈眩門檻和力量 (Stun Threshold and Strength) | 增加10% 暈眩門檻〔套用數值〕 (10% increased Stun Threshold)<br>+5 力量 (+5 to Strength) | 主題 屬性與門檻、防禦、抗性與承傷、中毒、流血與其他異常 | 21885, 52298 |
| 13379 | 招架期間的暈眩門檻 (Stun Threshold during Parry) | 招架期間增加20% 暈眩門檻〔套用數值〕 (20% increased Stun Threshold while Parrying) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 27761, 53539 |
| 17447 | 招架期間的暈眩門檻 (Stun Threshold during Parry) | 招架期間增加20% 暈眩門檻〔套用數值〕 (20% increased Stun Threshold while Parrying) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 24843, 29320 |
| 29320 | 招架期間的暈眩門檻 (Stun Threshold during Parry) | 招架期間增加20% 暈眩門檻〔套用數值〕 (20% increased Stun Threshold while Parrying) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 1680, 7526, 17447, 56860 |
| 36997 | 招架期間的暈眩門檻 (Stun Threshold during Parry) | 招架期間增加20% 暈眩門檻〔套用數值〕 (20% increased Stun Threshold while Parrying) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 27761, 45650 |
| 52410 | 招架期間的暈眩門檻 (Stun Threshold during Parry) | 招架期間增加20% 暈眩門檻〔套用數值〕 (20% increased Stun Threshold while Parrying) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 12116, 20414 |
| 703 | 能量護盾暈眩門檻 (Stun Threshold from Energy Shield) | Add 12% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 10552, 44917 |
| 10552 | 能量護盾暈眩門檻 (Stun Threshold from Energy Shield) | Add 12% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 703, 18895, 46034 |
| 18895 | 能量護盾暈眩門檻 (Stun Threshold from Energy Shield) | Add 12% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 10552, 12661 |
| 59799 | 能量護盾暈眩門檻 (Stun Threshold from Energy Shield) | Add 12% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 7338, 17602 |
| 20205 | 近期沒有暈眩的暈眩門檻 (Stun Threshold if no recent Stun) | 若你近期未遭暈眩，暈眩門檻增加25%〔套用數值〕 (25% increased Stun Threshold if you haven't been Stunned Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 33059, 39839 |
| 35058 | 近期沒有暈眩的暈眩門檻 (Stun Threshold if no recent Stun) | 若你近期未遭暈眩，暈眩門檻增加25%〔套用數值〕 (25% increased Stun Threshold if you haven't been Stunned Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 38966, 64650 |
| 39839 | 近期沒有暈眩的暈眩門檻 (Stun Threshold if no recent Stun) | 若你近期未遭暈眩，暈眩門檻增加25%〔套用數值〕 (25% increased Stun Threshold if you haven't been Stunned Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 2841, 14340, 20205 |
| 10677 | 近期沒有暈眩的暈眩門檻 (Stun Threshold if not Stunned recently) | 若你近期未遭暈眩，暈眩門檻增加25%〔套用數值〕 (25% increased Stun Threshold if you haven't been Stunned Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 53935, 56638 |
| 56638 | 近期沒有暈眩的暈眩門檻 (Stun Threshold if not Stunned recently) | 若你近期未遭暈眩，暈眩門檻增加25%〔套用數值〕 (25% increased Stun Threshold if you haven't been Stunned Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 10677, 58329 |
| 32319 | 滿溢箭矢機率 (Surpassing Arrow Chance) | Bow Attacks have +10% Surpassing chance to fire an additional Projectile〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 33542, 57615 |
| 48836 | 滿溢箭矢機率 (Surpassing Arrow Chance) | Bow Attacks have +10% Surpassing chance to fire an additional Projectile〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 33542, 57615 |
| 52800 | 滿溢箭矢機率 (Surpassing Arrow Chance) | Bow Attacks have +8% Surpassing chance to fire an additional Projectile〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 48773, 57615 |
| 57615 | 滿溢箭矢機率 (Surpassing Arrow Chance) | Bow Attacks have +8% Surpassing chance to fire an additional Projectile〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 32319, 48836, 52800 |
| 17246 | Surpassing Extraction Chance〔繁中待核對〕 | 15% Surpassing chance to extract an additional Impale〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 16109, 58389 |
| 36352 | Surpassing Extraction Chance〔繁中待核對〕 | 15% Surpassing chance to extract an additional Impale〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 18357, 58389 |
| 58389 | Surpassing Extraction Chance〔繁中待核對〕 | 15% Surpassing chance to extract an additional Impale〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 17246, 36352 |
| 8246 | Surpassing Impale Extraction Chance〔繁中待核對〕 | 15% Surpassing chance to extract an additional Impale〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 37548, 37742, 45012, 64462 |
| 13890 | Surpassing Impale Extraction Chance〔繁中待核對〕 | 15% Surpassing chance to extract an additional Impale〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 31288, 63365 |
| 37548 | Surpassing Impale Extraction Chance〔繁中待核對〕 | 15% Surpassing chance to extract an additional Impale〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 8246, 17589, 36085, 37742 |
| 9199 | 滿溢投射物機率 (Surpassing Projectile Chance) | +8% Surpassing chance to fire an additional Projectile〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 60323 |
| 60323 | 滿溢投射物機率 (Surpassing Projectile Chance) | +8% Surpassing chance to fire an additional Projectile〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 9199, 31918, 45331, 47560 |
| 4664 | Surpassing Trap Rearm Chance〔繁中待核對〕 | Traps have 5% Surpassing Chance to Rearm〔繁中待核對〕 | 主題 陷阱、擲彈、潛行與伏擊 | 34912, 43938 |
| 35304 | Surpassing Trap Rearm Chance〔繁中待核對〕 | Traps have 5% Surpassing Chance to Rearm〔繁中待核對〕 | 主題 陷阱、擲彈、潛行與伏擊 | 29726, 53287 |
| 43938 | Surpassing Trap Rearm Chance〔繁中待核對〕 | Traps have 5% Surpassing Chance to Rearm〔繁中待核對〕 | 主題 陷阱、擲彈、潛行與伏擊 | 4664, 37688 |
| 15855 | 劍：傷害 (Sword Damage) | 劍類攻擊的傷害增加 12% (12% increased Damage with Swords) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 37963, 46565 |
| 20091 | 劍：傷害 (Sword Damage) | 劍類攻擊的傷害增加 12% (12% increased Damage with Swords) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 38564, 46565 |
| 37963 | 劍：傷害 (Sword Damage) | 劍類攻擊的傷害增加 12% (12% increased Damage with Swords) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 2491, 15855, 54138, 59263 |
| 38564 | 劍：傷害 (Sword Damage) | 劍類攻擊的傷害增加 12% (12% increased Damage with Swords) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 2491, 10783, 20091, 27290 |
| 45824 | 劍：傷害 (Sword Damage) | 劍類攻擊的傷害增加 12% (12% increased Damage with Swords) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 8493, 9762, 61441 |
| 9762 | Sword Range〔繁中待核對〕 | 使用劍時，+0.1 米近戰打擊距離 (+0.1 metres to Melee Strike Range with Swords) | 主題 攻擊、武器與投射物 | 10783, 45824 |
| 10783 | Sword Range〔繁中待核對〕 | 使用劍時，+0.1 米近戰打擊距離 (+0.1 metres to Melee Strike Range with Swords) | 主題 攻擊、武器與投射物 | 9762, 38564 |
| 54138 | 劍類：速度 (Sword Speed) | 使用劍類武器時增加 3% 攻擊速度 (3% increased Attack Speed with Swords) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 37963, 61441 |
| 61441 | 劍類：速度 (Sword Speed) | 使用劍類武器時增加 3% 攻擊速度 (3% increased Attack Speed with Swords) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 45824, 54138 |
| 5544 | 荊棘暴擊傷害 (Thorn Critical Damage) | 增加30%荊棘暴擊傷害加成〔套用數值〕 (30% increased Thorns Critical Damage Bonus) | 主題 暴擊與傷害條件 | 14459, 43711 |
| 14459 | 荊棘暴擊傷害 (Thorn Critical Damage) | 增加30%荊棘暴擊傷害加成〔套用數值〕 (30% increased Thorns Critical Damage Bonus) | 主題 暴擊與傷害條件 | 5544, 14654 |
| 1286 | 荊棘 (Thorns) | 增加16%荊棘傷害〔套用數值〕 (16% increased Thorns damage) | 主題 暴擊與傷害條件 | 17903, 54701 |
| 17903 | 荊棘 (Thorns) | 增加16%荊棘傷害〔套用數值〕 (16% increased Thorns damage) | 主題 暴擊與傷害條件 | 1286, 40117 |
| 30007 | 荊棘 (Thorns) | 增加16%荊棘傷害〔套用數值〕 (16% increased Thorns damage) | 主題 暴擊與傷害條件 | 3188, 7395 |
| 30300 | 荊棘 (Thorns) | 增加16%荊棘傷害〔套用數值〕 (16% increased Thorns damage) | 主題 暴擊與傷害條件 | 1200, 12565, 28589 |
| 47633 | 荊棘 (Thorns) | 增加20%荊棘傷害〔套用數值〕 (20% increased Thorns damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 57002, 62378 |
| 54701 | 荊棘 (Thorns) | 增加16%荊棘傷害〔套用數值〕 (16% increased Thorns damage) | 主題 暴擊與傷害條件 | 1286, 4527, 21089 |
| 62378 | 荊棘 (Thorns) | 增加20%荊棘傷害〔套用數值〕 (20% increased Thorns damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 22558, 47633 |
| 3245 | 荊棘和格擋 (Thorns and Block) | 增加4%格擋機率〔套用數值〕 (4% increased Block chance)<br>增加10%荊棘傷害〔套用數值〕 (10% increased Thorns damage) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 7395, 12565 |
| 12565 | 荊棘和格擋 (Thorns and Block) | 增加4%格擋機率〔套用數值〕 (4% increased Block chance)<br>增加10%荊棘傷害〔套用數值〕 (10% increased Thorns damage) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 3245, 30300 |
| 2964 | 荊棘和偷取 (Thorns and Leech) | 增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched)<br>增加12%荊棘傷害〔套用數值〕 (12% increased Thorns damage) | 主題 生命與回復、暴擊與傷害條件 | 17762, 18374 |
| 18374 | 荊棘和偷取 (Thorns and Leech) | 增加8%生命偷取量〔套用數值〕 (8% increased amount of Life Leeched)<br>增加12%荊棘傷害〔套用數值〕 (12% increased Thorns damage) | 主題 生命與回復、暴擊與傷害條件 | 2964, 23307 |
| 21089 | 荊棘無視護甲值 (Thorns Ignore Armour) | 荊棘傷害有25% 機率無視敵人護甲〔套用數值〕 (Thorns Damage has 25% chance to ignore Enemy Armour) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 31848, 54701 |
| 31848 | 荊棘無視護甲值 (Thorns Ignore Armour) | 荊棘傷害有25% 機率無視敵人護甲〔套用數值〕 (Thorns Damage has 25% chance to ignore Enemy Armour) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 21089, 40117 |
| 59908 | 圖騰效果範圍 (Totem Area of Effect) | 增加 10% 圖騰使用的技能範圍 (10% increased Area of Effect for Skills used by Totems) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 36197, 45400 |
| 33209 | 圖騰攻擊及施法速度 (Totem Cast and Attack Speed) | 圖騰所使用的法術增加 4% 施放速度 (Spells Cast by Totems have 4% increased Cast Speed)<br>圖騰所使用的攻擊增加 4% 攻擊速度 (Attacks used by Totems have 4% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 19249, 46205 |
| 33423 | 圖騰攻擊及施法速度 (Totem Cast and Attack Speed) | 圖騰所使用的法術增加 4% 施放速度 (Spells Cast by Totems have 4% increased Cast Speed)<br>圖騰所使用的攻擊增加 4% 攻擊速度 (Attacks used by Totems have 4% increased Attack Speed) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 27096, 65192 |
| 65192 | 圖騰攻擊及施法速度 (Totem Cast and Attack Speed) | 圖騰所使用的法術增加 4% 施放速度 (Spells Cast by Totems have 4% increased Cast Speed)<br>圖騰所使用的攻擊增加 4% 攻擊速度 (Attacks used by Totems have 4% increased Attack Speed) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 33423, 63170 |
| 63170 | 圖騰施放和攻擊速度和元素抗性 (Totem Cast and Attack Speed and Elemental Resistance) | Totems gain +1% to all Maximum Elemental Resistances〔繁中待核對〕<br>圖騰所使用的法術增加2% 施放速度〔套用數值〕 (Spells Cast by Totems have 2% increased Cast Speed)<br>圖騰所使用的攻擊增加2% 攻擊速度〔套用數值〕 (Attacks used by Totems have 2% increased Attack Speed) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透、召喚、同伴、圖騰與變形 | 6999, 47931, 65192 |
| 5398 | 圖騰施法速度 (Totem Cast Speed) | 圖騰所使用的法術增加 4% 施放速度 (Spells Cast by Totems have 4% increased Cast Speed) | 主題 移動、攻速與施法速度、召喚、同伴、圖騰與變形 | 22484, 51820 |
| 22484 | 圖騰施法速度 (Totem Cast Speed) | 圖騰所使用的法術增加 4% 施放速度 (Spells Cast by Totems have 4% increased Cast Speed) | 主題 移動、攻速與施法速度、召喚、同伴、圖騰與變形 | 5398, 14110 |
| 2174 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 19249, 46205 |
| 3859 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 25823, 29573 |
| 4882 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 38172, 49642, 54811 |
| 6355 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 14110, 38124 |
| 13839 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 58117, 65287 |
| 14110 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 6355, 22484, 35974, 59093 |
| 25312 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 23667, 24259, 51561, 64405 |
| 29573 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 3859, 27296, 39291 |
| 31017 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 26339, 31650 |
| 31650 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 8600, 16051, 16784, 31017 |
| 38124 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 6355, 51820 |
| 44787 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 14654, 49192, 51683 |
| 46205 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 2174, 10534, 33209, 51683 |
| 46748 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 9417, 51206, 60568 |
| 49642 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 4882, 51206 |
| 51206 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 24438, 46748, 49642 |
| 51683 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 44787, 46205 |
| 51718 | 圖騰傷害 (Totem Damage) | 增加 10% 圖騰傷害 (10% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 1200, 48294, 54503 |
| 54503 | 圖騰傷害 (Totem Damage) | 增加 10% 圖騰傷害 (10% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 23557, 35270, 51718 |
| 58117 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 13839, 41186, 53719, 56996 |
| 64405 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 25312, 26339 |
| 65287 | 圖騰傷害 (Totem Damage) | 增加 15% 圖騰傷害 (15% increased Totem Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 5580, 13839 |
| 31112 | 圖騰持續時間: (Totem Duration) | 增加 10% 圖騰持續時間 (10% increased Totem Duration) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 36578, 57785 |
| 6999 | 圖騰元素抗性 (Totem Elemental Resistance) | Totems gain +2% to all Maximum Elemental Resistances〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 15672, 63170 |
| 15672 | 圖騰元素抗性 (Totem Elemental Resistance) | Totems gain +2% to all Maximum Elemental Resistances〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 6999, 45400 |
| 38172 | 圖騰元素抗性 (Totem Elemental Resistance) | 圖騰 +10% 全部元素抗性 (Totems gain +10% to all Elemental Resistances) | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 4882, 60568 |
| 48121 | 圖騰元素抗性 (Totem Elemental Resistance) | 圖騰 +12% 全部元素抗性〔套用數值〕 (Totems gain +12% to all Elemental Resistances) | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 9417, 52348, 58953 |
| 60568 | 圖騰元素抗性 (Totem Elemental Resistance) | 圖騰 +10% 全部元素抗性 (Totems gain +10% to all Elemental Resistances) | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 24438, 38172, 46748 |
| 8538 | 圖騰生命 (Totem Life) | 16% increased Totem Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形 | 23935, 28095, 31927 |
| 9417 | 圖騰生命 (Totem Life) | 16% increased Totem Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形 | 13171, 17745, 46748, 48121 |
| 9568 | 圖騰生命 (Totem Life) | 16% increased Totem Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形 | 5580, 56996 |
| 16784 | 圖騰生命 (Totem Life) | 16% increased Totem Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形 | 18419, 31650 |
| 23667 | 圖騰生命 (Totem Life) | 16% increased Totem Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形 | 18419, 25312 |
| 26397 | 圖騰生命 (Totem Life) | 16% increased Totem Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形 | 4981, 6681, 47731 |
| 28095 | 圖騰生命 (Totem Life) | 16% increased Totem Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形 | 8538, 48294 |
| 31927 | 圖騰生命 (Totem Life) | 16% increased Totem Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形 | 8538, 48294 |
| 47731 | 圖騰生命 (Totem Life) | 16% increased Totem Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形 | 26397, 60938 |
| 56996 | 圖騰生命 (Totem Life) | 16% increased Totem Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形 | 9568, 58117 |
| 60938 | 圖騰生命 (Totem Life) | 16% increased Totem Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形 | 4981, 47731, 63114 |
| 35974 | Totem Life and Mana Cost Efficiency〔繁中待核對〕 | 8% increased Totem Life〔繁中待核對〕<br>8% increased Mana Cost Efficiency of Skills used by Totems〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、召喚、同伴、圖騰與變形 | 14110, 51105 |
| 48979 | Totem Life and Mana Cost Efficiency〔繁中待核對〕 | 8% increased Totem Life〔繁中待核對〕<br>8% increased Mana Cost Efficiency of Skills used by Totems〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、召喚、同伴、圖騰與變形 | 51105, 51820 |
| 31964 | Totem Mana Cost Efficiency〔繁中待核對〕 | 12% increased Mana Cost Efficiency of Skills used by Totems〔繁中待核對〕 | 主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 41768, 50522 |
| 50522 | Totem Mana Cost Efficiency〔繁中待核對〕 | 12% increased Mana Cost Efficiency of Skills used by Totems〔繁中待核對〕 | 主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 27049, 31964 |
| 13171 | 圖騰物理傷害減免 (Totem Physical Damage Reduction) | 圖騰有12% 額外物理傷害減免〔套用數值〕 (Totems have 12% additional Physical Damage Reduction) | 主題 防禦、抗性與承傷、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 9417, 52348 |
| 10534 | 圖騰放置速度 (Totem Placement Speed) | 增加 20% 圖騰放置速度 (20% increased Totem Placement speed) | 主題 召喚、同伴、圖騰與變形 | 41615, 46205 |
| 11292 | 圖騰放置速度 (Totem Placement Speed) | 增加 20% 圖騰放置速度 (20% increased Totem Placement speed) | 主題 召喚、同伴、圖騰與變形 | 2575, 56757 |
| 34635 | 圖騰放置速度 (Totem Placement Speed) | 增加 20% 圖騰放置速度 (20% increased Totem Placement speed) | 主題 召喚、同伴、圖騰與變形 | 5660, 54214 |
| 36197 | 圖騰放置速度 (Totem Placement Speed) | 增加 30% 圖騰放置速度 (30% increased Totem Placement speed) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形 | 27096, 59908 |
| 39291 | 圖騰放置速度 (Totem Placement Speed) | 增加 20% 圖騰放置速度 (20% increased Totem Placement speed) | 主題 召喚、同伴、圖騰與變形 | 29573, 54214 |
| 41186 | 圖騰放置速度 (Totem Placement Speed) | 增加 20% 圖騰放置速度 (20% increased Totem Placement speed) | 主題 召喚、同伴、圖騰與變形 | 42710, 58117 |
| 41615 | 圖騰放置速度 (Totem Placement Speed) | 增加 20% 圖騰放置速度 (20% increased Totem Placement speed) | 主題 召喚、同伴、圖騰與變形 | 10534, 22616, 49192 |
| 42710 | 圖騰放置速度 (Totem Placement Speed) | 增加 20% 圖騰放置速度 (20% increased Totem Placement speed) | 主題 召喚、同伴、圖騰與變形 | 5580, 41186 |
| 49192 | 圖騰放置速度 (Totem Placement Speed) | 增加 20% 圖騰放置速度 (20% increased Totem Placement speed) | 主題 召喚、同伴、圖騰與變形 | 41615, 43396, 44787 |
| 54214 | 圖騰放置速度 (Totem Placement Speed) | 增加 20% 圖騰放置速度 (20% increased Totem Placement speed) | 主題 召喚、同伴、圖騰與變形 | 34635, 39291 |
| 56757 | 圖騰放置速度 (Totem Placement Speed) | 增加 20% 圖騰放置速度 (20% increased Totem Placement speed) | 主題 召喚、同伴、圖騰與變形 | 11292, 23307 |
| 20380 | Trap Cooldown Recovery Rate〔繁中待核對〕 | 增加 10% 陷阱冷卻恢復速度 (10% increased Cooldown Recovery Rate for throwing Traps) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 30643, 49652 |
| 27834 | Trap Cooldown Recovery Rate〔繁中待核對〕 | 增加 10% 陷阱冷卻恢復速度 (10% increased Cooldown Recovery Rate for throwing Traps) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 34449, 63659 |
| 30643 | Trap Cooldown Recovery Rate〔繁中待核對〕 | 增加 10% 陷阱冷卻恢復速度 (10% increased Cooldown Recovery Rate for throwing Traps) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 20380, 53287 |
| 33964 | Trap Cooldown Recovery Rate〔繁中待核對〕 | 增加 10% 陷阱冷卻恢復速度 (10% increased Cooldown Recovery Rate for throwing Traps) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 63659, 64295 |
| 34449 | Trap Cooldown Recovery Rate〔繁中待核對〕 | 增加 10% 陷阱冷卻恢復速度 (10% increased Cooldown Recovery Rate for throwing Traps) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 27834, 37688 |
| 51844 | Trap Cooldown Recovery Rate〔繁中待核對〕 | 增加 10% 陷阱冷卻恢復速度 (10% increased Cooldown Recovery Rate for throwing Traps) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 31471, 47994 |
| 64295 | Trap Cooldown Recovery Rate〔繁中待核對〕 | 增加 10% 陷阱冷卻恢復速度 (10% increased Cooldown Recovery Rate for throwing Traps) | 主題 生命與回復、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 27417, 33964 |
| 8644 | 陷阱傷害 (Trap Damage) | 增加 12% 陷阱傷害 (12% increased Trap Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 27417, 62496 |
| 34912 | 陷阱傷害 (Trap Damage) | 增加 12% 陷阱傷害 (12% increased Trap Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 4664, 59538, 62496 |
| 46656 | 陷阱傷害 (Trap Damage) | 增加 12% 陷阱傷害 (12% increased Trap Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 1709, 31471, 62020 |
| 62496 | 陷阱傷害 (Trap Damage) | 增加 12% 陷阱傷害 (12% increased Trap Damage) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 8644, 34912 |
| 9069 | 觸發法術傷害 (Triggered Spell Damage) | 觸發法術增加14% 造成的法術傷害〔套用數值〕 (Triggered Spells deal 14% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 24165, 63668 |
| 14231 | 觸發法術傷害 (Triggered Spell Damage) | 觸發法術增加14% 造成的法術傷害〔套用數值〕 (Triggered Spells deal 14% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 40453, 47359, 61403 |
| 22219 | 觸發法術傷害 (Triggered Spell Damage) | 觸發法術增加14% 造成的法術傷害〔套用數值〕 (Triggered Spells deal 14% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 41029, 47614, 52351 |
| 43281 | 觸發法術傷害 (Triggered Spell Damage) | 觸發法術增加16% 造成的法術傷害〔套用數值〕 (Triggered Spells deal 16% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 47359, 51934 |
| 47359 | 觸發法術傷害 (Triggered Spell Damage) | 觸發法術增加16% 造成的法術傷害〔套用數值〕 (Triggered Spells deal 16% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 14231, 43281 |
| 47614 | 觸發法術傷害 (Triggered Spell Damage) | 觸發法術增加14% 造成的法術傷害〔套用數值〕 (Triggered Spells deal 14% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 3688, 22219 |
| 63668 | 觸發法術傷害 (Triggered Spell Damage) | 觸發法術增加14% 造成的法術傷害〔套用數值〕 (Triggered Spells deal 14% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 9069, 42245 |
| 1509 | Two Handed Accuracy〔繁中待核對〕 | 使用雙手近戰武器時增加15% 命中值〔套用數值〕 (15% increased Accuracy Rating with Two Handed Melee Weapons) | 主題 攻擊、武器與投射物 | 29997 |
| 2594 | Two Handed Accuracy〔繁中待核對〕 | 使用雙手近戰武器時增加15% 命中值〔套用數值〕 (15% increased Accuracy Rating with Two Handed Melee Weapons) | 主題 攻擊、武器與投射物 | 29997 |
| 11410 | Two Handed Area of Effect〔繁中待核對〕 | 使用雙手近戰武器時，增加6%效果範圍〔套用數值〕 (6% increased Area of Effect while wielding a Two Handed Melee Weapon) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 21755, 61487 |
| 61487 | Two Handed Area of Effect〔繁中待核對〕 | 使用雙手近戰武器時，增加6%效果範圍〔套用數值〕 (6% increased Area of Effect while wielding a Two Handed Melee Weapon) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 11410, 36596, 63679 |
| 6923 | 雙手武器：傷害 (Two Handed Damage) | 持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件 | 1087, 30123 |
| 9164 | 雙手武器：傷害 (Two Handed Damage) | 持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件 | 25513, 51825 |
| 14997 | 雙手武器：傷害 (Two Handed Damage) | 持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件 | 28370, 47856 |
| 26092 | 雙手武器：傷害 (Two Handed Damage) | 持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件 | 30123, 52392 |
| 29997 | 雙手武器：傷害 (Two Handed Damage) | 增加10%雙手近戰武器傷害〔套用數值〕 (10% increased Damage with Two Handed Melee Weapons) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 1509, 2594, 30636, 58815 |
| 30123 | 雙手武器：傷害 (Two Handed Damage) | 持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件 | 6923, 26092, 64939 |
| 30636 | 雙手武器：傷害 (Two Handed Damage) | 增加10%雙手近戰武器傷害〔套用數值〕 (10% increased Damage with Two Handed Melee Weapons) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 29997, 57292 |
| 32561 | 雙手武器：傷害 (Two Handed Damage) | 持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件 | 47856, 51825 |
| 34210 | 雙手武器：傷害 (Two Handed Damage) | 持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件 | 16725, 64939 |
| 37084 | 雙手武器：傷害 (Two Handed Damage) | 增加10%雙手近戰武器傷害〔套用數值〕 (10% increased Damage with Two Handed Melee Weapons) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 10048, 57292, 58815 |
| 47856 | 雙手武器：傷害 (Two Handed Damage) | 持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件 | 14997, 32561 |
| 51825 | 雙手武器：傷害 (Two Handed Damage) | 持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件 | 9164, 13708, 32561, 47363 |
| 57292 | 雙手武器：傷害 (Two Handed Damage) | 增加10%雙手近戰武器傷害〔套用數值〕 (10% increased Damage with Two Handed Melee Weapons) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 30636, 37084 |
| 58815 | 雙手武器：傷害 (Two Handed Damage) | 增加10%雙手近戰武器傷害〔套用數值〕 (10% increased Damage with Two Handed Melee Weapons) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 29997, 37084, 37258 |
| 64312 | 雙手武器：傷害 (Two Handed Damage) | 持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件 | 23861, 54886, 63451 |
| 64939 | 雙手武器：傷害 (Two Handed Damage) | 持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件 | 30123, 34210 |
| 23861 | 雙手武器傷害和暈眩 (Two Handed Damage and Stun) | 10% increased Stun Buildup〔繁中待核對〕<br>持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 56997, 64312 |
| 54886 | 雙手武器傷害和暈眩 (Two Handed Damage and Stun) | 10% increased Stun Buildup〔繁中待核對〕<br>持雙手武器時增加 10% 傷害 (10% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 56997, 64312 |
| 50040 | Warcry Area of Effect〔繁中待核對〕 | 戰吼技能增加10% 範圍效果〔套用數值〕 (Warcry Skills have 10% increased Area of Effect) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 14865, 61308 |
| 61308 | Warcry Area of Effect〔繁中待核對〕 | 戰吼技能增加10% 範圍效果〔套用數值〕 (Warcry Skills have 10% increased Area of Effect) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 4846, 50040 |
| 4015 | 戰吼冷卻時間 (Warcry Cooldown) | 增加 10% 戰吼冷卻恢復率 (10% increased Warcry Cooldown Recovery Rate) | 主題 生命與回復、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 8600, 59466 |
| 9750 | 戰吼冷卻時間 (Warcry Cooldown) | 增加 10% 戰吼冷卻恢復率 (10% increased Warcry Cooldown Recovery Rate) | 主題 生命與回復、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 1169, 63979 |
| 47429 | 戰吼冷卻時間 (Warcry Cooldown) | 增加 10% 戰吼冷卻恢復率 (10% increased Warcry Cooldown Recovery Rate) | 主題 生命與回復、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 8600, 37226 |
| 63979 | 戰吼冷卻時間 (Warcry Cooldown) | 增加 10% 戰吼冷卻恢復率 (10% increased Warcry Cooldown Recovery Rate) | 主題 生命與回復、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 9750, 17999 |
| 17999 | 戰吼冷卻和速度 (Warcry Cooldown and Speed) | 增加8% 戰吼施放速度〔套用數值〕 (8% increased Warcry Speed)<br>增加6% 戰吼冷卻時間恢復率〔套用數值〕 (6% increased Warcry Cooldown Recovery Rate) | 主題 生命與回復、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 42026, 51561, 63979 |
| 9528 | 戰吼冷卻速度 (Warcry Cooldown Speed) | 增加 10% 戰吼冷卻恢復率 (10% increased Warcry Cooldown Recovery Rate) | 主題 生命與回復、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 38053, 62200 |
| 38130 | 戰吼冷卻速度 (Warcry Cooldown Speed) | 增加 10% 戰吼冷卻恢復率 (10% increased Warcry Cooldown Recovery Rate) | 主題 生命與回復、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 53194, 57703, 62216 |
| 53194 | 戰吼冷卻速度 (Warcry Cooldown Speed) | 增加 10% 戰吼冷卻恢復率 (10% increased Warcry Cooldown Recovery Rate) | 主題 生命與回復、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 35876, 38130 |
| 62200 | 戰吼冷卻速度 (Warcry Cooldown Speed) | 增加 10% 戰吼冷卻恢復率 (10% increased Warcry Cooldown Recovery Rate) | 主題 生命與回復、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 8460, 9528, 29762 |
| 47722 | 戰吼傷害 (Warcry Damage) | 增加16%戰吼傷害〔套用數值〕 (16% increased Damage with Warcries) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 6514, 51832 |
| 51832 | 戰吼傷害 (Warcry Damage) | 增加16%戰吼傷害〔套用數值〕 (16% increased Damage with Warcries) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 3988, 12418, 47722 |
| 4846 | Warcry Duration〔繁中待核對〕 | 增加 10% 戰吼持續時間 (10% increased Warcry Duration) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 46092, 58109, 61308 |
| 46092 | Warcry Duration〔繁中待核對〕 | 增加 10% 戰吼持續時間 (10% increased Warcry Duration) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 4846, 14865 |
| 27540 | 戰吼計算強度 (Warcry Power Counted) | 增加 10% 戰吼計算的總強度 (10% increased total Power counted by Warcries) | 主題 詛咒、印記、捷與戰吼 | 35876, 62973 |
| 62973 | 戰吼計算強度 (Warcry Power Counted) | 增加 10% 戰吼計算的總強度 (10% increased total Power counted by Warcries) | 主題 詛咒、印記、捷與戰吼 | 26070, 27540 |
| 25014 | 戰吼速度 (Warcry Speed) | 增加16% 戰吼施放速度〔套用數值〕 (16% increased Warcry Speed) | 主題 詛咒、印記、捷與戰吼 | 50228, 51821, 62360 |
| 28564 | 戰吼速度 (Warcry Speed) | 增加16% 戰吼施放速度〔套用數值〕 (16% increased Warcry Speed) | 主題 詛咒、印記、捷與戰吼 | 8460, 38053, 38707, 40328 |
| 37226 | 戰吼速度 (Warcry Speed) | 增加16% 戰吼施放速度〔套用數值〕 (16% increased Warcry Speed) | 主題 詛咒、印記、捷與戰吼 | 9187, 47429 |
| 40328 | 戰吼速度 (Warcry Speed) | 增加16% 戰吼施放速度〔套用數值〕 (16% increased Warcry Speed) | 主題 詛咒、印記、捷與戰吼 | 28564, 29762 |
| 42026 | 戰吼速度 (Warcry Speed) | 增加16% 戰吼施放速度〔套用數值〕 (16% increased Warcry Speed) | 主題 詛咒、印記、捷與戰吼 | 17999, 63813 |
| 63813 | 戰吼速度 (Warcry Speed) | 增加16% 戰吼施放速度〔套用數值〕 (16% increased Warcry Speed) | 主題 詛咒、印記、捷與戰吼 | 1169, 42026 |
| 26762 | 凋零效果 (Withered Effect) | 增加10%凋零幅度〔套用數值〕 (10% increased Withered Magnitude) | — | 35380, 58022 |
| 35380 | 凋零效果 (Withered Effect) | 增加10%凋零幅度〔套用數值〕 (10% increased Withered Magnitude) | — | 26762, 44373 |

## 昇華小天賦（217）

| 節點 ID | 名稱 | 詞綴 | 昇華／選項／附註 | 相鄰節點 ID |
| --- | --- | --- | --- | --- |
| 528 | 命中 (Accuracy) | 增加12%命中值〔套用數值〕 (12% increased Accuracy Rating) | 亞馬遜 (Amazon)<br>主題 攻擊、武器與投射物 | 9294, 41008 |
| 46071 | 命中 (Accuracy) | 增加12%命中值〔套用數值〕 (12% increased Accuracy Rating) | 亞馬遜 (Amazon)<br>主題 攻擊、武器與投射物 | 9294, 41736 |
| 36643 | 額外暴擊球機率 (Additional Power Charge Chance) | 當你獲得一顆暴擊球時，有10% 機率獲得一顆額外的暴擊球〔套用數值〕 (10% chance when you gain a Power Charge to gain an additional Power Charge) | 武聖 (Martial Artist)<br>主題 藥劑、護符與資源層數 | 1739, 11495 |
| 30998 | Ambush Damage〔繁中待核對〕 | 20% increased Damage with Ambushing Skills〔繁中待核對〕 | 刺客 (Assassin)<br>主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 19530, 63282 |
| 20830 | 影響範圍 (Area of Effect) | 增加 8% 範圍效果 (8% increased Area of Effect) | 女巫獵人 (Witchhunter)<br>主題 冷卻、範圍、持續時間與觸發 | 7120, 37078 |
| 34081 | 影響範圍 (Area of Effect) | 增加 8% 範圍效果 (8% increased Area of Effect) | 武聖 (Martial Artist)<br>主題 冷卻、範圍、持續時間與觸發 | 11495, 19370 |
| 50219 | 影響範圍 (Area of Effect) | 增加 8% 範圍效果 (8% increased Area of Effect) | 時空幻術師 (Chronomancer)<br>主題 冷卻、範圍、持續時間與觸發 | 22147, 42035 |
| 56783 | 影響範圍 (Area of Effect) | 增加 8% 範圍效果 (8% increased Area of Effect) | 瓦拉什塔門徒 (Disciple of Varashta)<br>主題 冷卻、範圍、持續時間與觸發 | 8305, 36891 |
| 57449 | 影響範圍 (Area of Effect) | 增加 8% 範圍效果 (8% increased Area of Effect) | 武聖 (Martial Artist)<br>主題 冷卻、範圍、持續時間與觸發 | 17356, 19370 |
| 18585 | 護甲 (Armour) | 增加20%[Armour\|護甲值] (20% increased Armour) | 戰爭使者 (Warbringer)<br>主題 防禦、抗性與承傷 | 6127, 33812 |
| 29323 | 護甲 (Armour) | 增加20%[Armour\|護甲值] (20% increased Armour) | 泰坦 (Titan)<br>主題 防禦、抗性與承傷 | 24807, 32534 |
| 1276 | 護甲和閃避 (Armour and Evasion) | 增加15% 護甲值和閃避值〔套用數值〕 (15% increased Armour and Evasion Rating) | Master at Arms<br>主題 防禦、抗性與承傷 | 30726, 57008 |
| 30151 | 護甲和閃避 (Armour and Evasion) | 增加15% 護甲值和閃避值〔套用數值〕 (15% increased Armour and Evasion Rating) | 智勇軍師 (Tactician)<br>主題 防禦、抗性與承傷 | 32637, 44371 |
| 34501 | 護甲和閃避 (Armour and Evasion) | 增加15% 護甲值和閃避值〔套用數值〕 (15% increased Armour and Evasion Rating) | 女巫獵人 (Witchhunter)<br>主題 防禦、抗性與承傷 | 6935, 38601 |
| 45394 | 護甲和閃避 (Armour and Evasion) | 增加15% 護甲值和閃避值〔套用數值〕 (15% increased Armour and Evasion Rating) | Master at Arms<br>主題 防禦、抗性與承傷 | 30726, 62386 |
| 54892 | 護甲和閃避 (Armour and Evasion) | 增加15% 護甲值和閃避值〔套用數值〕 (15% increased Armour and Evasion Rating) | 智勇軍師 (Tactician)<br>主題 防禦、抗性與承傷 | 36252, 44371 |
| 55891 | 護甲和閃避 (Armour and Evasion) | 增加15% 護甲值和閃避值〔套用數值〕 (15% increased Armour and Evasion Rating) | Knight<br>主題 防禦、抗性與承傷 | 39210, 39383 |
| 60122 | 護甲和閃避 (Armour and Evasion) | 增加15% 護甲值和閃避值〔套用數值〕 (15% increased Armour and Evasion Rating) | Knight<br>主題 防禦、抗性與承傷 | 14460, 39210 |
| 61897 | 護甲和閃避 (Armour and Evasion) | 增加15% 護甲值和閃避值〔套用數值〕 (15% increased Armour and Evasion Rating) | 女巫獵人 (Witchhunter)<br>主題 防禦、抗性與承傷 | 7120, 38601 |
| 38769 | 護甲破壞 (Armour Break) | 增加25%護甲值破壞〔套用數值〕 (Break 25% increased Armour) | 戰爭使者 (Warbringer)<br>主題 防禦、抗性與承傷 | 33812, 58704 |
| 49380 | 護甲破壞 (Armour Break) | 增加25%護甲值破壞〔套用數值〕 (Break 25% increased Armour) | 戰爭使者 (Warbringer)<br>主題 防禦、抗性與承傷 | 36659, 58704 |
| 27144 | 攻擊傷害 (Attack Damage) | 增加15%攻擊傷害〔套用數值〕 (15% increased Attack Damage) | Master at Arms<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 30726, 34566 |
| 42459 | 攻擊速度 (Attack Speed) | 增加 4% 攻擊速度 (4% increased Attack Speed) | Master at Arms<br>主題 移動、攻速與施法速度、攻擊、武器與投射物 | 635, 62386 |
| 53280 | 攻擊速度 (Attack Speed) | 增加 4% 攻擊速度 (4% increased Attack Speed) | 武聖 (Martial Artist)<br>主題 移動、攻速與施法速度、攻擊、武器與投射物 | 11495, 41751 |
| 65228 | 攻擊速度 (Attack Speed) | 增加 4% 攻擊速度 (4% increased Attack Speed) | 武聖 (Martial Artist)<br>主題 移動、攻速與施法速度、攻擊、武器與投射物 | 41751, 61586 |
| 1442 | 能力 (Attributes) | 增加3% 能力值〔套用數值〕 (3% increased Attributes) | 古靈軍團 (Gemling Legionnaire)<br>主題 屬性與門檻 | 53108, 55536 |
| 3223 | 能力 (Attributes) | 增加3% 能力值〔套用數值〕 (3% increased Attributes) | 儀式行者 (Ritualist)<br>主題 屬性與門檻 | 7068, 34785 |
| 20437 | 能力 (Attributes) | +5 to all Attributes〔繁中待核對〕 | 武聖 (Martial Artist)<br>主題 屬性與門檻 | 11495, 39552 |
| 36822 | 能力 (Attributes) | 增加3% 能力值〔套用數值〕 (3% increased Attributes) | 古靈軍團 (Gemling Legionnaire)<br>主題 屬性與門檻 | 53108, 58591 |
| 30474 | 鬥旗範圍 (Banner Area) | 鬥旗技能增加15% 範圍效果〔套用數值〕 (Banner Skills have 15% increased Area of Effect) | Knight<br>主題 冷卻、範圍、持續時間與觸發 | 36189, 52121 |
| 42845 | 鬥旗範圍 (Banner Area) | 鬥旗技能增加16% 範圍效果〔套用數值〕 (Banner Skills have 16% increased Area of Effect) | 智勇軍師 (Tactician)<br>主題 冷卻、範圍、持續時間與觸發 | 10371, 15044 |
| 3731 | 鬥旗持續時間 (Banner Duration) | 鬥旗技能增加25% 持續時間〔套用數值〕 (Banner Skills have 25% increased Duration) | Knight<br>主題 冷卻、範圍、持續時間與觸發 | 36189, 39383 |
| 1894 | 致盲效果 (Blind Effect) | 增加 15% 致盲效果 (15% increased Blind Effect) | Infiltrator | 27091, 45406 |
| 19198 | 格擋 (Block) | 增加8%格擋機率〔套用數值〕 (8% increased Block chance) | Knight<br>主題 防禦、抗性與承傷 | 39383, 60095 |
| 10072 | 格擋機率 (Block Chance) | 增加8%格擋機率〔套用數值〕 (8% increased Block chance) | 戰爭使者 (Warbringer)<br>主題 防禦、抗性與承傷 | 23005, 52068 |
| 25935 | 格擋機率 (Block Chance) | 增加8%格擋機率〔套用數值〕 (8% increased Block chance) | 戰爭使者 (Warbringer)<br>主題 防禦、抗性與承傷 | 23005, 33812 |
| 18678 | 增益效果失效速度 (Buff Expiry Rate) | 你身上的增益效果減緩10% 失效〔套用數值〕 (Buffs on you expire 10% slower) | 時空幻術師 (Chronomancer) | 22147, 28153 |
| 63002 | 增益效果失效速度 (Buff Expiry Rate) | 你身上的增益效果減緩10% 失效〔套用數值〕 (Buffs on you expire 10% slower) | 時空幻術師 (Chronomancer) | 26638, 28153 |
| 35880 | 施法速度 (Cast Speed) | 增加4%施法速度 (4% increased Cast Speed) | 瓦拉什塔門徒 (Disciple of Varashta)<br>主題 移動、攻速與施法速度 | 8305, 20701 |
| 54194 | 施法速度 (Cast Speed) | 增加6%施法速度 (6% increased Cast Speed) | 時空幻術師 (Chronomancer)<br>主題 移動、攻速與施法速度 | 10987, 22147 |
| 32771 | 混沌傷害 (Chaos Damage) | 增加11%混沌傷害〔套用數值〕 (11% increased Chaos Damage) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 74, 34817 |
| 47344 | 混沌傷害 (Chaos Damage) | 增加11%混沌傷害〔套用數值〕 (11% increased Chaos Damage) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 3781, 50098 |
| 60251 | 混沌傷害 (Chaos Damage) | 增加11%混沌傷害〔套用數值〕 (11% increased Chaos Damage) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 34567, 34817, 59759 |
| 24475 | 混沌抗性 (Chaos Resistance) | +7% 混沌抗性 (+7% to Chaos Resistance) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 防禦、抗性與承傷、法術、元素與穿透 | 74, 59759 |
| 37972 | 護符充能 (Charm Charges) | 增加15% 護符充能獲取〔套用數值〕 (15% increased Charm Charges gained) | 儀式行者 (Ritualist)<br>主題 藥劑、護符與資源層數 | 4891, 18280 |
| 60859 | 護符充能 (Charm Charges) | 增加15% 護符充能獲取〔套用數值〕 (15% increased Charm Charges gained) | 儀式行者 (Ritualist)<br>主題 藥劑、護符與資源層數 | 4891, 36365 |
| 13673 | 冰緩持續時間 (Chill Duration) | 敵人被冰緩的持續時間延長25%〔套用數值〕 (25% increased Chill Duration on Enemies) | 風暴編織者 (Stormweaver)<br>主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 40721, 61985 |
| 29398 | 冰緩持續時間 (Chill Duration) | 敵人被冰緩的持續時間延長25%〔套用數值〕 (25% increased Chill Duration on Enemies) | 風暴編織者 (Stormweaver)<br>主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 18849, 61985 |
| 25434 | 冰緩效果 (Chill Effect) | 增加15%你所施加之[Chill\|冰緩]的[BuffMagnitude\|幅度] (15% increased Magnitude of Chill you inflict) | 祈靈者 (Invoker)<br>主題 中毒、流血與其他異常 | 9994, 23587 |
| 15395 | 盟友傷害 (Companion Damage) | 增加15%盟友造成的傷害〔套用數值〕 (Companions deal 15% increased Damage) | Knight<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 39383, 52006 |
| 45228 | 盟友生命和範圍 (Companion Life and Area) | 增加10%盟友的範圍效果〔套用數值〕 (Companions have 10% increased Area of Effect)<br>增加15%盟友的最大生命〔套用數值〕 (Companions have 15% increased maximum Life) | 靈魂行者 (Spirit Walker)<br>主題 生命與回復、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 39887, 63493 |
| 1579 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加6% 冷卻恢復速度〔套用數值〕 (6% increased Cooldown Recovery Rate) | 時空幻術師 (Chronomancer)<br>主題 生命與回復、冷卻、範圍、持續時間與觸發 | 3605, 22147 |
| 25172 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加6% 冷卻恢復速度〔套用數值〕 (6% increased Cooldown Recovery Rate) | 女巫獵人 (Witchhunter)<br>主題 生命與回復、冷卻、範圍、持續時間與觸發 | 3704, 7120 |
| 32559 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加6% 冷卻恢復速度〔套用數值〕 (6% increased Cooldown Recovery Rate) | 女巫獵人 (Witchhunter)<br>主題 生命與回復、冷卻、範圍、持續時間與觸發 | 3704, 46535 |
| 32856 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加6% 冷卻恢復速度〔套用數值〕 (6% increased Cooldown Recovery Rate) | 時空幻術師 (Chronomancer)<br>主題 生命與回復、冷卻、範圍、持續時間與觸發 | 3605, 58747 |
| 36668 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加8% 冷卻恢復速度〔套用數值〕 (8% increased Cooldown Recovery Rate) | Infiltrator<br>主題 生命與回復、冷卻、範圍、持續時間與觸發 | 45406, 58418 |
| 51737 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加6% 冷卻恢復速度〔套用數值〕 (6% increased Cooldown Recovery Rate) | 女巫獵人 (Witchhunter)<br>主題 生命與回復、冷卻、範圍、持續時間與觸發 | 7120, 8272 |
| 63484 | 冷卻時間恢復率 (Cooldown Recovery Rate) | 增加6% 冷卻恢復速度〔套用數值〕 (6% increased Cooldown Recovery Rate) | 獄火師 (Infernalist)<br>主題 生命與回復、冷卻、範圍、持續時間與觸發 | 18158, 32699 |
| 44357 | 暴擊傷害 (Critical Damage) | 增加20%暴擊傷害加成〔套用數值〕 (20% increased Critical Damage Bonus) | 祈靈者 (Invoker)<br>主題 暴擊與傷害條件 | 9994, 63713 |
| 57181 | 暴擊傷害 (Critical Damage) | 增加20%暴擊傷害加成〔套用數值〕 (20% increased Critical Damage Bonus) | 祈靈者 (Invoker)<br>主題 暴擊與傷害條件 | 52448, 63713 |
| 25092 | 對你的暴擊傷害加成 (Critical Damage Bonus on You) | 對你的擎中减少12% 暴擎傷害加成〔套用數值〕 (Hits against you have 12% reduced Critical Damage Bonus) | 先知 (Oracle)<br>主題 暴擊與傷害條件 | 34313, 42761 |
| 378 | 暴擊機率 (Critical Hit Chance) | 增加12% 暴擊率〔套用數值〕 (12% increased Critical Hit Chance) | 先知 (Oracle)<br>主題 暴擊與傷害條件 | 34313, 55135 |
| 49159 | Critical Hits against Unique Targets〔繁中待核對〕 | 20% increased Critical Damage Bonus against Unique Enemies〔繁中待核對〕 | 刺客 (Assassin)<br>主題 暴擊與傷害條件 | 5162, 12799 |
| 8611 | 詛咒範圍 (Curse Area) | 增加15%詛咒效果範圍〔套用數值〕 (15% increased Area of Effect of Curses) | 巫妖 (Lich)<br>["Abyssal Lich"]：詛咒範圍 (Curse Area)／增加15%詛咒效果範圍〔套用數值〕 (15% increased Area of Effect of Curses)<br>旗標 isSwitchable<br>主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 59, 23352 |
| 62797 | 詛咒範圍 (Curse Area) | 增加15%詛咒效果範圍〔套用數值〕 (15% increased Area of Effect of Curses) | 巫妖 (Lich)<br>["Abyssal Lich"]：詛咒範圍 (Curse Area)／增加15%詛咒效果範圍〔套用數值〕 (15% increased Area of Effect of Curses)<br>旗標 isSwitchable<br>主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 23352, 23710 |
| 30071 | 詛咒效果 (Curse Effect) | 增加6% 詛咒幅度〔套用數值〕 (6% increased Curse Magnitudes) | 血法師 (Blood Mage)<br>主題 詛咒、印記、捷與戰吼 | 8415, 27667 |
| 43404 | Damage against Unique Targets〔繁中待核對〕 | 增加20%對傳奇敵人的擊中傷害〔套用數值〕 (20% increased damage with Hits against Unique enemies) | 刺客 (Assassin)<br>主題 暴擊與傷害條件 | 1053, 5162 |
| 25885 | 額外混沌傷害 (Damage as Chaos) | 獲得相當於傷害4% 的額外混沌傷害〔套用數值〕 (Gain 4% of Damage as Extra Chaos Damage) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 74, 31116 |
| 40719 | 對貧血狀態的敵人造成的傷害 (Damage vs Low Life Enemies) | 對貧血的敵人增加35% 擊中傷害〔套用數值〕 (35% increased Damage with Hits against Enemies that are on Low Life) | 女巫獵人 (Witchhunter)<br>主題 生命與回復、暴擊與傷害條件 | 17646, 61973 |
| 43131 | 對貧血狀態的敵人造成的傷害 (Damage vs Low Life Enemies) | 對貧血的敵人增加35% 擊中傷害〔套用數值〕 (35% increased Damage with Hits against Enemies that are on Low Life) | 女巫獵人 (Witchhunter)<br>主題 生命與回復、暴擊與傷害條件 | 7120, 61973 |
| 10414 | Darkness Effect〔繁中待核對〕 | Skills that consume Darkness count as consuming 8% increased amount of Darkness〔繁中待核對〕 | 刺客 (Assassin)<br>主題 藥劑、護符與資源層數 | 5162, 19530 |
| 33824 | 天賦點 (Defences) | 增加10%護甲值、閃避和能量護盾〔套用數值〕 (10% increased Armour, Evasion and Energy Shield) | 薩滿 (Shaman)<br>主題 防禦、抗性與承傷 | 35535, 42253 |
| 30803 | 引爆器範圍 (Detonator Area) | 引爆器技能增加10% 效果範圍〔套用數值〕 (Detonator skills have 10% increased Area of Effect) | Infiltrator<br>主題 冷卻、範圍、持續時間與觸發 | 45406, 52001 |
| 19233 | 元素傷害 (Elemental Damage) | 增加 12% 元素傷害 (12% increased Elemental Damage) | 亞馬遜 (Amazon)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 7979, 42441 |
| 26063 | 元素傷害 (Elemental Damage) | 增加 12% 元素傷害 (12% increased Elemental Damage) | 薩滿 (Shaman)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 28745, 62523 |
| 28022 | 元素傷害 (Elemental Damage) | 增加 12% 元素傷害 (12% increased Elemental Damage) | 薩滿 (Shaman)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 35535, 62523 |
| 29133 | 元素傷害 (Elemental Damage) | 增加 12% 元素傷害 (12% increased Elemental Damage) | 祈靈者 (Invoker)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 23587, 64031 |
| 55611 | 元素傷害 (Elemental Damage) | 增加 12% 元素傷害 (12% increased Elemental Damage) | 祈靈者 (Invoker)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 7621, 64031 |
| 60662 | 元素傷害 (Elemental Damage) | 增加 12% 元素傷害 (12% increased Elemental Damage) | 亞馬遜 (Amazon)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 7979, 41736 |
| 46654 | 元素抗性 (Elemental Resistances) | +3% 全部元素抗性 (+3% to all Elemental Resistances) | 薩滿 (Shaman)<br>主題 法術、元素與穿透 | 58646, 61983 |
| 61722 | 元素抗性 (Elemental Resistances) | +3% 全部元素抗性 (+3% to all Elemental Resistances) | 薩滿 (Shaman)<br>主題 法術、元素與穿透 | 35535, 58646 |
| 30265 | 能量護盾 (Energy Shield) | 增加 20% 最大能量護盾 (20% increased maximum Energy Shield) | 瓦拉什塔門徒 (Disciple of Varashta)<br>主題 防禦、抗性與承傷 | 8305, 46091 |
| 39241 | 能量護盾 (Energy Shield) | 增加 20% 最大能量護盾 (20% increased maximum Energy Shield) | 巫妖 (Lich)<br>["Abyssal Lich"]：能量護盾 (Energy Shield)／增加 20% 最大能量護盾 (20% increased maximum Energy Shield)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 23710, 58932 |
| 58751 | 能量護盾 (Energy Shield) | 增加 20% 最大能量護盾 (20% increased maximum Energy Shield) | 巫妖 (Lich)<br>["Abyssal Lich"]：能量護盾 (Energy Shield)／增加 20% 最大能量護盾 (20% increased maximum Energy Shield)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 17788, 23710 |
| 64223 | 能量護盾 (Energy Shield) | 增加 20% 最大能量護盾 (20% increased maximum Energy Shield) | 瓦拉什塔門徒 (Disciple of Varashta)<br>主題 防禦、抗性與承傷 | 46091, 56857 |
| 2995 | 消耗暴擊球的能量護盾 (Energy Shield if Consumed Power Charge) | 如果你近期消耗了一顆暴擊球，增加30%最大能量護盾〔套用數值〕 (30% increased maximum Energy Shield if you've consumed a Power Charge Recently) | 巫妖 (Lich)<br>["Abyssal Lich"]：消耗暴擊球的能量護盾 (Energy Shield if Consumed Power Charge)／如果你近期消耗了一顆暴擊球，增加30%最大能量護盾〔套用數值〕 (30% increased maximum Energy Shield if you've consumed a Power Charge Recently)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、暴擊與傷害條件、藥劑、護符與資源層數 | 2516, 23710 |
| 27686 | 能量護盾充能率 (Energy Shield Recharge Rate) | 增加20% 能量護盾充能率〔套用數值〕 (20% increased Energy Shield Recharge Rate) | 祈靈者 (Invoker)<br>主題 防禦、抗性與承傷 | 9994, 12876 |
| 6109 | 閃避 (Evasion) | 增加 20% 閃避值 (20% increased Evasion Rating) | 亞馬遜 (Amazon)<br>主題 防禦、抗性與承傷 | 41736, 63254 |
| 16100 | 閃避 (Evasion) | 增加 20% 閃避值 (20% increased Evasion Rating) | 祈靈者 (Invoker)<br>主題 防禦、抗性與承傷 | 8143, 65173 |
| 39292 | 閃避 (Evasion) | 增加 20% 閃避值 (20% increased Evasion Rating) | 追獵者 (Pathfinder)<br>主題 防禦、抗性與承傷 | 40, 1583 |
| 23415 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 15% 閃避值 (15% increased Evasion Rating)<br>增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 祈靈者 (Invoker)<br>主題 防禦、抗性與承傷 | 8143, 9994 |
| 52295 | 閃避和能量護盾 (Evasion and Energy Shield) | 增加 15% 閃避值 (15% increased Evasion Rating)<br>增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield) | 武聖 (Martial Artist)<br>主題 防禦、抗性與承傷 | 11495, 39595 |
| 5386 | 火焰傷害 (Fire Damage) | 增加 20% 火焰傷害 (20% increased Fire Damage) | 奇塔弗工匠 (Smith of Kitava)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 5852, 22541 |
| 14960 | 火焰抗性 (Fire Resistance) | +8% 火焰抗性 (+8% to Fire Resistance) | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、法術、元素與穿透 | 5852, 57959 |
| 63401 | 火焰抗性 (Fire Resistance) | +8% 火焰抗性 (+8% to Fire Resistance) | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、法術、元素與穿透 | 48537, 57959 |
| 1855 | 藥劑回復 (Flask Recovery) | 增加20%藥劑的生命和魔力恢復〔套用數值〕 (20% increased Life and Mana Recovery from Flasks) | 薩滿 (Shaman)<br>主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 16204, 35535 |
| 5563 | 藥劑回復 (Flask Recovery) | 增加20%藥劑的生命和魔力恢復〔套用數值〕 (20% increased Life and Mana Recovery from Flasks) | 亞馬遜 (Amazon)<br>主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 41736, 47312 |
| 24295 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加25%狂怒球持續時間〔套用數值〕 (25% increased Frenzy Charge Duration) | 銳眼 (Deadeye)<br>主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 37336, 46990 |
| 35801 | 狂怒球持續時間 (Frenzy Charge Duration) | 增加25%狂怒球持續時間〔套用數值〕 (25% increased Frenzy Charge Duration) | 銳眼 (Deadeye)<br>主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 23508, 37336 |
| 60949 | 產生榮耀 (Glory Generation) | Skills which require Glory generate 1 Glory every 2 seconds〔繁中待核對〕 | Knight<br>主題 藥劑、護符與資源層數 | 7040, 39383 |
| 62406 | 產生榮耀 (Glory Generation) | Skills which require Glory generate 1 Glory every 2 seconds〔繁中待核對〕 | Knight<br>主題 藥劑、護符與資源層數 | 7040, 52121 |
| 43555 | 危險傷害 (Hazard Damage) | 增加20%危險的傷害〔套用數值〕 (20% increased Hazard Damage) | Infiltrator<br>主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 38263, 42151 |
| 56451 | 危險傷害 (Hazard Damage) | 增加20%危險的傷害〔套用數值〕 (20% increased Hazard Damage) | Infiltrator<br>主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 38263, 45406 |
| 37604 | 禁錮累積 (Immobilisation Buildup) | 增加20%禁錮累積〔套用數值〕 (20% increased Immobilisation Buildup) | 武聖 (Martial Artist) | 11495, 51546 |
| 56505 | 禁錮累積 (Immobilisation Buildup) | 增加20%禁錮累積〔套用數值〕 (20% increased Immobilisation Buildup) | 先知 (Oracle) | 4197, 42761 |
| 4991 | 穿刺效果 (Impale Effect) | 增加15% 穿刺幅度〔套用數值〕 (15% increased Impale Magnitude) | Infiltrator<br>主題 攻擊、武器與投射物 | 29322, 45406 |
| 37563 | 穿刺效果 (Impale Effect) | 增加15% 穿刺幅度〔套用數值〕 (15% increased Impale Magnitude) | Infiltrator<br>主題 攻擊、武器與投射物 | 29322, 42151 |
| 36788 | 偷取 (Leech) | 增加11%生命偷取量〔套用數值〕 (11% increased amount of Life Leeched)<br>增加11%魔力偷取量〔套用數值〕 (11% increased amount of Mana Leeched) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 生命與回復、魔力、精魂與成本 | 74, 25781 |
| 3165 | 生命 (Life) | 增加 3% 最大生命 (3% increased maximum Life) | 血法師 (Blood Mage)<br>主題 生命與回復 | 8415, 56162 |
| 7793 | 生命 (Life) | 增加 3% 最大生命 (3% increased maximum Life) | 獄火師 (Infernalist)<br>主題 生命與回復 | 18348, 32699 |
| 8854 | 生命 (Life) | 增加 3% 最大生命 (3% increased maximum Life) | 獄火師 (Infernalist)<br>主題 生命與回復 | 18348, 46644 |
| 19482 | 生命 (Life) | 增加 3% 最大生命 (3% increased maximum Life) | 獄火師 (Infernalist)<br>主題 生命與回復 | 18348, 36564 |
| 33141 | 生命 (Life) | 增加 3% 最大生命 (3% increased maximum Life) | 巫妖 (Lich)<br>["Abyssal Lich"]：生命 (Life)／增加 3% 最大生命 (3% increased maximum Life)<br>旗標 isSwitchable<br>主題 生命與回復 | 23710, 33570 |
| 36696 | 生命 (Life) | 增加 3% 最大生命 (3% increased maximum Life) | 巫妖 (Lich)<br>["Abyssal Lich"]：生命 (Life)／增加 3% 最大生命 (3% increased maximum Life)<br>旗標 isSwitchable<br>主題 生命與回復 | 28431, 33570 |
| 46016 | 生命 (Life) | 增加 3% 最大生命 (3% increased maximum Life) | 獄火師 (Infernalist)<br>主題 生命與回復 | 18348, 24039 |
| 50192 | 生命 (Life) | 增加 3% 最大生命 (3% increased maximum Life) | 血法師 (Blood Mage)<br>主題 生命與回復 | 31223, 56162 |
| 36460 | 擊殺時回復生命和魔力 (Life and Mana on Kill) | 擊殺時恢復 1% 生命 (Recover 1% of maximum Life on Kill)<br>擊殺時恢復 1% 魔力 (Recover 1% of maximum Mana on Kill) | 刺客 (Assassin)<br>主題 生命與回復、魔力、精魂與成本 | 12799, 29307 |
| 21284 | 生命及魔力回復率 (Life and Mana Regeneration Rate) | 增加 8% 生命回復率 (8% increased Life Regeneration rate)<br>增加 8% 魔力回復率 (8% increased Mana Regeneration Rate) | 先知 (Oracle)<br>主題 生命與回復、魔力、精魂與成本 | 30904, 42761 |
| 16 | 生命藥劑充能 (Life Flask Charges) | 增加20% 生命藥劑充能獲取〔套用數值〕 (20% increased Life Flask Charges gained) | 追獵者 (Pathfinder)<br>主題 生命與回復、藥劑、護符與資源層數 | 1583, 41619 |
| 2702 | 生命偷取 (Life Leech) | 增加12%生命偷取量〔套用數值〕 (12% increased amount of Life Leeched) | 亞馬遜 (Amazon)<br>主題 生命與回復 | 3065, 41736 |
| 48551 | 生命偷取 (Life Leech) | 增加12%生命偷取量〔套用數值〕 (12% increased amount of Life Leeched) | 血法師 (Blood Mage)<br>主題 生命與回復 | 23416, 52703 |
| 59342 | 生命偷取 (Life Leech) | 增加12%生命偷取量〔套用數值〕 (12% increased amount of Life Leeched) | 血法師 (Blood Mage)<br>主題 生命與回復 | 8415, 23416 |
| 58149 | 生命回復率 (Life Recovery Rate) | 增加 10% 生命恢復率 (10% increased Life Recovery rate) | 儀式行者 (Ritualist)<br>主題 生命與回復 | 36365, 62804 |
| 51690 | 生命回復 (Life Regeneration) | 每秒回復 0.5% 生命 (Regenerate 0.5% of maximum Life per second) | 泰坦 (Titan)<br>主題 生命與回復 | 12000, 32534 |
| 9843 | 魔力 (Mana) | 增加 3% 最大魔力 (3% increased maximum Mana) | 瓦拉什塔門徒 (Disciple of Varashta)<br>主題 魔力、精魂與成本 | 2810, 8305 |
| 20772 | 魔力 (Mana) | 增加 3% 最大魔力 (3% increased maximum Mana) | 巫妖 (Lich)<br>["Abyssal Lich"]：召喚物持續時間 (Minion Duration)／召喚生物持續時間延長 15% (15% increased Minion Duration)<br>旗標 isSwitchable<br>主題 魔力、精魂與成本、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 2877, 26085 |
| 24135 | 魔力 (Mana) | 增加 3% 最大魔力 (3% increased maximum Mana) | 獄火師 (Infernalist)<br>主題 魔力、精魂與成本 | 32699, 34419 |
| 51142 | 魔力 (Mana) | 增加 3% 最大魔力 (3% increased maximum Mana) | 巫妖 (Lich)<br>["Abyssal Lich"]：召喚物保留效用 (Minion Reservation Efficiency)／召喚物技能增加6% 保留效率〔套用數值〕 (6% increased Reservation Efficiency of Minion Skills)<br>旗標 isSwitchable<br>主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 23710, 26085 |
| 49503 | 魔力藥劑充能 (Mana Flask Charges) | 增加20% 魔力藥劑充能獲取〔套用數值〕 (20% increased Mana Flask Charges gained) | 追獵者 (Pathfinder)<br>主題 魔力、精魂與成本、藥劑、護符與資源層數 | 1583, 57141 |
| 7246 | 魔力回復 (Mana Regeneration) | 增加 12% 魔力回復率 (12% increased Mana Regeneration Rate) | 風暴編織者 (Stormweaver)<br>主題 生命與回復、魔力、精魂與成本 | 8867, 39204 |
| 64789 | 魔力回復 (Mana Regeneration) | 增加 12% 魔力回復率 (12% increased Mana Regeneration Rate) | 風暴編織者 (Stormweaver)<br>主題 生命與回復、魔力、精魂與成本 | 8867, 40721 |
| 29871 | 印記效果 (Mark Effect) | 增加12%你的印記技能效果〔套用數值〕 (12% increased Effect of your Mark Skills) | 銳眼 (Deadeye)<br>主題 詛咒、印記、捷與戰吼 | 24226, 59913 |
| 33215 | 印記效果 (Mark Effect) | 增加12%你的印記技能效果〔套用數值〕 (12% increased Effect of your Mark Skills) | 刺客 (Assassin)<br>主題 詛咒、印記、捷與戰吼 | 5162, 20159 |
| 49165 | 印記效果 (Mark Effect) | 增加12%你的印記技能效果〔套用數值〕 (12% increased Effect of your Mark Skills) | 銳眼 (Deadeye)<br>主題 詛咒、印記、捷與戰吼 | 46990, 59913 |
| 35920 | 最大盛怒 (Maximum Rage) | 增加+3最大怒氣 (+3 to Maximum Rage) | 薩滿 (Shaman)<br>主題 藥劑、護符與資源層數 | 35762, 56933 |
| 54512 | 最大盛怒 (Maximum Rage) | 增加+3最大怒氣 (+3 to Maximum Rage) | 薩滿 (Shaman)<br>主題 藥劑、護符與資源層數 | 35535, 56933 |
| 47236 | 近戰傷害 (Melee Damage) | 增加20% 近戰傷害〔套用數值〕 (20% increased Melee Damage) | 奇塔弗工匠 (Smith of Kitava)<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 5852, 60298 |
| 762 | 召喚物傷害 (Minion Damage) | 增加 20% 召喚物所造成的傷害 (Minions deal 20% increased Damage) | 智勇軍師 (Tactician)<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 1988, 36252 |
| 23880 | 召喚物傷害 (Minion Damage) | 增加 15% 召喚物所造成的傷害 (Minions deal 15% increased Damage) | 獄火師 (Infernalist)<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 13174, 32699 |
| 47442 | 召喚物傷害 (Minion Damage) | 增加 15% 召喚物所造成的傷害 (Minions deal 15% increased Damage) | 血法師 (Blood Mage)<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 8415, 65518 |
| 39470 | 召喚物生命 (Minion Life) | 召喚物增加 12% 最大生命 (Minions have 12% increased maximum Life) | 獄火師 (Infernalist)<br>主題 生命與回復、召喚、同伴、圖騰與變形 | 17754, 32699 |
| 770 | 召喚物復活速度 (Minion Revive Speed) | 召喚物的復甦速度加快10%〔套用數值〕 (Minions Revive 10% faster) | 獄火師 (Infernalist)<br>主題 召喚、同伴、圖騰與變形 | 10694, 17754 |
| 22661 | 移動速度 (Movement Speed) | 增加 3% 移動速度 (3% increased Movement Speed) | 儀式行者 (Ritualist)<br>主題 移動、攻速與施法速度 | 30233, 36365 |
| 26294 | 移動速度 (Movement Speed) | 增加 2% 移動速度 (2% increased Movement Speed) | 靈魂行者 (Spirit Walker)<br>主題 移動、攻速與施法速度 | 41401, 63493 |
| 30100 | 移動速度 (Movement Speed) | 增加 3% 移動速度 (3% increased Movement Speed) | 儀式行者 (Ritualist)<br>主題 移動、攻速與施法速度 | 30233, 38813 |
| 62702 | 移動速度 (Movement Speed) | 增加 2% 移動速度 (2% increased Movement Speed) | 靈魂行者 (Spirit Walker)<br>主題 移動、攻速與施法速度 | 27773, 41401 |
| 40007 | Movement Speed while Stealthed〔繁中待核對〕 | 4% increased Movement Speed while in Stealth〔繁中待核對〕 | 刺客 (Assassin)<br>主題 移動、攻速與施法速度、陷阱、擲彈、潛行與伏擊 | 11312, 63282 |
| 11335 | 天賦點 (Passive Point) | 賦予 1 天賦點數 (Grants 1 Passive Skill Point) | 先知 (Oracle)<br>主題 掉落、珠寶與天賦結構 | 5571, 42761 |
| 47190 | 天賦點 (Passive Point) | 賦予 1 天賦點數 (Grants 1 Passive Skill Point) | 先知 (Oracle)<br>主題 掉落、珠寶與天賦結構 | 5571, 32905 |
| 12183 | 天賦點 (Passive Points) | 賦予 1 天賦點數 (Grants 1 Passive Skill Point) | 追獵者 (Pathfinder)<br>主題 掉落、珠寶與天賦結構 | 1583, 16433 |
| 34463 | 天賦點 (Passive Points) | 賦予 1 天賦點數 (Grants 1 Passive Skill Point) | Master at Arms<br>主題 掉落、珠寶與天賦結構 | 50042, 62386 |
| 36676 | 天賦點 (Passive Points) | 賦予 1 天賦點數 (Grants 1 Passive Skill Point) | 追獵者 (Pathfinder)<br>主題 掉落、珠寶與天賦結構 | 16433, 46454 |
| 11776 | 物理傷害 (Physical Damage) | 增加15% 物理傷害〔套用數值〕 (15% increased Physical Damage) | 儀式行者 (Ritualist)<br>主題 暴擊與傷害條件 | 36365, 37046 |
| 62388 | 物理傷害 (Physical Damage) | 增加15% 物理傷害〔套用數值〕 (15% increased Physical Damage) | 血法師 (Blood Mage)<br>主題 暴擊與傷害條件 | 8415, 26282 |
| 4245 | 釘身累積 (Pin Buildup) | 增加20%釘身累積〔套用數值〕 (20% increased Pin Buildup) | 智勇軍師 (Tactician)<br>主題 中毒、流血與其他異常 | 44746, 54838 |
| 46522 | 釘身累積 (Pin Buildup) | 增加20%釘身累積〔套用數值〕 (20% increased Pin Buildup) | 智勇軍師 (Tactician)<br>主題 中毒、流血與其他異常 | 36252, 44746 |
| 42596 | 中毒傷害 (Poison Damage) | 增加12%你所施加之中毒的幅度〔套用數值〕 (12% increased Magnitude of Poison you inflict) | 刺客 (Assassin)<br>主題 暴擊與傷害條件、中毒、流血與其他異常 | 5162, 22050 |
| 14508 | 中毒效果 (Poison Effect) | 增加12%你所施加之中毒的幅度〔套用數值〕 (12% increased Magnitude of Poison you inflict) | 追獵者 (Pathfinder)<br>主題 中毒、流血與其他異常 | 1583, 29074 |
| 32560 | 存在範圍 (Presence Area) | 增加20%存在範圍的效果範圍〔套用數值〕 (20% increased Presence Area of Effect) | 智勇軍師 (Tactician)<br>主題 冷卻、範圍、持續時間與觸發 | 15044, 16249 |
| 39723 | 投射物傷害 (Projectile Damage) | 增加 12% 投射物傷害 (12% increased Projectile Damage) | 銳眼 (Deadeye)<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 5817, 46990 |
| 41085 | 投射物傷害 (Projectile Damage) | 增加 12% 投射物傷害 (12% increased Projectile Damage) | 靈魂行者 (Spirit Walker)<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 4367, 46070 |
| 62424 | 投射物傷害 (Projectile Damage) | 增加 12% 投射物傷害 (12% increased Projectile Damage) | 靈魂行者 (Spirit Walker)<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 46070, 63493 |
| 46854 | 投射物速度 (Projectile Speed) | 增加 10% 投射物速度 (10% increased Projectile Speed) | 銳眼 (Deadeye)<br>主題 攻擊、武器與投射物 | 12033, 42416 |
| 61461 | 投射物速度 (Projectile Speed) | 增加 10% 投射物速度 (10% increased Projectile Speed) | 銳眼 (Deadeye)<br>主題 攻擊、武器與投射物 | 42416, 46990 |
| 3084 | 減少能力值需求 (Reduced Attribute Requirements) | 減少4%裝備與技能寶石的能力值需求〔套用數值〕 (Equipment and Skill Gems have 4% reduced Attribute Requirements) | 古靈軍團 (Gemling Legionnaire)<br>主題 屬性與門檻 | 30996, 55536 |
| 18146 | 減少能力值需求 (Reduced Attribute Requirements) | 減少4%裝備與技能寶石的能力值需求〔套用數值〕 (Equipment and Skill Gems have 4% reduced Attribute Requirements) | 古靈軍團 (Gemling Legionnaire)<br>主題 屬性與門檻 | 30996, 57819 |
| 53762 | 減少能力值需求 (Reduced Attribute Requirements) | 減少4%裝備與技能寶石的能力值需求〔套用數值〕 (Equipment and Skill Gems have 4% reduced Attribute Requirements) | 古靈軍團 (Gemling Legionnaire)<br>主題 屬性與門檻 | 30996, 36728 |
| 25344 | Reduced Enemy Detection Range〔繁中待核對〕 | Enemies within 10 metres have 15% reduced Stealth detection range〔繁中待核對〕 | 刺客 (Assassin)<br>主題 陷阱、擲彈、潛行與伏擊 | 5162, 11312 |
| 58574 | 減少魔力 (Reduced Mana) | 減少 30% 最大魔力 (30% reduced maximum Mana) | 儀式行者 (Ritualist)<br>主題 魔力、精魂與成本 | 34785, 36365 |
| 17058 | 減少抗性 (Reduced Resistances) | -20% to all Elemental Resistances〔繁中待核對〕 | 儀式行者 (Ritualist)<br>主題 法術、元素與穿透 | 34785, 36365 |
| 42017 | 減少精魂 (Reduced Spirit) | 減少25%精魂〔套用數值〕 (25% reduced Spirit) | 儀式行者 (Ritualist)<br>主題 魔力、精魂與成本 | 34785, 36365 |
| 12488 | 痕跡距離 (Remnant Range) | 痕跡可從25% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 25% further away) | 風暴編織者 (Stormweaver)<br>主題 藥劑、護符與資源層數 | 40721, 49189 |
| 44484 | 痕跡距離 (Remnant Range) | 痕跡可從25% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 25% further away) | 風暴編織者 (Stormweaver)<br>主題 藥劑、護符與資源層數 | 40721, 42522 |
| 13317 | 符文保護 (Runic Ward) | 增加5%最大符文保護〔套用數值〕 (5% increased maximum Runic Ward) | Infiltrator<br>主題 防禦、抗性與承傷 | 15622, 45406 |
| 49902 | 符文保護 (Runic Ward) | 增加5%最大符文保護〔套用數值〕 (5% increased maximum Runic Ward) | Infiltrator<br>主題 防禦、抗性與承傷 | 15622, 42151 |
| 60377 | Shade Life〔繁中待核對〕 | Shades have 20% increased maximum Life〔繁中待核對〕 | Infiltrator<br>主題 生命與回復、陷阱、擲彈、潛行與伏擊 | 1226, 27091 |
| 21519 | 共享盟友速度 (Shared Companion Damage) | 增加10%盟友造成的傷害〔套用數值〕 (Companions deal 10% increased Damage)<br>當你的盟友位於你的存在範圍內時，增加10%傷害〔套用數值〕 (10% increased Damage while your Companion is in your Presence) | 靈魂行者 (Spirit Walker)<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 765, 62743 |
| 37769 | 共享盟友速度 (Shared Companion Damage) | 增加10%盟友造成的傷害〔套用數值〕 (Companions deal 10% increased Damage)<br>當你的盟友位於你的存在範圍內時，增加10%傷害〔套用數值〕 (10% increased Damage while your Companion is in your Presence) | 靈魂行者 (Spirit Walker)<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 62743, 63493 |
| 7998 | 感電機率 (Shock Chance) | 增加 20% 感電機率 (20% increased chance to Shock) | 風暴編織者 (Stormweaver)<br>主題 中毒、流血與其他異常 | 2857, 39640 |
| 49759 | 感電機率 (Shock Chance) | 增加 20% 感電機率 (20% increased chance to Shock) | 風暴編織者 (Stormweaver)<br>主題 中毒、流血與其他異常 | 2857, 40721 |
| 17268 | 感電效果 (Shock Effect) | 你所施加之感電的幅度增加15%〔套用數值〕 (15% increased Magnitude of Shock you inflict) | 祈靈者 (Invoker)<br>主題 中毒、流血與其他異常 | 7621, 9994 |
| 34882 | 技能寶石品質 (Skill Gem Quality) | +2% to Quality of all Skills〔繁中待核對〕 | 古靈軍團 (Gemling Legionnaire) | 11641, 55536 |
| 45248 | 技能寶石品質 (Skill Gem Quality) | +2% to Quality of all Skills〔繁中待核對〕 | 古靈軍團 (Gemling Legionnaire) | 11641, 14429 |
| 55582 | 技能寶石品質 (Skill Gem Quality) | +2% to Quality of all Skills〔繁中待核對〕 | 古靈軍團 (Gemling Legionnaire) | 11641, 60287 |
| 1347 | 技能速度 (Skill Speed) | 增加4%技能速度〔套用數值〕 (4% increased Skill Speed) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 移動、攻速與施法速度 | 74, 50098 |
| 3987 | 技能速度 (Skill Speed) | 增加4%技能速度〔套用數值〕 (4% increased Skill Speed) | 銳眼 (Deadeye)<br>主題 移動、攻速與施法速度 | 30, 46990 |
| 9798 | 技能速度 (Skill Speed) | 增加4%技能速度〔套用數值〕 (4% increased Skill Speed) | 追獵者 (Pathfinder)<br>主題 移動、攻速與施法速度 | 1583, 24868 |
| 11771 | 技能速度 (Skill Speed) | 增加4%技能速度〔套用數值〕 (4% increased Skill Speed) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 移動、攻速與施法速度 | 50098, 52395 |
| 17923 | 技能速度 (Skill Speed) | 增加4%技能速度〔套用數值〕 (4% increased Skill Speed) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 移動、攻速與施法速度 | 74, 18826 |
| 25779 | 技能速度 (Skill Speed) | 增加4%技能速度〔套用數值〕 (4% increased Skill Speed) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 移動、攻速與施法速度 | 18826, 41076 |
| 33736 | 技能速度 (Skill Speed) | 增加4%技能速度〔套用數值〕 (4% increased Skill Speed) | 追獵者 (Pathfinder)<br>主題 移動、攻速與施法速度 | 24868, 61991 |
| 35033 | 技能速度 (Skill Speed) | 增加4%技能速度〔套用數值〕 (4% increased Skill Speed) | 亞馬遜 (Amazon)<br>主題 移動、攻速與施法速度 | 41736, 55796 |
| 43095 | 技能速度 (Skill Speed) | 增加4%技能速度〔套用數值〕 (4% increased Skill Speed) | 亞馬遜 (Amazon)<br>主題 移動、攻速與施法速度 | 35187, 55796 |
| 43128 | 技能速度和範圍效果 (Skill Speed and Area of Effect) | 增加4%技能速度〔套用數值〕 (4% increased Skill Speed)<br>增加 6% 範圍效果 (6% increased Area of Effect) | 時空幻術師 (Chronomancer)<br>主題 移動、攻速與施法速度、冷卻、範圍、持續時間與觸發 | 10731, 22147 |
| 35453 | 重擊效果範圍 (Slam Area of Effect) | 重擊技能增加8% 效果範圍〔套用數值〕 (Slam Skills have 8% increased Area of Effect) | 泰坦 (Titan)<br>主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 32534, 42275 |
| 38014 | 重擊效果範圍 (Slam Area of Effect) | 重擊技能增加8% 效果範圍〔套用數值〕 (Slam Skills have 8% increased Area of Effect) | 泰坦 (Titan)<br>主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 3762, 42275 |
| 27990 | 緩速效果 (Slow Effect) | 你施加的減益效果增加6% 緩速幅度〔套用數值〕 (Debuffs you inflict have 6% increased Slow Magnitude) | 時空幻術師 (Chronomancer) | 22147, 49049 |
| 30117 | 法術暴擊率 (Spell Critical Chance) | 增加 12% 法術暴撃率 (12% increased Critical Hit Chance for Spells) | 血法師 (Blood Mage)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 8415, 26383 |
| 25618 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加20%〔套用數值〕 (20% increased Critical Spell Damage Bonus) | 風暴編織者 (Stormweaver)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 12882, 38578 |
| 65413 | 法術暴擊傷害 (Spell Critical Damage) | 暴擎法術傷害加成增加20%〔套用數值〕 (20% increased Critical Spell Damage Bonus) | 風暴編織者 (Stormweaver)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 12882, 40721 |
| 39659 | 法術傷害 (Spell Damage) | 增加 12% 法術傷害 (12% increased Spell Damage) | 先知 (Oracle)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 37782, 42761 |
| 63894 | 法術傷害 (Spell Damage) | 增加 12% 法術傷害 (12% increased Spell Damage) | 獄火師 (Infernalist)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 25239, 61267 |
| 64379 | 法術傷害 (Spell Damage) | 增加 12% 法術傷害 (12% increased Spell Damage) | 獄火師 (Infernalist)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 25239, 32699 |
| 5733 | 精魂 (Spirit) | +10 to Spirit〔繁中待核對〕 | 靈魂行者 (Spirit Walker)<br>主題 魔力、精魂與成本 | 56489, 63493 |
| 29162 | 精魂 (Spirit) | 增加8%精魂〔套用數值〕 (8% increased Spirit) | 智勇軍師 (Tactician)<br>主題 魔力、精魂與成本 | 15044, 36252 |
| 19424 | 力量 (Strength) | 增加4% 力量〔套用數值〕 (4% increased Strength) | 泰坦 (Titan)<br>主題 屬性與門檻 | 32534, 60634 |
| 20895 | 力量 (Strength) | 增加5% 力量〔套用數值〕 (5% increased Strength) | 奇塔弗工匠 (Smith of Kitava)<br>主題 屬性與門檻 | 5852, 47184 |
| 27418 | 力量 (Strength) | 增加4% 力量〔套用數值〕 (4% increased Strength) | 泰坦 (Titan)<br>主題 屬性與門檻 | 30115, 60634 |
| 13715 | 暈眩累積 (Stun Buildup) | 18% increased Stun Buildup〔繁中待核對〕 | 泰坦 (Titan)<br>主題 中毒、流血與其他異常 | 32534, 59372 |
| 56842 | 暈眩累積 (Stun Buildup) | 18% increased Stun Buildup〔繁中待核對〕 | 泰坦 (Titan)<br>主題 中毒、流血與其他異常 | 59372, 59540 |
| 15275 | 圖騰攻擊及施法速度 (Totem Cast and Attack Speed) | 圖騰所使用的法術增加 5% 施放速度 (Spells Cast by Totems have 5% increased Cast Speed)<br>圖騰所使用的攻擊增加 5% 攻擊速度 (Attacks used by Totems have 5% increased Attack Speed) | 先知 (Oracle)<br>主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 42761, 52374 |
| 12054 | 圖騰傷害 (Totem Damage) | 增加20% 圖騰傷害〔套用數值〕 (20% increased Totem Damage) | 智勇軍師 (Tactician)<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 36252, 37523 |
| 24696 | 圖騰傷害 (Totem Damage) | 增加20% 圖騰傷害〔套用數值〕 (20% increased Totem Damage) | 智勇軍師 (Tactician)<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 4086, 37523 |
| 39365 | 圖騰生命 (Totem Life) | 圖騰的生命增加 20% (20% increased Totem Life) | 戰爭使者 (Warbringer)<br>主題 生命與回復、召喚、同伴、圖騰與變形 | 33812, 39411 |
| 48682 | 圖騰生命 (Totem Life) | 圖騰的生命增加 20% (20% increased Totem Life) | 戰爭使者 (Warbringer)<br>主題 生命與回復、召喚、同伴、圖騰與變形 | 39411, 40915 |
| 13065 | 觸發法術傷害 (Triggered Spell Damage) | 觸發法術增加16% 造成的法術傷害〔套用數值〕 (Triggered Spells deal 16% increased Spell Damage) | 祈靈者 (Invoker)<br>主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 9994, 63236 |
| 1994 | 戰吼速度 (Warcry Speed) | 增加 20% 戰吼施放速度 (20% increased Warcry Speed) | 戰爭使者 (Warbringer)<br>主題 詛咒、印記、捷與戰吼 | 33812, 47097 |

## 昇華多選分項（3）

| 節點 ID | 名稱 | 詞綴 | 昇華／選項／附註 | 相鄰節點 ID |
| --- | --- | --- | --- | --- |
| 49874 | Karui Artefacts〔繁中待核對〕 | +200最大生命〔套用數值〕 (+200 to maximum Life)<br>Attacks gain added Physical damage equal to 15% of their Life Cost〔繁中待核對〕<br>Using a Mana Flask grants Guard equal to 100% of Flask's recovery amount for 4 seconds〔繁中待核對〕 | Master at Arms<br>主題 生命與回復、魔力、精魂與成本、攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 34566 |
| 37 | Maraketh Artefacts〔繁中待核對〕 | 擊中造成的冰冷傷害也會貢獻至易燃和點燃幅度 (Cold Damage from Hits also Contributes to Flammability and Ignite Magnitudes)<br>Hits from your Sand Disks inflict 1 Wind Blade〔繁中待核對〕<br>增加15% 力量〔套用數值〕 (15% increased Strength) | Master at Arms<br>主題 屬性與門檻、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 34566 |
| 1718 | Vaal Artefacts〔繁中待核對〕 | 攻擊擊中時有 10% 機率加劇目標身上的流血 (10% chance to Aggravate Bleeding on targets you Hit with Attacks)<br>Martial Weapons have 30% reduced Attribute Requirements〔繁中待核對〕<br>Life Leech recovers based on your Fire damage as well as Physical damage〔繁中待核對〕 | Master at Arms<br>主題 屬性與門檻、生命與回復、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 34566 |

## 昇華核心天賦（260）

| 節點 ID | 名稱 | 詞綴 | 昇華／選項／附註 | 相鄰節點 ID |
| --- | --- | --- | --- | --- |
| 64031 | ……而我將怒號 (...and I Shall Rage) | Grants Skill: Unbound Avatar〔繁中待核對〕 | 祈靈者 (Invoker)<br>主題 藥劑、護符與資源層數 | 29133, 55611 |
| 65173 | ……並免我於傷痛 (...and Protect me from Harm) | 來自護甲值的物理傷害減免依據你的護甲值以及閃避值總和 (Physical Damage Reduction from Armour is based on your combined Armour and Evasion Rating)<br>25% 更少閃避值〔套用數值〕 (25% less Evasion Rating) | 祈靈者 (Invoker)<br>主題 防禦、抗性與承傷、暴擊與傷害條件 | 16100 |
| 52448 | ……並驅散於長風之中 (...and Scatter Them to the Winds) | 近戰暴擊觸發元素顯現 (Trigger Elemental Expression on Melee Critical Hit)<br>Grants Skill: Elemental Expression〔繁中待核對〕 | 祈靈者 (Invoker)<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 57181 |
| 15044 | 可靠的計畫 (A Solid Plan) | 持續增益效果具有50% 更少占用〔套用數值〕 (Persistent Buffs have 50% less Reservation) | 智勇軍師 (Tactician)<br>主題 魔力、精魂與成本 | 29162, 32560, 42845 |
| 53108 | 應變能力 (Adaptive Capability) | 寶石的能力值需求可以被你最高的能力值滿足 (Attribute Requirements of Gems can be satisified by your highest Attribute) | 古靈軍團 (Gemling Legionnaire)<br>主題 屬性與門檻 | 1442, 36822 |
| 14429 | 進階奇術 (Advanced Thaumaturgy) | 寶石品質會賦予插槽中的技能一個額外效果 (Gem Quality grants Socketed Skills an additional effect) | 古靈軍團 (Gemling Legionnaire) | 45248 |
| 60298 | 千錘百鍊 (Against the Anvil) | Grants Skill: Temper Weapon〔繁中待核對〕 | 奇塔弗工匠 (Smith of Kitava)<br>主題 攻擊、武器與投射物 | 47236 |
| 18348 | 變形肉體 (Altered Flesh) | 15% 的物理傷害承受為火焰傷害〔套用數值〕 (15% of Physical Damage taken as Fire Damage)<br>20% 的閃電傷害承受為火焰傷害〔套用數值〕 (20% of Lightning Damage taken as Fire Damage)<br>所承受冰冷傷害的20% 視為火焰傷害〔套用數值〕 (20% of Cold Damage taken as Fire Damage) | 獄火師 (Infernalist)<br>主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 7793, 8854, 19482, 46016 |
| 3762 | 先祖威能 (Ancestral Empowerment) | 你自己使用的重擊技能每秒都會受先祖強化 (Every second Slam Skill you use yourself is Ancestrally Boosted) | 泰坦 (Titan)<br>主題 攻擊、武器與投射物 | 38014 |
| 39411 | 先祖之引 (Answered Call) | +1 召喚圖騰的最大數量 (+1 to maximum number of Summoned Totems)<br>當你召喚一個圖騰時，觸發先祖之靈 (Trigger Ancestral Spirits when you Summon a Totem)<br>Grants Skill: Ancestral Spirits〔繁中待核對〕 | 戰爭使者 (Warbringer)<br>主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 39365, 48682 |
| 58704 | 沉砧之勢 (Anvil's Weight) | 破壞的護甲值相當於造成的10% 擊中傷害〔套用數值〕 (Break Armour equal to 10% of Hit Damage dealt) | 戰爭使者 (Warbringer)<br>主題 防禦、抗性與承傷、暴擊與傷害條件 | 38769, 49380 |
| 49049 | 巔峰時刻 (Apex of the Moment) | 處於你的存在範圍中的敵人行動速度降低20%〔套用數值〕 (Enemies in your Presence are Slowed by 20%) | 時空幻術師 (Chronomancer) | 27990 |
| 34567 | Archon of Chayula〔繁中待核對〕 | Grants Skill: Archon of Chayula〔繁中待核對〕 | 夏烏拉侍僧 (Acolyte of Chayula) | 60251 |
| 30233 | 正如低語所求 (As the Whispers Demand) | Grants Skill: Ritual Sacrifice〔繁中待核對〕 | 儀式行者 (Ritualist) | 22661, 30100 |
| 26959 | Avalanche〔繁中待核對〕 | Tempests destroyed by Projectiles Trigger Icy Slam under enemies within their radius〔繁中待核對〕 | Master at Arms<br>主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 635 |
| 61983 | 演化化身 (Avatar of Evolution) | 5% 的物理傷害承受為火焰傷害〔套用數值〕 (5% of Physical Damage taken as Fire Damage)<br>5% 的物理傷害承受為閃電傷害〔套用數值〕 (5% of Physical Damage taken as Lightning Damage)<br>承受的5%物理傷害視為冰冷 傷害〔套用數值〕 (5% of Physical Damage taken as Cold Damage)<br>適應 有5秒的持續時間〔套用數值〕 (Adaptations have a duration of 5 seconds)<br>適應的效果加倍 (Double Adaptation Effect) | 薩滿 (Shaman)<br>主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 46654 |
| 37336 | 貪慾 (Avidity) | 當你獲得一顆狂怒球時，有50% 機率獲得一顆額外的狂怒球〔套用數值〕 (50% chance when you gain a Frenzy Charge to gain an additional Frenzy Charge) | 銳眼 (Deadeye)<br>主題 藥劑、護符與資源層數 | 24295, 35801 |
| 47312 | 阿茲莫里之酒 (Azmeri Brew) | 生命藥劑也會恢復魔力 (Life Flasks also recover Mana)<br>魔力藥劑也會恢復生命 (Mana Flasks also recover Life) | 亞馬遜 (Amazon)<br>主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 5563 |
| 36189 | Bannerlord〔繁中待核對〕 | — | Knight<br>[1]：Bannerlord of the Maraketh〔繁中待核對〕／Grants Skill: Maraketh Standard〔繁中待核對〕<br>[2]：Bannerlord of the Karui〔繁中待核對〕／Grants Skill: Karui Standard〔繁中待核對〕<br>[3]：Bannerlord of the Vaal〔繁中待核對〕／Grants Skill: Vaal Standard〔繁中待核對〕<br>[4]：Bannerlord of the Ezomyte〔繁中待核對〕／Grants Skill: Ezomyte Standard〔繁中待核對〕<br>[5]：Bannerlord of the Kalguur〔繁中待核對〕／Grants Skill: Kalguuran Standard〔繁中待核對〕<br>旗標 isMultipleChoiceVariant | 3731, 30474 |
| 13289 | 克拉里的巨靈之幣 (Barya of Kelari) | Grants Skill: Kelari, the Tainted Sands〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta) | 8305, 23265, 25653, 36109 |
| 32705 | 納維拉的巨靈之幣 (Barya of Navira) | Grants Skill: Navira, the Last Mirage〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta) | 8305, 10561, 43426, 45602 |
| 34207 | 魯兹安的巨靈之幣 (Barya of Ruzhan) | Grants Skill: Ruzhan, the Blazing Sword〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta)<br>主題 攻擊、武器與投射物 | 8305, 14131, 25683, 64591 |
| 36891 | 巴雅地脈 (Baryanic Leylines) | 增加40%非傳奇時迭珠寶的半徑範圍〔套用數值〕 (Non-Unique Time-Lost Jewels have 40% increased radius) | 瓦拉什塔門徒 (Disciple of Varashta)<br>主題 掉落、珠寶與天賦結構 | 56783 |
| 36564 | 貝達特之視 (Beidat's Gaze) | 保留33% 生命〔套用數值〕 (Reserves 33% of Life)<br>每 6 最大生命，+1 最大 魔力 (+1 to Maximum Mana per 6 Maximum Life) | 獄火師 (Infernalist)<br>主題 生命與回復、魔力、精魂與成本 | 19482 |
| 24039 | 貝達特之手 (Beidat's Hand) | 保留33% 生命〔套用數值〕 (Reserves 33% of Life)<br>+1 to Maximum Energy Shield per 8 Maximum Life〔繁中待核對〕 | 獄火師 (Infernalist)<br>主題 生命與回復、防禦、抗性與承傷 | 46016 |
| 46644 | 貝達意志 (Beidat's Will) | 保留33% 生命〔套用數值〕 (Reserves 33% of Life)<br>+1 to Maximum Spirit per 25 Maximum Life〔繁中待核對〕 | 獄火師 (Infernalist)<br>主題 生命與回復、魔力、精魂與成本 | 8854 |
| 2877 | 黑化之心 (Blackened Heart) | 4% increased Magnitude of Unholy Might Buffs you grant per 100 maximum Mana〔繁中待核對〕 | 巫妖 (Lich)<br>["Abyssal Lich"]：不情願的獻祭 (Unwilling Offering)／你的奉獻可以對撲殺範圍內的敵人使用 (Your Offerings can target Enemies in Culling range)<br>你的奉獻會施加於你而不是你的召喚物 (Your Offerings affect you instead of your Minions)<br>透過撲殺 對敵人施放的奉獻 會根據有被撲殺的敵人每一點強度增加1%效果〔套用數值〕 (Offerings created by Culling Enemies have 1% increased Effect per Power of Culled Enemy)<br>旗標 isSwitchable<br>主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 20772 |
| 26282 | 鮮血荊棘 (Blood Barbs) | Grants Skill: Exsanguinate〔繁中待核對〕 | 血法師 (Blood Mage) | 62388 |
| 57141 | 釀造靈藥 (Brew Concoction) | — | 追獵者 (Pathfinder)<br>[1]：爆裂物 (Explosive Concoction)／Grants Skill: Explosive Concoction〔繁中待核對〕<br>[2]：粉碎混合物 (Shattering Concoction)／Grants Skill: Shattering Concoction〔繁中待核對〕<br>[3]：烈性混合物 (Fulminating Concoction)／Grants Skill: Fulminating Concoction〔繁中待核對〕<br>[4]：酸性混合物 (Acidic Concoction)／Grants Skill: Acidic Concoction〔繁中待核對〕<br>[5]：流血混合物 (Bleeding Concoction)／Grants Skill: Bleeding Concoction〔繁中待核對〕<br>旗標 isMultipleChoiceVariant<br>主題 中毒、流血與其他異常 | 49503 |
| 28745 | 災厄信使 (Bringer of the Apocalypse) | Grants Skill: Apocalypse〔繁中待核對〕 | 薩滿 (Shaman) | 26063 |
| 24226 | 靶心 (Bullseye) | 對敵人消耗印記時，施加10層暴擊弱點〔套用數值〕 (Apply 10 Critical Weakness to Enemies when Consuming a Mark on them) | 銳眼 (Deadeye)<br>主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 29871 |
| 59913 | 預告射擊 (Called Shots) | Grants Skill: Called Shots〔繁中待核對〕 | 銳眼 (Deadeye) | 29871, 49165 |
| 37523 | 砲彈準備好了！ (Cannons, Ready!) | +1 召喚圖騰的最大數量 (+1 to maximum number of Summoned Totems)<br>圖騰所使用的技能有30% 更多技能速度〔套用數值〕 (Skills used by Totems have 30% more Skill Speed)<br>當你射出攻擊投射物時，圖騰才會使用技能 (Totems only use Skills when you fire an Attack Projectile) | 智勇軍師 (Tactician)<br>主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透、召喚、同伴、圖騰與變形 | 12054, 24696 |
| 6935 | 儀式淨身 (Ceremonial Ablution) | 祕法護盾可以同時承受來自擊中的物理及混沌傷害 (Sorcery Ward's Barrier can also take Physical and Chaos Damage from Hits) | 女巫獵人 (Witchhunter)<br>主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 34501 |
| 59759 | 夏烏拉之禮 (Chayula's Gift) | +10% 最大混沌抗性〔套用數值〕 (+10% to Maximum Chaos Resistance)<br>20% 物理傷害承受為混沌傷害〔套用數值〕 (20% of Physical Damage taken as Chaos Damage)<br>混沌抗性加倍 (Chaos Resistance is doubled) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 24475, 60251 |
| 57959 | 添煤工 (Coal Stoker) | 火焰抗性詞綴也會依其數值50% 的效果賦予冰冷和閃電抗性〔套用數值〕 (Modifiers to Fire Resistance also grant Cold and Lightning Resistance at 50% of their value) | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、法術、元素與穿透 | 14960, 63401 |
| 60634 | 巨量承載 (Colossal Capacity) | 裝備一個具有 20 個背包欄位的箱子 (Carry a Chest which adds 20 Inventory Slots) | 泰坦 (Titan) | 19424, 27418 |
| 8867 | 不變勁風 (Constant Gale) | 你擁有秘能波動 (You have Arcane Surge) | 風暴編織者 (Stormweaver) | 7246, 64789 |
| 4197 | 交錯道途 (Converging Paths) | Grants Skill: Moment of Vulnerability〔繁中待核對〕 | 先知 (Oracle) | 56505 |
| 37046 | 腐化生命力 (Corrupted Lifeforce) | 對被鮮血沸騰影響的敵人造成15%更多傷害 (15% more Damage against Enemies affected by Blood Boils)<br>Grants Skill: Blood Boil〔繁中待核對〕 | 儀式行者 (Ritualist)<br>主題 暴擊與傷害條件 | 11776 |
| 31223 | 緋紅之力 (Crimson Power) | 獲得相當於已裝備身體護甲的物品能量護盾100% 的額外最大生命〔套用數值〕 (Gain additional maximum Life equal to 100% of the Item Energy Shield on Equipped Body Armour) | 血法師 (Blood Mage)<br>主題 生命與回復、防禦、抗性與承傷 | 50192 |
| 9294 | 暴擊 (Critical Strike) | 攻擊擊中機率可以高於100%〔套用數值〕 (Chance to Hit with Attacks can exceed 100%)<br>獲得等同於25%溢出攻擊擊中機率的額外暴擊 率〔套用數值〕 (Gain additional Critical Hit Chance equal to 25% of excess chance to Hit with Attacks) | 亞馬遜 (Amazon)<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 528, 46071 |
| 59372 | 輾壓痛擊 (Crushing Impacts) | 增加25%對遭沉重暈眩的敵人的傷害〔套用數值〕 (25% more Damage against Heavy Stunned Enemies)<br>你的擊中為粉碎重擊 (Your Hits are Crushing Blows) | 泰坦 (Titan)<br>主題 暴擊與傷害條件、中毒、流血與其他異常 | 13715, 56842 |
| 17788 | 晶化護符 (Crystalline Phylactery) | 可鑲嵌一個非傳奇的基礎珠寶 (Can Socket a non-Unique Basic Jewel into the Phylactery)<br>100% increased Effect of bonuses gained from Socketed Jewel〔繁中待核對〕<br>如果你沒有能量護盾，具有50% 更多魔力消耗〔套用數值〕 (50% more Mana Cost of Skills if you have no Energy Shield) | 巫妖 (Lich)<br>旗標 containJewelSocket<br>主題 魔力、精魂與成本、防禦、抗性與承傷、掉落、珠寶與天賦結構 | 58751 |
| 63282 | Dark Fortune〔繁中待核對〕 | Regenerate 3 Darkness per second〔繁中待核對〕<br>Darkness Remnants you create also grant 5 Shadowcloak〔繁中待核對〕 | 刺客 (Assassin)<br>主題 藥劑、護符與資源層數 | 30998, 40007 |
| 2349 | Deadly Current〔繁中待核對〕 | Brinerot Arc Chains an additional time〔繁中待核對〕<br>Conduit of the Stormy Seas creates two Conduits〔繁中待核對〕 | Master at Arms | 635 |
| 64962 | 奇塔弗奉獻 (Dedication to Kitava) | Body Armour grants +100% of Armour also applies to Chaos Damage〔繁中待核對〕 | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 9988 |
| 57008 | Defensive Styles〔繁中待核對〕 | — | Master at Arms<br>[1]：Restraint〔繁中待核對〕／Prevent 0.5% of Life Loss from Hits per Rage, up to a maximum of 50%, then lose〔繁中待核對〕<br>that much Life over 4 seconds〔繁中待核對〕<br>30% less effects of Rage〔繁中待核對〕<br>[2]：Abundance〔繁中待核對〕／生命偷取可以使最大生命溢出 (Life Leech can Overflow maximum Life)<br>80% less amount of Life Leeched while on Full Life〔繁中待核對〕<br>[3]：Bait and Switch〔繁中待核對〕／Deflect Hits you take if you haven't Deflected Recently〔繁中待核對〕<br>Deflecting grants a Frenzy Charge if you haven't Deflected Recently〔繁中待核對〕<br>旗標 isMultipleChoiceVariant<br>主題 生命與回復、暴擊與傷害條件、藥劑、護符與資源層數 | 1276 |
| 25239 | 惡魔附身 (Demonic Possession) | Grants Skill: Demon Form〔繁中待核對〕 | 獄火師 (Infernalist) | 63894, 64379 |
| 38813 | 誓忠於王 (Devotion to the King) | Grants Skill: Queen's Procession〔繁中待核對〕 | 儀式行者 (Ritualist) | 30100 |
| 65518 | Dominion of Blood〔繁中待核對〕 | Grants Skill: Dominate〔繁中待核對〕 | 血法師 (Blood Mage) | 47442 |
| 56933 | 德魯伊之冠 (Druidic Champion) | Every 2 Rage also grants 1% more Spell damage〔繁中待核對〕 | 薩滿 (Shaman)<br>主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 35920, 54512 |
| 42275 | 天崩地裂 (Earthbreaker) | 35% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 泰坦 (Titan)<br>主題 攻擊、武器與投射物 | 35453, 38014 |
| 58932 | 異能賦予 (Eldritch Empowerment) | 獻祭能量護盾不會中斷充能 (Sacrificing Energy Shield does not interrupt Recharge)<br>當你施放法術時，犧牲5% 最大能量護盾〔套用數值〕 (Sacrifice 5% of maximum Energy Shield when you Cast a Spell)<br>犧牲完成後該法術造成 30% 更多傷害 (Spells for which this Sacrifice was fully made deal 30% more Damage) | 巫妖 (Lich)<br>主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 39241 |
| 7979 | 元素湧動 (Elemental Surge) | 當你消耗能量球時，觸發元素波動以獲得1火焰波動〔套用數值〕 (When you Consume a Charge, Trigger Elemental Surge to gain 1 Fire Surge)<br>當你消耗能量球時，觸發元素波動以獲得1冰冷波動〔套用數值〕 (When you Consume a Charge, Trigger Elemental Surge to gain 1 Cold Surge)<br>當你消耗能量球時，觸發元素波動以獲得1閃電波動〔套用數值〕 (When you Consume a Charge, Trigger Elemental Surge to gain 1 Lightning Surge)<br>Grants Skill: Elemental Surge〔繁中待核對〕 | 亞馬遜 (Amazon)<br>主題 法術、元素與穿透、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 19233, 60662 |
| 12033 | 無限彈藥 (Endless Munitions) | 技能有額外一個投射物 (Skills fire an additional Projectile) | 銳眼 (Deadeye)<br>主題 攻擊、武器與投射物、法術、元素與穿透 | 46854 |
| 41619 | 耐久靈藥 (Enduring Elixirs) | 當未保留生命填滿時，生命藥劑效果不會被移除 (Life Flask Effects are not removed when Unreserved Life is Filled)<br>生命藥劑效果不會列隊 (Life Flask Effects do not Queue) | 追獵者 (Pathfinder)<br>主題 生命與回復、藥劑、護符與資源層數 | 16 |
| 58591 | 強化效果 (Enhanced Effectiveness) | 減少20%能力值〔套用數值〕 (20% less Attributes)<br>能力值賦予的固有加成變為兩倍 (Inherent bonuses gained from Attributes are doubled) | 古靈軍團 (Gemling Legionnaire)<br>主題 屬性與門檻 | 36822 |
| 32905 | 虛實交織 (Entwined Realities) | 天賦樹中在已配置的關鍵天賦中型範圍內未連結的非關鍵天賦仍然可以配置 (Non-Keystone Passive Skills in Medium Radius of allocated Keystone Passive Skills can be allocated without being connected to your tree) | 先知 (Oracle) | 47190 |
| 11641 | 結晶美德 (Essence of Virtue) | Grants Skill: Virtuous Barrier〔繁中待核對〕 | 古靈軍團 (Gemling Legionnaire) | 34882, 45248, 55582 |
| 52006 | Esteemed Mentor〔繁中待核對〕 | Grants Skill: Summon Squire〔繁中待核對〕 | Knight | 15395 |
| 28431 | 永生 (Eternal Life) | 你擁有能量護盾時，生命不會發生變化 (Your Life cannot change while you have Energy Shield) | 巫妖 (Lich)<br>主題 生命與回復、防禦、抗性與承傷 | 36696 |
| 58418 | Expert Planning〔繁中待核對〕 | Non-Instant Skills with Cooldowns have +1 Cooldown Use〔繁中待核對〕<br>增加 30% 冷卻恢復速度 (30% increased Cooldown Recovery Rate) | Infiltrator<br>主題 生命與回復、冷卻、範圍、持續時間與觸發 | 36668 |
| 12876 | 信仰即為抉擇 (Faith is a Choice) | Grants Skill: Meditate〔繁中待核對〕 | 祈靈者 (Invoker) | 27686 |
| 37782 | 命見視野 (Fateful Vision) | Grants Skill: Align Fate〔繁中待核對〕 | 先知 (Oracle) | 39659 |
| 19530 | First Blood〔繁中待核對〕 | Grants Skill: Bloodstalker〔繁中待核對〕 | 刺客 (Assassin) | 10414, 30998 |
| 13772 | 流體金屬 (Flowing Metal) | Body Armour grants +50% of Armour also applies to Elemental Damage〔繁中待核對〕 | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 9988 |
| 26638 | 沙中足跡 (Footprints in the Sand) | Grants Skill: Temporal Rift〔繁中待核對〕 | 時空幻術師 (Chronomancer) | 63002 |
| 39204 | 意志之力 (Force of Will) | 生命值所受的 20% 傷害由魔力扣除 (20% of Damage is taken from Mana before Life)<br>每損失 10% 魔力，增加20%你身上的秘能波動效果〔套用數值〕 (20% increased Effect of Arcane Surge on you per ten percent missing Mana) | 風暴編織者 (Stormweaver)<br>主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 7246 |
| 55135 | 強制結果 (Forced Outcome) | 絕對暴擊 (Inevitable Critical Hits) | 先知 (Oracle)<br>主題 暴擊與傷害條件 | 378 |
| 48537 | 鑄於烈火 (Forged in Flame) | 最大火焰抗性詞綴也會賦予最大冰冷和閃電抗性 (Modifiers to Maximum Fire Resistance also grant Maximum Cold and Lightning Resistance) | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、法術、元素與穿透 | 63401 |
| 52449 | Forged in Pain〔繁中待核對〕 | Molten Eruptions grant Redblade-Forged on Hit〔繁中待核對〕 | Master at Arms<br>主題 暴擊與傷害條件 | 635 |
| 30726 | Formative Years〔繁中待核對〕 | Select a clever trick learned in your youth〔繁中待核對〕 | Master at Arms<br>[1]：Blackguard Training〔繁中待核對〕／Grants Skill: Blades of the Blackguard〔繁中待核對〕<br>[2]：Pit Fighter〔繁中待核對〕／Grants Skill: Blood of the Arena〔繁中待核對〕<br>[3]：Slumborn Cunning〔繁中待核對〕／Grants Skill: Sand of the Dunes〔繁中待核對〕<br>旗標 isMultipleChoiceVariant | 1276, 27144, 45394 |
| 29066 | From the Ashes〔繁中待核對〕 | Ignites you inflict spread to other Enemies that〔繁中待核對〕<br>stay within 1.5 metres for 0.5 seconds〔繁中待核對〕 | Master at Arms<br>主題 中毒、流血與其他異常 | 635 |
| 35762 | 狂怒源泉 (Furious Wellspring) | 盛怒不會固定流失 (No Inherent loss of Rage)<br>每秒回復你6% 的最大盛怒〔套用數值〕 (Regenerate 6% of your maximum Rage per second)<br>魔力回復率的增減也會套用於盛怒回復率 (Increases and Reductions to Mana Regeneration Rate also apply to Rage Regeneration Rate)<br>Skills have +5 to Rage cost〔繁中待核對〕<br>+7 to Maximum Rage〔繁中待核對〕 | 薩滿 (Shaman)<br>主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 35920 |
| 30 | 集風 (Gathering Winds) | 使用技能時獲得流順之風 (Gain Tailwind on Skill use) | 銳眼 (Deadeye) | 3987 |
| 30996 | 鑲嵌的寶石 (Gem Studded) | 依據插槽中輔助寶石最多顆的顏色，會獲得 (For each colour of Socketed Support Gem that is most numerous, gain:)<br>紅色：對你的擊中傷害無暴擊傷害加成 (Red: Hits against you have no Critical Damage Bonus)<br>藍色：技能有 30% 更少消耗 (Blue: Skills have 30% less cost)<br>綠色：移動時使用技能會有 40% 更少移動速度懲罰 (Green: 40% less Movement Speed Penalty from using Skills while Moving) | 古靈軍團 (Gemling Legionnaire)<br>主題 魔力、精魂與成本、移動、攻速與施法速度、暴擊與傷害條件 | 3084, 18146, 53762 |
| 7040 | Glorious Entrance〔繁中待核對〕 | Grants Skill: Liberator's Chariot〔繁中待核對〕 | Knight | 60949, 62406 |
| 31116 | 虛空之握 (Grasp of the Void) | Grants Skill: Void Illusion〔繁中待核對〕 | 夏烏拉侍僧 (Acolyte of Chayula) | 25885 |
| 56162 | 緊扼傷口 (Grasping Wounds) | 25% of Life Loss from Hits is prevented, then that much Life is lost over 4 seconds instead〔繁中待核對〕 | 血法師 (Blood Mage)<br>主題 生命與回復、暴擊與傷害條件 | 3165, 50192 |
| 30904 | 心宇和諧 (Harmony Within) | 如果你當前魔力高於當前生命，承受的擊中傷害會先從魔力扣除 (Hit damage is taken from Mana before Life if your current Mana is higher than your current Life)<br>15%更少最大生命 (15% less maximum Life)<br>15%更少最大魔力 (15% less maximum Mana) | 先知 (Oracle)<br>主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 21284 |
| 15479 | Heat Mirage〔繁中待核對〕 | Consuming Redblade-Forged causes a Forged Mirage to Echo the Strike〔繁中待核對〕 | Master at Arms<br>主題 攻擊、武器與投射物 | 635 |
| 22541 | 熔爐熱力 (Heat of the Forge) | Grants Skill: Fire Spell on Hit〔繁中待核對〕 | 奇塔弗工匠 (Smith of Kitava)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 5386 |
| 25438 | 火焰隔絕 (Heatproofing) | 身體護甲獲得不受傷害異常狀態影響 (Body Armour grants Unaffected by Damaging Ailments) | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 9988 |
| 61985 | 狂風暴雪 (Heavy Snows) | 目標可同時受到你的兩種冰緩影響 (Targets can be affected by two of your Chills at the same time)<br>你的冰缓最多可以缓速目標 35% (Your Chills can Slow targets by up to a maximum of 35%)<br>你所施加之冰緩具有 25% 更少幅度 (25% less Magnitude of Chill you inflict) | 風暴編織者 (Stormweaver)<br>主題 中毒、流血與其他異常 | 13673, 29398 |
| 34817 | Herald of the Dreamer〔繁中待核對〕 | Grants Skill: Herald of Chayula〔繁中待核對〕 | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 詛咒、印記、捷與戰吼 | 32771, 60251 |
| 19370 | 空無專注之技 (Hollow Focus Technique) | Grants Skill: Hollow Focus〔繁中待核對〕 | 武聖 (Martial Artist) | 34081, 57449 |
| 1739 | 空無型態之技 (Hollow Form Technique) | Grants Skill: Hollow Form〔繁中待核對〕 | 武聖 (Martial Artist) | 36643 |
| 17356 | 空無共鳴之技 (Hollow Resonance Technique) | Grants Skill: Hollow Resonance〔繁中待核對〕 | 武聖 (Martial Artist) | 57449 |
| 39210 | Honourbound〔繁中待核對〕 | Gain 4 Valour every 2 seconds while a Rare or Unique monster is in your Presence〔繁中待核對〕<br>Gain 4 Valour per 10 Glory consumed〔繁中待核對〕<br>Grants Skill: Honourbound Blade〔繁中待核對〕 | Knight<br>主題 藥劑、護符與資源層數 | 55891, 60122 |
| 30115 | 壓倒性的身姿 (Hulking Form) | 增加50%小型天賦效果〔套用數值〕 (50% increased effect of Small Passive Skills) | 泰坦 (Titan) | 27418 |
| 23587 | 我即為暴雪…… (I am the Blizzard...) | 獲得相當於傷害15% 的額外冰冷傷害〔套用數值〕 (Gain 15% of Damage as Extra Cold Damage)<br>冰凍敵人時產生冰緩地面 (On Freezing Enemies create Chilled Ground) | 祈靈者 (Invoker)<br>主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 25434, 29133 |
| 7621 | 我即為雷鳴…… (I am the Thunder...) | 獲得相當於傷害15% 的額外閃電傷害〔套用數值〕 (Gain 15% of Damage as Extra Lightning Damage)<br>感電中的敵人有25% 機率產生感電地面〔套用數值〕 (25% chance on Shocking Enemies to created Shocked Ground) | 祈靈者 (Invoker)<br>主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 17268, 55611 |
| 56489 | 偶像崇敬 (Idolatry) | Companions deal 10% increased damage per Idol in your Equipment〔繁中待核對〕<br>2% increased Reservation Efficiency of Skills per Idol in your Equipment〔繁中待核對〕<br>-4% to all Elemental Resistances per non-Idol Augment in your Equipment〔繁中待核對〕 | 靈魂行者 (Spirit Walker)<br>主題 魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 5733 |
| 60287 | 植入寶石 (Implanted Gems) | — | 古靈軍團 (Gemling Legionnaire)<br>[1]：強化鑲嵌物 (Bolstering Implants)／+2 to Level of all Skills with a Strength requirement〔繁中待核對〕<br>[2]：機動鑲嵌物 (Motoric Implants)／+2 to Level of all Skills with a Dexterity requirement〔繁中待核對〕<br>[3]：神經鑲嵌物 (Neurological Implants)／+2 to Level of all Skills with an Intelligence requirement〔繁中待核對〕<br>旗標 isMultipleChoiceVariant<br>主題 屬性與門檻 | 55582 |
| 36659 | 碎猛之擊 (Imploding Impacts) | 你造成的完全護甲破壞會改為增加所有承受的擊中傷害 (Fully Broken Armour you inflict increases all Damage Taken from Hits instead)<br>你可以將敵人的護甲破壞至0以下〔套用數值〕 (You can Break Enemy Armour to below 0) | 戰爭使者 (Warbringer)<br>主題 防禦、抗性與承傷、暴擊與傷害條件 | 49380 |
| 35187 | 專注擊殺 (In for the Kill) | 若你的存在範圍內有一個帶有開放弱點的敵人，增加20%移動速度〔套用數值〕 (20% increased Movement Speed while an enemy with an Open Weakness is in your Presence)<br>若你的存在範圍內有一個帶有開放弱點的敵人，增加40%技能速度〔套用數值〕 (40% increased Skill Speed while an enemy with an Open Weakness is in your Presence) | 亞馬遜 (Amazon)<br>主題 移動、攻速與施法速度 | 43095 |
| 59 | 不斷爭吵 (Incessant Cacophony) | 你所施加的詛咒有無限的持續時間 (Curses you inflict have infinite Duration)<br>你可以造成 1 個額外詛咒 (You can apply an additional Curse) | 巫妖 (Lich)<br>主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 8611 |
| 42035 | 不可避免 (Inevitability) | Grants Skill: Inevitable Agony〔繁中待核對〕 | 時空幻術師 (Chronomancer) | 50219 |
| 18158 | Infernal Covenant〔繁中待核對〕 | — | 獄火師 (Infernalist)<br>[1]：Surrender to Beidat〔繁中待核對〕／Grants Skill: Covenant of Beidat〔繁中待核對〕<br>[2]：Surrender to Ghorr〔繁中待核對〕／Grants Skill: Covenant of Ghorr〔繁中待核對〕<br>[3]：Surrender to K'Tash〔繁中待核對〕／Grants Skill: Covenant of K'Tash〔繁中待核對〕<br>旗標 isMultipleChoiceVariant | 63484 |
| 20701 | 力量之器 (Instruments of Power) | 你可以在手持長杖時裝備法器 (You can equip a Focus while wielding a Staff)<br>減少50%來自裝備中法器的增益效果〔套用數值〕 (50% reduced bonuses gained from Equipped Focus) | 瓦拉什塔門徒 (Disciple of Varashta)<br>主題 攻擊、武器與投射物 | 35880 |
| 57819 | 整合效率 (Integrated Efficiency) | 增加20%每個連接的紅色輔助寶石使技能傷害〔套用數值〕 (Skills deal 20% increased Damage per Connected Red Support Gem)<br>增加6%每個連接的綠色輔助寶石使技能技能速度〔套用數值〕 (Skills have 6% increased Skill Speed per Connected Green Support Gem)<br>增加20%每個連接的藍色輔助寶石使技能暴擊率〔套用數值〕 (Skills have 20% increased Critical Hit Chance per Connected Blue Support Gem) | 古靈軍團 (Gemling Legionnaire)<br>主題 移動、攻速與施法速度、暴擊與傷害條件 | 18146 |
| 110 | 內裡 (Internal Layer) | 減少100%身體護甲賦予對你擊中時的暴擊傷害加成〔套用數值〕 (Body Armour grants Hits against you have 100% reduced Critical Damage Bonus) | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、暴擊與傷害條件 | 9988 |
| 11312 | Into the Shadows〔繁中待核對〕 | Grants Skill: Into The Shadows〔繁中待核對〕 | 刺客 (Assassin)<br>[1]：Veil of Night〔繁中待核對〕／Deflected Hits do not break Stealth〔繁中待核對〕<br>Grants Skill: Into The Shadows〔繁中待核對〕<br>[2]：Elusive Shade〔繁中待核對〕／Deflect all Hits while in Stealth〔繁中待核對〕<br>Grants Skill: Into The Shadows〔繁中待核對〕<br>旗標 isMultipleChoiceVariant<br>主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 25344, 40007 |
| 4891 | 精妙符印 (Intricate Sigils) | +1 Charm Slot〔繁中待核對〕<br>獲得20% 更多護符充能〔套用數值〕 (20% more Charm Charges gained) | 儀式行者 (Ritualist)<br>主題 藥劑、護符與資源層數 | 37972, 60859 |
| 6127 | 玉石之護 (Jade Heritage) | 每秒獲得一層翠玉 (Gain a stack of Jade every second)<br>Grants Skill: Encase in Jade〔繁中待核對〕 | 戰爭使者 (Warbringer) | 18585 |
| 17646 | 法官、陪審團和劊子手 (Judge, Jury, and Executioner) | 屠戮打擊 (Decimating Strike) | 女巫獵人 (Witchhunter)<br>主題 攻擊、武器與投射物 | 40719 |
| 23265 | 克拉里的欺瞞 (Kelari's Deception) | Grants Skill: Kelari's Deception〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta) | 13289 |
| 25653 | Kelari's Judgement〔繁中待核對〕 | Grants Skill: Kelari's Judgement〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta) | 13289 |
| 36109 | 克拉里的惡咒 (Kelari's Malediction) | Grants Skill: Kelari's Malediction〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta) | 13289 |
| 60913 | 奇塔弗雕紋 (Kitavan Engraving) | 增加 15%身體護甲所賦予最大生命 (Body Armour grants 15% increased maximum Life) | 奇塔弗工匠 (Smith of Kitava)<br>主題 生命與回復、防禦、抗性與承傷 | 9988 |
| 16276 | 奇塔弗銘刻 (Kitavan Imprint) | 增加60%身體護甲賦予榮耀獲得速度〔套用數值〕 (Body Armour grants 60% increased Glory generation) | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、藥劑、護符與資源層數 | 9988 |
| 8143 | 引我行恩典之途…… (Lead me through Grace...) | +1 to Spirit for every 8 Item Energy Shield on Equipped Body Armour〔繁中待核對〕<br>+1 to Spirit for every 20 Evasion Rating on Equipped Body Armour〔繁中待核對〕<br>無法從裝備獲得精魂 (Cannot gain Spirit from Equipment) | 祈靈者 (Invoker)<br>主題 魔力、精魂與成本、防禦、抗性與承傷 | 16100, 23415 |
| 52121 | Lead the Crusade〔繁中待核對〕 | Skills which require Glory generate 3 Glory every 2 seconds〔繁中待核對〕 | Knight<br>[1]：Crusade of Justice〔繁中待核對〕／Skills which require Glory generate 3 Glory every 2 seconds〔繁中待核對〕<br>15% more Damage while a single Rare or Unique enemy is in your Presence〔繁中待核對〕<br>15% less Damage taken while Surrounded〔繁中待核對〕<br>[2]：Crusade of Faith〔繁中待核對〕／Skills which require Glory generate 3 Glory every 2 seconds〔繁中待核對〕<br>15% more Damage while Surrounded〔繁中待核對〕<br>15% less Damage taken while a single Rare or Unique enemy is in your Presence〔繁中待核對〕<br>旗標 isMultipleChoiceVariant<br>主題 防禦、抗性與承傷、暴擊與傷害條件、藥劑、護符與資源層數 | 30474, 62406 |
| 8525 | 皮帶 (Leather Bindings) | 身體護甲賦予每秒回復 3% 生命 (Body Armour grants regenerate 3% of maximum Life per second) | 奇塔弗工匠 (Smith of Kitava)<br>主題 生命與回復、防禦、抗性與承傷 | 9988 |
| 52001 | Leave No Trace〔繁中待核對〕 | Non-Persistent Area Fire Skills are Detonators〔繁中待核對〕<br>Skills detonated by Detonators deal 20% more Damage〔繁中待核對〕 | Infiltrator<br>主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 30803 |
| 635 | Lessons in War〔繁中待核對〕 | Select a Skill learned from your time with a Warband〔繁中待核對〕<br>Enables a set of passives associated with the selected Skill〔繁中待核對〕 | Master at Arms<br>[1]：Redblade〔繁中待核對〕／Grants Skill: Forge of the Molten One〔繁中待核對〕<br>[2]：Mutewind〔繁中待核對〕／Grants Skill: Tempest of the Snowy Peaks〔繁中待核對〕<br>[3]：Brinerot〔繁中待核對〕／Grants Skill: Conduit of the Stormy Seas〔繁中待核對〕<br>旗標 isMultipleChoiceVariant | 2349, 2714, 5252, 9029, 15234, 15479, 26959, 29066, 36093, 38214, 40578, 42459, 52449, 54987, 56149, 62321, 65349 |
| 22050 | Lethal Venom〔繁中待核對〕 | 你造成的中毒傷害加速30%〔套用數值〕 (Poisons you inflict deal Damage 30% faster)<br>Cannot inflict non-Necrotic Poison on targets already inflicted with non-Necrotic Poison〔繁中待核對〕<br>Non-Necrotic Poison you inflict has 50% chance to be re-inflicted as Necrotic Poison after expiring, with an unscalable duration of 16 seconds〔繁中待核對〕 | 刺客 (Assassin)<br>主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 42596 |
| 5252 | Lightning Strikes〔繁中待核對〕 | Conduit of the Stormy Seas also Triggers Brinerot Arc when you use a Strike within the its radius〔繁中待核對〕 | Master at Arms<br>主題 攻擊、武器與投射物、法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 635 |
| 47184 | 活體武器 (Living Weapon) | Grants Skill: Manifest Weapon〔繁中待核對〕 | 奇塔弗工匠 (Smith of Kitava)<br>主題 攻擊、武器與投射物 | 20895 |
| 17754 | 忠誠獄犬 (Loyal Hellhound) | Grants Skill: Summon Infernal Hound〔繁中待核對〕 | 獄火師 (Infernalist) | 770, 39470 |
| 10694 | Loyal Pack〔繁中待核對〕 | Summon 2 additional Infernal Hounds〔繁中待核對〕 | 獄火師 (Infernalist) | 770 |
| 52395 | 清晰夢境 (Lucid Dreaming) | 增加50%你產生的痕跡效果〔套用數值〕 (Remnants you create have 50% increased effect)<br>痕跡可從50% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 50% further away) | 夏烏拉侍僧 (Acolyte of Chayula)<br>[1]：力量之選 (Choice of Power)／增加50%你產生的痕跡效果〔套用數值〕 (Remnants you create have 50% increased effect)<br>痕跡可從50% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 50% further away)<br>所有你產生的夏烏拉之炎為紫炎 (All Flames of Chayula that you manifest are Purple)<br>[2]：魔力之選 (Choice of Mana)／增加50%你產生的痕跡效果〔套用數值〕 (Remnants you create have 50% increased effect)<br>痕跡可從50% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 50% further away)<br>所有你產生的夏烏拉之炎為藍炎 (All Flames of Chayula that you manifest are Blue)<br>[3]：生命之選 (Choice of Life)／增加50%你產生的痕跡效果〔套用數值〕 (Remnants you create have 50% increased effect)<br>痕跡可從50% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 50% further away)<br>所有你產生的夏烏拉之炎為紅炎 (All Flames of Chayula that you manifest are Red)<br>旗標 isMultipleChoiceVariant<br>主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 11771 |
| 50042 | Manifold Master〔繁中待核對〕 | Gain an additional Weapon Set〔繁中待核對〕<br>Select 1 free Weapon Mastery for each Weapon Set〔繁中待核對〕<br>Martial Weapons have 20% reduced Attribute Requirements〔繁中待核對〕<br>6 Passive Skill Points become Weapon Set Skill Points〔繁中待核對〕 | Master at Arms<br>主題 屬性與門檻、攻擊、武器與投射物、掉落、珠寶與天賦結構 | 8478, 13437, 18262, 18378, 32805, 34463, 46444, 49122 |
| 20159 | 死亡印記 (Marked for Death) | Grants Skill: Assassin's Mark〔繁中待核對〕 | 刺客 (Assassin)<br>主題 詛咒、印記、捷與戰吼 | 33215 |
| 41751 | 武術精通 (Martial Adept) | 當你獲得[Combo\|連擊]時，額外獲得一段[Combo\|連擊] (When you gain Combo, gain an additional Combo)<br>-0.2 seconds to current Energy Shield Recharge delay per Combo expended when using Skills〔繁中待核對〕 | 武聖 (Martial Artist)<br>主題 防禦、抗性與承傷 | 53280, 65228 |
| 61586 | 武術宗師 (Martial Master) | 技能可以無視武器組合累積並維持連擊數 (Skills can build and retain Combo regardless of Weapon Set)<br>從所有攻擊擊中中獲得連擊 (Gain Combo from all Attack Hits) | 武聖 (Martial Artist)<br>主題 攻擊、武器與投射物、暴擊與傷害條件、掉落、珠寶與天賦結構 | 65228 |
| 61267 | 黑暗精通 (Mastered Darkness) | 惡魔烈焰解除上限 (Demonflame has no maximum) | 獄火師 (Infernalist)<br>主題 藥劑、護符與資源層數 | 63894 |
| 18280 | 心靈護符 (Mind Phylacteries) | 護符的充能不足時，可改為消耗20% 最大魔力觸發之〔套用數值〕 (Can instead consume 20% of maximum Mana to trigger Charms with insufficient charges) | 儀式行者 (Ritualist)<br>主題 魔力、精魂與成本、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 37972 |
| 5817 | 幻影銳眼 (Mirage Deadeye) | Grants Skill: Mirage Deadeye〔繁中待核對〕 | 銳眼 (Deadeye) | 39723 |
| 15234 | Molten Offering〔繁中待核對〕 | Gain added Fire Attack damage equal to 30% of thrown weapon's Fire damage〔繁中待核對〕 | Master at Arms<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 635 |
| 9997 | 熔化標誌 (Molten Symbol) | 身體護甲賦予將所承受擊中物理傷害的25% 視為火焰傷害〔套用數值〕 (Body Armour grants 25% of Physical Damage from Hits taken as Fire Damage) | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 9988 |
| 59540 | 劈山碎石 (Mountain Splitter) | 你自身使用的不會產生裂隙的猛擊技能每第三次使用時，會在初始區域前方和兩側各造成3個額外的 餘震〔套用數值〕 (Every Third Slam skill that doesn't create Fissures which you use yourself causes 3 additional Aftershocks ahead and to each side of the initial area) | 泰坦 (Titan)<br>主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 56842 |
| 38214 | Mountain's Favour〔繁中待核對〕 | Gain added Cold Attack damage equal to 30% of thrown weapon's Cold damage〔繁中待核對〕 | Master at Arms<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 635 |
| 38578 | 頻繁暴雨 (Multiplying Squalls) | +2 to Limit for Elemental Skills〔繁中待核對〕 | 風暴編織者 (Stormweaver)<br>主題 法術、元素與穿透 | 25618 |
| 40578 | Myriad Flurry〔繁中待核對〕 | Create 3 Tempests with 40% less Durability〔繁中待核對〕<br>Tempests no longer copy Projectiles〔繁中待核對〕 | Master at Arms<br>主題 攻擊、武器與投射物 | 635 |
| 12000 | 神秘血脈 (Mysterious Lineage) | 15% 更多最大生命 (15% more Maximum Life) | 泰坦 (Titan)<br>主題 生命與回復 | 51690 |
| 7068 | 神秘同調 (Mystic Attunement) | 增加 25%自已裝備戒指和項鍊獲得的加成 (25% increased bonuses gained from Equipped Rings and Amulets) | 儀式行者 (Ritualist) | 3223 |
| 3065 | 神秘豐收 (Mystic Harvest) | 生命偷取會依據你的元素傷害以及物理傷害進行恢復 (Life Leech recovers based on your Elemental damage as well as Physical damage) | 亞馬遜 (Amazon)<br>主題 生命與回復、法術、元素與穿透、暴擊與傷害條件 | 2702 |
| 10561 | 納維拉的分裂 (Navira's Fracturing) | Grants Skill: Navira's Fracturing〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta) | 32705 |
| 45602 | 納維拉綠洲 (Navira's Oasis) | Grants Skill: Navira's Oasis〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta) | 32705 |
| 43426 | 納維拉之井 (Navira's Well) | Grants Skill: Navira's Well〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta) | 32705 |
| 26085 | 靈能導體 (Necromantic Conduit) | 當你不在貧魔狀態時，你與你存在範圍內的盟友獲得不潔之力 (While you are not on Low Mana, you and Allies in your Presence have Unholy Might)<br>每秒失去 5% 魔力 (Lose 5% of maximum Mana per Second) | 巫妖 (Lich)<br>["Abyssal Lich"]：幽影之井 (Umbral Well)／每有一個你本來會創造的召喚物，你可創造的骷髏召喚物改為賦予你幽暗之魂 (Skeletal Minions you would create instead grant you Umbral Souls for each Minion you would have created)<br>旗標 isSwitchable<br>主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 20772, 51142 |
| 46535 | 毫不留情 (No Mercy) | 根據敵人失去的專注，最多造成40% 更多傷害〔套用數值〕 (Deal up to 40% more Damage to Enemies based on their missing Concentration) | 女巫獵人 (Witchhunter)<br>主題 暴擊與傷害條件 | 32559 |
| 10987 | 循環往復 (Now and Again) | Cascadable Spells have 20% chance to Echo〔繁中待核對〕<br>Repeatable Spells have 20% chance to Repeat an additional time〔繁中待核對〕 | 時空幻術師 (Chronomancer) | 54194 |
| 14460 | Oathsworn〔繁中待核對〕 | When you become Honourbound, gain a random non-damaging Shrine buff for 20 seconds〔繁中待核對〕 | Knight | 60122 |
| 38601 | 執著祭儀 (Obsessive Rituals) | 50% 更少護甲值和閃避值〔套用數值〕 (50% less Armour and Evasion Rating)<br>Grants Skill: Sorcery Ward〔繁中待核對〕 | 女巫獵人 (Witchhunter)<br>主題 防禦、抗性與承傷 | 34501, 61897 |
| 54987 | One with Winter〔繁中待核對〕 | Freeze you inflict can be Consumed +1 times before being removed〔繁中待核對〕 | Master at Arms<br>主題 中毒、流血與其他異常 | 635 |
| 18826 | Order of the Keepers〔繁中待核對〕 | Grants Skill: Keeper of the Flame〔繁中待核對〕 | 夏烏拉侍僧 (Acolyte of Chayula) | 17923, 25779 |
| 29074 | 懾人劇毒 (Overwhelming Toxicity) | 目標可同時受你的中毒所影響的數量變成雙倍 (Double the number of your Poisons that targets can be affected by at the same time)<br>50%更少中毒期間〔套用數值〕 (50% less Poison Duration) | 追獵者 (Pathfinder)<br>主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 14508 |
| 16433 | 道路探求者 (Path Seeker) | — | 追獵者 (Pathfinder)<br>[1]：女術者之道 (Path of the Sorceress)／可以從女術者的起點配置天賦 (Can Allocate Passive Skills from the Sorceress's starting point)<br>獲得4點天賦點〔套用數值〕 (Grants 4 Passive Skill Points)<br>[2]：戰士之道 (Path of the Warrior)／可以從戰士的起點配置天賦 (Can Allocate Passive Skills from the Warrior's starting point)<br>獲得4點天賦點〔套用數值〕 (Grants 4 Passive Skill Points)<br>旗標 isMultipleChoiceVariant | 12183, 36676 |
| 41008 | 穿透 (Penetrate) | 使用你的武器攻擊會附加相當於 (Attacks using your Weapons have Added Physical Damage equal)<br>武器25% 命中值的物理傷害〔套用數值〕 (to 25% of the Accuracy Rating on the Weapon) | 亞馬遜 (Amazon)<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 528 |
| 1226 | Perfect Crime〔繁中待核對〕 | 20% of Damage from Hits is taken from your nearest Shade's Life before you〔繁中待核對〕<br>Grants Skill: Scapegoat〔繁中待核對〕 | Infiltrator<br>主題 生命與回復、暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 60377 |
| 28153 | 迷蹤形態 (Phased Form) | 承受30% 更少傷害〔套用數值〕 (Take 30% less Damage)<br>4 seconds after being Damaged by an Enemy Hit, take Damage equal to 30% of that Hit's Damage〔繁中待核對〕 | 時空幻術師 (Chronomancer)<br>主題 暴擊與傷害條件 | 18678, 63002 |
| 61973 | 冷酷殺手 (Pitiless Killer) | 撲殺 (Culling Strike) | 女巫獵人 (Witchhunter)<br>主題 攻擊、武器與投射物 | 40719, 43131 |
| 44371 | 為齒輪拋光 (Polish That Gear) | 獲得等同20% 護甲值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 20% of Armour)<br>獲得相當於100% 閃避值的額外異常狀態門檻〔套用數值〕 (Gain 100% of Evasion Rating as extra Ailment Threshold) | 智勇軍師 (Tactician)<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 30151, 54892 |
| 55796 | 獵食直覺 (Predatory Instinct) | 使稀有和傳奇敵人暴露弱點 (Reveal Weaknesses against Rare and Unique enemies)<br>對帶有開放弱點的敵人，增加25%傷害〔套用數值〕 (25% more damage against enemies with an Open Weakness) | 亞馬遜 (Amazon)<br>主題 暴擊與傷害條件 | 35033, 43095 |
| 2516 | 力量的代價 (Price of Power) | Spells which do not already consume Power Charges consume a Power Charge if able to deal 40% more Damage〔繁中待核對〕 | 巫妖 (Lich)<br>["Abyssal Lich"]：Steward of Kulemak〔繁中待核對〕／如果可以，傷害型法術會消耗一顆暴擊球來觸發深淵幻象 (Damaging Spells consume a Power Charge if able to trigger Abyssal Apparition)<br>Grants Skill: Abyssal Apparition〔繁中待核對〕<br>旗標 isSwitchable<br>主題 暴擊與傷害條件、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 2995 |
| 46070 | Primal Bounty〔繁中待核對〕 | 每 4 秒獲得一根原始貓頭鷹羽毛, 最多可持有 3 根 (Gain a Primal Owl Feather every 4 seconds, up to a maximum of 3)<br>閃避時消耗 1 根貓頭鷹羽毛, 觸發原始賞金 (Expend an Owl Feather when you Dodge to trigger Primal Bounty)<br>Grants Skill: Primal Bounty〔繁中待核對〕 | 靈魂行者 (Spirit Walker)<br>主題 冷卻、範圍、持續時間與觸發 | 41085, 62424 |
| 42416 | 投射物近接專精 (Projectile Proximity Specialisation) | — | 銳眼 (Deadeye)<br>[1]：遠射 (Far Shot)／Projectiles deal 0% more Hit damage to targets in the first 3.5 metres of their movement, scaling up with distance travelled to reach 20% after 7 metres〔繁中待核對〕<br>[2]：零點射擊 (Point Blank)／Projectiles deal 20% more Hit damage to targets in the first 3.5 metres of their movement, scaling down with distance travelled to reach 0% after 7 metres〔繁中待核對〕<br>旗標 isMultipleChoiceVariant<br>主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 46854, 61461 |
| 1053 | Prospero's Blade〔繁中待核對〕 | Unlocks: Soul Contracts〔繁中待核對〕<br>Unique Bosses drop Prospero's Coins when slain〔繁中待核對〕<br>You can equip up to 2 Prospero's Coins〔繁中待核對〕 | 刺客 (Assassin) | 43404 |
| 34419 | 火祭協議 (Pyromantic Pact) | 獲得相當於傷害5% 的额外火焰傷害〔套用數值〕 (Gain 5% of Damage as Extra Fire Damage)<br>Grants Skill: Pyromantic Pact〔繁中待核對〕 | 獄火師 (Infernalist)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 24135 |
| 10731 | 流沙沙漏 (Quicksand Hourglass) | 賦予時間之沙 (Grants Sands of Time) | 時空幻術師 (Chronomancer) | 43128 |
| 58646 | 反應性生長 (Reactive Growth) | 根據承受的每一擊中適應最高的元素傷害種類 (Adapt to the highest Elemental Damage Type of each Hit you take)<br>承受的元素傷害更少10%〔套用數值〕 (10% less Elemental Damage taken)<br>每一適應賦予10%更少該適應種類所承受的傷害〔套用數值〕 (10% less Damage taken of each Elemental Damage Type per matching Adaptation) | 薩滿 (Shaman)<br>主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 46654, 61722 |
| 12799 | Reaper's Touch〔繁中待核對〕 | Gain 1 Reaper's Touch per Power of slain Rare or Unique Enemies〔繁中待核對〕<br>15% more Damage against Rare and Unique enemies〔繁中待核對〕 | 刺客 (Assassin)<br>主題 暴擊與傷害條件 | 36460, 49159 |
| 42522 | 拆射灌注 (Refracted Infusion) | 拾取元素灌注時，會獲得另一個不同的元素灌注 (When collecting an Elemental Infusion, gain another different Elemental Infusion) | 風暴編織者 (Stormweaver)<br>主題 法術、元素與穿透 | 44484 |
| 24868 | 無情追獵 (Relentless Pursuit) | 你的速度不受緩速影響 (Your speed is unaffected by Slows) | 追獵者 (Pathfinder) | 9798, 33736 |
| 23005 | 倫利之訓 (Renly's Training) | 已裝備的盾牌會賦予35% 基礎格擋機率，而不是盾牌的數值〔套用數值〕 (Gain 35% Base Chance to Block from Equipped Shield instead of the Shield's value) | 戰爭使者 (Warbringer)<br>主題 防禦、抗性與承傷 | 10072, 25935 |
| 54838 | 位置正好 (Right Where We Want Them) | 投射物傷害累積釘身 (Projectile Damage builds Pin)<br>被釘身的敵人無法行動 (Pinned enemies cannot perform actions) | 智勇軍師 (Tactician)<br>主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 4245 |
| 60095 | Righteous Bastion〔繁中待核對〕 | Gain Guard for 4 seconds equal to 25% of Damage Blocked〔繁中待核對〕 | Knight<br>主題 暴擊與傷害條件 | 19198 |
| 39552 | 符文子午線 (Runic Meridians) | Can tattoo Runes onto your body, gaining〔繁中待核對〕<br>additional Rune-only sockets:〔繁中待核對〕<br>1 個頭盔插槽 (1 Helmet socket)<br>2 Body Armour sockets〔繁中待核對〕<br>1 個手套插槽 (1 Gloves socket)<br>1 個鞋子插槽 (1 Boots socket) | 武聖 (Martial Artist)<br>主題 防禦、抗性與承傷、掉落、珠寶與天賦結構 | 20437 |
| 61991 | 衝刺突擊 (Running Assault) | 衝刺時無法被沉重暈眩 (Cannot be Heavy Stunned while Sprinting)<br>在移動時使用技能有40% 更少移動速度懲罰〔套用數值〕 (40% less Movement Speed Penalty from using Skills while moving) | 追獵者 (Pathfinder)<br>主題 移動、攻速與施法速度、中毒、流血與其他異常 | 33736 |
| 23352 | 割裂靈魂 (Rupture the Soul) | 被你或你存在範圍內的友方擊殺的受詛咒的敵人有33% 機率爆炸，造成相當於其最大生命四分之一的混沌傷害〔套用數值〕 (Cursed Enemies killed by you, or by Allies in your Presence, have a 33% chance to explode, dealing a quarter of their maximum Life as Chaos damage) | 巫妖 (Lich)<br>["Abyssal Lich"]：割裂血肉 (Rupture the Flesh)／被你或你存在範圍內的友方擊殺的受詛咒的敵人有33% 機率爆炸，造成相當於其最大生命四分之一的物理傷害〔套用數值〕 (Cursed Enemies Killed by you, or by Allies in your Presence, have a 33% chance to Explode, dealing a quarter of their maximum Life as Physical Damage)<br>旗標 isSwitchable<br>主題 生命與回復、法術、元素與穿透、暴擊與傷害條件 | 8611, 62797 |
| 14131 | 魯兹安的狂怒 (Ruzhan's Fury) | Grants Skill: Ruzhan's Fury〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta) | 34207 |
| 64591 | Ruzhan's Gambit〔繁中待核對〕 | Grants Skill: Ruzhan's Gambit〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta) | 34207 |
| 25683 | 魯兹安的清算 (Ruzhan's Reckoning) | Grants Skill: Ruzhan's Reckoning〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta) | 34207 |
| 16204 | 神聖流向 (Sacred Flow) | +40 to Spirit for each of your empty Charm slots〔繁中待核對〕 | 薩滿 (Shaman)<br>主題 魔力、精魂與成本、藥劑、護符與資源層數 | 1855 |
| 56857 | 神聖儀式 (Sacred Rituals) | 60% of your current Energy Shield is added to your Armour for〔繁中待核對〕<br>determining your Physical Damage Reduction from Armour〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta)<br>主題 防禦、抗性與承傷、暴擊與傷害條件 | 64223 |
| 28254 | 聖潔一統 (Sacred Unity) | Bear Spirit gains Embrace of the Wild〔繁中待核對〕<br>靈鹿會躍向敵人 (Vivid Stags leap towards enemies)<br>Central Projectile of Owl Feather-Empowered Skills leaves a trail of Soaring Ground〔繁中待核對〕 | 靈魂行者 (Spirit Walker)<br>解鎖資料 nodes={ [1]=41401, [2]=62743, [3]=46070 }<br>旗標 isFreeAllocate<br>主題 魔力、精魂與成本、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 63493 |
| 8415 | 占血術 (Sanguimancy) | 技能獲得相當於基礎魔力消耗的基礎生命消耗 (Skills gain a Base Life Cost equal to Base Mana Cost)<br>Grants Skill: Life Remnants〔繁中待核對〕 | 血法師 (Blood Mage)<br>旗標 isFreeAllocate<br>主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 3165, 30071, 30117, 47442, 59342, 59822, 62388 |
| 52703 | 血紅之潮 (Sanguine Tides) | 當未保留生命滿時，生命偷取效果不會被移除 (Life Leech effects are not removed when Unreserved Life is Filled)<br>Grants Skill: Blood Reservoir〔繁中待核對〕 | 血法師 (Blood Mage)<br>主題 生命與回復 | 48551 |
| 25781 | 惡夢樹液 (Sap of Nightmares) | 偷取的恢復以混沌傷害及物理傷害為依據 (Leech recovers based on Chaos Damage as well as Physical Damage) | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 生命與回復、法術、元素與穿透、暴擊與傷害條件 | 36788 |
| 39640 | 風暴雕塑者 (Shaper of Storms) | 擊中的所有傷害貢獻至感電機率 (All Damage from Hits Contributes to Shock Chance) | 風暴編織者 (Stormweaver)<br>主題 暴擊與傷害條件、中毒、流血與其他異常 | 7998 |
| 18849 | 寒冬雕塑者 (Shaper of Winter) | 擊中的所有傷害貢獻至冰緩幅度 (All Damage from Hits Contributes to Chill Magnitude) | 風暴編織者 (Stormweaver)<br>主題 暴擊與傷害條件、中毒、流血與其他異常 | 29398 |
| 41076 | Shared Teachings〔繁中待核對〕 | You and your Keeper of the Flame Melee Hits grant the other Flame Training〔繁中待核對〕<br>Grants Skill: Dreamer's Path〔繁中待核對〕 | 夏烏拉侍僧 (Acolyte of Chayula)<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 25779 |
| 9988 | 鐵匠傑作 (Smith's Masterwork) | 只能使用一件普通身體護甲 (Can only use a Normal Body Armour)<br>+200 to Armour for each Connected Notable Passive Skill Allocated〔繁中待核對〕 | 奇塔弗工匠 (Smith of Kitava)<br>旗標 isFreeAllocate<br>主題 防禦、抗性與承傷 | 110, 5852, 8525, 9997, 13772, 16276, 20195, 22908, 25438, 49340, 60913, 61039, 64962 |
| 29307 | Soul Collector〔繁中待核對〕 | Gain 1 Killstreak per Power of slain enemies〔繁中待核對〕 | 刺客 (Assassin) | 36460 |
| 33570 | 無魂型態 (Soulless Form) | 所受傷害的10% 會穿透能量護盾〔套用數值〕 (10% of Damage taken bypasses Energy Shield)<br>無固有魔力回復 (No inherent Mana Regeneration)<br>每秒回復相當於 6% 最大生命的魔力 (Regenerate Mana equal to 6% of maximum Life per second) | 巫妖 (Lich)<br>主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷、暴擊與傷害條件 | 33141, 36696 |
| 20195 | 尖刺鎧甲 (Spiked Plates) | 增加100%身體護甲賦予荊棘傷害〔套用數值〕 (Body Armour grants 100% increased Thorns damage) | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、暴擊與傷害條件 | 9988 |
| 63254 | 潛伏獵豹 (Stalking Panther) | 裝備頭盔、手套和長靴的閃避值加倍 (Evasion Rating from Equipped Helmet, Gloves and Boots is doubled)<br>來自身體護甲的閃避值減半 (Evasion Rating from Equipped Body Armour is halved) | 亞馬遜 (Amazon)<br>主題 防禦、抗性與承傷 | 6109 |
| 32637 | 保持警覺，善用掩護 (Stay Light, Use Cover) | 以200% 護甲值防禦〔套用數值〕 (Defend with 200% of Armour)<br>敵人對你具有視距離而定的命中懲罰 (Enemies have an Accuracy Penalty against you based on Distance)<br>最大閃避機率為50%〔套用數值〕 (Maximum Chance to Evade is 50%)<br>最大物理傷害減免為50%〔套用數值〕 (Maximum Physical Damage Reduction is 50%) | 智勇軍師 (Tactician)<br>主題 防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件 | 30151 |
| 27091 | Stolen Sight〔繁中待核對〕 | 被你致盲的敵人減少30% 暴擊率〔套用數值〕 (Enemies Blinded by you have 30% reduced Critical Hit Chance)<br>You have Stolen Sight while a Blinded enemy is in your Presence〔繁中待核對〕 | Infiltrator<br>主題 暴擊與傷害條件 | 1894, 60377 |
| 24807 | 頑石鋼膚 (Stone Skin) | 來自已裝備的身體護甲有50% 更多護甲值〔套用數值〕 (50% more Armour from Equipped Body Armour) | 泰坦 (Titan)<br>主題 防禦、抗性與承傷 | 29323 |
| 49189 | 風暴回憶 (Storm's Recollection) | 痕跡可從50% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 50% further away)<br>你創造的痕跡在撿拾後3秒會再出現一次〔套用數值〕 (Remnants you create reappear once, 3 seconds after being collected) | 風暴編織者 (Stormweaver)<br>主題 藥劑、護符與資源層數 | 12488 |
| 4086 | 戰術陣地 (Strategic Embankments) | 你設置的圖騰賦予陣地光環 (Totems you place grant Embankment Auras) | 智勇軍師 (Tactician)<br>主題 召喚、同伴、圖騰與變形 | 24696 |
| 2857 | 二重打擊 (Strike Twice) | 目標可同時受到你的兩種感電影響 (Targets can be affected by two of your Shocks at the same time)<br>你所造成之感電具有25% 更少幅度〔套用數值〕 (25% less Magnitude of Shock you inflict) | 風暴編織者 (Stormweaver)<br>主題 攻擊、武器與投射物、中毒、流血與其他異常 | 7998, 49759 |
| 63713 | 粉碎我的敵人…… (Sunder my Enemies...) | 暴擊無視敵方怪物的非負值元素抗性 (Critical Hits ignore non-negative Enemy Monster Elemental Resistances) | 祈靈者 (Invoker)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 44357, 57181 |
| 26383 | 碎裂血肉 (Sunder the Flesh) | 法術的基礎暴擊率為15%〔套用數值〕 (Base Critical Hit Chance for Spells is 15%) | 血法師 (Blood Mage)<br>主題 暴擊與傷害條件 | 30117 |
| 49340 | 支撐綁帶 (Support Straps) | 增加20%身體護甲所賦予力量〔套用數值〕 (Body Armour grants 20% increased Strength) | 奇塔弗工匠 (Smith of Kitava)<br>主題 屬性與門檻、防禦、抗性與承傷 | 9988 |
| 44746 | 火力抑制 (Suppressing Fire) | 40% 更多禁錮累積〔套用數值〕 (40% more Immobilisation buildup) | 智勇軍師 (Tactician)<br>主題 法術、元素與穿透 | 4245, 46522 |
| 42441 | 澎湃灌注 (Surging Avatar) | 當你消耗能量球時，觸發元素波動以獲得1火焰波動〔套用數值〕 (When you Consume a Charge, Trigger Elemental Surge to gain 1 Fire Surge)<br>當你消耗能量球時，觸發元素波動以獲得1冰冷波動〔套用數值〕 (When you Consume a Charge, Trigger Elemental Surge to gain 1 Cold Surge)<br>當你消耗能量球時，觸發元素波動以獲得1閃電波動〔套用數值〕 (When you Consume a Charge, Trigger Elemental Surge to gain 1 Lightning Surge) | 亞馬遜 (Amazon)<br>主題 法術、元素與穿透、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 19233 |
| 40 | 永續實踐 (Sustainable Practices) | 閃避值的60% 也會賦予元素傷害減免〔套用數值〕 (60% of Evasion Rating also grants Elemental Damage reduction) | 追獵者 (Pathfinder)<br>主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 39292 |
| 61039 | 鉭合金 (Tantalum Alloy) | Body Armour grants +75% to Fire Resistance〔繁中待核對〕 | 奇塔弗工匠 (Smith of Kitava)<br>主題 防禦、抗性與承傷、法術、元素與穿透 | 9988 |
| 15622 | Target: Cadigan's Forge〔繁中待核對〕 | You infiltrated the forges of Kalguur, and returned with the secrets of Runeforging:〔繁中待核對〕<br>+1 to maximum Runic Ward per 5 Armour and Evasion on Equipped Body Armour〔繁中待核對〕<br>+2 to maximum Runic Ward per 5 Energy Shield on Equipped Body Armour〔繁中待核對〕<br>Chosen Skill has 100% increased Runic Ward Cost Efficiency and no Reservation〔繁中待核對〕 | Infiltrator<br>[1]：Target: Cadigan's Forge〔繁中待核對〕／+1 to maximum Runic Ward per 5 Armour and Evasion on Equipped Body Armour〔繁中待核對〕<br>+2 to maximum Runic Ward per 5 Energy Shield on Equipped Body Armour〔繁中待核對〕<br>Chosen Skill has 100% increased Runic Ward Cost Efficiency and no Reservation〔繁中待核對〕<br>Grants Skill: Leylines〔繁中待核對〕<br>[2]：Target: Cadigan's Forge〔繁中待核對〕／+1 to maximum Runic Ward per 5 Armour and Evasion on Equipped Body Armour〔繁中待核對〕<br>+2 to maximum Runic Ward per 5 Energy Shield on Equipped Body Armour〔繁中待核對〕<br>Chosen Skill has 100% increased Runic Ward Cost Efficiency and no Reservation〔繁中待核對〕<br>Grants Skill: Remnants of Kalguur〔繁中待核對〕<br>[3]：Target: Cadigan's Forge〔繁中待核對〕／+1 to maximum Runic Ward per 5 Armour and Evasion on Equipped Body Armour〔繁中待核對〕<br>+2 to maximum Runic Ward per 5 Energy Shield on Equipped Body Armour〔繁中待核對〕<br>Chosen Skill has 100% increased Runic Ward Cost Efficiency and no Reservation〔繁中待核對〕<br>Grants Skill: Conductive Runes〔繁中待核對〕<br>[4]：Target: Cadigan's Forge〔繁中待核對〕／+1 to maximum Runic Ward per 5 Armour and Evasion on Equipped Body Armour〔繁中待核對〕<br>+2 to maximum Runic Ward per 5 Energy Shield on Equipped Body Armour〔繁中待核對〕<br>Chosen Skill has 100% increased Runic Ward Cost Efficiency and no Reservation〔繁中待核對〕<br>Grants Skill: Fragments Of The Past〔繁中待核對〕<br>旗標 isMultipleChoiceVariant<br>主題 魔力、精魂與成本、防禦、抗性與承傷、藥劑、護符與資源層數 | 13317, 49902 |
| 29322 | Target: Maligaro's Workshop〔繁中待核對〕 | You discovered Maligaro's Workshop and stole the Black Venom, granting:〔繁中待核對〕<br>Impales inflicted are Spectral〔繁中待核對〕<br>Chaos area damage dealt when Extracting Impales inflicts Neurotoxin〔繁中待核對〕 | Infiltrator<br>主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 4991, 37563 |
| 38263 | Target: The Lord's Labyrinth〔繁中待核對〕 | You secretly entered the Lord's Labyrinth, taking its defences for your own:〔繁中待核對〕<br>Trigger Dart Traps when one of your Hazards detonate〔繁中待核對〕<br>Grants Skill: Dart Traps〔繁中待核對〕 | Infiltrator<br>主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 43555, 56451 |
| 12882 | 暴風召喚者 (Tempest Caller) | 法術暴擊時觸發元素風暴 (Trigger Elemental Storm on Critical Hit with Spells)<br>Grants Skill: Elemental Storm〔繁中待核對〕 | 風暴編織者 (Stormweaver)<br>主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 25618, 65413 |
| 36728 | 奇術注入 (Thaumaturgical Infusion) | +1% to Maximum Cold Resistance per 3 Blue Support Gems Socketed〔繁中待核對〕<br>+1% to Maximum Fire Resistance per 3 Red Support Gems Socketed〔繁中待核對〕<br>+1% to Maximum Lightning Resistance per 3 Green Support Gems Socketed〔繁中待核對〕 | 古靈軍團 (Gemling Legionnaire)<br>主題 防禦、抗性與承傷、法術、元素與穿透 | 53762 |
| 27773 | The Catha's Guidance〔繁中待核對〕 | 靈現奔竄結束時獲得靈現靈火 (Gain a Vivid Wisp when Vivid Stampede ends)<br>公鹿每次躍擊造成20%更多傷害〔套用數值〕 (Stags deal 20% more damage per leap)<br>Stags have 20% more Shock Magnitude per leap〔繁中待核對〕 | 靈魂行者 (Spirit Walker)<br>主題 暴擊與傷害條件、中毒、流血與其他異常 | 62702 |
| 46091 | 第四教誨 (The Fourth Teaching) | 你貧能量護盾狀態時擁有40%更多能量護盾充能率〔套用數值〕 (40% more Energy Shield Recharge Rate while on Low Energy Shield)<br>-1 second to base Energy Shield Recharge delay〔繁中待核對〕 | 瓦拉什塔門徒 (Disciple of Varashta)<br>主題 防禦、抗性與承傷 | 30265, 64223 |
| 42151 | The Grand Heist〔繁中待核對〕 | — | Infiltrator<br>[1]：Maligaro's Perfection〔繁中待核對〕／Grants Item: Maligaro's Perfection〔繁中待核對〕<br>[2]：Izaro's Prototype〔繁中待核對〕／Grants Skill: Izaro's Prototype〔繁中待核對〕<br>[3]：Cadigan's Masterwork〔繁中待核對〕／Grants Skill: Cadigan's Masterwork〔繁中待核對〕<br>旗標 isMultipleChoiceVariant | 37563, 43555, 49902 |
| 34313 | 微小損害 (The Lesser Harm) | 敵人對你的暴擊率不幸 (Enemy Critical Hit Chance against you is Unlucky)<br>敵人對你的擊中傷害不幸 (Damage of Enemies Hitting you is Unlucky) | 先知 (Oracle)<br>主題 暴擊與傷害條件 | 378, 25092 |
| 4367 | 姆哈查之贈 (The Mhacha's Gift) | Dodging can expend up to 3 Owl Feathers, granting Primal Bounty 100% more〔繁中待核對〕<br>每消耗一片羽毛, 賊予原始賞金 100% 更多強化效果 (Empowerment effect per additional Feather expended)<br>加速50% 獲得貓頭鷹羽毛的速度〔套用數值〕 (Gain Owl Feathers 50% faster) | 靈魂行者 (Spirit Walker) | 41085 |
| 765 | The Mórrigan's Balance〔繁中待核對〕 | Companions gain added Attack damage equal to 60% of your main hand Weapon's damage〔繁中待核對〕 | 靈魂行者 (Spirit Walker)<br>主題 攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 21519 |
| 39887 | 自然秩序 (The Natural Order) | Tame Beast can capture Unique Beasts〔繁中待核對〕<br>Can have up to one Unique Tamed Beast summoned〔繁中待核對〕<br>Unique Tamed Beasts have 30% increased movement speed〔繁中待核對〕<br>Unique Tamed Beasts are Possessed by random Azmeri Spirits, changing every 20 seconds〔繁中待核對〕 | 靈魂行者 (Spirit Walker)<br>主題 移動、攻速與施法速度 | 45228 |
| 63236 | 魂魄永恆不息 (The Soul Springs Eternal) | 主要技能獲得35% 更多能量〔套用數值〕 (Meta Skills gain 35% more Energy)<br>主要技能增加50% 保留效率〔套用數值〕 (Meta Skills have 50% increased Reservation Efficiency) | 祈靈者 (Invoker)<br>主題 魔力、精魂與成本 | 13065 |
| 9029 | The Storm Lord〔繁中待核對〕 | 擊中的閃電傷害不會貢獻至感電幅度 (Lightning damage from Hits does not Contribute to Shock Chance)<br>擊中造成的閃電傷害會貢獻至觸電累積 (Lightning damage from Hits Contributes to Electrocution Buildup)<br>Targets you Electrocute are Shocked〔繁中待核對〕 | Master at Arms<br>主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 635 |
| 5571 | 未見之道 (The Unseen Path) | 踏上未屢之道 (Walk the Paths Not Taken) | 先知 (Oracle) | 11335, 47190 |
| 3781 | Threads of Chaos〔繁中待核對〕 | — | 夏烏拉侍僧 (Acolyte of Chayula)<br>[1]：Weaving Fire〔繁中待核對〕／擊中造成的混沌傷害也會貢獻至易燃和點燃幅度 (Chaos Damage from Hits also Contributes to Flammability and Ignite Magnitudes)<br>[2]：Weaving Cold〔繁中待核對〕／擊中的混沌傷害也會貢獻至冰凍累積 (Chaos Damage from Hits also Contributes to Freeze Buildup)<br>[3]：Weaving Lightning〔繁中待核對〕／擊中的混沌傷害也會貢獻至感電機率 (Chaos Damage from Hits also Contributes to Shock Chance)<br>[4]：收心 (Unravelling)／賦予紛亂 (Grants Unravelling)<br>旗標 isMultipleChoiceVariant<br>主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 47344 |
| 23508 | 爆發 (Thrilling Chase) | 消耗狂怒球使你的技能獲得的增益有50% 機率加倍〔套用數值〕 (Benefits from consuming Frenzy Charges for your Skills have 50% chance to be doubled) | 銳眼 (Deadeye)<br>主題 藥劑、護符與資源層數 | 35801 |
| 34566 | Traditions of Combat〔繁中待核對〕 | Choose a culture from which to learn and unlock passive benefits〔繁中待核對〕 | Master at Arms<br>旗標 isMultipleChoice | 37, 1718, 27144, 49874 |
| 46454 | 旅者的智慧 (Traveller's Wisdom) | 能力值天賦點改為賦予增加5%傷害〔套用數值〕 (Attribute Passive Skills can instead grant 5% increased Damage)<br>Attribute Passive Skills can instead grant 5% increased Armour, Evasion and Energy Shield〔繁中待核對〕<br>能力值天賦點改為賦予增加5%消耗效率〔套用數值〕 (Attribute Passive Skills can instead grant 5% increased Cost Efficiency) | 追獵者 (Pathfinder)<br>主題 屬性與門檻、魔力、精魂與成本、防禦、抗性與承傷、暴擊與傷害條件 | 36676 |
| 22908 | 烏圖拉的貢禮 (Tribute to Utula) | 增加30%身體護甲賦予精魂〔套用數值〕 (Body Armour grants 30% increased Spirit) | 奇塔弗工匠 (Smith of Kitava)<br>主題 魔力、精魂與成本、防禦、抗性與承傷 | 9988 |
| 62321 | Tsoatha's Blessing〔繁中待核對〕 | Gain added Lightning Attack damage equal to 30% of thrown weapon's Lightning damage〔繁中待核對〕 | Master at Arms<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 635 |
| 62523 | 季節循環 (Turning of the Seasons) | 獲得10%傷害的額外隨機元素傷害〔套用數值〕 (Gain 10% of Damage as Extra Damage of a random Element)<br>你存在中的敵人有曝曬 (Enemies in your Presence have Exposure) | 薩滿 (Shaman)<br>主題 法術、元素與穿透、暴擊與傷害條件 | 26063, 28022 |
| 52068 | 靈龜之符 (Turtle Charm) | You take 15% of damage from Blocked Hits〔繁中待核對〕<br>最大格擋機率為75%〔套用數值〕 (Maximum Block chance is 75%) | 戰爭使者 (Warbringer)<br>主題 防禦、抗性與承傷、暴擊與傷害條件、藥劑、護符與資源層數 | 10072 |
| 58747 | 終極指令 (Ultimate Command) | Grants Skill: Time Freeze〔繁中待核對〕 | 時空幻術師 (Chronomancer)<br>主題 中毒、流血與其他異常 | 32856 |
| 3605 | 無縛安可 (Unbound Encore) | Grants Skill: Time Snap〔繁中待核對〕 | 時空幻術師 (Chronomancer) | 1579, 32856 |
| 34785 | 展露之指 (Unfurled Finger) | 戒指欄位 +1 (+1 Ring Slot) | 儀式行者 (Ritualist) | 3223, 17058, 42017, 58574 |
| 1988 | 火力全開！ (Unleash Hell!) | Grants Skill: Supporting Fire〔繁中待核對〕 | 智勇軍師 (Tactician)<br>主題 法術、元素與穿透 | 762 |
| 52374 | 無名心木 (Unnamed Heartwood) | +1 召喚圖騰的最大數量 (+1 to maximum number of Summoned Totems)<br>Totems die 6 seconds after their Life is reduced to 0〔繁中待核對〕<br>50% increased Cost Efficiency of Skills used by Totems〔繁中待核對〕 | 先知 (Oracle)<br>主題 生命與回復、魔力、精魂與成本、召喚、同伴、圖騰與變形 | 15275 |
| 2810 | 瓦拉什塔的直覺 (Varashta's Intuition) | 承受的100%元素傷害 在減少生命之前會先減少魔力〔套用數值〕 (100% of Elemental Damage is taken from Mana before Life) | 瓦拉什塔門徒 (Disciple of Varashta)<br>主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 9843 |
| 13174 | Vassal of K'Tash〔繁中待核對〕 | Grants Skill: Demon Magus〔繁中待核對〕 | 獄火師 (Infernalist) | 23880 |
| 23416 | 活力虹吸 (Vitality Siphon) | 法術傷害的20% 轉化為生命偷取〔套用數值〕 (20% of Spell Damage Leeched as Life) | 血法師 (Blood Mage)<br>主題 生命與回復、法術、元素與穿透、暴擊與傷害條件 | 48551, 59342 |
| 41401 | Vivid Stampede〔繁中待核對〕 | 每移動一公尺獲得一個靈現靈火, 上限為 3 個 (Gain a Vivid Wisp for every 10 metres you move, up to a maximum of 3)<br>Expend all Vivid Wisps to trigger Vivid Stampede when you Attack〔繁中待核對〕<br>Grants Skill: Vivid Stampede〔繁中待核對〕 | 靈魂行者 (Spirit Walker)<br>主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 26294, 62702 |
| 50098 | 夢醒 (Waking Dream) | Grants Skill: Into the Breach〔繁中待核對〕 | 夏烏拉侍僧 (Acolyte of Chayula) | 1347, 11771, 47344 |
| 56149 | Warband: Fighting〔繁中待核對〕 | Select a Warband to reveal new Passive Skills〔繁中待核對〕 | Master at Arms | 635 |
| 65349 | Warband: Introduction〔繁中待核對〕 | Select a Warband to reveal new Passive Skills〔繁中待核對〕 | Master at Arms | 635 |
| 36093 | Warband: Mastery〔繁中待核對〕 | Select a Warband to reveal new Passive Skills〔繁中待核對〕 | Master at Arms | 635 |
| 2714 | Warband: Training〔繁中待核對〕 | Select a Warband to reveal new Passive Skills〔繁中待核對〕 | Master at Arms | 635 |
| 47097 | 戰爭之哮 (Warcaller's Bellow) | 戰吼引爆附近屍體，造成相當於其25% 生命的物理傷害〔套用數值〕 (Warcries Explode Corpses dealing 25% of their Life as Physical Damage)<br>Warcries do not expend their Cooldown when used〔繁中待核對〕 | 戰爭使者 (Warbringer)<br>主題 生命與回復、暴擊與傷害條件、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 1994 |
| 16249 | 看看我怎麼辦事的 (Watch How I Do It) | 你存在範圍內的友方獲得相當於 (Allies in your Presence gain added Attack Damage equal)<br>你主手武器傷害25% 的附加攻擊傷害〔套用數值〕 (to 25% of your main hand Weapon's damage) | 智勇軍師 (Tactician)<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 32560 |
| 51546 | 山巒之道 (Way of the Mountain) | 當你禁錮敵人時其每點強度都會使你擁有 100% 滿溢機率獲得山嶺教誨, 最多 30 (100% Surpassing chance per enemy Power to gain Mountain's Teachings on Immobilising an enemy, up to a maximum of 30)<br>當你被擊中, 使用或持續一個受益於山嶺教誨的攻擊時, 失去一層山嶺教誨 (Lose a Mountain's Teaching when you are Hit, or when you use or Sustain an Attack that benefits from Mountain's Teachings) | 武聖 (Martial Artist)<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 37604 |
| 39595 | 石拳之道 (Way of the Stonefist) | Gloves you equip have their Base Type transformed to Fists of Stone while equipped, and〔繁中待核對〕<br>their Explicit Modifiers are transformed into more powerful related Modifiers〔繁中待核對〕<br>無視裝備手套的能力值需求 (Ignore Attribute Requirements to equip Gloves) | 武聖 (Martial Artist)<br>主題 屬性與門檻 | 52295 |
| 8272 | 武器大師 (Weapon Master) | 100 Passive Skill Points become Weapon Set Skill Points〔繁中待核對〕 | 女巫獵人 (Witchhunter)<br>主題 攻擊、武器與投射物、掉落、珠寶與天賦結構 | 51737 |
| 18378 | Weapon Mastery: Bombardment〔繁中待核對〕 | Repeatable Attacks have 20% chance to Repeat an additional time〔繁中待核對〕<br>Projectiles have 50% additional chance to Chain〔繁中待核對〕<br>Targets can be affected by +1 of your Poisons at the same time〔繁中待核對〕 | Master at Arms<br>旗標 isFreeAllocate<br>主題 攻擊、武器與投射物、中毒、流血與其他異常 | 50042 |
| 18262 | Weapon Mastery: Consideration〔繁中待核對〕 | +15% to Block chance〔繁中待核對〕<br>增加10%精魂〔套用數值〕 (10% increased Spirit)<br>Fissures Branch an additional time〔繁中待核對〕 | Master at Arms<br>旗標 isFreeAllocate<br>主題 魔力、精魂與成本、防禦、抗性與承傷、攻擊、武器與投射物 | 50042 |
| 13437 | Weapon Mastery: Conviction〔繁中待核對〕 | 20% of Blood Loss on enemies Leeched as Life on Killing Blow〔繁中待核對〕<br>Physical Damage with Hits is Lucky〔繁中待核對〕<br>Final Strikes can be performed twice in succession〔繁中待核對〕 | Master at Arms<br>旗標 isFreeAllocate<br>主題 生命與回復、攻擊、武器與投射物、暴擊與傷害條件 | 50042 |
| 46444 | Weapon Mastery: Determination〔繁中待核對〕 | Intimidate enemies in your Presence on kill〔繁中待核對〕<br>Parried Debuff lasts for an additional +1 second〔繁中待核對〕<br>Your Strikes are Vampirically Boosted once every 6 seconds〔繁中待核對〕 | Master at Arms<br>旗標 isFreeAllocate<br>主題 攻擊、武器與投射物 | 50042 |
| 8478 | Weapon Mastery: Malice〔繁中待核對〕 | Hits with Empowered Attacks Impale〔繁中待核對〕<br>Ambushing Hits inflict Corrupted Blood equal to 30% of Damage〔繁中待核對〕<br>+5 to Maximum Darkness〔繁中待核對〕 | Master at Arms<br>旗標 isFreeAllocate<br>主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數、陷阱、擲彈、潛行與伏擊 | 50042 |
| 49122 | Weapon Mastery: Pinpoint〔繁中待核對〕 | 20% 更多點燃持續時間〔套用數值〕 (20% more Ignite duration)<br>增加20% 冷卻恢復速度〔套用數值〕 (20% increased Cooldown Recovery Rate)<br>在移動時使用技能有20% 更少移動速度懲罰〔套用數值〕 (20% less Movement Speed Penalty from using Skills while moving) | Master at Arms<br>旗標 isFreeAllocate<br>主題 生命與回復、移動、攻速與施法速度、攻擊、武器與投射物、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 50042 |
| 32805 | Weapon Mastery: Ruin〔繁中待核對〕 | 打擊造成擴散傷害 (Strikes deal Splash Damage)<br>Generate 1 Glory when you kill an enemy〔繁中待核對〕<br>戰吼強化額外 1 次攻擊 (Warcries Empower an additional Attack) | Master at Arms<br>旗標 isFreeAllocate<br>主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數、詛咒、印記、捷與戰吼 | 50042 |
| 27667 | 血肉低語 (Whispers of the Flesh) | 被你詛咒的目標減少100%生命回復率〔套用數值〕 (Targets Cursed by you have 100% reduced Life Regeneration Rate)<br>被你詛咒的目標有至少15%生命保留〔套用數值〕 (Targets Cursed by you have at least 15% of Life Reserved) | 血法師 (Blood Mage)<br>主題 生命與回復 | 30071 |
| 10371 | 待價而沽 (Whoever Pays Best) | 旗幟每秒獲得5榮耀〔套用數值〕 (Banners gain 5 Glory per second)<br>Skills can store up to double their maximum Glory〔繁中待核對〕 | 智勇軍師 (Tactician)<br>主題 藥劑、護符與資源層數 | 42845 |
| 62743 | Wild Protector〔繁中待核對〕 | Grants Skill: Wild Protector〔繁中待核對〕 | 靈魂行者 (Spirit Walker) | 21519, 37769 |
| 62804 | 荒林堅毅 (Wildwood Persistence) | 元素傷害也會貢獻至流血幅度 (Elemental Damage also Contributes to Bleeding Magnitude)<br>免疫腐化之血 (Immune to Corrupted Blood)<br>每損失 5% 未保留生命，增加 10% 生命恢復率 (10% increased Life Recovery rate per 5% missing Unreserved Life) | 儀式行者 (Ritualist)<br>主題 生命與回復、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 58149 |
| 42253 | 聖賢智慧 (Wisdom of the Maji) | 獲得符文和魔偶上的羈絆詞綴 (Gain the benefits of Bonded modifiers on Runes and Idols) | 薩滿 (Shaman) | 33824 |
| 3704 | 女巫殺手 (Witchbane) | 敵人有等同於其最大生命30% 的專注上限〔套用數值〕 (Enemies have Maximum Concentration equal to 30% of their Maximum Life)<br>擊中敵人時，破壞相當於造成傷害100% 的專注〔套用數值〕 (Break enemy Concentration on Hit equal to 100% of Damage Dealt)<br>Enemies regain 10% of Concentration every second if they haven't lost Concentration in the past 5 seconds〔繁中待核對〕 | 女巫獵人 (Witchhunter)<br>主題 生命與回復、暴擊與傷害條件 | 25172, 32559 |
| 40915 | 堅木之壘 (Wooden Wall) | 擊中傷害在扣除你的生命前，其30% 傷害先從距離你最近的圖騰扣除生命〔套用數值〕 (30% of Damage from Hits is taken from your nearest Totem's Life before you) | 戰爭使者 (Warbringer)<br>主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 48682 |
| 37078 | 狂熱裁決 (Zealous Inquisition) | 10% chance for Enemies you Kill to Explode, dealing 100%〔繁中待核對〕<br>其最大生命 100% 的物理傷害 (of their maximum Life as Physical Damage)<br>對於不死族和惡魔，該機率加倍 (Chance is doubled against Undead and Demons) | 女巫獵人 (Witchhunter)<br>主題 生命與回復、暴擊與傷害條件 | 20830 |

## 昇華起點（26）

| 節點 ID | 名稱 | 詞綴 | 昇華／選項／附註 | 相鄰節點 ID |
| --- | --- | --- | --- | --- |
| 74 | 夏烏拉侍僧 (Acolyte of Chayula) | — | 夏烏拉侍僧 (Acolyte of Chayula) | 1347, 17923, 24475, 25885, 32771, 36788, 44683 |
| 41736 | 亞馬遜 (Amazon) | — | 亞馬遜 (Amazon) | 2702, 5563, 6109, 35033, 46071, 50459, 60662 |
| 5162 | 刺客 (Assassin) | — | 刺客 (Assassin) | 10414, 25344, 33215, 42596, 43404, 44683, 49159 |
| 59822 | 血法師 (Blood Mage) | — | 血法師 (Blood Mage) | 8415, 54447 |
| 33812 | 野蠻 (Brute) | — | 戰爭使者 (Warbringer) | 1994, 18585, 25935, 38769, 39365, 47175 |
| 22147 | 時空幻術師 (Chronomancer) | — | 時空幻術師 (Chronomancer) | 1579, 18678, 27990, 43128, 50219, 54194, 54447 |
| 46990 | 銳眼 (Deadeye) | — | 銳眼 (Deadeye) | 3987, 24295, 39723, 49165, 50459, 61461 |
| 8305 | 瓦拉什塔門徒 (Disciple of Varashta) | — | 瓦拉什塔門徒 (Disciple of Varashta) | 9843, 13289, 30265, 32705, 34207, 35880, 54447, 56783 |
| 55536 | 賭徒 (Gambler) | — | 古靈軍團 (Gemling Legionnaire) | 1442, 3084, 34882, 50986 |
| 32699 | 獄火師 (Infernalist) | — | 獄火師 (Infernalist) | 7793, 23880, 24135, 39470, 54447, 63484, 64379 |
| 45406 | Infiltrator〔繁中待核對〕 | — | Infiltrator | 1894, 4991, 13317, 30803, 36668, 44683, 56451 |
| 39383 | Knight〔繁中待核對〕 | — | Knight | 3731, 15395, 19198, 50986, 55891, 60949 |
| 11495 | 武聖 (Martial Artist) | — | 武聖 (Martial Artist) | 20437, 34081, 36643, 37604, 44683, 52295, 53280 |
| 62386 | Master at Arms〔繁中待核對〕 | — | Master at Arms | 34463, 42459, 45394, 50986 |
| 9994 | 元素大師 (Master of the Elements) | — | 祈靈者 (Invoker) | 13065, 17268, 23415, 25434, 27686, 44357, 44683 |
| 23710 | 死靈師 (Necromancer) | — | 巫妖 (Lich) | 2995, 33141, 39241, 51142, 54447, 58751, 62797 |
| 42761 | 先知 (Oracle) | — | 先知 (Oracle) | 11335, 15275, 21284, 25092, 39659, 56505, 61525 |
| 1583 | 追獵者 (Pathfinder) | — | 追獵者 (Pathfinder) | 16, 9798, 12183, 14508, 39292, 49503, 50459 |
| 36365 | 儀式行者 (Ritualist) | — | 儀式行者 (Ritualist) | 11776, 17058, 22661, 42017, 50459, 58149, 58574, 60859 |
| 35535 | 薩滿 (Shaman) | — | 薩滿 (Shaman) | 1855, 28022, 33824, 54512, 61525, 61722 |
| 5852 | 奇塔弗工匠 (Smith of Kitava) | — | 奇塔弗工匠 (Smith of Kitava) | 5386, 9988, 14960, 20895, 47175, 47236 |
| 63493 | 靈魂行者 (Spirit Walker) | — | 靈魂行者 (Spirit Walker)<br>主題 魔力、精魂與成本 | 5733, 26294, 28254, 37769, 45228, 50459, 62424 |
| 40721 | 風暴編織者 (Stormweaver) | — | 風暴編織者 (Stormweaver) | 12488, 13673, 44484, 49759, 54447, 64789, 65413 |
| 36252 | 智勇軍師 (Tactician) | — | 智勇軍師 (Tactician) | 762, 12054, 29162, 46522, 50986, 54892 |
| 32534 | 泰坦 (Titan) | — | 泰坦 (Titan) | 13715, 19424, 29323, 35453, 47175, 51690 |
| 7120 | 女巫獵人 (Witchhunter) | — | 女巫獵人 (Witchhunter) | 20830, 25172, 43131, 50986, 51737, 61897 |

## 核心天賦（1066）

| 節點 ID | 名稱 | 詞綴 | 昇華／選項／附註 | 相鄰節點 ID |
| --- | --- | --- | --- | --- |
| 47569 | A Debt to Darkness〔繁中待核對〕 | +5 to Maximum Darkness〔繁中待核對〕<br>20% increased Shade duration〔繁中待核對〕 | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 162, 39155 |
| 16330 | A Thirst for More〔繁中待核對〕 | Recover 3% of maximum Life on Kill if you have used a Life Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、藥劑、護符與資源層數 | 27603, 64446 |
| 7338 | 貶抑 (Abasement) | 暈眩恢復增加 20% (20% increased Stun Recovery)<br>Add 30% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕 | 主題 生命與回復、防禦、抗性與承傷、中毒、流血與其他異常 | 52060, 59799 |
| 43082 | 加速 (Acceleration) | 增加 3% 移動速度 (3% increased Movement Speed)<br>增加6%技能速度〔套用數值〕 (6% increased Skill Speed) | 主題 移動、攻速與施法速度 | 3431 |
| 12822 | 可適應攻擊 (Adaptable Assault) | 若你過去 8 秒內造成一次投射物攻擊擊中 , 近戰打擊範圍 +0.4 公尺 (+0.4 metres to Melee Strike Range if you've dealt a Projectile Attack Hit in the past eight seconds)<br>如果你在過去 8 秒內以近戰擊中，則投射物有25% 機率分岔〔套用數值〕 (Projectiles have 25% chance to Fork if you've dealt a Melee Hit in the past eight seconds) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 5826, 9572, 46705 |
| 43250 | 適應皮膚 (Adaptive Skin) | +1% to Maximum Resistances of each Elemental Damage Type you have been Hit with Recently〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件 | 22697, 34818, 35404, 43077 |
| 35876 | 告誡者 (Admonisher) | 增加 25% 戰吼施放速度 (25% increased Warcry Speed)<br>增加25% 戰吼冷卻時間恢復率〔套用數值〕 (25% increased Warcry Cooldown Recovery Rate) | 主題 生命與回復、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 27540, 35977, 53194 |
| 17340 | 腎上腺素 (Adrenaline Rush) | 近期內你若有擊敗敵人，則移動速度增加4%〔套用數值〕 (4% increased Movement Speed if you've Killed Recently)<br>若你近期有擊殺，增加8% 攻擊速度〔套用數值〕 (8% increased Attack Speed if you've killed Recently) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 40341, 62051 |
| 43829 | 先進彈藥 (Advanced Munitions) | 增加25%投射物造成異常狀態的機率〔套用數值〕 (25% increased chance to inflict Ailments with Projectiles) | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 45576, 51944 |
| 4295 | 逆向增長 (Adverse Growth) | 減少 20% 生命回復率 (20% reduced Life Regeneration rate)<br>20% 的承受傷害補償為魔力〔套用數值〕 (20% of Damage taken Recouped as Mana) | 主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷、暴擊與傷害條件 | 34248, 62122 |
| 51335 | 痛苦執行 (Affliction Enforcer) | 增加40%易燃幅度〔套用數值〕 (40% increased Flammability Magnitude)<br>增加 20% 冰凍累積 (20% increased Freeze Buildup)<br>增加 20% 感電機率 (20% increased chance to Shock) | Witch：鋸齒碎片 (Jagged Shards)／獲得相當於傷害5% 的額外物理傷害〔套用數值〕 (Gain 5% of Damage as Extra Physical Damage)<br>增加 20% 物理傷害 (20% increased Physical Damage)<br>旗標 isSwitchable<br>主題 暴擊與傷害條件、中毒、流血與其他異常 | 5726, 51968, 58362 |
| 4716 | 殘像 (Afterimage) | 若你近期擊中過一名敵人，增加60% 閃避〔套用數值〕 (60% increased Evasion Rating if you have Hit an Enemy Recently)<br>在移動時使用技能會減少 5% 移動速度懲罰 (5% reduced Movement Speed Penalty from using Skills while moving) | 主題 防禦、抗性與承傷、移動、攻速與施法速度、暴擊與傷害條件 | 24748 |
| 50253 | 餘震 (Aftershocks) | 你所使用的重擊技能增加30% 餘震範圍效果〔套用數值〕 (Slam Skills you use yourself have 30% increased Aftershock Area of Effect) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 41493 |
| 59938 | 元素對抗 (Against the Elements) | 增加30%元素異常狀態門檻〔套用數值〕 (30% increased Elemental Ailment Threshold)<br>減少15%你身上的減益效果緩速程度〔套用數值〕 (15% reduced Slowing Potency of Debuffs on You) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 50757, 62303 |
| 6655 | 加劇 (Aggravation) | 攻擊擊中會加劇目標身上任何超過4秒的流血〔套用數值〕 (Attack Hits Aggravate any Bleeding on targets which is older than 4 seconds) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 315, 40336, 43601 |
| 8896 | 敏捷衝刺者 (Agile Sprinter) | 衝刺期間增加100% 閃避值〔套用數值〕 (100% increased Evasion Rating while Sprinting) | 主題 防禦、抗性與承傷 | 12800 |
| 56493 | 敏捷演替 (Agile Succession) | 增加 6% 攻擊速度 (6% increased Attack Speed)<br>若你近期擊中過一名敵人，增加30% 閃避〔套用數值〕 (30% increased Evasion Rating if you have Hit an Enemy Recently) | 主題 防禦、抗性與承傷、移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 47895, 51522 |
| 43088 | 慘痛災禍 (Agonising Calamity) | 受瘟疫之捷影響時，增加40% 混沌傷害〔套用數值〕 (40% increased Chaos Damage while affected by Herald of Plague)<br>受鮮血之捷影響時，增加40% 物理傷害〔套用數值〕 (40% increased Physical Damage while affected by Herald of Blood) | 主題 法術、元素與穿透、暴擊與傷害條件、詛咒、印記、捷與戰吼 | 178, 6988, 28835 |
| 55817 | 煉金之油 (Alchemical Oil) | 增加40% 曝曬效果〔套用數值〕 (40% increased Exposure Effect) | 主題 法術、元素與穿透 | 37092, 58674 |
| 43854 | 萬眾歸一 (All For One) | 減少20%存在範圍的效果範圍〔套用數值〕 (20% reduced Presence Area of Effect)<br>增加 12% 範圍效果 (12% increased Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 52038, 65493 |
| 58016 | 純然天性 (All Natural) | +5% 全部元素抗性 (+5% to all Elemental Resistances)<br>增加 30% 元素傷害 (30% increased Elemental Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 42205, 49537, 55101 |
| 48974 | 換腦化學 (Altered Brain Chemistry) | 增加40%藥劑的魔力恢復〔套用數值〕 (40% increased Mana Recovery from Flasks)<br>10% increased Mana Recovery Rate if you've used a Mana Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 10738, 38296, 47418, 63517 |
| 23764 | 交流電 (Alternating Current) | 若你近期感電過敵人，增加25% 魔力回復率〔套用數值〕 (25% increased Mana Regeneration Rate if you have Shocked an Enemy Recently)<br>你所施加之感電的幅度增加 20% (20% increased Magnitude of Shock you inflict) | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件、中毒、流血與其他異常 | 35503 |
| 20558 | 部族之上 (Among the Hordes) | 增加 3% 移動速度 (3% increased Movement Speed)<br>增加15%攻擊傷害〔套用數值〕 (15% increased Attack Damage)<br>召喚物增加 10% 移動速度 (Minions have 10% increased Movement Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 40105 |
| 2575 | 先祖迅捷 (Ancestral Alacrity) | 增加 30% 圖騰放置速度 (30% increased Totem Placement speed)<br>若你近期召喚過圖騰，增加8%攻擊和施放速度〔套用數值〕 (8% increased Attack and Cast Speed if you've summoned a Totem Recently) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 11292, 65154 |
| 26339 | 先祖詭計 (Ancestral Artifice) | +1 to maximum number of Summoned Totems which use Melee Attacks〔繁中待核對〕<br>增加20% 圖騰設置範圍〔套用數值〕 (20% increased Totem Placement range) | 主題 攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 11014, 31017, 64405 |
| 6681 | Ancestral Blockade〔繁中待核對〕 | 擊中傷害在扣除你的生命前，其8% 傷害先從距離你最近的圖騰扣除生命〔套用數值〕 (8% of Damage from Hits is taken from your nearest Totem's Life before you)<br>圖騰每秒回復2% 最大生命〔套用數值〕 (Totems Regenerate 2% of maximum Life per second) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 26397 |
| 27049 | Ancestral Boon〔繁中待核對〕 | +30 最大魔力 (+30 to maximum Mana)<br>30% increased Mana Cost Efficiency of Skills used by Totems〔繁中待核對〕 | 主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 26608, 50522 |
| 5728 | 遠古神盾 (Ancient Aegis) | 來自已裝備身體護甲的護甲值增加60%〔套用數值〕 (60% increased Armour from Equipped Body Armour)<br>增加60%已裝備身體護甲的能量護盾〔套用數值〕 (60% increased Energy Shield from Equipped Body Armour) | 主題 防禦、抗性與承傷 | 7960, 14439, 58138 |
| 45422 | 憤怒管理 (Anger Management) | +15 to Maximum Rage〔繁中待核對〕<br>盛怒的固有損失200%更快開始〔套用數值〕 (200% faster start of inherent Rage loss) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 34181 |
| 62431 | 法術 (Anticipation) | 增加25%被封印的技能獲取封印的頻率〔套用數值〕 (Sealed Skills have 25% increased Seal gain frequency) | — | 11722 |
| 38398 | 天啟 (Apocalypse) | 減少 30% 傷害 (30% reduced Damage)<br>+8% to Critical Hit Chance of Herald Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 2211, 3921, 8154 |
| 2226 | Apostle of Decay〔繁中待核對〕 | 減少10%最大能量護盾〔套用數值〕 (10% reduced maximum Energy Shield)<br>減少 10% 最大生命 (10% reduced maximum Life)<br>41% increased Decay inflicted〔繁中待核對〕 | 主題 生命與回復、防禦、抗性與承傷 | 45922, 54100 |
| 46224 | 秘能鍊金術 (Arcane Alchemy) | 魔力藥劑每秒獲得0.25充能〔套用數值〕 (Mana Flasks gain 0.25 charges per Second)<br>+10 智慧 (+10 to Intelligence) | 主題 屬性與門檻、魔力、精魂與成本、藥劑、護符與資源層數 | 24045, 45019, 49799 |
| 14324 | 秘能之花 (Arcane Blossom) | 增加 15% 魔力恢復率 (15% increased Mana Recovery rate) | 主題 生命與回復、魔力、精魂與成本 | 1468 |
| 19044 | 秘能強化 (Arcane Intensity) | 3% increased Spell Damage per 100 maximum Mana〔繁中待核對〕 | 主題 魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 4828, 53188 |
| 46972 | 秘能混合物 (Arcane Mixtures) | 10% increased Cast Speed if you've used a Mana Flask in the past 8 seconds〔繁中待核對〕<br>魔力藥劑每秒獲得0.25充能〔套用數值〕 (Mana Flasks gain 0.25 charges per Second) | 主題 魔力、精魂與成本、移動、攻速與施法速度、藥劑、護符與資源層數 | 17706, 54783 |
| 16940 | 奧術本質 (Arcane Nature) | 當你有秘能波動，增加12% 效果範圍〔套用數值〕 (12% increased Area of Effect while you have Arcane Surge)<br>擁有【秘術增強】時法術傷害增加30%〔套用數值〕 (30% increased Spell Damage while you have Arcane Surge) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 25446, 32078 |
| 46124 | 秘術痕跡 (Arcane Remnants) | Regenerate 2% of maximum Mana per second if you have collected a Remnant Recently〔繁中待核對〕 | 主題 魔力、精魂與成本、暴擊與傷害條件、藥劑、護符與資源層數 | 17216, 37593 |
| 42045 | 暴風雪御法者 (Archon of the Blizzard) | 當你開始充能能量護盾時獲得 元素統治者 (Gain Elemental Archon when your Energy Shield Recharge begins) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 50535, 52003, 61863 |
| 27434 | 風暴統治者 (Archon of the Storm) | 在消耗100%你的最大魔力後獲得 元素統治者〔套用數值〕 (Gain Elemental Archon after spending 100% of your Maximum Mana) | 主題 魔力、精魂與成本、法術、元素與穿透 | 15984, 41159, 51234 |
| 26926 | 亡靈統治者 (Archon of Undeath) | 15% chance to gain Archon of Undeath when you use a Command skill〔繁中待核對〕 | — | 39416, 43979, 45333 |
| 49088 | Armed Force〔繁中待核對〕 | Minions deal 30% increased Physical Damage〔繁中待核對〕 | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 17394, 48290 |
| 51820 | Arohongui's Crescent〔繁中待核對〕 | 圖騰的行動速度不能被調整至基礎值之下 (Totems' Action Speed cannot be modified to below base value)<br>50% reduced Slowing Potency of Debuffs on You while you have a Totem〔繁中待核對〕 | 主題 移動、攻速與施法速度、召喚、同伴、圖騰與變形 | 5398, 21127, 38124, 48979 |
| 12245 | 縱火者 (Arsonist) | 你造成的點燃傷害加速18%〔套用數值〕 (Ignites you inflict deal Damage 18% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 13610, 19749, 59661 |
| 58817 | 砲火打擊 (Artillery Strike) | +1 to Ballista Totem Limit〔繁中待核對〕<br>當你有圖騰時增加 15% 範圍效果 (15% increased Area of Effect while you have a Totem) | 主題 攻擊、武器與投射物、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 40597 |
| 12661 | 禁慾主義 (Asceticism) | 暈眩門檻以你能量護盾的30% 為依據，而非生命〔套用數值〕 (Stun Threshold is based on 30% of your Energy Shield instead of Life) | 主題 生命與回復、防禦、抗性與承傷、中毒、流血與其他異常 | 18895, 34984 |
| 48549 | Aspect of the Sisters〔繁中待核對〕 | 增加20% 曝曬效果〔套用數值〕 (20% increased Exposure Effect)<br>你所施加之非傷害型異常狀態的幅度增加20%〔套用數值〕 (20% increased Magnitude of Non-Damaging Ailments you inflict)<br>Exposure you inflict does not expire on Enemies affected by an Elemental Ailment〔繁中待核對〕 | 解鎖資料 nodes={ [1]=24344, [2]=29530, [3]=53835 }<br>主題 法術、元素與穿透、中毒、流血與其他異常 | 24344, 29530, 53835 |
| 27388 | 野心天才 (Aspiring Genius) | 增加 20% 魔力回復率 (20% increased Mana Regeneration Rate)<br>當你暴擊時，有 10% 機率獲得秘能波動 (10% chance to Gain Arcane Surge when you deal a Critical Hit) | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 24551, 28578 |
| 35560 | 任你指揮 (At your Command) | 在你存在範圍內每種不同的持續召喚物都會增加10%召喚物的 號令技能傷害〔套用數值〕 (Minions deal 10% increased Damage with Command Skills for each different type of Persistent Minion in your Presence) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 41511 |
| 17696 | 增幅血肉 (Augmented Flesh) | 賦予2個額外技能槽〔套用數值〕 (Grants 2 additional Skill Slots) | — | — |
| 20397 | 權威 (Authority) | 增加10% 冷卻恢復速度〔套用數值〕 (10% increased Cooldown Recovery Rate)<br>攻擊增加15% 效果範圍〔套用數值〕 (15% increased Area of Effect for Attacks) | 主題 生命與回復、攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 4577, 8556, 24813 |
| 28272 | Autumn Forest〔繁中待核對〕 | 生命藥劑每秒獲得0.25充能〔套用數值〕 (Life Flasks gain 0.25 charges per Second)<br>20% increased Skill Effect Duration for Plant Skills〔繁中待核對〕<br>增加 20% 物理傷害 (20% increased Physical Damage) | 主題 生命與回復、暴擊與傷害條件、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 1990, 3597, 13857, 27512 |
| 31356 | Avalanche〔繁中待核對〕 | Fragment Skills have 30% reduced Detonation Time〔繁中待核對〕<br>Fragment Skills fire 1 additional Projectiles〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 5374, 46533 |
| 50673 | 避免偏斜 (Avoiding Deflection) | -5% to amount of Damage Prevented by Deflection〔繁中待核對〕<br>增加20% 偏斜值〔套用數值〕 (20% increased Deflection Rating) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 58526, 62427 |
| 33059 | 重返戰鬥 (Back in Action) | 暈眩恢復增加80%〔套用數值〕 (80% increased Stun Recovery) | 主題 生命與回復、中毒、流血與其他異常 | 2841, 20205 |
| 53853 | 備案 (Backup Plan) | 增加20% 護甲值和閃避值〔套用數值〕 (20% increased Armour and Evasion Rating)<br>若你近期被擊中，增加40% 閃避值〔套用數值〕 (40% increased Evasion Rating if you have been Hit Recently)<br>若你近期沒有被擊中，增加 40% 護甲 (40% increased Armour if you haven't been Hit Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 36170, 57320 |
| 42914 | 球和鎖鏈 (Ball and Chain) | 增加15% 鏈錘傷害〔套用數值〕 (15% increased Damage with Flails)<br>增加6% 鏈錘攻擊速度〔套用數值〕 (6% increased Attack Speed with Flails) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 33393, 50847 |
| 62455 | 掌旗手 (Bannerman) | 離開區域後，鬥旗增益效果會多留存2秒〔套用數值〕 (Banner Buffs linger on you for 2 seconds after you leave the Area) | 主題 冷卻、範圍、持續時間與觸發 | 11752, 62258 |
| 50562 | 野蠻力量 (Barbaric Strength) | 增加35%暴擊傷害加成〔套用數值〕 (35% increased Critical Damage Bonus)<br>增加 10% 技能魔力消耗 (10% increased Mana Cost of Skills)<br>+15 力量 (+15 to Strength) | 主題 屬性與門檻、魔力、精魂與成本、暴擊與傷害條件 | 41665, 43142 |
| 22817 | Barbed Head〔繁中待核對〕 | 你造成的流血傷害加速12%〔套用數值〕 (Bleeding you inflict deals damage 12% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 22962, 29065, 55724 |
| 50062 | 維納利斯之障 (Barrier of Venarius) | 增加 20% 最大能量護盾 (20% increased maximum Energy Shield)<br>25% reduced Armour Break taken〔繁中待核對〕<br>未處於貧能量護盾狀態時，以120% 的 護甲值防禦〔套用數值〕 (Defend with 120% of Armour while not on Low Energy Shield) | 主題 防禦、抗性與承傷 | 37641, 64357 |
| 8916 | 猛擊野獸 (Bashing Beast) | 你變形期間沉重暈眩的敵人會被威嚇6秒。〔套用數值〕 (Enemies you Heavy Stun while Shapeshifted are Intimidated for 6 seconds) | 主題 中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 25915 |
| 37846 | 光明壁壘 (Bastion of Light) | Blind enemies 3 metres in front of you every 0.25 seconds while Blocking〔繁中待核對〕<br>Raise Shield inflicts Parried on Hit〔繁中待核對〕 | 主題 暴擊與傷害條件 | — |
| 3608 | Battle Dance〔繁中待核對〕 | 移動時增加35% 攻擊傷害〔套用數值〕 (35% increased Attack Damage while moving)<br>增加5%在移動時使用技能的移動速度懲罰〔套用數值〕 (5% increased Movement Speed Penalty from using Skills while moving) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 20749, 57619, 58827 |
| 64240 | 戰鬥狂熱 (Battle Fever) | 增加4%技能速度〔套用數值〕 (4% increased Skill Speed)<br>增加 25% 物理傷害 (25% increased Physical Damage) | 主題 移動、攻速與施法速度、暴擊與傷害條件 | 52220, 54228 |
| 37276 | 戰鬥狂熱 (Battle Trance) | +8 to Maximum Rage〔繁中待核對〕 | 主題 藥劑、護符與資源層數 | 33244, 52373 |
| 56910 | 固守戰場 (Battle-hardened) | 對你的擎中减少20% 暴擎傷害加成〔套用數值〕 (Hits against you have 20% reduced Critical Damage Bonus)<br>增加20% 護甲值和閃避值〔套用數值〕 (20% increased Armour and Evasion Rating)<br>+5 力量和敏捷 (+5 to Strength and Dexterity) | Duelist：無法觸碰 (Untouchable)／增加15%[Armour\|護甲值] (15% increased Armour)<br>增加10%格擋機率〔套用數值〕 (10% increased Block chance)<br>+5 力量和敏捷 (+5 to Strength and Dexterity)<br>Mercenary：固守戰場 (Battle-hardened)／對你的擎中减少20% 暴擎傷害加成〔套用數值〕 (Hits against you have 20% reduced Critical Damage Bonus)<br>增加20% 護甲值和閃避值〔套用數值〕 (20% increased Armour and Evasion Rating)<br>+5 力量和敏捷 (+5 to Strength and Dexterity)<br>旗標 isSwitchable<br>主題 屬性與門檻、防禦、抗性與承傷、暴擊與傷害條件 | 5407, 14926, 28510, 29328, 34061, 47150 |
| 41620 | 熊之咆吼 (Bear's Roar) | 如果你 近期變形成動物形態，增加40% 暈眩 累積〔套用數值〕 (40% increased Stun buildup if you have Shapeshifted to an Animal form Recently) | 主題 暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 14996, 23879 |
| 59720 | 野獸皮膚 (Beastial Skin) | 增加 100% 你胸甲的閃避值 (100% increased Evasion Rating from Equipped Body Armour) | 主題 防禦、抗性與承傷 | 3209, 9405, 41163 |
| 25482 | 壯漢 (Beef) | +25力量〔套用數值〕 (+25 to Strength) | 主題 屬性與門檻 | 51702, 54485, 60620, 61472 |
| 5642 | 巨獸 (Behemoth) | 增加 3% 最大生命 (3% increased maximum Life)<br>攻擊增加8% 效果範圍〔套用數值〕 (8% increased Area of Effect for Attacks)<br>10% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 生命與回復、攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 35921, 57405 |
| 10873 | 野獸狂怒 (Bestial Rage) | 近戰擊中時獲得 1 層盛怒 (Gain 1 Rage on Melee Hit)<br>Every 10 Rage also grants 12% increased Physical Damage〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 17625, 32777 |
| 15825 | 瓦特爾的風暴 (Bhatair's Storm) | +12% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快8%〔套用數值〕 (8% faster start of Energy Shield Recharge)<br>統治者增益效果恢復期加快10%〔套用數值〕 (Archon recovery period expires 10% faster)<br>增加10%你的統治者增益效果〔套用數值〕 (10% increased effect of Archon Buffs on you) | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 26592, 30393, 45736 |
| 38329 | 寒霜噬咬 (Biting Frost) | 20% reduced Freeze Duration on Enemies〔繁中待核對〕<br>增加20%被你冰凍的敵人承受的冰冷傷害〔套用數值〕 (Enemies Frozen by you take 20% increased Cold Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 8456 |
| 143 | Blackfire Brew〔繁中待核對〕 | 增加13%火焰傷害〔套用數值〕 (13% increased Fire Damage)<br>增加13%混沌傷害〔套用數值〕 (13% increased Chaos Damage)<br>Remove Ignite on you when you use a Mana Flask〔繁中待核對〕 | 主題 魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、藥劑、護符與資源層數 | 7432, 25186 |
| 21816 | Blade Capacitor〔繁中待核對〕 | 35% increased Lightning Damage while at least 5 Buried Blades are in your Presence〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件 | 62323 |
| 17029 | 捕刃者 (Blade Catcher) | 以200% 的 護甲值抵抗暴擊〔套用數值〕 (Defend with 200% of Armour against Critical Hits)<br>+15 力量 (+15 to Strength) | 主題 屬性與門檻、防禦、抗性與承傷、暴擊與傷害條件 | 45992, 52462 |
| 2394 | 刀鋒亂舞 (Blade Flurry) | 增加8%雙持時，攻擊速度〔套用數值〕 (8% increased Attack Speed while Dual Wielding) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 3131, 8872 |
| 49770 | Blade Transistor〔繁中待核對〕 | 2% increased Magnitude of Shock you inflict per Buried Blade in your Presence〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 10354 |
| 53237 | Bladekeeper〔繁中待核對〕 | 2% increased Rage effect per Buried Blade in your Presence〔繁中待核對〕 | 主題 藥劑、護符與資源層數 | 4788, 5524, 43857 |
| 32979 | Blademaster〔繁中待核對〕 | +3 to Buried Blade Limit〔繁中待核對〕 | — | 12518, 19245, 53600 |
| 25753 | 炽焰武臂 (Blazing Arms) | 增加 16% 火焰傷害 (16% increased Fire Damage)<br>增加30%易燃幅度〔套用數值〕 (30% increased Flammability Magnitude)<br>攻擊傷害增加 16% (16% increased Attack Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 14205, 25990, 63268 |
| 18308 | 出血致死 (Bleeding Out) | 你造成的流血傷害加速 10% (Bleeding you inflict deals damage 10% faster)<br>增加15% 流血持續時間〔套用數值〕 (15% increased Bleeding Duration) | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 19796 |
| 48925 | 月之祝福 (Blessing of the Moon) | 8% increased Skill Effect Duration per Enemy you've Frozen in the past 8 seconds, up to 40%〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 21985, 54887, 64572 |
| 57538 | Blighted Barbs〔繁中待核對〕 | 2% increased Magnitude of Curses you inflict on targets per Impale on them up to 20%〔繁中待核對〕 | 主題 攻擊、武器與投射物、詛咒、印記、捷與戰吼 | 50290, 50359 |
| 4423 | Blighted Blade〔繁中待核對〕 | 50% chance to Wither on Hit for 4 seconds with Ambushing Dagger Skills〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 42747, 54058 |
| 20916 | 致盲打擊 (Blinding Strike) | 10% increased Stun Buildup〔繁中待核對〕<br>增加 20% 攻擊傷害 (20% increased Attack Damage)<br>增加 10% 致盲效果 (10% increased Blind Effect) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 53698, 59355 |
| 52684 | Blistering Sandstorm〔繁中待核對〕 | 5% increased Physical Damage per Blinded Enemy in your Presence〔繁中待核對〕 | 主題 暴擊與傷害條件 | 8115, 11753, 23993 |
| 35792 | 狂怒之血 (Blood of Rage) | 你使用生命藥劑時獲得8盛怒〔套用數值〕 (Gain 8 Rage when you use a Life Flask) | 主題 生命與回復、藥劑、護符與資源層數 | 23737, 26416, 27740 |
| 49214 | 惡狼之血 (Blood of the Wolf) | 當你變形時，增加15% 生命偷取量〔套用數值〕 (15% increased amount of Life Leeched while Shapeshifted)<br>你變形期間，增加15%施加生命回復率〔套用數值〕 (15% increased Life Regeneration rate while Shapeshifted)<br>+1% to Maximum Cold Resistance while Shapeshifted〔繁中待核對〕 | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 36250, 50767 |
| 39083 | 鮮血狂襲 (Blood Rush) | 增加6%技能速度〔套用數值〕 (6% increased Skill Speed)<br>6% 技能魔力消耗轉換為生命消耗〔套用數值〕 (6% of Skill Mana Costs Converted to Life Costs) | 主題 生命與回復、魔力、精魂與成本、移動、攻速與施法速度 | 9638 |
| 48524 | 鮮血傳輸 (Blood Transfusion) | 增加 25% 生命回復率 (25% increased Life Regeneration rate)<br>25% 法術魔力消耗轉換為生命消耗〔套用數值〕 (25% of Spell Mana Cost Converted to Life Cost) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透 | 4623, 43818 |
| 54990 | 滲血 (Bloodletting) | 增加對流血中敵人20% 攻擊傷害〔套用數值〕 (20% increased Attack Damage against Bleeding Enemies)<br>你造成的流血傷害加速 10% (Bleeding you inflict deals damage 10% faster) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 9857, 40043 |
| 10772 | 嗜血的 (Bloodthirsty) | 增加20%生命偷取量〔套用數值〕 (20% increased amount of Life Leeched)<br>偷取時增加15% 傷害〔套用數值〕 (15% increased Damage while Leeching)<br>偷取時護甲值和閃避值提高30%〔套用數值〕 (30% increased Armour and Evasion Rating while Leeching) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 2119 |
| 35987 | 模糊 (Blur) | 增加 4% 移動速度 (4% increased Movement Speed)<br>增加 20% 閃避值 (20% increased Evasion Rating)<br>+10 敏捷 (+10 to Dexterity) | 主題 屬性與門檻、防禦、抗性與承傷、移動、攻速與施法速度 | 19470, 29582, 29843, 32274, 48401, 50437, 55397, 59653 |
| 42177 | 無影行蹤 (Blurred Motion) | 增加 5% 攻擊速度 (5% increased Attack Speed)<br>增加10%命中值〔套用數值〕 (10% increased Accuracy Rating)<br>移動時增加30% 閃避值〔套用數值〕 (30% increased Evasion Rating while moving) | 主題 防禦、抗性與承傷、移動、攻速與施法速度、攻擊、武器與投射物 | 11153, 47212 |
| 64299 | 振奮光環 (Bolstering Presence) | 光環技能增加12% 幅度〔套用數值〕 (Aura Skills have 12% increased Magnitudes) | Druid：災厄先驅 (Harbinger of Disaster)／增加 10% 傷害 (10% increased Damage)<br>增加 10% 範圍傷害 (10% increased Area Damage)<br>旗標 isSwitchable<br>主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 12462, 12786, 17655 |
| 26070 | 壯膽咆哮 (Bolstering Yell) | 增加30%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 30% increased Damage)<br>戰吼技能增加 30% 範圍效果 (Warcry Skills have 30% increased Area of Effect) | 主題 攻擊、武器與投射物、暴擊與傷害條件、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 35977, 62216, 62973 |
| 712 | 猿猴之羈絆 (Bond of the Ape) | 增加 12% 範圍效果 (12% increased Area of Effect)<br>增加30%盟友的範圍效果〔套用數值〕 (Companions have 30% increased Area of Effect) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 24948, 65167 |
| 1448 | 靈貓之羈絆 (Bond of the Cat) | Companions have 20% increased Movement Speed〔繁中待核對〕<br>在移動時使用技能會減少 5% 移動速度懲罰 (5% reduced Movement Speed Penalty from using Skills while moving) | 主題 移動、攻速與施法速度、召喚、同伴、圖騰與變形 | 6530, 19542, 24269 |
| 47853 | 曼巴之羈絆 (Bond of the Mamba) | 獲得 4% 物理傷害的混沌傷害 (Gain 4% of Physical Damage as extra Chaos Damage)<br>Companions gain 12% Damage as Extra Chaos Damage〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 28414, 43064 |
| 52568 | 鴞之羈絆 (Bond of the Owl) | 獲得相當於傷害6% 的額外冰冷傷害〔套用數值〕 (Gain 6% of Damage as Extra Cold Damage)<br>Companions gain 12% Damage as Extra Cold Damage〔繁中待核對〕<br>+10 智慧 (+10 to Intelligence) | 主題 屬性與門檻、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 3665, 62779 |
| 34478 | 毒蛇之羈絆 (Bond of the Viper) | 增加 16% 技能效果持續時間 (16% increased Skill Effect Duration)<br>Companions have a 10% chance to Poison on Hit〔繁中待核對〕<br>增加16%你所施加之中毒的幅度〔套用數值〕 (16% increased Magnitude of Poison you inflict) | 主題 暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 43064, 56701 |
| 5191 | 狼之羈絆 (Bond of the Wolf) | 增加 6% 攻擊速度 (6% increased Attack Speed)<br>Companions have 50% chance to gain Onslaught on Kill〔繁中待核對〕 | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 44684, 46961, 54198 |
| 33229 | 骨製戰甲 (Bone Armour) | Take -150 Physical Damage from Hits while you have Defiler〔繁中待核對〕<br>Lose 1 Defiler when you take Physical Damage from a Hit〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 6161, 64996 |
| 26563 | Bone Spike〔繁中待核對〕 | Bone Spells remove 1 Defiler if able to gain 30% increased Critical Hit Chance〔繁中待核對〕 | 主題 暴擊與傷害條件 | 6161, 48805 |
| 52618 | 野獸之賜 (Boon of the Beast) | When you Shapeshift to Human form, gain 10% increased Spell Damage per second you were Shapeshifted, up to a maximum of 80%, for 8 seconds〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 32777, 59710 |
| 15114 | 無限生長 (Boundless Growth) | 植物有20%機率立即過度生長〔套用數值〕 (Plants have a 20% chance to immediately Overgrow) | — | 71, 6356, 32859, 50184, 52592 |
| 23244 | 賞金獵人 (Bounty Hunter) | 擊殺時恢復 1% 生命 (Recover 1% of maximum Life on Kill)<br>擊殺時恢復 1% 魔力 (Recover 1% of maximum Mana on Kill)<br>增加25%撲殺門檻〔套用數值〕 (25% increased Culling Strike Threshold) | 主題 生命與回復、魔力、精魂與成本、攻擊、武器與投射物 | 6912, 21792, 49497 |
| 24721 | 凍凍腦 (Brain Freeze) | 增加 20% 冰冷傷害 (20% increased Cold Damage)<br>Enemies Frozen by you have -8% to Cold Resistance〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 30663, 32340 |
| 50498 | 頭腦風暴 (Brain Storm) | 增加 20% 閃電傷害 (20% increased Lightning Damage)<br>增加15%魔力消耗效率〔套用數值〕 (15% increased Mana Cost Efficiency) | 主題 魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 240, 43303 |
| 37806 | 分叉弩箭 (Branching Bolts) | 閃電技能有 60% 機率额外連鎖一次 (60% chance for Lightning Skills to Chain an additional time) | 主題 法術、元素與穿透 | 46157 |
| 14777 | 雙刃之力 (Bravado) | 強化攻擊期間，增加100%暈眩門檻〔套用數值〕 (100% increased Stun Threshold during Empowered Attacks)<br>增加50%強化攻擊的暈眩累積〔套用數值〕 (Empowered Attacks have 50% increased Stun Buildup) | 主題 防禦、抗性與承傷、攻擊、武器與投射物、中毒、流血與其他異常 | 20015, 59466 |
| 21453 | 破裂 (Breakage) | 增加60%護甲值破壞〔套用數值〕 (Break 60% increased Armour)<br>10% chance to Defend with 200% of Armour〔繁中待核對〕 | 主題 防禦、抗性與承傷 | 8260, 10286 |
| 39347 | 粉碎之擊 (Breaking Blows) | 30% increased Stun Buildup〔繁中待核對〕<br>若近期有暈眩敵人，增加12% 範圍效果〔套用數值〕 (12% increased Area of Effect if you have Stunned an Enemy Recently) | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 24855, 51903 |
| 7777 | 臨界點 (Breaking Point) | 增加 10% 敵人身上元素異常狀態時間 (10% increased Duration of Elemental Ailments on Enemies)<br>你所施加之非傷害型異常狀態的幅度增加 30% (30% increased Magnitude of Non-Damaging Ailments you inflict) | 主題 法術、元素與穿透、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 22873, 26739, 42205 |
| 24655 | 火焰之息 (Breath of Fire) | 傷害穿透 15% 火焰抗性 (Damage Penetrates 15% Fire Resistance)<br>+10 力量 (+10 to Strength) | 主題 屬性與門檻、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 7333, 41573 |
| 18086 | 寒冰之息 (Breath of Ice) | 傷害穿透15% 冰冷抗性〔套用數值〕 (Damage Penetrates 15% Cold Resistance)<br>+10 智慧 (+10 to Intelligence) | 主題 屬性與門檻、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 7333, 62844 |
| 61338 | 閃電之息 (Breath of Lightning) | 傷害穿透15% 閃電抗性〔套用數值〕 (Damage Penetrates 15% Lightning Resistance)<br>+10 敏捷 (+10 to Dexterity) | 主題 屬性與門檻、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 7333, 14363 |
| 9535 | 海盜兇殘 (Brinerot Ferocity) | 增加 4% 攻擊速度 (4% increased Attack Speed)<br>+8% 閃電抗性 (+8% to Lightning Resistance)<br>+30% of Armour also applies to Lightning Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 32555, 37434, 51850 |
| 48565 | 秩序使者 (Bringer of Order) | 增加 20% 傷害 (20% increased Damage)<br>增加 20% 召喚物所造成的傷害 (Minions deal 20% increased Damage) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 47242, 65328 |
| 53935 | 鹹水甲殼 (Briny Carapace) | 每當你近期遭暈眩，暈眩門檻增加100%〔套用數值〕 (100% increased Stun Threshold for each time you've been Stunned Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 10677, 25281 |
| 17600 | Brother in Arms〔繁中待核對〕 | 你的擊中所造成的生命偷取也會你的盟友也能偷取等量生命 (Leeching Life from your Hits causes your Companion to also Leech the same amount of Life) | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 10041, 18519, 32096 |
| 63541 | 輕易擺脫 (Brush Off) | 增加15%[Armour\|護甲值] (15% increased Armour)<br>Prevent +15% of Damage from Deflected Critical Hits〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 17994, 24256 |
| 5710 | 殘忍 (Brutal) | 10% increased Stun Buildup〔繁中待核對〕<br>增加 16% 近戰傷害 (16% increased Melee Damage)<br>+10 力量 (+10 to Strength) | Warrior：殘忍 (Brutal)／10% increased Stun Buildup〔繁中待核對〕<br>增加 16% 近戰傷害 (16% increased Melee Damage)<br>+10 力量 (+10 to Strength)<br>旗標 isSwitchable<br>主題 屬性與門檻、攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 6529, 6839, 14923, 38323, 43164, 53443, 58528 |
| 50392 | 殘忍力量 (Brute Strength) | 減少 10% 最大魔力 (10% reduced maximum Mana)<br>1% increased Damage per 15 Strength〔繁中待核對〕 | 主題 屬性與門檻、魔力、精魂與成本、暴擊與傷害條件 | 13075 |
| 15986 | 蓄積毒素 (Building Toxins) | 減少20% 中毒持續時間〔套用數值〕 (20% reduced Poison Duration)<br>Targets can be affected by +1 of your Poisons at the same time〔繁中待核對〕 | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 6030 |
| 53294 | 焚燒殆盡 (Burn Away) | 增加 15% 火焰傷害 (15% increased Fire Damage)<br>增加10%點燃幅度〔套用數值〕 (10% increased Ignite Magnitude)<br>傷害穿透10% 火焰抗性〔套用數值〕 (Damage Penetrates 10% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 33397, 39594 |
| 8554 | 燃燒之性 (Burning Nature) | 增加 25% 火焰傷害 (25% increased Fire Damage)<br>增加 15% 敵人點燃持續時間 (15% increased Ignite Duration on Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 47191 |
| 6544 | 灼熱打擊 (Burning Strikes) | 獲得12% 物理傷害的火焰傷害〔套用數值〕 (Gain 12% of Physical Damage as Extra Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 37746, 42604, 56061 |
| 35324 | 燃盡 (Burnout) | 你造成的點燃傷害加速 15% (Ignites you inflict deal Damage 15% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 5084, 34290, 34927 |
| 6514 | 不諧之音 (Cacophony) | 增加40%戰吼傷害〔套用數值〕 (40% increased Damage with Warcries)<br>戰吼技能增加25% 範圍效果〔套用數值〕 (Warcry Skills have 25% increased Area of Effect) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 47173, 47722 |
| 20963 | 精算獵者 (Calculated Hunter) | 減少5%技能速度〔套用數值〕 (5% reduced Skill Speed)<br>50% increased Critical Damage Bonus against Unique Enemies〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度、暴擊與傷害條件 | 6100, 17587 |
| 18081 | 呼喚深淵 (Call Upon the Deep) | Damage Penetrates 20% Elemental Resistances for each time you've used a Skill that Requires Glory in the past 6 seconds〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 8107, 14980, 52993 |
| 32799 | 迷人陪伴 (Captivating Companionship) | 擊中傷害的5% 會先由你的可傷害盟友承受〔套用數值〕 (5% of Damage from Hits is taken from your Damageable Companion's Life before you)<br>當你的盟友在你的存在範圍內時，增加20%護甲、閃避與能量護盾〔套用數值〕 (20% increased Armour, Evasion and Energy Shield while your Companion is in your Presence) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 10041, 23961, 32096 |
| 50795 | 細心瞄準 (Careful Aim) | 增加15%命中值〔套用數值〕 (15% increased Accuracy Rating)<br>增加 20% 投射物傷害 (20% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 20744, 58013 |
| 17955 | 小心翼翼 (Careful Consideration) | 若你近期被擊中，減少30% 閃避值〔套用數值〕 (30% reduced Evasion Rating if you have been Hit Recently)<br>若你近期沒有被擊中，增加100% 閃避值〔套用數值〕 (100% increased Evasion Rating if you haven't been Hit Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 37220, 51708 |
| 47994 | 審慎計畫 (Careful Planning) | Traps Triggered by breaking Stealth grant bonuses to the skills they Trigger based on order Triggered:〔繁中待核對〕<br>First Trap: 50% increased Damage〔繁中待核對〕<br>Second Trap: 50% increased Immobilisation Buildup〔繁中待核對〕<br>Third Trap: 50% increased Magnitude of Non-Damaging Ailments〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 1709, 51844, 62020 |
| 44005 | 連續施法 (Casting Cascade) | 減少15%法術傷害〔套用數值〕 (15% reduced Spell Damage)<br>6% increased Cast Speed for each different Spell you've Cast in the last eight seconds〔繁中待核對〕 | 主題 移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件 | 27733, 52106 |
| 54603 | 災變 (Cataclysm) | Your Molten Fissures Aftershock every 4 seconds〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 33438 |
| 31433 | 催化 (Catalysis) | 增加20%攻擊元素傷害〔套用數值〕 (20% increased Elemental Damage with Attacks)<br>承受的5% 擊中物理傷害視為 1 種隨機元素傷害〔套用數值〕 (5% of Physical Damage from Hits taken as Damage of a Random Element) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 5348, 21495, 42794 |
| 29726 | Catalytic Trigger〔繁中待核對〕 | 10% chance per Ailment on Enemies you kill to gain a Cooldown use of your Traps〔繁中待核對〕 | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 35304 |
| 9472 | 投石車 (Catapult) | 增加 15% 投射物速度 (15% increased Projectile Speed)<br>攻擊增加12% 效果範圍〔套用數值〕 (12% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 31991, 41062, 47677 |
| 20831 | 靈貓狡捷 (Catlike Agility) | 增加25% 閃避值〔套用數值〕 (25% increased Evasion Rating)<br>若你近期用過閃避翻滾，增加40%閃避值〔套用數值〕 (40% increased Evasion Rating if you've Dodge Rolled Recently)<br>在移動時使用技能會減少 3% 移動速度懲罰 (3% reduced Movement Speed Penalty from using Skills while moving) | 主題 防禦、抗性與承傷、移動、攻速與施法速度、暴擊與傷害條件 | 29843, 44875, 48585 |
| 44527 | 謹慎調製物 (Cautious Concoctions) | 增加 15% 藥劑效果持續時間 (15% increased Flask Effect Duration)<br>增加 15% 藥劑充能獲取 (15% increased Flask Charges gained) | Huntress：自然調和 (Attuned with Nature)／滿血狀態時增加25% 暈眩門檻〔套用數值〕 (25% increased Stun Threshold while on Full Life)<br>增加25%元素異常狀態門檻〔套用數值〕 (25% increased Elemental Ailment Threshold)<br>旗標 isSwitchable<br>主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 40630, 44875, 55397 |
| 54425 | Celestial Concoction〔繁中待核對〕 | 魔力回復率增減也會 (Increases and Reductions to Mana Regeneration Rate also)<br>apply to amount of Mana Recovered by Flasks〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 17258, 36130, 57424, 63559 |
| 32664 | 呼吸脈輪 (Chakra of Breathing) | 生命未滿時，能量護盾開始充能速度加快20%〔套用數值〕 (20% faster start of Energy Shield Recharge when not on Full Life)<br>擁有能量護盾時，增加20% 閃避值〔套用數值〕 (20% increased Evasion Rating while you have Energy Shield) | 主題 生命與回復、防禦、抗性與承傷 | 32681 |
| 63400 | 元素脈輪 (Chakra of Elements) | 對於受冰緩敵人，獲得相當於物理傷害8% 的額外閃電傷害〔套用數值〕 (Gain 8% of Physical Damage as Extra Lightning Damage against Chilled Enemies)<br>對於受感電敵人，獲得相當於物理傷害8% 的額外冰冷傷害〔套用數值〕 (Gain 8% of Physical Damage as Extra Cold Damage against Shocked Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 419, 22851 |
| 25362 | 衝擊脈輪 (Chakra of Impact) | 增加 20% 攻擊傷害 (20% increased Attack Damage)<br>Skills deal 8% increased Damage per Combo consumed, up to 40%〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 17101, 23105, 53779 |
| 35031 | 生命脈輪 (Chakra of Life) | 增加 3% 最大生命 (3% increased maximum Life)<br>增加 10% 生命恢復率 (10% increased Life Recovery rate) | 主題 生命與回復 | 33830, 57683 |
| 28963 | 韻律脈輪 (Chakra of Rhythm) | 增加 6% 攻擊速度 (6% increased Attack Speed)<br>擊中時有20% 機率額外累積一個連擊〔套用數值〕 (20% Chance to build an additional Combo on Hit) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 7888, 23105, 53779 |
| 42347 | 視野脈輪 (Chakra of Sight) | 增加30% 照亮範圍〔套用數值〕 (30% increased Light Radius)<br>不會被致盲 (Cannot be Blinded) | — | 4467, 40110 |
| 42760 | 穩定脈輪 (Chakra of Stability) | 暈眩恢復增加30%〔套用數值〕 (30% increased Stun Recovery)<br>+1 to Stun Threshold per Dexterity〔繁中待核對〕<br>Regenerate 3% of maximum Life over 1 second when Stunned〔繁中待核對〕 | 主題 屬性與門檻、生命與回復、防禦、抗性與承傷、中毒、流血與其他異常 | 44453, 61149 |
| 29306 | 思維脈輪 (Chakra of Thought) | 生命值所受的 8% 傷害由魔力扣除 (8% of Damage is taken from Mana before Life)<br>未處於貧魔狀態時，增加15% 攻擊速度〔套用數值〕 (15% increased Attack Speed while not on Low Mana) | 主題 生命與回復、魔力、精魂與成本、移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 17668, 61355 |
| 43370 | Champion of Sarn〔繁中待核對〕 | Gain Champion of Sarn for 8 seconds when you enter a Sand Stance〔繁中待核對〕 | — | 16234, 21507, 49326, 60831 |
| 23537 | Champion of Theopolis〔繁中待核對〕 | Gain Champion of Theopolis for 8 seconds when you enter a Blood Stance〔繁中待核對〕 | — | 16234, 38971, 48811, 51422 |
| 5410 | 引導傳承 (Channelled Heritage) | 被先祖強化的攻擊增加30% 效果範圍〔套用數值〕 (30% increased Area of Effect of Ancestrally Boosted Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 30780, 33590, 55190 |
| 23427 | 徹骨 (Chilled to the Bone) | 敵人被冰緩的持續時間延長 20% (20% increased Chill Duration on Enemies)<br>增加30%你所施加之[Chill\|冰緩]的[BuffMagnitude\|幅度] (30% increased Magnitude of Chill you inflict) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 11337, 17380, 62914 |
| 5686 | 禦寒 (Chillproof) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>增加30%冰凍門檻〔套用數值〕 (30% increased Freeze Threshold)<br>減少 30% 你所承受的冰緩效果 (30% reduced Effect of Chill on you)<br>+30% of Armour also applies to Cold Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 19820 |
| 39990 | 時空法術 (Chronomancy) | 增加 20% 技能效果持續時間 (20% increased Skill Effect Duration)<br>你施加的減益效果增加 10% 緩速幅度 (Debuffs you inflict have 10% increased Slow Magnitude) | 主題 冷卻、範圍、持續時間與觸發 | 13294, 33618, 61974 |
| 21213 | 塔斯的西瑞爾之光 (Cirel of Tarth's Light) | +10% of Armour also applies to Elemental Damage〔繁中待核對〕<br>提前 10% 開始充能能量護盾 (10% faster start of Energy Shield Recharge)<br>增加 10% 照亮範圍 (10% increased Light Radius)<br>增加10%命中值〔套用數值〕 (10% increased Accuracy Rating)<br>增加 10% 範圍效果 (10% increased Area of Effect) | 主題 防禦、抗性與承傷、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 32764, 37609, 60332 |
| 1466 | Clawed Hammer〔繁中待核對〕 | 15% Surpassing Chance to create an additional Fissure〔繁中待核對〕<br>10% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 3980 |
| 42781 | 俐落射擊 (Clean Shot) | 有15% 機率穿透一個敵人〔套用數值〕 (15% chance to Pierce an Enemy)<br>增加 15% 投射物傷害 (15% increased Projectile Damage) | Huntress：潛獵躍擊 (Stalk and Leap)／如果你在過去 8 秒內以投射物攻擊擊中，增加30%近戰傷害〔套用數值〕 (30% increased Melee Damage if you've dealt a Projectile Attack Hit in the past eight seconds)<br>如果你在過去 8 秒內以近戰擊中，增加30%則投射物傷害〔套用數值〕 (30% increased Projectile Damage if you've dealt a Melee Hit in the past eight seconds)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 22795, 55429, 56472 |
| 63659 | 巧妙構築 (Clever Construction) | +1 to Level of all Trap Skills〔繁中待核對〕<br>+1 to Trap Limit〔繁中待核對〕 | 主題 陷阱、擲彈、潛行與伏擊 | 27834, 33964, 37616, 61834 |
| 4627 | 氣候變遷 (Climate Change) | Gain 25% of Cold Damage as Extra Fire Damage against Frozen targets〔繁中待核對〕<br>增加 20% 冰凍累積 (20% increased Freeze Buildup) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 4113, 44179, 55572 |
| 38479 | 狹小界限 (Close Confines) | 50% chance for Projectiles to Pierce Enemies within 3m distance of you〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 17553, 19573, 64726 |
| 29514 | 團簇炸彈 (Cluster Bombs) | 增加50%擲彈引爆時間〔套用數值〕 (50% increased Grenade Detonation Time)<br>擲彈技能發射額外一個投射物 (Grenade Skills Fire an additional Projectile) | 主題 攻擊、武器與投射物、法術、元素與穿透、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 3109, 24299, 36169 |
| 9290 | Coagulation〔繁中待核對〕 | Increases and reductions to Magnitude of Bleeding also apply to Blood Ground damage over time〔繁中待核對〕<br>20% more Area of Effect of Ground Surfaces you create〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 19129, 59740 |
| 44330 | 塗層武器 (Coated Arms) | 持單手武器時增加 25% 傷害 (25% increased Damage with One Handed Weapons)<br>以單手武器施展的攻擊增加20% 造成異常狀態的機率〔套用數值〕 (Attacks with One-Handed Weapons have 20% increased Chance to inflict Ailments) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 16538 |
| 35618 | 寒霜外衣 (Cold Coat) | 增加25% 冰凍累積〔套用數值〕 (25% increased Freeze Buildup)<br>增加25%冰凍門檻〔套用數值〕 (25% increased Freeze Threshold)<br>減少25% 你被冰凍的持續時間〔套用數值〕 (25% reduced Freeze Duration on you) | 主題 法術、元素與穿透、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 19751, 36504 |
| 26518 | 冰寒之性 (Cold Nature) | 增加 25% 冰冷傷害 (25% increased Cold Damage)<br>敵人被冰緩的持續時間延長15%〔套用數值〕 (15% increased Chill Duration on Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 43653 |
| 45751 | Colossal Shield〔繁中待核對〕 | 減少3% 移動速度〔套用數值〕 (3% reduced Movement Speed)<br>增加50% 盾牌技能傷害〔套用數值〕 (50% increased Damage with Shield Skills)<br>增加50%來自裝備盾牌的護甲、閃避與能量護盾〔套用數值〕 (50% increased Armour, Evasion and Energy Shield from Equipped Shield) | 主題 防禦、抗性與承傷、移動、攻速與施法速度、暴擊與傷害條件 | 9040, 45196 |
| 47363 | 巨無霸武器 (Colossal Weapon) | 攻擊增加12% 效果範圍〔套用數值〕 (12% increased Area of Effect for Attacks)<br>+10 力量 (+10 to Strength) | 主題 屬性與門檻、攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 46343, 51825 |
| 10053 | 戰鬥煉金術 (Combat Alchemy) | 10% 機率使你使用藥劑時不消耗充能〔套用數值〕 (10% chance for Flasks you use to not consume Charges)<br>增加30%藥劑的生命和魔力恢復〔套用數值〕 (30% increased Life and Mana Recovery from Flasks) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 9458, 19470, 50328 |
| 24753 | Combat Prowess〔繁中待核對〕 | 12% increased Skill Speed if you've consumed a Frenzy Charge in the past 8 seconds〔繁中待核對〕 | 主題 移動、攻速與施法速度、藥劑、護符與資源層數 | 151 |
| 28044 | 災難臨頭 (Coming Calamity) | 受冰霜之捷影響時，增加40%冰冷傷害〔套用數值〕 (40% increased Cold Damage while affected by Herald of Ice)<br>受灰燼之捷影響時，增加40%火焰傷害〔套用數值〕 (40% increased Fire Damage while affected by Herald of Ash)<br>受閃電之捷影響時，增加40%閃電傷害〔套用數值〕 (40% increased Lightning Damage while affected by Herald of Thunder) | 主題 法術、元素與穿透、暴擊與傷害條件、詛咒、印記、捷與戰吼 | 178, 6988, 28835 |
| 42660 | 號令怒火 (Commanding Rage) | Every five Rage also grants you 2% increased Minion Attack Speed〔繁中待核對〕<br>每點盛怒同時增加1% 召喚物傷害〔套用數值〕 (Every Rage also grants you 1% increased Minion Damage) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形、藥劑、護符與資源層數 | 10484, 16413, 54849 |
| 49819 | Commandments of Silence〔繁中待核對〕 | 1% Increased Blind Effect per Darkness spent in the last 8 seconds up to 30%〔繁中待核對〕<br>1% Increased Chaos Damage per Darkness spent in the last 8 seconds up to 30%〔繁中待核對〕 | 解鎖資料 nodes={ [1]=10451 }<br>主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 2024, 20445 |
| 49153 | 同袍情誼 (Comradery) | 增加 30% 傷害 (30% increased Damage)<br>增加 30% 召喚物所造成的傷害 (Minions deal 30% increased Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 61471 |
| 34617 | 受獵者康納爾 (Conall the Hunted) | +15% of Armour also applies to Elemental Damage〔繁中待核對〕<br>能量護盾開始充能速度加快5%〔套用數值〕 (5% faster start of Energy Shield Recharge)<br>在變形狀態下免疫流血 (Immune to Bleeding while Shapeshifted)<br>Immune to Maim while Shapeshifted〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 344, 32964, 62948 |
| 36931 | 連續攻擊 (Concussive Attack) | 15% increased Stun Buildup〔繁中待核對〕<br>增加25%攻擊傷害〔套用數值〕 (25% increased Attack Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 1416, 53938, 64056 |
| 52257 | 擁抱導電 (Conductive Embrace) | +10% 閃電抗性〔套用數值〕 (+10% to Lightning Resistance)<br>+2% to Maximum Lightning Resistance if you have at least 5 Green Support Gems Socketed〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透 | 6230, 57069 |
| 32094 | Congelation〔繁中待核對〕 | Fragment Skills deal 50% increased Damage〔繁中待核對〕<br>Fragment Skills have 30% increased Detonation Time〔繁中待核對〕 | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 6949 |
| 35356 | Conjurer's Catalyst〔繁中待核對〕 | 30% increased Spell Damage while wielding a Martial Weapon〔繁中待核對〕<br>+10 智慧 (+10 to Intelligence) | 主題 屬性與門檻、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 9620, 51725 |
| 15740 | Conjurer's Cocktail〔繁中待核對〕 | 30% chance to gain a random Elemental Infusion when you use a Mana Flask〔繁中待核對〕 | 主題 魔力、精魂與成本、法術、元素與穿透、藥劑、護符與資源層數 | 683, 8732, 49581 |
| 34300 | 謹慎施法 (Conservative Casting) | 增加 20% 魔力回復率 (20% increased Mana Regeneration Rate)<br>增加15%魔力消耗效率〔套用數值〕 (15% increased Mana Cost Efficiency) | 主題 生命與回復、魔力、精魂與成本 | 13862, 31888, 32671, 45481 |
| 15030 | 持續承受 (Consistent Intake) | 增加15%受招架減益效果的幅度〔套用數值〕 (15% increased Parried Debuff Magnitude)<br>格擋時無法被暴擊 (Cannot be Critically Hit while Parrying) | 主題 暴擊與傷害條件 | 21324, 39658, 45693 |
| 54640 | 緊縮 (Constricting) | 你施加的減益效果增加5% 緩速幅度〔套用數值〕 (Debuffs you inflict have 5% increased Slow Magnitude)<br>增加 25% 物理傷害 (25% increased Physical Damage) | 主題 暴擊與傷害條件 | 19764, 25337, 27900, 55422, 62376 |
| 36623 | 恢復期 (Convalescence) | 減少10% 能量護盾充能率〔套用數值〕 (10% reduced Energy Shield Recharge Rate)<br>提前 20% 開始充能能量護盾 (20% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 10729, 31630 |
| 56776 | 熟透 (Cooked) | 增加50%暴擊傷害加成〔套用數值〕 (50% increased Critical Damage Bonus)<br>減少25%護甲值、閃避和能量護盾〔套用數值〕 (25% reduced Armour, Evasion and Energy Shield) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 9046, 24129, 45609 |
| 6133 | 守護者核心 (Core of the Guardian) | 減少20%最大能量護盾〔套用數值〕 (20% reduced maximum Energy Shield)<br>增加30%格擋機率〔套用數值〕 (30% increased Block chance) | 主題 防禦、抗性與承傷 | 440, 33402, 58138 |
| 49769 | 腐化永存 (Corruption Endures) | 有7% 機率避免因遭擊中而死亡〔套用數值〕 (7% chance to Avoid Death from Hits) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 1628, 21374, 49258 |
| 27761 | 反擊姿態 (Counterstancing) | Successfully Parrying a Melee Hit grants 40% increased damage to your next Projectile Attack〔繁中待核對〕<br>成功招架一次投射物擊中後，增加40%你的下一次近戰攻擊傷害〔套用數值〕 (Successfully Parrying a Projectile Hit grants 40% increased Damage to your next Melee Attack) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 5826, 13379, 36997 |
| 50687 | 奔流能量 (Coursing Energy) | Lightning Damage from Hits against enemies on Shocked Ground Contributes to Electrocution Buildup〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 29402 |
| 12940 | 第一族面前畏懼 (Cower Before the First Ones) | 增加 30% 火焰傷害 (30% increased Fire Damage)<br>增加 30% 冰冷傷害 (30% increased Cold Damage)<br>增加 30% 閃電傷害 (30% increased Lightning Damage)<br>混沌傷害增加 30% (30% increased Chaos Damage)<br>增加 30% 物理傷害 (30% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 20637, 21549, 27572, 37694, 44560, 64083 |
| 63451 | 顱骨衝擊 (Cranial Impact) | 30% increased Stun Buildup〔繁中待核對〕<br>當你沉重暈眩一個稀有或傳奇敵人時，獲得一顆耐力球 (Gain an Endurance Charge when you Heavy Stun a Rare or Unique Enemy) | 主題 中毒、流血與其他異常、藥劑、護符與資源層數 | 44406, 57846, 64312 |
| 34168 | 震波 (Crashing Wave) | 35% increased Damage if you've dealt a Critical Hit in the past 8 seconds〔繁中待核對〕 | Monk：震波 (Crashing Wave)／35% increased Damage if you've dealt a Critical Hit in the past 8 seconds〔繁中待核對〕<br>Shadow：Assassinate〔繁中待核對〕／10% increased Critical Hit Chance against targets that are on Low Life〔繁中待核對〕<br>增加20%暴擊傷害加成〔套用數值〕 (20% increased Critical Damage Bonus)<br>Recover 10 Mana when you Kill an Enemy with a Critical Hit〔繁中待核對〕<br>旗標 isSwitchable<br>主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 4157, 16123, 55088 |
| 9323 | 渴望屠殺 (Craving Slaughter) | +15 maximum Rage if you've used a Skill that Requires Glory in the past 20 seconds〔繁中待核對〕 | 主題 藥劑、護符與資源層數 | 14509, 40395, 65472 |
| 20511 | 火化嚎叫 (Cremating Cries) | 強化攻擊獲得相當於物理傷害15% 的額外火焰傷害〔套用數值〕 (Empowered Attacks Gain 15% of Physical Damage as Extra Fire damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 49259, 50228, 53804 |
| 19715 | 熔炎送葬 (Cremation) | 獲得相當於6% 元素傷害的額外火焰傷害〔套用數值〕 (Gain 6% of Elemental Damage as Extra Fire Damage)<br>傷害穿透18% 火焰抗性〔套用數值〕 (Damage Penetrates 18% Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 34927, 62603 |
| 43677 | 致殘毒素 (Crippling Toxins) | 攻擊擊中中毒的敵人時，有25% 的機率造成癱瘓〔套用數值〕 (25% chance for Attacks to Maim on Hit against Poisoned Enemies)<br>增加25%你所施加之中毒的幅度〔套用數值〕 (25% increased Magnitude of Poison you inflict) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 4083 |
| 5501 | 暴擊超載 (Critical Overload) | 暴擎法術傷害加成增加20%〔套用數值〕 (20% increased Critical Spell Damage Bonus)<br>若你近期造成暴擊，法術傷害增加20%〔套用數值〕 (20% increased Spell Damage if you've dealt a Critical Hit Recently) | 主題 法術、元素與穿透、暴擊與傷害條件 | 32404, 48821 |
| 45488 | 十字打擊 (Cross Strike) | 雙持武器時增加20% 命中值〔套用數值〕 (20% increased Accuracy Rating while Dual Wielding)<br>雙持時增加 3% 移動速度 (3% increased Movement Speed while Dual Wielding) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 4377, 8872 |
| 18465 | 殘酷命運 (Cruel Fate) | 增加30%暴擊傷害加成〔套用數值〕 (30% increased Critical Damage Bonus)<br>增加20%你以暴擊施加之非傷害型異常狀態的幅度〔套用數值〕 (20% increased Magnitude of Non-Damaging Ailments you inflict with Critical Hits) | Druid：原始精神 (Primal Spirit)／你變形期間，增加15%物理傷害〔套用數值〕 (15% increased Physical Damage while Shapeshifted)<br>你變形期間，增加8%技能速度〔套用數值〕 (8% increased Skill Speed while Shapeshifted)<br>旗標 isSwitchable<br>主題 魔力、精魂與成本、移動、攻速與施法速度、暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 12786, 36602, 39540 |
| 42981 | 殘忍手段 (Cruel Methods) | 增加40%護甲值破壞〔套用數值〕 (Break 40% increased Armour)<br>增加15% 物理傷害〔套用數值〕 (15% increased Physical Damage) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 11753, 23993, 56104 |
| 7668 | Crushing Fear〔繁中待核對〕 | 10% increased effect of Intimidate〔繁中待核對〕<br>增加35%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 35% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 47371, 62015 |
| 35739 | 粉碎審判 (Crushing Judgement) | 增加25%護甲破壞持續時間〔套用數值〕 (25% increased Armour Break Duration)<br>增加25%攻擊範圍傷害〔套用數值〕 (25% increased Attack Area Damage) | 主題 防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 8556, 37665, 42410 |
| 18505 | 毀滅裁決 (Crushing Verdict) | 減少5% 攻擊速度〔套用數值〕 (5% reduced Attack Speed)<br>30% increased Stun Buildup〔繁中待核對〕<br>增加50%攻擊傷害〔套用數值〕 (50% increased Attack Damage) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 45090, 50616 |
| 7706 | Crypt Acolyte〔繁中待核對〕 | +12% 混沌抗性 (+12% to Chaos Resistance)<br>若你近期有消耗屍體，增加25% 傷害〔套用數值〕 (25% increased Damage if you have Consumed a Corpse Recently) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 34366, 46643 |
| 4810 | Crypt Keeper〔繁中待核對〕 | Every 3 seconds, Consume a Corpse in your Presence to gain 1 Defiler〔繁中待核對〕 | — | 6161, 8938, 12778, 48805, 64996 |
| 38895 | 水晶靈藥 (Crystal Elixir) | 50% increased Elemental Damage with Attack Skills if you've used a Flask in the past 8 seconds〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 8697, 48660 |
| 61026 | 結晶血肉 (Crystalline Flesh) | 召喚物有 +20% 全部元素抗性〔套用數值〕 (Minions have +20% to all Elemental Resistances)<br>Minions have +5% to all Maximum Elemental Resistances〔繁中待核對〕 | 主題 法術、元素與穿透、召喚、同伴、圖騰與變形 | 17378, 34552, 41991 |
| 32151 | 結晶抗性 (Crystalline Resistance) | 若你的插槽內已鑲嵌至少 5 顆紅色,綠色和藍色輔助寶石, (+1% to all Maximum Elemental Resistances if you have at)<br>則增加+1%最大元素抗性 (least 5 Red, Green and Blue Support Gems Socketed) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 3685 |
| 5332 | 水晶化免疫 (Crystallised Immunities) | Gain immunity to an Elemental Ailment if you have more socketed Support Gems of one colour than any other:〔繁中待核對〕<br>Red: Ignite〔繁中待核對〕<br>Green: Shock〔繁中待核對〕<br>Blue: Chill〔繁中待核對〕 | 主題 法術、元素與穿透、中毒、流血與其他異常 | 3744, 32436, 60203 |
| 36341 | 剿敵 (Cull the Hordes) | 增加40%對稀有或傳奇敵人的撲殺門檻〔套用數值〕 (40% increased Culling Strike Threshold against Rare or Unique Enemies) | 主題 攻擊、武器與投射物 | 35118, 41171 |
| 13708 | 彎曲武器 (Curved Weapon) | 增加15%命中值〔套用數值〕 (15% increased Accuracy Rating)<br>+10 敏捷 (+10 to Dexterity) | 主題 屬性與門檻、攻擊、武器與投射物 | 46343, 51825 |
| 32507 | 刀刀見骨 (Cut to the Bone) | 暴擎法術傷害加成增加25%〔套用數值〕 (25% increased Critical Spell Damage Bonus)<br>增加40%法術所造成之穿刺的幅度〔套用數值〕 (40% increased Magnitude of Impales inflicted with Spells) | 主題 法術、元素與穿透、暴擊與傷害條件 | 12851, 43647 |
| 9642 | 抑制護盾 (Dampening Shield) | 增加28% 最大能量護盾〔套用數值〕 (28% increased maximum Energy Shield)<br>Add 12% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 12% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 517, 14666, 44074 |
| 64326 | Danger Close〔繁中待核對〕 | Skills consuming Heat Gain 15% of Damage as Extra Fire damage〔繁中待核對〕<br>攻擊增加5% 效果範圍〔套用數值〕 (5% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 20199, 28876 |
| 7128 | 危險綻放 (Dangerous Blossom) | 獲得相當於傷害10% 的額外物理傷害〔套用數值〕 (Gain 10% of Damage as Extra Physical Damage) | 主題 暴擊與傷害條件 | 34187, 53533 |
| 63074 | 黑暗侵襲 (Dark Entries) | +1 to Level of all Chaos Skills〔繁中待核對〕 | 主題 法術、元素與穿透 | 63891 |
| 20495 | 黑暗無序 (Dark Entropy) | Withered also causes enemies to deal 1% reduced Damage〔繁中待核對〕 | 主題 暴擊與傷害條件 | — |
| 30523 | 亡者之舞 (Dead can Dance) | 召喚物增加 25% 最大生命 (Minions have 25% increased maximum Life)<br>增加25%召喚物的閃避值〔套用數值〕 (Minions have 25% increased Evasion Rating) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 35492, 50720 |
| 49618 | 致命華舞 (Deadly Flourish) | Skills used while Readied have 50% increased Critical Damage Bonus〔繁中待核對〕 | 主題 暴擊與傷害條件 | 38663, 55348, 62039 |
| 29288 | 致命祈願 (Deadly Invocations) | 祈願法術增加50% 暴擊傷害加成〔套用數值〕 (Invocation Spells have 50% increased Critical Damage Bonus) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 16024, 36759 |
| 5777 | 致命群襲 (Deadly Swarm) | 增加 15% 召喚物所造成的傷害 (Minions deal 15% increased Damage)<br>Minions gain 20% increased Movement Speed if they have dealt a Critical Hit Recently〔繁中待核對〕 | Druid：自然精華 (Natural Essence)／增加16%[Armour\|護甲值] (16% increased Armour)<br>增加16% 最大能量護盾〔套用數值〕 (16% increased maximum Energy Shield)<br>增加20%元素異常狀態門檻〔套用數值〕 (20% increased Elemental Ailment Threshold)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 12786, 44951, 58651 |
| 36408 | 致命荊棘 (Deadly Thorns) | 增加35% 物理傷害〔套用數值〕 (35% increased Physical Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 31757, 34143 |
| 38053 | 震耳吶喊 (Deafening Cries) | 增加25% 戰吼冷卻時間恢復率〔套用數值〕 (25% increased Warcry Cooldown Recovery Rate)<br>近期每次你獲得戰吼增加8% 傷害〔套用數值〕 (8% increased Damage for each time you've Warcried Recently) | 主題 生命與回復、暴擊與傷害條件、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 8460, 9528, 28564 |
| 8904 | 遠迎死劫 (Death from Afar) | Projectiles have 25% increased Critical Damage Bonus against Enemies further than 6m〔繁中待核對〕<br>Projectiles deal 25% increased Damage with Hits against Enemies further than 6m〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 26400 |
| 19206 | Deceptive Coin〔繁中待核對〕 | +1 to Shade Limit〔繁中待核對〕<br>敵人擊中你的傷害有25% 機率視為[UnLucky\|帶來厄運]〔套用數值〕 (25% chance for Damage of Enemies Hitting you to be Unlucky) | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 7207, 33980 |
| 17664 | 明哲保身 (Decisive Retreat) | 敵人若近期進入你的存在範圍，增加35%對其暴擊傷害加成〔套用數值〕 (35% increased Critical Damage Bonus against Enemies that have exited your Presence Recently) | 主題 暴擊與傷害條件 | 7465, 11463, 33348 |
| 5594 | 衰老詛咒 (Decrepifying Curse) | 你對受詛咒敵人施加的異常狀態增加20% 持續時間〔套用數值〕 (20% increased duration of Ailments you inflict against Cursed enemies) | 主題 中毒、流血與其他異常、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 8785, 31908, 50107 |
| 4914 | Deep Chalice〔繁中待核對〕 | +8% 冰冷抗性 (+8% to Cold Resistance)<br>增加15% 魔力藥劑充能獲取〔套用數值〕 (15% increased Mana Flask Charges gained)<br>Remove Chill on you when you use a Mana Flask〔繁中待核對〕 | 主題 魔力、精魂與成本、防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常、藥劑、護符與資源層數 | 28735, 28787, 60267 |
| 16142 | 深度冷凍 (Deep Freeze) | 增加 20% 冰凍累積 (20% increased Freeze Buildup)<br>Enemies Frozen by you have -8% to Cold Resistance〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常 | 5390, 31825 |
| 40166 | 深度恍惚 (Deep Trance) | 增加 8% 攻擊速度 (8% increased Attack Speed)<br>增加15%消耗效率〔套用數值〕 (15% increased Cost Efficiency) | 主題 魔力、精魂與成本、移動、攻速與施法速度、攻擊、武器與投射物 | 20820, 32399, 48544 |
| 64327 | 防衛者決意 (Defender's Resolve) | 增加12%格擋機率〔套用數值〕 (12% increased Block chance)<br>你的沉重暈眩累積消退速度加快50%〔套用數值〕 (Your Heavy Stun buildup empties 50% faster) | Warrior：防衛者決意 (Defender's Resolve)／增加12%格擋機率〔套用數值〕 (12% increased Block chance)<br>你的沉重暈眩累積消退速度加快50%〔套用數值〕 (Your Heavy Stun buildup empties 50% faster)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 18629, 39517, 49391 |
| 45612 | 防禦反應 (Defensive Reflexes) | 增加12%格擋機率〔套用數值〕 (12% increased Block chance)<br>你格擋時獲得5魔力〔套用數值〕 (5 Mana gained when you Block) | 主題 魔力、精魂與成本、防禦、抗性與承傷 | 53901 |
| 10681 | 防禦姿態 (Defensive Stance) | +4% to maximum Block chance〔繁中待核對〕 | 主題 防禦、抗性與承傷 | 27581, 58125, 58138 |
| 32354 | 反抗 (Defiance) | 增加20% 護甲值和閃避值〔套用數值〕 (20% increased Armour and Evasion Rating)<br>貧血狀態時，增加80%護甲值和閃避值〔套用數值〕 (80% increased Armour and Evasion Rating when on Low Life) | 主題 生命與回復、防禦、抗性與承傷 | 6626, 34433 |
| 24387 | Dekhara Swiftness〔繁中待核對〕 | 增加 3% 攻擊速度 (3% increased Attack Speed)<br>Sand Disks have 20% reduced Area of Effect〔繁中待核對〕<br>20% increased Sand Disk Travel Distance〔繁中待核對〕 | 主題 移動、攻速與施法速度、攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 38745, 43592 |
| 45329 | 延遲危險 (Delayed Danger) | 增加30%危險持續時間〔套用數值〕 (30% increased Hazard Duration) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 11015, 28199, 40626 |
| 38570 | 破壞者 (Demolitionist) | 過去 8 秒內每發射 1 種不同的擲彈, (Gain 4% of Damage as Extra Fire Damage for)<br>every different Grenade fired in the past 8 seconds〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 1121, 47623, 53895 |
| 4931 | 穩固護盾 (Dependable Ward) | +8% 混沌抗性 (+8% to Chaos Resistance)<br>能量護盾開始充能速度加快12%〔套用數值〕 (12% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 21404, 27307, 44082 |
| 28267 | 暴擊傷害核心 (Desensitisation) | 暴撃傷害加成增加 25% (25% increased Critical Damage Bonus)<br>對你的擎中减少 25% 暴擎傷害加成 (Hits against you have 25% reduced Critical Damage Bonus) | 主題 暴擊與傷害條件 | 2672, 35085, 38615, 59061 |
| 37967 | 沙漠之蔑 (Desert's Scorn) | Enemies standing on Chilled Ground take 25% increased Fire Damage〔繁中待核對〕<br>Enemies standing on Ignited Ground take 25% increased Cold Damage〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | — |
| 56616 | 絕望時刻 (Desperate Times) | 貧血狀態時，每秒回復1.5% 最大生命〔套用數值〕 (Regenerate 1.5% of maximum Life per second while on Low Life)<br>貧血狀態時，使用藥劑增加40% 生命恢復〔套用數值〕 (40% increased Life Recovery from Flasks used when on Low Life) | 主題 生命與回復、藥劑、護符與資源層數 | 13562, 41415, 43895 |
| 40926 | Despoliation〔繁中待核對〕 | Fissures created by Empowered Attacks create Jagged Ground with a radius of 2 metres at the end of the Fissures〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 35289, 39047 |
| 14343 | 惡化 (Deterioration) | 你已經有傷害型異常狀態時，不會再對你造成傷害型異常狀態 (Damaging Ailments Cannot Be inflicted on you while you already have one)<br>增加20%你所施加之傷害型異常狀態的幅度〔套用數值〕 (20% increased Magnitude of Damaging Ailments you inflict) | 主題 中毒、流血與其他異常 | 54746 |
| 37688 | 破壞裝置 (Devastating Devices) | Traps Triggered by breaking Stealth gain bonuses based on order Triggered:〔繁中待核對〕<br>First Trap: +10% Surpassing chance to Rearm〔繁中待核對〕<br>Second Trap: +20% Surpassing chance to Rearm〔繁中待核對〕<br>Third Trap: +40% Surpassing chance to Rearm〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 34449, 37616, 43938 |
| 1155 | 毀滅 (Devastation) | 30% Surpassing Chance to create an additional Fissure〔繁中待核對〕 | — | 29646 |
| 48006 | 毀滅 (Devastation) | 增加15%攻擊範圍傷害〔套用數值〕 (15% increased Attack Area Damage)<br>攻擊增加12% 效果範圍〔套用數值〕 (12% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 33604, 55478 |
| 28950 | 至誠保衛者 (Devoted Protector) | 增加15%[Armour\|護甲值] (15% increased Armour)<br>+15% of Armour also applies to Elemental Damage〔繁中待核對〕<br>提前 10% 開始充能能量護盾 (10% faster start of Energy Shield Recharge)<br>+5 力量和智慧 (+5 to Strength and Intelligence) | Druid：森林壁壘 (Bastion of the Forest)／增加15%[Armour\|護甲值] (15% increased Armour)<br>+15% of Armour also applies to Elemental Damage〔繁中待核對〕<br>提前 10% 開始充能能量護盾 (10% faster start of Energy Shield Recharge)<br>+5 力量和智慧 (+5 to Strength and Intelligence)<br>旗標 isSwitchable<br>主題 屬性與門檻、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 10156, 12777, 19873, 41838, 44948, 59695, 63469 |
| 2344 | 維度弱點 (Dimensional Weakspot) | 命中有15%的機率將敵方怪物的元素抗性值倒置〔套用數值〕 (Hits have 15% chance to treat Enemy Monster Elemental Resistance values as inverted) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 16485, 23331, 31778, 34317 |
| 24483 | 直球進攻 (Direct Approach) | 40% increased Critical Damage Bonus against Unique Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件 | 32660, 62661 |
| 44573 | 紀律訓練 (Disciplined Training) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration)<br>攻擊增加10% 效果範圍〔套用數值〕 (10% increased Area of Effect for Attacks)<br>Skills lose Combo 20% slower〔繁中待核對〕 | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 24883, 50877 |
| 38459 | 混亂攻擊 (Disorientation) | 增加25% 致盲效果〔套用數值〕 (25% increased Blind Effect)<br>增加25%對被致盲敵人的擊中傷害〔套用數值〕 (25% increased Damage with Hits against Blinded Enemies) | 主題 暴擊與傷害條件 | 5988, 38568, 63610 |
| 58939 | 抹殺敵人 (Dispatch Foes) | 50% increased Critical Damage Bonus against Enemies that are on Low Life〔繁中待核對〕 | 主題 生命與回復、暴擊與傷害條件 | 30990, 44608 |
| 5207 | Dissimulation〔繁中待核對〕 | 增加15% 照亮範圍〔套用數值〕 (15% increased Light Radius)<br>+1 to Shade Limit〔繁中待核對〕<br>Shades have 25% increased maximum Life〔繁中待核對〕 | 主題 生命與回復、陷阱、擲彈、潛行與伏擊 | 49376, 63084 |
| 52245 | 遙遠幻夢者 (Distant Dreamer) | 獲得相當於傷害5% 的額外混沌傷害〔套用數值〕 (Gain 5% of Damage as Extra Chaos Damage)<br>+10% 混沌抗性 (+10% to Chaos Resistance)<br>50% reduced effect of Withered on you〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 19359 |
| 4544 | Distilled Power〔繁中待核對〕 | 25% increased Mana Cost Efficiency of Attacks if you've〔繁中待核對〕<br>used a Mana Flask in the past 8 seconds〔繁中待核對〕<br>+10 智慧 (+10 to Intelligence) | 主題 屬性與門檻、魔力、精魂與成本、攻擊、武器與投射物、藥劑、護符與資源層數 | 59446, 61263 |
| 32721 | 干擾目標 (Distracted Target) | 增加20%對被致盲敵人的擊中傷害〔套用數值〕 (20% increased Damage with Hits against Blinded Enemies)<br>20% increased Damage with Ambushing Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 10011, 11836, 25793 |
| 47514 | 暈眩之擊 (Dizzying Hits) | 增加35%目眩持續時間〔套用數值〕 (35% increased Daze Duration)<br>增加35%目眩幅度〔套用數值〕 (35% increased Magnitude of Daze) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 26572, 39128 |
| 1420 | 眩旋橫掃 (Dizzying Sweep) | 增加20%攻擊範圍傷害〔套用數值〕 (20% increased Attack Area Damage)<br>攻擊增加10% 效果範圍〔套用數值〕 (10% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 33904, 37250, 55829 |
| 26214 | 統御 (Dominion) | 66% less effect of Archon Buffs on you〔繁中待核對〕<br>在你失去一個統治者增益後將沒有恢復期 (Archon Buffs have no recovery period after you lose one) | 主題 生命與回復 | — |
| 58894 | 神主的眷顧 (Dominus' Providence) | +8% of Armour also applies to Elemental Damage〔繁中待核對〕<br>提前 10% 開始充能能量護盾 (10% faster start of Energy Shield Recharge)<br>減少在你身上的詛咒效果30%〔套用數值〕 (30% reduced effect of Curses on you)<br>免疫曝曬 (Immune to Exposure) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、詛咒、印記、捷與戰吼 | 25648, 26592, 30393 |
| 57190 | 末日預言者 (Doomsayer) | 捷技能增加 25% 範圍效果 (Herald Skills have 25% increased Area of Effect)<br>捷技能增加30% 傷害〔套用數值〕 (Herald Skills deal 30% increased Damage) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 27859 |
| 1502 | 魔幻清晰 (Draiocht Cleansing) | 引導施放技能增加20% 傷害〔套用數值〕 (Channelling Skills deal 20% increased Damage)<br>引導2秒後移除 1 個詛咒〔套用數值〕 (Remove a Curse after Channelling for 2 seconds) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 36556, 42635 |
| 32858 | 驚懼工匠之藥劑 (Dread Engineer's Concoction) | 對中毒敵人增加35% 點燃幅度〔套用數值〕 (35% increased Magnitude of Ignite against Poisoned enemies) | 主題 中毒、流血與其他異常 | 1073, 1205, 32364 |
| 11838 | 捕夢者 (Dreamcatcher) | 滿能量護盾時，增加25%法術傷害〔套用數值〕 (25% increased Spell Damage while on Full Energy Shield)<br>增加75%來自已裝備法器的能量護盾〔套用數值〕 (75% increased Energy Shield from Equipped Focus) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 33112, 36450 |
| 40073 | 濕透 (Drenched) | 獲得相當於5% 閃電傷害的額外冰冷傷害〔套用數值〕 (Gain 5% of Lightning damage as Extra Cold damage)<br>增加 40% 感電機率 (40% increased chance to Shock) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 57810 |
| 3688 | 活力 (Dynamism) | 若你近期曾經觸發一個技能，增加40%傷害〔套用數值〕 (40% increased Damage if you've Triggered a Skill Recently)<br>增加15%主要技能獲得能量〔套用數值〕 (Meta Skills gain 15% increased Energy) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 32509, 47614, 52260 |
| 19104 | 鷹眼 (Eagle Eye) | +30 命中值 (+30 to Accuracy Rating)<br>增加10%命中值〔套用數值〕 (10% increased Accuracy Rating) | Huntress：反射行為 (Reflex Action)／增加30% 招架傷害〔套用數值〕 (30% increased Parry Damage)<br>招架期間增加30% 閃避值〔套用數值〕 (30% increased Evasion Rating while Parrying)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件 | 29582, 43923 |
| 10315 | 好相處 (Easy Going) | 盟友技能增加25% 保留效率〔套用數值〕 (25% increased Reservation Efficiency of Companion Skills) | 主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 28475, 37971, 44699 |
| 64525 | 易攻目標 (Easy Target) | 被沉重暈眩的敵人無法閃避你的擊中 (Your Hits cannot be Evaded by Heavy Stunned Enemies) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 7204, 58855 |
| 18972 | 兇殘迴響 (Echoes of Ferocity) | 15% Surpassing chance for Shapeshift Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 34490, 34782 |
| 60692 | 迴盪餘焰 (Echoing Flames) | 若你近期點燃了一名敵人，增加30%元素傷害〔套用數值〕 (30% increased Elemental Damage if you've Ignited an Enemy Recently) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 16367, 22359 |
| 5257 | 迴盪寒霜 (Echoing Frost) | 若你近期冰緩了一名敵人，增加30%元素傷害〔套用數值〕 (30% increased Elemental Damage if you've Chilled an Enemy Recently) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 16367, 38338 |
| 7302 | 迴盪脈衝 (Echoing Pulse) | Echoed Spells have 25% increased Area of Effect〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 30077, 52615 |
| 5703 | 迴盪雷電 (Echoing Thunder) | 若你近期感電了一名敵人，增加30%元素傷害〔套用數值〕 (30% increased Elemental Damage if you've Shocked an Enemy Recently) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 9141, 16367 |
| 33093 | 奔放 (Effervescent) | 4% increased Cast Speed for each different Spell you've Cast in the last eight seconds〔繁中待核對〕 | 主題 移動、攻速與施法速度、法術、元素與穿透 | 25729, 30077 |
| 46692 | 高效鍊金術 (Efficient Alchemy) | 增加20% 藥劑與護符充能獲取〔套用數值〕 (20% increased Flask and Charm Charges gained)<br>你擁有作用中的護符時，增加60%藥劑的生命和魔力恢復〔套用數值〕 (60% increased Life and Mana Recovery from Flasks while you have an active Charm) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 9393, 53196 |
| 16790 | 高效施法 (Efficient Casting) | 增加 15% 魔力回復率 (15% increased Mana Regeneration Rate)<br>增加20%魔力消耗效率〔套用數值〕 (20% increased Mana Cost Efficiency) | 主題 生命與回復、魔力、精魂與成本 | 2732, 27234 |
| 30408 | 效率裝置 (Efficient Contraptions) | Hazards have 15% Surpassing Chance to Rearm〔繁中待核對〕 | 主題 陷阱、擲彈、潛行與伏擊 | 17906, 43238 |
| 42245 | 高效銘文 (Efficient Inscriptions) | 主要技能增加20% 保留效率〔套用數值〕 (Meta Skills have 20% increased Reservation Efficiency) | 主題 魔力、精魂與成本 | 16024, 63668 |
| 94 | 高效獵殺 (Efficient Killing) | 增加 15% 魔力回復率 (15% increased Mana Regeneration Rate)<br>擊殺時恢復 2% 魔力 (Recover 2% of maximum Mana on Kill) | 主題 生命與回復、魔力、精魂與成本 | 27234, 52241 |
| 53683 | 高效裝填 (Efficient Loading) | 你的十字弓有30% 機率立即裝填〔套用數值〕 (30% chance when you Reload a Crossbow to be immediate) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 25807, 30082, 61432 |
| 3894 | 異能之志 (Eldritch Will) | Add 15% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 15% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕<br>增加3% 最大生命、魔力和能量護盾〔套用數值〕 (3% increased maximum Life, Mana and Energy Shield) | 主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷、中毒、流血與其他異常 | 857, 13307, 46275 |
| 55708 | 閃電增幅 (Electric Amplification) | 獲得相當於6% 元素傷害的額外閃電傷害〔套用數值〕 (Gain 6% of Elemental Damage as Extra Lightning Damage)<br>傷害穿透18% 閃電抗性〔套用數值〕 (Damage Penetrates 18% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 36293 |
| 56988 | 電氣之血 (Electric Blood) | +1% 最大閃電抗性 (+1% to Maximum Lightning Resistance)<br>減少 50% 你身上的感電效果 (50% reduced effect of Shock on you) | 主題 防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常 | 36540 |
| 30546 | 電擊之爪 (Electrified Claw) | 你變形期間，獲得8%額外閃電傷害〔套用數值〕 (Gain 8% of Damage as Extra Lightning Damage while Shapeshifted) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 12005, 27216, 27611 |
| 56767 | 電光目眩 (Electrifying Daze) | 對於受目眩敵人，獲得相當於物理傷害15% 的額外閃電傷害〔套用數值〕 (Gain 15% of Physical Damage as Extra Lightning Damage against Dazed Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件 | 19461, 40620, 43338 |
| 26291 | 電能之性 (Electrifying Nature) | 增加 25% 閃電傷害 (25% increased Lightning Damage)<br>感電持續時間增加15%〔套用數值〕 (15% increased Shock Duration) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 30662, 48935 |
| 7275 | 觸電曝曬 (Electrocuting Exposure) | 對於受觸電的敵人，獲得相當於物理傷害25% 的額外閃電傷害〔套用數值〕 (Gain 25% of Physical Damage as Extra Lightning Damage against Electrocuted Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 8875 |
| 36364 | 觸電 (Electrocution) | 增加20%你施加觸電的敵人受到的傷害〔套用數值〕 (Enemies you Electrocute have 20% increased Damage taken) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 63600 |
| 43090 | 電療 (Electrotherapy) | 增加30%觸電累積〔套用數值〕 (30% increased Electrocute Buildup)<br>20% increased Electrocution Duration〔繁中待核對〕 | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 44490 |
| 3823 | 元素之力 (Elemental Force) | +3% 全部元素抗性 (+3% to all Elemental Resistances)<br>增加 20% 元素傷害 (20% increased Elemental Damage) | Witch：死者之力 (Power of the Dead)／增加 20% 召喚物所造成的傷害 (Minions deal 20% increased Damage)<br>召喚物增加4% 攻擊和施放速度〔套用數值〕 (Minions have 4% increased Attack and Cast Speed)<br>旗標 isSwitchable<br>主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 5726, 10192, 22821 |
| 59781 | 死亡的化身 (Embodiment of Death) | 受到统治者增益效果影響時，對流血免疫 (Immune to Bleeding while affected by an Archon Buff) | 主題 中毒、流血與其他異常 | 39416, 45333 |
| 10612 | 寒霜化身 (Embodiment of Frost) | 被統治者增益效果影響時免疫凍結和冰緩 (Immune to Freeze and Chill while affected by an Archon Buff) | 主題 中毒、流血與其他異常 | 50535, 52003 |
| 15991 | 閃電的化身 (Embodiment of Lightning) | 被統治者增益效果影響時免疫感電 (Immune to Shock while affected by an Archon Buff) | 主題 法術、元素與穿透、中毒、流血與其他異常 | 15984, 51234 |
| 43423 | 勇氣化生 (Emboldened Avatar) | 增加50%易燃幅度〔套用數值〕 (50% increased Flammability Magnitude)<br>增加25% 冰凍累積〔套用數值〕 (25% increased Freeze Buildup)<br>增加25% 感電機率〔套用數值〕 (25% increased chance to Shock)<br>增加25%觸電累積〔套用數值〕 (25% increased Electrocute Buildup) | 主題 中毒、流血與其他異常 | 48660, 56818 |
| 10727 | 鼓舞詠唱 (Emboldening Casts) | 12% increased Attack Damage for each different Non-Instant Spell you've used in the past 8 seconds〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 1825, 29098 |
| 34553 | 鼓舞領導 (Emboldening Lead) | 若你近期有被擊中，增加30%召喚物造成的傷害〔套用數值〕 (Minions deal 30% increased Damage if you've Hit Recently) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 1220, 14033 |
| 9928 | 擁抱冰霜 (Embracing Frost) | +1% 最大冰冷抗性 (+1% to Maximum Cold Resistance)<br>+10% 冰冷抗性〔套用數值〕 (+10% to Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 32672, 50403 |
| 23685 | Emergency Cork〔繁中待核對〕 | Remove Corrupted Blood from you when you use a Life Flask〔繁中待核對〕<br>40% of Life Flask Recovery applied Instantly when on Low Life〔繁中待核對〕<br>Remove Bleeding on you when you use a Life Flask〔繁中待核對〕 | 主題 生命與回復、中毒、流血與其他異常、藥劑、護符與資源層數 | 13619, 18218, 48768 |
| 8782 | 強化灌注 (Empowering Infusions) | 若你近期消耗元素灌注，增加35%法術傷害〔套用數值〕 (35% increased Spell Damage if you have consumed an Elemental Infusion Recently) | 主題 法術、元素與穿透、暴擊與傷害條件 | 3091, 13882 |
| 8397 | 賦能遺軍 (Empowering Remains) | 40% increased Spell Damage if a Minion has been killed Recently〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 1220, 41130 |
| 40985 | 強化痕跡 (Empowering Remnants) | 你所創造的痕跡有15% 機率賦予其效果兩次〔套用數值〕 (15% chance for Remnants you create to grant their effects twice) | 主題 藥劑、護符與資源層數 | 34866, 62679 |
| 7542 | 包覆領域 (Encompassing Domain) | 增加 10% 範圍傷害 (10% increased Area Damage)<br>若近期有暈眩敵人，增加12% 範圍效果〔套用數值〕 (12% increased Area of Effect if you have Stunned an Enemy Recently) | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 28516, 36737 |
| 19955 | 無盡暴雪 (Endless Blizzard) | 全部冰冷技能寶石等級 +1 (+1 to Level of all Cold Skills) | 主題 法術、元素與穿透 | 17380, 32763, 52799, 60515 |
| 8273 | 無限循環 (Endless Circuit) | 有25% 機率消耗敵人身上的一層感電來重新施加該效果〔套用數值〕 (25% chance on Consuming a Shock on an Enemy to reapply it) | 主題 中毒、流血與其他異常 | 25565 |
| 62210 | Endless Dance〔繁中待核對〕 | 增加15%號令技能的魔力消耗效率〔套用數值〕 (15% increased Mana Cost Efficiency of Command Skills)<br>+1 maximum stacks of Puppet Master〔繁中待核對〕 | 主題 魔力、精魂與成本 | 53795 |
| 56890 | 無盡翱翔 (Endlessly Soaring) | 變形技能增加30%技能持續時間 (Shapeshift Skills have 30% increased Skill Effect Duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 12005, 28489 |
| 5663 | 耐力 (Endurance) | +1 最大耐力球數量 (+1 to Maximum Endurance Charges) | 主題 藥劑、護符與資源層數 | 7972 |
| 15443 | 忍受痛苦 (Endured Suffering) | 12% 承受的物理傷害補償為生命〔套用數值〕 (12% of Physical Damage taken Recouped as Life)<br>增加 20% 物理傷害 (20% increased Physical Damage) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 19426, 31928 |
| 59070 | 恆久統治者 (Enduring Archon) | 增加30% 統治者持續時間〔套用數值〕 (30% increased Archon Buff duration) | 主題 冷卻、範圍、持續時間與觸發 | 32309, 55011 |
| 42103 | 恆久偏斜 (Enduring Deflection) | 增加 20% 閃避值 (20% increased Evasion Rating)<br>Prevent +3% of Damage from Deflected Hits〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 331, 62427 |
| 40399 | 賦能 (Energise) | 有25%機率使觸發技能返還消耗的一半能量〔套用數值〕 (25% chance for Trigger skills to refund half of Energy Spent) | 主題 冷卻、範圍、持續時間與觸發 | 20641, 61056 |
| 43633 | 活力統治者 (Energising Archon) | 受到統治者影響時，能量護盾充能開始速度加快20%〔套用數值〕 (20% faster start of Energy Shield Recharge while affected by an Archon Buff)<br>增加30% 統治者持續時間〔套用數值〕 (30% increased Archon Buff duration) | 主題 防禦、抗性與承傷、冷卻、範圍、持續時間與觸發 | 10841, 40929 |
| 34541 | 活力偏斜 (Energising Deflection) | 能量護盾開始充能速度加快12%〔套用數值〕 (12% faster start of Energy Shield Recharge)<br>增加6% 偏斜值〔套用數值〕 (6% increased Deflection Rating) | 主題 防禦、抗性與承傷 | 52743, 63762 |
| 2814 | 工匠之焰 (Engineered Blaze) | 4% increased Area of Effect for Attacks per Enemy you've Ignited in the past 8 seconds, up to 40%〔繁中待核對〕 | 主題 攻擊、武器與投射物、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 19749, 41447, 50516 |
| 53287 | Engineering Enigma〔繁中待核對〕 | 投擲陷阱的技能 +1 冷卻使用次數 (Skills which Throw Traps have +1 Cooldown Use) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 29474, 30643, 35304, 44540 |
| 44299 | 強化屏障 (Enhanced Barrier) | 增加25% 最大能量護盾〔套用數值〕 (25% increased maximum Energy Shield)<br>5% 最大生命轉換為能量護盾〔套用數值〕 (5% of Maximum Life Converted to Energy Shield) | 主題 生命與回復、防禦、抗性與承傷 | 857, 38105, 49455 |
| 51707 | 強化反應 (Enhanced Reflexes) | 增加 20% 閃避值 (20% increased Evasion Rating)<br>獲得等同5% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 5% of Evasion Rating)<br>增加 8% 敏捷 (8% increased Dexterity) | 主題 屬性與門檻、防禦、抗性與承傷 | 38728, 41163, 65091 |
| 56237 | 增強攻擊 (Enhancing Attacks) | 12% increased Spell Damage for each different Non-Instant Attack you've used in the past 8 seconds〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 1825, 61835 |
| 62439 | 狂怒掠奪者 (Enraged Reaver) | +10 to Maximum Rage while wielding an Axe〔繁中待核對〕 | 主題 攻擊、武器與投射物、藥劑、護符與資源層數 | 24224, 52300, 53440 |
| 30720 | 熵熱化身 (Entropic Incarnation) | 召喚物有 +13% 混沌抗性 (Minions have +13% to Chaos Resistance)<br>召唤物獲得10% 物理傷害的额外混沌傷害〔套用數值〕 (Minions Gain 10% of Physical Damage as Chaos Damage) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 20119, 54036 |
| 65243 | 無微不至 (Enveloping Presence) | 增加30%存在範圍的效果範圍〔套用數值〕 (30% increased Presence Area of Effect)<br>光環技能增加6% 幅度〔套用數值〕 (Aura Skills have 6% increased Magnitudes) | 主題 冷卻、範圍、持續時間與觸發 | 21861, 46421, 61836 |
| 61404 | 均衡 (Equilibrium) | 近期內你若有施放法術，則攻擊傷害增加30%〔套用數值〕 (30% increased Attack Damage if you've Cast a Spell Recently)<br>近期內你若有進行攻擊，則施放速度增加10%〔套用數值〕 (10% increased Cast Speed if you've Attacked Recently) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 51210, 61429 |
| 20032 | 反覆無常 (Erraticism) | 若你近期造成暴擊，施放速度增加 16% (16% increased Cast Speed if you've dealt a Critical Hit Recently)<br>減少 10% 暴擊率 (10% reduced Critical Hit Chance) | 主題 移動、攻速與施法速度、暴擊與傷害條件 | 28680, 56762 |
| 42032 | 升溫混亂 (Escalating Mayhem) | 10% increased Damage for each Hazard triggered in the last 8 seconds, up to 50%〔繁中待核對〕 | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 17523, 17906 |
| 38628 | 遞增毒素 (Escalating Toxins) | 10% increased Poison Duration for each Poison you have inflicted Recently, up to a maximum of 100%〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 53595 |
| 9187 | 惡化 (Escalation) | 增加 25% 戰吼施放速度 (25% increased Warcry Speed)<br>增加20%你近期用過的每個不同戰吼使傷害〔套用數值〕 (20% increased Damage for each different Warcry you've used Recently) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 20015, 37226 |
| 5227 | 逃逸策略 (Escape Strategy) | 若你近期被擊中，增加100% 閃避值〔套用數值〕 (100% increased Evasion Rating if you have been Hit Recently)<br>若你近期沒有被擊中，減少30% 閃避值〔套用數值〕 (30% reduced Evasion Rating if you haven't been Hit Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 50342, 51708 |
| 17854 | 逃逸速度 (Escape Velocity) | 增加 3% 移動速度 (3% increased Movement Speed)<br>增加 30% 閃避值 (30% increased Evasion Rating) | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 55275, 62464 |
| 42077 | 精髓灌注 (Essence Infusion) | 能量護盾開始充能速度加快12%〔套用數值〕 (12% faster start of Energy Shield Recharge)<br>+12智慧〔套用數值〕 (+12 to Intelligence) | 主題 屬性與門檻、防禦、抗性與承傷、法術、元素與穿透 | 2102, 49235, 56564 |
| 32683 | 山地精華 (Essence of the Mountain) | 獲得相當於傷害5% 的額外冰冷傷害〔套用數值〕 (Gain 5% of Damage as Extra Cold Damage)<br>增加 20% 冰凍累積 (20% increased Freeze Buildup) | Monk：山地精華 (Essence of the Mountain)／獲得相當於傷害5% 的額外冰冷傷害〔套用數值〕 (Gain 5% of Damage as Extra Cold Damage)<br>增加 20% 冰凍累積 (20% increased Freeze Buildup)<br>Shadow：Paralysed in Fear〔繁中待核對〕／增加 20% 致盲持續時間 (20% increased Blind Duration)<br>當你禁錮敵人時，對其造成威嚇，持續4秒〔套用數值〕 (Enemies are Intimidated for 4 seconds when you Immobilise them)<br>增加20%禁錮累積〔套用數值〕 (20% increased Immobilisation Buildup)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 40068, 53149, 54413 |
| 36479 | 暴風精髓 (Essence of the Storm) | 獲得相當於傷害5% 的額外閃電傷害〔套用數值〕 (Gain 5% of Damage as Extra Lightning Damage)<br>增加 30% 感電機率 (30% increased chance to Shock) | Monk：暴風精髓 (Essence of the Storm)／獲得相當於傷害5% 的額外閃電傷害〔套用數值〕 (Gain 5% of Damage as Extra Lightning Damage)<br>增加 30% 感電機率 (30% increased chance to Shock)<br>Shadow：Weak Points〔繁中待核對〕／16% increased Damage if your Hits have Extracted Impale in the past 8 seconds〔繁中待核對〕<br>16% increased Damage if you've inflicted a Damaging Ailment in the past 8 seconds〔繁中待核對〕<br>增加10%敵人身上的傷害型異常狀態持續時間〔套用數值〕 (10% increased Duration of Damaging Ailments on Enemies)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 12925, 36778 |
| 2967 | Eternal Agony〔繁中待核對〕 | Enemies Pinned by you deal 25% reduced Damage〔繁中待核對〕<br>Curses on Enemies Pinned by you do not expire〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常、詛咒、印記、捷與戰吼 | 45993 |
| 16256 | 以太湧流 (Ether Flow) | 站立時減少 -25% 魔力回復率 (25% reduced Mana Regeneration Rate while stationary)<br>移動時增加 50% 魔力回復率 (50% increased Mana Regeneration Rate while moving)<br>在移動時使用技能會減少 5% 移動速度懲罰 (5% reduced Movement Speed Penalty from using Skills while moving) | 主題 生命與回復、魔力、精魂與成本、移動、攻速與施法速度 | 10314, 53188, 61923 |
| 52191 | 事件視界 (Event Horizon) | 增加53%混沌傷害〔套用數值〕 (53% increased Chaos Damage)<br>當你使用混沌技能時，失去3% 的最大生命和能量護盾〔套用數值〕 (Lose 3% of maximum Life and Energy Shield when you use a Chaos Skill) | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 20782, 57724 |
| 49929 | 永綻之華 (Everlasting Bloom) | 增加 30% 技能效果持續時間 (30% increased Skill Effect Duration) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 冷卻、範圍、持續時間與觸發 | 31554, 31757 |
| 13524 | 永恆榮耀 (Everlasting Glory) | 技能有15% 機率不消耗榮耀〔套用數值〕 (Skills have a 15% chance to not consume Glory) | 主題 藥劑、護符與資源層數 | 259, 38010 |
| 24087 | 永恆灌注 (Everlasting Infusions) | 技能有10% 機率不會移除元素灌注，但仍視為將其消耗〔套用數值〕 (Skills have 10% chance to not remove Elemental Infusions but still count as consuming them) | 主題 法術、元素與穿透 | 13511, 13882, 33639 |
| 41753 | 喚起施行者 (Evocational Practitioner) | 技能增加5% 精魂保留效率。〔套用數值〕 (5% increased Spirit Reservation Efficiency of Skills)<br>若你近期造成暴擊擊中，增加25%主要技能獲得能量〔套用數值〕 (Meta Skills gain 25% increased Energy if you've dealt a Critical Hit Recently) | 主題 魔力、精魂與成本、暴擊與傷害條件 | 16121 |
| 52977 | Excruciation〔繁中待核對〕 | 30% increased Damage with Hits against Pinned Enemies〔繁中待核對〕<br>Impales inflicted on targets Pinned by you have 50% increased Magnitude〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 20758, 31730, 46572 |
| 11428 | 耗盡全能 (Exhaust All Power) | 統治者增益效果恢復期減慢30%〔套用數值〕 (Archon recovery period expires 30% slower)<br>增加15%你的統治者增益效果〔套用數值〕 (15% increased effect of Archon Buffs on you)<br>Archon Buffs also grant 30% increased Critical Damage Bonus〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、暴擊與傷害條件 | 29197 |
| 47420 | 消耗軍團 (Expendable Army) | Temporary Minion Skills have +2 to Limit of Minions summoned〔繁中待核對〕<br>增加 20% 召喚物持續時間 (20% increased Minion Duration) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 752, 11048, 52676, 64653 |
| 39050 | 弱點針對 (Exploit) | 增加25%對受元素異常狀態影響的敵人的擊中傷害〔套用數值〕 (25% increased Damage with Hits against Enemies affected by Elemental Ailments)<br>敵人身上的點燃、感電和冰缓持續時間增加15%〔套用數值〕 (15% increased Duration of Ignite, Shock and Chill on Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 6660 |
| 48581 | 元素弱點 (Exploit the Elements) | 增加24%對受元素異常狀態影響的敵人的擊中傷害〔套用數值〕 (24% increased Damage with Hits against Enemies affected by Elemental Ailments)<br>對稀有或传奇敵人造成異常狀態的機率增加 30% (30% increased chance to inflict Ailments against Rare or Unique Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 13387, 24338, 33242 |
| 36333 | 爆裂物強化 (Explosive Empowerment) | 增加20%強化攻擊造成的傷害〔套用數值〕 (Empowered Attacks deal 20% increased Damage)<br>你使用強化攻擊擊殺的敵人有10% 機率爆炸，造成相當於其最大生命十分之一的火焰傷害〔套用數值〕 (Enemies you kill with Empowered Attacks have a 10% chance to Explode, dealing a tenth of their maximum Life as Fire Damage) | 主題 生命與回復、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 42059, 49259, 62360 |
| 21206 | 暴烈衝擊 (Explosive Impact) | 增加 15% 範圍效果 (15% increased Area of Effect)<br>你擊殺的燃燒敵人有 5% 機率爆炸 (Burning Enemies you kill have a 5% chance to Explode, dealing a)<br>造成等同於其最大生命十分之一的火焰傷害 (tenth of their maximum Life as Fire Damage) | 主題 生命與回復、法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 11505, 45899 |
| 55835 | 暴露於宇宙 (Exposed to the Cosmos) | 傷害穿透18% 冰冷抗性〔套用數值〕 (Damage Penetrates 18% Cold Resistance)<br>增加20%對帶有曝曬的敵人造成異常狀態的機率〔套用數值〕 (20% increased chance to inflict Ailments against Enemies with Exposure) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 7023, 20909, 52537 |
| 10423 | 暴露於煉獄之火 (Exposed to the Inferno) | 傷害穿透18% 火焰抗性〔套用數值〕 (Damage Penetrates 18% Fire Resistance)<br>對帶有曝曬的敵人施加的異常狀態增加15% 持續時間〔套用數值〕 (15% increased duration of Ailments against enemies with Exposure) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 37905, 43867 |
| 40990 | 暴露於風暴 (Exposed to the Storm) | 傷害穿透18% 閃電抗性〔套用數值〕 (Damage Penetrates 18% Lightning Resistance)<br>對帶有曝曬的敵人施加的異常狀態增加20% 持續時間〔套用數值〕 (20% increased duration of Ailments against enemies with Exposure) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 18815 |
| 43383 | 暴露傷口 (Exposed Wounds) | 擊中受異常狀態影響的敵人時，增加30%對其護甲值破壞〔套用數值〕 (Hits Break 30% increased Armour on targets with Ailments)<br>造成巽常狀熊的機率增加15%〔套用數值〕 (15% increased chance to inflict Ailments) | Duelist：暴露傷口 (Exposed Wounds)／擊中受異常狀態影響的敵人時，增加30%對其護甲值破壞〔套用數值〕 (Hits Break 30% increased Armour on targets with Ailments)<br>造成巽常狀熊的機率增加15%〔套用數值〕 (15% increased chance to inflict Ailments)<br>Mercenary：暴露傷口 (Exposed Wounds)／擊中受異常狀態影響的敵人時，增加30%對其護甲值破壞〔套用數值〕 (Hits Break 30% increased Armour on targets with Ailments)<br>造成巽常狀熊的機率增加15%〔套用數值〕 (15% increased chance to inflict Ailments)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 37450, 43201, 62588 |
| 56112 | 熄滅吐息 (Extinguishing Exhalation) | 你戰吼時會移除點燃 (Remove Ignite when you Warcry) | 主題 中毒、流血與其他異常、詛咒、印記、捷與戰吼 | 42059, 49259, 53804 |
| 44914 | Eye for Trouble〔繁中待核對〕 | 30% increased Damage against High Alert Enemies〔繁中待核對〕<br>30% increased Flask Charges gained on kill from High Alert Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 29797, 32654, 51477 |
| 31172 | 獵鷹技法 (Falcon Technique) | 1% increased Attack Speed per 20 Dexterity, up to a maximum of 12%〔繁中待核對〕 | 主題 屬性與門檻、移動、攻速與施法速度、攻擊、武器與投射物 | 35671 |
| 60464 | 搧風點火 (Fan the Flames) | 增加40%元素異常狀態門檻〔套用數值〕 (40% increased Elemental Ailment Threshold)<br>減少25% 你被點燃的持續時間〔套用數值〕 (25% reduced Ignite Duration on you) | 主題 法術、元素與穿透、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 28623, 38678, 58971 |
| 35477 | 遠距離射手 (Far Sighted) | 減少30%遠距離的命中值懲罰〔套用數值〕 (30% reduced penalty to Accuracy Rating at range) | 主題 攻擊、武器與投射物 | 10277, 42533 |
| 55 | 速效毒素 (Fast Acting Toxins) | 傷害型異常狀態造成傷害加速12%〔套用數值〕 (Damaging Ailments deal damage 12% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 13030 |
| 3921 | 命運探尋 (Fate Finding) | 捷光環技能增加20% 保留效率〔套用數值〕 (20% increased Reservation Efficiency of Herald Skills) | 主題 魔力、精魂與成本、詛咒、印記、捷與戰吼 | 8154, 31898, 38398 |
| 59214 | 命運終結 (Fated End) | 增加30% 詛咒的持續時間〔套用數值〕 (30% increased Curse Duration)<br>被你詛咒的目標減少50%生命回復率〔套用數值〕 (Targets Cursed by you have 50% reduced Life Regeneration Rate)<br>你詛咒的敵人不能充能能量護盾 (Enemies you Curse cannot Recharge Energy Shield) | 主題 生命與回復、防禦、抗性與承傷、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 6570, 26268 |
| 19546 | 有利形勢 (Favourable Odds) | 被包圍時增加40% 異常狀態及暈眩門檻〔套用數值〕 (40% increased Ailment and Stun Threshold while Surrounded)<br>被包圍時增加30% 格擋機率〔套用數值〕 (30% increased Block chance while Surrounded)<br>被包圍時增加10% 偏斜值〔套用數值〕 (10% increased Deflection Rating while Surrounded) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 5681, 55617 |
| 22532 | 恐懼癱瘓 (Fearful Paralysis) | 當你禁錮敵人時，對其造成威嚇，持續4秒〔套用數值〕 (Enemies are Intimidated for 4 seconds when you Immobilise them) | — | 59289, 60488, 64550 |
| 60764 | 羽毛箭羽 (Feathered Fletching) | 投射物速度增減也會套用於弓的傷害 (Increases and Reductions to Projectile Speed also apply to Damage with Bows) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 328, 34612, 36634 |
| 44836 | 不痛不癢 (Feel no Pain) | 增加 20% 暈眩門檻 (20% increased Stun Threshold)<br>增加20% 護甲值和閃避值〔套用數值〕 (20% increased Armour and Evasion Rating) | Duelist：Effortless Grace〔繁中待核對〕／增加 20% 暈眩門檻 (20% increased Stun Threshold)<br>增加10%攻擊消耗效率〔套用數值〕 (10% increased Cost Efficiency of Attacks)<br>若你近期擊中過一名敵人，增加20% 閃避〔套用數值〕 (20% increased Evasion Rating if you have Hit an Enemy Recently)<br>Mercenary：不痛不癢 (Feel no Pain)／增加 20% 暈眩門檻 (20% increased Stun Threshold)<br>增加20% 護甲值和閃避值〔套用數值〕 (20% increased Armour and Evasion Rating)<br>旗標 isSwitchable<br>主題 魔力、精魂與成本、防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 38779, 47150 |
| 9968 | 感受大地 (Feel the Earth) | 增加40%元素異常狀態門檻〔套用數值〕 (40% increased Elemental Ailment Threshold)<br>25% reduced Shock duration on you〔繁中待核對〕 | 主題 法術、元素與穿透、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 28623, 30463, 38678 |
| 21537 | 激情 (Fervour) | +1 最大狂怒球數量 (+1 to Maximum Frenzy Charges) | 主題 藥劑、護符與資源層數 | 57970 |
| 41601 | Festering Wounds〔繁中待核對〕 | 增加 20% 中毒持續時間 (20% increased Poison Duration)<br>1% increased Magnitude of Poison you inflict per Impale on target〔繁中待核對〕 | 主題 攻擊、武器與投射物、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 38579, 40462, 44360 |
| 2999 | 終極彈幕 (Final Barrage) | 貧血狀態時增加20% 施放速度〔套用數值〕 (20% increased Cast Speed when on Low Life)<br>滿血時減少 10% 施放速度 (10% reduced Cast Speed when on Full Life) | 主題 生命與回復、移動、攻速與施法速度 | 27733, 28774 |
| 51867 | 終結 (Finality) | 對貧血的敵人增加 60% 擊中傷害 (60% increased Damage with Hits against Enemies that are on Low Life) | 主題 生命與回復、暴擊與傷害條件 | 17924 |
| 38969 | 嫻熟 (Finesse) | 增加10%命中值〔套用數值〕 (10% increased Accuracy Rating)<br>獲得等同你智慧的命中值 (Gain Accuracy Rating equal to your Intelligence) | 主題 屬性與門檻、攻擊、武器與投射物 | 6010, 13367, 50588 |
| 61601 | Finish the Job〔繁中待核對〕 | 25% increased Critical Damage Bonus against High Alert Enemies〔繁中待核對〕<br>25% increased Critical Damage Bonus against Enemies that are on Low Life〔繁中待核對〕 | 主題 生命與回復、暴擊與傷害條件 | 2350, 38541, 44420 |
| 29899 | 了結他們 (Finish Them) | 增加40%對受禁錮敵人的撲殺門檻〔套用數值〕 (40% increased Culling Strike Threshold against Immobilised Enemies) | 主題 攻擊、武器與投射物 | 6912, 19001, 21792 |
| 54911 | 縱火者 (Firestarter) | 增加80%易燃幅度〔套用數值〕 (80% increased Flammability Magnitude)<br>被你點燃的敵人 -5% 火焰抗性〔套用數值〕 (Enemies Ignited by you have -5% to Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常 | 11505, 25970, 39716 |
| 29527 | 初次嘗試 (First Approach) | 生命已滿時無法被致盲 (Cannot be Blinded while on Full Life)<br>Opening Blows deal 60% increased Damage〔繁中待核對〕 | 主題 生命與回復、暴擊與傷害條件 | 1514, 60560, 61800 |
| 49356 | 虛空的第一準則 (First Principle of the Hollow) | 增加 20% 閃避值 (20% increased Evasion Rating)<br>增加 20% 最大能量護盾 (20% increased maximum Energy Shield)<br>+5% 冰冷抗性〔套用數值〕 (+5% to Cold Resistance)<br>+5% 閃電抗性〔套用數值〕 (+5% to Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 60239 |
| 6088 | 首道毒刺 (First Sting) | 擊中未中毒的敵人時有50% 機率造成中毒〔套用數值〕 (50% chance to Poison on Hit against Enemies that are not Poisoned)<br>對未中毒目標增加30%你施加中毒的幅度〔套用數值〕 (30% increased Magnitude of Poison you inflict on targets that are not Poisoned) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、中毒、流血與其他異常 | 34990, 46069, 54380 |
| 59657 | 守護者的初次教誨 (First Teachings of the Keeper) | +5% 火焰抗性〔套用數值〕 (+5% to Fire Resistance)<br>+5% 混沌抗性〔套用數值〕 (+5% to Chaos Resistance)<br>獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating)<br>提前 10% 開始充能能量護盾 (10% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 26556, 42078 |
| 52669 | 烈焰看守者 (Flamekeeper) | 增加 20% 火焰傷害 (20% increased Fire Damage)<br>增加15%點燃幅度〔套用數值〕 (15% increased Ignite Magnitude)<br>減少30%你身上的點燃效果〔套用數值〕 (30% reduced Magnitude of Ignite on you) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 47469, 55188 |
| 62963 | 火焰行者 (Flamewalker) | 處於點燃地面時，獲得相當於傷害15% 的額外火焰傷害〔套用數值〕 (Gain 15% of Damage as Extra Fire Damage while on Ignited Ground)<br>減少40%你身上的點燃效果〔套用數值〕 (40% reduced Magnitude of Ignite on you) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 14601, 25763, 27186 |
| 43584 | 閃焰 (Flare) | Gain 15% of Damage as Extra Fire Damage if you've consumed an Endurance Charge in the past 8 seconds〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 15494 |
| 12337 | 電光風暴 (Flash Storm) | 增加 30% 感電機率 (30% increased chance to Shock)<br>傷害穿透15% 閃電抗性〔套用數值〕 (Damage Penetrates 15% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 5295, 53965 |
| 64851 | 華麗招架 (Flashy Parrying) | 增加12%格擋機率〔套用數值〕 (12% increased Block chance)<br>增加20%受招架減益效果持續時間〔套用數值〕 (20% increased Parried Debuff Duration) | 主題 防禦、抗性與承傷、冷卻、範圍、持續時間與觸發 | 21324, 45693, 49545 |
| 8723 | 肉體承受 (Flesh Withstands) | 增加21% 暈眩門檻〔套用數值〕 (21% increased Stun Threshold)<br>增加21%元素異常狀態門檻〔套用數值〕 (21% increased Elemental Ailment Threshold)<br>被感電時，增加30%魔力回復率〔套用數值〕 (30% increased Mana Regeneration Rate while Shocked)<br>+500 to Armour while Frozen〔繁中待核對〕<br>點燃時增加30%生命回復〔套用數值〕 (30% increased Life Regeneration rate while Ignited) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常 | 3681, 9554, 21374 |
| 21164 | 血肉塑造 (Fleshcrafting) | 召喚物獲得相當於其最大生命15% 的額外最大能量護盾〔套用數值〕 (Minions gain 15% of their maximum Life as Extra maximum Energy Shield)<br>4% 最大生命轉換為能量護盾〔套用數值〕 (4% of Maximum Life Converted to Energy Shield) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 18245, 41497, 62670 |
| 4985 | 扭轉局勢 (Flip the Script) | 當你沉重暈眩一個稀有或傳奇敵人時，恢復50% 生命〔套用數值〕 (Recover 50% of maximum Life when you Heavy Stun a Rare or Unique Enemy) | 主題 生命與回復、中毒、流血與其他異常 | 7204, 58855 |
| 49220 | 行雲流水 (Flow Like Water) | 增加8%技能速度〔套用數值〕 (8% increased Skill Speed)<br>+5 敏捷和智慧 (+5 to Dexterity and Intelligence) | Monk：行雲流水 (Flow Like Water)／增加8%技能速度〔套用數值〕 (8% increased Skill Speed)<br>+5 敏捷和智慧 (+5 to Dexterity and Intelligence)<br>Shadow：Nimble Hands〔繁中待核對〕／增加8%技能速度〔套用數值〕 (8% increased Skill Speed)<br>+5 敏捷和智慧 (+5 to Dexterity and Intelligence)<br>旗標 isSwitchable<br>主題 屬性與門檻、移動、攻速與施法速度 | 4157, 10429, 14725, 21336, 33866, 36778, 44223, 53960, 58182 |
| 59438 | 生命之流 (Flow of Life) | 承受的10% 傷害補償為生命〔套用數值〕 (10% of Damage taken Recouped as Life)<br>加速減益效果失效10%〔套用數值〕 (Debuffs on you expire 10% faster) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 18101, 44850, 59442 |
| 32128 | 時間之流 (Flow of Time) | 你身上的增益效果減緩10% 失效〔套用數值〕 (Buffs on you expire 10% slower)<br>增加20%補償效果速度〔套用數值〕 (20% increased speed of Recoup Effects) | 主題 生命與回復 | 18101, 44850, 59442 |
| 34233 | 戰鬥節奏 (Flow State) | 增加5%技能速度〔套用數值〕 (5% increased Skill Speed)<br>增加 15% 魔力回復率 (15% increased Mana Regeneration Rate) | Monk：戰鬥節奏 (Flow State)／增加5%技能速度〔套用數值〕 (5% increased Skill Speed)<br>增加 15% 魔力回復率 (15% increased Mana Regeneration Rate)<br>Shadow：審慎計畫 (Careful Planning)／增加5%技能速度〔套用數值〕 (5% increased Skill Speed)<br>增加 15% 冷卻恢復速度 (15% increased Cooldown Recovery Rate)<br>旗標 isSwitchable<br>主題 生命與回復、魔力、精魂與成本、移動、攻速與施法速度、冷卻、範圍、持續時間與觸發 | 14725, 16123, 32545 |
| 33852 | 冽風 (Flurry) | 增加 20% 冰冷傷害 (20% increased Cold Damage)<br>被冰緩時增加10%施法速度〔套用數值〕 (10% increased Cast Speed while Chilled)<br>減少5%移動使用冰冷技能時的移動速度懲罰〔套用數值〕 (5% reduced Movement Speed Penalty from using Cold Skills while moving) | 主題 移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 4833, 50177 |
| 33730 | 重點引導 (Focused Channel) | 引導時增加50%暈眩門檻〔套用數值〕 (50% increased Stun Threshold while Channelling)<br>引導施放技能增加25% 傷害〔套用數值〕 (Channelling Skills deal 25% increased Damage) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 10260, 49172, 60809 |
| 9227 | 專注突刺 (Focused Thrust) | 被包圍時，增加75%長矛近戰傷害〔套用數值〕 (75% increased Melee Damage with Spears while Surrounded)<br>40% increased Projectile Damage with Spears while there are no Enemies within 3m〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 35223, 36071, 36677 |
| 44424 | For Battle〔繁中待核對〕 | Gain Onslaught for 8 seconds on Killing Blow with Boosted Skills〔繁中待核對〕 | — | 31291, 60598 |
| 47490 | For Honour〔繁中待核對〕 | Skills gain 1 Glory when you use a Boosted Skill〔繁中待核對〕 | 主題 藥劑、護符與資源層數 | 31291, 53739 |
| 16981 | For Justice〔繁中待核對〕 | Boosted Skills have a 50% chance to Intimidate on hit〔繁中待核對〕<br>30% increased effect of Intimidate inflicted by Boosted Skills〔繁中待核對〕 | 主題 暴擊與傷害條件 | 31291, 52028 |
| 5780 | Forager〔繁中待核對〕 | 50% increased Accuracy Rating if you've used a Life Flask in the past 8 seconds〔繁中待核對〕<br>生命藥劑每秒獲得0.25充能〔套用數值〕 (Life Flasks gain 0.25 charges per Second)<br>魔力藥劑每秒獲得0.25充能〔套用數值〕 (Mana Flasks gain 0.25 charges per Second) | 主題 生命與回復、魔力、精魂與成本、攻擊、武器與投射物、藥劑、護符與資源層數 | 57858, 58302 |
| 53910 | 禁忌之徑 (Forbidden Path) | 減少 5% 最大生命 (5% reduced maximum Life)<br>-10% to all Elemental Resistances〔繁中待核對〕<br>召唤物將承受傷害的30% 補償為生命〔套用數值〕 (Minions Recoup 30% of Damage taken as Life)<br>Minions Gain 20% of Elemental Damage as Extra Chaos Damage〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 9212, 58368, 61113 |
| 3985 | 自然之力 (Forces of Nature) | 攻擊傷害穿透15% 敵人的元素抗性〔套用數值〕 (Attack Damage Penetrates 15% of Enemy Elemental Resistances) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 48660, 64140 |
| 48103 | 力量震波 (Forcewave) | 20% increased Stun Buildup〔繁中待核對〕<br>增加20%擊退距離〔套用數值〕 (20% increased Knockback Distance)<br>增加 20% 物理傷害 (20% increased Physical Damage) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 26726, 30088 |
| 55568 | 命運將至 (Forthcoming) | 減少 16% 技能效果持續時間 (16% reduced Skill Effect Duration)<br>增加10% 冷卻恢復速度〔套用數值〕 (10% increased Cooldown Recovery Rate) | 主題 生命與回復、冷卻、範圍、持續時間與觸發 | 41522, 44690 |
| 23940 | 護體神盾 (Fortified Aegis) | 增加100%來自裝備盾牌的護甲、閃避與能量護盾〔套用數值〕 (100% increased Armour, Evasion and Energy Shield from Equipped Shield) | 主題 防禦、抗性與承傷 | 7960, 14342, 58138 |
| 29875 | Fortified Flask〔繁中待核對〕 | 20% of Damage is taken from Mana before Life if you've〔繁中待核對〕<br>used a Mana Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件、藥劑、護符與資源層數 | 6695, 23186 |
| 53607 | 強化陣地 (Fortified Location) | 你的存在範圍中每有一個召喚的圖騰，增加10% 護甲及閃避值〔套用數值〕 (10% increased Armour and Evasion Rating per Summoned Totem in your Presence)<br>你的存在範圍中每有一個召喚的圖騰，增加10% 攻擊傷害〔套用數值〕 (10% increased Attack Damage per Summoned Totem in your Presence) | 主題 防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 40597 |
| 35855 | 堅韌之血 (Fortifying Blood) | 增加15%生命偷取量〔套用數值〕 (15% increased amount of Life Leeched)<br>偷取時護甲值和閃避值提高40% (40% increased Armour and Evasion Rating while Leeching) | 主題 生命與回復、防禦、抗性與承傷 | 35859, 37190, 48583 |
| 59208 | 瘋狂鬥士 (Frantic Fighter) | 被包圍時減少30% 命中值〔套用數值〕 (30% reduced Accuracy Rating while Surrounded)<br>被包圍時，增加100%攻擊傷害〔套用數值〕 (100% increased Attack Damage while Surrounded) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 5681, 23036 |
| 39911 | 狂亂延伸 (Frantic Reach) | 減少20%命中值〔套用數值〕 (20% reduced Accuracy Rating)<br>攻擊增加15% 效果範圍〔套用數值〕 (15% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 11252, 32877 |
| 28441 | 狂亂揮擊 (Frantic Swings) | 增加 20% 致盲效果 (20% increased Blind Effect)<br>被你致盲的敵人減少30% 暴擊率〔套用數值〕 (Enemies Blinded by you have 30% reduced Critical Hit Chance) | 主題 暴擊與傷害條件 | 10011, 24570, 25793 |
| 32301 | 力盡 (Frazzled) | 增加 15% 魔力回復率 (15% increased Mana Regeneration Rate)<br>你所施加之感電的幅度增加30%〔套用數值〕 (30% increased Magnitude of Shock you inflict) | 主題 生命與回復、魔力、精魂與成本、中毒、流血與其他異常 | 50277 |
| 51606 | 解放行動 (Freedom of Movement) | 增加 20% 閃避值 (20% increased Evasion Rating)<br>減少10%你身上的減益效果緩速程度〔套用數值〕 (10% reduced Slowing Potency of Debuffs on You)<br>在移動時使用技能會減少 5% 移動速度懲罰 (5% reduced Movement Speed Penalty from using Skills while moving) | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 12120, 65207 |
| 40270 | 狂熱 (Frenetic) | 35% increased Damage if you've consumed a Frenzy Charge in the past 8 seconds〔繁中待核對〕 | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 11472 |
| 64139 | 眾生之友 (Friend to Many) | 在你存在範圍內每種不同的持續召喚物都會增加10%召喚物的 號令技能傷害〔套用數值〕 (Minions deal 10% increased Damage with Command Skills for each different type of Persistent Minion in your Presence) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 15842, 22221, 43385 |
| 48699 | 寒霜行者 (Frostwalker) | 處於冰緩地面時，獲得相當於傷害15% 的額外冰冷傷害〔套用數值〕 (Gain 15% of Damage as Extra Cold Damage while on Chilled Ground)<br>減少40% 你所承受的冰緩效果〔套用數值〕 (40% reduced Effect of Chill on you) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 1091, 1700, 14601 |
| 20289 | 冰凍之爪 (Frozen Claw) | 你變形期間，獲得8%額外冰冷傷害〔套用數值〕 (Gain 8% of Damage as Extra Cold Damage while Shapeshifted) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 50767, 53354, 61896 |
| 50715 | 冰凍上限 (Frozen Limit) | +1 to maximum Cold Infusions〔繁中待核對〕 | 主題 法術、元素與穿透 | 29391, 50383 |
| 14383 | 刺激戰鬥 (Fuel the Fight) | 增加30%魔力偷取量〔套用數值〕 (30% increased amount of Mana Leeched)<br>加快10%魔力[ManaLeech\|偷取]速度〔套用數值〕 (Leech Mana 10% faster) | 主題 生命與回復、魔力、精魂與成本 | 46601 |
| 20827 | Full Counter〔繁中待核對〕 | 增加20%招架 擊中 的範圍效果〔套用數值〕 (20% increased Parry Hit Area of Effect)<br>增加30%受招架減益效果持續時間〔套用數值〕 (30% increased Parried Debuff Duration) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 29558, 31869 |
| 37543 | 完全恢復 (Full Recovery) | 增加 15% 生命回復率 (15% increased Life Regeneration rate)<br>增加 15% 魔力回復率 (15% increased Mana Regeneration Rate)<br>滿魔力時，增加 12%施放速度 (12% increased Cast Speed while on Full Mana) | 主題 生命與回復、魔力、精魂與成本、移動、攻速與施法速度 | 16647, 38420 |
| 33887 | 全面齊射 (Full Salvo) | 25% increased Damage with Crossbows for each type of Ammunition fired in the past 10 seconds〔繁中待核對〕 | 主題 暴擊與傷害條件 | 48137, 61432 |
| 24630 | 劇烈爆發 (Fulmination) | 增加80%易燃幅度〔套用數值〕 (80% increased Flammability Magnitude)<br>增加40% 對被點燃敵人的擊中傷害〔套用數值〕 (40% increased Damage with Hits against Ignited Enemies) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 11433, 15522, 63608 |
| 17725 | Gelid Fangs〔繁中待核對〕 | Fragment Skills have 35% increased Freeze Buildup〔繁中待核對〕<br>你變形期間，傷害穿透10%敵人的 元素抗性〔套用數值〕 (Damage Penetrates 10% of Enemy Elemental Resistances while Shapeshifted) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 9221, 18737 |
| 32976 | 寶石愛好者 (Gem Enthusiast) | 5% increased Maximum Life if you have at least 10 Red Support Gems Socketed〔繁中待核對〕<br>5% increased Maximum Mana if you have at least 10 Blue Support Gems Socketed〔繁中待核對〕<br>5% increased Movement Speed if you have at least 10 Green Support Gems Socketed〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、移動、攻速與施法速度 | 14428, 34202, 38776 |
| 27875 | 通用電 (General Electric) | 增加 40% 感電機率 (40% increased chance to Shock)<br>閃電技能增加5% 攻擊和施放速度〔套用數值〕 (5% increased Attack and Cast Speed with Lightning Skills) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透、中毒、流血與其他異常 | 23905, 32123, 55463 |
| 17150 | 將軍的束縛 (General's Bindings) | Gain 8% of Evasion Rating as extra Armour〔繁中待核對〕 | 主題 防禦、抗性與承傷 | 7390, 19750, 53647 |
| 26278 | Giants Bellow〔繁中待核對〕 | 增加 15% 戰吼持續時間 (15% increased Warcry Duration)<br>10% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 52403 |
| 9020 | 泰坦殺手 (Giantslayer) | 擊中對稀有和傳奇增加30% 傷害〔套用數值〕 (30% increased Damage with Hits against Rare and Unique Enemies)<br>對稀有或传奇敵人造成異常狀態的機率增加 30% (30% increased chance to inflict Ailments against Rare or Unique Enemies) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 35118, 37767 |
| 54289 | 平原的恩賜 (Gift of the Plains) | 若你會獲得暴擊球，有10% 的機率改為獲得〔套用數值〕 (10% chance that if you would gain Power Charges, you instead gain up to)<br>最大數量的暴擊球 (your maximum number of Power Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 43486 |
| 46365 | 巨大追隨者 (Gigantic Following) | 你的召喚物為極大狀態 (Your Minions are Gigantic)<br>召喚物技能減少25% 保留效率〔套用數值〕 (25% reduced Reservation Efficiency of Minion Skills) | 主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 229 |
| 13468 | 放棄你的精髓 (Give Up Your Essence) | 處於你的存在範圍中的友方每秒回復2%最大生命〔套用數值〕 (Allies in your Presence Regenerate 2% of your Maximum Life per second)<br>增加 30% 技能生命消耗 (30% increased Life Cost of Skills) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本 | 51454, 57596 |
| 11645 | Glaciated〔繁中待核對〕 | Fragment Skills have 10% increased Area of Effect per second of Detonation Time〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 14391, 60234 |
| 41972 | 急凍化 (Glaciation) | 獲得相當於6% 元素傷害的額外冰冷傷害〔套用數值〕 (Gain 6% of Elemental Damage as Extra Cold Damage)<br>傷害穿透18% 冰冷抗性〔套用數值〕 (Damage Penetrates 18% Cold Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 17380, 56649, 60515 |
| 56488 | 斜擦偏斜 (Glancing Deflection) | 增加10% 偏斜值〔套用數值〕 (10% increased Deflection Rating) | 主題 防禦、抗性與承傷 | 28038, 48889 |
| 23939 | 琉璃血肉 (Glazed Flesh) | 所承受傷害的4% 補償為生命、魔力和能量護盾〔套用數值〕 (4% of Damage Taken Recouped as Life, Mana and Energy Shield) | 主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷、暴擊與傷害條件 | 857, 51797, 59425 |
| 63031 | 榮耀期盼 (Glorious Anticipation) | Skills gain 1 Glory every 2 seconds for each Rare or Unique monster in your Presence〔繁中待核對〕 | 主題 藥劑、護符與資源層數 | 41821, 45162 |
| 47316 | 刺穿 (Goring) | 增加 3% 最大生命 (3% increased maximum Life)<br>增加20%生命偷取量〔套用數值〕 (20% increased amount of Life Leeched) | 主題 生命與回復 | 2888, 9583, 28862 |
| 27704 | 先祖優雅 (Grace of the Ancestors) | 增加 10% 攻擊速度 (10% increased Attack Speed)<br>Every Rage also grants 1% increased Evasion Rating〔繁中待核對〕 | 主題 防禦、抗性與承傷、移動、攻速與施法速度、攻擊、武器與投射物、藥劑、護符與資源層數 | — |
| 14865 | Grandstanding〔繁中待核對〕 | 20% increased effect of Intimidate〔繁中待核對〕<br>戰吼技能增加 20% 範圍效果 (Warcry Skills have 20% increased Area of Effect) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 46092, 50040, 59988 |
| 41905 | 掘墓者 (Gravedigger) | 召喚物的復甦速度加快 15% (Minions Revive 15% faster)<br>你的其中一個召喚物復甦時，恢復2% 最大生命〔套用數值〕 (Recover 2% of maximum Life when one of your Minions is Revived) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 10320, 56926 |
| 27687 | 極致防禦 (Greatest Defence) | 4% increased Attack Damage per 75 Item Armour and Evasion on Equipped Shield〔繁中待核對〕 | 主題 防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件 | 30371 |
| 10048 | Greatsword〔繁中待核對〕 | +30% to Critical Damage Bonus with Two Handed Melee Weapons〔繁中待核對〕<br>+0.3 metres to Melee Strike Range with Two Handed Weapons〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 24912, 37084 |
| 58714 | 擲彈手 (Grenadier) | Grenade Skills have +1 Cooldown Use〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 24299, 48429 |
| 31175 | 惡靈之握 (Grip of Evil) | 召喚物增加 40% 暴擊傷害加成 (Minions have 40% increased Critical Damage Bonus) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 15809, 20119 |
| 20416 | 毅力 (Grit) | 當你獲得一顆耐力球時，有20% 機率獲得一顆額外的耐力球〔套用數值〕 (20% chance when you gain an Endurance Charge to gain an additional Endurance Charge) | 主題 藥劑、護符與資源層數 | 28432 |
| 56959 | Groundbreaking〔繁中待核對〕 | 增加25%你創造之碎裂地面的幅度〔套用數值〕 (25% increased Magnitude of Jagged Ground you create)<br>15% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 21744, 40539, 52875 |
| 19195 | Grounded Chalice〔繁中待核對〕 | +8% 閃電抗性 (+8% to Lightning Resistance)<br>增加15% 魔力藥劑充能獲取〔套用數值〕 (15% increased Mana Flask Charges gained)<br>Remove Shock on you when you use a Mana Flask〔繁中待核對〕 | 主題 魔力、精魂與成本、防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常、藥劑、護符與資源層數 | 28735, 51999 |
| 25429 | 腳踏實地 (Grounded in the Earth) | 增加16% 暈眩門檻〔套用數值〕 (16% increased Stun Threshold)<br>增加 16% 技能效果持續時間 (16% increased Skill Effect Duration) | 主題 防禦、抗性與承傷、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 34084, 38103, 41838 |
| 13844 | 危境增長 (Growing Peril) | 1% increased Chaos Damage over Time per 1% Capped Chaos Resistance〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | — |
| 14945 | 人海戰術 (Growing Swarm) | 召喚物增加20%範圍效果〔套用數值〕 (Minions have 20% increased Area of Effect)<br>召喚物增加 20% 冷卻時間恢復速度 (Minions have 20% increased Cooldown Recovery Rate) | 主題 生命與回復、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 1218, 1447, 34552 |
| 4331 | 引領之手 (Guided Hand) | The next Attack you use within 4 seconds after Heavy Stunning a Rare or Unique Enemy is Ancestrally Boosted〔繁中待核對〕<br>被先祖強化的攻擊增加30% 傷害〔套用數值〕 (Ancestrally Boosted Attacks deal 30% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 17112, 33590, 55190 |
| 46499 | 膽量 (Guts) | 增加30%耐力球持續時間〔套用數值〕 (30% increased Endurance Charge Duration)<br>每消耗一顆耐力球，恢復3% 生命〔套用數值〕 (Recover 3% of maximum Life for each Endurance Charge consumed) | 主題 生命與回復、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 38365 |
| 29762 | 喉鳴咆哮 (Guttural Roar) | 增加 25% 戰吼施放速度 (25% increased Warcry Speed)<br>[Warcry\|戰吼]會[Debilitate\|虛弱]敵人 (Warcries Debilitate Enemies)<br>戰吼技能增加25% 範圍效果〔套用數值〕 (Warcry Skills have 25% increased Area of Effect) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 8460, 40328, 62200 |
| 44974 | 冰雹 (Hail) | 強化攻擊獲得16%傷害的額外冰冷傷害〔套用數值〕 (Empowered Attacks Gain 16% of Damage as Extra Cold Damage) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 60700 |
| 15374 | 心心向榮 (Hale Heart) | 增加 15% 生命恢復率 (15% increased Life Recovery rate) | 主題 生命與回復 | 39759, 48035 |
| 52803 | 健壯旅人 (Hale Traveller) | 20% increased Evasion Rating if you've used a Life Flask in the past 8 seconds〔繁中待核對〕<br>生命藥劑每秒獲得0.25充能〔套用數值〕 (Life Flasks gain 0.25 charges per Second)<br>增加25% 生命藥劑充能獲取〔套用數值〕 (25% increased Life Flask Charges gained) | 主題 生命與回復、防禦、抗性與承傷、藥劑、護符與資源層數 | 7412, 45709, 59356 |
| 34531 | 聖潔 (Hallowed) | Add 20% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>Add 20% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 3471, 25363, 44098 |
| 50609 | 不易死亡 (Hard to Kill) | 增加40%藥劑生命恢復率〔套用數值〕 (40% increased Flask Life Recovery rate)<br>每秒回復 0.75% 生命 (Regenerate 0.75% of maximum Life per second) | Duelist：不易死亡 (Hard to Kill)／增加40%藥劑生命恢復率〔套用數值〕 (40% increased Flask Life Recovery rate)<br>每秒回復 0.75% 生命 (Regenerate 0.75% of maximum Life per second)<br>Mercenary：不易死亡 (Hard to Kill)／增加40%藥劑生命恢復率〔套用數值〕 (40% increased Flask Life Recovery rate)<br>每秒回復 0.75% 生命 (Regenerate 0.75% of maximum Life per second)<br>旗標 isSwitchable<br>主題 生命與回復、藥劑、護符與資源層數 | 11916, 14926, 62588 |
| 40480 | 和諧發電 (Harmonic Generator) | 增加40%暴擊球持續時間〔套用數值〕 (40% increased Power Charge Duration)<br>增加40%你以暴擊施加之感電的幅度〔套用數值〕 (40% increased Magnitude of Shock you inflict with Critical Hits) | 主題 暴擊與傷害條件、中毒、流血與其他異常、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 1953 |
| 12611 | 駕馭元素 (Harness the Elements) | 每對敵人施加一種元素異常狀態，傷害增加20%〔套用數值〕 (20% increased Damage for each type of Elemental Ailment on Enemy) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 31683, 32155, 44204, 64213 |
| 26331 | 嚴冬 (Harsh Winter) | 增加8% 冰冷技能施放速度〔套用數值〕 (8% increased Cast Speed with Cold Skills)<br>增加 16% 技能效果持續時間 (16% increased Skill Effect Duration) | 主題 移動、攻速與施法速度、法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 3128, 12166, 33221 |
| 44293 | 加速屏障 (Hastening Barrier) | 增加5%施法速度 (5% increased Cast Speed)<br>滿血時增加 10% 施放速度 (10% increased Cast Speed when on Full Life) | 主題 生命與回復、移動、攻速與施法速度 | 14096 |
| 48215 | 爆頭 (Headshot) | 增加30%命中值〔套用數值〕 (30% increased Accuracy Rating)<br>Projectiles have 50% increased Critical Damage Bonus against Enemies further than 6m〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 20894, 47157 |
| 16820 | Heart of the Brave〔繁中待核對〕 | 若你近期有擊中，增加 30% 護甲 (30% increased Armour if you have been Hit Recently)<br>增加15%補償效果速度〔套用數值〕 (15% increased speed of Recoup Effects) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 7527, 38615, 49694 |
| 35966 | 心臟組織 (Heart Tissue) | 若你近期被擊中，每秒回復0.5% 最大生命〔套用數值〕 (Regenerate 0.5% of maximum Life per second if you have been Hit Recently)<br>承受的10% 傷害補償為生命〔套用數值〕 (10% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 38368, 44316, 54288 |
| 9896 | 懾心氣場 (Heartstopping Presence) | 處於你存在範圍中的敵人減少75% 生命回復率〔套用數值〕 (Enemies in your Presence have 75% reduced Life Regeneration rate) | 主題 生命與回復 | 292, 40006 |
| 372 | 隔熱 (Heatproof) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+30% of Armour also applies to Fire Damage〔繁中待核對〕<br>減少30%你身上的點燃效果〔套用數值〕 (30% reduced Magnitude of Ignite on you) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 14655, 54340 |
| 11826 | 重磅彈藥 (Heavy Ammunition) | 減少5% 攻擊速度〔套用數值〕 (5% reduced Attack Speed)<br>增加40%投射物傷害〔套用數值〕 (40% increased Projectile Damage)<br>增加40%投射物暈眩累積〔套用數值〕 (40% increased Projectile Stun Buildup) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 17726 |
| 59589 | 沉重鎧甲 (Heavy Armour) | Gain Armour equal to 150% of total Strength Requirements of Equipped Boots, Gloves and Helmet〔繁中待核對〕 | 主題 屬性與門檻、防禦、抗性與承傷 | 10830, 52659 |
| 27290 | 沉重之刃 (Heavy Blade) | Sword Skills have 3% increased Area of Effect per Enemy killed Recently, up to a maximum of 30%〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 26697, 38564 |
| 27491 | 重裝緩衝 (Heavy Buffer) | 增加40% 最大能量護盾〔套用數值〕 (40% increased maximum Energy Shield)<br>所受傷害的5% 會穿透能量護盾〔套用數值〕 (5% of Damage taken bypasses Energy Shield) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 3471, 4061, 36994 |
| 56997 | 激烈碰撞 (Heavy Contact) | 會沉重暈眩敵人的擊中具有撲殺效果 (Hits that Heavy Stun Enemies have Culling Strike) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 23861, 54886, 56595 |
| 15617 | 重度飲用者 (Heavy Drinker) | 增加 30% 來自藥劑的生命恢復 (30% increased Life Recovery from Flasks)<br>Life Flasks applied to you grant Guard for 4 seconds equal to 8% of the Life Recovery they apply〔繁中待核對〕 | 主題 生命與回復、藥劑、護符與資源層數 | 48589 |
| 4959 | 厚重冰霜 (Heavy Frost) | 增加 20% 冰凍累積 (20% increased Freeze Buildup)<br>擊中無視被冰凍敵人的非負值元素抗性 (Hits ignore non-negative Elemental Resistances of Frozen Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 12166, 22713, 33221 |
| 41512 | 重裝武器 (Heavy Weaponry) | 增加15% 近戰傷害〔套用數值〕 (15% increased Melee Damage)<br>增加15%近戰傷害的暈眩累積〔套用數值〕 (15% increased Stun Buildup with Melee Damage)<br>+15 力量 (+15 to Strength) | 主題 屬性與門檻、攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 43575 |
| 48418 | 重型單位 (Hefty Unit) | +3 to Stun Threshold per Strength〔繁中待核對〕 | 主題 屬性與門檻、防禦、抗性與承傷、中毒、流血與其他異常 | 34671, 38235 |
| 17894 | 她的最後一口 (Her Final Bite) | 持弓類武器時增加 20% 物理傷害 (20% increased Physical Damage with Bows)<br>弓攻擊具有撲殺效果 (Bow Attacks have Culling Strike) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 攻擊、武器與投射物、暴擊與傷害條件 | 58058, 60708 |
| 479 | 潛藏型態 (Hidden Forms) | 變形時獲得8%傷害的額外隨機元素傷害〔套用數值〕 (Gain 8% of Damage as Extra Damage of a random Element while Shapeshifted) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 28770, 29126 |
| 14258 | Hidden Hand〔繁中待核對〕 | 每當你使用號令技能時，有35%滿溢機率獲得一層傀儡大師〔套用數值〕 (35% Surpassing Chance to gain a Puppet Master stack whenever you use a Command Skill) | — | 7104, 13123 |
| 41935 | 巨熊獸皮 (Hide of the Bear) | 你變形期間，增加25%暈眩門檻〔套用數值〕 (25% increased Stun Threshold while Shapeshifted)<br>變形時增加40% 護甲〔套用數值〕 (40% increased Armour while Shapeshifted)<br>+1% to Maximum Fire Resistance while Shapeshifted〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 6735, 34782 |
| 30456 | 高度警戒 (High Alert) | 滿血狀態時增加25% 暈眩門檻〔套用數值〕 (25% increased Stun Threshold while on Full Life)<br>滿血時增加50% 閃避值〔套用數值〕 (50% increased Evasion Rating when on Full Life) | 主題 生命與回復、防禦、抗性與承傷、中毒、流血與其他異常 | 11813, 38044, 38358 |
| 54805 | 受阻之力 (Hindered Capabilities) | 擊中受阻礙敵人時，增加30%造成的傷害〔套用數值〕 (30% increased Damage with Hits against Hindered Enemies)<br>你施加的減益效果增加 10% 緩速幅度 (Debuffs you inflict have 10% increased Slow Magnitude) | 主題 暴擊與傷害條件 | 59053 |
| 60273 | 滯礙險阻 (Hindering Obstacles) | 危險造成的減益效果增加30% 緩速幅度〔套用數值〕 (Debuffs inflicted by Hazards have 30% increased Slow Magnitude)<br>增加30%危險的禁錮累積〔套用數值〕 (30% increased Hazard Immobilisation buildup) | 主題 陷阱、擲彈、潛行與伏擊 | 28199, 34845, 40626 |
| 23935 | Hinekora's Fury〔繁中待核對〕 | Enemies killed by your Melee Totems have a 10% chance to Explode, dealing 25% of their maximum Life as Fire Damage〔繁中待核對〕 | 主題 生命與回復、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 8538, 38377 |
| 5660 | Hinekora's Protection〔繁中待核對〕 | +10% to Chaos Resistance while you have a Totem〔繁中待核對〕<br>Your Totems cannot die if they have been Summoned Recently〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 34635, 40415, 41010, 48508 |
| 28329 | Hoarfrost〔繁中待核對〕 | Fragment Skills fire 3 additional Projectiles if no Fragments have been triggered Recently〔繁中待核對〕<br>Fragment Skills have 25% increased Freeze Buildup〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 5374, 36723 |
| 23078 | 神聖保護者 (Holy Protector) | 召喚物增加 25% 最大生命 (Minions have 25% increased maximum Life)<br>增加10%格擋機率〔套用數值〕 (10% increased Block chance) | 主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 47242, 54964 |
| 53150 | Honed Blade〔繁中待核對〕 | 增加15%命中值〔套用數值〕 (15% increased Accuracy Rating)<br>擊中對稀有和傳奇增加50% 傷害〔套用數值〕 (50% increased Damage with Hits against Rare and Unique Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 15270, 17589, 64462 |
| 28992 | 敏銳本能 (Honed Instincts) | 增加 10% 投射物速度 (10% increased Projectile Speed)<br>增加 6% 攻擊速度 (6% increased Attack Speed)<br>+10 敏捷 (+10 to Dexterity) | Huntress：野性直覺 (Primal Instinct)／增加 8% 攻擊速度 (8% increased Attack Speed)<br>增加 6% 範圍效果 (6% increased Area of Effect)<br>+10 敏捷 (+10 to Dexterity)<br>旗標 isSwitchable<br>主題 屬性與門檻、移動、攻速與施法速度、攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 4313, 13783, 16460, 18548, 22795, 43923, 50328, 62628 |
| 48014 | 毫無榮譽 (Honourless) | 若你近期以近戰攻擊擊中一個敵人，增加25%護甲值〔套用數值〕 (25% increased Armour if you've Hit an Enemy with a Melee Attack Recently)<br>增加50%對禁錮敵人的近戰傷害〔套用數值〕 (50% increased Melee Damage against Immobilised Enemies) | 主題 防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件 | 24855, 40415, 63790 |
| 4673 | 巨力猛擊 (Hulking Smash) | 30% increased Stun Buildup〔繁中待核對〕<br>+15 力量 (+15 to Strength) | 主題 屬性與門檻、中毒、流血與其他異常 | 10047, 51812 |
| 57471 | 蹲守 (Hunker Down) | 格擋時回復 20 生命 (Recover 20 Life when you Block)<br>+2% to maximum Block chance〔繁中待核對〕<br>被格擋的擊中具有80% 更少擊退距離〔套用數值〕 (80% less Knockback Distance for Blocked Hits) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 42578 |
| 48617 | 獵手 (Hunter) | 擊中惡魔時增加 50% 傷害 (50% increased damage against Demons)<br>增加50%野獸身上的異常狀態持續時間〔套用數值〕 (50% increased duration of Ailments on Beasts)<br>增加50%對不死敵人的傷害〔套用數值〕 (50% increased damage against Undead enemies)<br>增加50%對創造物的禁錮累積〔套用數值〕 (50% increased Immobilisation buildup against Constructs) | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 1915, 2978, 6266, 11667, 15839 |
| 33099 | 狩獵者巫符 (Hunter's Talisman) | +1 Charm Slot〔繁中待核對〕 | 主題 藥劑、護符與資源層數 | 21111, 25029, 43522 |
| 32655 | 狩獵盟友 (Hunting Companion) | 增加20%撲殺門檻〔套用數值〕 (20% increased Culling Strike Threshold)<br>當你的盟友位於你的存在範圍內，你對野獸造成撲殺 (Culling Strike against Beasts while your Companion is in your Presence) | 主題 攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 24178, 33514, 52415 |
| 23907 | 冰風暴 (Ice Storm) | Gain 6% of Cold damage as Extra Lightning damage〔繁中待核對〕<br>減少15% 你所承受的冰緩效果〔套用數值〕 (15% reduced Effect of Chill on you)<br>增加15%你所施加之[Chill\|冰緩]的[BuffMagnitude\|幅度] (15% increased Magnitude of Chill you inflict) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 17044, 35387, 44685 |
| 55847 | 冰牆 (Ice Walls) | 增加200%冰晶的生命〔套用數值〕 (200% increased Ice Crystal Life) | 主題 生命與回復 | 23455, 27274 |
| 4031 | 破冰者 (Icebreaker) | Add 50% of maximum Energy Shield to your Freeze Threshold〔繁中待核對〕 | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 32672, 50403 |
| 32932 | 伊克羅特之獄炎 (Ichlotl's Inferno) | 每點盛怒同時會增加1%火焰傷害〔套用數值〕 (Every Rage also grants 1% increased Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 7720, 14205 |
| 7341 | 無視疼痛 (Ignore Pain) | 被敵人擊中時獲得 3 層盛怒 (Gain 3 Rage when Hit by an Enemy)<br>每一層盛怒也會增加2% 暈眩門檻〔套用數值〕 (Every Rage also grants 2% increased Stun Threshold) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常、藥劑、護符與資源層數 | 33244, 56342 |
| 51105 | Ikiaho's Teachings〔繁中待核對〕 | 主要技能增加10% 保留效率〔套用數值〕 (Meta Skills have 10% increased Reservation Efficiency)<br>10% increased Mana Cost Efficiency of Skills used by Totems〔繁中待核對〕 | 主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 21127, 35974, 48979 |
| 1823 | 明光之冠 (Illuminated Crown) | 增加20% 照亮範圍〔套用數值〕 (20% increased Light Radius)<br>裝備頭盔的能量護盾提高70%〔套用數值〕 (70% increased Energy Shield from Equipped Helmet) | 主題 防禦、抗性與承傷 | 3471, 7424, 25363 |
| 50912 | 吸收之力 (Imbibed Power) | 6% increased Attack Speed if you've used a Flask in the past 8 seconds〔繁中待核對〕<br>25% increased Damage if you've used a Life Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 21314, 49461 |
| 19156 | 無形 (Immaterial) | 50% increased Evasion Rating if Energy Shield Recharge has started in the past 2 seconds〔繁中待核對〕<br>擁有能量護盾時，增加30% 閃避值〔套用數值〕 (30% increased Evasion Rating while you have Energy Shield) | 主題 防禦、抗性與承傷 | 12249, 17283 |
| 53030 | 焚化 (Immolation) | 增加25%點燃幅度〔套用數值〕 (25% increased Ignite Magnitude)<br>+10 力量 (+10 to Strength) | 主題 屬性與門檻、中毒、流血與其他異常 | 11525, 48267 |
| 24062 | 不朽惡名 (Immortal Infamy) | 增加6% 生命恢復率〔套用數值〕 (6% increased Life Recovery rate)<br>擊殺時恢復 2% 生命 (Recover 2% of maximum Life on Kill)<br>+10 智慧 (+10 to Intelligence) | 主題 屬性與門檻、生命與回復 | 3042, 54351 |
| 51871 | 不朽渴望 (Immortal Thirst) | 增加15% 最大能量護盾〔套用數值〕 (15% increased maximum Energy Shield)<br>增加25%魔力偷取量〔套用數值〕 (25% increased amount of Mana Leeched) | 主題 魔力、精魂與成本、防禦、抗性與承傷 | 3042, 8045 |
| 16626 | 衝擊範圍 (Impact Area) | 若近期有暈眩敵人，增加12% 範圍效果〔套用數值〕 (12% increased Area of Effect if you have Stunned an Enemy Recently)<br>攻擊增加12% 效果範圍〔套用數值〕 (12% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 9918, 53089, 62023 |
| 64443 | 衝擊之力 (Impact Force) | 20% increased Stun Buildup〔繁中待核對〕<br>增加25%攻擊範圍傷害〔套用數值〕 (25% increased Attack Area Damage)<br>5% Surpassing chance for Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 10474, 41126, 62023 |
| 46696 | 損害 (Impair) | 持單手武器時增加 25% 傷害 (25% increased Damage with One Handed Weapons)<br>攻擊擊中時有10% 機率造成癱瘓〔套用數值〕 (Attacks have 10% chance to Maim on Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 8629, 57552 |
| 21748 | 末日厄運 (Impending Doom) | 詛咒啟動速度加快40%〔套用數值〕 (40% faster Curse Activation)<br>Your Curses have 20% increased Effect if 50% of Curse Duration expired〔繁中待核對〕 | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 6570, 54725 |
| 65023 | 無敵甲殼 (Impenetrable Shell) | Defend with 150% of Armour against Hits from Enemies that are further than 6m away〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 13942 |
| 35028 | 深入其中 (In the Thick of It) | 被包圍時，每秒回復2.5% 生命〔套用數值〕 (Regenerate 2.5% of maximum Life per second while Surrounded) | 主題 生命與回復 | 22556, 51974 |
| 57379 | 面部攻擊 (In Your Face) | 40% increased Melee Damage with Hits on targets within 2 metres〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 15427, 39190, 49111 |
| 62310 | 爆燃 (Incendiary) | 增加60%易燃幅度〔套用數值〕 (60% increased Flammability Magnitude)<br>對燃燒敵人的擊中傷害增加30%〔套用數值〕 (30% increased Damage with Hits against Burning Enemies) | 主題 暴擊與傷害條件 | 2097, 9796, 36325 |
| 47270 | 不可逃脫之凍寒 (Inescapable Cold) | 增加 40% 冰凍累積 (40% increased Freeze Buildup)<br>增加 20% 敵人冰凍持續時間 (20% increased Freeze Duration on Enemies) | 主題 法術、元素與穿透、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 17380, 32763, 52799, 62914 |
| 61354 | 煉獄上限 (Infernal Limit) | +1 to maximum Fire Infusions〔繁中待核對〕 | 主題 法術、元素與穿透 | 29391, 50383 |
| 36085 | Infused Edge〔繁中待核對〕 | 增加15% 中毒持續時間〔套用數值〕 (15% increased Poison Duration)<br>Recover 2% of maximum Mana on kill against enemies affected by Necrotic Poison〔繁中待核對〕 | 主題 魔力、精魂與成本、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 15270, 17589, 37548 |
| 57110 | 灌注血肉 (Infused Flesh) | +20 最大生命 (+20 to maximum Life)<br>承受的10% 傷害補償為生命〔套用數值〕 (10% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 46561, 62159 |
| 38965 | 灌注上限 (Infused Limits) | +1 to maximum number of Elemental Infusions〔繁中待核對〕 | 主題 法術、元素與穿透 | 51303, 65226 |
| 24764 | 灌注力量 (Infusing Power) | 拾取元素灌注時,有10%機率 (10% chance when collecting an Elemental Infusion to gain an)<br>獲得額外一個同類型的元素灌注 (additional Elemental Infusion of the same type) | 主題 法術、元素與穿透 | 12324, 65226 |
| 59387 | 力量灌注 (Infusion of Power) | 當你拾起元素灌注時，獲得一顆暴擊球 (Gain a Power Charge when you consume an Elemental Infusion) | 主題 法術、元素與穿透、藥劑、護符與資源層數 | 51892 |
| 39567 | 獨創 (Ingenuity) | +25智慧〔套用數值〕 (+25 to Intelligence) | 主題 屬性與門檻 | 50755, 50816, 53188 |
| 46683 | 承傳力量 (Inherited Strength ) | Warcries have 15% chance to Empower 3 additional Attacks〔繁中待核對〕 | 主題 屬性與門檻、攻擊、武器與投射物、詛咒、印記、捷與戰吼 | 15247, 30553 |
| 23227 | 先機 (Initiative) | Skills used while Readied Gain 5% of Damage as Extra Physical Damage〔繁中待核對〕<br>Skills used while Readied have 10% increased Area of Effect〔繁中待核對〕 | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 3516, 55348 |
| 64239 | 天生符文 (Innate Rune) | Adds 1 to 37 Lightning damage to Attacks〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 2733, 61367 |
| 30562 | 內在信仰 (Inner Faith) | 增加 20% 閃避值 (20% increased Evasion Rating)<br>增加 20% 最大能量護盾 (20% increased maximum Energy Shield)<br>減少在你身上的詛咒效果 25% (25% reduced effect of Curses on you) | 主題 防禦、抗性與承傷、詛咒、印記、捷與戰吼 | 3203, 11032, 13711 |
| 116 | 明察秋毫 (Insightfulness) | 增加 18% 最大能量護盾 (18% increased maximum Energy Shield)<br>增加 12% 魔力回復率 (12% increased Mana Regeneration Rate)<br>增加6% 智慧〔套用數值〕 (6% increased Intelligence) | 主題 屬性與門檻、生命與回復、魔力、精魂與成本、防禦、抗性與承傷 | 6715, 44359 |
| 16150 | 鼓舞人心的盟友 (Inspiring Ally) | 盟友傷害增減也會套用於你 (Increases and Reductions to Companion Damage also apply to you) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 37971, 44699, 57933 |
| 4661 | 激昂之首 (Inspiring Leader) | Banners also grant +25% to all Elemental Resistances for affected targets〔繁中待核對〕 | 主題 法術、元素與穿透 | 12821, 20785, 20842, 65353 |
| 33755 | Instilled Venom〔繁中待核對〕 | 增加15% 中毒持續時間〔套用數值〕 (15% increased Poison Duration)<br>10% chance to Wither on Hit for 4 seconds per Necrotic Poison on targets〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 33387 |
| 9736 | 絕緣步伐 (Insulated Treads) | 獲得相當於已裝備長靴的閃避值和護甲值中較低者的異常狀態門檻 (Gain Ailment Threshold equal to the lowest of Evasion and Armour on your Boots)<br>增加25% 護甲值和閃避值〔套用數值〕 (25% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 45037, 61318, 62235 |
| 48649 | 絕緣獸皮 (Insulating Hide) | 你變形期間，能量護盾開始充能速度加快20%。〔套用數值〕 (20% faster start of Energy Shield Recharge while Shapeshifted)<br>+20% of Armour also applies to Elemental Damage while Shapeshifted〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 31673, 51485 |
| 46182 | 劇烈劑量 (Intense Dose) | 造成巽常狀熊的機率增加20%〔套用數值〕 (20% increased chance to inflict Ailments)<br>增加15%敵人身上的傷害型異常狀態持續時間〔套用數值〕 (15% increased Duration of Damaging Ailments on Enemies) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 33838, 42460 |
| 65016 | 熊熊烈火 (Intense Flames) | 對燃燒敵人的擊中傷害增加35%〔套用數值〕 (35% increased Damage with Hits against Burning Enemies) | 主題 暴擊與傷害條件 | 7378, 11505 |
| 35369 | 能量投入 (Investing Energies) | 站立時，增加 35% 魔力回復率 (35% increased Mana Regeneration Rate while stationary) | 主題 生命與回復、魔力、精魂與成本 | 1459, 43579 |
| 41394 | 振奮統治者 (Invigorating Archon) | Archon Buffs also grant +20% to all Elemental Resistances〔繁中待核對〕<br>統治者增益效果同時增加10%移動速度〔套用數值〕 (Archon Buffs also grant 10% increased Movement Speed) | 主題 移動、攻速與施法速度、法術、元素與穿透 | 10841, 55938 |
| 28408 | 激發仇恨 (Invigorating Hate) | 變形回人類型態時會消耗所有盛怒並根據每1消耗的盛怒回復1%最大生命〔套用數值〕 (Consume all Rage when Shapeshifting to Human form to recover 1% of maximum life per Rage Consumed) | 主題 生命與回復、召喚、同伴、圖騰與變形、藥劑、護符與資源層數 | 21413, 27860, 65042 |
| 24491 | 祈願迴響 (Invocated Echoes) | 祈願法術有40% 機率消耗一半的能量〔套用數值〕 (Invocated Spells have 40% chance to consume half as much Energy) | 主題 冷卻、範圍、持續時間與觸發 | 18856, 20140 |
| 51934 | 祈願之語 (Invocated Efficiency) | 增加10%魔力消耗效率〔套用數值〕 (10% increased Mana Cost Efficiency)<br>觸發法術增加40% 造成的法術傷害〔套用數值〕 (Triggered Spells deal 40% increased Spell Damage) | 主題 魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 20641, 43281 |
| 338 | 祈願上限 (Invocated Limit) | 增加30%祈願技能的最大能量〔套用數值〕 (Invocated skills have 30% increased Maximum Energy) | 主題 冷卻、範圍、持續時間與觸發 | 20140, 38069 |
| 31724 | 鋼鐵拖鞋 (Iron Slippers) | +2 to Armour per 1 Item Energy Shield on Equipped Boots〔繁中待核對〕<br>減少12%你身上的減益效果緩速程度〔套用數值〕 (12% reduced Slowing Potency of Debuffs on You) | 主題 防禦、抗性與承傷 | 2074, 10635, 45301 |
| 22626 | 無可修復 (Irreparable) | 增加100%護甲破壞持續時間〔套用數值〕 (100% increased Armour Break Duration) | 主題 防禦、抗性與承傷、冷卻、範圍、持續時間與觸發 | 30136, 45227, 48717 |
| 16618 | 萬事通 (Jack of all Trades) | 2% increased Damage per 5 of your lowest Attribute〔繁中待核對〕 | 主題 屬性與門檻、暴擊與傷害條件 | 4492, 24511, 35688 |
| 10265 | 標槍 (Javelin) | 增加40%使用長矛時暴擊傷害加成〔套用數值〕 (40% increased Critical Damage Bonus with Spears) | 主題 暴擊與傷害條件 | 18910, 36071 |
| 3663 | 岡姆之祝 (Kaom's Blessing) | 使用戰吼後下一個由自身施放的火焰法術會受到先祖強化 (The next Fire Spell you cast yourself after using a Warcry is Ancestrally Boosted) | 主題 法術、元素與穿透、詛咒、印記、捷與戰吼 | — |
| 60955 | Kaom's Roar〔繁中待核對〕 | Your Warcries cause your Molten Fissures to Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物、詛咒、印記、捷與戰吼 | 20850 |
| 37302 | 遏制 (Kept at Bay) | 砲塔使用的攻擊增加10% 攻擊速度〔套用數值〕 (Attacks used by Ballistas have 10% increased Attack Speed)<br>增加50%砲塔的禁錮累積〔套用數值〕 (50% increased Ballista Immobilisation buildup) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 24368 |
| 56453 | 殺手本能 (Killer Instinct) | 滿血時增加40% 攻擊傷害〔套用數值〕 (40% increased Attack Damage while on Full Life)<br>貧血時增加60%攻擊傷害〔套用數值〕 (60% increased Attack Damage while on Low Life) | 主題 生命與回復、攻擊、武器與投射物、暴擊與傷害條件 | 37691, 44423 |
| 5580 | Kitava's Voracity〔繁中待核對〕 | Enemies Cannot Leech Life From you while you have a Totem〔繁中待核對〕<br>Your Totems apply Ravenous on Hit for 8 seconds〔繁中待核對〕 | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 9568, 42710, 55152, 65287 |
| 26107 | 風箏高手 (Kite Runner) | 增加 3% 移動速度 (3% increased Movement Speed)<br>增加 15% 投射物速度 (15% increased Projectile Speed)<br>增加 15% 投射物傷害 (15% increased Projectile Damage) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 15438, 33713, 52361, 56023 |
| 24736 | 奇術之騎士 (Knight of Chitus) | 獲得等同12% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 12% of Evasion Rating)<br>增加15%格擋機率〔套用數值〕 (15% increased Block chance)<br>增加15%受招架減益效果的幅度〔套用數值〕 (15% increased Parried Debuff Magnitude) | 主題 防禦、抗性與承傷 | 3191, 35623 |
| 9863 | 伊澤洛之騎士 (Knight of Izaro) | +12% of Armour also applies to Elemental Damage〔繁中待核對〕<br>獲得等同10% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 10% of Evasion Rating)<br>25% reduced Armour Break taken〔繁中待核對〕<br>旗幟技能增加15% 光環幅度〔套用數值〕 (Banner Skills have 15% increased Aura Magnitudes) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 3191, 65324 |
| 1861 | 塔克司之騎士 (Knight of Tarcus) | +20% of Armour also applies to Elemental Damage〔繁中待核對〕<br>增加30%存在範圍的效果範圍〔套用數值〕 (30% increased Presence Area of Effect)<br>增加15% 生成的榮耀〔套用數值〕 (15% increased Glory generation) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 658, 65324 |
| 57079 | 眾所周知 (Known by All) | Temporary Minion Skills have +2 to Limit of Minions summoned〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形 | 15842, 19966, 22221 |
| 2397 | 最後一博 (Last Stand) | 若你近期被沉重暈眩，增加25% 攻擊傷害〔套用數值〕 (25% increased Attack Damage if you have been Heavy Stunned Recently)<br>若你沒有剩餘的生命藥劑使用次數，增加25% 攻擊傷害〔套用數值〕 (25% increased Attack Damage while you have no Life Flask uses left)<br>被包圍時，增加25%攻擊傷害〔套用數值〕 (25% increased Attack Damage while Surrounded)<br>貧血時增加25%攻擊傷害〔套用數值〕 (25% increased Attack Damage while on Low Life) | 主題 生命與回復、攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常、藥劑、護符與資源層數 | 5324, 16111, 46268, 54437 |
| 63365 | Lasting Anguish〔繁中待核對〕 | 20% reduced Life Regeneration Rate of targets per Impale you have Extracted from them in the past 8 seconds〔繁中待核對〕<br>25% Surpassing chance to extract an additional Impale〔繁中待核對〕 | 主題 生命與回復、攻擊、武器與投射物 | 12398, 13890, 46385 |
| 64659 | 持續恩惠 (Lasting Boons) | 減少20%你身上的減益效果緩速程度〔套用數值〕 (20% reduced Slowing Potency of Debuffs on You)<br>你身上的增益效果減緩10% 失效〔套用數值〕 (Buffs on you expire 10% slower) | — | 3355, 22538 |
| 58096 | 持久咒語 (Lasting Incantations) | 增加 20% 法術傷害 (20% increased Spell Damage)<br>增加 15% 技能效果持續時間 (15% increased Skill Effect Duration) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 6008, 17411, 34096 |
| 61741 | 持久毒素 (Lasting Toxins) | 增加 10% 技能效果持續時間 (10% increased Skill Effect Duration)<br>增加40% 中毒持續時間〔套用數值〕 (40% increased Poison Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 23608, 40024 |
| 18496 | 持久創傷 (Lasting Trauma) | 減少5% 攻擊速度〔套用數值〕 (5% reduced Attack Speed)<br>增加30%你所施加之異常狀態的幅度〔套用數值〕 (30% increased Magnitude of Ailments you inflict)<br>增加20%敵人身上的傷害型異常狀態持續時間〔套用數值〕 (20% increased Duration of Damaging Ailments on Enemies) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 13856, 50616 |
| 8607 | 拉維安加之酒 (Lavianga's Brew) | 30% increased Mana Cost Efficiency of Attacks if you've〔繁中待核對〕<br>used a Mana Flask in the past 8 seconds〔繁中待核對〕 | 主題 魔力、精魂與成本、攻擊、武器與投射物、藥劑、護符與資源層數 | 1973, 46665 |
| 45599 | 圍城 (Lay Siege) | 1% increased Damage per 1% Chance to Block〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 6689, 24912, 32885 |
| 40687 | 以身作則 (Lead by Example) | 增加30%存在範圍的效果範圍〔套用數值〕 (30% increased Presence Area of Effect)<br>處於你存在範圍中的友方增加30% 生成的榮耀〔套用數值〕 (Allies in your Presence have 30% increased Glory generation) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 5740, 20675, 55930 |
| 51446 | 皮革綁縛護手 (Leather Bound Gauntlets) | +1 to Evasion Rating per 1 Item Armour on Equipped Gloves〔繁中待核對〕 | 主題 防禦、抗性與承傷 | 19750, 29399, 53647 |
| 63431 | 偷取毒素 (Leeching Toxins) | 增加30%你所施加之中毒的幅度〔套用數值〕 (30% increased Magnitude of Poison you inflict)<br>擊殺一個中毒的敵人時，恢復3% 最大生命〔套用數值〕 (Recover 3% of maximum Life on Killing a Poisoned Enemy) | 主題 生命與回復、中毒、流血與其他異常 | 60210, 61119 |
| 19644 | 黑暗左手 (Left Hand of Darkness) | 攻擊獲得相當於傷害5% 的額外混沌傷害〔套用數值〕 (Attacks Gain 5% of Damage as extra Chaos Damage)<br>召喚物有20% 額外物理傷害減免〔套用數值〕 (Minions have 20% additional Physical Damage Reduction)<br>Minions have +23% to Chaos Resistance〔繁中待核對〕 | 主題 防禦、抗性與承傷、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形、藥劑、護符與資源層數 | 14505, 32258 |
| 4091 | 左心室 (Left Ventricle) | 增加20%補償效果速度〔套用數值〕 (20% increased speed of Recoup Effects) | 主題 生命與回復 | 38368, 38835, 44316 |
| 55375 | 舔舐傷口 (Licking Wounds) | 召喚物增加 15% 最大生命 (Minions have 15% increased maximum Life)<br>5% increased Life and Mana Regeneration Rate for each Minion in your Presence, up to a maximum of 40%〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、召喚、同伴、圖騰與變形 | 23195, 38433, 40511, 62748 |
| 7344 | 死而復生 (Life from Death) | 擊殺時恢復 3% 生命 (Recover 3% of maximum Life on Kill) | Monk：死而復生 (Life from Death)／擊殺時恢復 3% 生命 (Recover 3% of maximum Life on Kill)<br>Shadow：Reaping〔繁中待核對〕／擊殺時恢復 1% 生命 (Recover 1% of maximum Life on Kill)<br>Gain 10 Life on dealing an Opening Blow〔繁中待核對〕<br>旗標 isSwitchable<br>主題 生命與回復 | 26931, 58182 |
| 31129 | 一生之友 (Lifelong Friend) | 若你所有的召喚物皆為盟友，則召喚物復活速度加快35%〔套用數值〕 (Minions Revive 35% faster if all your Minions are Companions) | 主題 召喚、同伴、圖騰與變形 | 28475, 37971, 63618 |
| 55131 | 輕快腳步 (Light on your Feet) | 增加 3% 移動速度 (3% increased Movement Speed)<br>免疫阻礙 (Immune to Hinder)<br>免疫癱瘓 (Immune to Maim) | 主題 移動、攻速與施法速度、中毒、流血與其他異常 | 20749, 37519 |
| 13738 | 迅雷 (Lightning Quick) | 增加14% 閃電傷害〔套用數值〕 (14% increased Lightning Damage)<br>閃電技能增加6% 攻擊和施放速度〔套用數值〕 (6% increased Attack and Cast Speed with Lightning Skills) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 37372 |
| 44566 | 雷霆之杖 (Lightning Rod) | 擊中造成的閃電傷害有30% 機率為幸運〔套用數值〕 (30% chance for Lightning Damage with Hits to be Lucky) | 主題 法術、元素與穿透、暴擊與傷害條件 | 48846 |
| 60878 | Lightning Storm〔繁中待核對〕 | 獲得相當於6% 閃電傷害的額外冰冷傷害〔套用數值〕 (Gain 6% of Lightning damage as Extra Cold damage)<br>減少15% 你身上的感電效果〔套用數值〕 (15% reduced effect of Shock on you)<br>你所施加之感電的幅度增加15%〔套用數值〕 (15% increased Magnitude of Shock you inflict) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 17044, 23094, 44405 |
| 37888 | 無盡追獵 (Limitless Pursuit) | 增加 4% 移動速度 (4% increased Movement Speed)<br>增加14% 冷卻恢復速度〔套用數值〕 (14% increased Cooldown Recovery Rate) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、移動、攻速與施法速度、冷卻、範圍、持續時間與觸發 | 29663, 63772 |
| 56063 | 殘留恐懼 (Lingering Horror) | 增加29%混沌傷害〔套用數值〕 (29% increased Chaos Damage)<br>增加 15% 技能效果持續時間 (15% increased Skill Effect Duration) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 12419 |
| 16499 | 殘留低語 (Lingering Whispers) | 增加40% 詛咒的持續時間〔套用數值〕 (40% increased Curse Duration)<br>增加10% 詛咒幅度〔套用數值〕 (10% increased Curse Magnitudes) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 36814, 50540, 50864 |
| 62887 | 行屍走肉 (Living Death) | 召喚物有 +22% 全部元素抗性〔套用數值〕 (Minions have +22% to all Elemental Resistances)<br>Minions have +3% to all Maximum Elemental Resistances〔繁中待核對〕 | 主題 法術、元素與穿透、召喚、同伴、圖騰與變形 | 4271, 41225 |
| 31745 | 封鎖 (Lockdown) | 60% increased Damage against Immobilised Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件 | 3234 |
| 56999 | 已鎖定 (Locked On) | 增加15%命中值〔套用數值〕 (15% increased Accuracy Rating)<br>擊中對稀有和傳奇增加25% 傷害〔套用數值〕 (25% increased Damage with Hits against Rare and Unique Enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 30829 |
| 12964 | 獨行戰士 (Lone Warrior) | 光環技能增加14% 幅度〔套用數值〕 (Aura Skills have 14% increased Magnitudes)<br>光環效果對友方沒有作用 (Your Aura Buffs do not affect Allies) | — | 48264 |
| 31826 | 遠距關係 (Long Distance Relationship) | 增加30%存在範圍的效果範圍〔套用數值〕 (30% increased Presence Area of Effect)<br>召喚物增加 15% 範圍效果 (Minions have 15% increased Area of Effect) | 主題 召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 24889, 55664 |
| 13542 | 鬆弛血肉 (Loose Flesh) | 承受的元素傷害20% 補償為生命〔套用數值〕 (20% of Elemental Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 27492, 27658 |
| 33240 | 恐懼領主 (Lord of Horrors) | 召喚物技能增加12% 保留效率〔套用數值〕 (12% increased Reservation Efficiency of Minion Skills) | 主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 14505, 61842 |
| 27779 | 狂颮之主 (Lord of the Squall) | Grant Elemental Archon to your Minions for 5 seconds when they Revive〔繁中待核對〕 | 主題 法術、元素與穿透、召喚、同伴、圖騰與變形 | — |
| 42959 | 低容忍 (Low Tolerance) | 對未中毒目標增加60%你施加中毒的幅度〔套用數值〕 (60% increased Magnitude of Poison you inflict on targets that are not Poisoned) | 主題 中毒、流血與其他異常 | 28903, 32896, 59644 |
| 51891 | 夢醒 (Lucidity) | 生命值所受的 8% 傷害由魔力扣除 (8% of Damage is taken from Mana before Life)<br>+15 智慧 (+15 to Intelligence) | 主題 屬性與門檻、生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 25528, 62936 |
| 59303 | 幸運兔腳 (Lucky Rabbit Foot) | 當你有一個作用中的護符，增加30%傷害〔套用數值〕 (30% increased Damage while you have an active Charm)<br>當你有一個作用中的護符，增加6%移動速度〔套用數值〕 (6% increased Movement Speed while you have an active Charm) | 主題 移動、攻速與施法速度、暴擊與傷害條件、藥劑、護符與資源層數 | 11094, 25029, 28823 |
| 14432 | 月之恩賜 (Lunar Boon) | 當你變形時，增加40%魔力回復率〔套用數值〕 (40% increased Mana Regeneration Rate while Shapeshifted) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本、召喚、同伴、圖騰與變形 | 55897 |
| 53835 | Lunaris' Despair〔繁中待核對〕 | Skills that have consumed a Frenzy Charge Gain 15% of Damage as Extra Cold Damage〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 23209, 48549 |
| 1104 | 渴求力量 (Lust for Power) | 當你獲得一顆暴擊球時，有20% 機率獲得一顆額外的暴擊球〔套用數值〕 (20% chance when you gain a Power Charge to gain an additional Power Charge) | 主題 藥劑、護符與資源層數 | 56876 |
| 27009 | 渴求獻祭 (Lust for Sacrifice) | 當你有至少兩個不同的獻祭生效時，召唤物傷害增加50%〔套用數值〕 (50% increased Minion Damage while you have at least two different active Offerings) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 30459, 43713 |
| 44952 | 經久耐用 (Made to Last) | 增加30%[Armour\|護甲值] (30% increased Armour)<br>抵禦物理傷害時，其5% 補償為生命〔套用數值〕 (5% of Physical Damage prevented Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 6153, 9163 |
| 23738 | 滲骨瘋狂 (Madness in the Bones) | 獲得8% 物理傷害的混沌傷害〔套用數值〕 (Gain 8% of Physical Damage as extra Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 34520 |
| 39568 | 巨著 (Magnum Opus) | Charms applied to you have 100% increased Effect per empty Charm slot〔繁中待核對〕 | 主題 藥劑、護符與資源層數 | — |
| 41580 | 癱瘓打擊 (Maiming Strike) | 增加25%攻擊傷害〔套用數值〕 (25% increased Attack Damage)<br>攻擊擊中時有25% 機率造成癱瘓〔套用數值〕 (Attacks have 25% chance to Maim on Hit) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 13799, 25055, 41298 |
| 61027 | 魔力祝福 (Mana Blessing) | +20 最大魔力 (+20 to maximum Mana)<br>增加 20% 魔力回復率 (20% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 517, 22691, 44074 |
| 64050 | 馬拉松跑者 (Marathon Runner) | 衝刺時增加 12% 移動速度 (12% increased Movement Speed while Sprinting) | 主題 移動、攻速與施法速度 | 43453 |
| 44756 | 印記靈敏 (Marked Agility) | 增加60%印記的魔力消耗效率〔套用數值〕 (60% increased Mana Cost Efficiency of Marks)<br>若你近期施放過印記法術，增加4%移動速度〔套用數值〕 (4% increased Movement Speed if you've used a Mark Recently) | 主題 魔力、精魂與成本、移動、攻速與施法速度、暴擊與傷害條件、詛咒、印記、捷與戰吼 | 36927, 44841, 55235 |
| 36976 | 死亡印記 (Marked for Death) | 撲殺你標上印記的敵人 (Culling Strike against Enemies you Mark) | 主題 攻擊、武器與投射物、詛咒、印記、捷與戰吼 | 28258, 55235 |
| 63830 | 病痛印記 (Marked for Sickness) | 減少10%被你施加印記的敵人命中值〔套用數值〕 (Enemies you Mark have 10% reduced Accuracy Rating)<br>增加10%被你施加印記的敵人受到的傷害〔套用數值〕 (Enemies you Mark take 10% increased Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件、詛咒、印記、捷與戰吼 | 13624, 45390, 55235 |
| 2113 | 武藝之相 (Martial Artistry) | 增加25%細杖命中值〔套用數值〕 (25% increased Accuracy Rating with Quarterstaves)<br>增加30%細杖的暴擊傷害加成〔套用數值〕 (30% increased Critical Damage Bonus with Quarterstaves)<br>+25敏捷〔套用數值〕 (+25 to Dexterity) | 主題 屬性與門檻、攻擊、武器與投射物、暴擊與傷害條件 | 326, 28638, 44516, 59694 |
| 27108 | 群體癲狂 (Mass Hysteria) | 處於你存在範圍中的友方增加6% 攻擊速度〔套用數值〕 (Allies in your Presence have 6% increased Attack Speed)<br>增加 6% 攻擊速度 (6% increased Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 24880 |
| 34340 | 巨量恢復 (Mass Rejuvenation) | 處於你的存在範圍中的友方每秒回復1%最大生命〔套用數值〕 (Allies in your Presence Regenerate 1% of your Maximum Life per second)<br>每秒回復 0.5% 生命 (Regenerate 0.5% of maximum Life per second) | 主題 生命與回復 | 27501 |
| 30341 | 箭矢大師 (Master Fletching) | 增加20%從已裝備箭袋獲得的加成〔套用數值〕 (20% increased bonuses gained from Equipped Quiver) | — | 1995, 12498, 37946 |
| 40345 | 詛咒大師 (Master of Hexes) | 減少25%詛咒持續時間〔套用數值〕 (25% reduced Curse Duration)<br>增加18% 詛咒幅度〔套用數值〕 (18% increased Curse Magnitudes) | 主題 詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 37991, 50540 |
| 55483 | Master of the Arena〔繁中待核對〕 | When you have both Champion of Sarn and Champion of Theopolis become a Master of the Arena for 20 seconds instead〔繁中待核對〕 | 解鎖資料 nodes={ [1]=23537, [2]=43370 } | 20785, 40318, 59335 |
| 27513 | 物質固化 (Material Solidification) | 獲得相當於傷害8% 的額外物理傷害〔套用數值〕 (Gain 8% of Damage as Extra Physical Damage)<br>增加15%完全破甲的效果〔套用數值〕 (15% increased effect of Fully Broken Armour) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 37026 |
| 11886 | 暈眩累積 (Mauling Stuns) | 40% increased Stun Buildup against enemies within 2 metres〔繁中待核對〕<br>增加20%對遭沉重暈眩的敵人的近戰傷害〔套用數值〕 (20% increased Melee Damage against Heavy Stunned enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 51267 |
| 25620 | 肉塊回收 (Meat Recycling) | 15% chance to not destroy Corpses when Consuming them〔繁中待核對〕 | — | 9083, 30539, 55405 |
| 1403 | Mechanical Genius〔繁中待核對〕 | 10% increased Life Regeneration rate per Hazard Triggered in the past 8 seconds, up to 30%〔繁中待核對〕<br>10% increased Mana Regeneration rate per Hazard Triggered in the past 8 seconds, up to 30%〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 1709, 37890, 62020 |
| 34940 | 冥想專注 (Meditative Focus) | 引導時增加60%暈眩門檻〔套用數值〕 (60% increased Stun Threshold while Channelling)<br>引導時所受傷害的30% 補償為生命〔套用數值〕 (30% of Damage taken Recouped as Life while Channelling) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 6874 |
| 3215 | 融合 (Melding) | 增加40% 最大能量護盾〔套用數值〕 (40% increased maximum Energy Shield)<br>減少 10% 最大魔力 (10% reduced maximum Mana) | 主題 魔力、精魂與成本、防禦、抗性與承傷 | 44359, 62436 |
| 43939 | 融化烈焰 (Melting Flames) | Enemies Ignited by you permanently take 1% increased Fire Damage for each second they have ever been Ignited by you, up to a maximum of 10%〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 48267, 56214 |
| 9652 | 癒合偏斜 (Mending Deflection) | 生命未滿時，能量護盾開始充能速度加快20%〔套用數值〕 (20% faster start of Energy Shield Recharge when not on Full Life)<br>承受來自偏斜擊中的傷害時，受到傷害的20% 補償為生命〔套用數值〕 (20% of Damage taken from Deflected Hits Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 327, 23822, 51040 |
| 16466 | 心靈迅捷 (Mental Alacrity) | 增加5%施法速度 (5% increased Cast Speed)<br>增加 15% 魔力回復率 (15% increased Mana Regeneration Rate)<br>+10 智慧 (+10 to Intelligence) | 主題 屬性與門檻、生命與回復、魔力、精魂與成本、移動、攻速與施法速度 | 15304, 40196 |
| 9226 | 堅毅心靈 (Mental Perseverance) | 生命值所受的 10% 傷害由魔力扣除 (10% of Damage is taken from Mana before Life)<br>+15 智慧 (+15 to Intelligence) | 主題 屬性與門檻、生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 47591 |
| 24120 | 強韌心理 (Mental Toughness) | 增加 18% 魔力回復率 (18% increased Mana Regeneration Rate)<br>貧魔狀態時，增加25%魔力消耗效率〔套用數值〕 (25% increased Mana Cost Efficiency while on Low Mana) | 主題 生命與回復、魔力、精魂與成本 | 10495, 34717, 52053 |
| 39857 | 導師 (Mentorship) | 召喚物減少15% 攻擊速度〔套用數值〕 (Minions have 15% reduced Attack Speed)<br>召喚物減少 15% 施放速度 (Minions have 15% reduced Cast Speed)<br>增加100%[Minion\|召喚物]的[Command\|號令]技能造成的傷害〔套用數值〕 (Minions deal 100% increased Damage with Command Skills) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 4663, 22133 |
| 15287 | Might of the Ossuary〔繁中待核對〕 | Hits ignore Physical Damage Reduction of Pinned Enemy Monsters〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 32367, 36383, 43283 |
| 10500 | Mighty Tower〔繁中待核對〕 | 3% increased Damage with Shield Skills per 2% Chance to Block Attack Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件 | 9040, 21161, 45196 |
| 45400 | 強壯樹幹 (Mighty Trunk) | Totems gain +3% to all Maximum Elemental Resistances〔繁中待核對〕<br>增加 20% 圖騰使用的技能範圍 (20% increased Area of Effect for Skills used by Totems) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 13691, 15672, 59908 |
| 45632 | 心靈抹除 (Mind Eraser) | 增加 20% 魔力回復率 (20% increased Mana Regeneration Rate)<br>增加15%魔力消耗效率〔套用數值〕 (15% increased Mana Cost Efficiency) | 主題 生命與回復、魔力、精魂與成本 | 24551, 25503 |
| 62984 | 正念覺察 (Mindful Awareness) | 增加 24% 閃避值 (24% increased Evasion Rating)<br>增加24% 最大能量護盾〔套用數值〕 (24% increased maximum Energy Shield) | Monk：正念覺察 (Mindful Awareness)／增加 24% 閃避值 (24% increased Evasion Rating)<br>增加24% 最大能量護盾〔套用數值〕 (24% increased maximum Energy Shield)<br>Shadow：正念覺察 (Mindful Awareness)／增加 24% 閃避值 (24% increased Evasion Rating)<br>增加24% 最大能量護盾〔套用數值〕 (24% increased maximum Energy Shield)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 15975, 21336 |
| 11392 | 熔火生命體 (Molten Being) | 獲得相當於傷害5% 的额外火焰傷害〔套用數值〕 (Gain 5% of Damage as Extra Fire Damage)<br>5% 的物理傷害承受為火焰傷害〔套用數值〕 (5% of Physical Damage taken as Fire Damage) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 17885, 38320, 41012 |
| 51868 | 熔岩魔甲 (Molten Carapace) | 被點燃時，增加50% 護甲值〔套用數值〕 (50% increased Armour while Ignited)<br>+2% to Maximum Fire Resistance while Ignited〔繁中待核對〕<br>被點燃時，增加50% 火焰傷害〔套用數值〕 (50% increased Fire Damage while Ignited) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 19794, 38320, 47753 |
| 36100 | 熔岩之爪 (Molten Claw) | 你變形期間，獲得8%額外火焰傷害〔套用數值〕 (Gain 8% of Damage as Extra Fire Damage while Shapeshifted) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 34782, 63085 |
| 17548 | 真相揭曉 (Moment of Truth) | 若你近期未造成暴擊，暴撃傷害加成增加40%〔套用數值〕 (40% increased Critical Damage Bonus if you haven't dealt a Critical Hit Recently) | 主題 暴擊與傷害條件 | 630, 14958, 31039 |
| 44765 | 氣勢 (Momentum) | 無視穿著護甲所帶來的減少移動速度效果 (Ignore all Movement Penalties from Armour)<br>減少5%你身上的減益效果緩速程度〔套用數值〕 (5% reduced Slowing Potency of Debuffs on You) | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 26663, 58563 |
| 64770 | 風暴先知．摩根娜 (Morgana, the Storm Seer) | +8% of Armour also applies to Elemental Damage〔繁中待核對〕<br>提前 10% 開始充能能量護盾 (10% faster start of Energy Shield Recharge)<br>你無法被觸電 (You cannot be Electrocuted)<br>減少 50% 你身上的感電效果 (50% reduced effect of Shock on you) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 344, 23039, 62948 |
| 49370 | 晨星 (Morning Star) | 增加30% 鏈錘傷害〔套用數值〕 (30% increased Damage with Flails) | 主題 暴擊與傷害條件 | 6502, 43443 |
| 47560 | 多重箭矢 (Multi Shot) | +24% Surpassing chance to fire an additional Projectile〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 60323 |
| 8810 | 一心多用 (Multitasking) | 增加 15% 技能效果持續時間 (15% increased Skill Effect Duration)<br>增加12% 冷卻恢復速度〔套用數值〕 (12% increased Cooldown Recovery Rate) | 主題 生命與回復、冷卻、範圍、持續時間與觸發 | 33751 |
| 50239 | 啞風敏捷 (Mutewind Agility) | 增加 3% 移動速度 (3% increased Movement Speed)<br>+8% 冰冷抗性 (+8% to Cold Resistance)<br>+30% of Armour also applies to Cold Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件 | 20779, 37434 |
| 35046 | 神幻雪崩 (Mystic Avalanche) | 可爆發法術的最終迴響同時會沿著隨機軸向朝目標區域的兩面爆發 (Final Echo of Cascadable Spells also Cascades to either side of the targeted Area along a random axis) | 主題 冷卻、範圍、持續時間與觸發 | — |
| 63064 | 秘術姿態 (Mystic Stance) | 能量護盾開始充能速度加快12%〔套用數值〕 (12% faster start of Energy Shield Recharge)<br>滿血狀態時增加30% 暈眩門檻〔套用數值〕 (30% increased Stun Threshold while on Full Life) | Monk：秘術姿態 (Mystic Stance)／能量護盾開始充能速度加快12%〔套用數值〕 (12% faster start of Energy Shield Recharge)<br>滿血狀態時增加30% 暈眩門檻〔套用數值〕 (30% increased Stun Threshold while on Full Life)<br>Shadow：From the Shadows〔繁中待核對〕／30% increased Damage with Ambushing Skills〔繁中待核對〕<br>30% increased Evasion Rating if Stealth has broken Recently〔繁中待核對〕<br>6% increased Movement Speed while in Stealth〔繁中待核對〕<br>旗標 isSwitchable<br>主題 生命與回復、防禦、抗性與承傷、移動、攻速與施法速度、暴擊與傷害條件、中毒、流血與其他異常、陷阱、擲彈、潛行與伏擊 | 30634, 54413, 65437 |
| 52764 | 神秘盛怒 (Mystical Rage) | 每1盛怒同時增加2%法術傷害〔套用數值〕 (Every Rage also grants 2% increased Spell Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 17820, 34871, 47606, 56219 |
| 934 | 自然免疫 (Natural Immunity) | +2 to Stun Threshold per Strength〔繁中待核對〕<br>+2 to Ailment Threshold per Dexterity〔繁中待核對〕 | 主題 屬性與門檻、防禦、抗性與承傷、中毒、流血與其他異常 | 9825, 12526 |
| 53265 | 自然之噬 (Nature's Bite) | 增加 20% 元素傷害 (20% increased Elemental Damage)<br>造成巽常狀熊的機率增加15%〔套用數值〕 (15% increased chance to inflict Ailments) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 45382 |
| 35581 | 近在咫尺 (Near at Hand) | 減少 16% 技能效果持續時間 (16% reduced Skill Effect Duration)<br>減少10%你身上的減益效果緩速程度〔套用數值〕 (10% reduced Slowing Potency of Debuffs on You) | 主題 冷卻、範圍、持續時間與觸發 | 26895, 37956 |
| 4709 | 近距離射手 (Near Sighted) | Projectiles have 50% increased Critical Damage Bonus against Enemies within 2m〔繁中待核對〕<br>增加30%遠距離的命中值懲罰〔套用數值〕 (30% increased penalty to Accuracy Rating at range) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 15301, 42533 |
| 14799 | Necrolyte〔繁中待核對〕 | Enemies you Kill inflict 20% of their Decay on another enemy within 3 metres〔繁中待核對〕 | — | 33104, 59393 |
| 10499 | 靈能保護 (Necromantic Ward) | 增加 20% 生命回復率 (20% increased Life Regeneration rate)<br>減少在你身上的詛咒效果30%〔套用數值〕 (30% reduced effect of Curses on you)<br>增加 30%對不死敵人的傷害 (30% increased damage against Undead enemies) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件、詛咒、印記、捷與戰吼 | 38430, 42583, 51788 |
| 55982 | Necrosectomy〔繁中待核對〕 | 15% increased Impale Magnitude per Necrotic Poison on target, up to a maximum of 45%〔繁中待核對〕 | 主題 攻擊、武器與投射物、中毒、流血與其他異常 | 3418, 11785, 64667 |
| 11376 | 亡者之觸 (Necrotic Touch) | Enemies your Undead Minions Critically Hit have 75% reduced Life Regeneration Rate for 4 seconds〔繁中待核對〕 | 主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 35492, 50720 |
| 59541 | 亡者之軀 (Necrotised Flesh) | 召喚物增加40% 最大生命〔套用數值〕 (Minions have 40% increased maximum Life)<br>召喚物減少 10% 生命恢復率 (Minions have 10% reduced Life Recovery rate) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 14548, 28573, 56926 |
| 24438 | Ngamahu's Scorching〔繁中待核對〕 | 圖騰有20% 額外物理傷害減免〔套用數值〕 (Totems have 20% additional Physical Damage Reduction)<br>50% reduced duration of Ignites inflicted on you while you have a Totem〔繁中待核對〕<br>Gain 10% of Damage as Extra Fire Damage while you have a Totem〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 34487, 51206, 60568 |
| 56466 | 夜之噬 (Night's Bite) | 法術獲得相當於傷害12% 的額外混沌傷害〔套用數值〕 (Spells Gain 12% of Damage as extra Chaos Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 17729 |
| 40292 | 敏捷之力 (Nimble Strength) | 增加 10% 攻擊傷害 (10% increased Attack Damage)<br>獲得相當於你的力量的命中值 (Gain Accuracy Rating equal to your Strength) | 主題 屬性與門檻、攻擊、武器與投射物、暴擊與傷害條件 | 43149, 43507 |
| 36630 | Non Lethal〔繁中待核對〕 | 攻擊擊中流血的敵人時，有10% 的機率造成癱瘓〔套用數值〕 (10% chance for Attacks to Maim on Hit against Bleeding Enemies)<br>增加 20% 流血持續時間 (20% increased Bleeding Duration) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 28268, 49473, 60829 |
| 37266 | 滋養的盟友 (Nourishing Ally) | 增加20%盟友的最大生命〔套用數值〕 (Companions have 20% increased maximum Life)<br>當你的盟友在你的存在範圍內時，增加20%生命恢復率〔套用數值〕 (20% increased Life Recovery Rate while your Companion is in your Presence) | 主題 生命與回復、召喚、同伴、圖騰與變形 | 29930, 49820 |
| 60992 | 滋養的守衛者 (Nurturing Guardian) | 你的藥劑給予的生命恢復也會套用於你的盟友 (Life Recovery from your Flasks also applies to your Companions) | 主題 生命與回復、召喚、同伴、圖騰與變形、藥劑、護符與資源層數 | 16568, 24889 |
| 52115 | 滋養自然 (Nurturing Nature) | 滿血時，增加 40% 魔力回復率 (40% increased Mana Regeneration Rate while on Full Life) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本 | 34769, 51454 |
| 20677 | Oath of the Brotherhood〔繁中待核對〕 | Collect all Remnants in your Presence when Stealth breaks〔繁中待核對〕<br>增加20%你產生的痕跡效果〔套用數值〕 (Remnants you create have 20% increased effect) | 主題 藥劑、護符與資源層數、陷阱、擲彈、潛行與伏擊 | 535, 2350, 4346, 9782, 25226 |
| 42036 | 側身擊中 (Off-Balancing Retort) | 增加30%受招架減益效果持續時間〔套用數值〕 (30% increased Parried Debuff Duration) | 主題 冷卻、範圍、持續時間與觸發 | 12116, 50146, 55329 |
| 35918 | 無私奉獻 (One For All) | 增加40%存在範圍的效果範圍〔套用數值〕 (40% increased Presence Area of Effect)<br>減少 8% 範圍效果 (8% reduced Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 9018, 52038 |
| 44753 | 和火合一 (One With Flame) | 減少50%你身上的點燃效果〔套用數值〕 (50% reduced Magnitude of Ignite on you) | 主題 中毒、流血與其他異常 | 11433, 63608 |
| 34316 | 和河同行 (One with the River) | 增加30%目眩幅度〔套用數值〕 (30% increased Magnitude of Daze)<br>30% increased Armour, Evasion and Energy Shield while wielding a Quarterstaff〔繁中待核對〕<br>增加30%細杖的冰凍累積〔套用數值〕 (30% increased Freeze Buildup with Quarterstaves)<br>增加30%細杖的暈眩累積〔套用數值〕 (30% increased Stun Buildup with Quarterstaves) | 主題 防禦、抗性與承傷、攻擊、武器與投射物、中毒、流血與其他異常 | 2361, 4853, 61632 |
| 9444 | 和風同行 (One with the Storm) | 消耗暴擊球的細杖技能視為額外消耗 1 顆暴擊球 (Quarterstaff Skills that consume Power Charges count as consuming an additional Power Charge) | 主題 攻擊、武器與投射物、藥劑、護符與資源層數 | 28638, 51396 |
| 59636 | 敞開心胸 (Open Mind) | 增加 25% 魔力回復率 (25% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 3242, 13769, 48007 |
| 58183 | Ossification〔繁中待核對〕 | Gain 15% of Damage as Extra Physical Damage against Pinned Enemies〔繁中待核對〕<br>增加 25% 物理傷害 (25% increased Physical Damage) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 21245, 32278, 60241 |
| 52199 | 過度曝曬 (Overexposure) | 增加40% 曝曬效果〔套用數值〕 (40% increased Exposure Effect) | 主題 法術、元素與穿透 | 25101, 44498 |
| 65204 | 力量滿溢 (Overflowing Power) | +1 最大暴擊球數量 (+1 to Maximum Power Charges) | 主題 藥劑、護符與資源層數 | 10162, 30615 |
| 42390 | 過熱一擊 (Overheating Blow) | 對於受沉重暈眩的敵人，獲得相當於物理傷害25% 的額外火焰傷害〔套用數值〕 (Gain 25% of Physical Damage as Extra Fire Damage against Heavy Stunned Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 11433, 13893, 63608 |
| 47635 | 過載 (Overload) | 貧魔狀態時，傷害會穿透10% 的閃電抗性〔套用數值〕 (Damage Penetrates 10% Lightning Resistance if on Low Mana)<br>傷害穿透15% 閃電抗性〔套用數值〕 (Damage Penetrates 15% Lightning Resistance) | 主題 魔力、精魂與成本、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 53207 |
| 25513 | 鎮壓 (Overwhelm) | 15% increased Stun Buildup〔繁中待核對〕<br>持雙手武器時增加25% 傷害〔套用數值〕 (25% increased Damage with Two Handed Weapons) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 9164, 46343 |
| 57388 | 鎮壓打擊 (Overwhelming Strike) | 增加25%攻擊傷害的暴擊傷害加成〔套用數值〕 (25% increased Critical Damage Bonus for Attack Damage)<br>暴擊有30% 更多暈眩累積〔套用數值〕 (30% more Stun Buildup with Critical Hits) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 9698, 21070, 53386 |
| 10295 | 過度狂熱 (Overzealous) | 增加16%施法速度 (16% increased Cast Speed)<br>增加 15% 技能魔力消耗 (15% increased Mana Cost of Skills) | 主題 魔力、精魂與成本、移動、攻速與施法速度 | 27733, 28774, 52106 |
| 21784 | 鼓勵裝套 (Pack Encouragement) | 5% increased Attack Damage for each Minion in your Presence, up to a maximum of 80%〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 34443, 50118, 53893 |
| 20686 | 模範 (Paragon) | +5% to Quality of all Skills〔繁中待核對〕<br>+5 to all Attributes〔繁中待核對〕 | 主題 屬性與門檻 | — |
| 24766 | 偏執 (Paranoia) | 增加50% 被包圍的效果範圍〔套用數值〕 (50% increased Surrounded Area of Effect) | 主題 冷卻、範圍、持續時間與觸發 | 11257, 31566, 51974 |
| 56016 | 子彈貫穿 (Passthrough Rounds) | 投射物會穿透完全破甲的敵人 (Projectiles Pierce enemies with Fully Broken Armour)<br>增加 20% 物理傷害 (20% increased Physical Damage) | 主題 防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件 | 30040, 35594, 65149 |
| 51850 | 叛徒之路 (Path of the Renegade) | +8% 混沌抗性 (+8% to Chaos Resistance)<br>+20% of Armour also applies to Chaos Damage〔繁中待核對〕 | 解鎖資料 nodes={ [1]=50239, [2]=9535, [3]=61309 }<br>主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 9535, 37434 |
| 62230 | 堅忍屏障 (Patient Barrier) | ^x88FFFF能量護盾^7提高 50% (50% increased maximum Energy Shield)<br>能量護盾開始充能速度減慢20%〔套用數值〕 (20% slower start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 19355, 37974 |
| 65256 | Pefected Priming〔繁中待核對〕 | Hazards gain 25% Critical Damage Bonus per second while armed, up to 100%〔繁中待核對〕 | 主題 暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 2128, 34845, 40626 |
| 56366 | Perandus Heirloom〔繁中待核對〕 | +0.4 metres to Melee Strike Range with Daggers〔繁中待核對〕<br>持匕首時，增加20% 投射物速度〔套用數值〕 (20% increased Projectile Speed while wielding a Dagger) | 主題 攻擊、武器與投射物 | 632, 35156, 35755, 52215 |
| 60404 | 絕佳機會 (Perfect Opportunity) | 30% increased Stun Buildup〔繁中待核對〕<br>對遭沉重暈眩敵人的擊中傷害會觸發幸運 (Damage with Hits is Lucky against Heavy Stunned Enemies) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 20691, 25011 |
| 49661 | 精準匕首 (Perfectly Placed Knife) | 增加對流血中敵人30% 攻擊傷害〔套用數值〕 (30% increased Attack Damage against Bleeding Enemies)<br>增加30%你以暴擊施加之流血的幅度〔套用數值〕 (30% increased Magnitude of Bleeding you inflict with Critical Hits) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 33391 |
| 17330 | 穿孔 (Perforation) | 對碎裂地面上的敵人造成流血時，有20% 機率使其加劇〔套用數值〕 (20% chance for Bleeding to be Aggravated when Inflicted against Enemies on Jagged Ground)<br>增加40%碎裂地面持續時間〔套用數值〕 (40% increased Jagged Ground Duration) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 11596, 33137, 61927 |
| 2863 | 永恆冰凍 (Perpetual Freeze) | 增加 20% 冰凍累積 (20% increased Freeze Buildup)<br>增加15%敵人身上的冰緩和冰凍持續時間〔套用數值〕 (15% increased Chill and Freeze Duration on Enemies)<br>增加15%你所施加之[Chill\|冰緩]的[BuffMagnitude\|幅度] (15% increased Magnitude of Chill you inflict) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 33601, 35708 |
| 15435 | Perpetual Motion〔繁中待核對〕 | 引導施放時，有50%機率避免被暈眩〔套用數值〕 (50% chance to Avoid being Stunned while Channelling)<br>25% increased Mana Cost Efficiency of Channelling Skills〔繁中待核對〕 | 主題 魔力、精魂與成本、中毒、流血與其他異常 | 23643, 57619 |
| 34308 | 個人風格 (Personal Touch) | 增加 20% 攻擊傷害 (20% increased Attack Damage)<br>增加12%禁錮累積〔套用數值〕 (12% increased Immobilisation Buildup) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 10245, 37414, 43014 |
| 7651 | 一箭穿心 (Pierce the Heart) | 箭矢會穿透額外 1 名目標 (Arrows Pierce an additional Target) | — | 21788 |
| 17260 | 穿刺之爪 (Piercing Claw) | 你變形期間，傷害穿透15%敵人的 元素抗性〔套用數值〕 (Damage Penetrates 15% of Enemy Elemental Resistances while Shapeshifted) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 9037, 41180, 65189 |
| 9421 | Piercing Ice〔繁中待核對〕 | 傷害穿透15% 冰冷抗性〔套用數值〕 (Damage Penetrates 15% Cold Resistance)<br>+10 智慧 (+10 to Intelligence) | 主題 屬性與門檻、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 54557, 60170 |
| 4534 | 穿射箭矢 (Piercing Shot) | 有50% 機率穿透一個敵人〔套用數值〕 (50% chance to Pierce an Enemy) | — | 31918 |
| 51129 | 堆砌 (Pile On) | 增加30%完全破甲的效果〔套用數值〕 (30% increased effect of Fully Broken Armour) | 主題 防禦、抗性與承傷 | 15892, 26437, 48717 |
| 60083 | 釘帶跑 (Pin and Run) | 增加30%釘身累積〔套用數值〕 (30% increased Pin Buildup)<br>若你近期對一個敵人造成釘身，增加5%移動速度〔套用數值〕 (5% increased Movement Speed if you've Pinned an Enemy Recently) | 主題 移動、攻速與施法速度、暴擊與傷害條件、中毒、流血與其他異常 | 44239, 55270 |
| 4447 | 鎖定動機 (Pin their Motivation) | 增加20%釘身持續時間〔套用數值〕 (20% increased Pin Duration)<br>Enemies Pinned by you cannot deal Critical Hits〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 3234, 18470 |
| 8531 | Planned Departure〔繁中待核對〕 | 敵人若近期進入你的存在範圍，增加35%對其暴擊傷害加成〔套用數值〕 (35% increased Critical Damage Bonus against Enemies that have exited your Presence Recently) | 主題 暴擊與傷害條件 | 59256, 62661 |
| 38111 | 柔韌血肉 (Pliable Flesh) | 承受的8% 傷害補償為生命〔套用數值〕 (8% of Damage taken Recouped as Life)<br>增加25%補償效果速度〔套用數值〕 (25% increased speed of Recoup Effects) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 10242, 32241 |
| 58426 | 口袋藏沙 (Pocket Sand) | 增加50% 致盲效果〔套用數值〕 (50% increased Blind Effect) | — | 60, 34401 |
| 27950 | 拋光之鋼 (Polished Iron) | 增加25%[Armour\|護甲值] (25% increased Armour)<br>獲得相當於已裝備護甲物品的物品護甲值30% 的額外暈眩門檻〔套用數值〕 (Gain additional Stun Threshold equal to 30% of Item Armour on Equipped Armour Items) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 26324, 52462 |
| 57047 | 博學的 (Polymathy) | 增加7% 能力值〔套用數值〕 (7% increased Attributes) | 主題 屬性與門檻 | 4492, 44176, 45278 |
| 19125 | 強力咒語 (Potent Incantation) | 增加30% 法術傷害〔套用數值〕 (30% increased Spell Damage)<br>減少5%施法速度 (5% reduced Cast Speed) | 主題 移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件 | 55104 |
| 28195 | Potent Port〔繁中待核對〕 | 增加40%藥劑的魔力恢復〔套用數值〕 (40% increased Mana Recovery from Flasks)<br>30% increased Spell Damage if you've used a Mana Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 48859, 57397, 61716 |
| 15083 | 能量傳導 (Power Conduction) | 感電持續時間增加 25% (25% increased Shock Duration)<br>你所施加之感電的幅度增加 25% (25% increased Magnitude of Shock you inflict) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 22271 |
| 12683 | 風暴之力 (Power of the Storm) | 若你近期曾經觸發一個技能，增加50%傷害〔套用數值〕 (50% increased Damage if you've Triggered a Skill Recently) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 4873, 33618, 61974 |
| 6178 | 強擊矢 (Power Shots) | 減少15% 十字弓攻擊速度〔套用數值〕 (15% reduced Attack Speed with Crossbows)<br>增加50% 十字弓暴擊傷害加成〔套用數值〕 (50% increased Critical Damage Bonus with Crossbows) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 33415, 61432 |
| 3281 | 強力施法 (Powerful Casting) | 2% increased Spell Damage per 10 Strength〔繁中待核對〕 | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 屬性與門檻、法術、元素與穿透、暴擊與傷害條件 | 35720 |
| 36302 | 熟練符印 (Practiced Signs) | 增加8%施法速度 (8% increased Cast Speed) | 主題 移動、攻速與施法速度 | 22290, 29502, 47307, 48007 |
| 42714 | Practised Hunter〔繁中待核對〕 | 若你近期擊殺了一名流血的敵人，增加30%傷害〔套用數值〕 (30% increased Damage if you've killed a Bleeding Enemy Recently) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 29065, 55724, 58644 |
| 13895 | 精準攻擊 (Precise Point) | 增加25%長矛傷害〔套用數值〕 (25% increased Damage with Spears)<br>長矛增加25% 命中值〔套用數值〕 (25% increased Accuracy Rating with Spears) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 19767, 36071, 46882 |
| 19337 | 精準齊射 (Precision Salvo) | 增加 8% 投射物速度 (8% increased Projectile Speed)<br>增加 6% 攻擊速度 (6% increased Attack Speed)<br>增加12%命中值〔套用數值〕 (12% increased Accuracy Rating) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 62166 |
| 21380 | 先發制人 (Preemptive Strike) | Opening Blows have 45% increased Critical Damage Bonus〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 31284, 41529 |
| 37872 | 氣場四散 (Presence Present) | Allies in your Presence have +100 to Accuracy Rating〔繁中待核對〕<br>當你的存在範圍中有一名友方時，增加35%攻擊傷害〔套用數值〕 (35% increased Attack Damage while you have an Ally in your Presence) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 21871, 26194, 28863 |
| 32951 | 保存實力 (Preservation) | 增加 25% 技能效果持續時間 (25% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 39280, 41522 |
| 45013 | Press the Advantage〔繁中待核對〕 | 若你近期以雙手近戰武器暈眩敵人，增加20% 效果範圍〔套用數值〕 (20% increased Area of Effect if you've Stunned an Enemy with a Two Handed Melee Weapon Recently) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 36596, 42961, 58884 |
| 9908 | 自由代價 (Price of Freedom) | 增加15%攻擊消耗效率〔套用數值〕 (15% increased Cost Efficiency of Attacks)<br>18% 技能魔力消耗轉換為生命消耗〔套用數值〕 (18% of Skill Mana Costs Converted to Life Costs) | 主題 生命與回復、魔力、精魂與成本、攻擊、武器與投射物 | 15484, 20303, 63470 |
| 32071 | 原始成長 (Primal Growth) | 若你近期有擊殺，增加 15% 範圍效果 (15% increased Area of Effect if you've Killed Recently)<br>攻擊增加8% 效果範圍〔套用數值〕 (8% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 9352, 15427, 49111 |
| 31364 | 原始守護 (Primal Protection) | 增加40% 護符效果持續時間〔套用數值〕 (40% increased Charm Effect Duration)<br>增加40% 護符充能獲取〔套用數值〕 (40% increased Charm Charges gained) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 50420 |
| 28892 | 原始怒火 (Primal Rage) | +12 to maximum Rage while Shapeshifted〔繁中待核對〕 | 主題 召喚、同伴、圖騰與變形、藥劑、護符與資源層數 | 27860, 37290, 65042 |
| 50884 | 原始震擊 (Primal Sundering) | 傷害穿透12% 元素抗性〔套用數值〕 (Damage Penetrates 12% Elemental Resistances)<br>攻擊增加8% 效果範圍〔套用數值〕 (8% increased Area of Effect for Attacks) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 35878, 53696 |
| 26356 | 準備引爆 (Primed to Explode) | 引爆器技能增加40% 效果範圍〔套用數值〕 (Detonator skills have 40% increased Area of Effect)<br>引爆器技能減少80% 傷害〔套用數值〕 (Detonator skills have 80% reduced damage) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 8556, 15590, 57863 |
| 64046 | 主要灌注 (Principal Infusion) | 增加30%元素灌注持續時間〔套用數值〕 (30% increased Elemental Infusion duration)<br>痕跡可從30% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 30% further away) | Witch：亂世 (Entropy)／增加 20% 混沌傷害 (20% increased Chaos Damage)<br>增加18% 技能效果持續時間〔套用數值〕 (18% increased Skill Effect Duration)<br>旗標 isSwitchable<br>主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 5726, 45522, 55909 |
| 62034 | 稜鏡守護 (Prism Guard) | +30% of Armour also applies to Elemental Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 4442, 33939, 55931 |
| 26228 | 狩獵的戰利品 (Prize of the Hunt) | 若你會獲得狂怒球，有10% 的機率改為獲得最大數量的狂怒球〔套用數值〕 (10% chance that if you would gain Frenzy Charges, you instead gain up to your maximum number of Frenzy Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 藥劑、護符與資源層數 | 4681 |
| 54814 | 草根指揮官 (Profane Commander) | 增加30%存在範圍的效果範圍〔套用數值〕 (30% increased Presence Area of Effect)<br>增加4%精魂〔套用數值〕 (4% increased Spirit) | 主題 魔力、精魂與成本、冷卻、範圍、持續時間與觸發 | 16114, 59498 |
| 58397 | 熟能生巧 (Proficiency) | +25敏捷〔套用數值〕 (+25 to Dexterity) | 主題 屬性與門檻 | 2334, 19338, 24070, 31647 |
| 19236 | 投射物屏障 (Projectile Bulwark) | 增加30%[Armour\|護甲值] (30% increased Armour)<br>對投射物的攻擊，以 120% 護甲防禦 (Defend with 120% of Armour against Projectile Attacks) | 主題 防禦、抗性與承傷、攻擊、武器與投射物 | 60274 |
| 45874 | 雜草叢生 (Proliferating Weeds) | Fissure Skills have +1 to Limit〔繁中待核對〕 | — | 18270, 53533 |
| 19442 | 持久攻擊 (Prolonged Assault) | 攻擊傷害增加 16% (16% increased Attack Damage)<br>增加 16% 技能效果持續時間 (16% increased Skill Effect Duration)<br>你身上的增益效果減緩10% 失效〔套用數值〕 (Buffs on you expire 10% slower) | 主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 8606, 25170 |
| 49550 | 經久之怒 (Prolonged Fury) | 失去固有的盛怒比平常慢25%〔套用數值〕 (Inherent loss of Rage is 25% slower) | 主題 藥劑、護符與資源層數 | 4624 |
| 14559 | Prospero's Due〔繁中待核對〕 | When you create a Shade consume all your Power Charges to create an additional Shade per Power Charge consumed〔繁中待核對〕<br>20% chance to gain a Power Charge when your Shades die〔繁中待核對〕 | 主題 藥劑、護符與資源層數、陷阱、擲彈、潛行與伏擊 | — |
| 27417 | Prospero's Pact〔繁中待核對〕 | Traps Triggered by breaking Stealth grant bonuses to the skills they Trigger based on order Triggered:〔繁中待核對〕<br>First Trap: 11% chance for Damage with Hits to be Lucky〔繁中待核對〕<br>Second Trap: 33% chance for Damage with Hits to be Lucky〔繁中待核對〕<br>Third Trap: 66% chance for Damage with Hits to be Lucky〔繁中待核對〕 | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 8644, 37616, 64295 |
| 54998 | 延伸效用 (Protraction) | 增加 20% 技能效果持續時間 (20% increased Skill Effect Duration)<br>增加15%敵人身上的傷害型異常狀態持續時間〔套用數值〕 (15% increased Duration of Damaging Ailments on Enemies) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 29993, 44461 |
| 38614 | 幽能碎片 (Psychic Fragmentation) | 12% chance for Spell Skills to fire 2 additional Projectiles〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 27662, 44201, 55241 |
| 13482 | 肺部破壞 (Punctured Lung) | 你造成完全破甲的敵人無法回復生命 (Enemies you Fully Armour Break cannot Regenerate Life)<br>完全破甲的敵人會被癱瘓 (Enemies you Fully Armour Break are Maimed) | 主題 生命與回復、防禦、抗性與承傷、中毒、流血與其他異常 | 15892, 30136 |
| 55149 | 全然混沌 (Pure Chaos) | 獲得相當於傷害11% 的額外混沌傷害〔套用數值〕 (Gain 11% of Damage as Extra Chaos Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 10058, 32438 |
| 2254 | 純淨能量 (Pure Energy) | 增加30% 最大能量護盾〔套用數值〕 (30% increased maximum Energy Shield)<br>+10 智慧 (+10 to Intelligence) | 主題 屬性與門檻、防禦、抗性與承傷 | 4748, 6338, 13769, 14666, 15408, 43736, 47307, 60685 |
| 28975 | 純粹電能 (Pure Power) | 10% 更多最大閃電傷害〔套用數值〕 (10% more Maximum Lightning Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 26905 |
| 14265 | 火占師 (Pyromancer) | 增加 20% 火焰傷害 (20% increased Fire Damage)<br>被點燃時增加10%施法速度〔套用數值〕 (10% increased Cast Speed while Ignited)<br>減少5%移動使用火焰技能時的移動速度懲罰〔套用數值〕 (5% reduced Movement Speed Penalty from using Fire Skills while moving) | 主題 移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 43471, 54868 |
| 33542 | 迅捷手指 (Quick Fingers) | Bow Attacks have +24% Surpassing chance to fire an additional Projectile〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透 | 32319, 48836 |
| 48240 | 快速回復 (Quick Recovery) | 暈眩恢復增加40%〔套用數值〕 (40% increased Stun Recovery)<br>Regenerate 5% of maximum Life over 1 second when Stunned〔繁中待核對〕 | 主題 生命與回復、中毒、流血與其他異常 | 10571, 48505, 59213 |
| 42354 | Quick Sand〔繁中待核對〕 | 15% increased Sand Disk Travel Distance〔繁中待核對〕<br>增加 20% 物理傷害 (20% increased Physical Damage) | 主題 移動、攻速與施法速度、暴擊與傷害條件 | 3660, 59501 |
| 13233 | 徑向力 (Radial Force) | 增加 10% 範圍效果 (10% increased Area of Effect)<br>增加12%禁錮累積〔套用數值〕 (12% increased Immobilisation Buildup) | 主題 冷卻、範圍、持續時間與觸發 | 17517, 19873 |
| 55450 | 集會結成 (Rallying Form) | 你變形期間，你存在中的盟友擁有猛攻。 (Companions in your Presence have Onslaught while you are Shapeshifted) | 主題 召喚、同伴、圖騰與變形 | 34443, 38615, 50118, 57089 |
| 43791 | 激勵圖樣 (Rallying Icon) | 當旗幟消失時，恢復15% 該旗幟所需的榮耀〔套用數值〕 (When a Banner expires, recover 15% of the Glory required for that Banner) | 主題 藥劑、護符與資源層數 | 5098, 53320 |
| 62609 | Ramako's Solstice〔繁中待核對〕 | 8% increased Attack Speed while you have a Totem〔繁中待核對〕<br>Your Totems grant Onslaught to allies in their Presence if they have been Summoned for 4 seconds〔繁中待核對〕 | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 11014, 16051, 24259 |
| 17973 | 快速充能 (Rapid Recharge) | 增加12% 能量護盾充能率〔套用數值〕 (12% increased Energy Shield Recharge Rate)<br>能量護盾開始充能速度加快12%〔套用數值〕 (12% faster start of Energy Shield Recharge) | Witch：行屍走肉 (Living Death)／召喚物增加 15% 最大生命 (Minions have 15% increased maximum Life)<br>召喚物的復甦速度加快 15% (Minions Revive 15% faster)<br>旗標 isSwitchable<br>主題 生命與回復、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 4748, 22691, 44074 |
| 64119 | 疾速裝填 (Rapid Reload) | 增加40% 十字弓裝填速度〔套用數值〕 (40% increased Crossbow Reload speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 12311, 36495 |
| 7604 | 迅捷打擊 (Rapid Strike) | +30 命中值 (+30 to Accuracy Rating)<br>增加8% 近戰攻擊速度〔套用數值〕 (8% increased Melee Attack Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 13987, 19074, 35985 |
| 6229 | Rapier〔繁中待核對〕 | 增加30%單手近戰武器的暴擊傷害加成〔套用數值〕 (30% increased Critical Damage Bonus with One Handed Melee Weapons)<br>+0.2 metres to Melee Strike Range with One Handed Weapons〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 27435 |
| 62185 | 驚慌失措 (Rattled) | +20 最大魔力 (+20 to maximum Mana)<br>感電持續時間增加50%〔套用數值〕 (50% increased Shock Duration) | 主題 魔力、精魂與成本、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 14724 |
| 32148 | 響動巨球 (Rattling Ball) | 增加25% 鏈錘傷害〔套用數值〕 (25% increased Damage with Flails) | 主題 暴擊與傷害條件 | 43443 |
| 3567 | 原始魔力 (Raw Mana) | 增加 8% 最大魔力 (8% increased maximum Mana)<br>增加 10% 技能魔力消耗 (10% increased Mana Cost of Skills) | 主題 魔力、精魂與成本 | 10159, 25026, 53188 |
| 51184 | 原始力量 (Raw Power) | 增加 20% 法術傷害 (20% increased Spell Damage)<br>+10 智慧 (+10 to Intelligence) | Witch：原始毀滅 (Raw Destruction)／增加 16% 法術傷害 (16% increased Spell Damage)<br>增加 16% 召喚物所造成的傷害 (Minions deal 16% increased Damage)<br>+10 智慧 (+10 to Intelligence)<br>旗標 isSwitchable<br>主題 屬性與門檻、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 1922, 3242, 6686, 22314, 29502, 41965, 47555 |
| 17372 | 延伸打擊 (Reaching Strike) | 增加25% 近戰傷害〔套用數值〕 (25% increased Melee Damage)<br>+0.2 米近戰打擊距離 (+0.2 metres to Melee Strike Range) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 19074, 31273, 35985 |
| 8827 | Readied Recovery〔繁中待核對〕 | 偷取生命時，增加20% 傷害〔套用數值〕 (20% increased Damage while Leeching Life)<br>Skills used while Readied have 30% increased amount Leeched〔繁中待核對〕 | 主題 生命與回復、暴擊與傷害條件 | 2888, 16691, 22247, 28862 |
| 52308 | Ready to Strike〔繁中待核對〕 | 25% reduced Movement Speed Penalty while Readied〔繁中待核對〕 | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 38737 |
| 10602 | 掠奪 (Reaving) | 持單手武器時增加 8% 攻擊速度 (8% increased Attack Speed with One Handed Weapons)<br>+15 敏捷 (+15 to Dexterity) | 主題 屬性與門檻、移動、攻速與施法速度、攻擊、武器與投射物 | 8629, 24871 |
| 61309 | 紅刃紀律 (Redblade Discipline) | +8% 火焰抗性 (+8% to Fire Resistance)<br>增加 20% 暈眩門檻 (20% increased Stun Threshold)<br>+30% of Armour also applies to Fire Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 37434, 42169 |
| 45244 | 補滿 (Refills) | 生命藥劑每秒獲得0.33充能〔套用數值〕 (Life Flasks gain 0.33 charges per Second) | 主題 生命與回復、藥劑、護符與資源層數 | 3775, 23343, 41016 |
| 26447 | 重新專注 (Refocus) | 增加 20% 魔力回復率 (20% increased Mana Regeneration Rate)<br>站立時，增加20% 魔力回復率〔套用數值〕 (20% increased Mana Regeneration Rate while stationary) | 主題 生命與回復、魔力、精魂與成本 | 12918, 49633 |
| 20388 | 再生血肉 (Regenerative Flesh) | 承受的8% 傷害補償為生命〔套用數值〕 (8% of Damage taken Recouped as Life)<br>召唤物將承受傷害的15% 補償為生命〔套用數值〕 (Minions Recoup 15% of Damage taken as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 2606 |
| 56388 | 強化士氣 (Reinforced Rallying) | 旗幟技能增加15% 光環幅度〔套用數值〕 (Banner Skills have 15% increased Aura Magnitudes)<br>Remove all Damaging Ailments on you when you place a Banner〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 21096, 57616 |
| 35809 | 重新振作 (Reinvigoration) | 增加5%技能速度〔套用數值〕 (5% increased Skill Speed)<br>增加 20% 藥劑效果持續時間 (20% increased Flask Effect Duration)<br>Regenerate 1% of maximum Life per Second if you've used a Life Flask in the past 10 seconds〔繁中待核對〕 | 主題 生命與回復、移動、攻速與施法速度、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 18218, 32813 |
| 7721 | 冷酷無情 (Relentless) | 增加15%[Armour\|護甲值] (15% increased Armour)<br>每秒回復 0.5% 生命 (Regenerate 0.5% of maximum Life per second)<br>+10 力量 (+10 to Strength) | Warrior：冷酷無情 (Relentless)／增加15%[Armour\|護甲值] (15% increased Armour)<br>每秒回復 0.5% 生命 (Regenerate 0.5% of maximum Life per second)<br>+10 力量 (+10 to Strength)<br>旗標 isSwitchable<br>主題 屬性與門檻、生命與回復、防禦、抗性與承傷 | 18629, 18742, 27726, 54232, 61534, 63393, 64683 |
| 55180 | 無情殞落者 (Relentless Fallen) | 增加 3% 移動速度 (3% increased Movement Speed)<br>召喚生物的移動速度增加 20% (Minions have 20% increased Movement Speed)<br>召喚物增加8% 攻擊和施放速度〔套用數值〕 (Minions have 8% increased Attack and Cast Speed) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 3443, 28544, 45530, 48290 |
| 6898 | 無情護衛者 (Relentless Vindicator) | 若你近期內曾被暈眩，增加15%暈眩門檻〔套用數值〕 (15% increased Stun Threshold if you've been Stunned Recently)<br>增加 10% 傷害 (10% increased Damage)<br>+5 力量和智慧 (+5 to Strength and Intelligence) | Druid：荒野守護者 (Guardian of the Wilds)／獲得5%傷害的額外隨機元素傷害〔套用數值〕 (Gain 5% of Damage as Extra Damage of a random Element)<br>增加 10% 傷害 (10% increased Damage)<br>+5 力量和智慧 (+5 to Strength and Intelligence)<br>旗標 isSwitchable<br>主題 屬性與門檻、防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 17517, 17584, 28718, 30704, 38103, 48305, 61067 |
| 11160 | 放棄你的生命 (Relinquish Your Life) | 獲得相當於傷害21% 的額外混沌傷害〔套用數值〕 (Gain 21% of Damage as Extra Chaos Damage)<br>增加 53% 技能生命消耗 (53% increased Life Cost of Skills) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 16332, 21374, 43721 |
| 1506 | 痕跡吸引 (Remnant Attraction) | 有10%機率額外創造一道痕跡〔套用數值〕 (10% chance to create an additional Remnant)<br>痕跡可從50% 更遠距離撿拾〔套用數值〕 (Remnants can be collected from 50% further away) | 主題 藥劑、護符與資源層數 | 36130, 60324, 60974 |
| 44605 | 殘酷無情 (Remorseless) | 增加 15% 投射物傷害 (15% increased Projectile Damage)<br>30% increased Stun Buildup against enemies within 2 metres〔繁中待核對〕<br>+5 力量和敏捷 (+5 to Strength and Dexterity) | Duelist：Guts and Glory〔繁中待核對〕／增加15%攻擊傷害〔套用數值〕 (15% increased Attack Damage)<br>若你近期有擊殺，增加10% 傷害〔套用數值〕 (10% increased Damage if you've Killed Recently)<br>+5 力量和敏捷 (+5 to Strength and Dexterity)<br>Mercenary：殘酷無情 (Remorseless)／增加 15% 投射物傷害 (15% increased Projectile Damage)<br>30% increased Stun Buildup against enemies within 2 metres〔繁中待核對〕<br>+5 力量和敏捷 (+5 to Strength and Dexterity)<br>旗標 isSwitchable<br>主題 屬性與門檻、攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常、藥劑、護符與資源層數 | 2461, 8092, 13081, 38779, 57039, 59881 |
| 65468 | 連續爆炸 (Repeating Explosives) | 擲彈有15% 機率啟動第二次〔套用數值〕 (Grenades have 15% chance to activate a second time) | 主題 陷阱、擲彈、潛行與伏擊 | 25807, 35653, 61432 |
| 21251 | 群集復甦 (Replenishing Horde) | 25% Chance to revive a random Permanent Minion whenever you use a Command Skill〔繁中待核對〕<br>每當你使用號令技能時，有25%滿溢機率獲得一層傀儡大師〔套用數值〕 (25% Surpassing Chance to gain a Puppet Master stack whenever you use a Command Skill) | 主題 召喚、同伴、圖騰與變形 | — |
| 20414 | 反擊 (Reprisal) | 增加25%受招架減益效果的幅度〔套用數值〕 (25% increased Parried Debuff Magnitude) | — | 35043, 50146, 52410 |
| 10029 | 排斥 (Repulsion) | 範圍技能擊中敵人時有20% 機率擊退敵人〔套用數值〕 (Area Skills have 20% chance to Knock Enemies Back on Hit)<br>法術範圍傷害增加 20% (20% increased Spell Area Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 14113, 19277 |
| 13505 | 堅韌之魂 (Resilient Soul) | 增加 20% 生命回復率 (20% increased Life Regeneration rate)<br>承受 6% 傷害補償為生命 (6% of Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 4956, 22045 |
| 25361 | 堅定延伸 (Resolute Reach) | 減少3% 移動速度〔套用數值〕 (3% reduced Movement Speed)<br>攻擊增加15% 效果範圍〔套用數值〕 (15% increased Area of Effect for Attacks) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 32877, 32903 |
| 56860 | 堅決反擊 (Resolute Reprisal) | 增加30% 招架距離〔套用數值〕 (30% increased Parry Range)<br>如果你近期成功招架，你的沉重暈眩累積消退速度加快50%〔套用數值〕 (Your Heavy Stun buildup empties 50% faster if you've successfully Parried Recently) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 24843, 29320 |
| 40325 | 決意 (Resolution) | 增加25% 暈眩門檻〔套用數值〕 (25% increased Stun Threshold)<br>增加10%護甲值、閃避和能量護盾〔套用數值〕 (10% increased Armour, Evasion and Energy Shield) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 7392, 36191, 48505 |
| 38972 | 殞落狂熱 (Restless Dead) | 召喚物的復甦速度加快 25% (Minions Revive 25% faster) | 主題 召喚、同伴、圖騰與變形 | 8357, 28458, 34552 |
| 31773 | 復行統治者 (Resurging Archon) | 統治者增益效果恢復期加快25%〔套用數值〕 (Archon recovery period expires 25% faster) | 主題 生命與回復 | 17061, 55011 |
| 7395 | 復仇 (Retaliation) | 若你近期有格擋，增加75%荊棘傷害〔套用數值〕 (75% increased Thorns damage if you've Blocked Recently) | 主題 暴擊與傷害條件 | 3245, 30007, 46051 |
| 9009 | 回歸自然 (Return to Nature) | 若你近期有擊殺，增加25% 傷害〔套用數值〕 (25% increased Damage if you've Killed Recently)<br>20% increased Skill Effect Duration for Plant Skills〔繁中待核對〕 | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 32239, 53533 |
| 7062 | 可重複使用的彈藥 (Reusable Ammunition) | 若你近期裝填過 (Bolts fired by Crossbow Attacks have 30% chance to not)<br>expend Ammunition if you've Reloaded Recently〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 16680, 44430, 54127, 61432 |
| 3188 | 復仇 (Revenge) | 獲得等同於已裝備身體護甲的物品護甲值10% 的物理荊棘傷害〔套用數值〕 (Gain Physical Thorns damage equal to 10% of Item Armour on Equipped Body Armour) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 30007, 38670, 46051 |
| 59767 | 迴響衝擊 (Reverberating Impact) | 增加25%護甲值破壞〔套用數值〕 (Break 25% increased Armour)<br>攻擊增加12% 效果範圍〔套用數值〕 (12% increased Area of Effect for Attacks) | Warrior：迴響衝擊 (Reverberating Impact)／增加25%護甲值破壞〔套用數值〕 (Break 25% increased Armour)<br>攻擊增加12% 效果範圍〔套用數值〕 (12% increased Area of Effect for Attacks)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷、攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 20645, 31292, 53443 |
| 33400 | 回響招架 (Reverberating Parry) | 增加15%受招架減益效果的幅度〔套用數值〕 (15% increased Parried Debuff Magnitude)<br>增加20%招架 擊中 的範圍效果〔套用數值〕 (20% increased Parry Hit Area of Effect) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 5077, 43254, 56599 |
| 8660 | 回響 (Reverberation) | 法術技能增加 15% 範圍效果 (Spell Skills have 15% increased Area of Effect) | 主題 法術、元素與穿透、冷卻、範圍、持續時間與觸發 | 14113, 18846 |
| 37619 | 火焰節奏 (Rhythm of Fire) | 增加 20% 火焰傷害 (20% increased Fire Damage)<br>5% Surpassing chance for Slam Skills to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 290, 20390, 34331 |
| 13693 | 冰霜節奏 (Rhythm of Ice) | 增加 20% 冰冷傷害 (20% increased Cold Damage)<br>5% Surpassing chance per monster Power for Freeze you inflict to be Consumable +1 time before being removed〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 8553, 20390, 34331 |
| 41210 | 彈射 (Ricochet) | 增加 15% 投射物傷害 (15% increased Projectile Damage)<br>投射物有10% 機率從地形額外連鎖一次〔套用數值〕 (Projectiles have 10% chance to Chain an additional time from terrain) | Duelist：Armed to the Teeth〔繁中待核對〕／增加15% 近戰傷害〔套用數值〕 (15% increased Melee Damage)<br>增加15%單手近戰武器的暴擊率〔套用數值〕 (15% increased Critical Hit Chance with One Handed Melee Weapons)<br>使用雙手近戰武器時，增加15%效果範圍〔套用數值〕 (15% increased Area of Effect while wielding a Two Handed Melee Weapon)<br>Mercenary：彈射 (Ricochet)／增加 15% 投射物傷害 (15% increased Projectile Damage)<br>投射物有10% 機率從地形額外連鎖一次〔套用數值〕 (Projectiles have 10% chance to Chain an additional time from terrain)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 1477, 43578, 59028 |
| 8957 | 暗黑右手 (Right Hand of Darkness) | 法術獲得相當於傷害5% 的額外混沌傷害〔套用數值〕 (Spells Gain 5% of Damage as extra Chaos Damage)<br>召喚物增加20%範圍效果〔套用數值〕 (Minions have 20% increased Area of Effect)<br>召喚物擊中時有10% 機率造成凋零〔套用數值〕 (Minions have 10% chance to inflict Withered on Hit) | 主題 法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 14505, 57021 |
| 59263 | 撕裂之刃 (Ripping Blade) | 2% increased Attack Speed with Swords per Enemy killed Recently, up to a maximum of 20%〔繁中待核對〕 | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 26697, 37963 |
| 665 | Rivers of Blood〔繁中待核對〕 | Enemies you kill on Blood Ground have a 10% chance to explode, dealing a tenth of their maximum Life as Physical Damage〔繁中待核對〕 | 主題 生命與回復、暴擊與傷害條件 | 4560, 10587, 63710 |
| 28613 | 震天哭喊 (Roaring Cries) | 戰吼最低有 10 強度 (Warcries have a minimum of 10 Power) | 主題 詛咒、印記、捷與戰吼 | 30553, 39598 |
| 60269 | 翻騰 (Roil) | 法术範圍傷害减少 10% (10% reduced Spell Area Damage)<br>法術技能增加25% 範圍效果〔套用數值〕 (Spell Skills have 25% increased Area of Effect) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 6588, 33180 |
| 61112 | 翻滾突擊 (Roll and Strike) | 增加25%長矛傷害〔套用數值〕 (25% increased Damage with Spears)<br>增加10%長矛攻擊速度〔套用數值〕 (10% increased Attack Speed with Spears) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 36071, 46882, 55680 |
| 25823 | Rongokurai's Grace〔繁中待核對〕 | 50% more Armour from Equipped Boots while you have a Totem〔繁中待核對〕<br>Hits against you have 50% reduced Critical Damage Bonus while you have a Totem〔繁中待核對〕<br>25% of Armour also applies to Elemental Damage while you have a Totem〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 3859, 41010, 48508 |
| 57002 | 粗糙甲殼 (Rough Carapace) | 當你變形時，獲得等同於8%最大生命的物理 荊棘傷害〔套用數值〕 (Gain Physical Thorns damage equal to 8% of maximum Life while Shapeshifted) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 47633, 48761 |
| 8483 | 毀壞 (Ruin) | 法術範圍傷害增加 35% (35% increased Spell Area Damage)<br>法術技能減少10% 效果範圍〔套用數值〕 (Spell Skills have 10% reduced Area of Effect) | 主題 法術、元素與穿透、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 6588, 14355, 28544 |
| 35220 | Ruination〔繁中待核對〕 | 30% Surpassing Chance for Fissures to Branch an additional time〔繁中待核對〕 | — | 33496 |
| 18959 | 符文堅盔 (Ruinic Helm) | +1 to Maximum Energy Shield per 8 Item Armour on Equipped Helmet〔繁中待核對〕 | 主題 防禦、抗性與承傷 | 869, 14328, 55843 |
| 53566 | 打帶跑 (Run and Gun) | 在移動時使用技能會減少 5% 移動速度懲罰 (5% reduced Movement Speed Penalty from using Skills while moving)<br>移動時，投射物攻擊有12% 機率發射 2 個額外投射物〔套用數值〕 (Projectile Attacks have a 12% chance to fire two additional Projectiles while moving) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透 | 23360 |
| 27096 | 葉片沙沙 (Rustle of the Leaves) | 增加40% 圖騰設置速度〔套用數值〕 (40% increased Totem Placement speed)<br>圖騰所使用的法術增加 6% 施放速度 (Spells Cast by Totems have 6% increased Cast Speed)<br>圖騰所使用的攻擊增加 6% 攻擊速度 (Attacks used by Totems have 6% increased Attack Speed) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度、攻擊、武器與投射物、召喚、同伴、圖騰與變形 | 13691, 33423, 36197 |
| 14294 | 獻祭鮮血 (Sacrificial Blood) | 增加 15% 技能生命消耗 (15% increased Life Cost of Skills)<br>消耗生命的法術增加40% 法術傷害〔套用數值〕 (40% increased Spell Damage with Spells that cost Life) | 主題 生命與回復、魔力、精魂與成本、法術、元素與穿透、暴擊與傷害條件 | 39130, 43818 |
| 25619 | 飛沙入眼 (Sand in the Eyes) | 攻擊速度增加 9% (9% increased Attack Speed)<br>Blind you inflict with Hits against Enemies is also applied to You〔繁中待核對〕 | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 43562, 59501 |
| 58215 | 占血儀式 (Sanguimantic Rituals) | 每秒回復 1% 生命 (Regenerate 1% of maximum Life per second)<br>秘能波動賦予更多生命回復率，而非魔力回復率 (Arcane Surge grants more Life Regeneration Rate instead of Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 292, 32923 |
| 61197 | Sanguine Rite〔繁中待核對〕 | Gain 1 Satiated each second while standing on Blood Ground〔繁中待核對〕 | — | 12085, 16452, 19746, 55613 |
| 55958 | Sanguinic Corruption〔繁中待核對〕 | Your Blood Ground applies Blood Fever on enemies, causing them to gain 2% of their maximum Life as Corrupted Blood per second〔繁中待核對〕 | 主題 生命與回復 | 976, 9706, 38679 |
| 42070 | 薩卡沃的指引 (Saqawal's Guidance) | 增加20%攻擊元素傷害〔套用數值〕 (20% increased Elemental Damage with Attacks)<br>增加15%命中值〔套用數值〕 (15% increased Accuracy Rating)<br>+10 敏捷 (+10 to Dexterity) | 主題 屬性與門檻、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 1144, 26148 |
| 35743 | 斯卡沃之羽 (Saqawal's Hide) | +5% 閃電抗性〔套用數值〕 (+5% to Lightning Resistance)<br>增加25% 護甲值和閃避值〔套用數值〕 (25% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 1221, 14394, 60116 |
| 62237 | 斯卡沃之爪 (Saqawal's Talon) | +5% 冰冷抗性〔套用數值〕 (+5% to Cold Resistance)<br>增加25% 護甲值和閃避值〔套用數值〕 (25% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷、法術、元素與穿透 | 1221, 50124, 60116 |
| 63255 | 野性之心 (Savagery) | 當你獲得一顆狂怒球時，有20% 機率獲得一顆額外的狂怒球〔套用數值〕 (20% chance when you gain a Frenzy Charge to gain an additional Frenzy Charge) | 主題 藥劑、護符與資源層數 | 13341 |
| 18397 | 鮮味之血 (Savoured Blood) | 增加35%生命偷取量〔套用數值〕 (35% increased amount of Life Leeched)<br>生命偷取速度減慢20%〔套用數值〕 (Leech Life 20% slower) | 主題 生命與回復 | 4139, 55063 |
| 45713 | 品味 (Savouring) | 增加 20% 藥劑效果持續時間 (20% increased Flask Effect Duration)<br>20% 機率使你使用藥劑時不消耗充能 (20% chance for Flasks you use to not consume Charges) | 主題 藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 38415, 39607 |
| 60619 | 飛龍鱗片 (Scales of the Wyvern) | 你變形期間，能量護盾開始充能速度加快20%。〔套用數值〕 (20% faster start of Energy Shield Recharge while Shapeshifted)<br>你變形期間，增加20%能量護盾充能率。〔套用數值〕 (20% increased Energy Shield Recharge Rate while Shapeshifted)<br>+1% to Maximum Lightning Resistance while Shapeshifted〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 541, 12005, 27216, 31010, 41609 |
| 60014 | 血腥氣息 (Scent of Blood) | 增加 5% 移動速度 (5% increased Movement Speed)<br>增加 20% 流血持續時間 (20% increased Bleeding Duration)<br>增加40%你以暴擊施加之流血的幅度〔套用數值〕 (40% increased Magnitude of Bleeding you inflict with Critical Hits) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 38474, 48079 |
| 39884 | 灼熱高溫 (Searing Heat) | 增加100%易燃幅度〔套用數值〕 (100% increased Flammability Magnitude)<br>你造成的點燃傷害加速10%〔套用數值〕 (Ignites you inflict deal Damage 10% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 40271, 44487 |
| 52229 | 球體秘術 (Secrets of the Orb) | Orb Skills have +1 to Limit〔繁中待核對〕 | — | 57791 |
| 5009 | 見證群星 (Seeing Stars) | 20% increased Stun Buildup〔繁中待核對〕<br>增加20%目眩持續時間〔套用數值〕 (20% increased Daze Duration)<br>增加20%目眩幅度〔套用數值〕 (20% increased Magnitude of Daze) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 12169, 36270 |
| 23630 | 自焚 (Self Immolation) | 你造成的點燃會被反射回自身 (Ignites you cause are reflected back to you)<br>減少40%你身上的點燃效果〔套用數值〕 (40% reduced Magnitude of Ignite on you) | 主題 中毒、流血與其他異常 | 17885, 19794, 38320 |
| 44917 | 自我苦行 (Self Mortification) | Add 20% of maximum Energy Shield to your Stun Threshold〔繁中待核對〕<br>滿血狀態時增加20% 暈眩門檻〔套用數值〕 (20% increased Stun Threshold while on Full Life) | 主題 生命與回復、防禦、抗性與承傷、中毒、流血與其他異常 | 703, 34984 |
| 37778 | 自我犧牲 (Self Sacrificing) | 技能減少20% 精魂保留效率。〔套用數值〕 (20% reduced Spirit Reservation Efficiency of Skills)<br>召喚物技能增加40% 保留效率〔套用數值〕 (40% increased Reservation Efficiency of Minion Skills) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 13108, 24929, 48160 |
| 13457 | 影之舞 (Shadow Dancing) | 若你近期被暈眩，能量護盾開始充能速度加快40%〔套用數值〕 (40% faster start of Energy Shield Recharge if you've been Stunned Recently)<br>若你近期被擊中，增加40% 閃避值〔套用數值〕 (40% increased Evasion Rating if you have been Hit Recently) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 3630, 52445 |
| 61703 | 鋒利之爪 (Sharpened Claw) | 你變形期間，增加30%物理傷害〔套用數值〕 (30% increased Physical Damage while Shapeshifted) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 9037, 41180, 57608 |
| 62001 | Sharpened Storm〔繁中待核對〕 | Dagger Skills have 20% chance to double number of Projectiles fired〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 42747, 54058 |
| 41811 | 粉碎之掌 (Shatter Palm) | 增加30%暴擊傷害加成〔套用數值〕 (30% increased Critical Damage Bonus)<br>30% increased Stun Buildup〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 16013, 35173, 61891 |
| 49740 | 碎裂水晶 (Shattered Crystal) | 減少60%冰晶的生命〔套用數值〕 (60% reduced Ice Crystal Life) | 主題 生命與回復 | 23455, 27274 |
| 48658 | 粉碎 (Shattering) | 增加 30% 冰凍累積 (30% increased Freeze Buildup)<br>敵人被冰緩的持續時間延長 20% (20% increased Chill Duration on Enemies)<br>增加20%你所施加之冰緩的幅度〔套用數值〕 (20% increased Magnitude of Chill you inflict) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 27095 |
| 53527 | 粉碎強擊 (Shattering Blow) | 增加50%對遭沉重暈眩的敵人的近戰傷害〔套用數值〕 (50% increased Melee Damage against Heavy Stunned enemies) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 7204, 58855 |
| 30395 | Shattering Claws〔繁中待核對〕 | Fragments have a 20% chance to Detonate a second time〔繁中待核對〕 | 主題 冷卻、範圍、持續時間與觸發 | 9221, 37260 |
| 64415 | 粉碎目眩 (Shattering Daze) | 對於受目眩敵人，獲得相當於物理傷害15% 的額外冰冷傷害〔套用數值〕 (Gain 15% of Physical Damage as Extra Cold Damage against Dazed Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件 | 19461, 22063, 40620 |
| 15644 | 換皮 (Shedding Skin) | 增加40%元素異常狀態門檻〔套用數值〕 (40% increased Elemental Ailment Threshold)<br>減少10% 你身上的異常狀態持續時間〔套用數值〕 (10% reduced duration of Ailments on you) | 主題 法術、元素與穿透、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 41538, 44612, 55598 |
| 16947 | 避雨之所 (Shelter from the Rain) | 提前 20% 開始充能能量護盾 (20% faster start of Energy Shield Recharge)<br>增加15%格擋機率〔套用數值〕 (15% increased Block chance) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷 | 18713, 20391 |
| 37244 | 盾牌專精 (Shield Expertise) | 增加12%格擋機率〔套用數值〕 (12% increased Block chance)<br>增加 40% 格擋回復 (40% increased Block Recovery) | 主題 生命與回復、防禦、抗性與承傷 | 33445, 34076, 37795 |
| 53941 | 閃閃發光 (Shimmering) | 提前 10% 開始充能能量護盾 (10% faster start of Energy Shield Recharge)<br>若你近期沒有被擊中，增加20% 閃避值〔套用數值〕 (20% increased Evasion Rating if you haven't been Hit Recently)<br>擁有能量護盾時移動速度增加3%〔套用數值〕 (3% increased Movement Speed while you have Energy Shield) | 主題 防禦、抗性與承傷、移動、攻速與施法速度、暴擊與傷害條件 | 17283, 17367, 62841 |
| 5335 | 閃亮幻象 (Shimmering Mirage) | Add 30% of maximum Energy Shield to your Ailment Threshold〔繁中待核對〕<br>減少10% 你身上的異常狀態持續時間〔套用數值〕 (10% reduced duration of Ailments on you) | 主題 防禦、抗性與承傷、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 52060, 59798 |
| 29800 | 感電上限 (Shocking Limit) | +1 to maximum Lightning Infusions〔繁中待核對〕 | 主題 法術、元素與穿透、中毒、流血與其他異常 | 29391, 50383 |
| 32448 | 防震 (Shockproof) | 增加10%[Armour\|護甲值] (10% increased Armour)<br>+30% of Armour also applies to Lightning Damage〔繁中待核對〕<br>減少 30% 你身上的感電效果 (30% reduced effect of Shock on you) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 31370 |
| 1087 | 震波 (Shockwaves) | 若你近期以雙手近戰武器暈眩敵人，增加25% 效果範圍〔套用數值〕 (25% increased Area of Effect if you've Stunned an Enemy with a Two Handed Melee Weapon Recently) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 6923, 25934 |
| 46296 | 短距離射擊 (Short Shot) | 減少 10% 投射物速度 (10% reduced Projectile Speed)<br>增加 20% 投射物傷害 (20% increased Projectile Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 19342, 64726 |
| 10201 | Short Temper〔繁中待核對〕 | Gain 5 Rage on Melee Hit if you've spent a Frenzy Charge Recently〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 9005 |
| 55060 | 彈片 (Shrapnel) | 有30% 機率穿透一個敵人〔套用數值〕 (30% chance to Pierce an Enemy)<br>投射物有10% 機率從地形額外連鎖一次〔套用數值〕 (Projectiles have 10% chance to Chain an additional time from terrain) | 主題 攻擊、武器與投射物 | 6505, 33037, 45576 |
| 5284 | 粉碎之力 (Shredding Force) | 10% increased Critical Damage Bonus for each Enemy you've Pinned in the past 8 seconds〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 32278, 57178 |
| 37742 | Shuriken 〔繁中待核對〕 | You can apply +2 Maximum Impales on targets〔繁中待核對〕<br>25% Surpassing chance to extract an additional Impale〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 8246, 15270, 37548 |
| 47088 | 禁錮他們 (Sic 'Em) | 增加60%盟友對受禁錮的敵人造成的傷害〔套用數值〕 (Companions deal 60% increased damage against Immobilised enemies) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形 | 29930, 49820 |
| 63037 | 火焰符印 (Sigil of Fire) | 增加30% 對被點燃敵人的擊中傷害〔套用數值〕 (30% increased Damage with Hits against Ignited Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 24430, 44298 |
| 40803 | 冰霜符印 (Sigil of Ice) | 擊中冰緩敵人增加 30% 傷害 (30% increased Damage with Hits against Chilled Enemies) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 3218, 44298 |
| 46024 | 雷電符印 (Sigil of Lightning) | 對感電的敵人增加 30% 擊中傷害 (30% increased Damage with Hits against Shocked Enemies) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 23930, 44298 |
| 17229 | 無聲守護者 (Silent Guardian) | 增加20%元素異常狀態門檻〔套用數值〕 (20% increased Elemental Ailment Threshold)<br>召喚物有 +20% 全部元素抗性〔套用數值〕 (Minions have +20% to all Elemental Resistances) | 主題 法術、元素與穿透、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 29985, 34493, 47242 |
| 13724 | Silent Steps〔繁中待核對〕 | 40% increased Critical Damage Bonus with Ambushing Skills〔繁中待核對〕<br>8% increased Movement Speed while in Stealth〔繁中待核對〕 | 主題 移動、攻速與施法速度、暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 4519, 20236, 25809, 55349 |
| 52392 | 目標明確 (Singular Purpose) | 減少5% 攻擊速度〔套用數值〕 (5% reduced Attack Speed)<br>20% increased Stun Buildup〔繁中待核對〕<br>持雙手武器時增加 40% 傷害 (40% increased Damage with Two Handed Weapons) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 25934, 26092 |
| 15829 | 虹吸 (Siphon) | 擊殺時恢復 2% 魔力 (Recover 2% of maximum Mana on Kill)<br>增加25%魔力偷取量〔套用數值〕 (25% increased amount of Mana Leeched) | 主題 魔力、精魂與成本 | 46146, 55227 |
| 12906 | 待宰羔羊 (Sitting Duck) | 對癱瘓的敵人增加40% 攻擊傷害〔套用數值〕 (40% increased Attack Damage against Maimed Enemies)<br>敵人釘身結束時會癱瘓4秒〔套用數值〕 (Enemies are Maimed for 4 seconds after becoming Unpinned) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 3234, 9272 |
| 2645 | 碎顱者 (Skullcrusher) | 使用錘類時，對遭沉重暈眩的敵人造成20% 更多傷害〔套用數值〕 (20% more Damage against Heavy Stunned Enemies with Maces) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 526, 14832, 52829 |
| 33216 | Slicing Stance〔繁中待核對〕 | Skills used while Readied have 40% increased Bleeding Magnitude〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 35015, 43601, 63814 |
| 55308 | 彈弩射擊 (Sling Shots) | 增加 20% 投射物傷害 (20% increased Projectile Damage)<br>增加20%投射物造成異常狀態的機率〔套用數值〕 (20% increased chance to inflict Ailments with Projectiles) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 28800, 30701, 38313 |
| 23362 | 滑冰 (Slippery Ice) | 減少25% 你所承受的冰緩效果〔套用數值〕 (25% reduced Effect of Chill on you)<br>You are Unaffected by Chill while Dodge Rolling〔繁中待核對〕 | 主題 中毒、流血與其他異常 | 32672, 50403 |
| 31326 | 緩慢燃燒 (Slow Burn) | 增加20%點燃幅度〔套用數值〕 (20% increased Ignite Magnitude)<br>增加 20% 敵人點燃持續時間 (20% increased Ignite Duration on Enemies) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 11505, 25970, 39716 |
| 45363 | 砸碎 (Smash) | 增加20% 近戰傷害〔套用數值〕 (20% increased Melee Damage)<br>增加40%對遭沉重暈眩的敵人的近戰傷害〔套用數值〕 (40% increased Melee Damage against Heavy Stunned enemies) | Warrior：砸碎 (Smash)／增加20% 近戰傷害〔套用數值〕 (20% increased Melee Damage)<br>增加40%對遭沉重暈眩的敵人的近戰傷害〔套用數值〕 (40% increased Melee Damage against Heavy Stunned enemies)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 19011, 31292, 58528 |
| 54148 | 吞雲吐霧 (Smoke Inhalation) | 你造成的點燃傷害加速12%〔套用數值〕 (Ignites you inflict deal Damage 12% faster)<br>增加15%敵人身上的傷害型異常狀態持續時間〔套用數值〕 (15% increased Duration of Damaging Ailments on Enemies) | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 2097, 36325, 52746 |
| 11526 | 狙擊手 (Sniper) | Arrows gain Critical Damage Bonus as they travel farther, up to〔繁中待核對〕<br>50% increased Critical Damage Bonus after 7 metres〔繁中待核對〕 | 主題 移動、攻速與施法速度、暴擊與傷害條件 | 8573, 36634, 38993 |
| 29530 | Solaris' Wrath〔繁中待核對〕 | Skills that have consumed a Frenzy Charge Gain 15% of Damage as Extra Fire Damage〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 23162, 48549 |
| 51169 | 靈魂綻放 (Soul Bloom) | 提前 15% 開始充能能量護盾 (15% faster start of Energy Shield Recharge) | 主題 防禦、抗性與承傷 | 25893 |
| 34473 | 麵條化 (Spaghettification) | 增加 3% 移動速度 (3% increased Movement Speed)<br>增加29%混沌傷害〔套用數值〕 (29% increased Chaos Damage)<br>+13 to all Attributes〔繁中待核對〕<br>-7% to Chaos Resistance〔繁中待核對〕 | 主題 屬性與門檻、防禦、抗性與承傷、移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件 | 42361, 54883 |
| 14602 | 專精射擊 (Specialised Shots) | 增加 15% 弩箭速度 (15% increased Bolt Speed)<br>增加20% 十字弓傷害〔套用數值〕 (20% increased Damage with Crossbows) | 主題 暴擊與傷害條件 | 42737, 54985, 60191 |
| 55114 | Specialty Sapper〔繁中待核對〕 | Electrocute you inflict with Hazards can be Consumed an additional time〔繁中待核對〕<br>Freeze you inflict with Hazards can be Consumed an additional time〔繁中待核對〕<br>Hazards have 10% Surpassing Chance to Rearm〔繁中待核對〕 | 主題 中毒、流血與其他異常、陷阱、擲彈、潛行與伏擊 | 28637, 29474, 44540 |
| 34324 | 光譜守護 (Spectral Ward) | +1 to Maximum Energy Shield per 12 Item Evasion on Equipped Body Armour〔繁中待核對〕 | 主題 防禦、抗性與承傷 | 52445, 56838 |
| 17254 | 法術迅捷 (Spell Haste) | 增加 15% 閃避值 (15% increased Evasion Rating)<br>增加8%施法速度 (8% increased Cast Speed) | 主題 防禦、抗性與承傷、移動、攻速與施法速度、法術、元素與穿透 | 14272, 26596 |
| 49984 | 魔刃 (Spellblade) | 40% increased Spell Damage while wielding a Martial Weapon〔繁中待核對〕<br>+10 敏捷 (+10 to Dexterity) | 主題 屬性與門檻、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 14272, 32016 |
| 3698 | 尖刺陷阱 (Spike Pit) | 增加10%在你創造之碎裂地面裡的敵人受到的傷害〔套用數值〕 (Enemies in Jagged Ground you create take 10% increased Damage) | 主題 暴擊與傷害條件 | 11596, 33137, 61927 |
| 40117 | 尖刺護甲 (Spiked Armour) | 荊棘傷害有50% 機率無視敵人護甲〔套用數值〕 (Thorns Damage has 50% chance to ignore Enemy Armour) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 17903, 31848, 64023 |
| 36808 | 尖刺盾牌 (Spiked Shield) | 2% increased Attack Damage per 75 Item Armour and Evasion on Equipped Shield〔繁中待核對〕<br>增加50%來自裝備盾牌的護甲、閃避與能量護盾〔套用數值〕 (50% increased Armour, Evasion and Energy Shield from Equipped Shield) | 主題 防禦、抗性與承傷、攻擊、武器與投射物、暴擊與傷害條件 | 22057, 34076, 37795 |
| 8535 | 尖刺鞭笞 (Spiked Whip) | 增加25% 鏈錘傷害〔套用數值〕 (25% increased Damage with Flails) | 主題 暴擊與傷害條件 | 43443 |
| 1546 | 陷入憂鬱 (Spiral into Depression) | 增加 3% 移動速度 (3% increased Movement Speed)<br>增加25%[Armour\|護甲值] (25% increased Armour)<br>增加25% 最大能量護盾〔套用數值〕 (25% increased maximum Energy Shield) | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 32523, 38827 |
| 2138 | 瘋狂漩渦 (Spiral into Insanity) | 增加29%混沌傷害〔套用數值〕 (29% increased Chaos Damage)<br>增加20%護甲值、閃避和能量護盾〔套用數值〕 (20% increased Armour, Evasion and Energy Shield) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 32523, 46604 |
| 14934 | 狂熱漩渦 (Spiral into Mania) | 增加10%施法速度 (10% increased Cast Speed)<br>+13% 混沌抗性 (+13% to Chaos Resistance) | 主題 防禦、抗性與承傷、移動、攻速與施法速度、法術、元素與穿透 | 32523, 58930 |
| 46565 | Spirit of Daresso〔繁中待核對〕 | Sword Skills used from Ready Stance have 20% chance to be Echoed〔繁中待核對〕 | 主題 魔力、精魂與成本、攻擊、武器與投射物 | 2491, 15855, 20091, 26697 |
| 9328 | 巨熊之靈 (Spirit of the Bear) | 變形時增加50%對禁錮的敵人造成的傷害〔套用數值〕 (50% increased Damage against Immobilised Enemies while Shapeshifted)<br>你變形期間，增加25%施加暈眩累積〔套用數值〕 (25% increased Stun buildup while Shapeshifted) | 主題 魔力、精魂與成本、暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 34782, 58496 |
| 3348 | 靈魂之狼 (Spirit of the Wolf) | 你變形期間，傷害穿透12%敵人的 元素抗性〔套用數值〕 (Damage Penetrates 12% of Enemy Elemental Resistances while Shapeshifted)<br>你變形期間，增加6%技能速度〔套用數值〕 (6% increased Skill Speed while Shapeshifted) | 主題 魔力、精魂與成本、移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 48314, 50767 |
| 26104 | 靈魂之龍 (Spirit of the Wyvern) | 變形時增加20%命中值〔套用數值〕 (20% increased Accuracy Rating while Shapeshifted)<br>你變形期間，增加25%元素傷害。〔套用數值〕 (25% increased Elemental Damage while Shapeshifted) | 主題 魔力、精魂與成本、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 12005, 27611, 32186, 43282, 55672 |
| 7449 | 斷片 (Splinters) | 30% increased Stun Buildup〔繁中待核對〕<br>擊中受異常狀態影響的敵人時，增加50%對其護甲值破壞〔套用數值〕 (Hits Break 50% increased Armour on targets with Ailments) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 46874, 53696 |
| 42302 | 分裂射擊 (Split Shot) | 投射物分岔時有75% 機率發射 1 個額外投射物〔套用數值〕 (Projectiles have 75% chance for an additional Projectile when Forking) | 主題 攻擊、武器與投射物 | 9151, 31918, 45331 |
| 13980 | 劈裂大地 (Split the Earth) | 20% Surpassing chance for Mace Slam Skills you use yourself to cause an Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 12276, 14693, 14832 |
| 20251 | 分裂地面 (Splitting Ground) | 20% Surpassing Chance to create an additional Fissure〔繁中待核對〕<br>+10 力量 (+10 to Strength) | 主題 屬性與門檻 | 21184 |
| 23736 | 隨興掃射 (Spray and Pray) | 移動時減少20% 命中值〔套用數值〕 (20% reduced Accuracy Rating while moving)<br>移動時增加50% 攻擊傷害〔套用數值〕 (50% increased Attack Damage while moving)<br>在移動時使用技能會減少 5% 移動速度懲罰 (5% reduced Movement Speed Penalty from using Skills while moving) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 4364 |
| 11578 | 擴散感電 (Spreading Shocks) | Shocking Hits have a 50% chance to also Shock enemies in a 1.5 metre radius〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 4 |
| 1594 | Spring Forest〔繁中待核對〕 | 魔力藥劑每秒獲得0.25充能〔套用數值〕 (Mana Flasks gain 0.25 charges per Second)<br>Overgrow allied Plants in your Presence when you use a Flask〔繁中待核對〕 | 主題 魔力、精魂與成本、藥劑、護符與資源層數 | 27512, 34282, 44553, 62044 |
| 50362 | Spring Well〔繁中待核對〕 | 增加 30% 來自藥劑的生命恢復 (30% increased Life Recovery from Flasks)<br>10% of Life Recovery from Flasks also applies to Mana〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 10554, 20736, 53464 |
| 63759 | 疊加毒素 (Stacking Toxins) | Targets can be affected by +1 of your Poisons at the same time〔繁中待核對〕<br>減少20%你所施加之中毒的幅度〔套用數值〕 (20% reduced Magnitude of Poison you inflict) | 主題 中毒、流血與其他異常 | 24401, 26565, 33989 |
| 39881 | 撼敵之掌 (Staggering Palm) | 增加 25% 擊退距離 (25% increased Knockback Distance)<br>增加25%目眩幅度〔套用數值〕 (25% increased Magnitude of Daze)<br>增加 25% 物理傷害 (25% increased Physical Damage) | 主題 暴擊與傷害條件 | 16013, 35173, 61891 |
| 61104 | 撼敵創傷 (Staggering Wounds) | 你所施加之流血的幅度增加 15% (15% increased Magnitude of Bleeding you inflict)<br>以擊中使敵人流血時，有50% 機率擊退敵人〔套用數值〕 (50% chance to Knock Back Bleeding Enemies with Hits) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 28268, 49473, 60735 |
| 5802 | 攔路搶劫 (Stand and Deliver) | Projectiles have 25% increased Critical Damage Bonus against Enemies within 2m〔繁中待核對〕<br>Projectiles deal 25% increased Damage with Hits against Enemies within 2m〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 18049 |
| 6304 | 穩住陣腳 (Stand Ground) | 受到任何傷害型異常狀態影響時，每秒回復1% 生命〔套用數值〕 (Regenerate 1% of maximum Life per second while affected by any Damaging Ailment)<br>站立時，每秒回復 1% 生命 (Regenerate 1% of maximum Life per second while stationary) | 主題 生命與回復、中毒、流血與其他異常 | 12125, 32600 |
| 34908 | 堅決偏斜 (Staunch Deflection) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating)<br>偏斜的擊中無法對你施加癱瘓 (Deflected Hits cannot inflict Maim on you)<br>偏斜的擊中無法對你施加流血 (Deflected Hits cannot inflict Bleeding on you) | 主題 防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 9089 |
| 37408 | 止血 (Staunching) | 生命藥劑每秒獲得0.25充能〔套用數值〕 (Life Flasks gain 0.25 charges per Second)<br>+10 力量 (+10 to Strength) | 主題 屬性與門檻、生命與回復、藥劑、護符與資源層數 | 31855, 46761, 60738 |
| 26479 | 穩當決心 (Steadfast Resolve) | 若你近期被暈眩過，則你不會被暈眩 (You cannot be Light Stunned if you've been Stunned Recently) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 9040, 45196, 64324 |
| 48198 | 騰雲踏霧 (Step Like Mist) | 增加 4% 移動速度 (4% increased Movement Speed)<br>增加 15% 魔力回復率 (15% increased Mana Regeneration Rate)<br>+5 敏捷和智慧 (+5 to Dexterity and Intelligence) | Monk：騰雲踏霧 (Step Like Mist)／增加 4% 移動速度 (4% increased Movement Speed)<br>增加 15% 魔力回復率 (15% increased Mana Regeneration Rate)<br>+5 敏捷和智慧 (+5 to Dexterity and Intelligence)<br>Shadow：Shadewalk〔繁中待核對〕／增加 4% 移動速度 (4% increased Movement Speed)<br>增加 15% 魔力回復率 (15% increased Mana Regeneration Rate)<br>+5 敏捷和智慧 (+5 to Dexterity and Intelligence)<br>旗標 isSwitchable<br>主題 屬性與門檻、生命與回復、魔力、精魂與成本、移動、攻速與施法速度 | 1215, 13411, 15975, 26931, 29361, 39964, 40068, 65437 |
| 47441 | 聖痕 (Stigmata) | 獻祭增加 30% 最大生命 (Offerings have 30% increased Maximum Life)<br>當你創造奉獻時，恢復3% 最大生命〔套用數值〕 (Recover 3% of maximum Life when you create an Offering) | 主題 生命與回復 | 34030, 61992 |
| 7163 | 興奮劑 (Stimulants) | 10% increased Attack Speed if you've used a Flask in the past 8 seconds〔繁中待核對〕 | 主題 移動、攻速與施法速度、攻擊、武器與投射物、藥劑、護符與資源層數 | 23013, 45100 |
| 64321 | Stomped〔繁中待核對〕 | 50% increased Critical Damage Bonus against Stunned Enemies〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 40097 |
| 55449 | Stopping Power〔繁中待核對〕 | 增加 15% 弩箭速度 (15% increased Bolt Speed)<br>你造成的點燃傷害加速12%〔套用數值〕 (Ignites you inflict deal Damage 12% faster) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 17717, 20199 |
| 1603 | 風暴驅動 (Storm Driven) | 承受元素傷害的15% 補價為能量護盾〔套用數值〕 (15% of Elemental Damage taken Recouped as Energy Shield) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 32040, 61926 |
| 61921 | 風暴洶湧 (Storm Surge) | 傷害穿透8% 冰冷抗性〔套用數值〕 (Damage Penetrates 8% Cold Resistance)<br>傷害穿透15% 閃電抗性〔套用數值〕 (Damage Penetrates 15% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 29370, 37304, 38215 |
| 336 | 風暴浪潮 (Storm Swell) | 傷害穿透15% 冰冷抗性〔套用數值〕 (Damage Penetrates 15% Cold Resistance)<br>傷害穿透8% 閃電抗性〔套用數值〕 (Damage Penetrates 8% Lightning Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 4806, 29370, 37304 |
| 22726 | 風暴之責 (Storm's Rebuke) | 你施加的完全破甲同時會增加承受的擊中冰冷和閃電傷害 (Fully Broken Armour you inflict also increases Cold and Lightning Damage Taken from Hits) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | — |
| 43139 | 風暴破壞者 (Stormbreaker) | 每對敵人施加一種元素異常狀態，傷害增加20%〔套用數值〕 (20% increased Damage for each type of Elemental Ailment on Enemy) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 38068, 56409 |
| 38535 | 雷霆充能 (Stormcharged) | 傷害穿透敵人 8% 的元素抗性 (Damage Penetrates 8% of Enemy Elemental Resistances)<br>元素技能增加5% 攻擊和施放速度〔套用數值〕 (5% increased Attack and Cast Speed with Elemental Skills) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 16596, 42205, 61063 |
| 47387 | 蒼雷看守者 (Stormkeeper) | 增加 20% 閃電傷害 (20% increased Lightning Damage)<br>減少 30% 你身上的感電效果 (30% reduced effect of Shock on you)<br>你所施加之感電的幅度增加15%〔套用數值〕 (15% increased Magnitude of Shock you inflict) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 18593, 63482 |
| 13515 | 風暴行者 (Stormwalker) | 處於感電地面時，獲得相當於傷害15% 的額外閃電傷害〔套用數值〕 (Gain 15% of Damage as Extra Lightning Damage while on Shocked Ground)<br>減少40% 你身上的感電效果〔套用數值〕 (40% reduced effect of Shock on you) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 14601, 17025, 22784 |
| 45777 | Straight Shot〔繁中待核對〕 | 投射物每穿透1次，增加15%造成的擊中傷害〔套用數值〕 (Projectiles deal 15% increased Damage with Hits for each time they have Pierced) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 24888, 27999 |
| 50908 | 深淵之力 (Strength of the Deep) | 獲得耐力球時有10% 機率直接獲得你的最大上限耐力球數量〔套用數值〕 (10% chance that if you would gain Endurance Charges, you instead gain up to maximum Endurance Charges) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 屬性與門檻、藥劑、護符與資源層數 | 12601 |
| 63086 | Strike Fast〔繁中待核對〕 | 增加 3% 攻擊速度 (3% increased Attack Speed)<br>5% increased Magnitude of Bleeding for each time you have Hit an Enemy Recently, up to 50%〔繁中待核對〕 | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 21397, 24525 |
| 19183 | 真實打擊 (Strike True) | 攻擊增加10% 效果範圍〔套用數值〕 (10% increased Area of Effect for Attacks)<br>25% increased Magnitude of Bleeding you inflict if you have consumed Bleeding Recently〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 544, 21397 |
| 45177 | 真實打擊 (Strike True) | 增加20%命中值〔套用數值〕 (20% increased Accuracy Rating)<br>+10 敏捷 (+10 to Dexterity) | 主題 屬性與門檻、攻擊、武器與投射物 | 30219 |
| 33922 | 剝離防禦 (Stripped Defences) | 你造成的曝曬使受影響的抗性額外降低5%〔套用數值〕 (Exposure you inflict lowers Resistances by an additional 5%) | 主題 法術、元素與穿透 | 6950, 60741 |
| 29274 | Strong Brew〔繁中待核對〕 | 增加 30% 來自藥劑的生命恢復 (30% increased Life Recovery from Flasks)<br>20% increased Damage if you've used a Life Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、暴擊與傷害條件、藥劑、護符與資源層數 | 21553 |
| 10998 | 強力下顎 (Strong Chin) | 獲得相當於已裝備頭盔的閃避值和護甲值中較低者的暈眩門檻 (Gain Stun Threshold equal to the lowest of Evasion and Armour on your Helmet)<br>增加25% 護甲值和閃避值〔套用數值〕 (25% increased Armour and Evasion Rating) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 21438, 61396, 62235 |
| 38342 | 麻木 (Stupefy) | 增加40%對目眩敵人的傷害〔套用數值〕 (40% increased Damage against Dazed Enemies) | 主題 暴擊與傷害條件 | 54545, 61718 |
| 8791 | 強健的盟友 (Sturdy Ally) | 盟友獲得你的力量 (Companions gain your Strength)<br>+15 力量 (+15 to Strength) | 主題 屬性與門檻、召喚、同伴、圖騰與變形 | 23961, 32096, 59647 |
| 32416 | 堅固金屬 (Sturdy Metal) | 來自已裝備身體護甲的護甲值增加80%〔套用數值〕 (80% increased Armour from Equipped Body Armour) | Warrior：堅固金屬 (Sturdy Metal)／來自已裝備身體護甲的護甲值增加80%〔套用數值〕 (80% increased Armour from Equipped Body Armour)<br>旗標 isSwitchable<br>主題 防禦、抗性與承傷 | 6529, 27726 |
| 57967 | 堅韌思維 (Sturdy Mind) | +30 最大魔力 (+30 to maximum Mana)<br>增加 14% 魔力回復率 (14% increased Mana Regeneration Rate) | 主題 生命與回復、魔力、精魂與成本 | 30834 |
| 60138 | 風格轉換 (Stylebender) | 擊中受異常狀態影響的敵人時，增加30%對其護甲值破壞〔套用數值〕 (Hits Break 30% increased Armour on targets with Ailments)<br>+10 力量 (+10 to Strength)<br>增加 25% 物理傷害 (25% increased Physical Damage) | 主題 屬性與門檻、防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 12169, 52695 |
| 44322 | Substitution〔繁中待核對〕 | You Recoup 10% of damage taken by your Shades as Life〔繁中待核對〕<br>Shades have 25% increased maximum Life〔繁中待核對〕 | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件、陷阱、擲彈、潛行與伏擊 | 18255, 26473 |
| 55193 | 欺詐面具 (Subterfuge Mask) | +1 to Evasion Rating per 1 Item Energy Shield on Equipped Helmet〔繁中待核對〕 | 主題 防禦、抗性與承傷 | 347, 10944 |
| 30392 | 救援 (Succour) | 40% increased Life Regeneration rate if you've used a Life Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、藥劑、護符與資源層數 | 13157, 28106, 41016 |
| 10398 | 突發升級 (Sudden Escalation) | 若你近期造成暴撃，施放速度增加8% (8% increased Cast Speed if you've dealt a Critical Hit Recently)<br>若你近期造成暴擊，法術傷害增加25%〔套用數值〕 (25% increased Spell Damage if you've dealt a Critical Hit Recently) | 主題 移動、攻速與施法速度、法術、元素與穿透、暴擊與傷害條件 | 26682, 56640 |
| 29372 | 突發暴怒 (Sudden Infuriation) | 擊中時有4% 機率不會獲得盛怒，而是獲得最大盛怒〔套用數值〕 (4% chance that if you would gain Rage on Hit, you instead gain up to your maximum Rage) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 7720, 53989 |
| 2511 | 崩裂 (Sundering) | Critical Hits Break 25% increased Armour〔繁中待核對〕<br>40% increased Critical Damage Bonus against Enemies with Fully Broken Armour〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 28722 |
| 29881 | 洶湧野獸 (Surging Beast) | 若你至少變形了8秒 (Gain Arcane Surge when you Shapeshift to Human form after)<br>在變形回人類型態時獲得秘能波動 (being Shapeshifted for at least 8 seconds) | 主題 召喚、同伴、圖騰與變形 | 25446, 63402 |
| 42065 | 湧動電流 (Surging Currents) | 傷害穿透15% 閃電抗性〔套用數值〕 (Damage Penetrates 15% Lightning Resistance)<br>+10 敏捷 (+10 to Dexterity) | 主題 屬性與門檻、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 30372, 37532 |
| 19391 | Sweeping Flame〔繁中待核對〕 | 傷害穿透 15% 火焰抗性 (Damage Penetrates 15% Fire Resistance)<br>+10 力量 (+10 to Strength) | 主題 屬性與門檻、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 40709, 56934 |
| 56806 | 快速阻斷 (Swift Blocking) | 增加12%格擋機率〔套用數值〕 (12% increased Block chance)<br>過去 10 秒內你每次格擋增加 1% 移動速度 (1% increased Movement Speed for each time you've Blocked in the past 10 seconds) | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 52836 |
| 32353 | 迅捷之爪 (Swift Claw) | 你變形期間，增加8%技能速度〔套用數值〕 (8% increased Skill Speed while Shapeshifted) | 主題 移動、攻速與施法速度、召喚、同伴、圖騰與變形 | 9037, 29126, 41180 |
| 56714 | 馭天 (Swift Flight) | 增加 15% 投射物速度 (15% increased Projectile Speed)<br>增加 20% 物理傷害 (20% increased Physical Damage) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 3652, 24888 |
| 65265 | 迅速打斷 (Swift Interruption) | 如果你近期成功招架，增加12%攻擊速度〔套用數值〕 (12% increased Attack Speed if you've successfully Parried Recently)<br>如果你近期成功招架，增加6%移動速度〔套用數值〕 (6% increased Movement Speed if you've successfully Parried Recently) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 3843, 17146, 31366 |
| 53367 | 衛道之符 (Symbol of Defiance) | Recover 8% of maximum Life when you place a Banner〔繁中待核對〕<br>Recover 8% of maximum Mana when you place a Banner〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本 | 10835, 12821, 20785, 65353 |
| 17825 | 戰術性撤退 (Tactical Retreat) | +0.5 metres to Dodge Roll distance while Surrounded〔繁中待核對〕<br>被包圍時增加10% 移動速度〔套用數值〕 (10% increased Movement Speed while Surrounded) | 主題 移動、攻速與施法速度 | 5681, 45585, 46931 |
| 22864 | 汙染打擊 (Tainted Strike) | 增加30%對流血敵人的暴擊傷害加成〔套用數值〕 (30% increased Critical Damage Bonus against Bleeding Enemies)<br>增加30%你以暴擊施加之非傷害型異常狀態的幅度〔套用數值〕 (30% increased Magnitude of Non-Damaging Ailments you inflict with Critical Hits) | 主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 23259, 57966 |
| 43396 | Tasalio's Torrent〔繁中待核對〕 | 50% reduced duration of Chill inflicted on you while you have a Totem〔繁中待核對〕<br>Gain 10% of Damage as Extra Cold Damage while you have a Totem〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 40550, 49192 |
| 40213 | 血味 (Taste for Blood) | 每個被擊殺的敵人，獲得 20 生命 (Gain 20 Life per enemy killed)<br>當你擊殺敵人時，有 2% 機率恢復全部生命 (2% chance to Recover all Life when you Kill an Enemy) | 主題 生命與回復 | 24481, 55846 |
| 48774 | 緊繃血肉 (Taut Flesh) | 20% 承受的物理傷害補償為生命〔套用數值〕 (20% of Physical Damage taken Recouped as Life) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 27492, 34367 |
| 18419 | Tawhoa's Cultivation〔繁中待核對〕 | 當你有圖騰時，每秒回復1% 最大生命〔套用數值〕 (Regenerate 1% of maximum Life per second while you have a Totem)<br>+1% to Maximum Elemental Resistances while you have a Totem〔繁中待核對〕<br>+10% to Cold Resistance while you have a Totem〔繁中待核對〕<br>+10% to Fire Resistance while you have a Totem〔繁中待核對〕<br>+10% to Lightning Resistance while you have a Totem〔繁中待核對〕 | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 11014, 16784, 23667 |
| 23557 | Tawhoa's Overgrowth〔繁中待核對〕 | Your Melee Totems can be Overgrown〔繁中待核對〕<br>〔繁中待核對〕<br>Skills used by Overgrown Totems have:〔繁中待核對〕<br>Fissures Branch an additional time〔繁中待核對〕<br>打擊造成擴散傷害 (Strikes deal Splash Damage)<br>Slams have 25% chance to cause an additional Aftershock〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 38377, 54503 |
| 10451 | Teachings of the Brotherhood〔繁中待核對〕 | -1 second to Energy Shield Recharge Delay when you enter Stealth〔繁中待核對〕<br>40% increased Mana Regeneration rate while in Stealth〔繁中待核對〕 | 解鎖資料 nodes={ [1]=20677 }<br>主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷、陷阱、擲彈、潛行與伏擊 | 12080, 35965, 40171 |
| 56156 | Tempered Chalice〔繁中待核對〕 | +8% 火焰抗性 (+8% to Fire Resistance)<br>增加15% 魔力藥劑充能獲取〔套用數值〕 (15% increased Mana Flask Charges gained)<br>Remove Ignite on you when you use a Mana Flask〔繁中待核對〕 | 主題 魔力、精魂與成本、防禦、抗性與承傷、法術、元素與穿透、中毒、流血與其他異常、藥劑、護符與資源層數 | 11946, 28735 |
| 18157 | 緩和防禦 (Tempered Defences) | 增加25%[Armour\|護甲值] (25% increased Armour)<br>+15% of Armour also applies to Elemental Damage〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 29447 |
| 8831 | 冶鍊之意 (Tempered Mind) | 增加15%完全破甲的效果〔套用數值〕 (15% increased effect of Fully Broken Armour)<br>+10 力量 (+10 to Strength)<br>增加 20% 物理傷害 (20% increased Physical Damage) | 主題 屬性與門檻、防禦、抗性與承傷、暴擊與傷害條件 | 14082 |
| 12412 | 時間專精 (Temporal Mastery) | 增加16% 冷卻恢復速度〔套用數值〕 (16% increased Cooldown Recovery Rate) | 主題 生命與回復、冷卻、範圍、持續時間與觸發 | 17796 |
| 25971 | 十重打擊 (Tenfold Attacks) | 增加 4% 攻擊速度 (4% increased Attack Speed)<br>若你近期被擊中，增加6%攻擊速度〔套用數值〕 (6% increased Attack Speed if you've been Hit Recently)<br>+10 力量 (+10 to Strength) | 主題 屬性與門檻、移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 44423, 50635 |
| 56666 | 奇術發動機 (Thaumaturgic Generator) | 賦予奇術活力 (Grants Thaumaturgical Dynamism) | — | — |
| 60267 | The Cup Runneth Over〔繁中待核對〕 | Mana Flask Effects are not removed when Unreserved Mana is Filled if used while on Low Mana〔繁中待核對〕<br>Mana Flasks gain 0.5 charges per Second while they have less than 10 charges〔繁中待核對〕 | 解鎖資料 nodes={ [1]=19195, [2]=4914, [3]=56156 }<br>主題 魔力、精魂與成本、藥劑、護符與資源層數 | 4914 |
| 7847 | 傳說公鹿 (The Fabled Stag) | 增加40% 耐力球、狂怒球、以及暴擊球的持續時間〔套用數值〕 (40% increased Endurance, Frenzy and Power Charge Duration)<br>+10 敏捷 (+10 to Dexterity)<br>技能有10% 的機率不會移除能量球，但依然會視為將其消耗〔套用數值〕 (Skills have 10% chance to not remove Charges but still count as consuming them) | 主題 屬性與門檻、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 19027, 40471 |
| 34543 | 狂暴熊 (The Frenzied Bear) | 25% increased Damage if you've consumed a Frenzy Charge in the past 8 seconds〔繁中待核對〕<br>5% increased Skill Speed if you've consumed a Frenzy Charge in the past 8 seconds〔繁中待核對〕<br>+10 力量 (+10 to Strength) | 主題 屬性與門檻、移動、攻速與施法速度、暴擊與傷害條件、召喚、同伴、圖騰與變形、藥劑、護符與資源層數 | 26932, 35689 |
| 54031 | 大野豬 (The Great Boar) | +1 to Stun Threshold per Dexterity〔繁中待核對〕<br>+1 Life per 4 Dexterity〔繁中待核對〕<br>+5 力量 (+5 to Strength) | 主題 屬性與門檻、生命與回復、防禦、抗性與承傷、中毒、流血與其他異常 | 37242 |
| 42078 | 守虛者 (The Hollowkeeper) | 減少在你身上的詛咒效果50%〔套用數值〕 (50% reduced effect of Curses on you)<br>減少35%你身上的非傷害型異常狀態效果〔套用數值〕 (35% reduced Effect of Non-Damaging Ailments on you) | 解鎖資料 nodes={ [1]=59657, [2]=49356 }<br>主題 中毒、流血與其他異常、詛咒、印記、捷與戰吼 | 59657 |
| 48734 | 嗥猿 (The Howling Primate) | 增加15%存在範圍的效果範圍〔套用數值〕 (15% increased Presence Area of Effect)<br>光環技能增加10% 幅度〔套用數值〕 (Aura Skills have 10% increased Magnitudes)<br>+10 智慧 (+10 to Intelligence) | 主題 屬性與門檻、冷卻、範圍、持續時間與觸發 | 12066, 17792 |
| 28542 | 熔岩者的禮物 (The Molten One's Gift) | +10% 火焰抗性 (+10% to Fire Resistance)<br>增加15%完全破甲的效果〔套用數值〕 (15% increased effect of Fully Broken Armour)<br>你造成的完全護甲破壞同時會增加承受的擊中火焰傷害 (Fully Broken Armour you inflict also increases Fire Damage Taken from Hits) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 43174, 62785 |
| 2745 | 高貴之狼 (The Noble Wolf) | 增加25%你對帶有印記敵人施加的異常狀態的幅度〔套用數值〕 (25% increased Magnitude of Ailments you inflict against Marked Enemies)<br>技能增加5% 精魂保留效率。〔套用數值〕 (5% increased Spirit Reservation Efficiency of Skills)<br>+10 敏捷 (+10 to Dexterity) | 主題 屬性與門檻、魔力、精魂與成本、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 6230, 18864, 54562 |
| 27176 | 內在力量 (The Power Within) | 若你近期有獲得一顆暴擊球，增加40%暴擊傷害加成〔套用數值〕 (40% increased Critical Damage Bonus if you've gained a Power Charge Recently) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 64643 |
| 21349 | 迅捷飛狐 (The Quick Fox) | 增加 3% 移動速度 (3% increased Movement Speed)<br>移動時增加20%偏斜率〔套用數值〕 (20% increased Deflection Rating while moving) | 主題 防禦、抗性與承傷、移動、攻速與施法速度 | 27017, 42593 |
| 45370 | 怒牛 (The Raging Ox) | 對你的擎中减少30% 暴擎傷害加成〔套用數值〕 (Hits against you have 30% reduced Critical Damage Bonus)<br>減少25% 你身上的異常狀態持續時間〔套用數值〕 (25% reduced duration of Ailments on you)<br>+10 力量 (+10 to Strength) | 主題 屬性與門檻、暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 34853 |
| 52971 | 靈魂經脈 (The Soul Meridian) | 獲得等同8% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 8% of Evasion Rating)<br>能量護盾開始充能速度加快8%〔套用數值〕 (8% faster start of Energy Shield Recharge)<br>增加10%魔力消耗效率〔套用數值〕 (10% increased Mana Cost Efficiency)<br>10% increased Reservation Efficiency of non-Minion Skills〔繁中待核對〕 | 主題 魔力、精魂與成本、防禦、抗性與承傷、召喚、同伴、圖騰與變形 | 21227, 22613, 25528 |
| 11774 | 春兔 (The Spring Hare) | 敵人擊中你的傷害有20% 機率視為[UnLucky\|帶來厄運]〔套用數值〕 (20% chance for Damage of Enemies Hitting you to be Unlucky)<br>擊中傷害有20% 機率帶有幸運〔套用數值〕 (20% chance for Damage with Hits to be Lucky) | 主題 暴擊與傷害條件 | 16088, 58513 |
| 22811 | 野貓 (The Wild Cat) | 獲得等同12% 閃避值的偏斜值〔套用數值〕 (Gain Deflection Rating equal to 12% of Evasion Rating)<br>移動時增加40% 閃避值〔套用數值〕 (40% increased Evasion Rating while moving)<br>+10 敏捷 (+10 to Dexterity) | 主題 屬性與門檻、防禦、抗性與承傷 | 3170, 23253 |
| 53185 | 冬鴞 (The Winter Owl) | 3% increased Evasion Rating per 10 Intelligence〔繁中待核對〕<br>獲得等同你智慧的命中值 (Gain Accuracy Rating equal to your Intelligence)<br>+10 智慧 (+10 to Intelligence) | 主題 屬性與門檻、防禦、抗性與承傷、攻擊、武器與投射物 | 18897, 60891 |
| 35849 | 動脈增厚 (Thickened Arteries) | 每秒回復 0.5% 生命 (Regenerate 0.5% of maximum Life per second)<br>靜止不動時增加 40% 的生命回復率 (40% increased Life Regeneration Rate while stationary) | 主題 生命與回復 | 12382, 54962 |
| 56893 | 樹叢守護 (Thicket Warding) | 當你使用護符時，有20% 機率不消耗充能〔套用數值〕 (20% chance for Charms you use to not consume Charges)<br>使用護符時恢復5% 魔力〔套用數值〕 (Recover 5% of maximum Mana when a Charm is used) | 主題 魔力、精魂與成本、藥劑、護符與資源層數 | 14001, 29049 |
| 19722 | 如履薄冰 (Thin Ice) | 增加 20% 冰凍累積 (20% increased Freeze Buildup)<br>對冰凍的敵人增加50% 擊中傷害〔套用數值〕 (50% increased Damage with Hits against Frozen Enemies) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 3128, 22713, 33221 |
| 59433 | 耐力渴求 (Thirst for Endurance) | 當你獲得一顆耐力球時，有25% 機率獲得一顆額外的耐力球〔套用數值〕 (25% chance when you gain an Endurance Charge to gain an additional Endurance Charge) | 主題 藥劑、護符與資源層數 | 11027, 60916 |
| 38532 | 暴擊渴求 (Thirst for Power) | 當你獲得一顆暴擊球時，有25% 機率獲得一顆額外的暴擊球〔套用數值〕 (25% chance when you gain a Power Charge to gain an additional Power Charge) | 主題 藥劑、護符與資源層數 | 13777, 31779 |
| 43711 | 荊棘之皮 (Thornhide) | +6% to Thorns Critical Hit Chance〔繁中待核對〕 | 主題 暴擊與傷害條件 | 5544 |
| 25711 | 戰鬥亢奮 (Thrill of Battle) | 被包圍時，增加20%攻擊速度〔套用數值〕 (20% increased Attack Speed while Surrounded) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 51974, 58038 |
| 15606 | 刺激戰鬥 (Thrill of the Fight) | Consuming Glory grants you 3% increased Attack damage per Glory consumed for 6 seconds, up to 60%〔繁中待核對〕 | 主題 攻擊、武器與投射物、暴擊與傷害條件、藥劑、護符與資源層數 | 40736, 41821 |
| 60034 | Thrill of the Hunt〔繁中待核對〕 | Recover 3% of maximum Life on Killing a Bleeding Enemy〔繁中待核對〕<br>Gain 3 Rage when you kill a Bleeding Enemy〔繁中待核對〕 | 主題 生命與回復、中毒、流血與其他異常、藥劑、護符與資源層數 | 15207, 22208 |
| 56265 | 割喉者 (Throatseeker) | 增加50%暴擊傷害加成〔套用數值〕 (50% increased Critical Damage Bonus)<br>減少20% 暴擊率〔套用數值〕 (20% reduced Critical Hit Chance) | 主題 暴擊與傷害條件 | 6891, 42802, 60362 |
| 53600 | Throne of Blades〔繁中待核對〕 | 35% increased Damage while at least 5 Buried Blades are in your Presence〔繁中待核對〕 | 主題 暴擊與傷害條件 | 2993, 12518, 32979 |
| 63585 | 雷擊 (Thunderstruck) | 增加50%對受感電的敵人的觸電累積〔套用數值〕 (50% increased Electrocute Buildup against Shocked Enemies)<br>增加50%對觸電敵人的感電機率〔套用數值〕 (50% increased Shock Chance against Electrocuted Enemies) | 主題 中毒、流血與其他異常 | 5564 |
| 42813 | 變革浪潮 (Tides of Change) | 增加 25% 技能效果持續時間 (25% increased Skill Effect Duration) | 主題 冷卻、範圍、持續時間與觸發 | 35787, 55491 |
| 24240 | 時間操縱 (Time Manipulation) | 你施加的減益效果增加 10% 緩速幅度 (Debuffs you inflict have 10% increased Slow Magnitude)<br>加速減益效果失效20%〔套用數值〕 (Debuffs on you expire 20% faster) | — | 11764, 26772, 41263 |
| 62732 | 泰坦決意 (Titan's Determination) | 增加25% 暈眩門檻〔套用數值〕 (25% increased Stun Threshold)<br>移動時增加 20% 的生命回復率 (20% increased Life Regeneration Rate while moving) | Warrior：泰坦決意 (Titan's Determination)／增加25% 暈眩門檻〔套用數值〕 (25% increased Stun Threshold)<br>移動時增加 20% 的生命回復率 (20% increased Life Regeneration Rate while moving)<br>旗標 isSwitchable<br>主題 生命與回復、防禦、抗性與承傷、中毒、流血與其他異常 | 18742, 49391, 64192 |
| 65160 | 泰坦 (Titanic) | 30% increased Stun Buildup〔繁中待核對〕<br>增加 30% 暈眩門檻 (30% increased Stun Threshold)<br>增加5% 力量〔套用數值〕 (5% increased Strength) | 主題 屬性與門檻、防禦、抗性與承傷、中毒、流血與其他異常 | 917, 44069 |
| 2843 | 容錯裝置 (Tolerant Equipment) | 增加15% 護甲值和閃避值〔套用數值〕 (15% increased Armour and Evasion Rating)<br>若裝備的頭盔的護甲高於閃避值，免疫流血 (Immune to Bleeding if Equipped Helmet has higher Armour than Evasion Rating)<br>若裝備的頭盔的閃避值高於護甲，免疫中毒 (Immune to Poison if Equipped Helmet has higher Evasion Rating than Armour) | 主題 防禦、抗性與承傷、中毒、流血與其他異常 | 36044, 61318, 61396, 62235 |
| 18357 | Torturer's Thrill〔繁中待核對〕 | 4% increased Impale Magnitude per Impale you have extracted in the past 8 seconds, up to 40%〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 32323, 36352 |
| 28482 | 散播火焰 (Total Incineration) | 增加 10% 敵人點燃持續時間 (10% increased Ignite Duration on Enemies)<br>增加25% 對被點燃敵人的擊中傷害〔套用數值〕 (25% increased Damage with Hits against Ignited Enemies) | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 19846, 53632, 54311 |
| 7782 | Touch of the Grave〔繁中待核對〕 | 物理法術擊中且暴擊時，會累積釘身 (Physical Spell Critical Hits build Pin) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 21984, 48805, 64996 |
| 27626 | 秘能之觸 (Touch the Arcane) | 增加你身上秘能波動40% 效果〔套用數值〕 (40% increased effect of Arcane Surge on you) | — | 15628, 54067 |
| 53823 | 高聳之盾 (Towering Shield) | 25% increased Chance to Block if you've Blocked a Hit with a Blocking Skill Recently〔繁中待核對〕<br>增加50%來自裝備盾牌的護甲、閃避與能量護盾〔套用數值〕 (50% increased Armour, Evasion and Energy Shield from Equipped Shield) | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 1214, 10508 |
| 261 | 劇毒泥漿 (Toxic Sludge) | 你造成的 中毒 對 被緩速的敵人增加40% 持續時間〔套用數值〕 (40% increased Duration of Poisons you inflict against Slowed Enemies) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 1073, 1205, 5048 |
| 2134 | 劇毒耐性 (Toxic Tolerance) | 免疫中毒 (Immune to Poison) | 主題 中毒、流血與其他異常 | 1723, 9703 |
| 52180 | 受訓偏斜 (Trained Deflection) | Prevent +6% of Damage from Deflected Hits〔繁中待核對〕 | 主題 防禦、抗性與承傷、暴擊與傷害條件 | 30736 |
| 57785 | 受訓哨戒塔 (Trained Turrets) | 增加 20% 圖騰持續時間 (20% increased Totem Duration)<br>增加30%砲塔暴擊傷害加成〔套用數值〕 (30% increased Ballista Critical Damage Bonus) | 主題 暴擊與傷害條件、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 23996, 31112, 56897 |
| 750 | 部落之怒 (Tribal Fury) | 打擊造成擴散傷害 (Strikes deal Splash Damage) | 主題 暴擊與傷害條件 | 6952 |
| 23221 | 花式射擊 (Trick Shot) | 投射物有15% 機率從地形額外連鎖一次〔套用數值〕 (Projectiles have 15% chance to Chain an additional time from terrain) | 主題 攻擊、武器與投射物 | 45331 |
| 7553 | 值得信賴的盟友 (Trusted Partner) | 增加20%盟友的最大生命〔套用數值〕 (Companions have 20% increased maximum Life)<br>擊中傷害的5% 會先由你的可傷害盟友承受〔套用數值〕 (5% of Damage from Hits is taken from your Damageable Companion's Life before you) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 15842, 43385, 44485 |
| 53131 | 圖克哈瑪之酒 (Tukohama's Brew) | 50% of Skill Mana costs Converted to Life Costs if you've used a Life Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 7060, 46665 |
| 52348 | Tukohama's Fury〔繁中待核對〕 | Gain 3 Rage when you summon a Totem〔繁中待核對〕<br>Every Rage also grants 1% increased Totem Damage〔繁中待核對〕<br>Every Rage also grants 1% increased Totem Stun Buildup〔繁中待核對〕 | 主題 暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形、藥劑、護符與資源層數 | 10474, 13171, 17745, 48121 |
| 35564 | 時光倒流 (Turn the Clock Back) | 增加 15% 法術傷害 (15% increased Spell Damage)<br>減少10%法術技能的投射物速度〔套用數值〕 (10% reduced Projectile Speed for Spell Skills) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 18121, 55041, 65310 |
| 2335 | 時光前推 (Turn the Clock Forward) | 增加 20% 法術傷害 (20% increased Spell Damage)<br>增加15%法術技能的投射物速度〔套用數值〕 (15% increased Projectile Speed for Spell Skills) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件 | 18121, 26135, 51565 |
| 1352 | 永不屈服 (Unbending) | 增加 3% 最大生命 (3% increased maximum Life)<br>10% increased Stun Threshold for each time you've been Hit by an Enemy Recently, up to 100%〔繁中待核對〕 | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件、中毒、流血與其他異常 | 21885, 53216 |
| 4579 | 無礙嚴寒 (Unbothering Cold) | +10% 冰冷抗性〔套用數值〕 (+10% to Cold Resistance)<br>+2% to Maximum Cold Resistance if you have at least 5 Blue Support Gems Socketed〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透 | 26061 |
| 64543 | 無縛之力 (Unbound Forces) | 敵人被冰緩的持續時間延長40%〔套用數值〕 (40% increased Chill Duration on Enemies)<br>感電持續時間增加40%〔套用數值〕 (40% increased Shock Duration)<br>增加25%你所施加之冰緩的幅度〔套用數值〕 (25% increased Magnitude of Chill you inflict)<br>你所施加之感電的幅度增加 25% (25% increased Magnitude of Shock you inflict) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 29370, 37304 |
| 13489 | 堅不可破 (Unbreakable) | 增加15%[Armour\|護甲值] (15% increased Armour)<br>50% reduced Armour Break taken〔繁中待核對〕<br>減少10%你身上的減益效果緩速程度〔套用數值〕 (10% reduced Slowing Potency of Debuffs on You) | 主題 防禦、抗性與承傷 | 675, 47517 |
| 38888 | 精準衝擊 (Unerring Impact) | 20% increased Accuracy Rating with Melee Weapons〔繁中待核對〕<br>+0.3 米近戰打擊距離 (+0.3 metres to Melee Strike Range) | 主題 攻擊、武器與投射物 | 9941, 39116 |
| 31189 | 出奇靈巧 (Unexpected Finesse) | 增加 20% 攻擊傷害 (20% increased Attack Damage)<br>移動時增加30% 命中值〔套用數值〕 (30% increased Accuracy Rating while moving) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 28863, 33974 |
| 10169 | 無束 (Unfettered) | 流血時，增加50% 護甲值〔套用數值〕 (50% increased Armour while Bleeding)<br>Unaffected by Bleeding〔繁中待核對〕<br>衝刺時增加10% 移動速度〔套用數值〕 (10% increased Movement Speed while Sprinting) | 主題 防禦、抗性與承傷、移動、攻速與施法速度、中毒、流血與其他異常 | — |
| 8881 | 嚴苛 (Unforgiving) | +4 to Maximum Rage〔繁中待核對〕<br>失去固有的盛怒比平常慢 20% (Inherent loss of Rage is 20% slower) | 主題 藥劑、護符與資源層數 | 18004 |
| 32543 | 暢通無阻 (Unhindered) | 減少20%你身上的減益效果緩速程度〔套用數值〕 (20% reduced Slowing Potency of Debuffs on You)<br>在移動時使用技能會減少 6% 移動速度懲罰 (6% reduced Movement Speed Penalty from using Skills while moving) | 主題 移動、攻速與施法速度 | 60899, 64637 |
| 51394 | 暢通無阻 (Unimpeded) | 減少24%你身上的減益效果緩速程度〔套用數值〕 (24% reduced Slowing Potency of Debuffs on You) | — | 29993, 31388, 58953 |
| 20008 | 釋放火焰 (Unleash Fire) | 增加75%投射物對沉重暈眩敵人造成的傷害〔套用數值〕 (Projectiles deal 75% increased Damage against Heavy Stunned Enemies) | 主題 攻擊、武器與投射物、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 42961, 58884, 63679 |
| 16615 | 不動克雷肯 (Unmoving Craiceann) | 靜止時增加 30% 護甲 (30% increased Armour while stationary)<br>靜止不動時增加 30% 的生命回復率 (30% increased Life Regeneration Rate while stationary) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復、防禦、抗性與承傷 | 10713, 18713 |
| 4547 | 超然韌性 (Unnatural Resilience) | +3% 全部元素抗性 (+3% to all Elemental Resistances)<br>+2% to Maximum Fire Resistance if you have at least 5 Red Support Gems Socketed〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透 | 2946, 41414 |
| 58197 | 不滅之鐵 (Unquenchable Iron) | 獲得18% 物理傷害的閃電傷害〔套用數值〕 (Gain 18% of Physical Damage as Extra Lightning Damage) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透、暴擊與傷害條件 | 35980, 42762, 50142 |
| 51602 | 隱蔽 (Unsight) | 你對敵人施加印記時，其周圍的敵人會被致盲 (Enemies near Enemies you Mark are Blinded)<br>被你施加印記的敵人無法造成暴擊 (Enemies you Mark cannot deal Critical Hits) | 主題 暴擊與傷害條件、詛咒、印記、捷與戰吼 | 23305 |
| 33585 | 不可言喻的連結 (Unspoken Bond) | Companions have +30% to Chaos Resistance〔繁中待核對〕<br>Companions have +30% to all Elemental Resistances〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 24889, 63246 |
| 33978 | 無阻屏障 (Unstoppable Barrier) | 增加10%格擋機率〔套用數值〕 (10% increased Block chance)<br>減少15%你身上的減益效果緩速程度〔套用數值〕 (15% reduced Slowing Potency of Debuffs on You) | 主題 防禦、抗性與承傷 | 30390, 31609, 62581 |
| 10774 | 屹立不搖 (Unyielding) | 若你近期被擊中，增加15%攻擊速度〔套用數值〕 (15% increased Attack Speed if you've been Hit Recently)<br>減少8%你身上的減益效果緩速程度〔套用數值〕 (8% reduced Slowing Potency of Debuffs on You) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 35863, 59367 |
| 1169 | 緊急呼喚 (Urgent Call) | 當你使用戰吼，恢復2% 最大生命和魔力〔套用數值〕 (Recover 2% of maximum Life and Mana when you use a Warcry)<br>增加24% 戰吼施放速度〔套用數值〕 (24% increased Warcry Speed)<br>增加18% 戰吼冷卻時間恢復率〔套用數值〕 (18% increased Warcry Cooldown Recovery Rate) | 主題 生命與回復、魔力、精魂與成本、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 9750, 25031, 39047, 63813 |
| 17303 | 實用軍械 (Utility Ordnance) | 增加40%擲彈技能冷卻時間恢復率〔套用數值〕 (40% increased Cooldown Recovery Rate for Grenade Skills)<br>減少80%擲彈傷害〔套用數值〕 (80% reduced Grenade Damage) | 主題 生命與回復、暴擊與傷害條件、冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 1121, 17026, 53895 |
| 41033 | 至高奉獻 (Utmost Offering) | 近期創造的奉獻不會受到傷害 (Offerings cannot be damaged if they have been created Recently) | 主題 暴擊與傷害條件 | 41654, 47821, 55872 |
| 19249 | Valako's Tempest〔繁中待核對〕 | Gain 10% of Damage as Extra Lightning Damage while you have a Totem〔繁中待核對〕<br>50% reduced duration of Shock inflicted on you while you have a Totem〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形、冷卻、範圍、持續時間與觸發 | 2174, 33209, 40550 |
| 3896 | 谷地棲息者 (Vale Dweller) | 流血時，增加50% 護甲值〔套用數值〕 (50% increased Armour while Bleeding)<br>減少50%你身上的流血幅度〔套用數值〕 (50% reduced Magnitude of Bleeding on You) | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷、中毒、流血與其他異常 | 23708, 56320 |
| 12750 | 谷地庇護 (Vale Shelter) | [Charm\|護符]每秒獲得0.2充能〔套用數值〕 (Charms gain 0.2 charges per Second) | 主題 藥劑、護符與資源層數 | 48135 |
| 49467 | Vampiric Embrace〔繁中待核對〕 | You have Onslaught while at maximum Satiated〔繁中待核對〕 | — | 28096, 36719, 38489 |
| 52880 | Vampiric Transfusion〔繁中待核對〕 | 每秒回復 1% 生命 (Regenerate 1% of maximum Life per second)<br>Remove Corrupted Blood equal to 2% of your maximum Life per second〔繁中待核對〕 | 主題 生命與回復 | 9706, 29453, 38679 |
| 40904 | Vastiri Storm〔繁中待核對〕 | Sand Disks have 20% increased Area of Effect〔繁中待核對〕<br>30% reduced Sand Disk Travel Distance〔繁中待核對〕<br>增加 10% 物理傷害 (10% increased Physical Damage) | 主題 移動、攻速與施法速度、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 23715, 38745 |
| 36776 | Veil Beyond Death〔繁中待核對〕 | Your Shades are Spectral〔繁中待核對〕 | 主題 陷阱、擲彈、潛行與伏擊 | 7949, 17236, 44896 |
| 17762 | 復仇 (Vengeance) | 荊棘傷害的10% 轉化為生命偷取〔套用數值〕 (10% of Thorns Damage Leeched as Life) | 主題 生命與回復、暴擊與傷害條件 | 2964, 28476 |
| 54937 | 復仇之怒 (Vengeful Fury) | 被敵人擊中時獲得5層盛怒〔套用數值〕 (Gain 5 Rage when Hit by an Enemy)<br>每層盛怒增加 1% 護甲 (Every Rage also grants 1% increased Armour) | 主題 防禦、抗性與承傷、暴擊與傷害條件、藥劑、護符與資源層數 | 9106 |
| 4238 | 萬用武器 (Versatile Arms) | 單手近戰武器增加6% 攻擊速度〔套用數值〕 (6% increased Attack Speed with One Handed Melee Weapons)<br>單手近戰武器增加15% 命中值〔套用數值〕 (15% increased Accuracy Rating with One Handed Melee Weapons)<br>+10 力量和敏捷 (+10 to Strength and Dexterity) | 主題 屬性與門檻、移動、攻速與施法速度、攻擊、武器與投射物 | 46688, 60173 |
| 6475 | Vial of Blood〔繁中待核對〕 | 30% increased amount of Life Leeched if you've used a Life Flask in the past 8 seconds〔繁中待核對〕 | 主題 生命與回復、藥劑、護符與資源層數 | 16358, 22247, 27603 |
| 22247 | Vial of Tainted Blood〔繁中待核對〕 | Your next Strike Skill is Vampirically Boosted after using a Life Flask〔繁中待核對〕 | 解鎖資料 nodes={ [1]=8827, [2]=6475 }<br>主題 生命與回復、攻擊、武器與投射物、藥劑、護符與資源層數 | 6475, 8827 |
| 65193 | 狠毒 (Viciousness) | 3% increased Attack Speed per Enemy within 2 metres〔繁中待核對〕<br>+10 敏捷 (+10 to Dexterity) | 主題 屬性與門檻、移動、攻速與施法速度、攻擊、武器與投射物 | 10245, 37414, 48714 |
| 22967 | 警覺 (Vigilance) | 增加12%格擋機率〔套用數值〕 (12% increased Block chance)<br>你格擋時獲得10生命〔套用數值〕 (10 Life gained when you Block)<br>+2% to maximum Block chance〔繁中待核對〕 | 主題 生命與回復、防禦、抗性與承傷 | 12817, 38921, 49198 |
| 63739 | 蓬勃痕跡 (Vigorous Remnants) | Regenerate 2% of maximum Life per second if you have collected a Remnant Recently〔繁中待核對〕 | 主題 生命與回復、暴擊與傷害條件、藥劑、護符與資源層數 | 17216, 37593 |
| 36507 | 惡毒療癒 (Vile Mending) | 召喚物增加 20% 最大生命 (Minions have 20% increased maximum Life)<br>召喚物每秒回復3%生命〔套用數值〕 (Minions Regenerate 3% of maximum Life per second)<br>召喚物有 +13% 混沌抗性 (Minions have +13% to Chaos Resistance) | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、召喚、同伴、圖騰與變形 | 54632, 60313 |
| 30695 | 惡性創傷 (Vile Wounds) | 增加33%對受異常狀態影響的敵人的擊中傷害〔套用數值〕 (33% increased Damage with Hits against Enemies affected by Ailments) | Huntress：鷹眼 (Eagle Eye)／+30 命中值 (+30 to Accuracy Rating)<br>增加10%命中值〔套用數值〕 (10% increased Accuracy Rating)<br>旗標 isSwitchable<br>主題 攻擊、武器與投射物、暴擊與傷害條件、中毒、流血與其他異常 | 13783, 19808, 56472 |
| 27512 | Viridi's Boon〔繁中待核對〕 | Gain Onslaught when you use a Flask〔繁中待核對〕<br>Remove Poison on you when you use a Life Flask〔繁中待核對〕 | 解鎖資料 nodes={ [1]=28272, [2]=1594 }<br>主題 生命與回復、中毒、流血與其他異常、藥劑、護符與資源層數 | 1594, 28272, 56571 |
| 24344 | Viridi's Will〔繁中待核對〕 | Skills that have consumed a Frenzy Charge Gain 15% of Damage as Extra Lightning Damage〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、藥劑、護符與資源層數 | 47939, 48549 |
| 31755 | Vivisection〔繁中待核對〕 | You can apply +5 Maximum Impales on targets〔繁中待核對〕 | — | 18286, 50290 |
| 31373 | 聲音賦予 (Vocal Empowerment) | 戰吼強化額外 1 次攻擊 (Warcries Empower an additional Attack) | 主題 攻擊、武器與投射物、詛咒、印記、捷與戰吼 | 47173, 50561 |
| 3492 | 虛空 (Void) | 增加29%混沌傷害〔套用數值〕 (29% increased Chaos Damage)<br>Enemies you Curse have -3% to Chaos Resistance〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件、詛咒、印記、捷與戰吼 | 19112, 60313 |
| 11037 | 易爆催化劑 (Volatile Catalyst) | 增加 8% 範圍效果 (8% increased Area of Effect)<br>增加10% 冷卻恢復速度〔套用數值〕 (10% increased Cooldown Recovery Rate) | Duelist：Combatant〔繁中待核對〕／持盾時攻擊技能增加 20% 傷害 (Attack Skills deal 20% increased Damage while holding a Shield)<br>增加15%受招架減益效果的幅度〔套用數值〕 (15% increased Parried Debuff Magnitude)<br>增加15%受招架減益效果持續時間〔套用數值〕 (15% increased Parried Debuff Duration)<br>Mercenary：易爆催化劑 (Volatile Catalyst)／增加 8% 範圍效果 (8% increased Area of Effect)<br>增加10% 冷卻恢復速度〔套用數值〕 (10% increased Cooldown Recovery Rate)<br>旗標 isSwitchable<br>主題 生命與回復、攻擊、武器與投射物、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 1477, 14572, 57039 |
| 17882 | 易爆擲彈 (Volatile Grenades) | 減少25%擲彈引爆時間〔套用數值〕 (25% reduced Grenade Detonation Time) | 主題 冷卻、範圍、持續時間與觸發、陷阱、擲彈、潛行與伏擊 | 36495, 48856 |
| 11366 | 火山皮膚 (Volcanic Skin) | 獲得相當於傷害 8% 的额外火焰傷害 (Gain 8% of Damage as Extra Fire Damage)<br>+20% 火焰抗性〔套用數值〕 (+20% to Fire Resistance) | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 558, 33631, 34927 |
| 31955 | 福爾的守護 (Voll's Protection) | +15% of Armour also applies to Elemental Damage〔繁中待核對〕<br>提前 10% 開始充能能量護盾 (10% faster start of Energy Shield Recharge)<br>增加10%格擋機率〔套用數值〕 (10% increased Block chance)<br>你格擋時獲得10能量護盾〔套用數值〕 (Gain 10 Energy Shield when you Block)<br>你格擋時恢復10生命〔套用數值〕 (Recover 10 Life when you Block) | 主題 生命與回復、防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 37641, 51672 |
| 46060 | 貪婪 (Voracious) | 偷取時增加 15% 攻擊速度 (15% increased Attack Speed while Leeching) | 主題 移動、攻速與施法速度、攻擊、武器與投射物 | 7488, 29270, 29788 |
| 27303 | 卑鄙手段 (Vulgar Methods) | 減少 10% 最大魔力 (10% reduced maximum Mana)<br>增加35%你以暴擊施加之非傷害型異常狀態的幅度〔套用數值〕 (35% increased Magnitude of Non-Damaging Ailments you inflict with Critical Hits)<br>+15 力量 (+15 to Strength) | 主題 屬性與門檻、魔力、精魂與成本、暴擊與傷害條件、中毒、流血與其他異常 | 16861, 43142 |
| 25211 | 衰退阻礙 (Waning Hindrances) | 加速減益效果失效25%〔套用數值〕 (Debuffs on you expire 25% faster) | — | 3355, 11330 |
| 31925 | 守護神器 (Warding Fetish) | 你身上每有一個詛咒，增加30%傷害〔套用數值〕 (30% increased Damage per Curse on you)<br>減少在你身上的詛咒效果30%〔套用數值〕 (30% reduced effect of Curses on you)<br>來自自已装備法器的能量護盾增加 60% (60% increased Energy Shield from Equipped Focus) | 主題 防禦、抗性與承傷、暴擊與傷害條件、詛咒、印記、捷與戰吼 | 36474, 38596 |
| 47418 | 守護藥劑 (Warding Potions) | 魔力藥劑充能使用減少 10% (10% reduced Flask Charges used from Mana Flasks)<br>Remove a Curse on you when you use a Mana Flask〔繁中待核對〕 | 主題 魔力、精魂與成本、藥劑、護符與資源層數、詛咒、印記、捷與戰吼 | 10738, 23839, 48974 |
| 53187 | 總督軍暴徒 (Warlord Berserker) | 減少40%存在範圍的效果範圍〔套用數值〕 (40% reduced Presence Area of Effect)<br>如果你近期獲得盛怒，你存在中的友方每秒獲得5盛怒〔套用數值〕 (Allies in your Presence Regenerate 5 Rage per second if you have gained Rage Recently) | 主題 暴擊與傷害條件、藥劑、護符與資源層數、冷卻、範圍、持續時間與觸發 | 35011, 45215, 57775 |
| 14761 | 總督軍領袖 (Warlord Leader) | 增加40%處於你存在範圍中的友方所造成的傷害〔套用數值〕 (Allies in your Presence deal 40% increased Damage)<br>增加40%存在範圍的效果範圍〔套用數值〕 (40% increased Presence Area of Effect) | 主題 暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 45215, 45586, 57775 |
| 12998 | 暖心 (Warm the Heart) | 增加60%冰凍門檻〔套用數值〕 (60% increased Freeze Threshold)<br>減少25% 你被冰凍的持續時間〔套用數值〕 (25% reduced Freeze Duration on you) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 28623, 30463, 58971 |
| 64650 | 警覺躲避 (Wary Dodging) | 若你近期沒被擊中，則不會被暈眩 (Cannot be Light Stunned if you haven't been Hit Recently) | 主題 暴擊與傷害條件、中毒、流血與其他異常 | 30210, 35058 |
| 51213 | 虛耗 (Wasting) | 增加15%敵人身上的傷害型異常狀態持續時間〔套用數值〕 (15% increased Duration of Damaging Ailments on Enemies)<br>增加30%對受異常狀態影響的敵人的擊中傷害〔套用數值〕 (30% increased Damage with Hits against Enemies affected by Ailments) | 主題 暴擊與傷害條件、中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 1773, 64747 |
| 61444 | 懸念 (Wasting Casts) | 擊中受阻礙敵人時，增加25%造成的傷害〔套用數值〕 (25% increased Damage with Hits against Hindered Enemies)<br>法術擊中時有15% 機率阻礙敵人〔套用數值〕 (15% chance to Hinder Enemies on Hit with Spells) | 主題 暴擊與傷害條件 | 15180, 17411, 34096 |
| 51509 | 生命之水 (Waters of Life) | 當你使用魔力藥劑，恢復3% 最大生命〔套用數值〕 (Recover 3% of maximum Life when you use a Mana Flask)<br>魔力藥劑每秒獲得0.25充能〔套用數值〕 (Mana Flasks gain 0.25 charges per Second) | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 9393, 35848 |
| 26363 | Weary Traveller〔繁中待核對〕 | 增加25%藥劑的生命恢復〔套用數值〕 (25% increased Life Recovery from Flasks)<br>20% increased Deflection Rating if you've used a Life Flask in the past 8 seconds〔繁中待核對〕<br>生命藥劑每秒獲得0.25充能〔套用數值〕 (Life Flasks gain 0.25 charges per Second) | 主題 生命與回復、防禦、抗性與承傷、藥劑、護符與資源層數 | 45709, 49291, 59356 |
| 58198 | 力量之井 (Well of Power) | 20% increased Critical Damage Bonus if you've consumed a Power Charge in the past 8 seconds〔繁中待核對〕<br>你消耗暴擊球時，回復3%的最大魔力〔套用數值〕 (Recover 3% of maximum Mana when you consume a Power Charge) | 主題 魔力、精魂與成本、暴擊與傷害條件、藥劑、護符與資源層數 | 26863 |
| 2021 | 泉源 (Wellspring) | 增加40%藥劑的魔力恢復〔套用數值〕 (40% increased Mana Recovery from Flasks)<br>30% of Mana Recovery from Flasks also applies to Life〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、藥劑、護符與資源層數 | 17687, 25857, 27422 |
| 37514 | 迴旋擊 (Whirling Assault) | 增加8%細杖攻擊速度〔套用數值〕 (8% increased Attack Speed with Quarterstaves)<br>以細杖造成暴擊時，擊退敵人 (Knocks Back Enemies if you get a Critical Hit with a Quarterstaff) | 主題 移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 4536, 4853, 32442, 64700 |
| 11178 | 迴旋猛攻 (Whirling Onslaught) | 以斧造成最後一擊時，有50% 機率獲得猛攻〔套用數值〕 (50% chance to gain Onslaught on Killing Blow with Axes) | — | 24224, 39448, 45990 |
| 21877 | Whispers from the Dark〔繁中待核對〕 | Enemies within 2 metres of your Shades are Haunted〔繁中待核對〕 | 主題 陷阱、擲彈、潛行與伏擊 | 6238, 18917, 64340 |
| 46384 | 廣域壁壘 (Wide Barrier) | 減少20%護甲值〔套用數值〕 (20% reduced Armour)<br>增加30%格擋機率〔套用數值〕 (30% increased Block chance) | 主題 防禦、抗性與承傷 | 18746, 50510, 58138 |
| 7809 | 狂野風暴 (Wild Storm) | 獲得相當於傷害4% 的額外閃電傷害〔套用數值〕 (Gain 4% of Damage as Extra Lightning Damage)<br>獲得相當於傷害4% 的額外冰冷傷害〔套用數值〕 (Gain 4% of Damage as Extra Cold Damage)<br>+10 敏捷 (+10 to Dexterity) | 主題 屬性與門檻、法術、元素與穿透、暴擊與傷害條件 | 60483 |
| 44373 | 枯萎 (Wither Away) | 未受凋零影響的敵人進入你的存在範圍時，會受到凋零影響，持續8秒〔套用數值〕 (Unwithered enemies are Withered for 8 seconds when they enter your Presence)<br>增加20%凋零幅度〔套用數值〕 (20% increased Withered Magnitude) | — | 10058, 35380 |
| 57921 | Wolf's Claw〔繁中待核對〕 | 如果你近期變形成動物型態，增加40%攻擊傷害〔套用數值〕 (40% increased Attack Damage if you have Shapeshifted to an Animal form Recently) | 主題 攻擊、武器與投射物、暴擊與傷害條件、召喚、同伴、圖騰與變形 | 23879, 37509 |
| 62803 | 木林祝福 (Woodland Aspect) | 增加25%對你生效的護符效果〔套用數值〕 (Charms applied to you have 25% increased Effect) | 主題 藥劑、護符與資源層數 | 25029, 38497, 48462 |
| 30132 | 纏繞箭袋 (Wrapped Quiver) | 增加20%從已裝備箭袋獲得的加成〔套用數值〕 (20% increased bonuses gained from Equipped Quiver) | — | 49130, 54631, 58416 |
| 35417 | 飛龍之息 (Wyvern's Breath) | 40% increased Elemental Ailment Application if you have Shapeshifted to an Animal form Recently〔繁中待核對〕 | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常、召喚、同伴、圖騰與變形 | 16506, 23879, 28770 |
| 50485 | 區域控制 (Zone of Control) | 增加20%詛咒效果範圍〔套用數值〕 (20% increased Area of Effect of Curses)<br>增加10% 詛咒幅度〔套用數值〕 (10% increased Curse Magnitudes)<br>你詛咒的敵人受到阻礙，減少15% 移動速度〔套用數值〕 (Enemies you Curse are Hindered, with 15% reduced Movement Speed) | 主題 移動、攻速與施法速度、詛咒、印記、捷與戰吼、冷卻、範圍、持續時間與觸發 | 22959, 28229 |

## 珠寶插槽（66）

| 節點 ID | 名稱 | 詞綴 | 昇華／選項／附註 | 相鄰節點 ID |
| --- | --- | --- | --- | --- |
| 344 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 34617, 64770 |
| 2491 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 37963, 38564, 46565 |
| 6230 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 2745, 52257 |
| 7960 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 5728, 23940, 58138 |
| 11753 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 42981, 52684 |
| 13511 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 24087 |
| 15438 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 26107 |
| 15484 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 9908 |
| 16878 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 17885, 19794 |
| 17820 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 52764, 55672 |
| 19598 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 7720, 14205 |
| 20785 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 4661, 53367, 55483 |
| 21984 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 7782 |
| 22613 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 32399, 52971 |
| 23788 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 3775, 11153 |
| 24912 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 10048, 45599 |
| 25809 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 13724 |
| 25970 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 31326, 54911 |
| 26196 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 41747, 43443 |
| 26725 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 12276, 52829 |
| 27860 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 28408, 28892 |
| 28475 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 10315, 31129 |
| 28544 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 8483, 55180 |
| 29123 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 229, 12851 |
| 31683 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 12611 |
| 32671 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 34300 |
| 32763 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 19955, 47270 |
| 33631 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 11366 |
| 33989 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 63759 |
| 34483 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 11094, 48462 |
| 36044 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 2843 |
| 36130 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 1506, 54425 |
| 36578 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 31112 |
| 36634 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 11526, 60764 |
| 38296 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 45709, 48974 |
| 38615 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 16820, 28267, 55450 |
| 39047 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 1169, 40926 |
| 40415 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 5660, 48014 |
| 41263 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 24240, 62427 |
| 42747 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 4423, 62001 |
| 42961 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 20008, 45013 |
| 45196 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 10500, 26479, 45751 |
| 46882 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 13895, 61112 |
| 47055 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 32438 |
| 48768 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 23685 |
| 50864 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 16499, 18856 |
| 51396 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 326, 9444, 59694 |
| 53779 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 23105, 25362, 28963 |
| 54127 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 7062, 30082, 31763 |
| 54258 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 39448, 52300 |
| 55190 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 4331, 5410 |
| 57242 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 37509, 52993 |
| 58953 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 48121, 51394 |
| 59740 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 9290, 47709 |
| 60028 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 71, 27900 |
| 60234 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 11645, 43077 |
| 60735 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 33838, 61104 |
| 61419 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 26905 |
| 61834 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 63659 |
| 63132 | 珠寶插槽 (Jewel Socket) | — | 主題 掉落、珠寶與天賦結構 | 35688, 45278 |
| 3367 | Sinister Jewel Socket〔繁中待核對〕 | — | 旗標 sinister<br>主題 掉落、珠寶與天賦結構 | — |
| 23960 | Sinister Jewel Socket〔繁中待核對〕 | — | 旗標 sinister<br>主題 掉落、珠寶與天賦結構 | — |
| 26178 | Sinister Jewel Socket〔繁中待核對〕 | — | 旗標 sinister<br>主題 掉落、珠寶與天賦結構 | — |
| 39087 | Sinister Jewel Socket〔繁中待核對〕 | — | 旗標 sinister<br>主題 掉落、珠寶與天賦結構 | — |
| 62152 | Sinister Jewel Socket〔繁中待核對〕 | — | 旗標 sinister<br>主題 掉落、珠寶與天賦結構 | — |
| 11184 | 澤洛克之贈 (Zarokh's Gift) | Sinister Jewel Socket〔繁中待核對〕 | 旗標 sinister<br>主題 掉落、珠寶與天賦結構 | — |

## 純圖示（435）

| 節點 ID | 名稱 | 詞綴 | 昇華／選項／附註 | 相鄰節點 ID |
| --- | --- | --- | --- | --- |
| 63710 | （無名稱） | — | — | 665 |
| 2461 | 命中專精 (Accuracy Mastery) | — | 主題 攻擊、武器與投射物 | 44605 |
| 26148 | 命中專精 (Accuracy Mastery) | — | 主題 攻擊、武器與投射物 | 42070 |
| 42533 | 命中專精 (Accuracy Mastery) | — | 主題 攻擊、武器與投射物 | 4709, 35477 |
| 58302 | 命中專精 (Accuracy Mastery) | — | 主題 攻擊、武器與投射物 | 5780 |
| 2074 | 護甲和能量護盾精通 (Armour and Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 31724 |
| 18713 | 護甲和能量護盾精通 (Armour and Energy Shield Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷 | 16615, 16947 |
| 30393 | 護甲和能量護盾精通 (Armour and Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 15825, 58894 |
| 37641 | 護甲和能量護盾精通 (Armour and Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 31955, 50062 |
| 55843 | 護甲和能量護盾精通 (Armour and Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 18959 |
| 58138 | 護甲和能量護盾精通 (Armour and Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 5728, 6133, 7960, 10681, 23940, 46384 |
| 62948 | 護甲和能量護盾精通 (Armour and Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 34617, 64770 |
| 19750 | 護甲和閃避專精 (Armour and Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 17150, 51446 |
| 37434 | 護甲和閃避專精 (Armour and Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 9535, 50239, 51850, 61309 |
| 57320 | 護甲和閃避專精 (Armour and Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 53853 |
| 60116 | 護甲和閃避專精 (Armour and Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 35743, 62237 |
| 62235 | 護甲和閃避專精 (Armour and Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 2843, 9736, 10998 |
| 47517 | 護甲精通 (Armour Mastery) | — | 主題 防禦、抗性與承傷 | 13489 |
| 48717 | 護甲精通 (Armour Mastery) | — | 主題 防禦、抗性與承傷 | 22626, 51129 |
| 52462 | 護甲精通 (Armour Mastery) | — | 主題 防禦、抗性與承傷 | 17029, 27950 |
| 54340 | 護甲精通 (Armour Mastery) | — | 主題 防禦、抗性與承傷 | 372 |
| 56320 | 護甲精通 (Armour Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 防禦、抗性與承傷 | 3896 |
| 58855 | 護甲精通 (Armour Mastery) | — | 主題 防禦、抗性與承傷 | 4985, 53527, 64525 |
| 64683 | 護甲精通 (Armour Mastery) | — | 主題 防禦、抗性與承傷 | 7721 |
| 32877 | Attack Area Mastery〔繁中待核對〕 | — | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 25361, 39911 |
| 33904 | Attack Area Mastery〔繁中待核對〕 | — | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 1420 |
| 50877 | Attack Area Mastery〔繁中待核對〕 | — | 主題 攻擊、武器與投射物、冷卻、範圍、持續時間與觸發 | 44573 |
| 259 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 13524 |
| 1416 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 36931 |
| 1514 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 29527 |
| 5407 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 56910 |
| 8556 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 20397, 26356, 35739 |
| 8606 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 19442 |
| 8629 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 10602, 46696 |
| 10245 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 34308, 65193 |
| 14923 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 5710 |
| 15270 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 36085, 37742, 53150 |
| 19074 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 7604, 17372 |
| 23013 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 7163 |
| 23105 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 25362, 28963, 53779 |
| 24855 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 39347, 48014 |
| 24888 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 45777, 56714 |
| 28863 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 31189, 37872 |
| 33590 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 4331, 5410 |
| 33604 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 48006 |
| 40395 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 9323 |
| 41298 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 41580 |
| 41821 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 15606, 63031 |
| 44423 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 25971, 56453 |
| 48544 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 40166 |
| 49111 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 32071, 57379 |
| 50616 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 18496, 18505 |
| 51812 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 4673 |
| 52875 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 56959 |
| 53696 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 7449, 46874, 50884 |
| 55348 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 23227, 49618 |
| 56595 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 56997 |
| 59355 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 20916 |
| 62023 | 攻擊專精 (Attack Mastery) | — | 主題 攻擊、武器與投射物 | 16626, 64443 |
| 4492 | 能力專精 (Attributes Mastery) | — | 主題 屬性與門檻 | 16618, 57047 |
| 12786 | 光環專精 (Aura Mastery) | — | — | 5777, 18465, 64299 |
| 16114 | 光環專精 (Aura Mastery) | — | — | 54814 |
| 46421 | 光環專精 (Aura Mastery) | — | — | 65243 |
| 52038 | 光環專精 (Aura Mastery) | — | — | 35918, 43854 |
| 57775 | 光環專精 (Aura Mastery) | — | — | 14761, 53187 |
| 24224 | 斧專精 (Axe Mastery) | — | 主題 攻擊、武器與投射物 | 11178, 62439 |
| 65353 | 鬥旗專精 (Banner Mastery) | — | — | 4661, 53367 |
| 38474 | 流血精通 (Bleed Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 中毒、流血與其他異常 | 60014 |
| 21397 | 流血專精 (Bleeding Mastery) | — | 主題 中毒、流血與其他異常 | 19183, 63086 |
| 29065 | 流血專精 (Bleeding Mastery) | — | 主題 中毒、流血與其他異常 | 22817, 42714 |
| 38679 | 流血專精 (Bleeding Mastery) | — | 主題 中毒、流血與其他異常 | 52880, 55958 |
| 43601 | 流血專精 (Bleeding Mastery) | — | 主題 中毒、流血與其他異常 | 6655, 33216 |
| 34401 | 致盲專精 (Blind Mastery) | — | — | 58426 |
| 38568 | 致盲專精 (Blind Mastery) | — | — | 38459 |
| 59501 | 致盲專精 (Blind Mastery) | — | — | 25619, 42354 |
| 16088 | 格擋專精 (Block Mastery) | — | 主題 防禦、抗性與承傷 | 11774 |
| 38921 | 格擋專精 (Block Mastery) | — | 主題 防禦、抗性與承傷 | 22967 |
| 49391 | 格擋專精 (Block Mastery) | — | 主題 防禦、抗性與承傷 | 62732, 64327 |
| 62581 | 格擋專精 (Block Mastery) | — | 主題 防禦、抗性與承傷 | 33978 |
| 58058 | 弓類專精 (Bow Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 攻擊、武器與投射物 | 17894 |
| 21324 | 輕盾專精 (Buckler Mastery) | — | — | 15030, 64851 |
| 42593 | 輕盾專精 (Buckler Mastery) | — | — | 21349 |
| 50146 | 輕盾專精 (Buckler Mastery) | — | — | 20414, 42036 |
| 56599 | 輕盾專精 (Buckler Mastery) | — | — | 33400 |
| 1825 | 法術專精 (Caster Mastery) | — | — | 10727, 56237 |
| 1922 | 法術專精 (Caster Mastery) | — | — | 51184 |
| 6588 | 法術專精 (Caster Mastery) | — | — | 8483, 60269 |
| 10841 | 法術專精 (Caster Mastery) | — | — | 41394, 43633 |
| 14113 | 法術專精 (Caster Mastery) | — | — | 8660, 10029 |
| 17216 | 法術專精 (Caster Mastery) | — | — | 46124, 63739 |
| 17411 | 法術專精 (Caster Mastery) | — | — | 58096, 61444 |
| 18121 | 法術專精 (Caster Mastery) | — | — | 2335, 35564 |
| 20140 | 法術專精 (Caster Mastery) | — | — | 338, 24491 |
| 20641 | 法術專精 (Caster Mastery) | — | — | 40399, 51934 |
| 27733 | 法術專精 (Caster Mastery) | — | — | 2999, 10295, 44005 |
| 28680 | 法術專精 (Caster Mastery) | — | — | 20032 |
| 30077 | 法術專精 (Caster Mastery) | — | — | 7302, 33093 |
| 32509 | 法術專精 (Caster Mastery) | — | — | 3688 |
| 32523 | 法術專精 (Caster Mastery) | — | — | 1546, 2138, 14934 |
| 36759 | 法術專精 (Caster Mastery) | — | — | 29288 |
| 40196 | 法術專精 (Caster Mastery) | — | — | 16466 |
| 51210 | 法術專精 (Caster Mastery) | — | — | 61404 |
| 55011 | 法術專精 (Caster Mastery) | — | — | 31773, 59070 |
| 60809 | 引導專精 (Channelling Mastery) | — | — | 33730 |
| 10058 | 混沌專精 (Chaos Mastery) | — | 主題 法術、元素與穿透 | 44373, 55149 |
| 42361 | 混沌專精 (Chaos Mastery) | — | 主題 法術、元素與穿透 | 20782, 34473 |
| 60313 | 混沌專精 (Chaos Mastery) | — | 主題 法術、元素與穿透 | 3492, 36507 |
| 34366 | 混沌抗性專精 (Chaos Resistance Mastery) | — | 主題 防禦、抗性與承傷、法術、元素與穿透 | 7706 |
| 54100 | 混沌抗性專精 (Chaos Resistance Mastery) | — | 主題 防禦、抗性與承傷、法術、元素與穿透 | 2226 |
| 59393 | 混沌抗性專精 (Chaos Resistance Mastery) | — | 主題 防禦、抗性與承傷、法術、元素與穿透 | 14799 |
| 25029 | 護符專精 (Charms Mastery) | — | 主題 藥劑、護符與資源層數 | 33099, 59303, 62803 |
| 4788 | 爪專精 (Claw Mastery) | — | — | 5524, 53237 |
| 12518 | 爪專精 (Claw Mastery) | — | — | 32979, 53600 |
| 7023 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 55835 |
| 17380 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 19955, 23427, 41972, 47270 |
| 27274 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 49740, 55847 |
| 30663 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 24721 |
| 33221 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 4959, 19722, 26331 |
| 44179 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 4627 |
| 44685 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 23907 |
| 50177 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 33852 |
| 50403 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 4031, 9928, 23362 |
| 52003 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 10612, 42045 |
| 54887 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 48925 |
| 60170 | 冰冷專精 (Cold Mastery) | — | 主題 法術、元素與穿透 | 9421 |
| 19542 | 盟友專精 (Companion Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 1448 |
| 24889 | 盟友專精 (Companion Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 31826, 33585, 60992 |
| 24948 | 盟友專精 (Companion Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 712 |
| 32096 | 盟友專精 (Companion Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 8791, 17600, 32799 |
| 33514 | 盟友專精 (Companion Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 32655 |
| 34443 | 盟友專精 (Companion Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 21784, 55450 |
| 37971 | 盟友專精 (Companion Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 10315, 16150, 31129 |
| 49820 | 盟友專精 (Companion Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 37266, 47088 |
| 54198 | 盟友專精 (Companion Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 5191 |
| 56701 | 盟友專精 (Companion Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 34478 |
| 62779 | 盟友專精 (Companion Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 52568 |
| 9221 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 17725, 30395 |
| 9698 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 57388 |
| 16123 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 34168, 34233 |
| 17587 | 暴擊專精 (Critical Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 20963 |
| 24129 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 56776 |
| 31039 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 17548 |
| 31284 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 21380 |
| 35085 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 28267 |
| 42802 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 56265 |
| 43142 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 27303, 50562 |
| 44608 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 58939 |
| 57966 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 22864 |
| 62661 | 暴擊專精 (Critical Mastery) | — | 主題 暴擊與傷害條件 | 8531, 24483 |
| 42737 | 十字弓專精 (Crossbow Mastery) | — | 主題 攻擊、武器與投射物 | 14602 |
| 61432 | 十字弓專精 (Crossbow Mastery) | — | 主題 攻擊、武器與投射物 | 6178, 7062, 33887, 53683, 65468 |
| 6570 | 詛咒專精 (Curse Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 21748, 59214 |
| 8785 | 詛咒專精 (Curse Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 5594 |
| 22959 | 詛咒專精 (Curse Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 50485 |
| 50540 | 詛咒專精 (Curse Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 16499, 40345 |
| 20637 | 傷害專精 (Damage Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 暴擊與傷害條件 | 12940 |
| 4853 | Daze Mastery〔繁中待核對〕 | — | — | 34316, 37514 |
| 25793 | Daze Mastery〔繁中待核對〕 | — | — | 28441, 32721 |
| 30088 | Daze Mastery〔繁中待核對〕 | — | — | 48103 |
| 40620 | Daze Mastery〔繁中待核對〕 | — | — | 56767, 64415 |
| 61891 | Daze Mastery〔繁中待核對〕 | — | — | 39881, 41811 |
| 8872 | 雙持專精 (Dual Wielding Mastery) | — | — | 2394, 45488 |
| 5374 | 持續時間專精 (Duration Mastery) | — | 主題 冷卻、範圍、持續時間與觸發 | 28329, 31356 |
| 26895 | 持續時間專精 (Duration Mastery) | — | 主題 冷卻、範圍、持續時間與觸發 | 35581 |
| 29993 | 持續時間專精 (Duration Mastery) | — | 主題 冷卻、範圍、持續時間與觸發 | 51394, 54998 |
| 33618 | 持續時間專精 (Duration Mastery) | — | 主題 冷卻、範圍、持續時間與觸發 | 12683, 39990 |
| 34084 | 持續時間專精 (Duration Mastery) | — | 主題 冷卻、範圍、持續時間與觸發 | 25429 |
| 41522 | 持續時間專精 (Duration Mastery) | — | 主題 冷卻、範圍、持續時間與觸發 | 32951, 55568 |
| 5348 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 31433 |
| 5726 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 3823, 51335, 64046 |
| 7333 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 18086, 24655, 61338 |
| 13387 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 48581 |
| 14601 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 13515, 48699, 62963 |
| 14980 | 元素專精 (Elemental Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透 | 18081 |
| 20390 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 13693, 37619 |
| 28718 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 6898 |
| 29370 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 336, 61921, 64543 |
| 34317 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 2344 |
| 42205 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 7777, 38535, 58016 |
| 44298 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 40803, 46024, 63037 |
| 48660 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 3985, 38895, 43423 |
| 58674 | 元素專精 (Elemental Mastery) | — | 主題 法術、元素與穿透 | 55817 |
| 60916 | 耐力球專精 (Endurance Charge Mastery) | — | 主題 藥劑、護符與資源層數 | 59433 |
| 857 | 能量護盾專精 (Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 3894, 23939, 44299 |
| 2102 | 能量護盾專精 (Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 42077 |
| 3471 | 能量護盾專精 (Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 1823, 27491, 34531 |
| 6338 | 能量護盾專精 (Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 2254, 15408 |
| 10729 | 能量護盾專精 (Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 36623 |
| 27307 | 能量護盾專精 (Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 4931 |
| 32040 | 能量護盾專精 (Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 1603 |
| 34984 | 能量護盾專精 (Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 12661, 44917 |
| 44359 | 能量護盾專精 (Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 116, 3215 |
| 49633 | 能量護盾專精 (Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 26447 |
| 52060 | 能量護盾專精 (Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 5335, 7338 |
| 347 | 閃避和能量護盾專精 (Evasion and Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 55193 |
| 1215 | 閃避和能量護盾專精 (Evasion and Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 48198 |
| 11032 | 閃避和能量護盾專精 (Evasion and Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 30562 |
| 17283 | 閃避和能量護盾專精 (Evasion and Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 19156, 53941 |
| 52445 | 閃避和能量護盾專精 (Evasion and Energy Shield Mastery) | — | 主題 防禦、抗性與承傷 | 13457, 34324 |
| 32274 | 閃避專精 (Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 35987 |
| 38358 | 閃避專精 (Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 30456, 38358 |
| 38415 | 閃避專精 (Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 45713 |
| 41163 | 閃避專精 (Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 51707, 59720 |
| 44875 | 閃避專精 (Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 20831, 44527 |
| 50757 | 閃避專精 (Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 59938 |
| 51708 | 閃避專精 (Evasion Mastery) | — | 主題 防禦、抗性與承傷 | 5227, 17955 |
| 2097 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 54148, 62310 |
| 11505 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 21206, 31326, 54911, 65016 |
| 19749 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 2814, 12245 |
| 19846 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 28482 |
| 20199 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 55449, 64326 |
| 34927 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 11366, 19715, 35324 |
| 38320 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 11392, 23630, 51868 |
| 40271 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 39884 |
| 42604 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 6544 |
| 43471 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 14265 |
| 47469 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 52669 |
| 48267 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 43939, 53030 |
| 56934 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 19391 |
| 63268 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 25753 |
| 63608 | 火焰專精 (Fire Mastery) | — | 主題 法術、元素與穿透 | 24630, 42390, 44753 |
| 2946 | 火焰抗性專精 (Fire Resistance Mastery) | — | 主題 防禦、抗性與承傷、法術、元素與穿透 | 4547 |
| 6502 | 鏈錘專精 (Flail Mastery) | — | — | 49370 |
| 9393 | 藥劑專精 (Flask Mastery) | — | 主題 藥劑、護符與資源層數 | 46692, 51509 |
| 9458 | 藥劑專精 (Flask Mastery) | — | 主題 藥劑、護符與資源層數 | 10053 |
| 20736 | 藥劑專精 (Flask Mastery) | — | 主題 藥劑、護符與資源層數 | 50362 |
| 25857 | 藥劑專精 (Flask Mastery) | — | 主題 藥劑、護符與資源層數 | 2021 |
| 28735 | 藥劑專精 (Flask Mastery) | — | 主題 藥劑、護符與資源層數 | 4914, 19195, 56156 |
| 41016 | 藥劑專精 (Flask Mastery) | — | 主題 藥劑、護符與資源層數 | 30392, 45244 |
| 45019 | 藥劑專精 (Flask Mastery) | — | 主題 藥劑、護符與資源層數 | 46224 |
| 46665 | 藥劑專精 (Flask Mastery) | — | 主題 藥劑、護符與資源層數 | 8607, 53131 |
| 46761 | 藥劑專精 (Flask Mastery) | — | 主題 藥劑、護符與資源層數 | 37408 |
| 59356 | 藥劑專精 (Flask Mastery) | — | 主題 藥劑、護符與資源層數 | 26363, 52803 |
| 5681 | 護體專精 (Fortify Mastery) | — | — | 17825, 19546, 59208 |
| 51974 | 護體專精 (Fortify Mastery) | — | — | 24766, 25711, 35028 |
| 59335 | 護體專精 (Fortify Mastery) | — | — | 55483 |
| 1121 | Grenade Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 17303, 38570 |
| 24299 | Grenade Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 29514, 58714 |
| 36495 | Grenade Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 17882, 64119 |
| 6988 | 捷光環專精 (Herald Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 28044, 43088 |
| 8154 | 捷光環專精 (Herald Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 3921, 38398 |
| 11785 | 穿刺專精 (Impale Mastery) | — | 主題 攻擊、武器與投射物 | 55982 |
| 32323 | 穿刺專精 (Impale Mastery) | — | 主題 攻擊、武器與投射物 | 18357 |
| 46385 | 穿刺專精 (Impale Mastery) | — | 主題 攻擊、武器與投射物 | 63365 |
| 50290 | 穿刺專精 (Impale Mastery) | — | 主題 攻擊、武器與投射物 | 31755, 57538 |
| 13882 | 灌注專精 (Infusion Mastery) | — | 主題 法術、元素與穿透 | 8782, 24087 |
| 50383 | 灌注專精 (Infusion Mastery) | — | 主題 法術、元素與穿透 | 29800, 50715, 61354 |
| 65226 | 灌注專精 (Infusion Mastery) | — | 主題 法術、元素與穿透 | 24764, 38965 |
| 61974 | 祈禱精通 (Invocation Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 冷卻、範圍、持續時間與觸發 | 12683, 39990 |
| 7488 | 偷取專精 (Leech Mastery) | — | 主題 生命與回復 | 46060 |
| 28862 | 偷取專精 (Leech Mastery) | — | 主題 生命與回復 | 8827, 47316 |
| 35859 | 偷取專精 (Leech Mastery) | — | 主題 生命與回復 | 35855 |
| 292 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 9896, 40006, 58215 |
| 2841 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 33059, 39839 |
| 3042 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 24062, 51871 |
| 4139 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 18397 |
| 12125 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 6304 |
| 12382 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 35849 |
| 18218 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 23685, 35809 |
| 21374 | 生命專精 (Life Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復 | 8723, 11160, 49769 |
| 25011 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 60404 |
| 25281 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 53935 |
| 27603 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 6475, 16330 |
| 28096 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 49467 |
| 32241 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 38111 |
| 38235 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 48418 |
| 41415 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 56616 |
| 43818 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 14294, 48524 |
| 44316 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 4091, 35966 |
| 48505 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 40325, 48240 |
| 51454 | 生命專精 (Life Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 生命與回復 | 13468, 52115 |
| 53216 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 1352 |
| 62588 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 43383, 50609 |
| 62748 | 生命專精 (Life Mastery) | — | 主題 生命與回復 | 55375 |
| 240 | 閃電專精 (Lightning Mastery) | — | 主題 法術、元素與穿透 | 50498 |
| 2733 | 閃電專精 (Lightning Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透 | 64239 |
| 15984 | 閃電專精 (Lightning Mastery) | — | 主題 法術、元素與穿透 | 15991, 27434 |
| 23094 | 閃電專精 (Lightning Mastery) | — | 主題 法術、元素與穿透 | 60878 |
| 35980 | 閃電專精 (Lightning Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 法術、元素與穿透 | 58197 |
| 37532 | 閃電專精 (Lightning Mastery) | — | 主題 法術、元素與穿透 | 42065 |
| 63482 | 閃電專精 (Lightning Mastery) | — | 主題 法術、元素與穿透 | 47387 |
| 11596 | 錘專精 (Mace Mastery) | — | 主題 攻擊、武器與投射物 | 3698, 17330 |
| 14832 | 錘專精 (Mace Mastery) | — | 主題 攻擊、武器與投射物 | 2645, 13980 |
| 31292 | 錘專精 (Mace Mastery) | — | 主題 攻擊、武器與投射物 | 45363, 59767 |
| 8732 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 15740 |
| 10495 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 24120 |
| 10738 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 47418, 48974 |
| 13862 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 34300 |
| 16647 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 37543 |
| 23186 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 29875 |
| 24551 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 27388, 45632 |
| 25186 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 143 |
| 25446 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 16940, 29881 |
| 25528 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 51891, 52971 |
| 27234 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 94, 16790 |
| 43579 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 35369 |
| 44074 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 9642, 17973, 61027 |
| 44948 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 28950 |
| 48007 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 36302, 59636 |
| 48859 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 28195 |
| 53188 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 3567, 16256, 19044, 39567 |
| 54783 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 46972 |
| 63559 | 魔力專精 (Mana Mastery) | — | 主題 魔力、精魂與成本 | 54425 |
| 55235 | 印記專精 (Mark Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 36976, 44756, 63830 |
| 58563 | 印記專精 (Mark Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 44765 |
| 9083 | 召喚物防禦專精 (Minion Defence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 25620 |
| 41225 | 召喚物防禦專精 (Minion Defence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 62887 |
| 48290 | 召喚物防禦專精 (Minion Defence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 49088, 55180 |
| 56926 | 召喚物防禦專精 (Minion Defence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 41905, 59541 |
| 62670 | 召喚物防禦專精 (Minion Defence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 21164 |
| 4663 | 召喚物專精 (Minion Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形 | 39857 |
| 9212 | 召喚物專精 (Minion Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形 | 53910 |
| 15842 | 召喚物專精 (Minion Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形 | 7553, 57079, 64139 |
| 24929 | 召喚物專精 (Minion Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形 | 37778 |
| 1220 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 8397, 34553 |
| 14505 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 8957, 19644, 33240 |
| 20119 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 30720, 31175 |
| 20758 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 52977 |
| 30459 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 27009 |
| 32278 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 5284, 58183 |
| 34552 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 14945, 38972, 61026 |
| 35492 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 11376, 30523 |
| 39416 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 26926, 59781 |
| 43283 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 15287 |
| 43647 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 32507 |
| 47242 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 17229, 23078, 48565 |
| 54849 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 42660 |
| 61992 | 召喚物侵略專精 (Minion Offence Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 47441 |
| 29663 | 移動專精 (Movement Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 移動、攻速與施法速度 | 37888 |
| 12169 | 物理專精 (Physical Mastery) | — | — | 5009, 60138 |
| 20675 | 物理專精 (Physical Mastery) | — | — | 40687 |
| 31757 | 物理專精 (Physical Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 } | 36408, 49929 |
| 38745 | 物理專精 (Physical Mastery) | — | — | 24387, 40904 |
| 39116 | 物理專精 (Physical Mastery) | — | — | 38888 |
| 52220 | 物理專精 (Physical Mastery) | — | — | 64240 |
| 6161 | Physical Witch Mastery〔繁中待核對〕 | — | — | 4810, 26563, 33229 |
| 13857 | Plant Mastery〔繁中待核對〕 | — | — | 28272 |
| 19764 | Plant Mastery〔繁中待核對〕 | — | — | 54640 |
| 52592 | Plant Mastery〔繁中待核對〕 | — | — | 15114 |
| 53533 | Plant Mastery〔繁中待核對〕 | — | — | 7128, 9009, 45874 |
| 56571 | Plant Mastery〔繁中待核對〕 | — | — | 27512 |
| 62044 | Plant Mastery〔繁中待核對〕 | — | — | 1594 |
| 1205 | 中毒精通 (Poison Mastery) | — | 主題 中毒、流血與其他異常 | 261, 32858 |
| 28903 | 中毒精通 (Poison Mastery) | — | 主題 中毒、流血與其他異常 | 42959 |
| 38579 | 中毒精通 (Poison Mastery) | — | 主題 中毒、流血與其他異常 | 41601 |
| 54380 | 中毒精通 (Poison Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 中毒、流血與其他異常 | 6088 |
| 60210 | 中毒精通 (Poison Mastery) | — | 主題 中毒、流血與其他異常 | 63431 |
| 10162 | 暴擊球專精 (Power Charge Mastery) | — | 主題 藥劑、護符與資源層數 | 65204 |
| 31779 | 暴擊球專精 (Power Charge Mastery) | — | 主題 藥劑、護符與資源層數 | 38532 |
| 1477 | 投射物專精 (Projectile Mastery) | — | 主題 攻擊、武器與投射物 | 11037, 41210 |
| 5826 | 投射物專精 (Projectile Mastery) | — | 主題 攻擊、武器與投射物 | 12822, 27761 |
| 20744 | 投射物專精 (Projectile Mastery) | — | 主題 攻擊、武器與投射物 | 50795 |
| 20894 | 投射物專精 (Projectile Mastery) | — | 主題 攻擊、武器與投射物 | 48215 |
| 41062 | 投射物專精 (Projectile Mastery) | — | 主題 攻擊、武器與投射物 | 9472 |
| 45576 | 投射物專精 (Projectile Mastery) | — | 主題 攻擊、武器與投射物 | 43829, 55060 |
| 47212 | 投射物專精 (Projectile Mastery) | — | 主題 攻擊、武器與投射物 | 42177 |
| 56023 | 投射物專精 (Projectile Mastery) | — | 主題 攻擊、武器與投射物 | 26107 |
| 56472 | 投射物專精 (Projectile Mastery) | — | 主題 攻擊、武器與投射物 | 30695, 42781 |
| 62628 | 投射物專精 (Projectile Mastery) | — | 主題 攻擊、武器與投射物 | 28992 |
| 64726 | 投射物專精 (Projectile Mastery) | — | 主題 攻擊、武器與投射物 | 38479, 46296 |
| 28638 | 細杖專精 (Quarterstaff Mastery) | — | 主題 攻擊、武器與投射物 | 2113, 9444 |
| 23737 | 盛怒專精 (Rage Mastery) | — | 主題 藥劑、護符與資源層數 | 35792 |
| 33244 | 盛怒專精 (Rage Mastery) | — | 主題 藥劑、護符與資源層數 | 7341, 37276 |
| 47606 | 盛怒專精 (Rage Mastery) | — | 主題 藥劑、護符與資源層數 | 52764 |
| 65042 | 盛怒專精 (Rage Mastery) | — | 主題 藥劑、護符與資源層數 | 28408, 28892 |
| 4956 | 恢復專精 (Recovery Mastery) | — | 主題 生命與回復 | 13505 |
| 24481 | 恢復專精 (Recovery Mastery) | — | 主題 生命與回復 | 40213 |
| 27492 | 恢復專精 (Recovery Mastery) | — | 主題 生命與回復 | 13542, 48774 |
| 44850 | 恢復專精 (Recovery Mastery) | — | 主題 生命與回復 | 32128, 59438 |
| 46561 | 恢復專精 (Recovery Mastery) | — | 主題 生命與回復 | 57110 |
| 55491 | 保留專精 (Reservation Mastery) | — | 主題 魔力、精魂與成本 | 42813 |
| 12005 | 變形專精 (Shapeshifting Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 26104, 30546, 56890, 60619 |
| 23879 | 變形專精 (Shapeshifting Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 35417, 41620, 57617, 57921 |
| 32777 | 變形專精 (Shapeshifting Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 10873, 52618 |
| 34782 | 變形專精 (Shapeshifting Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 9328, 18972, 36100, 41935 |
| 41180 | 變形專精 (Shapeshifting Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 17260, 32353, 61703 |
| 50767 | 變形專精 (Shapeshifting Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 3348, 20289, 49214 |
| 51485 | 變形專精 (Shapeshifting Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 48649 |
| 9040 | 盾牌專精 (Shield Mastery) | — | — | 10500, 26479, 45751 |
| 37795 | 盾牌專精 (Shield Mastery) | — | — | 36808, 37244 |
| 36071 | 長矛專精 (Spear Mastery) | — | 主題 攻擊、武器與投射物 | 9227, 10265, 13895, 61112 |
| 14272 | 法術壓抑專精 (Spell Suppression Mastery) | — | 主題 法術、元素與穿透 | 17254, 49984 |
| 28623 | 法術壓抑專精 (Spell Suppression Mastery) | — | 主題 法術、元素與穿透 | 9968, 12998, 60464 |
| 44612 | 法術壓抑專精 (Spell Suppression Mastery) | — | 主題 法術、元素與穿透 | 9112, 15644 |
| 54413 | 法術壓抑專精 (Spell Suppression Mastery) | — | 主題 法術、元素與穿透 | 32683, 63064 |
| 2350 | Stealth Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 20677, 61601 |
| 7949 | Stealth Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 36776 |
| 18917 | Stealth Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 21877 |
| 26473 | Stealth Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 44322 |
| 29797 | Stealth Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 44914 |
| 33980 | Stealth Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 19206 |
| 35156 | Stealth Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 56366 |
| 39155 | Stealth Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 47569 |
| 49376 | Stealth Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 5207 |
| 55349 | Stealth Mastery〔繁中待核對〕 | — | 主題 陷阱、擲彈、潛行與伏擊 | 13724 |
| 26697 | 劍專精 (Sword Mastery) | — | 主題 攻擊、武器與投射物 | 27290, 46565, 59263 |
| 31291 | 劍專精 (Sword Mastery) | — | 主題 攻擊、武器與投射物 | 16981, 44424, 47490 |
| 28476 | 荊棘專精 (Thorns Mastery) | — | — | 17762 |
| 46051 | 荊棘專精 (Thorns Mastery) | — | — | 3188, 7395 |
| 48761 | 荊棘專精 (Thorns Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 } | 57002 |
| 64023 | 荊棘專精 (Thorns Mastery) | — | — | 40117 |
| 11014 | 圖騰專精 (Totem Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 18419, 26339, 62609 |
| 13691 | 圖騰專精 (Totem Mastery) | — | 解鎖資料 ascendancy="Oracle", nodes={ [1]=5571 }<br>主題 召喚、同伴、圖騰與變形 | 27096, 45400 |
| 17745 | 圖騰專精 (Totem Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 9417, 52348 |
| 21127 | 圖騰專精 (Totem Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 51105, 51820 |
| 26608 | 圖騰專精 (Totem Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 27049 |
| 34487 | 圖騰專精 (Totem Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 24438 |
| 38377 | 圖騰專精 (Totem Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 23557, 23935 |
| 40550 | 圖騰專精 (Totem Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 19249, 43396 |
| 48508 | 圖騰專精 (Totem Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 5660, 25823 |
| 55152 | 圖騰專精 (Totem Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 5580 |
| 65154 | 圖騰專精 (Totem Mastery) | — | 主題 召喚、同伴、圖騰與變形 | 2575 |
| 2978 | 陷阱專精 (Trap Mastery) | — | 主題 陷阱、擲彈、潛行與伏擊 | 48617 |
| 10429 | 陷阱專精 (Trap Mastery) | — | 主題 陷阱、擲彈、潛行與伏擊 | 49220 |
| 17906 | 陷阱專精 (Trap Mastery) | — | 主題 陷阱、擲彈、潛行與伏擊 | 30408, 42032 |
| 37616 | 陷阱專精 (Trap Mastery) | — | 主題 陷阱、擲彈、潛行與伏擊 | 27417, 37688, 63659 |
| 38430 | 陷阱專精 (Trap Mastery) | — | 主題 陷阱、擲彈、潛行與伏擊 | 10499 |
| 40626 | 陷阱專精 (Trap Mastery) | — | 主題 陷阱、擲彈、潛行與伏擊 | 45329, 60273, 65256 |
| 44540 | 陷阱專精 (Trap Mastery) | — | 主題 陷阱、擲彈、潛行與伏擊 | 53287, 55114 |
| 60488 | 陷阱專精 (Trap Mastery) | — | 主題 陷阱、擲彈、潛行與伏擊 | 22532 |
| 62020 | 陷阱專精 (Trap Mastery) | — | 主題 陷阱、擲彈、潛行與伏擊 | 1403, 46656, 47994 |
| 6912 | 雙手武器專精 (Two Hand Mastery) | — | — | 23244, 29899 |
| 25934 | 雙手武器專精 (Two Hand Mastery) | — | — | 1087, 52392 |
| 35118 | 雙手武器專精 (Two Hand Mastery) | — | — | 9020, 36341 |
| 46343 | 雙手武器專精 (Two Hand Mastery) | — | — | 13708, 25513, 47363 |
| 58884 | 雙手武器專精 (Two Hand Mastery) | — | — | 20008, 45013 |
| 8460 | 戰吼專精 (Warcry Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 28564, 29762, 38053, 62200 |
| 20015 | 戰吼專精 (Warcry Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 9187, 14777 |
| 25031 | 戰吼專精 (Warcry Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 1169 |
| 30553 | 戰吼專精 (Warcry Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 28613, 46683 |
| 35977 | 戰吼專精 (Warcry Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 26070, 35876 |
| 47173 | 戰吼專精 (Warcry Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 6514, 31373 |
| 49259 | 戰吼專精 (Warcry Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 20511, 36333, 56112 |
| 59988 | 戰吼專精 (Warcry Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 14865 |
| 62015 | 戰吼專精 (Warcry Mastery) | — | 主題 詛咒、印記、捷與戰吼 | 7668 |

## 職業起點（6）

| 節點 ID | 名稱 | 詞綴 | 昇華／選項／附註 | 相鄰節點 ID |
| --- | --- | --- | --- | --- |
| 50986 | 決鬥者 (DUELIST) | — | — | 7120, 36252, 39383, 55536, 59779, 59915, 62386 |
| 47175 | 野蠻人 (MARAUDER) | — | — | 3936, 5852, 32534, 33812, 38646 |
| 50459 | 遊俠 (RANGER) | — | — | 1583, 13828, 36365, 41736, 46990, 56651, 63493 |
| 44683 | 六 (SIX) | — | — | 74, 5162, 9994, 10364, 11495, 45406, 52980 |
| 61525 | 聖騎士 (TEMPLAR) | — | — | 13855, 35535, 42761, 50084 |
| 54447 | 女巫 (WITCH) | — | — | 4739, 8305, 22147, 23710, 32699, 40721, 44871, 59822 |

## 關鍵天賦（38）

| 節點 ID | 名稱 | 詞綴 | 昇華／選項／附註 | 相鄰節點 ID |
| --- | --- | --- | --- | --- |
| 45202 | 先祖魂約 (Ancestral Bond) | Your Totem Limit is doubled〔繁中待核對〕<br>No Charge requirement for placing Totems〔繁中待核對〕<br>每個圖騰占用 75 精魂 (Totems reserve 75 Spirit each) | 主題 屬性與門檻、魔力、精魂與成本、召喚、同伴、圖騰與變形、藥劑、護符與資源層數 | 59093 |
| 55208 | Arcane Archery〔繁中待核對〕 | You can equip a Wand while wielding a Bow〔繁中待核對〕<br>50% less bonuses gained from Equipped Wand〔繁中待核對〕 | 主題 攻擊、武器與投射物 | 144 |
| 18684 | 火之化身 (Avatar of Fire) | 75% 的傷害轉換成火焰傷害〔套用數值〕 (75% of Damage Converted to Fire Damage)<br>除火焰傷害外不造成其他傷害 (Deal no Non-Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件 | 27296 |
| 42680 | 黯炎盟約 (Blackflame Covenant) | 火焰法術將100% 的火焰傷害轉換為混沌傷害〔套用數值〕 (Fire Spells Convert 100% of Fire Damage to Chaos Damage)<br>來自火焰法術的混沌傷害會貢獻至易燃和點燃幅度 (Chaos Damage from Fire Spells Contributes to Flammability and Ignite Magnitudes)<br>以火焰法術造成的點燃會造成混沌傷害，而非火焰傷害 (Ignite inflicted with Fire Spells deals Chaos Damage instead of Fire Damage) | 主題 法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 15885 |
| 51749 | 祭血術 (Blood Magic) | 你的魔力變為 0 (You have no Mana)<br>技能魔力消耗轉換為生命消耗 (Skill Mana Costs Converted to Life Costs) | 主題 生命與回復、魔力、精魂與成本 | 30141 |
| 56605 | 守護 (Bulwark) | 閃避翻滾無法躲避傷害 (Dodge Roll cannot Avoid Damage)<br>閃避翻滾時承受30% 更少擊中傷害〔套用數值〕 (Take 30% less Damage from Hits while Dodge Rolling) | 主題 移動、攻速與施法速度、暴擊與傷害條件 | 31903 |
| 56349 | 異靈之體 (Chaos Inoculation) | 最大生命為1〔套用數值〕 (Maximum Life is 1)<br>免疫混沌傷害和流血 (Immune to Chaos Damage and Bleeding) | 主題 生命與回復、法術、元素與穿透、暴擊與傷害條件、中毒、流血與其他異常 | 61403 |
| 33979 | 能量連結 (Conduit) | 如果你會獲得一顆能量球，改為由你存在中的友方獲得該能量球 (If you would gain a Charge, Allies in your Presence gain that Charge instead) | 主題 藥劑、護符與資源層數 | 44733 |
| 9085 | 緋紅突擊 (Crimson Assault) | 你造成的流血為加劇 (Bleeding you inflict is Aggravated)<br>基礎流血持續時間為1秒〔套用數值〕 (Base Bleeding Duration is 1 second)<br>你施加的流血有50%更多幅度〔套用數值〕 (50% more Magnitude of Bleeding you inflict) | 主題 中毒、流血與其他異常、冷卻、範圍、持續時間與觸發 | 18923 |
| 57513 | 異能魔力 (Eldritch Battery) | Convert 100% of maximum Energy Shield to maximum Mana〔繁中待核對〕<br>Mana Costs are Doubled〔繁中待核對〕 | 主題 魔力、精魂與成本、防禦、抗性與承傷 | 29240 |
| 46742 | 元素之相 (Elemental Equilibrium) | 創造冰冷灌注痕跡而不是火焰灌注痕跡 (Create Lightning Infusion Remnants instead of Fire)<br>創造火焰灌注痕跡而不是閃電灌注痕跡 (Create Cold Infusion Remnants instead of Lightning)<br>創造閃電灌注痕跡而不是冰冷灌注痕跡 (Create Fire Infusion Remnants instead of Cold) | 主題 法術、元素與穿透、藥劑、護符與資源層數 | 50104 |
| 14793 | Embrace the Night〔繁中待核對〕 | 你沒有精魂 (You have no Spirit)<br>Base Maximum Nightguard is 100〔繁中待核對〕<br>+10 to Maximum Nightguard per Level〔繁中待核對〕<br>If you would lose Energy Shield or Life from taking Damage, Reserve that much Nightguard instead if able〔繁中待核對〕<br>Nightguard Reservation lasts for 5 seconds〔繁中待核對〕 | 主題 生命與回復、魔力、精魂與成本、防禦、抗性與承傷、暴擊與傷害條件 | 31765 |
| 33255 | Emergency Aid〔繁中待核對〕 | Your Companions use your Life Flasks when reaching Low Life〔繁中待核對〕 | 主題 生命與回復、召喚、同伴、圖騰與變形、藥劑、護符與資源層數 | 51048 |
| 33404 | 青春永駐 (Eternal Youth) | 能量護盾充能改為生命充能 (Life Recharges instead of Energy Shield)<br>藥劑有 50% 更少生命恢復 (50% less Life Recovery from Flasks) | 主題 生命與回復、防禦、抗性與承傷、藥劑、護符與資源層數 | 57821 |
| 32349 | 巨人之血 (Giant's Blood) | 你可單手握持雙手斧、錘以及劍 (You can wield Two-Handed Axes, Maces and Swords in one hand)<br>軍用武器所需的能力值變為三倍 (Triple Attribute requirements of Martial Weapons)<br>力量賦予的固有生命減半 (Inherent Life granted by Strength is halved) | 主題 屬性與門檻、生命與回復 | 3446 |
| 19288 | 側身之擊 (Glancing Blows) | 閃避機率視為不幸 (Chance to Evade is Unlucky)<br>偏斜的機率視為帶來幸運 (Chance to Deflect is Lucky) | 主題 暴擊與傷害條件 | 38814 |
| 34497 | 心靈永止 (Heartstopper) | 若在過去 1 秒內開始受到持續傷害，則受到的持續傷害減少 75% (Take 50% less Damage over Time if you've started taking Damage over Time in the past second)<br>Take 50% more Damage over Time if you haven't started taking Damage over Time in the past second〔繁中待核對〕 | 主題 暴擊與傷害條件 | 48773 |
| 64601 | 空掌之術 (Hollow Palm Technique) | 兩個手部欄位皆無武器時，可視為使用細杖進行攻擊 (Can Attack as though using a Quarterstaff while both of your hand slots are empty)<br>Unarmed Attacks that would use an Equipped Quarterstaff's damage have:〔繁中待核對〕<br>基礎空手物理傷害改為基於技能等級的傷害 (Base Unarmed Physical damage replaced with damage based on their Skill Level)<br>裝備中的護甲物品每有 75 物品閃避值, 1% 更多攻擊速度 (1% more Attack Speed per 75 Item Evasion on Equipped Armour Items)<br>裝備中的護甲物品每有 10 物品能量護盾, +0.1% 暴擊率 (+0.1% to Critical Hit Chance per 10 Item Energy Shield on Equipped Armour Items) | 主題 防禦、抗性與承傷、移動、攻速與施法速度、攻擊、武器與投射物、暴擊與傷害條件 | 41877 |
| 16498 | Indomitable Will〔繁中待核對〕 | Modifiers which add a percentage of maximum Energy Shield to your Stun or Ailment Threshold add a percentage of maximum Mana to your Stun or Ailment Threshold instead〔繁中待核對〕 | 主題 魔力、精魂與成本、防禦、抗性與承傷、中毒、流血與其他異常 | 34840 |
| 28492 | 霸體 (Iron Reflexes) | 將所有閃避值轉化為護甲值 (Converts all Evasion Rating to Armour) | 主題 防禦、抗性與承傷 | 54099 |
| 61942 | 荒野領主 (Lord of the Wilds) | 你可以於裝備魔符時同時裝一把非傳奇的權杖 (You can equip a non-Unique Sceptre while wielding a Talisman)<br>50%更少精魂〔套用數值〕 (50% less Spirit)<br>非召喚物技能擁有50%更少保留效率〔套用數值〕 (Non-Minion Skills have 50% less Reservation Efficiency) | 主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 32474 |
| 45918 | 心靈昇華 (Mind Over Matter) | 所有傷害在減少生命之前會先減少魔力 (All Damage is taken from Mana before Life)<br>降低50% 魔力恢復速度。〔套用數值〕 (50% less Mana Recovery Rate) | 主題 生命與回復、魔力、精魂與成本、暴擊與傷害條件 | 31238 |
| 39935 | 靈能魔符 (Necromantic Talisman) | 已裝備項鍊的所有加成會套用至你的召喚物，而非你自己 (All bonuses from Equipped Amulet apply to your Minions instead of you) | 主題 召喚、同伴、圖騰與變形 | 44344 |
| 25100 | 幻景綠洲 (Oasis) | 無法使用護符 (Cannot use Charms)<br>藥劑具有30% 更多恢復效果〔套用數值〕 (30% more Recovery from Flasks) | 主題 生命與回復、藥劑、護符與資源層數 | 7526 |
| 55048 | 苦痛靈曲 (Pain Attunement) | Deal 20% more Damage for 8 seconds when you are Hit by an Enemy when on Low Life〔繁中待核對〕<br>Hits against you have 50% more Critical Damage Bonus〔繁中待核對〕 | 主題 生命與回復、暴擊與傷害條件 | 33722 |
| 37484 | 原初飢餓 (Primal Hunger) | 100%更多最大 盛怒〔套用數值〕 (100% more Maximum Rage)<br>Regenerate 1 Rage per second per 4 Rage spent Recently〔繁中待核對〕<br>盛怒沒有效果 (No Rage effect) | 主題 暴擊與傷害條件、藥劑、護符與資源層數 | 41768 |
| 44017 | 堅毅之心 (Resolute Technique) | 命中值加倍 (Accuracy Rating is Doubled)<br>永遠無法造成暴擊 (Never deal Critical Hits) | 主題 攻擊、武器與投射物、暴擊與傷害條件 | 4527 |
| 25520 | 共鳴 (Resonance) | 獲得暴擊球而不是狂怒球 (Gain Power Charges instead of Frenzy Charges)<br>獲得的耐力球改為狂怒球 (Gain Frenzy Charges instead of Endurance Charges)<br>獲得的暴擊球改為耐力球 (Gain Endurance Charges instead of Power Charges) | 主題 藥劑、護符與資源層數 | 42379 |
| 11230 | 祭祀終章 (Ritual Cadence) | 祈願技能改為每2秒觸發[Spell\|法術〔套用數值〕 (Invocation Skills instead Trigger Spells every 2 seconds)<br>祈願技能在觸發法術期間無法獲得能量 (Invocation Skills cannot gain Energy while Triggering Spells)<br>祈求法術消耗50% 更少能量〔套用數值〕 (Invoked Spells consume 50% less Energy) | 主題 冷卻、範圍、持續時間與觸發 | 17672 |
| 49547 | 創傷信仰 (Scarred Faith) | 5% of Physical Damage prevented Recouped as Energy Shield per monster Power〔繁中待核對〕<br>能量護盾不會充能 (Energy Shield does not Recharge)<br>你無法透過自然回復獲得能量護盾 (You cannot Recover Energy Shield from Regeneration)<br>你的能量護盾不能回復超過護甲 (You cannot Recover Energy Shield to above Armour) | 主題 生命與回復、防禦、抗性與承傷、暴擊與傷害條件 | 28002 |
| 33420 | Trarthan Ingenuity〔繁中待核對〕 | You can use Grenade Skills with any Main Hand Martial Weapon〔繁中待核對〕<br>Grenade Skills require consuming 10 Mana Flask charges〔繁中待核對〕 | 主題 魔力、精魂與成本、攻擊、武器與投射物、藥劑、護符與資源層數、陷阱、擲彈、潛行與伏擊 | 56978 |
| 41861 | 可信之情 (Trusted Kinship) | 你可以擁有兩個不同類型的盟友 (You can have two Companions of different types)<br>30% more Reservation Efficiency of Companion Skills〔繁中待核對〕<br>20% less Reservation Efficiency of non-Companion Skills〔繁中待核對〕 | 主題 魔力、精魂與成本、召喚、同伴、圖騰與變形 | 2582 |
| 14540 | 烈士意志 (Unwavering Stance) | 不會被輕微暈眩 (Cannot be Light Stunned)<br>Hits taken while Sprinting only cause 35% Heavy Stun buildup〔繁中待核對〕<br>Movement Speed bonus from Sprinting is halved〔繁中待核對〕 | 主題 移動、攻速與施法速度、暴擊與傷害條件、中毒、流血與其他異常 | 16845 |
| 33369 | 瓦爾冥約 (Vaal Pact) | 50% more amount of Life Leeched〔繁中待核對〕<br>Leech Life 67% less quickly〔繁中待核對〕<br>無法從偷取以外方式回復生命 (Cannot Recover Life other than from Leech)<br>當未保留生命滿時，生命偷取效果不會被移除 (Life Leech effects are not removed when Unreserved Life is Filled) | 主題 生命與回復 | 54818 |
| 47759 | 滅世之語 (Whispers of Doom) | 你可以造成 1 個額外詛咒 (You can apply an additional Curse)<br>詛咒啟動延遲變為雙倍 (Double Activation Delay of Curses) | 主題 詛咒、印記、捷與戰吼 | 62677 |
| 49363 | 荒野湧浪咒 (Wildsurge Incantation) | 風暴和 植物法術: (Storm and Plant Spells:)<br>造成 50% 更多傷害 (deal 50% more damage)<br>50% 更少消耗 (cost 50% less)<br>擁有 75% 更少持續時間 (have 75% less duration) | 主題 魔力、精魂與成本、暴擊與傷害條件、冷卻、範圍、持續時間與觸發 | 46628 |
| 59451 | Withering Disintegration〔繁中待核對〕 | Withered you inflict also increases Chaos Hit Damage Taken〔繁中待核對〕<br>You deal no Damage over Time〔繁中待核對〕 | 主題 防禦、抗性與承傷、法術、元素與穿透、暴擊與傷害條件 | 46554 |
| 52 | 狂熱者的誓言 (Zealot's Oath) | 從回復溢出的生命恢復會套用在能量護盾 (Excess Life Recovery from Regeneration is applied to Energy Shield)<br>能量護盾不會充能 (Energy Shield does not Recharge) | 主題 生命與回復、防禦、抗性與承傷 | 39131 |

## 屬性點（305）

| 節點 ID | 名稱 | 詞綴 | 昇華／選項／附註 | 相鄰節點 ID |
| --- | --- | --- | --- | --- |
| 722 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3419, 15775, 25565, 29959, 31765 |
| 1140 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 13828, 15507 |
| 1200 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2617, 18353, 20874, 30300, 51718, 53822, 59785, 62313 |
| 1207 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 13397, 38323 |
| 1433 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 95, 15782, 31238, 34840, 43893, 44733, 48530 |
| 1826 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 39037, 60685 |
| 2408 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6792, 35534, 35696, 42118, 56761 |
| 2582 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 20649, 27705, 41861, 48116, 53272, 56847 |
| 2847 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 364, 34813, 45272, 52125, 54099, 55802 |
| 2864 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 13279, 32564, 39564, 54818, 61657 |
| 3025 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 14543, 25594, 36782, 38732 |
| 3041 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 858, 19240, 53697, 59795 |
| 3251 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3628, 10131, 33292, 40313, 45319, 48736, 61905 |
| 3446 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8171, 21670, 27082, 32349, 41147, 58088, 62498 |
| 3463 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4328, 26885, 28021, 42379 |
| 4059 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2446, 9510, 10382, 18744, 25557, 42339 |
| 4140 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 296, 4725, 15801, 33722, 57273, 59093 |
| 4203 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 30555, 42076, 42736, 49046, 59603 |
| 4328 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3463, 21208, 24165, 39105, 44628 |
| 4456 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4776, 32427, 34058, 42127, 57710 |
| 4527 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 25591, 34626, 44017, 52298, 54701, 59945 |
| 5314 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10079, 14543, 29009, 29391, 54733 |
| 5702 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 13411, 24647 |
| 6015 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 35426, 38323, 51248 |
| 6744 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 483, 10156, 49357 |
| 6772 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16460, 60505 |
| 7526 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 18757, 21572, 24210, 25100, 29320, 43044, 49993, 54975, 61976 |
| 7628 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 23650, 26520, 28370, 36170, 41646 |
| 7741 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 42500, 59915 |
| 8406 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5692, 35426, 48305 |
| 8493 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 23373, 27240, 45824, 54099, 54437, 64471 |
| 8569 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7405, 8540, 31950, 46034, 47177, 49046, 55507 |
| 8600 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4015, 26568, 27439, 31650, 43778, 44406, 47429, 61490 |
| 8616 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 36746, 43576, 46819, 57710 |
| 8975 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 53960, 61196 |
| 9485 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 56216, 60685 |
| 10100 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 23307, 25300, 47263 |
| 10131 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3251, 14127, 33345, 37876, 44669, 46554, 50755 |
| 10156 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6744, 28950, 53396, 59795 |
| 10247 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 28370, 28510 |
| 10382 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4059, 13696, 22152, 37787, 41645, 48736 |
| 10909 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16489, 33053, 48401 |
| 11248 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 21568, 22270, 35831, 44872, 46380, 48387 |
| 11604 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 17088, 17367, 21713, 29408, 52765, 56045 |
| 11672 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 39037, 40783, 47177, 48030, 58115, 65393 |
| 11679 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7424, 8480, 9426, 15885, 29148, 44372, 61042 |
| 11741 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 17282, 20791, 30494, 31159, 39131, 41701 |
| 11825 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6530, 10648, 27500, 42794, 47374, 54984 |
| 12253 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 14658, 16401, 24656, 32183, 35696, 41017, 52501 |
| 12890 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2091, 26432, 42118, 55275 |
| 13241 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 39732, 48670, 51921, 55746 |
| 13279 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2864, 31566, 37612, 61657 |
| 13397 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1207, 3936 |
| 13411 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5702, 34136, 48198, 55276 |
| 14262 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1494, 15671, 21945, 34623, 41017 |
| 14267 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3640, 15671, 28976, 30808, 46431 |
| 14340 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6714, 26319, 26786, 39839, 58109 |
| 14446 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 45111, 47976, 50121, 53756, 58022, 61403, 64705 |
| 14543 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3025, 5314, 46819, 49512 |
| 14654 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6222, 14459, 16311, 21017, 22616, 44787, 52807, 58295 |
| 14658 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1631, 12253, 22517, 26598, 52053, 57945 |
| 15182 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 12526, 18801, 33613, 35225, 54818, 56608, 65322 |
| 15507 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1140, 48401 |
| 15671 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 14262, 14267, 28859, 46431, 48773 |
| 15775 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 722, 11598, 15343, 30808, 44891, 46171 |
| 15782 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1433, 46628, 53675, 56703 |
| 15885 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 11679, 12367, 22783, 42680, 49512, 56956 |
| 16168 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 25374, 54232, 55478 |
| 16387 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16705, 17088, 24958, 51741 |
| 16460 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6772, 24825, 28992, 43746 |
| 16484 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10927, 18923, 20504, 41770, 42250 |
| 16489 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10909, 28556, 48568, 49799 |
| 16705 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5766, 16387, 25851, 34621, 42379 |
| 16725 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 13474, 27373, 34210, 36629, 54811 |
| 16845 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 14540, 22975, 52298, 57703, 63114 |
| 17088 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7054, 11604, 11871, 16387, 42750, 51416 |
| 17118 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 18923, 27078, 27493, 38814, 62510 |
| 17248 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 53960, 55342 |
| 17468 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 22616, 53405 |
| 17672 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 11230, 20861, 35896, 38732, 47754, 64427 |
| 17702 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 20467, 20952, 27262, 51048, 58388 |
| 18407 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 22419, 47555 |
| 18448 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6872, 30141, 30457, 47263, 59039 |
| 18882 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 24045, 26786, 29941, 30047 |
| 18923 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8789, 9085, 16484, 17118, 24922, 28101, 39570, 46402, 61976 |
| 19240 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3041, 4847, 46358 |
| 20115 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 24420, 30258, 49734, 51821, 63243 |
| 20874 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1200, 28982, 30141 |
| 20952 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 17702, 23209, 28142, 34201, 35359, 38463 |
| 21274 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1019, 3995, 18115, 24963, 39298, 56978 |
| 21280 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 28050, 30047, 40630, 56325, 61312 |
| 21387 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3988, 42111, 53719, 63114 |
| 21568 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1040, 11248, 26300, 30494, 41105, 45354 |
| 21746 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 32701, 43691, 46782 |
| 21755 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 9825, 11410, 19223, 24009, 48635, 52274, 56608, 61281, 62051 |
| 21762 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 28175, 28304, 32314, 51561 |
| 22419 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4739, 18407 |
| 22558 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 20547, 48745, 51052, 55933, 62378 |
| 22616 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 14654, 17468, 19122, 41615, 48631, 51052 |
| 22928 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 27373, 38323 |
| 22975 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5800, 16845, 27439, 34671, 41739, 49023, 51702 |
| 23307 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10100, 18374, 53785, 56757, 59886, 59945 |
| 23382 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8982, 9065, 9884, 17505, 35408, 44495, 54297, 59093 |
| 23570 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 38646, 41031 |
| 24165 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4328, 8908, 9069, 25557, 55901 |
| 24287 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5305, 15625, 24786, 34015 |
| 24647 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5702, 27955, 30634, 43691, 53149, 56045 |
| 24786 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4378, 12893, 21225, 24287, 30657, 58848 |
| 24825 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16460, 29479, 60738 |
| 24922 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 12451, 17077, 18923, 34201, 64488 |
| 24958 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5163, 9050, 16387, 41877, 49652, 52464 |
| 25374 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16168, 45969, 53589 |
| 25557 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4059, 6079, 24165, 26804, 29763, 41029, 55668, 59651 |
| 26432 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 12890, 20766, 27500 |
| 26598 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 144, 14658, 19880, 23915, 32701, 33366, 37695, 54176 |
| 26786 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 14340, 18882, 30820, 42250, 48568, 64352 |
| 27082 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3446, 24646, 53719, 57880 |
| 27296 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3949, 11275, 18684, 29573, 30118, 59777, 59785 |
| 27373 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16725, 22928, 51369, 53405, 64284 |
| 27439 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8600, 22975, 45075, 64870 |
| 27500 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 11825, 26432, 35901, 42658 |
| 27705 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2582, 3543, 20787, 39495, 48773, 64990, 65212 |
| 28002 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2653, 2955, 18441, 20499, 32194, 42452, 49547, 49938 |
| 28050 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 21280, 53539, 55598, 60505, 63888 |
| 28175 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 21716, 21762, 46931, 48026, 63725, 64471 |
| 28304 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 21762, 37258, 49444, 52556 |
| 28370 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7628, 10247, 11916, 14997, 37450, 63526 |
| 28510 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10247, 45969, 56910, 61438 |
| 28556 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 9941, 16489, 59881 |
| 28982 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8800, 15698, 20874, 31295, 32845, 37113, 41768, 45226 |
| 29009 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5314, 29391, 45570, 59362 |
| 29148 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6752, 11679, 21606, 34840 |
| 29240 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10881, 31977, 55668, 57513 |
| 29479 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 24825, 34136, 44239, 50469, 55227 |
| 29517 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 18818, 22115, 32701, 65009 |
| 29611 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 28201, 30554, 32474, 41768, 49830, 61393 |
| 30047 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 18451, 18882, 21280, 41538, 45650 |
| 30141 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 18448, 20874, 20989, 51749 |
| 30494 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 11741, 21568, 39710, 49938 |
| 30555 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4203, 53960 |
| 30657 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6842, 16602, 24786, 32891, 38463, 58848, 59064 |
| 30808 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7473, 14267, 15775, 31471, 35284, 42974 |
| 30979 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8631, 12610, 20718, 44733, 46358 |
| 31238 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1433, 10452, 25058, 42825, 45918, 48552 |
| 31765 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 722, 14793, 31840, 36231, 41886, 57821, 59538 |
| 31903 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 34747, 35265, 37258, 37612, 38876, 45137, 56605 |
| 31950 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8569, 21080, 58329 |
| 32183 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4806, 12253, 28371, 34717, 49996 |
| 32194 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 28002, 29652, 36478, 49357, 50558, 55933 |
| 32474 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1130, 29611, 31290, 32549, 36025, 47931, 55888, 61942 |
| 32701 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 21746, 26598, 29517, 43877, 50469 |
| 33463 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 31286, 41877, 45304, 46442, 49996, 55377, 58593 |
| 33722 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4140, 27980, 47931, 55048, 55635, 61811 |
| 34015 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10472, 14882, 22927, 24287, 48116, 54984, 55279, 59083 |
| 34058 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4456, 31644, 36286, 56935, 59376 |
| 34136 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 13411, 24239, 29479 |
| 34201 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7201, 17316, 20952, 24922, 30143, 30905, 56729 |
| 34840 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1433, 16498, 27674, 29148, 48618, 48828 |
| 35265 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 17294, 31903, 51299, 62640 |
| 35426 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6015, 8406, 48631 |
| 35696 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1020, 2408, 10267, 11504, 12253, 24070, 64064 |
| 35896 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 17672, 47155, 53266, 55668 |
| 35901 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6951, 12120, 27500, 41096, 62464, 63888, 65059 |
| 36629 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16725, 26532, 44659, 51921, 53373 |
| 37258 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 18221, 18489, 28304, 31903, 33882, 45585, 58815 |
| 37612 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6523, 13279, 21982, 31903 |
| 37629 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8248, 41338, 48305, 55933 |
| 38143 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 43746, 56651 |
| 38323 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1207, 5710, 6015, 22928 |
| 38463 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 20952, 21111, 22329, 23162, 29285, 30657, 34898, 43522, 60085 |
| 38707 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3723, 11464, 24430, 28564, 33203, 47263, 49734 |
| 38732 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3025, 17107, 17672, 25594, 42290, 62723 |
| 38814 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 17118, 19288, 22188, 39298, 43431 |
| 38856 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2071, 21081, 49357, 50423, 56090 |
| 38876 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16385, 31903, 54923, 57846, 61490 |
| 39037 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 517, 1826, 11672, 22691, 57710 |
| 39131 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 52, 11741, 43588, 47931, 55596 |
| 39298 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 21274, 23153, 38814 |
| 39710 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 12232, 30494, 33045, 51821 |
| 39886 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 47555, 56935 |
| 40783 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 11672, 15358, 17711, 21540, 24035, 57710, 63009 |
| 41017 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1801, 7294, 12253, 13864, 14262, 45012 |
| 41029 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 13748, 22219, 25557, 25827, 44563, 46034, 50336 |
| 41031 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 23570, 54232 |
| 41646 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7628, 14091, 48670, 55231 |
| 41768 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 28982, 29611, 31964, 37484, 46399, 53123 |
| 41877 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 12078, 24958, 33463, 51006, 53958, 54678, 64601 |
| 42118 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2408, 10733, 11509, 12890, 24269, 43102, 43147, 49485, 57518 |
| 42250 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16484, 20049, 22976, 26786, 27853, 44014, 65176 |
| 42350 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 59779, 61438 |
| 42379 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3463, 4552, 16705, 25520 |
| 42500 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7741, 59881 |
| 42658 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 27500, 37568, 63566 |
| 42736 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4203, 60685 |
| 43044 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7526, 21495, 24843, 32135, 38678, 63566 |
| 43691 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 21746, 24647, 31288, 46146, 55270 |
| 43746 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16460, 38143 |
| 44343 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 52980, 55276 |
| 44344 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 26614, 28092, 39935, 61042 |
| 44495 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 23382, 25570, 48552, 50104 |
| 44659 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 36629, 54232 |
| 44733 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1433, 10742, 13500, 28087, 29432, 30979, 33979, 57373 |
| 44872 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3363, 4970, 11248, 22949, 46628 |
| 45885 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4345, 13359, 23091, 45497, 54521, 59362 |
| 45923 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 50084, 52319 |
| 45969 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 25374, 28510, 28693 |
| 46034 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8569, 10552, 31517, 41029, 50574 |
| 46358 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 19240, 30979, 50423, 59376, 61615 |
| 46554 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10131, 15876, 31169, 36379, 42999, 48611, 50816, 59451, 62677 |
| 46628 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 15782, 20848, 40377, 40894, 44872, 49363 |
| 46819 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3472, 8616, 13909, 14543 |
| 47168 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2508, 6006, 50104, 54521, 55412 |
| 47177 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8569, 11672, 39987, 42064 |
| 47263 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10100, 18448, 38345, 38707, 58295, 60064, 60068 |
| 47555 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 18407, 39886, 51184, 53697 |
| 47931 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 9324, 19563, 32474, 33722, 39131, 53329, 63170 |
| 47976 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 14446, 23046, 32443, 49976, 58779, 59538 |
| 48116 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2582, 18624, 21112, 34015, 59368, 63192 |
| 48305 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6898, 8406, 37629, 52319 |
| 48401 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10909, 15507, 35987, 61312 |
| 48552 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 14686, 23825, 31238, 43036, 44495 |
| 48568 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16489, 26786 |
| 48631 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 22616, 35426, 59006 |
| 48635 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 21755, 31869, 54985, 63526 |
| 48670 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 11329, 13241, 41646, 51299, 53589, 64995 |
| 48736 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3251, 10382, 61403 |
| 48773 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 15671, 27705, 34497, 39569, 41873, 42226, 44776, 52800 |
| 49046 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4203, 8569 |
| 49357 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6744, 32194, 38856, 51618, 58651 |
| 49512 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5936, 14543, 15885, 21560, 51194 |
| 49657 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 14572, 43578, 54417, 57774, 58109, 63526 |
| 49734 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 511, 9414, 10824, 15913, 20115, 32768, 38707, 46741 |
| 49938 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 15580, 18822, 28002, 30494, 51328, 51795 |
| 49996 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 32183, 33463, 38215, 47831 |
| 50104 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5695, 11284, 32745, 37594, 44191, 44495, 46742, 47168 |
| 50423 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 23364, 38856, 46358, 56547 |
| 50469 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 29479, 32701 |
| 51048 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 17702, 30910, 33255, 33946, 43843, 49231, 58814 |
| 51052 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 761, 22558, 22616, 51183 |
| 51299 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7922, 11257, 19802, 35265, 43461, 44419, 46475, 48670 |
| 51561 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 17999, 21762, 25312, 40321, 62498 |
| 51741 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5655, 15424, 16387, 57230, 57821, 64927 |
| 51821 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6416, 20115, 25014, 39102, 39710, 65509 |
| 51921 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1865, 5920, 13241, 20350, 36629 |
| 52125 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2847, 21721, 26648, 49406, 54282 |
| 52298 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4527, 16845, 29041, 31805, 52126, 53308 |
| 52319 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 45923, 48305 |
| 53396 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10156, 64370 |
| 53405 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8693, 16090, 17468, 26798, 27373, 31419 |
| 53589 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 25374, 48670 |
| 53697 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3041, 47555 |
| 53719 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10671, 14511, 21387, 27082, 58117, 59777 |
| 53960 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8975, 17248, 30555, 49220 |
| 54099 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2847, 4784, 8493, 16111, 23888, 28492, 36522, 55700 |
| 54232 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7721, 16168, 41031, 44659 |
| 54282 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 11066, 17867, 29675, 38270, 52125, 52746, 56608 |
| 54417 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 49657, 59881 |
| 54521 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 13537, 22141, 22185, 45885, 47168, 58789 |
| 54811 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4128, 4882, 16725, 36163, 57703 |
| 54818 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2864, 15182, 21468, 33369, 46887, 59480, 63360 |
| 54984 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 11825, 18055, 34015, 34702, 36576, 37951, 44932, 55118 |
| 55276 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 13411, 44343 |
| 55342 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10364, 17248 |
| 55668 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 25557, 29240, 35896, 41437, 55420, 58002 |
| 55802 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2847, 3282, 3717, 23702, 58814 |
| 55933 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10372, 22558, 32194, 37629, 39540, 60886 |
| 56045 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 11604, 24647, 38676, 61196, 62841 |
| 56216 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 9485, 44871 |
| 56608 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 15182, 21755, 54282, 56978 |
| 56935 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 34058, 39886, 57710, 60230 |
| 56978 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 21274, 22533, 24367, 33420, 40341, 56608, 64665 |
| 57703 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16845, 19674, 38130, 39621, 54485, 54811 |
| 57710 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4456, 8616, 15618, 39037, 40783, 53975, 56935, 58090 |
| 57821 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1499, 25070, 26034, 31765, 33404, 38212, 51741, 60184, 62542 |
| 58109 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4846, 14340, 17686, 49657, 59281, 65424 |
| 58295 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1170, 14654, 23930, 24339, 28214, 47263 |
| 58329 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5188, 31950, 56360, 56638, 61196 |
| 58814 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 244, 12465, 26830, 26952, 31626, 45494, 51048, 54675, 55802 |
| 59093 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4140, 4621, 5088, 14110, 23382, 25890, 45202, 53444 |
| 59362 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 29009, 41669, 45885, 50720, 62677 |
| 59376 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1543, 15969, 34058, 46358 |
| 59538 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 5797, 13701, 31765, 34912, 38944, 47976 |
| 59777 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 10362, 13937, 17791, 27296, 53719 |
| 59785 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1200, 8852, 21291, 25162, 27296, 33452 |
| 59795 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3041, 10156, 11861 |
| 59881 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 28556, 42500, 44605, 54417 |
| 59945 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 4527, 21684, 23307, 45327, 64807 |
| 60505 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 6772, 18831, 19808, 22049, 28050, 65009 |
| 60685 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 1826, 2254, 9485, 42736 |
| 61042 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 11679, 37608, 44344, 54453 |
| 61196 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8975, 12925, 13419, 32545, 55088, 56045, 58329 |
| 61312 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 21280, 48401, 56841 |
| 61403 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 14231, 14446, 17602, 45377, 48736, 56349, 64705 |
| 61438 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 28510, 42350 |
| 61490 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 8600, 10305, 38876, 44707 |
| 61976 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 2200, 7526, 18923, 36298, 38966 |
| 62498 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 3446, 7716, 12255, 14790, 21390, 41363, 51561, 61938 |
| 62677 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 11736, 11873, 28256, 36639, 46554, 47759, 59362 |
| 63114 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 16845, 18073, 21387, 24477, 26176, 35048, 60938 |
| 63526 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 28370, 29558, 48635, 49657, 60191 |
| 63566 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 30871, 42658, 43044, 62350, 65207 |
| 63888 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 9275, 11882, 26068, 28050, 35901, 61356 |
| 64370 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 13855, 53396 |
| 64471 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 7094, 8493, 28175, 33065 |
| 65009 | 能力 (Attribute) | 增加 5 點任意屬性 (+5 to any Attribute) | [1]：力量 (Strength)／+5 力量 (+5 to Strength)<br>[2]：敏捷 (Dexterity)／+5 敏捷 (+5 to Dexterity)<br>[3]：智慧 (Intelligence)／+5 智慧 (+5 to Intelligence)<br>主題 屬性與門檻 | 29517, 31855, 35644, 45712, 60505, 61373 |
