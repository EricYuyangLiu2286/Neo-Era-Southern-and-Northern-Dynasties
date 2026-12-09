# 04 西洋三角贸易改按国家名单定买卖身份

Record: implementation
Category: enhancement
Status: ready-for-human
Execution: completed
Assignee: Claude
Blocked by: none
Validation: STATIC_PASS（Victoria 3 1.15.3，待作者新开局复测）
Evidence: [Tiger 增量](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-workbench/reports/2026-12-09-west-triangle-list/tiger>)

## 要求（作者 2026-12-09）

西洋三角贸易按开局 tag 名单定买卖身份（由其组建的国家也算），删去按地域、首都地区、港口与相邻国判定资格的遍历。北洋行为不变。

- 卖方（只卖）：GBR FRA NET MOR EGY ASH EWE DAH OYO SOK BEN KON。
- 买方（只买）：QUE USA MEX CUB HAI PCO UCA MKT PNM BRZ ARG SAF。
- 参与资格：在名单上、未禁奴。交战双方不成交（原 has_war_with 判定）。
- 卖方全国境内有合格人口才能卖：nesnd_triangle_poor_pop、接纳度低于 4、非本国主体文化，文化属原版非洲或中东传承组。GBR 及由其组建的国家另可卖爱尔兰人（cu:irish）。
- 买方目的州：本国境内能留住奴隶、没有同文化同宗教自由人口的州，不限地域。
- AI 选定后两年不改（nesnd_west_trade_ai_hold，与北洋共用 HOLD 做法），不加北洋的 AI 暂停条件。玩家仍是三个月约期。
- 失效：没研究人权思想的参与国中，没有此刻能卖出的卖方，或没有有州能留住奴隶的买方。

## 改了什么

- `common/scripted_triggers/nesnd_triangle_trade.txt`：新 `nesnd_west_triangle_seller_country`、`_buyer_country`（名单）。`_region_country` 改为两名单之一，`_can_buy` 只看买方名单，`_can_sell` 看卖方名单加境内可卖人口。`_seller_pop` 加传承组与爱尔兰人条件（塞法迪除外）。`_state_region` 改为不限地域。`_has_market_role` 恒真。`_can_participate` 只看成员、未禁奴、在名单上。`_should_end` 改为买卖双方配对判定。删 `nesnd_west_triangle_anchor`、首都地区判定、港口与相邻成员国遍历。
- `common/scripted_effects/nesnd_triangle_trade.txt`：`nesnd_west_gather_trade_owners` 改为在名单上的国家，不再按 12 个战略区遍历州。
- `common/journal_entries/nesnd_triangle_trade.txt`：西洋月结与年结传 HOLD = yes，去掉三个双向按钮。
- `common/scripted_buttons/nesnd_triangle_trade.txt`：删 `nesnd_west_trade_buy_button`、`_sell_button`、`_none_button`。买入只给买方名单，卖出只给卖方名单（另需境内有可卖人口），暂停给两者。
- `common/geographic_regions/nesnd_triangle_trade.txt`：删 `geographic_region_nesnd_west_triangle`（已无引用）。
- 两语 yml：删地域名、`nesnd_triangle_buy_desc`、`nesnd_triangle_sell_desc`，改西洋 reason 第二、三段、失效提示、买入卖出说明，新增 `nesnd_west_trade_has_sellable_tt`。

全局表 `nesnd_west_trade_members` 未删：它由两条航线共用的月结与 AI 效果生成和遍历（北洋也用同一套），删去要把共用效果拆开。只为西洋服务的相邻国查找已删。

## 怎么复测

新开局，看西洋三角贸易日志：卖方只见「卖出奴隶」「暂停交易」，买方只见「买入奴隶」「暂停交易」，名单外的国家不显示。开局能卖出的卖方：FRA、NET、MOR、EGY、ASH、DAH、OYO、SOK、BEN、KON（GBR 开局默认禁奴，EWE 境内只有主体文化）。能买入的买方：USA、CUB、PCO、MKT、PNM、BRZ、ARG（QUE、MEX、HAI、UCA、SAF 开局默认禁奴）。AI 选边后两年不改。北洋照旧。

## 遗留问题

- 西洋 reason 第一段仍写巴巴里私掠者扣押欧洲水手转卖、欧洲各国把受歧视的穷人送往殖民地，与新规则（欧洲人除 GBR 的爱尔兰人外不可卖）不再相符。叙事段归作者，未改。
- 失效判定只看买方有没有能留住奴隶的州，不看该州有没有与卖方人口同文化同宗教的自由人口（逐文化配对开销过大）。
