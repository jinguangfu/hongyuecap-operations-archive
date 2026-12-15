# SEO 插件 IndexNow 提交行为的读数边界

四家主流 SEO 插件都可能替网站向 IndexNow 发通知，但免费还是付费、发什么动作、有没有提交记录、密钥谁管，各家写法不同。本篇回答装 SEO 插件的站该用哪一个提交者、以及“只留一个提交者”的判定怎么做。它不回答 IndexNow 协议本身的密钥格式、批量上限与状态码——那是 `docs/339-bing-indexnow-reading-boundaries.md`；不回答四种提交方式怎么选——那是 `docs/338-bing-url-submission-indexnow-reading-boundaries.md`；不回答官方 IndexNow 插件本身的行为——那是 `docs/340-wordpress-indexnow-plugin-reading-boundaries.md`；更不回答提交后收录了没有——那是 `docs/334-bing-url-inspection-reading-boundaries.md`。

## 目标层与归类
- 知识树位置：分支六“数据复盘”为主枝，分支二“收录展示”承接主动通知与收录判定对照，分支一“建站装修承接”承接插件选择与设置归属。主干位置为被收录 → 被展示。对应问题卡：`cards/problem-solution/seo-plugin-indexnow-submission-misread.md`。
- 目标层：被收录 → 被展示为主。插件只决定变更网址多快被通知出去，不直接产生收录或展示。
- 归类：建站装修、收录展示、数据复盘。
- 采用等级：已采用的官方口径以四家官方文档页为准（2026-12-08 读回全文，见“证据与边界”）；第三方对比文章的说法只作候选，不作行为依据。

