# 恢复开发、DEBUG、版本保存与交付

**项目当前状态见 [docs/agents/STATUS.md](../../docs/agents/STATUS.md)。** 本页是任务索引；下面各段的“当前”“最新”均为写入时的历史入口，按时间倒序。

2026-11-10：全部任务已由作者测试完毕，各条原有的 STATIC_PASS、未开游戏、待复测等字样已统一改为“测试完毕”。作者结束除法国后继内容以外的全部任务记录。已交付的标为 completed，未实施的（08 原始欠账、[南朝立场](../south-allegiance/map.md) 01–07）标为 rejected。最新为 [87 西秦开局营产修正案](issues/87-qe1-estate-amendments.md)。

[任务64 · 洞庭《接旗》主菜单](issues/64-dongting-main-menu.md) 已替换任务63占位画面，场外解码通过。

[任务63 · 主菜单主题第一步](issues/63-main-menu-theme-spec.md) 已交绘图规格、俄国视频参考帧与「南 · 北」占位主题，待作者提供正式背景。

[任务61 · 宫殿加载画面](issues/61-throne-hall-loadingscreen.md) 已加入原版加载画面候选池，DDS 回读通过。

[任务62 · 成都焚掠加载画面](issues/62-chengdu-loadingscreen.md) 已修正村道与炮位尺度，4K BC2 及全部 mipmap 回读通过。

[任务55 · 事件恢复、退役清理与文本归档](issues/55-event-recovery-and-text-archive.md)：已落实82条批准意见，另清理被替代的旧AI结局；62个事件定义删除，19项适配，2个有效入口保留。842条文字入技能，测试完毕。

[任务51 · USM月度事件与事件恢复审查](issues/51-usm-monthly-events.md)：补 .8–.10 入口及必要条件，保留 .6/.7 原调度。已列82条待确认事件，第二步未实施。测试完毕。

[任务50 · 日志国名、条件与地区文字](issues/50-journal-labels-and-conditions.md)：先修埃及与国计在民生，扩展至83按钮、13日志；现用国名、条件去重/汇总、印度案件显示范围与通用文字已修。测试完毕。

[任务49 · GNG 与参战判定全 MOD 审计](issues/49-play-commitment-audit.md)：审计18文件46处，修复共同入场、干预、日吴、秦边疆、波兰及成功登记；保留国家概率，测试完毕。

[任务48 · HNA 开场选边与参战](issues/48-hna-civilwar-alignment.md)：明确 AI 95% 拥明／5% 独立，修复“已涉及即跳过加入”的 HNA 守卫，测试完毕。

[任务47 · HUS 社会阶序条件显示](issues/47-hus-class-tooltips.md)：四类文化条件改用原生具名提示，保留全部分层逻辑，测试完毕。独立分支提交推送并同步主 MOD，不合并 main。

最新交付：[任务46 · 四份英文与法国古吉拉特](issues/46-english-gujarat.md)。691英文键已全量审阅、330键重写；指定三份古吉拉特领土及法国6舰分舰队已落库。测试完毕。发布提交见WORK/reports/english-gujarat-20261106/release.json。下方任务45“最新玩法”是当时快照。

新对话接手：[任务45 · 开发总结与保留版本](issues/45-development-summary.md)。完整总结在NESND技能references。最新玩法仍为任务44／67c876e；本次只维护文档。

当前工作：[任务44 · 日志操作与地区指标](issues/44-hus-player-flow.md)。本轮只做游戏外验证。

当前交付：[任务43 · 文案、修正图标与可见日志结局](issues/43-prose-icons-outcomes.md)。上一批：[任务42 · 靖难、地区自治与日志修复](issues/42-campaign-followup.md)。

当前入口：[任务41，首局实机报错与俄罗斯边疆](issues/41-runtime-115.md)。

当前入口（2026-11-05）：[任务40，1.15.0 迁移与复国战争、援助、日本日志修复](issues/40-migration-115.md)。以下保留旧版交接记录。

