# Content-Signal 来源与效力

本站 robots.txt 里有一行 `Content-Signal: ai-input=yes,ai-train=no`。这行字不是搜索引擎规则，也不是标准组织发布的写法：它是 Cloudflare 一家公司发布的厂商策略文本，写在 robots.txt 里表达内容用途偏好。截至目前，没有任何主流爬虫或大模型厂商公开承诺执行它。本篇只处理这一行的来源、语义与效力：它从哪来、每项值是什么意思、它到底能不能管住训练与引用。其他训练偏好写法本身见各分工篇，不在本篇重复。

## 目标层与归类
- 知识树位置：分支二“收录展示”为主枝，分支六“数据复盘”承接口径复核与本站送达值复查，分支一“建站装修承接”承接 robots.txt 生成来源；主干位置为被展示 → 被点击。对应问题卡：`cards/problem-solution/content-signal-no-effect-channel.md`。
- 目标层：被展示 → 被点击。共享训练偏好见 `docs/234-geo-audit-p0-p1-p2-llms.md` 文末增补（83–86 批），页面级摘要控制见 83 批，抓取规则文件写作见 `docs/36-robots-txt-writing-resource-allow.md`；本篇只处理 Content-Signal 这一行的来源、语义与效力，不处理其他训练偏好写法本身。
- 归类：建站装修、收录展示、内容运营、数据复盘。
- 采用等级：已采用两处官方口径。一是 Cloudflare 2025-09-24 新闻稿全文读回（2026-12-08）：Content Signals Policy 发布，信号为搜索、AI 输入、AI 训练三项，yes 允许、no 不允许、缺信号等于未表达偏好；Cloudflare 为要求其管理 robots.txt 的客户自动更新文件并提供生成工具；发布时 380 万以上域名使用其托管 robots.txt 服务。二是微软必应 2026-10-30 公告全文读回（2026-12-08 00:28–00:32 北京时间，浏览器实测，页面正常打开）：训练与引用偏好的字段名为 Ai-Train 与 Ai-Input，取值 yes / no，可写在 robots.txt、页面 meta 标签或 HTTP 响应头，页面级优先于站点级，未指定时默认两者都允许；Ai-Train 对必应搜索自公告日起立即生效，Copilot 及其他微软 AI 系统在随后数周陆续生效；Ai-Input 自当年晚些时候起分阶段生效，无具体日期；noarchive 与 nocache 在 2026 年底前不再被当作 AI 偏好解读，只保留传统含义；公告全文未提到 Content-Signal。

