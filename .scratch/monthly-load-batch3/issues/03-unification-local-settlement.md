# 中国统一大势取消全球国家遍历

Record: implementation
Category: enhancement
Status: ready-for-human
Execution: completed
Assignee: Codex
Blocked by: none
Validation: STATIC_PASS
Evidence: [统一门槛、范围和集团交界月份的回归检查](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-11-29-monthly-load/统一去全球遍历/verify.py>)

## 现象与期望

已有 95 州业主名单。作者要求去掉全球遍历和多余检测，保住统一宣告门槛。

## 原因

旧脚本按世界国序处理集团入退与同分登记，首次接管时扫全球清标记，日志开启也用 any_country 查参与资格。按钮实际只读取本国阵营完整控制的州域数。

## 改了什么

月结直接处理业主、现参与国与上轮待清理国。按已知名单清旧归属，新领袖先入局，成员按直属领袖资格结算，再落实失地退出。日志开启从同一批地区找有资格的业主，并覆盖已入局后刚失去最后一州的国家。生成器使用同一份地区定义。

## 怎么复测

运行所链接的 verify.py，将正式源目录作为唯一参数。核对 95 个州域各计至多一分、集团交界月份与两种旧国序、69/70 和 94/95 两道边界及拆州归属。改前改后静态 lint、xcheck 输出一致，Tiger 变更文件新增 0 项。

## 遗留问题

领袖退出当月，原先可能立即独立入局的成员最早次月生效；同时登记的同分国家可能更换排名。排名不参与宣告。此次仅做离线检查。