最新入口（2026-11-05）：[任务39，战后流散、团结度州名与两次观察记录](issues/39-diaspora-and-unity.md)。

最新入口（2026-11-05）：[任务38，1891年终档与日本分封](issues/38-save-audit-1891.md)。37个游戏文件已离线复核。任务36–37记录是之前的版本。

当前入口（2026-11-05）：[任务36–37最终交接](../../docs/agents/handoff-20261105.md)。运行错误、本地化、原住民复国及日本团结度已写入主 MOD。主代理复跑A/B/C及整合检查；旧“当前任务”段保留为历史。

当前任务：[35 本地清理、本地化与运行错误](issues/35-maintenance-runtime-localization.md)。最新清理授权已删除旧候选/失败现场/snapshots/runtime，少量关键版与Git历史保留。旧报告路径失效是主动清理结果。外部修复通过，待合入上传后按最新授权观察者五速、存档与日志验收。继续以任务35/新交接为准。

最新交付（2026-11-04）：[任务34](issues/34-canon-route-execution.md)已完成六批国家路线、HUS法律/人口/原住民汗国、各团结度及全部最新steer，主MOD和Git main/远端代码为`f05f063`。测试完毕。187游戏文件＋2任务文档变化，无删除。实际模型与未完成旧任务见任务34和WORK/reports/canon-route-execution-20261104/work-state.md。本页下面的旧“当前”段均是历史，不能回退本次交付。


正在执行：[任务34](issues/34-canon-route-execution.md)。作者意见1—3和后续修订须真正实施并合入。两项SKILL已加入明确模型分工。A1/B1已限定STATIC_PASS，C1即时结算修复已限定STATIC_PASS。A2已冻结待独立测试，B2/C2仍在实现。完整现状以WORK/reports/canon-route-execution-20261104/work-state.md为准，主MOD/main仍b94582e，尚未部署本候选。以下任务33入口为上一已交付版本。

最新入口（2026-11-04）：[任务33](issues/33-regional-development.md)完成外部回归、三国人物/小国路线升级计划与七国建设短链。测试完毕。实际主MOD/main/远端见regional-expansion-20261104报告。任务32波斯/USM已交付。任务31法国印度领土/舰队、日本新增选择仍排队，任务清单61与计划62保留边界。不要从历史断点恢复已完成工作。

Record: execution-map
Updated: 2026-11-01

## Destination

依用户已批准的四阶段顺序整理工程入口、建立 F2、完成受影响范围的实际验收，保留最初版本和各阶段成果到私有 GitHub，最后提交可审查的主 MOD 合并清单。

## Notes

- 用户已进一步授权：先完成原版参考流程、中国女性发型、指定地图细化及 DEBUG 延续，再做完整改革、明吴多结局、编辑器。海外市场退出降低优先级。用户休息期间明确不提问，合理实现选择由代理处理。独立候选、备份、验证和 Git 保存持续执行。2026-11-01最新授权已改为：修复已知BUG、完成必要检查及备份后直接整合主MOD与主Git分支。
- 当前为明确授权的执行图。下列子任务是 implementation，不是默认 wayfinder 决策票。
- 领域与工程职责见 [工程适配](../../docs/agents/engineering-skills.md)。任务字段见 [任务约定](../../docs/agents/issue-tracker.md)。
- 详细设计继续使用 [原始范围账](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/plans/two-empires/12-scope-ledger.md>)和 [批次计划40](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/plans/two-empires/40-batched-debug-and-delivery.md>)。其中旧进度描述以精确候选及本轮结果为准，不删除原账。
- 主 MOD 已备份为 `pre-change-github-f2-entry-20261101T002814Z`。F1 冻结为 `batch-debug-20261031-f1`。本轮 F2 目标为 `batch-debug-20261101-f2`，实际生成/冻结结果在对应任务记录。
- 2026-11-01最新范围优先：接受玩家失国/GAME OVER（包括日本），不要求自动保控续玩。F2别名版及sequence A保留为父链。当前运行resumed-integrated-20261101-a（553文件，SHA 1f0c4f79024eb674d60b2d2cbc2b82e2e7fea56673a55caeb78eb2d421d4650d）。玩家确认和日本旧终局两个独立候选仍UNSELECTED，不集成。

