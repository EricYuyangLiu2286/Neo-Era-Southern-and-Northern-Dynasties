# 行在与东渡的通用事件动画

Record: implementation
Category: enhancement
Status: ready-for-agent
Execution: completed
Assignee: Codex
Blocked by: none
Validation: STATIC_PASS
Evidence: [工作台部署核对](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-19-event-art-02/部署核对.txt>)

## Result

| 画名 | 本轮接入 | 资源 |
| --- | --- | --- |
| 达成协议 | nesnd_celestial_collapse.3 | nesnd_ming_covenant.bk2 |
| 递交信件 | nesnd_celestial_collapse.4 | nesnd_ming_envoy.bk2 |
| 讲学 | nesnd_celestial_collapse.5 | nesnd_ming_restoration.bk2 |
| 启航 | flavorCNE.14 | nesnd_cne_eastward_voyage.bk2 |

使用双绯袍签约、递书尚未接手、方巾学者陈说、调整过甲板人物比例的轮船离港四版。资源位于 gfx/event_pictures，原文件名只作引用标识。部署白名单增加 nesnd_ming_*.bk2，其余沿用第一批的规则。

部署 e6624026f463b5a146425285789d23d8。对照 da734f03，事件脚本只改变四处视频引用。八段 Bink 2 共 2400 帧离线回读通过，部署后哈希与核验文件一致。未实机，其他事件仅列入工作台计划。
