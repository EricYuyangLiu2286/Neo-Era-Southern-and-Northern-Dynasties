# 五类大型周期入口

Record: implementation
Category: bug
Status: ready-for-human
Execution: completed
Assignee: Codex
Blocked by: none
Validation: STATIC_PASS
Evidence: [第三批交付与检查](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-11-29-monthly-load/交付-第三批.md>)

## 现象与期望

作者反馈过月卡顿。第三批处理印度起义、两本复国日志、中国统一大势、公民路线和中华帝国土改。

## 原因

土改在同次采样中多次扫描相同人口，公民工程按不同方案重复计算开放条件，单个准备中的起义也要经过整套地区分派。见改前 `common/scripted_effects/nesnd_cne.txt:1102`、`nesnd_civic.txt:689` 及 `nesnd_india_uprising_generated.txt:1072`。

## 改了什么

印度单案直接读取活动地区；复国使用原生文化人口及当月选址；统一从 95 州业主名单筛选；公民项目按资格及活动状态分流；土改一次扫描归并国家与州的采样。逐文件依据、生成器和核验结果见交付记录。

## 怎么复测

用工作台报告中的同版父提交与候选重跑 lint、交叉检查、Tiger、周期统计、印度生成检查及分支／算术回归。

## 遗留问题

统一入局仍按原国序检查名单，以保留当月联盟连锁。原生文化人口的内部舍入和过月实际秒数均没有运行时证据。