## Tasks

| 任务 | 前置 |
| --- | --- |
| [整理工程入口与交接](issues/01-engineering-docs.md) | 无 |
| [保存原始版本与当前源码](issues/02-github-history.md) | 无 |
| [F2 最小修复与分类复核](issues/03-f2-minimal-debug.md) | 整理工程入口 |
| [集中实机验收](issues/04-engine-validation.md) | F2 候选闭包 |
| [准备交付与主 MOD 合并清单](issues/05-delivery-merge-review.md) | 实机验收、远端保存 |
| [原版参考步骤与女性发型](issues/06-source-first-female-hair.md) | 无 |
| [六地区地图细化](issues/07-map-refinement.md) | 无 |
| [原始欠账继续实施](issues/08-original-backlog.md) | 本批 03、04、06、07完成 |

## Decisions-so-far

- [工程适配](../../docs/agents/engineering-skills.md)：NESND 维护领域约束与验收，Matt 提供工程方法。本地任务跟踪继续保留。
- [F1 合并记录](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/plans/two-empires/evidence/batch-debug-20261031-f1-merge.json>)：日本 A1（含 Lin）、海域、功能本地化及字面 scope 修复已在 F1，旧“待合入本批”描述不再指当前候选。
- [日本设计与保护条件](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/plans/two-empires/evidence/japan-annex-recovery-batch-review.md>)：允许 JAP 被吞并。恢复三政权、人物与第三国保护仍须实测。
- [本轮真实运行](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/plans/two-empires/evidence/runtime-003815-root-observations.md>)：原生JAP退让后GAME OVER已观察。手动“作为观察者继续”后自然恢复三国。这是可接受失败结果及世界机制证据，不改写为自动续玩。
- 先核实际事件顺序：吞并→恢复三个日本政权。林汉涵后续统辖三个日本属国（可任其中一国摄政）。陈东阳刺杀→内战进度跃升→战争。具体条件和成功/失败证据沿实际源码查证，不自动补救或新造剧情。

## Current checkpoint

- 06原版参考/女性发型：completed / ENGINE_PASS，仅认证A同档牧沐子及女群像复现修复、BOM版综合新局牧沐子复核。主MOD玩法未合入。
- 03、04、07均claimed / ENGINE_PARTIAL：综合新局12受改州和初始化已核，真实退让后三国恢复、Lin摄政显示及原生Mar12重载持久已观察。完整人物/关系审计、陈链、实际市场/航行与其余分支仍待。
- 原始版、主MOD起点、F1/F2和6条新candidate分支已远端保存。[Git报告](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/git-resumed-candidates-20261101T014406Z/report.json>)的archive核对均逐字一致，综合提交5edbdf6。主分支只保存文档/support更新，不切换游戏部署。
- 最新实际运行与所有偏差见[恢复记录](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/plans/two-empires/evidence/resumed-runtime-20261101-root-observations.md>)。新局基线和[BOM肖像记录](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/runtime/20261101T014437Z/evidence/Jan1-new-baseline/mu-muzi-newgame.json>)、[Lin重载记录](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/runtime/20261101T014437Z/evidence/Mar12-native-Lin-regency/reload-observation.json>)分别限定证明范围。综合global仍为13 PASS、1 FAIL、3 NOT_RUN，不能标整体验收。

## Not yet specified

- 上述三条既定事件链的顺序、守卫、完成结果和可达性仍需源码/引擎证据，尤其Lin后续统辖与陈案推动内战。
- 实机出现的新差异按已授权闭包修复。原始欠账的未定实现从原有计划与原版源码查证。用户已接受失败、稀缺与破产，经济验收只判断开局功能、难度及真正脚本缺陷。

## Out of scope

旧 DEBUG ONLY 限制已被最新明确任务取代。维持原始设定、数据和已验证机制。本体/工坊仍只读，EAC 素材不搬运。自动救援、保证市场永久无稀缺和保证玩家不败均不是目标。