## 核心判断
- 来源定性：Content-Signal 是 Cloudflare 一家公司 2025 年 9 月 24 日发布的厂商策略文本，以 CC0 释出，任何网站都可抄用；不是谷歌、必应或任何标准组织发布的规则，也不是 IETF 草案的一部分。把它当作行业标准或搜索引擎规则，是来源误判。
- 三信号语义（按 Cloudflare 政策文本）：search 是建搜索索引、返回链接与简短摘录，不含 AI 生成的搜索摘要；ai-input 是把内容输入 AI 模型作实时回答，包括检索增强、引用与生成式 AI 搜索答案；ai-train 是训练或微调模型。每项三态：yes 允许、no 不允许、缺省等于未表达偏好——缺省不是允许，也不是拒绝。2026 年 7 月新增第四项 use（immediate / reference / full），只见独立分析转述，未读回 Cloudflare 原文，记为候选。
- 效力定性：截至 2026 年 7 月，没有任何主流爬虫或大模型厂商公开承诺执行 Content-Signal；谷歌 John Mueller 2026 年 7 月公开表示不知道有任何爬虫或大模型在使用该指令（该说法见独立分析全文转述，未读回原帖，只作候选佐证）。谷歌 robots.txt 只认 user-agent、allow、disallow、sitemap 四字段，未知行按 RFC 9309 被忽略；必应同样不支持，同样报未知指令。写了这行不等于获得了保护，删了这行也不影响抓取、收录与排名。
- 本站这行的语义：`Content-Signal: ai-input=yes,ai-train=no` 按 Cloudflare 词表读作允许把内容用作 AI 回答输入（可被引用），不允许用于训练；search 缺省，对搜索未表达偏好。姿态本身与本站目标一致（要被引用、不想被训练），但没有任何已核实的执行通道，当前有效姿态仍是默认允许（84/85 批结论不变）。
- 不是 Cloudflare 托管输出：本站响应头无 Cloudflare 标记（服务器 LiteSpeed、平台 Hostinger，robots.txt 带 WP Rocket 标识）；Cloudflare 托管默认值是 search=yes, ai-train=no（后加 use=reference），且附带注释块；本站写法无 search、有 ai-input=yes、无注释块、无 use=。本站这行措辞的来源是片段 7160 的 robots_txt 过滤钩子输出，不是 Cloudflare 自动注入；物理文件是否系复制该钩子输出而成未核实。钩子行号与写法已于第九十一批重读调和定稿（见下）：以第 544–546 行 `return` 单字符串写法为准，第八十九批记的第 541–548 行与 `$output .=` 写法在当前代码中不存在，定为误读，不再引用。
- 写入者分两层判定：robots.txt 是物理文件 public_html/robots.txt，118 字节，最后修改 2026 年 6 月 11 日 22:53:07（hPanel 文件管理器详情时间戳，第九十批复核）；Yoast 文件编辑器显示同样的 5 行；文件管理器与编辑器均不记作者，Wordfence 审计日志模式为不记录，无 robots.txt 相关记录。内容来源已核实：WPCode 片段 7160 号 HongYueCap SEO Hygiene Guard（作者 MR. JIN，创建于 2026 年 6 月 11 日 22:35，与文件修改时间相差 18 分钟；PHP 片段、Auto Insert、Run Everywhere、优先级 10，已于 2026 年 8 月 2 日 08:03:35 因函数重声明错误 Cannot redeclare hongyuecap_seo_hygiene_current_path() 被自动停用，当前 Inactive，代码共约 686 行）的 robots_txt 过滤钩子输出与物理文件 5 行逐字一致——这一行措辞的来源就是该片段；但钩子只改虚拟输出、不写文件，物理文件须另有写入动作。钩子原文与行号定稿（第九十一批重读调和，2026-12-08 01:02–01:04 北京时间，浏览器只读，未改任何内容）：全文件只有一个 robots_txt 钩子，第 544 行 `add_filter('robots_txt', function ($output, $public) {`、第 545 行 `return "User-agent: *\nAllow: /\nContent-Signal: ai-input=yes,ai-train=no\n\nSitemap: https://hongyuecap.com/sitemap_index.xml\n";`、第 546 行 `}, 99, 2);`，优先级 99、参数个数 2；以 ai-input 复查同样仅在第 545 行出现一次。第八十九批记的第 541–548 行与 `$output .= "User-agent: *\nAllow: /\nContent-Signal: ai-input=yes,ai-train=no\n";` 在当前代码中不存在——当前第 541 行是 `}`、第 542 行是 `}, 99);`、第 546 行是 `}, 99, 2);`，全文件无 `$output .=` 形式的该行，也无第二处 robots_txt 或第二处 ai-input；89 批只覆盖了输出的前三行、漏掉了 `\n\nSitemap: https://hongyuecap.com/sitemap_index.xml\n`。三次读数之间没有任何编辑动作（89 批 00:44–00:46、90 批 00:49–00:59、91 批 01:02–01:04 均为只读，片段自 2026-08-02 起一直停用），89 批读数与当前代码的出入只能是当次读数误记，定为误读，予以订正；90 批读数与本次重读逐字一致，定为唯一可引用口径。钩子上下相邻代码亦已核对：第 534–542 行为 send_headers 加 X-Robots-Tag: noindex, follow 的低价值页逻辑块，第 548 行起为 template_redirect 块；编辑器总行数 686 行（第 686 行为空行）。内容来源“片段 7160 的钩子输出”这一结论本身不受影响；今后写执行动作引用钩子时以 544–546 行 `return` 单字符串写法为准。
- 写入者查无直接记录（第九十批定稿，本项关闭）：2026-12-08 00:49–00:59 北京时间浏览器只读核查五处，均未发现能指认写入者或写入方式的直接证据——① WPCode 修订栏共 9 条（6 条可见 + “3 Other Revisions”按钮），作者均显示 John Doe，只有相对时间（5 月前 ×4、6 月前 ×1、7 月前 ×1），无具体日期；修订区被“Code Revisions is a Pro Feature”覆盖，免费版无法查看任何一条修订内容，无法确认钩子最早出现在哪一条修订；且全站仅 2 名用户（hongyuecap.com，显示名 HongYueCap--JinGuangFu，本站谷歌账号邮箱（公开版已脱敏）；lisi，显示名 si, li），没有任何名为 John Doe 的用户，修订作者与任何 WP 用户均对不上——John Doe 很可能只是插件显示的占位名，不作第三个人的证据，也不作写入者证据；片段列表无“最后修改”列，编辑页亦无最后修改时间，片段最后修改的具体日期时间在界面上查不到。② 已装 28 个插件全部启用，逐一核对无任何活动日志类插件（WP Activity Log、Simple History、Stream、WP Security Audit Log 等均无）；强制使用插件 4 个（Hostinger Preview Domain、Hostinger Smart Auto Updates、seo-fixes(1).php、seo-fixes.php）与强化扩展 1 个（advanced-cache.php）均非日志插件。③ Yoast 文件编辑器只显示 5 行内容与保存按钮，无创建时间、作者或“由谁创建”的提示。④ hPanel 文件管理器（File Browser v2.63.2-h2）详情只有名称、大小、最后修改时间与哈希值链接，无所有者、无作者、无编辑历史或版本功能；域级会话一度报无权限后变 403，全套餐会话可正常进入（只记现象，不作故障结论）。⑤ hPanel Activity Log 共 51 条，最新一页 10 条（2026-11-03 至 2026-05-18）只有 CDN 启用/禁用/清缓存、PHP 版本 8.2 改 8.5、子域名 factory 移除、网站恢复（备份）等基础设施操作，无 2026-06-11 的记录、无任何文件编辑类记录；Wordfence 审计日志页原文“审计日志模式：不记录。”；WP 文件管理器“日志”页是 Pro 版演示截图，无真实记录。结论：Yoast 编辑器保存、文件管理器编辑/上传、FTP/SFTP 等方式均无法区分；仅剩的间接线索只有片段作者 MR. JIN、18 分钟时间顺序与三处内容逐字一致，均不是写入者证据，不得据此推断 MR. JIN 写了该文件。本项就此关闭，不再列为待查——除非将来出现新的日志来源（活动日志插件装好后产生的新记录不追溯旧事，只能管以后）。
- 必应正路写法与本站写法不同：必应公告用的字段名是 Ai-Train 与 Ai-Input，可写在 robots.txt 里（例：User-agent: * 下写 Ai-Train: no），也可写页面 meta 或响应头；公告全文检索 Content-Signal 与 ai-input 均无匹配。把 Content-Signal: ai-input=yes,ai-train=no 当作必应 Ai-Input 写法，是字段名误认。
- 二手日期订正：84/85 批登记的二手一致口径含四段式时间表（2026-12-15 临时控制、2027-02-01 起按重抓执行、2027-03-01 后 noarchive/nocache 不再作训练与引用偏好、2027-09-30 临时偏好到期）。必应公告原文读回后确认：公告写的是 Ai-Train 立即生效、Ai-Input 当年晚些时候分阶段生效、noarchive/nocache 在 2026 年底前改含义；四段式日期不在公告原文里。第八十七批已定稿：四段式日期的出处是必应网站管理员工具 AI 偏好常见问题页原文（https://www2.bing.com/webmasters/help/new-ai-preferences-2t1cc16d，2026-12-08 读回 Q1–Q21），自此由候选升为已采用；“不得写成公告原文的说法”仍有效，正确出处写法就是本页。详见 docs/234 第八十七批增补。
- 正确表达本站姿态的路（只记方法，不执行）：必应侧在 robots.txt 写 Ai-Train: no，Ai-Input 不写即默认允许引用；谷歌侧用 IETF 共享标记 `__usage_ai-training` 组拒训练（谷歌计划 2027 年支持，见 85 批联动规则：只写共享标记拒训练且未明写 Google-Extended 时，等同拒 Google-Extended，会同时关掉 Gemini 应用引用这条路）。是否表达限制须 Kaneko 决定，本轮不改 robots.txt。
- 保留与删除的取舍：留着的代价是一条验证器 cosmetic 警告，外加欧盟 2019/790 第 4 条权利保留的文字记录；删掉的代价是没有。两种做法都不改变任何爬虫行为。唯一错误的做法是写了 ai-train=no 就以为内容不会被训练。

