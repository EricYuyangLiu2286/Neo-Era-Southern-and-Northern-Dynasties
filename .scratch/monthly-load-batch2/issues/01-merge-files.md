# 同类脚本文件归并

Record: implementation
Category: enhancement
Status: ready-for-human
Execution: completed
Assignee: Codex
Blocked by: none
Validation: STATIC_PASS
Evidence: [交付与逐文件映射](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-11-29-monthly-load/交付-第二批.md>)

## 现象与期望

一个国家的同类触发器、效果、修正分散在多份文件。按同类目录和国家或局势归并，保留玩法。

## 原因

工作台《过月负荷》报告第六节统计了 146 份触发器文件；改前 `common/scripted_triggers/nesnd_ottoman_academy.txt:1` 等 12 份文件分属同一条奥斯曼路线。

## 改了什么

七类目录的 347 份脚本归并到 74 份，减少 273 份文件。每段保留原文件名注释；逐文件映射列出出处、行号和原始 SHA-256。印度现行维护路径、本地化、原版同路径和显式覆盖文件保留。

## 怎么复测

以 `9c50342` 的改前备份与本批代码对照七目录的有序语法树、定义原文、周期统计、lint、交叉检查和 Tiger。具体数字和部署日志见交付记录。

## 遗留问题

本批是布局变更。游戏内过月计算仍由第三批处理。
