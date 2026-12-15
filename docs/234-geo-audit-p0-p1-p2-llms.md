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

1. **检查 5 项**：①根目录是否有 llms.txt（它是给非谷歌 AI 助手看的索引：品牌一句定位、核心页面、重点产品、关于和证书；过长的宣传文案改短；llms-full.txt 若存在提醒控制体积；2026-12-07 订正：谷歌搜索不用 llms.txt，见文末增补）；②robots.txt 是否放行 GPTBot、ClaudeBot、PerplexityBot、anthropic-ai、Bytespider、OAI-SearchBot（取并集，保留“按 Kaneko 意愿决定”；被 Disallow 挡住、或 llms.txt 被屏蔽，标为 P0）——Google-Extended 单独列（2026-12-07 第七十八批定稿，见文末增补）：它是训练与非搜索引用许可标记，不是搜索收录条件，挡它不记为发现侧 P0；③首页、产品页、关于页是否有与可见文字一致的 JSON-LD（首页 Organization 和 WebSite；产品页 Product 和 Offer；文章 Article；FAQ FAQPage；名称、H1 和 URL 不一致就标为问题，不要建议堆砌无关 schema）；④关于页、证书、规格书、真人团队和联系方式是否构成可核对的经验、专业、外部引用和信任信号（没有证据的证书和案例不要写成已有）；⑤内链是否能从分类走到产品（只优化首页要指出来）。
2. **输出三段清单**：P0（7 天内：缺 llms.txt、AI 爬虫被拒绝、首页没有 Organization 标记）、P1（30 天内：产品页 Product/Offer、关于页主体信息、文章作者信息）、P2（90 天内：更完整的 llms-full.txt、主题内链、引用监测），每项写明依据 URL。**2026-12-07 订正（见文末增补）：P0 里的“缺 llms.txt”只对非谷歌 AI 助手成立，不是谷歌 AI 概览的收录条件；谷歌侧 P0 只保留“AI 爬虫被拒绝”中与谷歌搜索相关的部分与“首页没有 Organization 标记”。**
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

## 2026-12-07 增补（awesome-waimao-seo 重复评审）

来源：sasharun/awesome-waimao-seo（CC0-1.0，10 星，2026-11 更新）重复评审；GEO 说法已回官方原文核对（见分析文件 `awesome-waimao-seo-analysis-20261207.md` 第二节）。本仓库 2026-12-07 当天已在姊妹仓评审中评过，本次只补新增差异。

- **llms.txt v2.1 三点（已核实 llmstxt.org v2.1）：** ①链接优先指向页面的 Markdown 版本（`.md`），而不只是 HTML 网址；②可用 `rel="describedby"` 链接关系或 HTTP `Link:` 响应头标明 llms.txt 位置；③**先查本站 Yoast 是否已生成 llms.txt**——Yoast SEO WordPress 插件可生成并维护 llms.txt（llmstxt.org 集成清单所列），本站用 Yoast SEO，手工建文件前先由博客对话核查 Yoast 现状，避免重复造文件。
- **GSC 生成式 AI 报表 2026-12-01 升级：** 报表新增点击与点击率、AI 功能查询组、社媒档案报表（此前只给展示量）。入口：Performance → Search results → Generative AI（菜单无此项时在 Performance 报表 URL 后加 `/ai`）。数据回溯至 2026-05-18；2026-11-09 至 11 日志错误曾致展示量偏低；无报表最常见原因是 AI 展示量不足。报表无查询级数据前，不作“AI 带来询盘”的结论。
- **Search Generative AI Control 已知、不动作：** Settings → Search generative AI，三态 include / exclude / inherit from parent，全站级、不能按 AI Overviews 与 AI Mode 分开、不影响 Google-Extended 的模型训练用途。本站要被引用，不排除；只记录，不入执行动作。

## 验收证据

一份 P0/P1/P2 三段审计清单（每项写明依据 URL）+ 一份 llms.txt 初稿（标明待人工审阅）。

## 停止条件

页面打不开写未验证，不编造扫描结果；证书一节不得写成有证书。

## 实施记录

2026-12-07：方法已挂树；并入草稿见 customs-data-skills-analysis-20261207.md 附录 B15（geo-answer-check），待 Kaneko 确认后安装。

2026-12-07 增补（awesome-waimao-seo 重复评审）：llms.txt v2.1 三点（.md 页面版本、rel="describedby"、先查 Yoast 是否已生成）、GSC 生成式 AI 报表 2026-12-01 升级内容与入口、Search Generative AI Control 三态已记录；并入草稿见 awesome-waimao-seo-analysis-20261207.md 附录 B1（geo-answer-check），待 Kaneko 确认后安装；先查 Yoast 一项列入执行队列（博客对话核查），本次未建文件。

## 2026-12-07 增补（持续研究第七十七批：谷歌官方指南读回，llms.txt 口径订正）

来源：谷歌搜索中心官方指南《Google's Guide to Optimizing for Generative AI Features on Google Search》（developers.google.com/search/docs/fundamentals/ai-optimization-guide），2026-12-07 全文读回（428 行）。详细转述见 docs/132 文末增补；本节只记对本篇的订正与分工。

### 订正：llms.txt 与谷歌 AI 概览无关
- 指南明说：不需要新建机器可读文件、AI 文本文件、标记或 Markdown 来出现在谷歌搜索（含生成式 AI 功能），谷歌搜索不使用它们。
- 因此本篇此前的隐含口径“缺 llms.txt 是谷歌 AI 侧 P0”**不成立**，订正如下：
  - **谷歌 AI 侧（AI 概览与 AI 模式）：** llms.txt 无关；资格只看页面已收录、有摘要展示资格、站点在 Search Console 生成式 AI 功能中被包含；是否被引用看内容质量与相关性。
  - **非谷歌 AI 助手侧（ChatGPT、Claude、Perplexity 等）：** llms.txt 仍有意义——它是这些助手爬虫的索引入口；P0/P1/P2 里的 llms.txt 项全部改属这一侧，不再写成谷歌 AI 条件。
  - **P0 重定：** “缺 llms.txt”从谷歌侧 P0 降为非谷歌助手侧 P1；谷歌侧 P0 只保留“首页没有 Organization 标记”与“与谷歌搜索相关的爬虫/抓取被挡”（以实测为准）。
  - **robots.txt 放行清单分两组**（2026-12-07 第七十八批读回原文后定稿，见文末增补）：GPTBot、ClaudeBot、PerplexityBot、anthropic-ai、Bytespider、OAI-SearchBot 服务非谷歌助手；Google-Extended 只管训练与非搜索引用许可，与搜索收录资格无关，挡它不记为发现侧 P0。
- **结构化数据：** 生成式 AI 搜索不要求，也没有专用标记；本篇第③项 JSON-LD 核对继续做，理由是富媒体结果资格与可见文字一致性，不是 AI 必需项。
- **问题卡同步订正：** `cards/problem-solution/problem-geo-unchecked-llms-missing.md` 补升级记录，llms.txt 缺失只记为非谷歌助手侧缺口。

### 度量增补：GSC 生成式 AI 报表看三点
- 报表入口与 2026-12-01 升级内容见本篇上一节增补；新增看口径：高点击率页面学规律、持续有流量页与 spike 后衰减页分开看、Insights 查询组上升组作下一步内容灵感、主题印象份额（某查询组 AI 回答含本站链接的比例）低的核心主题先查内容是否过期。
- 社媒与视频平台属性（YouTube、Instagram、TikTok、X）可加进 Search Console 看其在生成式 AI 功能中的表现；同品牌网站与平台属性可建属性组看合并数据。
- 报表无查询级数据前，不作“AI 带来询盘”的结论（沿用上一节口径）。