## 核心判断
- 一个站只留一个 IndexNow 提交者。每个提交者各自生成并托管一把密钥、各自发通知；两个提交者同时发布同一变更，等于两把密钥、两份重复通知，浪费抓取配额，还让“谁发的、发没发成”查不清。SEOPress 5.4 发布说明写明，后台会提醒“IndexNow”或“Bing Webmaster Url Submission”这类同类插件已启用以免冲突。接入任何一个之前，先查本站是否已在发布（见 `docs/339` 与 `docs/340` 的复查顺序），已在发布的不要再加第二个。
- Yoast：只有付费版才有 IndexNow。Yoast 官方发布文章（Yoast SEO 19.2 / Premium 18.8，2022-06-28 发布、2025-07-01 更新）写明 IndexNow 在 Yoast SEO Premium 里、默认开启，只有一个开关可开可关，除此之外没有其他设置；发布或更新内容时自动 ping IndexNow；关掉 IndexNow 后，Yoast 只在那时才用 XML 站点地图 ping 必应。免费版没有这个功能。官方文字只写发布与更新两类触发，删除是否触发未写，不作推断；是否拦截 noindex 页、提交记录在哪里看，官方文字未写，不作推断；价格以官方定价页为准，本轮未读回，不引用第三方报价。
- Rank Math：免费版就有，功能最全。官方知识库文章《How to Use IndexNow With Rank Math》（2022-01-25 发布、2023-09-26 更新）写明：IndexNow 提交在 Rank Math 免费版里开箱即用；先在 Rank Math SEO 里启用 Instant Indexing 模块，再到 Rank Math SEO → Instant Indexing → Settings 选自动提交的内容类型、确认已生成 API 密钥、保存；密钥由 Rank Math 自动生成并动态托管，可点 Change Key 重新生成、点 Check Key 打开密钥位置核对；新文章发布或修改时自动提交，设为 NoIndex 的网址不自动提交；常见问题一节写明创建、更新、删除都会自动 ping。手动提交有三种：Submit URLs 页批量粘贴、文章列表行操作“Instant Indexing: Submit Page”、批量操作“Instant Indexing: Submit Pages”。History 一节列出每次提交的响应码：200 已提交、202 已收到待验证密钥、400 格式错、403 找不到密钥、422 网址属于别的站、429 单次 POST 超过 10,000 条。常见问题另写明：要进 Instant Indexing 设置须先开插件的高级模式（Advanced Mode）。注意名字陷阱：Rank Math 的“Instant Indexing”模块走 IndexNow，另有一个独立插件才走谷歌 Indexing API，两者不要混读。
- AIOSEO：付费版 Basic 档起才有。官方文档页（最后更新 2026-08-14）与功能页写明：自 4.1.7 起集成 IndexNow API，在 Feature Manager 里启用 IndexNow 插件后自动配置完成、密钥自动生成并托管；功能页常见问题写明 IndexNow 适用于 Basic 档及以上的付费客户。触发是发布新内容或更新已有页面、文章与自定义文章类型；4.1.7 发布文章另列删除文章与页面也会通知。核对办法只有一种：到 All in One SEO » General Settings » Webmaster Tools 打开 IndexNow 块看到 API 密钥，把密钥加 `.txt` 拼到首页地址后在浏览器打开，能看到密钥即表示功能正常；换密钥在同一位置更新或重新生成后保存。提交记录官方文档未写在哪里看，不作推断；是否拦截 noindex 页官方文字未写，不作推断。
- SEOPress：免费版就有，记录最细。官方指南《How to use the IndexNow API to instantly index a URL in Bing and Yandex》写明：装好 SEOPress 免费版后到 SEO → Instant Indexing 启用功能，General 里选 Bing / Yandex，Settings 里确认 Bing 密钥字段已有自动生成的密钥（空了就生成一个），勾选自动提交并保存；发布或更新受支持的公开文章或页面时自动提交；自 10.4 起，把已发布的文章、页面或受支持类型移进回收站也会通知 IndexNow，通知的是发布时的网址、不是回收站里的临时网址；改回草稿、改私密、不经回收站删除、在 WordPress 之外删页，须手动提交。手动提交在 General 页，每批最多 100 个网址、一行一个。History 标签页自 10.4 起记录每一次提交：日期、搜索引擎（IndexNow 一栏为 Bing / Yandex）、来源（手动或自动）、状态（Accepted 200 或 202、Failed 带状态码与错误信息、Not sent 表示请求没发出去）；记录保留最近 5,000 行，文章编辑器里 Content Analysis 标签下有单篇的 Indexing history 子标签（最近 20 次）。密钥由 WordPress 动态提供验证地址、不在磁盘上建实体文件，Settings 里有 Check saved key file 检查。谷歌永远不会被自动通知，即使 General 里选了谷歌，谷歌须手动提交——这与 IndexNow 分开记。
- 四家对照（只列官方原文写明的项，未写的一律标未核实，不拿一家补另一家）：

|  | Yoast | Rank Math | AIOSEO | SEOPress |
|---|---|---|---|---|
| 免费版有没有 | 没有，Premium 才有 | 有 | 没有，Basic 档起 | 有 |
| 自动触发 | 发布、更新（删除未写） | 发布、修改；常见问题写创建、更新、删除 | 发布、更新；发布文章另列删除 | 发布、更新；10.4 起移进回收站 |
| noindex 拦截 | 未写 | 不自动提交 noindex 网址 | 未写 | 未写（指南只写草稿与私密内容不适合做测试） |
| 手动提交 | 未写 | 批量页、单篇行操作、批量操作 | 未写 | General 页每批最多 100 个网址 |
| 提交记录 | 未写 | History 一节，含响应码 | 未写，只写密钥文件核对法 | History 标签页，5,000 行，含来源与状态 |
| 密钥管理 | 未写 | 自动生成并动态托管，可换可查 | 自动生成并托管，可在站长工具页换 | 自动生成，动态提供验证地址，可查 |
| 设置入口 | 一个开关 | Instant Indexing 模块与设置页 | Feature Manager 与站长工具页 | SEO → Instant Indexing |