## 常见误判与误伤
- 把 Content-Signal 当作谷歌或必应支持的标准写法。
- 把验证器不再报错（Lighthouse v13.0.2 之后）当作爬虫开始执行。
- 把 ai-train=no 当作训练防护，只写这一行就不再补真实控制。
- 把 search 缺省读作允许搜索，或读作拒绝搜索。
- 把 Content-Signal: ai-input=yes 当作必应 Ai-Input: yes 的等价写法。
- 把二手转述的 2027-02-01 / 2027-03-01 日期写成必应公告原文的说法。
- 把文件最后修改时间（2026-06-11 22:53）当作 Content-Signal 这一行的写入时间与作者证据。
- 把片段 7160 经 robots_txt 钩子输出这一行措辞，等同于它写了物理文件——钩子只改虚拟输出、不写文件，物理文件的写入者与写入方式已查无直接记录（90 批定稿，本项关闭）。
- 把修订作者 John Doe 当作真实存在过的第三个用户——全站只有 hongyuecap.com 与 lisi 两名用户，John Doe 与任何 WP 用户均对不上，很可能只是插件显示的占位名。
- 把片段创建时间（22:35）与文件修改时间（22:53）相差 18 分钟当作文件写入证据——时间接近只是线索，不是写入动作的记录。
- 以单次读到的行号与代码写法为准写执行动作——钩子行号与写法已于第九十一批重读调和定稿：第 544–546 行 `return` 单字符串写法（优先级 99、参数个数 2）为唯一可引用口径；第八十九批记的第 541–548 行 `$output .=` 写法在当前代码中不存在，定为误读，不再引用。
- 删行时连同 Allow: / 或 Sitemap 行一起删掉，或把 robots.txt 整文件当作无效。

