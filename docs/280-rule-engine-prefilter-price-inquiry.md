# 规则引擎预筛十条与价格询盘识别

| 字段 | 内容 |
|---|---|
| 编号 | 280 |
| 分支 | 四、获客渠道 |
| 目标层 | 被询盘进入报价 |
| 来源 | Tommy-old/b2b-buyer-discovery（2026-06-24 建仓，2026-12-07 审阅；公开，MIT，132 星，20 fork，8 提交，提交 fb1261a7936c157b474011f717d3ac35be79f4b0；`src/skills/ai/rules.ts` 全文只读精读；README 称 11 条，实际 10 条） |
| 采纳程度 | 已采纳（并入草稿）：取规则预筛十条（通用化）与价格询盘识别正则，并入 wm-skill references/research-quality.md 草稿，待 Kaneko 确认后才装。 |
| 条件 | 预筛只筛页面类型，不评公司好坏；命中须留原文片段备查；存疑不跳过，降置信度进 review。 |
| 验收证据 | 本分析文件（b2b-buyer-discovery-analysis-20261207.md）附录 B1 草稿；装好后以一次真实搜索复核命中情况。 |
| 停止条件 | 规则误杀真实买家页被发现时，停用该条并重评；不静默放宽。 |

## 问题

搜索结果里混着大量供应商推广页、现货销售页、电商产品页、价格列表页，逐条人工判断慢；只凭感觉筛，同一类页面这次筛掉、下次又放进来。

## 方法

1. **跳过规则十条**（命中任一即丢弃该结果，须写明命中哪条）：自夸型供应商推广句；供应商推广句（our factory/company/products + offer/supply/export）；现货销售页（in stock / available now）；工厂报价页（FOB/CIF/EXW price）；电商产品页（add to cart / buy now / catalog）；价格列表页（金额 + /unit、/piece、/pcs、/ton、/mt）；供应商平台域（alibaba、made-in-china、global sources、indiamart，域名命中即跳过）；中文出售广告（出售、转让、低价卖、急售、厂家直销）；卖家标签（`#` + 供应商类标签，按品类写）；非英语出售词（按目标市场补充，只在对应市场启用）。
2. **价格询盘识别**：命中 price、how much、quotation/quote、price list、MOQ、minimum order、per unit/piece/ton/kg、cost of、tender、procurement、RFQ、request for quotation（中文同义词：报价、询价、价格、起订量、最小订量、采购、招标）即标 `isPriceInquiry`，只作“有明确购买动作”标记，不直接加分。
3. **兜底**：存疑的结果不跳过，降置信度进 review；规则命中须留原文片段备查，删结果不删证据。

## 本地适配

- 品类：定制棒球帽、渔夫帽、草帽、针织帽；起订 50 件/款色；打样 3–15 天。
- 帽子版示例：供应商推广句（“we are a cap manufacturer/factory…”）；出售广告（“帽子厂家直销”“现货帽子低价”）；价格列表页（`$x.xx / piece` 帽子报价页）。
- 价格、交期、认证、花钱归 Kaneko；公开来源核实；独立复查后才记完成；账号安全第一。

## 实现记录
- 应用对账（2026-12-10）：此前无应用对账行、无统一承接清单；已在实际运营但未按本组边界逐项复核；本轮已落入线索外联判定、领英承接与站长后台报告核对单第 1 节（内部文件 lead-outreach-search-report-checklist-20261210.md，触发时逐项填写，不改站、不发信、不开号、不花钱）。首个真实触发情形填写并回写实测记录后才记已实测，未填完不宣称已验收；分级、分类与报告有效项不算询盘，只认真实询盘进入报价。
