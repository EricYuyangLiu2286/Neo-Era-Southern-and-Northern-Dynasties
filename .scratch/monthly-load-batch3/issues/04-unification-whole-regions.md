# 逐鹿整州计分与介入提示

Record: implementation
Category: enhancement
Status: ready-for-human
Execution: completed
Assignee: Codex
Blocked by: none
Validation: STATIC_PASS
Evidence: [计分和提示验证](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-11-29-monthly-load/逐鹿完整地区/verify.py>)

## 现象与期望

同一阵营分持的半州各计零分。领袖没有完整州时无法接收成员分数。有中洲领地而完整持有不足三个地区的国家需要在全球日志状态中看到提示。

## 原因

旧计分先从领袖给属国与集团成员标记，再逐个州域比较阵营。全局日志的状态没有所属国，须从查看者取国家才能显示本国提示。

## 改了什么

95 州范围收集时按国家累计直接完整持地，拆州只登记有地。先标记有完整州的争雄领袖，再让持地国向本国、最高宗主或有效集团领袖归分。已删除生成的逐州重复计分脚本。按钮检查实时三州资格，地图直接读取原生 is_split_state。全球日志四个阶段均可附加本国提示。已具资格者只显示持地事实。

## 怎么复测

运行证据链接中的脚本，以正式源目录为参数。覆盖同阵营拆州、成员分数、领袖无完整地区、失地清理、0/1/2/3与69/70/94/95州、不同出场顺序及双语文本。原版 common/achievements/base_achievements.txt:108 使用 is_split_state；原版 je_iberia_reason 按 GetPlayer.GetCustom 显示本国文字。

## 遗留问题

提示与阵营计分取本月快照，按钮点击使用实时领土。此次仅做游戏外检查。