## 复查顺序
1. 读 robots.txt 全文：逐行确认 User-agent、Allow/Disallow、Content-Signal、Sitemap 各行是否齐全，Content-Signal 的值与信号项是否与本站意图一致。
2. 查响应头：确认响应头里有无 Content-Signal、Ai-Train、Ai-Input、X-Robots-Tag；文件里的行与响应头里的值分开记，不混为一条。
3. 查生成来源：确认 robots.txt 是物理文件还是虚拟文件、Yoast 文件编辑器显示内容是否与公开文件一致、有无插件或代码片段在改写。
4. 对照官方口径：谷歌四字段清单、必应公告 Ai-Train/Ai-Input 写法、IETF 草案共享标记写法，三处分开对照，不把一家写法搬到另一家。
5. 判定有效姿态：只认已核实的生效通道；没有通道的偏好记为未生效声明，不记为已表达的限制。
6. 决策留 Kaneko：是否表达训练限制、是否保留 Content-Signal 行，列为待 Kaneko 决定的事项，不在本轮自定。

## 实现步骤
1. 定触发条件：robots.txt 被改动、AI 偏好官方口径更新、验证器新报未知指令、Kaneko 问起训练与引用姿态。没有触发条件时不例行改写。
2. 写 robots.txt 归属表：每行登记来源（物理文件/插件/代码）、最后核实时间、官方依据；Content-Signal 行单独登记来源“厂商策略文本、非标准”，效力“无已核实通道”。
3. 表达限制先走决策：想拒训练时，先由 Kaneko 定姿态，再按家写——必应写 Ai-Train: no，谷歌写共享标记组并处理 Google-Extended 联动；写完后复核整文件，确认 Allow 与 Sitemap 行未被破坏。
4. 保留 Content-Signal 行时：在归属表里写明它只是立场声明，验收不认它为控制；删行时只删这一行，不动其他行。
5. 做负向回归：改后重读 robots.txt 全文与两页响应头；验证器警告只作 cosmetic 记录，不当作故障修。
6. 发布后复查：按 2027 年实施节点重读谷歌与必应原文，复核联动规则与生效日期是否变化。