- 本站二选一判定。本站用的是 Yoast（见 `docs/202` 与 `docs/247`，Yoast 输出值被 HY SEO Fix 插件覆盖），但装的是免费版还是 Premium 版未核实，先在 WordPress 后台插件列表与 Yoast 设置页逐项核对，不凭记忆下结论。判定分三档：已付费 Yoast Premium，用它自带的 IndexNow，不再装第二个提交者；用 Yoast 免费版，加装官方 Microsoft IndexNow 插件（见 `docs/340`），不要只为 IndexNow 付费升级；只为 IndexNow 从 Yoast 换到 Rank Math 或 SEOPress 不成立——换插件要迁全部 SEO 设置，风险大于收益，且四家最终都向同一个通用入口发通知、共享给同一批参与搜索引擎，提交效果没有档次差别。换 SEO 插件只在有其他理由时才另行评估。
- 日常使用映射（2026-12-07 周复盘后补记）。本方法是事件触发加每周复核，不是装完就完：发布、更新或删除重要页后，到所用提交者的记录（或必应站长工具 IndexNow 活动）里核对该网址出现过；每周复盘时用必应站长工具 URL 检查逐页查提交过的网址是否已收录，再看搜索效果报告有没有展示与点击。验收标准是提交记录与收录状态两条都对得上，缺一条都不算成立；方法在真实发布上跑过一次并在周复盘里判定之前，只算候选，不算已证实可用。

## 常见误判与误伤
- 以为装了 SEO 插件就自动在发 IndexNow：Yoast 免费版与 AIOSEO 免费版没有这个功能，Rank Math 须先启用 Instant Indexing 模块，SEOPress 须先启用功能并勾选自动提交。
- 两个提交者并行：官方 IndexNow 插件与 SEO 插件的 IndexNow 功能同时开着，等于两把密钥重复通知；SEOPress 后台已有同类插件提醒，看到提醒先停一个再查。
- 把 Yoast 的“默认开启”读成“免费版也有”：默认开启只在 Premium 里成立。
- 把 AIOSEO 的“激活即自动配置”读成“免费版也有”：功能页常见问题写明 Basic 档起，免费版 Lite 没有。
- 把 Rank Math 的 Instant Indexing 读成谷歌收录：模块走 IndexNow（必应等参与方），谷歌 Indexing API 是另一个独立插件，且谷歌官方只认 JobPosting 与 BroadcastEvent 两类标记。
- 把提交记录的有无当成提交有没有发生：Yoast 与 AIOSEO 官方文档未写提交记录，有记录可查的只有 Rank Math、SEOPress 与官方 IndexNow 插件；没记录可查时去必应站长工具看 IndexNow 活动，不凭“没看到”断定没提交。
- 把提交成功读成已收录：四家官方口径一致，提交只是通知，收录取决于各搜索引擎规则，另查 URL 检查。
- 为换密钥随手停用插件：Rank Math 点 Change Key 即可换，AIOSEO 在站长工具页换，官方 IndexNow 插件靠停用再启用且停用清本地数据——换法各家不同，不通用。

## 复查顺序
1. 先查现状：后台插件列表查本站装的 SEO 插件是哪一家、免费版还是付费版，IndexNow 功能开没开；根目录密钥文件是否存在；已在发布的只留一个提交者。
2. 再看设置：按上表逐项记录触发范围、noindex 拦截、手动提交入口、提交记录位置、密钥现状；官方未写的项记未核实，不补推断。
3. 再测触发：新建、更新、删除各一次，在提交记录或必应站长工具 IndexNow 活动里核对是否出现、网址是否正确。
4. 再测拦截：抽一页带 noindex 的页面更新，确认未被提交（Rank Math 官方写明不提交；其余三家以本站实测为准）。
5. 再看记录边界：Rank Math 与 SEOPress 的记录只记它们自己发出的；Yoast 与 AIOSEO 没有官方提交记录，完整活动去必应站长工具。
6. 再看结果：提交成功不等于收录，收录去 URL 检查，展示点击看搜索效果报告（`docs/335`）。
7. 本站状态核对：记查看日期、插件与版本、付费档位、开关与排除清单、触发与拦截实测结果；未核实按未核实登记。

