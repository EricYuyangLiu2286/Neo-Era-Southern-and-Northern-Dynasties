# 按中洲文化复用事件画

Record: implementation
Category: enhancement
Status: ready-for-agent
Execution: completed
Assignee: Codex
Blocked by: none
Validation: STATIC_PASS
Evidence: [部署核对](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-19-event-art-02/阅兵文化分流/部署核对.txt>)

## Result

前两批 8 个首用事件保留。另有 39 个事件接入文化分流，分布在 25 个事件文件。《阅兵》21 项，《递交信件》6 项，《议政》5 项，《讲学》和《启航》各 2 项，《代书铺》《丝厂》《达成协议》各 1 项。

- 以接收国的主流文化判断是否使用中洲题材。唐衣大食适用，法国、墨西哥及由两国成立的国家排除。墨西哥有客家主流文化，保留显式排除条件。
- 呼罗珊援军与独立事件另核对相关方的唐衣政权条件。原 33 处视频、6 处静态图都作为互斥的回退选项。只改画面选择，保留脚本的其他部分和本地化。
- [逐事件清单](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-19-event-art-02/通用事件画/逐事件清单.csv>)区分已接入与待审项。新绘的第三批候选图留在工作台。

部署版本 `2a57d5ddd9f359718346ab6124931c2a`。逐条检查选择条件、资源和回退，逆向替换图块后事件与原文一致。八段 BK2 散列一致。脚本交叉检查、静态检查和 vic3-tiger 与基线相比未发现新增问题。待实机核对动态条件、窗口遮罩与播放。