### 不做的事（官方口径，本篇执行边界）
- 不为每个查询变体各建一页（规模化内容滥用）；扇出查询的变体不单独建页。
- 不把内容切成小块、不只为 AI 重写内容、不求非真实提及。

## 2026-12-07 增补（持续研究第七十八批：Google-Extended 作用域读回定稿）

来源：谷歌官方页面《How the Google-Extended Product Token Works》（developers.google.com/crawling/docs/google-extended，2026-12-07 全文读回，58 行）与《Control the Content You Share on Search》（developers.google.com/search/docs/crawling-indexing/control-what-you-share，2026-12-07 全文读回，73 行）。本节定稿第七十七批留下的待核项：Google-Extended 的作用域与搜索收录资格的关系。

### 定稿：Google-Extended 只管训练与非搜索引用许可
- **管什么：** robots.txt 里的独立产品标记，管已抓内容是否用于训练未来基础模型（Gemini 系列）与在谷歌生成式 AI 产品里引用作答时提供索引内容（grounding），但**搜索与其他搜索服务除外**。
- **不管什么：** 官方原话——不影响站点进入谷歌搜索，也不作谷歌搜索的排名信号。AI 概览与 AI 模式的收录资格不在它手里。
- **没有单独爬虫：** 谷歌不跑单独的 Google-Extended 爬虫；Googlebot、GoogleOther 等现有爬虫抓页时一并记录该页的 Google-Extended 状态，再由系统限制下游训练与非搜索引用。服务器日志里永远不会出现 Google-Extended 的访问记录，核查只读 robots.txt 本身，不查日志。
- **例外（挡了也照常用）：** 检测与防止垃圾、滥用、安全威胁、欺诈等模型；只做单一任务的专用模型（如机器人模型）；无障碍、转录、翻译类功能与模型；已有其他同意覆盖的产品与功能。
- **挡了也不全挡：** 其他未挡 Google-Extended 的网站上的相同或相似内容仍可被用于训练与引用；模型仍可输出指向本站域名的引用或链接；其他网站提到或链接本站时，本站仍可能因此出现在生成式 AI 回答里。
- **责任在站长：** 每位站长须在内容发布或被转载的域名上自行加 robots.txt 控制，只在本站加了标记，转载站不跟。

### 两套控制互不替代（与 Search Generative AI Control 分工）
- **搜索内 AI 功能（AI 概览、AI 模式、Discover 生成式功能）：** 只由 Search Console 里的 Search generative AI Control 管（三态 include / exclude / inherit from parent，全站级，见本篇上一节）。内容控制页把这一项列为搜索侧的控制方法，**通篇不提 Google-Extended**，反证后者不是搜索控制。
- **训练与非搜索引用（Gemini 应用、Vertex AI）：** 只由 Google-Extended 管。挡 Google-Extended 去不掉 AI 概览里的引用；用 Search generative AI Control 排除搜索内 AI 功能，也拦不住模型训练。
- **本站口径：** 要被引用就不排除（沿用上一节）；Google-Extended 是否挡，按 Kaneko 意愿决定，不作发现侧动作——挡与不挡都不改变搜索收录与 AI 概览资格。

### 对本篇检查项的修正
- **第②项 robots.txt 清单分两组记：** 一组是非谷歌助手爬虫（GPTBot、ClaudeBot、PerplexityBot、anthropic-ai、Bytespider、OAI-SearchBot）与 llms.txt，属非谷歌助手侧；另一组是 Google-Extended，属训练与非搜索引用许可侧。两组各记各的，不混成一张“AI 爬虫放行清单”。
- **P0 判定收紧：** “AI 爬虫被拒绝”记 P0 只限谷歌搜索相关抓取被挡（Googlebot 被挡）与非谷歌助手侧按 Kaneko 意愿的放行项；Google-Extended 被挡只记为训练许可选择，不记 P0、不记为发现缺口。
- **核查方法：** Google-Extended 只核 robots.txt 文本，不查服务器日志、不查 GSC 报表（无对应报表）；改动后验收看 robots.txt 实时内容。
- **内容控制页另有一点：** robots.txt 挡抓取在该页只列为图片与视频的适用方法（谷歌只收录允许 Googlebot 抓取的媒体文件），不是网页通用的内容屏蔽法；网页屏蔽仍靠删内容、设密码或 noindex。本篇不据此改其他章节，只登记。

## 2026-12-07 增补（持续研究第七十九批：llms.txt 别名一致性验收）

来源：Pedro-MAFS/ftcs docs/18《官网 GEO-SEO 双轨优化》§2.1 别名表与 §2.2 llms.txt 写法，只读深读；方法已按本站口径改写。

- 别名三处一致：llms.txt 里的品牌别名须与首页 JSON-LD alternateName 与首页文案里的别名逐字一致；三处任一处改别名，另两处同步改；别名只写真实在用的叫法，不编新叫法。
- 适用侧：只对非谷歌 AI 助手侧有意义（谷歌搜索不使用 llms.txt，见本篇第七十七批订正）；验收记在非谷歌助手侧 P1，不进谷歌侧 P0。
- 验收：三处别名清单逐项一致；改别名后重读 llms.txt 与首页 JSON-LD 核对。
- 边界：先查 Yoast 是否已生成 llms.txt（见本篇 awesome-waimao-seo 增补），手工建文件前不重复造文件；建文件本身仍由博客对话执行并测试。

## 2026-12-08 增补（持续研究第八十三批：页面级摘要控制补入 AI 引用控制三分工）

来源：谷歌搜索中心官方规范《Robots meta tag, data-nosnippet, and X-Robots-Tag specifications》（developers.google.com/search/docs/crawling-indexing/robots-meta-tag，2026-12-08 全文读回，504 行）；本站送达值核查 2026-12-08 00:09–00:15 北京时间（只读，见本节末“本站现状”）。本批不新建文档编号（父级编号协调冻结中），只升级本篇、问题卡与知识点清单；图谱不新增节点。

### 定稿：AI 引用控制是三条腿，不是一条
- **搜索内 AI 功能（AI 概览、AI 模式、Discover 生成式功能）：** 只由 Search Console 里的 Search generative AI Control 管（全站级三态，见本篇上一节）。
- **训练与非搜索引用：** 只由 Google-Extended 管（见本篇第七十八批增补）。
- **页面级摘要与 AI 直接输入（本批补入）：** 由 robots meta 标记、data-nosnippet 属性与 X-Robots-Tag 响应头管，按页生效。本篇此前只记了前两条，缺这一条会误判为“要被引用就只能全站开关”，实际上可以按页收紧或放开。
- 三条互不替代：全站开关排除搜索内 AI 功能，拦不住模型训练；挡 Google-Extended，去不掉 AI 概览里的引用；页面级摘要控制只管该页在结果与 AI 回答里的呈现量，不管收录资格与训练许可。

