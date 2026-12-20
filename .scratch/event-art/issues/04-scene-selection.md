# 中洲事件的场景选图与书院、礼议会分用

Record: implementation
Category: enhancement
Status: ready-for-agent
Execution: completed
Assignee: Codex
Blocked by: none
Validation: STATIC_PASS
Evidence: [第四批核对](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-20-event-art-04/部署核对.txt>)

## Result

部署 `e9372d042ef15a588db2409aa21ef846`。第四批覆盖 27 份事件脚本中的 96 个事件。95 个事件首次调整，《川中书院的学额》改配。四批累计 147 个不同事件。

[按国家、事件组和画面查图](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-20-event-art-04/事件选图.html>) · [第四批清单](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-20-event-art-04/第四批-96项.csv>) · [全批次清单](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-20-event-art-04/全批次-147项.csv>)

- 19 个事件优先采用原版素材，66 个复用已有 MOD 插画。听议、争论和请愿允许重复。登莱《远北的旧账》保留捕鲸，作为北方海域的背景。
- 《呈文答问》沿用 `nesnd_ming_petition_assembly.bk2`，用于川中教习呈章程、请任学政、各省请求增额。《礼议会陈词》使用 `nesnd_ming_legislature.bk2`，用于远南八项法律请愿。两段均为 1700 × 1200，30 帧每秒，300 帧，无声。沿用既有资源白名单。
- 敦煌和谈、唐衣大食与远南的外交答复按正文变量区分签约与拒绝。另有五个事件按扩展内容选择印刷、造船和矿井画面或备选画。文化条件不成立时保留原图，法国和墨西哥不改。
- 208 次选择核对均恰好命中一支。还原图片块后逐文件与备份比对，事件其余内容一致。脚本交叉检查、静态检查和 vic3-tiger 对改动文件未发现新增诊断。尚未实机验证遮罩与动画播放。
