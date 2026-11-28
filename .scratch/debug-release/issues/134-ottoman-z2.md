Record: implementation
Category: bugfix
Status: ready-for-human
Execution: completed
Assignee: Antigravity（2026-11-28，奥斯曼 Z2 worktree）
Blocked by: none
Validation: STATIC_PASS
Evidence: 交付说明 `_agy_checks/交付说明.md`；推演 `_agy_checks/推演.md`；模拟 `_agy_checks/timeline_sim.py` 与 `_agy_checks/timeline_sim_result.txt`；检查 `_agy_checks/summary.txt`、`_agy_checks/tree_diff.md`、`_agy_checks/grep6.txt`、`_agy_checks/z1_rerun/`

# 134 奥斯曼 Z2：全线调查后的返工

## 1. 现象与期望

Z1 全线调查在奥斯曼中后期线检出 37 条必修（去重 35 条）与多项高优先级可改项，主会话逐条复核后定出 Z2 返工清单（第 1–24 条，第 17 号空缺），集中修复六大问题：

1. 西秦与北方求援按钮/事件缺少 `trigger_if`、`exists` 复查、西秦内战与经附属交战守卫，`.5` 写死 `c:PER`/`c:EGY` 降关系，以及 `.2`/`.3`/`.4` 缺少失效提示。
2. 北方战争对手侧镜像日志（`nesnd_crimea_rus`、`nesnd_rtw_rus`）在 `flag:changed` 时走隐藏失效违背 R12；`nesnd_crimea_helper` 参战方平局/超时缺少持久修正；`nesnd_crimea.1` 权重未查 `exists = c:TUR`。
3. `events/nesnd_ottoman_recovery.txt` 多则延时事件选项与权重未复查 `exists = c:TUR` / `scope:*`、`.4.a` 缺灰显、`.7` 缺 `any_scope_culture` 守卫，以及 `.5`/`.6` 同月一次性开启 5–7 份日志。
4. 北非与中亚触发器以 `major_power`（等级 6）分界漏掉未受认可主要政权（等级 5）；圣城「提议归附」在奥斯曼未受认可时不可用；「定下圣城方略」依赖旧宣称而成为死按钮；中亚全吞本地国后无完成出口；帮手排除表漏掉北非与中亚对手。
5. 公用/两河/黎凡特/圣城多处无前置 `exists = c:TUR` 守卫、`ce_leader_ideologies.txt:73` 裸写 `c:PER = This`。
6. 鲁米利亚 `ordered_scope_state`/`ordered_scope_culture` 缺外层守卫、两处注释行号错误，以及失败线东方诸省丢给埃及或波斯时仍误导向北方对手。

本批按规定仅改所列 24 条（不动排版 H 类与其余可改项），新增 15 对本地化键以 `TODO_CLAUDE` 占位，删除 1 对废弃键 `nesnd_ottoman_holy_has_claim_tt`。

## 2. 改了什么

- **西秦与北方求援（第 1–5 条）**：
  - `common/scripted_buttons/nesnd_ottoman_islam_leader.txt`：`nesnd_ottoman_seek_qin_pact` 补 `trigger_if`、西秦内战与经附属交战条件、带参触发器包 `custom_tooltip`（`nesnd_ottoman_seek_qin_pact_can_sign_tt`）。
  - `common/scripted_buttons/nesnd_ottoman_central_asia.txt`：`nesnd_ottoman_fund_tribes` 读 `c:QE1` 条件收进 `trigger_if`。
  - `common/scripted_buttons/nesnd_rtw.txt`：`nesnd_rtw_rus_launch` 读 `c:TUR` 条件收进 `trigger_if`。
  - `common/scripted_triggers/nesnd_rtw.txt`：新增 `nesnd_rtw_qe1_appeal_open`（含存在、独立、非内战、非交战、非经附属交战）。
  - `events/nesnd_ottoman_qe1.txt`：`.1`/`.2` 补 `trigger`，`.2`/`.3`/`.4` 选项补有效/失效分支与 `lapsed_tt`，`.4` 改调 `nesnd_rtw_qe1_appeal_open`，`.5` 删除写死 `c:PER`/`c:EGY` 改为读有效的两河/黎凡特对手（排除西秦、同国只扣一次）。
  - `events/nesnd_rtw.txt`：`.1` 三选项裸 `c:TUR = {` 改 `c:TUR ?= {`。