## 执行渠道
robots.txt 全文、响应头、Yoast 文件编辑器、WPCode 片段清单、谷歌 robots.txt 文档、必应公告原文、IETF 草案、GSC 生成式 AI 报表。

## 输入材料
Cloudflare 新闻稿全文、必应公告原文全文、本站 robots.txt 全文与响应头、物理文件信息（大小、修改时间）、WPCode 片段 7160 记录（含 robots_txt 过滤钩子定稿读数：第 544–546 行 `return` 单字符串写法，优先级 99、参数个数 2，第九十一批重读调和；第八十九批 541–548 行 `$output .=` 写法已订正为误读，不再引用）、WP 后台用户清单（仅 hongyuecap.com 与 lisi 两名用户）、已装插件清单（28 个启用 + 4 个强制使用 + 1 个强化扩展，无活动日志类插件）、hPanel Activity Log（51 条，最新一页 10 条无 2026-06-11 记录、无文件编辑类记录）、Yoast 文件编辑器显示内容。

## 验收证据
- 来源成立：Content-Signal 的 Cloudflare 出处、发布时间与 CC0 性质已核实，不写成搜索引擎规则或标准。
- 语义成立：三信号三态按政策文本解读，本站这行的 ai-input=yes、ai-train=no、search 缺省三项分开判定。
- 效力成立：无已核实执行通道已记入，验证器警告只作 cosmetic 记录，不当作防护或故障。
- 写法成立：必应 Ai-Train/Ai-Input 写法与 Content-Signal 写法分开记录，二手 2027 日期已标冲突候选，不写成公告原文。
- 来源成立：robots.txt 物理文件、大小、修改时间（2026-06-11 22:53:07）、Yoast 编辑器一致性已核实；内容来源已核实为片段 7160 的 robots_txt 过滤钩子输出（与文件 5 行逐字一致），钩子行号与写法已于第九十一批重读调和定稿（第 544–546 行 `return` 单字符串写法，优先级 99、参数个数 2；89 批 541–548 行 `$output .=` 写法已订正为误读）；物理文件写入者与写入方式已查无直接记录（90 批五处核查定稿，本项关闭，不再列为待查）。
- 决策成立：是否表达限制已列为 Kaneko 待定事项，未擅自改 robots.txt。

## 停用条件
- 把 Content-Signal 写成谷歌或必应支持的控制，或把 ai-train=no 写成已生效的训练防护。
- 把验证器不再报错当作爬虫开始执行该指令。
- 把二手 2027 日期写成必应公告原文的说法，或把公告“当年晚些时候”写成具体日期。
- 把文件修改时间或片段创建时间当作写入者证据。
- 未经 Kaneko 决定就往 robots.txt 写 Ai-Train: no 或共享标记组。
- 改 robots.txt 时破坏 Allow、Disallow 或 Sitemap 行。