### 规则表（按官方规范用自己的话重述）
- **nosnippet：** 该页不出文字摘要、不出视频预览；静态图片缩略图在有助于体验时仍可能出现。适用于谷歌全部结果形态（网页、图片、Discover、AI 概览、AI 模式），并会阻止该页内容被用作 AI 概览与 AI 模式的直接输入。不是 noindex：页面仍可被收录与展示，只是没有摘要。
- **max-snippet:数字：** 文字摘要最多用多少字符。0 等于 nosnippet；-1 表示由谷歌自选长度；冒号后没有可解析数字时整条规则被忽略。同样会限制 AI 概览与 AI 模式可用作直接输入的内容量。结构化数据里的描述值也受它封顶，但富媒体结果资格本身不受影响——要管结构化数据呈现，改结构化数据本身，不靠这条规则。
- **max-image-preview：** 图片预览尺寸，只取 none（不出预览）、standard（默认尺寸）、large（可到视口宽度）三档。不写时由谷歌自选默认尺寸。
- **max-video-preview:数字：** 视频预览最多多少秒。0 表示最多只用静态图片（按 max-image-preview 走）；-1 表示不限；没有可解析数字时忽略。
- **data-nosnippet（元素级）：** 只对 span、div、section 三种元素有效；是布尔属性，写任何值都被忽略。未闭合的标签会把之后的内容一并吞进不展示范围；不要用脚本给已有节点加删该属性（渲染前后提取时机不确定），新节点须在加入文档时就带上；自定义元素须包在三者之一里才可用。包在 data-nosnippet 里的结构化数据仍可用于搜索结果。
- **notranslate：** 不在搜索结果里提供该页翻译。**noimageindex：** 该页图片不被收录。**unavailable_after:日期时间：** 指定日期时间后该页不再出现在搜索结果里，须用 RFC 822、RFC 850 或 ISO 8601 等通用格式，格式无效时忽略；到期后谷歌会大幅降低该网址抓取频率。**indexifembedded：** 只在与 noindex 同用时生效，允许被其他页嵌入的内容仍被收录。**all / none：** all 等于无限制（默认值，写了也无作用）；none 等于 noindex, nofollow。
- **X-Robots-Tag：** 同一套规则走 HTTP 响应头，适用于 PDF、图片、视频等放不进页面标记的非网页文件；可写多行或逗号分隔，可在规则前加爬虫名只针对某家爬虫。
- **合并规则：** 多条规则可写进一个标记（逗号分隔）或分写多个标记；通用标记与针对某爬虫的标记并存时，按限制更强的一方合计执行；一处误加的限制会压过另一处的允许。
- **生效前提：** 标记与响应头都要等爬虫取到页面才会被读到；robots.txt 挡住抓取时，标记等于不存在。想让限制生效，先放行抓取。
- **谷歌已不用的旧规则：** noarchive（缓存链接功能已不存在）、nocache、nositelinkssearchbox（站内链接搜索框功能已不存在），谷歌搜索均忽略。不要拿 noarchive 当谷歌侧的保护手段。

### 必应侧只作候选（未读回官方页原文）
- 二手汇总称：必应仍读 noarchive 与 nocache 用于 Copilot 回答（noarchive 是不在聊天与 Copilot 里链接、不用于训练；nocache 是只显示网址、标题与摘要）；2026 年 10 月 30 日微软公告称 2027 年 2 月 1 日起改用 ai-training 与 ai-grounding 两项新偏好，2027 年 3 月 1 日后 noarchive 与 nocache 不再作训练与引用偏好。以上均未读回必应官方页原文（bing.com 文本抓取被策略拦截），只作候选，不写入本站执行口径；下一轮读回必应官方页后再定。
- 2026-12-08 第八十五批再试：blogs.bing.com 文本抓取仍返回按策略拦截，bing.com 技术文档页本轮未另试（第八十四批已确立同域拦截）；候选等级不变，详见文末增补。
- 结论不变：同一页的同一条规则在谷歌与必应可能效果不同，跨引擎核对须分开记。

### 本站现状（2026-12-08 00:09–00:15 北京时间实测，只读）
- 首页与报价页均无 robots meta 标记：通过站点自身 Yoast SEO 端点读回两页 head 输出（Yoast SEO plugin v29.0），首页与报价页均无 `<meta name="robots">`，max-snippet、nosnippet、max-image-preview、max-video-preview、noarchive、notranslate、noimageindex 七项指令词在 head 输出中全部无匹配。
- 即本站当前对摘要与 AI 直接输入不做页面级限制，默认姿态与“要被引用”一致，无需改动。
- 报价页地址纠正：https://hongyuecap.com/quote/ 打开是 404，报价页实际地址是 https://hongyuecap.com/request-a-quote/（首页导航 GET FREE QUOTE / REQUEST A QUOTE 均指向该地址）；本次核查以该地址为准。
- 未核实（2026-12-08 第八十四批已用服务器端方式复核：两页响应头里均无 X-Robots-Tag，见文末增补）：X-Robots-Tag 响应头未能核实——浏览器工具无查看响应头途径，结论只基于 Yoast head 输出，不是原始 HTML 逐字节比对；响应头一项须另用服务器端方式复核后才能记为已核实。首页浏览器标签标题与 Yoast head 输出标题不完全一致，疑似缓存所致，与本次结论无关。
- 停用期间首页 robots 单次读到 noindex, follow（docs/247 留待复核项）：本次复核未再现——两页 head 输出中均无 robots 标记，该单次读数按临时状态处理，不再列为待修项；若后续再现，按 docs/37 复查顺序处理。

### 对本篇检查项的补入
- **审计清单新增一行（页面级摘要控制，P1）：** 8 个重要页的送达 robots 值记入 docs/247 口径冻结表；默认应为“无限制”，任一页出现限制须记明原因与 Kaneko 决定，无决定不设限。核查方法：读 Yoast head 输出（页面标记）+ 服务器端复核响应头（X-Robots-Tag），两者分开记，不互相代替。
- **P 级判定：** 摘要控制不进 P0——本站要被引用，默认无限制不是缺口；误加 nosnippet 或 max-snippet:0（等于去掉摘要与 AI 直接输入）才记为问题，按误伤重要页处理；有意限制某页时，限制本身须有 Kaneko 决定并记入冻结表。
- **复查顺序（与 docs/37 同一套，先分目标再查取到内容）：** 先定该页要不要摘要与 AI 引用；再查送达值（页面标记与响应头分开）；再查多处冲突（取更限制者）；再查是否已重新抓取；最后看搜索结果与 AI 回答的呈现变化，不用当天数据下结论。

### 停用条件
- 用 nosnippet 或 max-snippet:0 藏起本应被引用的内容，或把它当 noindex 用。
- robots.txt 挡抓取的同时指望页面标记生效；或只查后台开关不查送达值。
- 拿 noarchive、nocache 当谷歌侧的 AI 保护手段。
- 靠脚本给已有节点加删 data-nosnippet，或把 data-nosnippet 写到 span、div、section 以外的元素上。
- 把 max-snippet 的数字当点击率手段：它是上限不是目标长度，谷歌自选长度；改数字后须重测呈现，不用单次结果下结论。
- 必应侧 ai-training / ai-grounding 未读回官方原文前，不写入本站执行口径。

### 实施记录（本批）
- 目标层被展示→被点击；输入材料为谷歌 robots meta 官方规范全文与本站两页送达 head 值；执行渠道为 Yoast head 输出核对、服务器端响应头复核、GSC 生成式 AI 报表；验收证据为 8 个重要页送达 robots 值记入 docs/247 口径冻结表且默认无限制、X-Robots-Tag 经服务器端复核、误加限制按 docs/37 顺序处理；停用条件见本节末尾。本批不新建文档编号与图谱节点，只升级本篇、问题卡与知识点清单；X-Robots-Tag 响应头已于第八十四批服务器端复核（两页均无），必应侧差异仍留待核对官方原文。

## 2026-12-08 增补（持续研究第八十四批：必应侧两项待核的收尾——IETF 共享训练偏好读回、本站 robots.txt 与 X-Robots-Tag 服务器端复核）