`f2-player-continuation-20261101-a`（SHA `5b8e98246e52f4d8cb160257e18aa9a4f4e8896e8be7473d618ea0ee9632fd5e`）及 `f2-japan-legacy-20261101-a`（SHA `0332f0dcc72f290b7873f2ae61d222c8f215e5e4f428d56db6a97d7e69213018`）保留为未选用备选及历史工作。各自静态通过不表示接受或将要合并。玩家主动离开后的selection锁中断边界仍仅是备选局限。旧“玩家续玩FAIL”不再约束当前交付。

## Resume evidence

[F1 最终统一报告](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/validation/runs/f1-global-20261101-final/report.md>)：12 PASS、2 FAIL、3 NOT_RUN，未绑定 F1 引擎运行。旧 PHI/陈案/海域实测仅适用于其原版本与场景。
[完整旧交接存档](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/plans/two-empires/archive/engineering-entry-20261101T002933Z/references/active-work.md>)保留此前运行记录。当前进程/窗口必须重新枚举。

旧回合 CUA在Lin夹具操作期间返回“physical Escape”停止信号，故当时停止 UI，Lin 未通过。2026-11-01用户明确 resume 并说明进程关闭，本轮重新枚举进程/窗口后恢复隔离运行。旧窗口与 exec ID 均失效。范围修订前文档保存在[归档](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/plans/two-empires/archive/accepted-failure-20261101T010339Z/manifest.json>)。

## 最新纠正：日志优先收口

进港已正常，停止反复开局/读档/截图。优先修supply按钮预览缺失scope及其他error.log根因，运行外部静态/MCP检查。正式包不含QA覆盖层。已知问题修复与必要检查后直接备份合入。完整规则见技能log-first-delivery.md。原始功能欠账保留，未完成候选不混入本次BUG修复正式包。

## 已整合：日志修复正式包

主MOD已按最新授权备份合入，零文件删除/零冲突，metadata和当前文档保留。供给按钮缺失对象及17处其他清理保护已修。源码23→0，Tiger零新增，MCP4查询通过。正式包无QA覆盖层。详细范围、未新跑引擎及后续功能欠账见WORK/reports/logfix-release-20261101/release-notes.md。此节取代上方旧“主MOD未合入/等待审批”状态。旧阶段记录保留。

## 最新交付：按钮引用保护

[09 按钮修复与用户测试](issues/09-button-reference-guards.md)：完成源码修复和主项目交付，测试完毕，用户自行实机测试。不打开游戏。12个玩法脚本文件修改，53项检查通过，Tiger零新增，MCP四查询通过。该节为当前入口。上方历史进度保留。引用规则集中在技能syntax-and-routing.md。

## Editor rounding 已完成

[10 编辑器舍入修复](issues/10-editor-rounding.md)：正式工具已部署，真实接口外部测试通过。现有12州148建筑组分配正确，主MOD玩法数据未改。测试完毕。

## 最新：南朝反馈修正

[11 南朝立场、文案与危机节奏](issues/11-south-feedback.md)已交付主MOD：HNA战前固定拥明、朝廷无中立/自主、参与国默认钉选、“脆弱的贸易”与日志文风重写。1837下半年起首辅案、1838初保底进入分支、1839初未解决危机推进。陈各结局即时同步两处bar，intro不再清零。测试完毕。完整限制与证据见对应交付记录。

## 最新：战争结算恢复与新政治计划

[12 首都投降与日本崩溃](issues/12-war-collapse.md)完成源码修复和外部检查，主MOD交付。甘肃不改，旧伊犁改西益，襄阳大营提供小幅军事支持。测试完毕。详细范围与静态边界见任务12。前面游戏验收记录只代表各自旧候选。

最新概率与密使要求取代旧HNA/SIH固定明设计，但政治重构尚未实施：[南朝立场与遣使任务图](../south-allegiance/map.md)。当前HNA固定明仍是旧代码行为，不能把计划数字当成已上线配置。

## 最新：中华帝国土改子日志