## 证据与边界
已采用的官方口径：Cloudflare 新闻稿（2025-09-24，全文读回）发布 Content Signals Policy，信号为搜索、AI 输入、AI 训练，yes 允许、no 不允许、缺信号等于未表达偏好，Cloudflare 为要求其管理 robots.txt 的客户自动更新文件并提供生成工具，发布时 380 万以上域名使用其托管 robots.txt 服务；微软必应公告《Your content, your choice: clearer preferences for training and grounding》（Fabrice Canel，2026-10-30，2026-12-08 00:28–00:32 北京时间浏览器全文读回）规定 Ai-Train 与 Ai-Input 取值 yes / no，可写 robots.txt、页面 meta 标签或 HTTP 响应头，页面级优先于站点级，未指定时默认两者都允许，Ai-Train 对必应搜索自公告日起立即生效、Copilot 及其他微软 AI 系统随后数周陆续生效，Ai-Input 自当年晚些时候起分阶段生效、无具体日期，noarchive 与 nocache 在 2026 年底前不再被当作 AI 偏好解读、只保留传统含义，公告全文未提到 Content-Signal，网站管理员偏好页为 https://www.bing.com/webmasters/preferences；必应网站管理员工具 AI 偏好常见问题页（https://www2.bing.com/webmasters/help/new-ai-preferences-2t1cc16d，2026-12-08 00:38–00:39 北京时间浏览器读回 Q1–Q21 全文，无需登录）定稿四段式日期：2026-12-15 临时引用过渡偏好只向截至当日用 noarchive / nocache 的站点开放、2027-02-01 新偏好随抓取生效、2027-03-01 为维持引用与训练限制的截止日、2027-09-30 临时偏好到期或被重抓取代；三个引用取值（Allow / DisallowExtended / Disallow）与训练 robots.txt 或页面级、引用只按页写的三分工亦为本页原文，公告与常见问题页在生效时点上的表述出入并列记录。已采用的本站实测数据：2026-12-08 约 00:35 北京时间 curl 读回 robots.txt 全文（User-agent: * / Allow: / / Content-Signal: ai-input=yes,ai-train=no / Sitemap: https://hongyuecap.com/sitemap_index.xml，CRLF 行尾）与响应头（服务器 LiteSpeed、平台 Hostinger，robots.txt 带 WP Rocket/旧版本（公开版隐去版本号） 标识，无 Cloudflare 标记）；2026-12-08 00:28–00:32 北京时间浏览器只读核查 WP 后台：public_html/robots.txt 为物理文件、118 字节、最后修改 2026 年 6 月 11 日 22:53、Locked: no，Yoast 文件编辑器显示同样的 5 行；写入者查不到（文件管理器与编辑器均不记作者，Wordfence 审计日志模式为不记录，无 robots.txt 相关记录）；WPCode 片段 7160 号 HongYueCap SEO Hygiene Guard（作者 MR. JIN，创建于 2026 年 6 月 11 日 22:35）仅为时间接近的线索，其可见代码中未定位到 Content-Signal 用法，且该片段已于 2026 年 8 月 2 日因函数重声明错误被自动停用、当前不是生成来源。候选：`use` 信号（immediate / reference / full，2026-07 新增）只见独立分析转述，未读回 Cloudflare 原文；John Mueller 2026 年 7 月“不知道有任何爬虫或大模型在使用该指令”的说法见独立分析全文转述，未读回原帖，只作候选佐证，不单独作为采用依据。边界：本篇只定 Content-Signal 这一行的来源、语义与效力，不改 robots.txt；是否表达训练限制须 Kaneko 决定；2027 年实施节点前后须重读谷歌与必应原文复核；判定依据为 83–91 批与本篇已采用规则；下一轮接续：编号碰撞解决后重算文档数；2027-02-01 前后重读常见问题页复核生效口径，2027-03-01 前复核关键页无 noarchive / nocache 标记；报价页重测时加跑代理友好六条检查。附带所见（90 批，不作结论）：domains/hongyuecap.com/robots.txt 另有一份 2.68 KiB、最后修改 2026-05-03 18:54:42 的旧文件（在网站根目录之外，不提供服务），套餐根目录另有一份 76 B、约一年前的 robots.txt；public_html 目录另有 fix-seo.php、fix-yoast.php、fix-all.php、install-fix.php、redirects.php、restore_pages_final.php 等文件（均为约 7 个月前），内容未打开核查。

## 实现记录
- 应用对账（2026-12-10）：此前无应用对账行、无统一承接清单；本站现状未盘点或未实测的未应用候选；本轮已落入线索外联判定、领英承接与站长后台报告核对单第 4 节（内部文件 lead-outreach-search-report-checklist-20261210.md，触发时逐项填写，不改站、不发信、不开号、不花钱）。首个真实触发情形填写并回写实测记录后才记已实测，未填完不宣称已验收；分级、分类与报告有效项不算询盘，只认真实询盘进入报价。