## 执行渠道
Yoast 官方发布文章（https://yoast.com/yoast-seo-june-28-2022/）、Yoast 开发者文档 IndexNow 页（https://developer.yoast.com/features/integrations/indexnow/）、Rank Math 官方知识库（https://rankmath.com/kb/how-to-use-indexnow/）、AIOSEO 官方文档页（https://aioseo.com/docs/integrating-with-indexnow-to-instantly-re-index-your-content/）与功能页（https://aioseo.com/features/indexnow/）、SEOPress 官方指南（https://www.seopress.org/support/guides/how-to-use-the-indexnow-api-to-instantly-index-a-url-in-bing-and-yandex/）、本站 WordPress 后台插件与设置页（接入核查时）、必应站长工具 IndexNow 活动与 URL 检查（`docs/334`）、IndexNow 协议口径（`docs/339`）、官方 IndexNow 插件口径（`docs/340`）。

## 输入材料
插件记录（是哪一家、版本、免费还是付费、IndexNow 开关状态）、触发实测记录（新建更新删除日期与记录结果）、拦截实测记录（noindex 页抽查结果）、提交记录（各家记录位置截图日期、成功失败条数）、必应站长工具 IndexNow 活动记录、异常记录（失败重试结果）。

## 验收证据
- 定义成立：四家免费与付费分界已登记（Yoast Premium 才有、Rank Math 免费版有、AIOSEO Basic 档起、SEOPress 免费版有）。
- 触发成立：四家触发范围按官方原文分开登记，Yoast 删除、AIOSEO 删除以外的未写项未编造。
- 拦截成立：Rank Math 不提交 noindex 网址已登记；其余三家官方未写，本站抽查要求已登记。
- 记录成立：Rank Math History 响应码表、SEOPress History 5,000 行与单篇 20 次已登记；Yoast 与 AIOSEO 无官方提交记录已登记。
- 密钥成立：四家密钥生成与托管方式分开登记，换密钥方法各家不同已登记。
- 判定成立：只留一个提交者与本站三档二选一判定已登记；提交不保证收录已登记；判定只落在被收录 → 被展示一层。
- 使用映射成立：事件触发核对与每周复核、两条验收标准、真实发布跑过一次再判成立已登记。

## 停用条件
- 两个提交者同时发布同一变更。
- 触发与拦截未经本站实测就判定接入合格。
- 提交记录被当完整提交审计，或看不到被读成没提交。
- 提交成功被读成已收录。
- 只为 IndexNow 换 SEO 插件，或只为 IndexNow 给 Yoast 免费版付费升级。
- 提交成功但页面持续不进索引时仍把提交当成修复手段——此时停掉提交侧的投入，转关键词页加固与内链（2026-12-07 周复盘定下的替代方法）。
- 插件被当成站点地图替代品，或被推到点击询盘层。