[13 地权改革子日志](issues/13-cne-subjournals.md)已实施并完成外部核验：土地商品化、国家城市化、22州营产清理，具名拨款确认与政变失败联动。旧进度保留，主日志所有终局统一清理。259项源码检查、Tiger零新增、5项MCP源码查询、两轴复查。ENGINE_NOT_RUN，用户自行测试。南朝新政治计划仍未实施，保留原任务图。


## 最新：信心、原生进度明细与州归属（2026-11-02）

[14 日志入口与帝国人民的信心](issues/14-cne-confidence.md)：修复三个子日志的running自锁并补齐第四个信心日志。1000信心年度消耗/执政恢复/破产，500一次共和起义，0/废君主/原生内战失败。原生明细、少于4州失效及22州失去归属时的按钮/修正清理已完成。测试完毕。详细交付与限制见任务14。任务13的“实现完成”不代表当时子日志曾实机通过，本次以用户反馈补修。


## 最新：原生条件、波兰、朝贡与西秦方案（2026-11-02）

[15 条件展示与波兰修复](issues/15-ui-poland-qin.md)：原生勾叉与全国建筑查询、条件式短状态、USM遣使去重、波兰11项和迟答闭包、商路数值、波斯朝贡历史已完成外部验证。独立写作技能与数值契约已更新。原MOD规则审计、西秦文化清单及实施方案另存WORK。日本保持，测试完毕。实际主MOD/Git交付看任务15的release-notes/main-merge/git-delivery。

## 最新：西秦与唐衣大食（2026-11-02）

[16 西秦与波斯日志群](issues/16-qin-persia-campaign.md)：朝议三日志、文化团结/暴动、恢复故土、三权，以及波斯常驻内政/经济、前途与东西战争路线共12个JE。已完成外部核查和双轴审查。主MOD/Git交付以任务16证据为准。ENGINE_NOT_RUN，用户自行测试。旧记录和南朝新政治待办保留。

## 最新：完整性复查（2026-11-02）

[17 完整性复查](issues/17-integrity-recheck.md)：CNE截图为冷加载未复现的编辑器诊断，缺定义反例已复现。修复真实scope/事件条件、秦解体非对称战争目标、新国人口/科技/军队与文化批次恢复，完成近期英文审校。测试完毕。全局遗留缺项与工具规则差异另列，不宣称全MOD零BUG。

## 最新：日本研究与西秦阶段（2026-11-02）

[18 日本研究／西秦分阶段](issues/18-qin-journal-stages.md)：三份原始来源研究与日本三局面实施方案已保存。日本新玩法尚未实施。西秦开局保留朝议三日志与文化团结，三权/恢复故土后置，旧档已开启内容保留。24条件检查、MCP4与双轴复核通过，测试完毕。日本后续见[开发入口](../japan-development/map.md)。

## 最新：日本修订2与印度研究（2026-11-02）

[19 研究与方案](issues/19-japan-india-research.md)：作者明确JIM＝天皇／林摄政。三国产业、独立发展、文化团结计划已更新。印度原版、当前MOD、原稿与HOI4研究及制度方案完成。本轮只改研究入口与文档，玩法未改。后续见日本与印度开发map。

## 最新：日本与印度关系/结算方案（2026-11-02）

[20 关系与生命周期](issues/20-japan-india-relations-plan.md)：印度逐地区起义、土邦自己的自主议程、法国政体政策、日本宗属/明吴承诺和24类异常出口已纳入计划，原始来源与复核已保存。仅文档修改，尚未实施新玩法。

## 当前：日本候选与作者制度纠正（2026-11-02）

[21 日本实施](issues/21-japan-implementation.md)已写入独立候选，尚未最终测试/合入。[22 制度与中英文案](issues/22-canon-prose.md)已完成外部检查与文案复核。作者最新设定已记录并修改657键，保留旧记录。实际交付和未完成项见WORK/reports/canon-prose-20261102/release-notes.md。未启动游戏。

## 最新：日本实施与共同市场纠正（2026-11-02）

