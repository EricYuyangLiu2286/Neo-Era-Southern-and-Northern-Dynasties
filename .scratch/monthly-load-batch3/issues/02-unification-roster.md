# 统一大势按月按名单结算

Record: implementation
Category: enhancement
Status: ready-for-human
Execution: completed
Assignee: Codex
Blocked by: none
Validation: STATIC_PASS
Evidence: [名单、顺序和模型对照](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-11-29-monthly-load/统一月结名单复核.md>)

## 现象与期望

已有 95 州实际业主名单，普通月份直接按名单处理，保留会影响结果的顺序。

## 原因

第三批仍按全球国序处理成员资格，以保住集团连锁与日志成员加入次序；只在全球循环内按名单过滤。

## 改了什么

合并现业主、现日志参与者与需复查的加入或修正持有国。普通月枚举这张表，只有集团领袖变动可能影响本月新加入者，或可能同时登记多个新参与者时才用原顺序。旧状态首次登记一次，手动加入从按钮登记。

## 怎么复测

在正式父提交上比较 lint、交叉检查、Tiger、生成器输出和入局之后的原有脚本。32,048 个顺序模型分别核对 joined、JE 成员顺序及清理结果。

## 遗留问题

引擎未公开同分裁决规则。作者观察到第三批部署后游戏速度明显改善；本次补丁没有单独计时。