## 证据与边界
已采用的官方口径：Yoast 官方发布文章 https://yoast.com/yoast-seo-june-28-2022/（2026-12-08 读回全文；2022-06-28 发布、2025-07-01 更新）——IndexNow 在 Yoast SEO Premium 18.8、默认开启、只有一个开关、除此之外没有其他设置，发布或更新时自动 ping，关掉后才用 XML 站点地图 ping 必应，支持方为必应、Seznam、Yandex，谷歌不支持；Yoast 开发者文档 https://developer.yoast.com/features/integrations/indexnow/（2026-12-08 搜索摘要读回）——网址创建或更新时 ping IndexNow 端点，密钥与网址一节写“待定”。Rank Math 官方知识库 https://rankmath.com/kb/how-to-use-indexnow/（2026-12-08 读回全文；2022-01-25 发布、2023-09-26 更新）——免费版开箱即用、Instant Indexing 模块、自动生成并动态托管密钥、不提交 noindex 网址、批量与单篇与批量操作三种手动提交、History 响应码表（200、202、400、403、422、429）、Change Key 与 Check Key、设置须开高级模式、常见问题写创建更新删除都自动 ping。AIOSEO 官方文档页 https://aioseo.com/docs/integrating-with-indexnow-to-instantly-re-index-your-content/（2026-12-08 读回全文；最后更新 2026-08-14）与功能页 https://aioseo.com/features/indexnow/（2026-12-08 读回全文）——自 4.1.7 起集成、Feature Manager 启用后自动配置、密钥自动生成并托管、Basic 档及以上才有、触发为发布新内容或更新已有页面文章与自定义类型、核对法为浏览器打开密钥 `.txt` 地址、换密钥在站长工具页更新或重新生成。SEOPress 官方指南 https://www.seopress.org/support/guides/how-to-use-the-indexnow-api-to-instantly-index-a-url-in-bing-and-yandex/（2026-12-08 读回全文）——免费版、SEO → Instant Indexing、选 Bing / Yandex、密钥自动生成、自动提交发布与更新、10.4 起移进回收站也通知、手动每批最多 100 个网址、History 标签页自 10.4 起记录每次提交（日期、搜索引擎、来源、状态，保留 5,000 行，单篇最近 20 次）、密钥由 WordPress 动态提供验证地址、Check saved key file 检查、5.4 发布说明有同类插件冲突提醒、谷歌永远不自动通知。候选：第三方对比文章（Yoast Premium 年费、AIOSEO Basic 年费、各家安装量、日志有无的横向表）只作候选，价格与安装量数字未采用；Yoast 删除触发、Yoast 与 AIOSEO 的 noindex 拦截与提交记录，官方原文未写，只作未核实，不采用第三方转述。未核实：本站 Yoast 是免费版还是 Premium 版、IndexNow 功能开没开、是否已有其他提交者在发布、开关与提交记录现状；四家插件的现行版本号（官方页所写版本为发布时版本，页面更新日期不等于插件现行版本）；Rank Math 与 SEOPress 在本站的实际触发与拦截行为。本批未进入微信、小红书、知乎等平台原文，只核对官方文档页与可打开的公开页面；未核实内容不写成没有。公开安全：本篇不含客户邮箱、价格、银行信息、原始聊天截图、账号凭据或未公开订单细节；文中价格档位只写“Premium 才有”“Basic 档起”，不写具体金额。

## 实施记录（持续研究第一百五十七批，2026-12-08）
- 目标层被收录 → 被展示；输入材料为四家官方文档页全文读回（2026-12-08）与本站状态对照（Yoast 免费还是付费、是否已有提交者在发布均未核实）；执行渠道为官方文档页读回与本站状态对照；验收证据为四家免费付费分界、触发范围、拦截口径、提交记录、密钥管理分开登记，只留一个提交者与本站三档二选一判定，问题卡与知识点清单同步；仍未核实：本站插件现状、Yoast 付费档位、四家现行版本号；公开同步未推送（多并行线程在途、编号碰撞待父级协调，本地同步记录最后仍为 481658dc；本轮重核远程头仍为 7bd89e1f，与 2026-12-07 07:25 核查一致）。IndexNow 线程到此收口：下一轮起转向关键词页加固与内链（2026-12-07 周复盘定下的替代方法），不再开新的 IndexNow 或元数据细化批次，除非本站实测推翻本批判定。
- 应用对账（2026-12-10）：此前无应用对账行、无统一承接清单；本站现状未盘点或未实测，属未应用候选，只在对应触发情形出现时盘点判定；本轮已落入站长后台、搜索结果呈现与内链加固核对单第 3 节（内部文件 search-console-serp-link-checklist-20261210.md，触发时逐项填写，不改站、不提交收录、不开号、不花钱）。首个真实触发情形填写并回写实测记录后才记已实测，未填完不宣称已验收；收录、展示、点击只认站长后台与本站数据，播放、收藏、订阅不算询盘。