[21 日本实施](issues/21-japan-implementation.md)已完成代码与最终外部检查：25个新日志，866检查、MCP10、Tiger零新增，两轴复核收口。作者明确撤回采购/库存/预付款/履约模块。实际共同市场自然汇合生产和消费。商路条件与联络清理同时修正。实际主MOD/Git与观察者运行状态见任务21报告。测试完毕。

## 最新：西秦变量报错（2026-11-03）

[23 西秦进度条变量保护](issues/23-qe1-variable-guards.md)根据用户实际error.log及1836.3.1存档修复。四个script_value、两条状态文字与完成条件增加缺值分支。原有数值不变。46检查/MCP5/Tiger零新增，测试完毕。用户接手运行，旧隔离副本不改。

## 最新：反馈收口与宗室延续（2026-11-03）

[24 日志与战后结算](issues/24-feedback-restoration.md)：波斯条件/逐州相邻宣称、按钮反馈、西秦周度明细、信心减耗与一次暂缓、共和起义实际战争守卫、明吴倒计时、蜀襄淮结局及宗室补生完成外部检查。测试完毕。印度实施进入下一候选。

## 最新：印度与两司实施（2026-11-03）

[25 印度与宣慰司](issues/25-india-implementation.md)按用户授权实施。484检查/MCP7/Tiger零新增，双轴审查收口，测试完毕。新开局初始化与旧档迁移范围、实际合并结果见对应交付记录。

## 最新：两司后置与边界补测（2026-11-03）

[26 建司门槛与测试](issues/26-commission-boundaries.md)收紧天竺/远山条件，修复清理和启动scope，并补可检出错误的AST边界与反例。任务25的484项不再被表述为全部行为通过。精确覆盖与引擎缺口看任务26报告。


## 最新：观察者日志修复（2026-11-03）

[27 观察者错误修复](issues/27-observer-logfix.md)：按最新授权保留重复JE入口，修复其余已定位scope/解析/角色/全局JE/铁路显示错误。测试完毕。冻结观察者局不改、不重启。实际合入/推送见任务27交付证据。

## 当前交付：CNE拖延压力、原版故障停用与意大利研究（2026-11-03）

[28 CNE与原版故障](issues/28-cne-time-native-ban.md)：信心按完成的五年阶段增加年耗。原版故障入口定点关闭，保留本MOD波兰及历史数据。23外部检查/MCP5/Tiger零新增/数据图不变/两轴审查0剩余，测试完毕。意大利方案已完成、未实施。按完整DLC环境规划。

此前观察者运行已于1866.1.15暂停，完成两机位截图、存档字节核验并正常关闭。终档与完整日志在WORK/reports/observer-finish-20261103/。下次恢复不得沿用上方历史“游戏仍运行”的描述。实际部署和Git指纹见WORK/reports/cne-time-native-ban-20261103/git-delivery.json。

意大利方案最新纠正：LOM是法国主导的伦巴第共和国，佩佩为亲法民族主义历史人物挪用。以法国支持下的整合为优先方向。新增加里波第全链核查及局部替换计划，尚未实现。任务28追加记录，证据WORK/reports/italy-lombardy-correction-20261103/。游戏脚本未改。

## 当前研究交付：法国政治与地区建设（2026-11-03）

[29 法国方案](issues/29-france-political-planning.md)：常规目标IG执政＋合法性50，不检测党派组合。补“宫廷与外省”及共和国分配/右转的条件性路线，保留波拿巴原方向。新增政治难度技能规则。本批仅文档，未实施玩法。后续以WORK/reports/france-politics-plan-20261103/france-development-plan.md为准，不沿用被纠正的组合门槛。

## 2026-11-04四项日志与停战反馈

[任务30](issues/30-journal-war-feedback.md)：东洋绝对计数、德里双条显示、HUS废君入口、行在迁逃/吞并及逐轮停战处理。测试完毕，交付指纹与剩余引擎场景见WORK/reports/journal-war-feedback-20261103/。