来源：IETF 草案 draft-kelley-aipref-training-preference-signal-01《Machine-Readable Training Preference Signal》（datatracker.ietf.org，作者 Anthropic 的 K. Kelley；-01 版 2026-11-16，2027-05-20 到期；2026-12-08 全文读回）；微软 2026-10-30 公告的二手一致转述（Search Engine Land 当日报道直接引述公告原文，webometrics、search.agency、clickminded、backlnk、rapidurlindexer 五处独立汇总口径一致）；必应官方页（blogs.bing.com 公告原文、bing.com 技术文档）本轮仍未读回——本环境浏览器工具对 blogs.bing.com 与 bing.com 返回“按策略拦截”，不是 404、不是登录墙，属环境侧限制；本站送达值复核 2026-12-08 00:20–00:25 北京时间（只读：两页响应头、robots.txt 全文、两页原始 HTML 中 robots / bingbot 标记 grep）。本批不新建文档编号（父级编号协调冻结中），只升级本篇、问题卡与知识点清单；图谱不新增节点。

### 定稿：共享训练偏好是 robots.txt 里的一组策略标记（IETF 草案读回）
- 写法：robots.txt 里写一组 User-Agent 为 `__usage_ai-training` 的组，组内用已有的 Allow / Disallow 写偏好；草案不发明新指令名、不改 robots.txt 语法，旧解析器会把它当不认识的用户组忽略。
- 语义：该组内 Disallow 某路径，表示不希望该路径内容被用于 AI 训练；Allow 表示希望被用于训练；没有这组，表示没有表达偏好（不是默认拒绝，也不是默认允许，按各家默认走）。
- 通配组不算：User-Agent: * 的组不能被解释为匹配该策略标记，想表达偏好必须单独写这一组。
- 与抓取分开：内容使用偏好与抓取管理相互独立；这组标记本身不是抓取指令，不挡爬虫；想限抓取仍须另写爬虫产品标记的组。私人协议可覆盖该偏好。
- 状态：只是互联网草案（work in progress），-01 版 2026-11-16 发布、2027-05-20 到期，尚未成为标准；采用方与草案文本都可能变，须在到期前后重读。

### 必应侧候选记录升级（官方原文仍未读回，只记二手一致口径）
- 微软 2026-10-30 公告的三个控制（多家独立汇总一致，Search Engine Land 直接引述公告原文）：
  - AI 训练：整站用 robots.txt 共享标记组写，也可按页用 meta 标记或响应头改写该页；两态 allow / disallow。
  - AI 引用（grounding）：只按页写，用 `<meta name="Bingbot" content="ai-grounding:...">` 或 X-Robots-Tag 响应头；三态 allow（默认）、disallow（不用于 AI 回答）、disallowextended（只用于微软自家 AI 产品，不进微软向第三方提供的引用服务）。
  - 训练与引用各自决定，互不替代；两项默认都是允许，不写等于允许。
- 时间表（多家一致）：2026-12-15 起在 Bing Webmaster Tools 里给已用旧指令的合资格站点提供临时引用控制；2027-02-01 起按重新抓取逐步执行新偏好；2027-03-01 后 noarchive 与 nocache 不再被当作训练与引用偏好，旧指令用户须在此之前改配新偏好；临时引用偏好 2027-09-30 到期。
- 影响边界（公告原话转述）：选 disallowextended 或 disallow 会明显降低该站在 AI 生成体验里的可见度，但传统必应搜索结果资格不受影响。
- 旧指令现状（多家一致）：noarchive 是不在聊天与 Copilot 里链接、不用于训练；nocache 是只显示网址、标题与摘要，训练也只用这三项；两者并存时按 nocache 算。2027-03-01 后这两条不再作训练与引用偏好。
- 采用等级不变：以上仍是候选——官方公告原文与技术文档页未读回（环境策略拦截 bing.com 与 blogs.bing.com），不写入本站执行口径；下轮有其他通路时先读回原文再定稿。

### 本站现状更新（2026-12-08 服务器端复核，只读）
- X-Robots-Tag 已核实：首页与报价页响应头里均无 X-Robots-Tag（curl -I，2026-12-08 00:20–00:25 北京时间；两页均返回 200，服务器 LiteSpeed / Hostinger）。第八十三批留下的“响应头未能核实”一项至此关闭，结论是“无该响应头”，不是“有但未读到”。
- 页面标记二次核实：两页原始 HTML 里 grep 均无 `<meta name="robots">`，也无 `<meta name="bingbot">`；与第八十三批 Yoast 端点读回一致，互相佐证。
- robots.txt 全文读回（2026-12-08）：
  ```
  User-agent: *
  Allow: /
  Content-Signal: ai-input=yes,ai-train=no

  Sitemap: https://hongyuecap.com/sitemap_index.xml
  ```
- 三点判定：
  1. 没有 `__usage_ai-training` 组：按 IETF 草案，本站目前没有通过共享标记表达训练偏好；通配组 `User-agent: *` 不能被当作该策略标记。
  2. 没有 Google-Extended 组，也没有 Bingbot 组：本站目前没有对谷歌训练许可、必应抓取写任何 robots.txt 规则。
  3. `Content-Signal: ai-input=yes,ai-train=no` 这一行写在 robots.txt 里：它不是 RFC 9309 的 robots.txt 规则，解析器按未知行忽略，不能替代共享训练偏好；且响应头里也没有 Content-Signal（同次复核），即这行偏好目前没有任何已核实的生效通道。何人何时写入、原意是不是响应头，待查，不猜。
- 当前有效姿态：训练与引用两项均无任何限制，默认允许，与“要被引用”的目标一致，无需改动；是否要表达“不训练”或“有限引用”，须 Kaneko 决定后才写，不由本轮自定。
- 审计清单更新：页面级摘要控制一行（P1）的核查方法中，“服务器端复核响应头”一项已完成——两页均无 X-Robots-Tag；8 页送达 robots 值记入 docs/247 口径冻结表的验收仍按原口径，响应头一栏记“无”。

### 停用条件补一条
- 把 robots.txt 里的 Content-Signal 行当作已生效的训练偏好，或把它当作共享标记的替代写法。
- 在 IETF 草案到期（2027-05-20）或微软 2027-02-01 执行日前后不重读原文，沿用旧口径下结论。

### 实施记录（本批）
- 目标层被展示→被点击；输入材料为 IETF 草案全文、微软公告二手一致转述、本站两页响应头与 robots.txt 全文；执行渠道为草案原文核对、本站服务器端复核、GSC 生成式 AI 报表；验收证据为 X-Robots-Tag 两页均无（服务器端已核实）、robots.txt 三点判定记入本篇、必应侧仍为候选未入执行口径；停用条件见本节。本批不新建文档编号与图谱节点，只升级本篇、问题卡与知识点清单；必应官方原文读回仍待其他通路，编号碰撞重算仍待父级协调。

## 2026-12-08 增补（持续研究第八十五批：谷歌共享训练偏好官方博文读回、必应官方原文再试仍被拦截、编号碰撞清点与 robots.txt 复核）

来源：谷歌搜索中心官方博文《Supporting a shared AI training control for websites》（John Mueller，2026-10-30，developers.google.com/search/blog/2026/10/ai-training-control，2026-12-08 文本抓取全文读回，67 行）；必应官方页再试：blogs.bing.com 文本抓取返回“按策略拦截”（2026-12-08，与第八十四批结论一致），bing.com 技术文档页本轮未另试（第八十四批已确立同域拦截，不重复测）；本站 robots.txt 复核 2026-12-08 约 00:30 北京时间（只读 curl，返回 200）。本批不新建文档编号（父级编号协调冻结中），只升级本篇、问题卡与知识点清单；图谱不新增节点。

