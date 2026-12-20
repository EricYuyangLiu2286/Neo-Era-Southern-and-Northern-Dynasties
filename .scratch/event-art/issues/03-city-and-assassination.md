# 厂区、车站、夜巡与陈东阳遇袭

Record: implementation
Category: enhancement
Status: ready-for-agent
Execution: completed
Assignee: Codex
Blocked by: none
Validation: STATIC_PASS
Evidence: [部署核对](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-19-event-art-03/接入核对/部署核对.txt>)

## Result

2026-12-20 部署版本 `59145e83fdada4b97d9034977f4b6f6b`。五段 Bink 2 动画按文件名列入部署白名单。五个事件共六处视频选择，均沿用中洲文化条件和原有静态图回退。

| 事件 | 生效场景 | BK2 文件名 |
| --- | --- | --- |
| usm_civilwar.7 吴祚梦消 | 厂区大火，战火毁去积业 | nesnd_waterfront_fire |
| flavorCNE.3 地权革命胜利 | 港城车站，人口离乡进城 | nesnd_port_railway |
| flavorCNE.13 诸子之乱 | 雨夜巡防，夜间京城戒备 | nesnd_night_patrol |
| flavorUSM.5 陈东阳遇刺 | 暗杀，船舱与宅邸两种中毒情节 | nesnd_assassination |
| nesnd_chen.3 陈公负伤 | 船上枪伤用船舷遇刺，宅邸中弹用暗杀 | nesnd_wharf_ambush / nesnd_assassination |

《陈公负伤》与正文共用 `nesnd_chen_case_residence`，案发时设置并保留四个月。未更改判定、概率和结局。《死士败露》尚未伤人，保留原图。《首辅身后》沿用议政分流。

- 厂门内保留隔火墙、斜向通道和两名逃生者。其余已确认的四段视频、原画、DDS 和预览在最后一次修改前后散列一致。工作台保留 [原画与动画](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-19-event-art-03/原图与重绘.html>)。
- 新增五段共 1500 帧，均从 BK2 回读。20 种文化与地点组合恰好命中一张图，恢复旧画面块后四份事件脚本与 d4f06d21 逐字节一致。检查脚本保存在 [接入核对](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-19-event-art-03/接入核对/verify_integration.py>)。
- 脚本交叉检查、静态检查均与基线相同，vic3-tiger 在本次改动文件中无新增报告。未启动游戏，事件窗口的播放与遮罩仍待实机确认。
