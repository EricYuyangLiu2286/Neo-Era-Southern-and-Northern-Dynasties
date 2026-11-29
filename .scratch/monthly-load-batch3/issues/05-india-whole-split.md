# 印度统一按完整州与拆州结算

Record: implementation
Category: enhancement
Status: ready-for-human
Execution: completed
Assignee: Codex
Blocked by: none
Validation: STATIC_PASS
Evidence: [脚本与开局历史对照](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-11-29-monthly-load/印度统一整州/verify.py>)

## 现象与期望

印度 30 州域的不同州片重复查同一国家的最高宗主。用户要求每国每月查一次，完整州直接记分，拆州才合计各宗主的省数，同分无人得分。

## 原因

原月结在首次登记与后续每个州片两处取最高宗主。完整州也进入州内候选名单，再按省数选唯一第一名。

## 改了什么

次大陆月结在持地国首次登记时保存本次计分对象，参与统计和计分共用这个结果。完整州直接归直接持有国及对应的计分国。拆州分别保留直接持省最多国与宗主合计最多国，两个口径各自去除并列第一。零省州片仍登记持地国。释放属国后仍立即刷新，使用新的外交归属。

## 怎么复测

从本仓库运行工作台 verify.py，唯一参数为源目录路径。脚本读取基线提交 5f705e2 与当前源文件。1,159 组离线用例及现行 1836 开局历史（30 州、932 省）逐州一致。11 个完整州直接结算，19 个拆州分组比较；81 个持地州片对应 53 个持地国。统一与失效条件所在文件逐字一致。静态 lint、交叉检查与基线相同，Tiger 新增 0 项。

## 遗留问题

开局数字取自地图和外交历史，未执行游戏启动事件，未测量游戏过月耗时。