### 定稿：谷歌侧共享训练偏好三条官方口径
- 计划不是现行控制：谷歌宣布的是“计划支持”，目标 2027 年与其他 AI 提供方一起支持，进展另行更新；博文没有给出上线日期，也没有给出标记写法本身，写法仍以 IETF 草案为准。2027 年执行前不把共享标记写成已生效的谷歌控制。
- 联动规则（博文原意转述）：网站用共享标记表示不参与训练、且没有明确写 Google-Extended 时，谷歌计划把这理解为等同于网站拒绝了 Google-Extended。反过来，网站明确允许 Google-Extended 的，有资格出现在回答中并通过 Gemini 应用里的引用获得点击。两条合在一起的后果：只写共享标记拒绝训练，会同时关掉 Gemini 应用引用这条路；想拒绝训练又保留 Gemini 应用引用，须同时明确允许 Google-Extended——这是博文条件句本身留出的口子，不是本站推断；最终行为仍待 2027 年实施后复核，实施前不写入本站执行口径，只记为待定决策点。
- 各家控制并行：现有各家控制继续有效，网站可以在行业通用信号之外再按提供方单独写；新机制用的是 IETF 训练定义，其余 AIPREF 词汇的多方讨论还在继续。博文还提到该提议与欧盟《人工智能法》下通用人工智能模型提供方行为准则一致，该准则把 robots.txt 认作发布方表达机器可读偏好的主要方式——只记为背景，不作本站合规结论。
- 谷歌侧没有引用偏好：这篇博文只谈训练，不谈引用（grounding）；谷歌侧的引用控制仍按已定稿的三分工（Search generative AI Control、Google-Extended、页面级摘要控制）走，不因本篇博文改变。

### 必应侧仍为候选（再试仍被拦截）
- 2026-12-08 文本抓取 blogs.bing.com 公告页返回“按策略拦截”，不是 404、不是登录墙，与第八十四批一致；bing.com 技术文档页本轮未另试。必应侧 ai-training / ai-grounding 仍只作候选，不写入本站执行口径。
- 二手一致口径再补独立来源（Search Engine Land 当日报道直接引述公告原文；ayrank 全文对照谷歌与必应博文；rightshold、windowsforum、nhimg tracker 口径一致）：三控制与四段式时间表、页级训练设置覆盖 robots.txt 设置、引用无全站写法、引用不改变传统必应搜索资格、训练与引用互不替代。以上只加强候选的可信度，不改变采用等级；定稿仍待官方原文读回。

### 本站现状复核（2026-12-08 约 00:30 北京时间，只读）
- robots.txt 全文与第八十四批 00:20 复核一致，无变化：`User-agent: * / Allow: / / Content-Signal: ai-input=yes,ai-train=no / Sitemap: https://hongyuecap.com/sitemap_index.xml`。Content-Signal 一行仍在，写入来源与原意仍待查（公开侧无法判定，须进后台查）。
- 当前有效姿态不变：无共享标记组、无 Google-Extended 组、无 Bingbot 组，训练与引用两项均默认允许，与“要被引用”一致，无需改动；是否表达限制须 Kaneko 决定。

### 停用条件补两条
- 把谷歌“计划 2027 年支持”写成共享标记今天已在谷歌生效，或按共享标记写法推断 Gemini 应用引用必然保留。
- 只写共享标记拒绝训练，却默认 Gemini 应用引用不受影响；或在未明确允许 Google-Extended 的情况下承诺“拒绝训练、保留引用”。

### 实施记录（本批）
- 目标层被展示→被点击；输入材料为谷歌官方博文全文、必应公告二手一致转述、本站 robots.txt 复核；执行渠道为官方原文核对、本站服务器端复核、GSC 生成式 AI 报表；验收证据为谷歌侧三条口径记入本篇、必应侧仍为候选未入执行口径、robots.txt 复核无变化；停用条件见本节。本批不新建文档编号与图谱节点，只升级本篇、问题卡与知识点清单；必应官方原文读回仍待其他通路，编号碰撞（274–277 各两份）重算仍待父级协调。

## 2026-12-08 增补（持续研究第八十六批：必应公告原文读回、Content-Signal 来源定稿、二手日期订正）

来源：微软必应公告《Your content, your choice: clearer preferences for training and grounding》（Fabrice Canel，2026-10-30，https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/，2026-12-08 00:28–00:32 北京时间浏览器全文读回，页面正常打开，无拦截、404 或登录墙）；Cloudflare 新闻稿《Cloudflare Gives Creators New Tool to Control Use of Their Content》（2025-09-24，全文读回）；独立分析 vaza.ai《Content-Signal in robots.txt: Why Google and Bing Ignore It》全文读回；本站 robots.txt 与响应头 curl 复核（2026-12-08 约 00:35 北京时间）与 WP 后台只读核查（同一时段，只读，未改任何内容）。本批新建文档 293 篇与问题卡 content-signal-no-effect-channel，图谱新增 2 节点、3 关系；编号碰撞（274–277 各两份）仍待父级协调，本轮不动。

### 定稿：必应侧四条官方口径
- 字段名与取值：训练偏好字段名为 Ai-Train，引用偏好字段名为 Ai-Input，取值均为 yes / no；未指定时必应默认假定内容可用于训练和接地。
- 设置位置三分开：robots.txt 里按 User-agent 组写 Ai-Train: no / Ai-Input: no；页面 meta 标签写 `<meta name="Ai-Train" content="no">` / `<meta name="Ai-Input" content="no">`；HTTP 响应头写 Ai-Train: no / Ai-Input: no。页面级设置优先于 robots.txt 的站点级设置。
- 生效时间：Ai-Train 对必应搜索自公告日（2026-10-30）起立即生效，Copilot 及其他微软 AI 系统在随后数周陆续生效；Ai-Input 自当年晚些时候起分阶段生效，先必应搜索、后 Copilot 及其他系统，无具体日期。网站管理员偏好页：https://www.bing.com/webmasters/preferences。
- noarchive/nocache 改含义：必应在 2026 年底前停止把 noarchive 与 nocache 当作 AI 训练与接地偏好解读，此后只保留传统含义（noarchive = 不显示缓存链接，nocache = 不缓存页面）；此后表达 AI 偏好须改用 Ai-Train 与 Ai-Input。
- 公告全文未提到 Content-Signal：全文检索“Content-Signal”与“ai-input”均无匹配。必应公告的写法是 Ai-Train / Ai-Input，不是 Content-Signal。

