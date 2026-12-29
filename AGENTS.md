# 本项目开发入口

> **开工前检查：每次开始任何工作之前，先做这一步。**
>
> 1. 运行 `D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-source/deploy.bat check`；或者直接读取 MOD 文件夹和源目录最外层的 `nesnd_deploy_version.txt`，以及源目录 `update_record.json` 的最后一条记录。
> 2. 三个版本号必须一致。
> 3. 不一致时，立即停止一切工作。查阅 `update_record.json`，判断是否有奇怪的误差（例如 MOD 文件夹被直接修改、部署中断、时间顺序异常），向用户发出警告，等用户指示后才能继续。不要自行运行 `deploy.bat force`，也不要手工改版本号或记录。
> 4. `check` 结束时会列出源目录里尚未提交到 Git 的文件，并标出哪些已经在 MOD 文件夹里。这些都是项目的改动（别的会话或作者留下的），不回退。已经部署的，交付时与本任务一并提交：按来源分开提交，说明里写清来源（会话日志的哪一行，或「作者手改」），不必再问作者。只有两种不提交：来路不明、像是外部恶意注入的改动，先告诉作者；会话日志里仍标「进行中」、尚未部署的别的会话的文件，留给那个会话。（作者 2026-12-05）作者手改的文件不在例外之列：不论是否部署、作者是否还在改，一律提交（作者 2026-12-10）。

## 源目录与 MOD 文件夹

- **源目录**：本文件所在的目录，`D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-source`。保存 MOD 全部内容（运行文件、开发资料、.git）的唯一工作位置。所有修改都在这里进行。
- **MOD 文件夹**：文档下 mod 文件夹中本 MOD 的那个文件夹，即 `D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/mod/Neo-Era Southern and Northern Dynasties`。它是部署产物，只包含运行文件和部署版本号，每次部署都会被完全清空后重建，不得直接修改。
- 所有读写都在源目录进行；MOD 文件夹不得直接修改。
- 需要进游戏测试、读取 error.log 对应的部署版本，或者发布之前，先运行部署脚本（`deploy.bat`，用法见技能 `references/tools.md` §4）。
- **部署许可（作者 2026-12-29）：** 任务开始前确定本任务的部署许可，不要一直询问，但必须在每个会话开始时获得许可并记在会话日志行里，此后按作者的授权行事。没有获得许可的会话不部署；执行代理的提示词不写部署步骤。
- 报告中提到路径时，写明是源目录还是 MOD 文件夹。

## 提交

部署只复制文件，不提交。2026-11-19 有一批改动部署了、也发布了，却一直没有提交，别的工作从 Git 取文件时就漏掉了它。

- 一项任务做完并（在已获部署许可时）部署以后，把本任务改动的文件提交到源目录的 Git 并直接推送到远端 `origin/main`（作者 2026-12-09），再交付。只提交本任务的文件，提交说明写清做了什么。
- 交付报告里写提交号。有文件没有提交的，写明是哪些、为什么。
- `deploy.bat deploy` 结束时会提醒还有哪些文件没有提交。按开工前检查第 4 条处理：已部署的一并提交，交付报告写明提交号；仍未提交的写明是哪些、为什么。
- 任务做到一半先部署测试是正常的，这时不必提交；做完再提交。

## 会话日志

各个会话互相看不到对方的对话。别的会话做过什么，从 `D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/SESSION_LOG.md` 知道。它不在 Git 里。

- 开工前检查之后，读这个文件最后 30 行。有别的会话正在改你要动的地方，先告诉用户。
- 开始动手改文件、或者任务要跑不止一轮时，在文件末尾加一行，状态写「进行中」。交付时把这一行改成「完成」，补上提交号和部署版本号。格式见文件开头。只改自己那一行。
- 写行时「日志」下已满 10 行，先压缩再加自己的行：最早的行改写进「此前摘要」（不超过 5 条），原行整行移到工作台 `reports/session-log-archive/<年-月>.md`。细则见日志文件开头「压缩」一条（作者 2026-12-08）。
- 遇到与你所知对不上的事（版本号、文件内容、别人说过的结论），先在这个文件里按关键词搜，再去问用户。

## 入口

1. 读共用技能 `C:/Users/Eric Liu/.codex/skills/nesnd-victoria3/SKILL.md`。技能有自己的 Git 仓库，就是这个文件夹；分工见其中的 `AGENTS.md`。
2. 按任务类型再读对应技能的 `SKILL.md`（都在 `C:/Users/Eric Liu/.codex/skills/nesnd-victoria3/skills/` 下），照它列的必读文件做：

   | 任务 | 技能 |
   |---|---|
   | 修复报错、崩溃、玩法缺陷 | `nesnd-fix` |
   | 新建或扩写内容 | `nesnd-new-content` |
   | 玩家文字 | `nesnd-player-writing` |
   | 游戏版本迁移 | `nesnd-migration` |
   | 工具、部署脚本、技能维护 | `nesnd-tools` |
   | 只分析、出报告 | `nesnd-analysis` |

3. 读 `docs/agents/STATUS.md`：当前基线、未完成事项、各目录位置。
4. 在 Codex 中开子代理前，读 `docs/agents/gpt_subagent_usage.md`：何时用、各类任务的模型与强度（上限 `gpt-6-astra` / high，不用 Luna）。

维多利亚3本体、所有创意工坊 MOD、旧项目与文案/翻译资料均只读。工坊 MOD 只用于查兼容接口，不学习、不复制其他作者的设计与代码。

**启动游戏须有用户在当次任务中的明确要求。**“修复”“测试”“继续”或过去的许可都不算。默认在游戏外验证。用户指定观察者五速并保存时，完成这三步就停止，不监看、不轮询日志、不自行重开。

工具、备份、原版基线、地图编辑工程与测试证据放在 `D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench`。

静态检查通过不等于游戏内验证。版本迁移保持架空领土、人口、文化与制度意图。

## 任务记录

- 任务用本地 Markdown：`.scratch/<工作>/issues/NN-*.md`，格式见 `docs/agents/issue-tracker.md`，状态名见 `docs/agents/triage-labels.md`。
- 使用 Matt Pocock 工程技能（诊断、规划、审查等）时，先读 `docs/agents/engineering-skills.md`；术语与设计决策布局见 `docs/agents/domain.md`。