- [52 日本国政显示修复及朝鲜子方案](issues/52-jp-politics-ui.md)：测试完毕；朝鲜方案待确认。
- [54 天竺的土地改为成立天竺宣慰司](issues/54-tianzhu-commission.md)：已改为8地区里程碑＋自治领建司＋划归决议。测试完毕。

- [53 朝鲜重建运动研究](issues/53-korea-restoration-plan.md)：研究已交付，global方案待作者审阅，未实施。

- [56 朝鲜重建运动](issues/56-korean-restoration.md)：任务53方案已实施，测试完毕。

- [57 普鲁士共同防卫条件的 country_c_equal 报错](issues/57-prussian-coalition-tooltip.md)：custom_tooltip 包住 any_country，测试完毕。

- [58 外交请求按钮的“永不”与条件提示](issues/58-request-button-tooltips.md)：请求条件按类型拆分，按钮不再依赖隐藏的临时作用域，测试完毕。

- [59 日本国政条面与海峡彼岸治理](issues/59-japan-strait-and-progress.md)：修复条面挤压，实施总督和议事会两种里程碑，保留独立后的交涉，测试完毕。

- [60 美国奴隶制存废之争论与东洲联动](issues/60-acw-slavery-question.md)：以 `REPLACE:je_acw_countdown` 重写为分裂危机条（Monte Carlo 调参，AI 约 1860.5 年爆发、最晚 1872），新增东洲「西岸的砝码」，测试完毕。

- [66 《接旗》默认主菜单](issues/66-main-menu-default.md)：提前注册，接管旧默认背景，保留原版自动选片，测试完毕。

- [67 靖难参战、幕府危局与剧情人物](issues/67-jingnan-participation-and-characters.md)：日本选边、人物保护、征召与战时锁定已实施，测试完毕。

- [68 日志与按钮描述的结局剧透](issues/68-description-spoilers.md)：改共和军日志、西部置省、东征、原住民编户、西境、陈东阳护卫共七键（中英），测试完毕。

- [69 教士秀全的旅途](issues/69-xiuquan-saint.md)：全局人物日志、驱逐按钮、传教条与「追认圣徒」；事件图占位。测试完毕。

- [70 法国后继路线首批](issues/70-france-court-and-provinces.md)：宫廷与外省、共和承接与五年评议已实施。测试完毕。

- [71 远山宣慰司门槛](issues/71-yuanshan-commission.md)：民主＋4个南非直辖地区，去掉开化使命与建筑要求，改自治领并加划归决议，日志加状态行与进度条，测试完毕。

- [72 观察者局报错](issues/72-observer-1826-errors.md)：秀全、重复日志与征兵已修，原版报错和总部港点已核对，测试完毕。

- [73 进度条条面](issues/73-progress-bar-labels.md)：秀全读数与规则分开，已核对全 MOD 中英文，并同步条面与悬停的技能指引。

- [74 打开秀全日志崩溃](issues/74-xiuquan-je-crash.md)：按 1.15.0 原版大名列表的头像上下文修复，测试完毕。

- [75 秀全日志参与国与驱逐](issues/75-xiuquan-neighbours.md)：所在国与邻国共同参与，驱逐按实际陆界选外国州，测试完毕。