### 定稿：Content-Signal 来源与效力
- 来源：Cloudflare 2025 年 9 月 24 日发布的厂商策略文本（Content Signals Policy），以 CC0 释出；不是谷歌、必应或标准组织的东西，也不是 IETF 草案的一部分。Cloudflare 为要求其管理 robots.txt 的客户自动更新文件并提供生成工具；发布时 380 万以上域名使用其托管 robots.txt 服务。
- 语义：三信号 search / ai-input / ai-train 各三态（yes 允许、no 不允许、缺省等于未表达偏好）；search 是建搜索索引与返回链接摘录、不含 AI 生成摘要，ai-input 是把内容输入模型作实时回答（检索增强、引用、生成式 AI 搜索答案），ai-train 是训练或微调模型。`use` 信号（immediate / reference / full，2026-07 新增）只见独立分析转述，未读回 Cloudflare 原文，记为候选。
- 效力：截至 2026 年 7 月，没有任何主流爬虫或大模型厂商公开承诺执行 Content-Signal；谷歌只认四字段、未知行按 RFC 9309 被忽略，必应同样不支持、同样报未知指令。Lighthouse v13.0.2（2026-01）不再报错只是 lint 规则变了，不是爬虫开始执行。
- 本站这行不是 Cloudflare 托管输出：本站响应头无 Cloudflare 标记（服务器 LiteSpeed、平台 Hostinger，robots.txt 带 WP Rocket/旧版本（公开版隐去版本号） 标识）；托管默认值是 search=yes, ai-train=no（后加 use=reference）且附带注释块；本站写法无 search、有 ai-input=yes、无注释块、无 use=。本站这行按词表读作允许引用、不允许训练，search 缺省；姿态与本站目标一致，但无任何已核实的执行通道，当前有效姿态仍是默认允许。

### 订正：二手四段式日期与公告原文冲突
- 84/85 批登记的二手一致口径含四段式时间表（2026-12-15 临时控制、2027-02-01 起按重抓执行、2027-03-01 后 noarchive/nocache 不再作训练与引用偏好、2027-09-30 临时偏好到期）。公告原文读回后确认：公告写的是 Ai-Train 立即生效、Ai-Input 当年晚些时候分阶段生效、noarchive/nocache 在 2026 年底前改含义；四段式日期不在公告原文里。四段式日期仍只作候选，不得写成公告原文的说法；其可能来源是必应网站管理员工具的 AI 偏好常见问题页，下一轮读回后再定。

### 本站现状复核（2026-12-08，curl + WP 后台只读）
- robots.txt 全文与 84/85 批一致，无变化：`User-agent: * / Allow: / / Content-Signal: ai-input=yes,ai-train=no / Sitemap: https://hongyuecap.com/sitemap_index.xml`（CRLF 行尾）。
- 生成来源已查到一层：public_html/robots.txt 为物理文件、118 字节、最后修改 2026 年 6 月 11 日 22:53、Locked: no；Yoast 文件编辑器显示同样的 5 行；不是 WordPress 虚拟 robots.txt，也不是当前由插件动态生成。
- 写入者仍查不到：文件管理器与 Yoast 编辑器均不记作者；Wordfence 审计日志模式为不记录，近期摘要只有 2026 年 12 月 5–8 日的登录和 12 月 7 日的插件启用/禁用记录，无 robots.txt 相关记录。仅有的一条时间接近的线索是 WPCode 片段 7160 号 HongYueCap SEO Hygiene Guard（作者 MR. JIN，创建于 2026 年 6 月 11 日 22:35，与文件修改时间相差 18 分钟），该片段已于 2026 年 8 月 2 日因函数重声明错误被自动停用，且在其可见代码中未定位到 Content-Signal 的用法；时间接近只是事实，不作因果推断。
- 当前有效姿态不变：无共享标记组、无 Google-Extended 组、无 Bingbot 组、无 Ai-Train/Ai-Input 行，训练与引用两项均默认允许，与“要被引用”一致，无需改动；是否表达限制须 Kaneko 决定。

### 停用条件补两条
- 把 Content-Signal 写成谷歌或必应支持的控制，或把 ai-train=no 写成已生效的训练防护。
- 把二手四段式日期写成必应公告原文的说法，或把公告“当年晚些时候”写成具体日期；把文件修改时间或片段创建时间当作写入者证据。

### 实施记录（本批）
- 目标层被展示→被点击；输入材料为必应公告原文全文、Cloudflare 新闻稿全文、独立分析全文、本站 robots.txt 全文与响应头、物理文件信息、WPCode 片段 7160 记录；执行渠道为官方原文核对、本站服务器端复核、WP 后台只读核查、GSC 生成式 AI 报表；验收证据为必应侧四条口径与 Content-Signal 来源效力记入本篇与 293 篇、二手日期冲突已标候选、robots.txt 生成来源已查到物理文件一层、写入者仍记为未核实；停用条件见本节。本批新建文档 293 篇与问题卡 content-signal-no-effect-channel，图谱新增 2 节点、3 关系；必应网站管理员工具 AI 偏好常见问题页读回、WPCode 片段 7160 完整代码复核、Kaneko 姿态决定仍待下一轮；编号碰撞（274–277 各两份）重算仍待父级协调。

## 2026-12-08 增补（持续研究第八十七批：必应网站管理员工具 AI 偏好常见问题页读回、四段式日期定稿）

来源：必应网站管理员工具官方常见问题页《New AI Preferences - Bing Webmaster Tools》（https://www2.bing.com/webmasters/help/new-ai-preferences-2t1cc16d），2026-12-08 00:38–00:39 北京时间浏览器读回，Q1–Q21 全文可见，无需登录（偏好设置页本身 https://www.bing.com/webmasters/preferences 未登录会重定向到介绍页，常见问题页是公开帮助页，不走登录；首次打开曾短暂空白，重新加载一次后完整渲染）；Medium 文章 Leaper 2026-11-17《Bing Grounding vs Training Opt-Out》来源链接即此页，其文内引用的常见问题页说法与本次读回一致，交叉佐证。本批不新建文档编号与图谱节点，只升级本篇、问题卡与知识点清单。

### 定稿：四段式日期是常见问题页原文，不是公告原文
- 2026-12-15：临时引用过渡偏好在网站管理员工具里开放，只针对截至当日正在用 noarchive 或 nocache 的站点，其他站点无需任何过渡动作。
- 2027-02-01：新偏好随抓取开始生效。
- 2027-03-01：维持引用限制的截止日——想继续限制，须在此之前同时做两件事：在页面上发布 AI 引用偏好、在网站管理员工具里登记临时引用偏好（因为 2 月到 3 月 1 日之间未必能重抓到页面上的新偏好）；训练偏好同样须在 3 月 1 日前发布，之后 noarchive 与 nocache 不再被当作训练偏好。
- 2027-09-30：临时偏好到期，或被重抓发现的新引用偏好取代，以先到者为准。
- 2026-10-30 只是公告日：常见问题页 Q4 明说该日是公告，新偏好自 2027-02-01 随抓取生效。
- 本节取代 84/85 批的候选记录：四段式日期自此由候选升为已采用，出处是必应网站管理员工具 AI 偏好常见问题页；此前“不得写成公告原文的说法”仍有效，正确出处写法就是本页。

### 定稿：三个引用取值与设置位置三分工（常见问题页 Q6、Q7、Q9、Q1）
- 三个引用取值：Allow 是默认，无需动作，也可明写；DisallowExtended 只限微软自家体验（AI Mode、AI Overview、Copilot、Microsoft 365），排除微软向第三方提供的引用服务（Web IQ、Foundry 引用接口）；Disallow 则内容完全不用于生成回答。常见问题页警示，选后两项会明显降低内容在 AI 生成体验里的可见度。
- 设置位置：训练可在 robots.txt（整站或路径，用共享偏好组）或页面级（meta 标签或响应头）写，取值 Allow / Disallow；引用只按页写（meta 标签或响应头），robots.txt 里没有引用写法，取值三态；引用与训练各自独立；页面级训练设置覆盖 robots.txt 的站点级设置。
- 与第八十六批公告口径的对照：公告说 Ai-Train 对必应搜索自公告日起立即生效、Ai-Input 当年晚些时候分阶段生效；常见问题页说新偏好自 2027-02-01 随抓取生效。两者在生效时点上的表述有出入，并列记录，不强行调和；对本站执行无影响。另有一处归属订正：Medium 文章把 2027-02-01 归于“必应博客”的说法不准确，该日期出自常见问题页，不是公告原文。

