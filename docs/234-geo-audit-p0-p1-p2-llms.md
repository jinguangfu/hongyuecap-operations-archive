# GEO 审计清单 P0/P1/P2 与 llms.txt 执行方法

| 字段 | 内容 |
|---|---|
| 编号 | 234 |
| 分支 | 二、收录展示 |
| 目标层 | 被展示→被点击 |
| 来源 | ITch8/customs-data-skills（2026-07-23 建仓，2026-12-07 审阅，MIT）：ft-geo |
| 采纳程度 | 草稿待确认：方法已挂树，并入草稿见 customs-data-skills-analysis-20261207.md 附录 B，待 Kaneko 确认后安装，本次未改任何技能文件。 |
| 条件 | 按 ft-geo 检查 1–5 核对已核页面；只写已确认事实，按本地 geo-answer-check 第五节格式写草稿；“证书”一节留空；品牌定位留 Kaneko 改；草稿标明待人工审阅；建文件本身另由博客对话执行并测试。 |
| 验收证据 | 一份 P0/P1/P2 三段审计清单（每项写明依据 URL）+ 一份 llms.txt 初稿（标明待人工审阅）。 |
| 停止条件 | 页面打不开写未验证，不编造扫描结果；证书一节不得写成有证书。 |
| 实施记录 | 2026-12-07：方法已挂树；并入草稿见 customs-data-skills-analysis-20261207.md 附录 B15（geo-answer-check），待 Kaneko 确认后安装。 |

## 问题

AI 助手从来不提我们，却没人系统查过：llms.txt 有没有、AI 爬虫是不是被 robots.txt 挡了、首页有没有 Organization 标记、产品页结构化数据与可见文字对不对得上——全凭感觉说“应该没问题”。

## 方法

1. **检查 5 项**：①根目录是否有 llms.txt（它是给 AI 看的索引：品牌一句定位、核心页面、重点产品、关于和证书；过长的宣传文案改短；llms-full.txt 若存在提醒控制体积）；②robots.txt 是否放行 GPTBot、ClaudeBot、PerplexityBot、Google-Extended、anthropic-ai、Bytespider、OAI-SearchBot（取并集，保留“按 Kaneko 意愿决定”；被 Disallow 挡住、或 llms.txt 被屏蔽，标为 P0）；③首页、产品页、关于页是否有与可见文字一致的 JSON-LD（首页 Organization 和 WebSite；产品页 Product 和 Offer；文章 Article；FAQ FAQPage；名称、H1 和 URL 不一致就标为问题，不要建议堆砌无关 schema）；④关于页、证书、规格书、真人团队和联系方式是否构成可核对的经验、专业、外部引用和信任信号（没有证据的证书和案例不要写成已有）；⑤内链是否能从分类走到产品（只优化首页要指出来）。
2. **输出三段清单**：P0（7 天内：缺 llms.txt、AI 爬虫被拒绝、首页没有 Organization 标记）、P1（30 天内：产品页 Product/Offer、关于页主体信息、文章作者信息）、P2（90 天内：更完整的 llms-full.txt、主题内链、引用监测），每项写明依据 URL。
3. **llms.txt 初稿规则**：根据已核到的页面来写，品牌定位留给用户改；内容清单：品牌一句定位、核心页面、重点产品、关于；证书一节本站留空（无认证，绝不写有）；自动草稿必须标明待人工审阅。

## 本地适配

- 品类：定制棒球帽（爹帽、卡车帽、五片帽）、渔夫帽、草帽、针织帽；起订 50 件/款色；打样 3–15 天。
- 价格、交期、认证、花钱归 Kaneko：评分与报告不得引申为价格或交期承诺；本站无 BSCI、ISO、OEKO-TEX、GOTS 认证，开发信不得宣称。
- 公开来源核实：每条结论附可打开的公开来源；无证据维度留空不填 0；无来源判断写假设/未查到，不写成“没有”。
- 独立复查后才记完成：报告写完不算完成，关键结论须经第二轮交叉核对后才记完成。
- 账号安全第一：只用公开检索与人工打开原页核验，不登录、不抓取、不批量采集、不猜邮箱；平台警告/限流即停。
- 审计只用公开页面、robots.txt、llms.txt、sitemap；不承诺排名；不处理 Amazon、1688、阿里国际站站内页面；ft-geo 本身无 llms.txt 模板（无章节、无链接写法），格式以本地 geo-answer-check 第五节为准，建文件本身另由博客对话执行并测试。

## 边界

ft-geo 的脚本 geo_audit.py / llms_generate.py 本环境不存在，不要运行；其交付工具 present_artifacts 已声明移除，不用。

## 验收证据

一份 P0/P1/P2 三段审计清单（每项写明依据 URL）+ 一份 llms.txt 初稿（标明待人工审阅）。

## 停止条件

页面打不开写未验证，不编造扫描结果；证书一节不得写成有证书。

## 实施记录

2026-12-07：方法已挂树；并入草稿见 customs-data-skills-analysis-20261207.md 附录 B15（geo-answer-check），待 Kaneko 确认后安装。
