# GEO 无审计、llms.txt 缺失

## 问题点

AI 助手从来不提我们，却没人系统查过：llms.txt 有没有、AI 爬虫是不是被 robots.txt 挡了、首页有没有 Organization 标记、产品页结构化数据与可见文字对不对得上——全凭感觉说“应该没问题”。影响层：被展示→被点击。

## 根因候选

- 无审计清单：GEO 只靠周抽查提问，没有逐项核对清单。
- llms.txt 缺失：文件未建，也无人按清单推进。
- 结构化数据无人对：JSON-LD 与可见文字不一致无人发现。

## 解决方法

按 234 号执行 5 项检查并输出 P0/P1/P2 三段清单（每项写明依据 URL）；llms.txt 初稿按本地第五节格式写，证书一节留空，品牌定位留 Kaneko 改，标明待人工审阅；建文件与上线测试另由博客对话执行。

## 验收证据

一份 P0/P1/P2 三段审计清单（每项写明依据 URL）+ 一份 llms.txt 初稿（标明待人工审阅）。

详细流程见 `docs/234-geo-audit-p0-p1-p2-llms.md`。

## 升级记录

2026-12-07：新增本卡。源自 ITch8/customs-data-skills ft-geo；本地 geo-answer-check 已有 llms.txt 格式与周抽查，但无审计清单与 P0/P1/P2 分级。

2026-12-07 订正（持续研究第七十七批，谷歌官方指南读回）：谷歌搜索中心官方指南明说谷歌搜索不使用 llms.txt；本卡“llms.txt 缺失”的缺口只对非谷歌 AI 助手（ChatGPT、Claude、Perplexity 等爬虫）成立，不是谷歌 AI 概览的收录条件。docs/234 的 P0 已重定：缺 llms.txt 从谷歌侧 P0 降为非谷歌助手侧 P1；谷歌侧 P0 只保留首页 Organization 标记缺失与谷歌搜索相关抓取被挡。

2026-12-07 升级（持续研究第七十八批，Google-Extended 作用域读回定稿）：谷歌官方 Google-Extended 页全文读回——它是 robots.txt 里的训练与非搜索引用许可标记，不管搜索收录、不作排名信号，没有单独爬虫；AI 概览与 AI 模式只由 Search Console 的 Search generative AI Control 管，两套控制互不替代。docs/234 的 robots.txt 清单已分两组，Google-Extended 被挡不再记为发现侧 P0，只记为训练许可选择；核查只读 robots.txt，不查日志。

2026-12-08 升级（持续研究第八十三批，页面级摘要控制补入 AI 引用控制三分工）：谷歌搜索中心 robots meta 官方规范全文读回（504 行）——nosnippet 与 max-snippet:数字会同时限制 AI 概览与 AI 模式可用作直接输入的内容量，data-nosnippet 只对 span、div、section 有效且不可用脚本加删，X-Robots-Tag 走响应头管非网页文件，robots.txt 挡抓取时标记读不到，noarchive / nocache / nositelinkssearchbox 已被谷歌忽略。AI 引用控制至此三条腿齐全：全站级 Search generative AI Control、训练侧 Google-Extended、页面级摘要控制，三条互不替代。本站现状：2026-12-08 00:09–00:15 北京时间实测，首页与报价页（实际地址 /request-a-quote/，/quote/ 是 404）均无 robots meta 标记，七项指令词在 head 输出中全部无匹配，当前不做页面级限制，与“要被引用”一致；X-Robots-Tag 响应头未能核实（浏览器工具无查看响应头途径），留待服务器端复核。审计清单新增一行（页面级摘要控制，P1）：8 个重要页送达 robots 值记入 docs/247 口径冻结表，默认无限制，任一限制须有 Kaneko 决定。必应侧 noarchive / nocache 与 ai-training / ai-grounding 差异只作候选（必应官方页未读回），不写入执行口径。详见 docs/234 文末增补。

2026-12-08 升级（持续研究第八十四批，必应侧两项待核收尾）：IETF 共享训练偏好草案全文读回（draft-kelley-aipref-training-preference-signal-01，2026-11-16，2027-05-20 到期）——`__usage_ai-training` 组内 Disallow 表不希望被训练、Allow 表希望被训练、无该组等于未表达偏好、通配组不算、与抓取分开、草案尚未成标准。必应官方公告原文与技术文档页仍未读回（本环境对 blogs.bing.com 与 bing.com 返回策略拦截，不是 404、不是登录墙），必应侧 ai-training / ai-grounding 仍只作候选：二手一致口径为 2026-10-30 微软公告三控制（训练整站或按页、引用只按页、三态 allow / disallow / disallowextended）、时间表 2026-12-15 临时控制、2027-02-01 起按重抓执行、2027-03-01 后 noarchive / nocache 不再作训练与引用偏好、临时偏好 2027-09-30 到期，选限制值会降 AI 体验可见度但不影响传统搜索资格；不写入执行口径，待其他通路读回原文再定稿。本站现状服务器端复核关闭第八十三批遗留项：首页与报价页响应头均无 X-Robots-Tag，两页原始 HTML 均无 robots / bingbot 标记；robots.txt 全文读回——无 `__usage_ai-training` 组、无 Google-Extended 组、无 Bingbot 组，`Content-Signal: ai-input=yes,ai-train=no` 一行不是 robots.txt 规则且响应头里也没有，等于目前没有任何已核实的训练偏好生效通道，何人何时写入待查；当前有效姿态为默认允许，与“要被引用”一致，无需改动，是否表达限制须 Kaneko 决定。详见 docs/234 文末增补。