### 本站结论不变
- 本站不用 noarchive / nocache，2026-12-15 的临时偏好开放与本站无关，2027-03-01 前无需做任何事；当前默认允许姿态不变，是否表达限制仍须 Kaneko 决定。
- 复核点：2027-02-01 前后重读常见问题页一次，看生效口径有无变化；2027-03-01 前复核关键页无 noarchive / nocache 标记。

### 停用条件补一条
- 把四段式日期写成必应公告原文的说法，或把常见问题页的 2027-02-01 写成公告的生效口径。
- 对无 noarchive / nocache 的站点套用过渡两步（发页面偏好加登记临时偏好）。

### 实施记录（本批）
- 目标层被展示→被点击；输入材料为必应网站管理员工具 AI 偏好常见问题页全文（Q1–Q21）与本站 robots.txt 复核；执行渠道为官方原文核对、本站服务器端复核、GSC 生成式 AI 报表；验收证据为四段式日期、三取值、设置位置三分工记入本篇，问题卡与知识点清单同步；停用条件见本节。本批不新建文档编号与图谱节点，只升级本篇、问题卡与知识点清单；WPCode 片段 7160 完整代码复核、编号碰撞重算仍待下一轮；公开同步未推送（多并行线程在途、编号碰撞待父级协调，本地同步记录最后仍为 481658dc）。

## 2026-12-08 增补（持续研究第八十九批：片段 7160 代码全文查找定稿、内容来源分层）

来源：本站 WP 后台只读核查（2026-12-08 00:44–00:46 北京时间，浏览器只读，未改任何内容），编辑器内全文查找（CodeMirror 查找，逐词从文首检索）。本批不新建文档编号与图谱节点，只升级本篇、293 篇、问题卡与知识点清单。

### 定稿：Content-Signal 这一行措辞的来源是片段 7160 的过滤钩子
- 【第九十一批订正：本节行号与代码写法已作废，见文末第九十一批增补。】片段 7160 HongYueCap SEO Hygiene Guard 代码第 541–548 行确有 robots_txt 过滤钩子：第 541 行注释 `//robots_txt`，第 542 行 `add_filter('robots_txt', function ($output, $public) {`，第 546 行原文为 `$output .= "User-agent: *\nAllow: /\nContent-Signal: ai-input=yes,ai-train=no\n";`，与 robots.txt 文件前三行逐字一致。
- 全文查找确认：Content-Signal、ai-train、ai-input、User-agent 均在第 546 行，robots_txt 在第 541 行注释与第 542 行过滤钩子；全文未见字面 robots.txt（只出现下划线 robots_txt）；file_put_contents / fwrite 全文检索无匹配（一次正则合并检索，未分别做两次字面检索）。各字符串在全文中的全部出现次数未统计，只确认首个匹配位置。
- 结论分两层：内容来源已核实为片段 7160 的过滤钩子输出；物理文件写入者与写入方式仍未核实——钩子只改虚拟输出、不写文件，物理文件须另有写入动作；修订栏共 9 条（6 条可见 + 3 条未展开），作者均显示 John Doe，相对时间为 5–7 月前，无具体日期，片段最后修改时间仍未核实。
- 现时状态：片段已于 2026-08-02 08:03:35 因函数重声明错误被自动停用，当前 Inactive；且 robots.txt 是物理文件、直接提供，钩子现时不起作用。Content-Signal 行的当前生效姿态不变（无已核实执行通道，默认允许），是否表达训练限制仍须 Kaneko 决定。
- 88 批“只读到头尾、中间未读”的记录已被本批取代：中间代码已由全文查找覆盖，不再是未读；但 88 批已核实的元数据（PHP、Auto Insert、Run Everywhere、优先级 10、约 686 行、头尾为低价值页加 noindex 逻辑）仍有效。

### 停用条件补一条
- 把片段 7160 经 robots_txt 钩子输出这一行措辞，等同于它写了物理文件；或把时间接近（创建 22:35、文件修改 22:53）当作文件写入证据。

### 实施记录（本批）
- 目标层被展示→被点击；输入材料为片段 7160 编辑页全文查找结果（第 541–548 行原文、7 个字符串逐项结果、修订栏照录）与本站 robots.txt 复核；执行渠道为官方原文核对、本站服务器端复核、WP 后台只读核查、GSC 生成式 AI 报表；验收证据为内容来源分层判定记入本篇与 293 篇，问题卡与知识点清单同步；停用条件见本节。本批不新建文档编号与图谱节点，只升级本篇、293 篇、问题卡与知识点清单；物理文件写入者与写入方式、编号碰撞重算仍待下一轮；公开同步未推送（多并行线程在途、编号碰撞待父级协调，本地同步记录最后仍为 481658dc）。

## 2026-12-08 增补（持续研究第九十批：物理 robots.txt 写入者查无直接记录，本项关闭；钩子行号与写法两次读数待调和）

来源：本站 WP 后台与 Hostinger hPanel 只读核查（2026-12-08 00:49–00:59 北京时间，浏览器只读，未改任何内容、未点击保存、未启用或停用插件与片段）。本批不新建文档编号与图谱节点，只升级本篇、293 篇、问题卡与知识点清单。

### 定稿：写入者与写入方式查无直接记录，本项关闭
- 五处只读检查均未发现能指认写入者或写入方式的直接证据：① WPCode 修订栏共 9 条（6 条可见 + “3 Other Revisions”按钮），作者均显示 John Doe，只有相对时间（5 月前 ×4、6 月前 ×1、7 月前 ×1），无具体日期；修订区被“Code Revisions is a Pro Feature”覆盖，免费版无法查看任何一条修订内容，无法确认钩子最早出现在哪一条修订；且全站仅 2 名用户（hongyuecap.com，显示名 HongYueCap--JinGuangFu，本站谷歌账号邮箱（公开版已脱敏）；lisi，显示名 si, li），没有任何名为 John Doe 的用户——John Doe 很可能只是插件显示的占位名，不作第三个人的证据，也不作写入者证据；片段列表无“最后修改”列，片段最后修改的具体日期时间在界面上查不到。② 已装 28 个插件全部启用，逐一核对无任何活动日志类插件；强制使用插件 4 个与强化扩展 1 个均非日志插件。③ Yoast 文件编辑器只显示 5 行内容与保存按钮，无创建时间、作者或“由谁创建”的提示。④ hPanel 文件管理器详情只有名称、大小、最后修改时间（2026-06-11 22:53:07）与哈希值链接，无所有者、无作者、无编辑历史或版本功能；域级会话一度报无权限后变 403，全套餐会话可正常进入（只记现象）。⑤ hPanel Activity Log 共 51 条，最新一页 10 条（2026-11-03 至 2026-05-18）只有 CDN、PHP 版本、子域名、网站恢复等基础设施操作，无 2026-06-11 的记录、无任何文件编辑类记录；Wordfence 审计日志页原文“审计日志模式：不记录。”；WP 文件管理器“日志”页是 Pro 版演示截图，无真实记录。
- 结论：Yoast 编辑器保存、文件管理器编辑/上传、FTP/SFTP 等方式均无法区分；仅剩的间接线索只有片段作者 MR. JIN、18 分钟时间顺序与三处内容逐字一致，均不是写入者证据，不得据此推断 MR. JIN 写了该文件。本项就此关闭，不再列为待查——除非将来出现新的日志来源（活动日志插件装好后产生的新记录不追溯旧事，只能管以后）。当前默认允许姿态不变，是否表达训练限制仍须 Kaneko 决定。

