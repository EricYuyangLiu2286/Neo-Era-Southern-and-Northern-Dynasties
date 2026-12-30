# 02　希腊经济时限与第二故乡
Record: implementation
Category: bug
Status: ready-for-agent
Execution: completed
Assignee: Codex
Blocked by: 01
Validation: STATIC_PASS
Evidence: [复核与差异](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-29-greece-journal-plan/implementation/economy-revision/经济线复审.md>) · [SHA-256](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-29-greece-journal-plan/implementation/economy-revision/written.json>)

## 现象与期望
“各段限时，达标即可提前进入下一段”。作者明确反对另设连续保持期。

## 原因
旧版 common/scripted_effects/nesnd_greece.txt 第 1781、1798 行到期关闭全链。旧版 .503 还按月计数，资格中断归零。

## 改了什么
- common/journal_entries/nesnd_greece.txt 用原生时限与结果衔接。
- common/scripted_effects/nesnd_greece.txt 去掉经济手写时钟及第二故乡累计月数。
- common/scripted_triggers/nesnd_greece.txt 使用商品产量排名。
- common/script_values/nesnd_greece.txt 只按当前境外持有额比较。
- common/on_actions/nesnd_greece.txt 取消经济月调度。
- common/ai_strategies/nesnd_greece.txt 放开产业引导并补齐民用商品。
- common/technology/technologies/nesnd_greece.txt 补专用策略的基础加权。
- common/static_modifiers/nesnd_greece.txt 乙段增加影响力。
- events/nesnd_greece.txt 删除 .503 的连续等待。
- common/scripted_buttons/nesnd_greece.txt 审议时锁定登陆州。
- nesnd_greece_l_simp_chinese.yml 更新中文引导与达标文字。
- nesnd_greece_l_english.yml 同步英文。

## 怎么复测
连续错过前两期仍可进入丙段。境外领先无需建造本国工厂。检查 .503 实际人口与本土归属。

## 遗留问题
未实机观察 AI 和末期跨国比较开销。旧军事分支与新国际方案另议。

## Result
本次经济修改已写入正式源。未启动游戏、部署或提交。