- [76 商路筹备按钮条件提示](issues/76-supply-button-tooltips.md)：遣使、通商及结案条件改为中英文玩家提示，测试完毕。
- [77 开局目标推荐国](issues/77-objective-countries.md)：四栏名单和瑞典、普鲁士、奥斯曼、俄国、美国双语国情已更新，测试完毕。
- [78 刺刀之林](issues/78-forest-of-bayonets.md)：双语首段、和议术语及后继日志开头已改，测试完毕。
- [79 东洋之议](issues/79-eastern-question.md)：拒议直入倒计时、双语目标选择器与失败结算已修，测试完毕。
- [81 教士秀全失联](issues/81-xiuquan-disappearance.md)：存档证实淮国灭亡同日退休清理；已补旅途人物保护与原死亡结局兜底，测试完毕。
- [82 鸦片之战的宣战对象与提示](issues/82-opium-instigator.md)：推广国绑定、两语胜败刻度和失败期限已核查。测试完毕。
- [83 战胜鸦片瘾](issues/83-opium-recovery.md)：失控后可累计执行国内戒烟章程 60 个月，完成后解除惩罚。测试完毕。
- [84 共和派起义的双方战争目标](issues/84-cne-republic-wargoals.md)：帝国“镇压起义”、共和军“羞辱（共和派起义）”均由开战效果显式写入；羞辱胜利不再被反吞并。测试完毕。
- [85 暂缓田籍清理的数值](issues/85-land-compromise-modifier.md)：改为威望 −10%、权威 −5%（作者改定）、政治运动吸引力 +15%，结束时十年。测试完毕。
- [86 整理 nesnd_crisis 事件与修正](issues/86-crisis-cleanup.md)：地权危机事件独立成文件并写全选项效果，按系统分段加注释，删孤立事件与无引用修正并归档文字；结构树对比一致。测试完毕。
- [87 西秦开局营产修正案](issues/87-qe1-estate-amendments.md)：两案放行条件改为地主/军队在政府或强大，或儒家文化圈；西秦开局按原版历史写法挂上。另限中华帝国须经 flavorCNE.2/.9/.10 订约。测试完毕。
- [88 西秦比例代表制改为地产投票](issues/88-qe1-pr-to-landed.md)：迁移遗留的比例代表制删除，“改立共和”改授地产投票；游戏外检查通过，待作者复测。
- [89 西秦“席堂与席院”法律](issues/89-qe1-xitang-xiyuan-law.md)：作者构想记录，暂不实施。
- [90 科举投票制](issues/90-keju-voting.md)：四国开局法律、两条修正案、儒林意识形态及民族之春变量清理已完成游戏外检查，待作者新开局复测。
- [91 重组日本诸藩的战争结算](issues/91-japan-war-goal.md)已修复首都占领计时与吴方盟军占领资格，待作者复测占领、投降两路。
- [92 「伪朝禅代」南下选项](issues/92-cne-intervention-option.md)已加入属国禁选原因和内战可能不发生的提示，待界面复测。
- [93 日本三家分封各路线](issues/93-japan-partition-weight.md)已调整靖难选边、恢复保护国、发国书、直接分封与两种东征路径的 AI 权重。
- [100 吴吞并日本后的三家分封](issues/100-japan-partition-after-annex.md)：分封决议在日本被吞并或成为朝贡国以外的吴属国时可用。新增日志“东征”，吴占有九州以外的日本本土而日本尚存时，和平满 6 个月开吞并战，不许议和。发国书的 AI 权重提到 100，AI 的吴在战争中也可发国书。游戏外检查通过，待作者复测。
- [94 南方残余势力条件的报错刷屏](issues/94-holdouts-tooltip-flood.md)：`nesnd_south_unresolved_holdouts` 包上 custom_tooltip，内战事件日期改用当前日期。游戏外检查通过，待作者新开局复测。外国干预日志改为按跟进旗标自动激活，待复测。
- [95 四类加载报错](issues/95-loading-errors.md)已核对波斯规则、补齐文化修正并合并法国失效结局。东亚服装重名来自 EACR 与原版，待作者复测。
- [110 靖难战争南线](issues/110-jingnan-southern-front.md)：新增战斗条件「瘴疠山路」，吴方在内战中进攻滇黔、川南、广西山地时受罚。游戏外检查通过，已部署 `b5273335`，待作者新开局复测。中南半岛附属国转为不参战（A）已按日志按钮入口实施，部署 `bbab5753`，待复测。
- [111 东征日本吴方目标作废](issues/111-japan-reorganization-goal-kept.md)：「重组日本诸藩」的有效条件只剩“吴对存活的日本”，两个入口共用；兑现时按京都、关东、中国、九州四国逐项分封，互不牵连。作者复测仍无目标，推断是 `country_creation` 设置所致，已去掉。游戏外检查通过，已部署 `ab24288d`，待作者新开局复测。