### 已调和：钩子行号与写法以第九十批读数为准（第九十一批重读定稿）
- 第九十一批重读（2026-12-08 01:02–01:04 北京时间，浏览器只读，未改任何内容）：全文件只有一个 robots_txt 钩子，第 544 行 `add_filter('robots_txt', function ($output, $public) {`、第 545 行 `return "User-agent: *\nAllow: /\nContent-Signal: ai-input=yes,ai-train=no\n\nSitemap: https://hongyuecap.com/sitemap_index.xml\n";`、第 546 行 `}, 99, 2);`，与第九十批读数逐字一致；以 ai-input 复查同样仅在第 545 行出现一次。第八十九批记的第 541–548 行与 `$output .=` 写法在当前代码中不存在（当前第 541 行是 `}`、第 542 行是 `}, 99);`、第 546 行是 `}, 99, 2);`，全文件无 `$output .=` 形式的该行，也无第二处 robots_txt 或第二处 ai-input），89 批只覆盖了输出的前三行、漏掉了 `\n\nSitemap: https://hongyuecap.com/sitemap_index.xml\n`。三次读数之间无任何编辑动作（89 批 00:44–00:46、90 批 00:49–00:59、91 批 01:02–01:04 均为只读，片段自 2026-08-02 起一直停用），89 批读数定为误读，予以订正；本篇第八十九批增补节的行号记录自此作废，不再作为定稿引用。今后写执行动作引用钩子时，以第 544–546 行 `return` 单字符串写法（优先级 99、参数个数 2）为准。内容来源“片段 7160 的钩子输出”这一结论本身不受影响；return 字符串展开后正好是 5 行，与物理 robots.txt 5 行对应。

### 停用条件补一条
- 把修订作者 John Doe 当作真实存在过的第三个用户，或把片段创建时间与文件修改时间相差 18 分钟当作文件写入证据。
- 以单次读到的行号与代码写法为准写执行动作——【第九十一批已调和：以第 544–546 行 `return` 单字符串写法为准，见文末第九十一批增补；89 批读数已订正为误读。】

### 实施记录（本批）
- 目标层被展示→被点击；输入材料为 WP 后台五处只读核查结果（修订栏、用户清单、插件清单、Yoast 编辑器、hPanel 文件详情与 Activity Log）与本站 robots.txt 复核；执行渠道为本站 WP 后台只读核查、主机面板只读核查、GSC 生成式 AI 报表；验收证据为写入者查无直接记录的定稿与钩子读数待调和的并列记录记入本篇与 293 篇，问题卡与知识点清单同步；停用条件见本节。本批不新建文档编号与图谱节点，只升级本篇、293 篇、问题卡与知识点清单；【第九十一批已完成钩子行号与写法重读调和，见文末增补；】编号碰撞重算仍待下一轮；公开同步未推送（多并行线程在途、编号碰撞待父级协调，本地同步记录最后仍为 481658dc）。

## 2026-12-08 增补（持续研究第九十一批：片段 7160 钩子行号与写法重读调和定稿）

来源：本站 WP 后台只读核查（2026-12-08 01:02–01:04 北京时间，浏览器只读，未改任何内容、未点击保存、未启用或停用片段）。本批不新建文档编号与图谱节点，只升级本篇、293 篇、问题卡与知识点清单。

### 定稿：钩子行号与写法以第九十批读数为准，第八十九批读数订正为误读
- 重读结果：WPCode 片段 7160 号 HongYueCap SEO Hygiene Guard 编辑页（登录用户 MR. JIN，片段 Inactive，因 Cannot redeclare hongyuecap_seo_hygiene_current_path() 于 2026-08-02 08:03:35 被自动停用，与此前记录一致），代码共 686 行（第 686 行为空行），全文件只有一个 robots_txt 钩子：第 544 行 `add_filter('robots_txt', function ($output, $public) {`、第 545 行 `return "User-agent: *\nAllow: /\nContent-Signal: ai-input=yes,ai-train=no\n\nSitemap: https://hongyuecap.com/sitemap_index.xml\n";`、第 546 行 `}, 99, 2);`，优先级 99、参数个数 2；与第九十批读数逐字一致。CodeMirror 查找框本版本不显示“1 of N”计数，单处判定依据为：首次查找直接定位第 544 行，再按回车仍停留在同一处；以 ai-input 复查同样仅在第 545 行出现一次。
- 89 批读数订正：第八十九批记的第 541–548 行与第 546 行 `$output .= "User-agent: *\nAllow: /\nContent-Signal: ai-input=yes,ai-train=no\n";` 在当前代码中不存在——当前第 541 行是 `}`、第 542 行是 `}, 99);`、第 546 行是 `}, 99, 2);`，全文件无 `$output .=` 形式的该行，也无第二处 robots_txt 或第二处 ai-input；89 批只覆盖了输出的前三行、漏掉了 `\n\nSitemap: https://hongyuecap.com/sitemap_index.xml\n`。三次读数之间无任何编辑动作（89 批 00:44–00:46、90 批 00:49–00:59、91 批 01:02–01:04 均为只读，片段自 2026-08-02 起一直停用），89 批读数定为当次读数误记，予以订正；本篇第八十九批增补节的行号记录自此作废，不再作为定稿引用。
- 相邻代码核对：第 534–542 行为 send_headers 加 `X-Robots-Tag: noindex, follow` 的低价值页逻辑块（第 540 行为 header 行），第 548 行起为 template_redirect 块；钩子 return 字符串展开后正好是 5 行（User-agent: * / Allow: / / Content-Signal: ai-input=yes,ai-train=no / 空行 / Sitemap: https://hongyuecap.com/sitemap_index.xml），与物理 robots.txt 5 行对应。
- 结论：今后写执行动作引用钩子时，以第 544–546 行 `return` 单字符串写法（优先级 99、参数个数 2）为准；内容来源“片段 7160 的钩子输出”这一结论本身不受影响；当前默认允许姿态不变，是否表达训练限制仍须 Kaneko 决定。

### 停用条件补一条
- 引用已被订正的 89 批行号（541–548 行）或 `$output .=` 写法写执行动作；或把重读调和说成代码被改过（三次读数之间无任何编辑动作）。

### 实施记录（本批）
- 目标层被展示→被点击；输入材料为片段 7160 编辑页重读结果（钩子原文与行号、匹配数判定、相邻代码块、编辑器总行数）与本站 robots.txt 复核；执行渠道为本站 WP 后台只读核查、GSC 生成式 AI 报表；验收证据为钩子行号与写法调和定稿记入本篇与 293 篇，问题卡与知识点清单同步，89 批增补节行号记录作废；停用条件见本节。本批不新建文档编号与图谱节点，只升级本篇、293 篇、问题卡与知识点清单；编号碰撞重算仍待下一轮；公开同步未推送（多并行线程在途、编号碰撞待父级协调，本地同步记录最后仍为 481658dc）。

## 实现记录
- 应用对账（2026-12-10）：此前无应用对账行、无统一承接清单；已有承接技能或任务但未按本组边界逐项复核；本轮已落入分享呈现、外联判定、海关数据与研究方法核对单第 1 节（内部文件 share-outreach-customs-research-checklist-20261210.md，触发时逐项填写，不改站、不发信、不开号、不花钱）。首个真实触发情形填写并回写实测记录后才记已实测，未填完不宣称已验收；扩池数、评分数与报告数不算询盘，只认真实询盘进入报价。