- **北方战争镜像与事件（第 6–8 条）**：
  - `common/journal_entries/nesnd_crimea.txt`、`nesnd_rtw.txt`：对手侧 `nesnd_crimea_rus` 与 `nesnd_rtw_rus` 在隐藏失效前加可见「局面已变」结局（`nesnd_rtw_rus` 同步写 `nesnd_rtw_rus_outcome = flag:changed`），隐藏失效只留 `NOT = { global_var:nesnd_north_foe ?= this }`；`nesnd_crimea_helper` 平局与超时参战一支补 `nesnd_crimea_stalemate`。
  - `events/nesnd_crimea.txt`：`.1.a` 三条 `"relations(c:TUR)"` 权重补 `exists = c:TUR`。
- **恢复事件与对外日志错开（第 9–11 条）**：
  - `events/nesnd_ottoman_recovery.txt`：`.23`/`.24`/`.26`/`.27`/`.31`/`.32`/`.36`/`.38`/`.44` 补 `exists = c:TUR`；`.4.a` 加 `show_as_unavailable = { always = yes }`；`.7` 补 `any_scope_culture` 守卫；`.10.b` 补 `exists = scope:nesnd_route_army_ig`；`.25`/`.28` 补 `exists = scope:*`；`.5`/`.6` 四选项删去直接开启两河/黎凡特/北非/中亚四段。
  - `common/scripted_effects/nesnd_ottoman_{meso,levant,north_africa,central_asia}.txt`：四个 `*_start` 设 6 个月 `nesnd_ottoman_external_open_cd`。
  - `common/on_actions/nesnd_ottoman_recovery.txt`：四项对外补加合并为 `nesnd_ottoman_external_fallback`（按两河 → 黎凡特 → 北非 → 中亚顺序每次至多开一份，受 6 月冷却制约）。
- **对外日志触发器、按钮与单点修复（第 12–24 条）**：
  - `common/scripted_triggers/nesnd_ottoman_central_asia.txt`、`nesnd_ottoman_north_africa.txt`：外来大国与本地国分界改为 `rank_value:unrecognized_major_power`；中亚新增 `nesnd_ottoman_ca_region_secured` 并接入 `journal_entries/nesnd_ottoman_central_asia.txt` 结局 4 的 `OR`。
  - `common/scripted_triggers/nesnd_ottoman_holy_cities.txt`、`common/scripted_buttons/nesnd_ottoman_holy_cities.txt`、`events/nesnd_ottoman_recovery.txt`：`nesnd_rival_caliph` 补 `trigger_if`；`nesnd_ottoman_holy_can_take_protectorate` 改名 `nesnd_ottoman_holy_can_take_subject` 支持未受认可奥斯曼收朝贡国，`.32`/`.33` 分出朝贡分支与 6 个新键；`nesnd_ottoman_holy_plan` 去掉宣称前提并在效果开头补发 `s:STATE_HEDJAZ` 宣称。
  - `common/scripted_triggers/nesnd_north.txt`、`nesnd_ottoman_levant.txt`：帮手候选补排除 `nesnd_na_foe` 与 `nesnd_ca_foe`。
  - `common/scripted_triggers/nesnd_ottoman_{common,levant,meso}.txt`、`common/scripted_effects/nesnd_ottoman_{common,levant}.txt`、`common/ideologies/ce_leader_ideologies.txt`：补全 `exists = c:TUR`、`c:TUR ?=` 与 `c:PER ?= this`。
  - `common/scripted_effects/nesnd_ottoman_rumelia.txt`、`common/scripted_triggers/nesnd_ottoman_rumelia.txt`：补 `any_scope_state`/`any_scope_culture` 守卫，修正两处注释行号。
  - `common/scripted_triggers/nesnd_rtw.txt`：新增 `nesnd_rtw_east_held_by_north_foe`，仅靠东方诸省失守进 `nesnd_rtw_start_due` 时须由北方对手或其附属持有东三省之一。
- **本地化**：`localization/*/replace/nesnd_ottoman_l_*.yml` 同步删 `nesnd_ottoman_holy_has_claim_tt`，末尾追加 15 对 `TODO_CLAUDE` 占位键。

## 3. 怎么复测

1. 检查脚本：`run_checks.py`（含 `static_lints`、`script_xcheck`、`tiger_delta`、`loc_link_check`、`cliche_check`、`loc_keys`、`v3tree`）、`tree_diff_at.py`、Z1 六个扫描工具重跑（含 `je_defs_check.py`）、`grep6.txt` 全部核验。
2. 模拟重跑：`_agy_checks/timeline_sim.py` 对比改前改后「同月开启的 MOD 日志数」分布。
3. 推演核对：`_agy_checks/推演.md` 覆盖第 4、11、12、16、24 条例子表及四大端到端场景。

## 4. 遗留问题

- 新增 15 对本地化键以 `TODO_CLAUDE` 占位，留待主会话编写玩家文字，同时复核交付说明中列出的「现有键文字可能要改」清单。
- H 类旧文件排版留待后续 Z3 批统一处理。
