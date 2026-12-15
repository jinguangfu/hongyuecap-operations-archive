# 三层搜索公式与市场预设

| 字段 | 内容 |
|---|---|
| 编号 | 248 |
| 分支 | 四、获客渠道 |
| 目标层 | 被询盘进入报价 |
| 来源 | shine-233/dsh-waimao（2026-08-25 建仓，2026-12-07 审阅，MIT）：dorks.js、markets.js |
| 采纳程度 | 草稿待确认：方法已挂树，新技能草稿见 dsh-waimao-analysis-20261207.md 附录 A1（buyer-search-scoring §1–§2），待 Kaneko 确认后安装，本次未改任何技能文件。 |
| 条件 | 搜索只用浏览器人工辅助，不写脚本批量跑，不绕过验证码与登录墙；画像先定（见 236 号），画像外的公司不进一对一开发序列。 |
| 验收证据 | 一份带三层公式的搜索记录：每层查询式、返回条数、去重后新增数、来源链接。 |
| 停止条件 | 返回结果全是平台站或目录站时停下换产品词，不硬搜、不放宽过滤凑数。 |
| 实施记录 | 2026-12-07：方法已挂树；新技能草稿见 dsh-waimao-analysis-20261207.md 附录 A1，待 Kaneko 确认后安装。 |

## 问题

找客没有可直接用的搜索公式：每次现想关键词，搜回来一堆平台站与同行，真正买家的页面混在里面挑不出来；不同市场用什么句式也没有口径。

## 方法

1. **L1 基础搜索**：WhatsApp 式 `"<产品英文词>" WhatsApp +<区号>`；邮箱式 `"<产品英文词>" ("contact us" OR email) +<区号>`。产品词用买家会用的英文词（如 custom baseball caps、embroidered caps），不用我方内部叫法。
2. **L2 LinkedIn 职位定向**：`"<产品英文词>" ("Purchasing Manager" OR "Import Manager" OR "Sourcing Manager" OR "Procurement Manager" OR "Head of Procurement") site:linkedin.com -alibaba -made-in-china -globalsources -"wholesale supplier" -manufacturer`。L2 结果只作线索来源，不登录 LinkedIn、不批量拉取，每条人工打开核查。
3. **L3 采购信号**：`"<产品英文词>" ("we buy" OR "looking for" OR "need supplier" OR "seeking supplier" OR "distributor wanted" OR "importer wanted" OR "agent wanted") -alibaba -made-in-china -globalsources -"wholesale supplier" -manufacturer`。L3 命中只证明对方公开表达过需求，须进 249 号评分与背调核实。
4. **逐层去重**：按规范化官网域名排重；三层依次搜，L2、L3 只补 L1 没有的。
5. **18 个市场预设**：mx、ae、sa、br、id、in、ng、tr、th、vn、ph、pk 为 WhatsApp 式；us、ca、uk、de、eu、global 为邮箱式；每市场有区号与粗略时区（不处理夏令时）。本地补行（待 Kaneko 确认风格）：西班牙 es（+34，邮箱式）、埃及 eg（+20，WhatsApp 式）、南非 za（+27，邮箱式）。

## 本地适配

- 品类：定制棒球帽（爹帽、卡车帽、五片帽）、渔夫帽、草帽、针织帽；起订 50 件/款色；打样 3–15 天。
- 价格、交期、认证、花钱归 Kaneko：搜索与排序只定先后，不产生任何价格、交期或认证承诺；本站无 BSCI、ISO、OEKO-TEX、GOTS 认证，开发信不得宣称。
- 公开来源核实：每条线索附可打开的公开来源链接与核实日期；核实不到的记待确认，不猜测；不猜邮箱、不买数据、不批量采集联系方式。
- 独立复查后才记完成：线索表写完不算完成，关键结论须经第二轮交叉核对后才记完成。
- 账号安全第一：只用浏览器人工辅助搜索，不写脚本批量跑，不绕过验证码、登录墙与平台限制；平台警告/限流即停该渠道。

## 边界

搜索公式是找客入口，不是背调结论；L2 的 LinkedIn 结果在 dsh 自身 enrich 环节会被当目录排除（classify.js 域名规则），本站不照搬该排除，只人工核查；新国家或新产品线先确认再进预设表。

## 验收证据

一份带三层公式的搜索记录：每层查询式、返回条数、去重后新增数、来源链接。

## 停止条件

返回结果全是平台站或目录站时停下换产品词，不硬搜、不放宽过滤凑数。

## 实施记录

2026-12-07：方法已挂树；新技能草稿见 dsh-waimao-analysis-20261207.md 附录 A1，待 Kaneko 确认后安装。

## 实现记录
- 应用对账（2026-12-10）：此前无应用对账行、无实现记录节、无统一承接清单；已有承接任务或已装技能但未按本组边界逐项复核；本轮已落入线索发现、外联验收与询盘承接核对单第 1 节（内部文件 lead-discovery-outreach-acceptance-checklist-20261210.md，触发时逐项填写，不改站、不发信、不开号、不花钱）。首个真实触发情形填写并回写实测记录后才记已实测，未填完不宣称已验收；候选数、评分数与草稿数不算询盘，只认真实询盘进入报价。