2026-12-08 升级（持续研究第八十五批，谷歌共享训练偏好官方博文读回）：谷歌搜索中心官方博文《Supporting a shared AI training control for websites》（John Mueller，2026-10-30）全文读回——谷歌计划 2027 年与其他提供方一起支持共享训练偏好，博文未给上线日期与标记写法，写法仍以 IETF 草案为准；联动规则已定稿：网站用共享标记拒训练且未明写 Google-Extended 时，谷歌计划等同于拒 Google-Extended，明确允许 Google-Extended 才有 Gemini 应用引用点击资格，只写共享标记拒训练会同时关掉这条路，想两者兼得须同时明写允许 Google-Extended（博文条件句留出的口子，最终行为待 2027 年实施后复核，实施前不入执行口径）；各家控制并行，博文只谈训练不谈引用，谷歌侧引用控制仍按三分工走。必应官方原文再试仍被拦截：blogs.bing.com 文本抓取返回按策略拦截，bing.com 技术文档页未另试，必应侧 ai-training / ai-grounding 仍只作候选（新增 Search Engine Land、ayrank、rightshold、windowsforum、nhimg 五处独立二手来源口径一致，只加强候选可信度）。本站 robots.txt 约 00:30 复核无变化，Content-Signal 一行仍在，来源仍待查；当前默认允许姿态不变。详见 docs/234 文末增补。

2026-12-08 升级（持续研究第八十六批，必应公告原文读回、Content-Signal 来源定稿）：必应公告《Your content, your choice: clearer preferences for training and grounding》（Fabrice Canel，2026-10-30）浏览器全文读回——Ai-Train 与 Ai-Input 取值 yes / no，可写 robots.txt、页面 meta 标签或 HTTP 响应头，页面级优先于站点级，未指定时默认两者都允许；Ai-Train 对必应搜索自公告日起立即生效、Copilot 及其他微软 AI 系统随后数周陆续生效，Ai-Input 自当年晚些时候起分阶段生效、无具体日期；noarchive 与 nocache 在 2026 年底前不再被当作 AI 偏好解读、只保留传统含义；公告全文未提到 Content-Signal。84/85 批登记的二手四段式日期（2026-12-15、2027-02-01、2027-03-01、2027-09-30）与公告原文冲突，仍只作候选，不得写成公告原文的说法。Content-Signal 来源定稿：Cloudflare 2025-09-24 厂商策略文本（CC0），三信号 search / ai-input / ai-train 各三态，截至 2026 年 7 月没有任何主流爬虫或大模型厂商公开承诺执行，谷歌只认四字段、必应同样不支持；本站这行按词表读作允许引用、不允许训练、search 缺省，姿态与目标一致但无任何已核实的执行通道。WP 后台只读核查：robots.txt 为物理文件 public_html/robots.txt、118 字节、最后修改 2026 年 6 月 11 日 22:53，Yoast 文件编辑器显示同样的 5 行；写入者仍查不到，WPCode 片段 7160 只记为时间接近的线索。当前默认允许姿态不变，是否表达限制须 Kaneko 决定。新建 docs/293 与问题卡 content-signal-no-effect-channel。详见 docs/234 文末增补与 docs/293。

2026-12-08 升级（持续研究第八十七批，必应网站管理员工具 AI 偏好常见问题页读回）：官方常见问题页《New AI Preferences - Bing Webmaster Tools》（https://www2.bing.com/webmasters/help/new-ai-preferences-2t1cc16d）浏览器读回，Q1–Q21 全文可见，无需登录（偏好设置页本身未登录会重定向到介绍页，常见问题页是公开帮助页；Medium 文章 Leaper 2026-11-17 来源链接即此页，交叉佐证）。四段式日期定稿为常见问题页原文，不是公告原文：2026-12-15 临时引用过渡偏好只向截至当日用 noarchive / nocache 的站点开放；2027-02-01 新偏好随抓取开始生效；2027-03-01 是维持引用限制的截止日，须在此之前同时在页面上发布引用偏好并在网站管理员工具里登记临时偏好，训练偏好同样须在该日前发布，之后 noarchive / nocache 不再被当作训练与引用偏好；2027-09-30 临时偏好到期或被重抓的新偏好取代。三个引用取值：Allow 默认、DisallowExtended 只限微软自家体验、Disallow 完全不用于生成回答；训练可在 robots.txt 或页面级写，引用只按页写，页面级训练设置覆盖 robots.txt。公告与常见问题页在生效时点上的表述有出入（公告称训练自公告日起立即生效，常见问题页称新偏好自 2027-02-01 随抓取生效），并列记录，不强行调和；对本站执行无影响。本站不用 noarchive / nocache，临时偏好开放与本站无关，2027-03-01 前无需做任何事，当前默认允许姿态不变。详见 docs/234 文末增补。
