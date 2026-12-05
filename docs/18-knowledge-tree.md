# 知识树总入口

本库不是散文件集合。所有内容挂在同一棵树上：树根是目标，四层结果是主干，业务分支是枝干，文档和问题卡是叶子。新内容入库时必须先挂到分支，再补问题点、解决方法、证据和验收；没有挂到树上的文档不算完成入库。

## 树根与主干
客户主动发现网站
- 四层结果总览：`docs/00-overview.md`
- 被收录：页面能被抓取和收录。
- 被展示：非品牌查询能看到页面。
- 被点击：展示能变成访问。
- 被询盘进入报价：访问能补齐报价信息。

## 分支一：建站装修承接
作用：让页面能被找到、能被看懂、能承接询盘。
- 建站基础、安全与速度：`docs/10-site-foundation-security-speed.md`
- 平台与模板选择：`docs/26-platform-template-selection.md`
- 新站九十天运营门槛：`docs/42-ninety-day-launch-gates.md`
- 装修实操：`docs/06-b2b-site-renovation-playbook.md`
- 八个方面中的架构与产品内容：`docs/14-eight-aspect-b2b-site-build-operations.md`
- 图片被发现与落地承接：`docs/16-image-discovery-landing.md`
- 页面可读、可用与真实性检查：`docs/50-page-readability-usability-integrity.md`（主枝在分支三，本枝承接移动端可用与入口承接）
- 相关问题卡：慢速移动页、询价流程损坏、产品图片未被发现、页面读不到看不成或不真实。

## 分支二：收录展示
作用：解决页面进不了索引、已收录无展示、有展示无点击。
- 搜索运营：`docs/07-seo-operations-sop.md`
- 没有询盘四维诊断中的收录与排名：`docs/13-no-inquiry-four-dimension-diagnosis.md`
- 标题、描述与点击低：`docs/15-title-description-ctr-diagnosis.md`
- 结构化数据资格与可见内容一致性：`docs/19-structured-data-eligibility.md`
- 规范网址一致性：`docs/21-canonical-consistency.md`
- 站点地图真实性：`docs/22-sitemap-canonical-lastmod.md`
- 页面索引报告状态分流：`docs/23-page-indexing-report-triage.md`
- 渲染与资源加载失败对收录判断的影响：`docs/32-rendering-resource-load-failure.md`
- 抓取规则文件写作与资源放行边界：`docs/36-robots-txt-writing-resource-allow.md`
- 图片被发现与图片落地页承接：`docs/16-image-discovery-landing.md`（主枝在分支一，本枝承接图片抓取、理解与展示）
- 快速收录的真实顺序：`docs/31-fast-indexing-reality-check.md`
- 禁止收录标记的生效条件与复查顺序：`docs/37-noindex-effectiveness-review.md`
- 重定向状态码与跳转链对收录的影响：`docs/41-redirect-status-chains.md`
- 页面删除与不存在页处置：`docs/48-page-deletion-404-soft404.md`
- 服务器错误与限流状态码对收录的影响：`docs/51-server-error-rate-limit-indexing.md`
- 访问拒绝与连接失败的收录处置：`docs/53-access-denied-connection-failure.md`
- 加密连接证书错误对抓取的影响：`docs/54-https-certificate-crawl-errors.md`
- 混合内容与不安全依赖对加密版本规范选择和页面承接的影响：`docs/55-mixed-content-insecure-dependencies.md`
- 站内链接指向代表网址与孤立重要页发现：`docs/56-internal-links-canonical-orphan-discovery.md`
- 分页与增量加载的链接发现：`docs/57-pagination-incremental-loading-discovery.md`
- 站内搜索结果页与参数页的收录处置：`docs/58-internal-search-parameter-pages.md`
- 标签页与自动归档页的收录处置：`docs/59-tag-archive-pages-indexing.md`
- 新站卡顿的四步诊断与九十天复盘校准：`docs/60-new-site-stall-four-step-diagnosis.md`
- 附件页与功能页的收录处置：`docs/61-attachment-functional-pages-indexing.md`
- 非网页文件的收录处置：`docs/74-non-html-files-indexing.md`
- 视频文件与视频落地页的收录处置：`docs/75-video-files-watch-pages-indexing.md`
- 多域名与子域名的收录处置：`docs/76-multi-domain-subdomain-indexing.md`
- 网址形态变体的重复处置：`docs/77-url-form-variants-indexing.md`
- 百分号编码、点段与重复斜杠的归一边界：`docs/78-percent-encoding-dot-segment-slash-normalization.md`
- 默认端口、末尾问号与片段的等价边界：`docs/79-default-port-empty-query-fragment-equivalence.md`
- 主机名尾点、国际化域名编码与地址字面量写法的等价边界：`docs/80-hostname-trailing-dot-idn-ip-literal-equivalence.md`
- 主机名标签合法性边界（下划线、空标签与长度超限）：`docs/81-hostname-label-validity-boundaries.md`
- 网址凭据部分与主机分隔符变体的收录处置：`docs/82-url-userinfo-authority-delimiters.md`
- 相对网址与基址解析的收录处置：`docs/83-relative-url-base-resolution.md`
- 链接地址中的空格、控制字符与非网址字符处置：`docs/84-url-space-control-invalid-characters.md`
- 链接地址中的引号与实体转义处置：`docs/85-url-quotes-entity-escaping.md`
- 重复属性与缺失属性值的处置：`docs/86-duplicate-attributes-missing-values.md`
- 多个同名信号元素的处置：`docs/87-multiple-signal-elements.md`
- 工厂独立站内链的分类、锚文字与维护校准：`docs/65-factory-internal-link-maintenance.md`
- 新站收录三步的校准：`docs/68-new-site-indexing-three-steps-calibration.md`
- 独立站整改五点：`docs/71-site-rectification-five-points.md`
- 相关问题卡：已发现未收录、已收录无展示、有展示无点击、薄页和重复页、结构化数据已加但没有展示资格、规范网址被选成别的页面、站点地图不可信、页面索引报告状态被误判为全是故障、浏览器正常但渲染后内容缺失、抓取规则误屏蔽重要页或渲染资源、产品图片未被发现、快速收录误区、禁止收录标记未生效或误伤重要页、重定向选错状态码或跳转链过长、页面已删除却成软错误页或重要页被误判删除、服务器错误持续未修或临时不可用信号用错、访问被拒绝或连接失败导致页面进不了索引、证书无效导致加密页无法被抓取或被选为规范网址、加密页加载未加密资源导致代表网址被选成未加密版本或页面功能缺失、重要页没有站内链接或链接指向非代表网址导致走不到、分页链断裂或加载更多按钮导致深层条目走不到、站内搜索结果页与参数页被收录或治理误伤维护页、标签页与自动归档页被收录或维护分类页被误关、新站卡顿只补内容不查发现与选词、附件页与功能页被收录或治理误伤图片与询价页、非网页文件被收录或治理误伤落地页与图片、视频在页面上能播但没有视频收录资格、多个域名或子域名都能打开同一套页面导致收录分散、同一页面有大小写、尾斜杠或默认首页写法导致收录分散、编码点段或重复斜杠写法导致重复误合并或处理层不一致、显式默认端口末尾问号或片段写法导致信号不一致或误治理、主机名尾点编码域名或数字地址写法导致信号分散或误判等价、主机名标签不合法导致解析证书或收录处置误判、网址带凭据或分隔符写法混淆导致主机误判与信号污染、相对网址解析到错误地址或基址标记让整页链接漂移、链接地址带空格控制字符或非网址字符导致解析不一致或失败、链接地址引号定界或实体转义错误导致地址被截断或参数被改写、重复属性后写的值被丢弃或空地址被当占位导致链接与信号落点错误、多条规范标记多条禁止收录标记或多条多语言互指并存导致信号被忽略或取更限制者、内链过多但重点和指向不清楚、新站三步收录被当成保证。

## 分支三：内容运营
作用：用真实素材形成可信内容，不用批量空壳内容。
- 知识点清单：`docs/01-knowledge-points.md`
- 资料分析与方法比较：`docs/04-github-b2b-site-research.md`
- 实现记录：`docs/05-implementation-playbook.md`
- 多语言与人工智能搜索资格：`docs/11-localization-ai-search-eligibility.md`
- 搜索优化、人工智能搜索与地域定位：`docs/33-seo-ai-search-geographic-targeting.md`
- 排名因素清单与专注原则：`docs/39-ranking-factors-focus.md`
- 人工智能辅助搜索优化三步流程：`docs/40-ai-assisted-seo-workflow.md`
- 自然流量获客的执行顺序：`docs/46-organic-traffic-execution-order.md`
- 薄内容的需求覆盖检查：`docs/49-thin-content-demand-coverage.md`
- 新站卡顿中的选词与差异化证据：`docs/60-new-site-stall-four-step-diagnosis.md`（主枝在分支二，本枝承接长尾问题、标题表达与独有证据）
- 人工智能曝光的企业画像、解决能力与问答证据：`docs/62-ai-exposure-entity-solution-evidence.md`
- 获取大客户五步法中的原创素材与痛点拆解：`docs/64-big-client-five-step-calibration.md`（主枝在分支四，本枝承接素材包与原创边界）
- 人工智能自动追问的内容选题校准：`docs/72-ai-followup-questions-content.md`
- 页面可读、可用与真实性检查：`docs/50-page-readability-usability-integrity.md`
- 一键翻译插件风险：`docs/34-translation-plugin-risk.md`
- 多语种安全运营：`docs/25-multilingual-safe-operations.md`
- 八个方面中的产品内容与本地化：`docs/14-eight-aspect-b2b-site-build-operations.md`
- 相关问题卡：批量内容低信任、语言版本错误、多语种批量上线风险、地域定位与人工智能搜索混淆、一键翻译被当成多语种搜索方案、排名因素清单误用、人工智能照抄竞品、有自然流量但没有合格询盘、页面很长但仍是薄内容、页面读不到看不成或不真实。

## 分支四：获客渠道
作用：把买家需求带到对应页面，不用无承接的流量。
- 获客转化：`docs/08-acquisition-and-conversion-sop.md`
- 持续研究地图：`docs/09-continuous-research-map.md`
- 八个方面中的竞品、关键词与策略：`docs/14-eight-aspect-b2b-site-build-operations.md`
- 关键词调研与页面规划：`docs/28-keyword-research-page-map.md`
- 获客系统：素材库与标准流程：`docs/29-acquisition-system-assets-sop.md`
- 外链策略与避坑：`docs/20-backlink-strategy-pitfalls.md`
- 借力平台分发与原创归属：`docs/30-borrowed-authority-distribution.md`
- 用搜索足迹发现同行站点：`docs/43-competitor-footprint-discovery.md`
- 贸易情报、联系人工具与官方海关站点用法：`docs/44-trade-intelligence-customs-sources.md`
- 短视频询盘筛选系统：`docs/45-short-video-inquiry-system.md`
- 竞品工具交叉验证：`docs/47-competitor-tool-triangulation.md`（分支六承接估算复核）
- 获取大客户五步法的校准：`docs/64-big-client-five-step-calibration.md`
- 人工智能曝光的海外入口承接：`docs/62-ai-exposure-entity-solution-evidence.md`（主枝在分支三，本枝承接曝光入口与落地页对位）
- 同行差距复盘：品牌一致、问答、产品展示与案例证据：`docs/66-peer-gap-brand-faq-product-case.md`
- 外链资源筛选、锚文字分配与月度计划校准：`docs/67-backlink-screening-anchor-plan.md`
- 关键词调研的详细拆解：`docs/73-keyword-research-detailed-decomposition.md`
- 相关问题卡：社媒无线索、未准备好就投放、外链看起来很多但没有有效曝光、多账号批量复制获客、外部转载压过官网原文、平台足迹样本偏差、海关数据被误当买家名单、短视频有播放无询盘、竞品工具估算被误当真实流量。

## 分支五：询盘成交
作用：把点击变成可报价询盘，再推进到订单。
- 询盘成交：`docs/12-inquiry-to-order-sop.md`
- 没有询盘四维诊断中的页面设计：`docs/13-no-inquiry-four-dimension-diagnosis.md`
- 真实采购客户筛选页：`docs/38-buyer-qualification-pages.md`
- 测量可信度与关键事件：`docs/17-measurement-integrity-key-events.md`
- 有流量没询盘的七点承接排查：`docs/63-traffic-no-inquiries-seven-checks.md`
- 外贸工厂精准询盘系统：`docs/69-factory-precise-inquiries-system.md`
- 独立站信任证据四点：`docs/70-trust-evidence-four-points.md`
- 相关问题卡：有点击无询盘、询盘停滞、关键事件数据不可信、没有询盘四维诊断、询盘不合格、有流量没询盘但承接链路未验通、工厂询盘多但不精准、信任证据被过度宣称。

## 分支六：数据复盘
作用：判断哪一层成立、哪一层未成立，并决定停掉什么、换成什么。
- 四维诊断：`docs/13-no-inquiry-four-dimension-diagnosis.md`
- 标题与点击诊断：`docs/15-title-description-ctr-diagnosis.md`
- 测量可信度：`docs/17-measurement-integrity-key-events.md`
- 站长后台运营：`docs/24-search-console-operating-routine.md`
- 抓取统计与主机状态：`docs/35-crawl-stats-host-status.md`
- 日志与抓取统计对账：`docs/27-log-crawl-reconciliation.md`
- 渲染与资源加载失败复查：`docs/32-rendering-resource-load-failure.md`（主枝在分支二，本枝只承接渲染后内容复测与分组判定）
- 抓取规则文件写作与资源放行复查：`docs/36-robots-txt-writing-resource-allow.md`（主枝在分支二，本枝只承接逐网址验证与分组判定）
- 禁止收录标记复查：`docs/37-noindex-effectiveness-review.md`（主枝在分支二，本枝只承接复查与分组判定）
- 重定向与跳转链复查：`docs/41-redirect-status-chains.md`（主枝在分支二，本枝只承接逐跳复查与分组判定）
- 页面删除与不存在页复查：`docs/48-page-deletion-404-soft404.md`（主枝在分支二，本枝只承接状态码复测与分组判定）
- 服务器错误与限流复查：`docs/51-server-error-rate-limit-indexing.md`（主枝在分支二，本枝只承接恢复判定与索引状态确认）
- 访问拒绝与连接失败复查：`docs/53-access-denied-connection-failure.md`（主枝在分支二，本枝只承接失败类型判定与索引状态确认）
- 加密连接证书错误复查：`docs/54-https-certificate-crawl-errors.md`（主枝在分支二，本枝只承接主机名实测、重新抓取与代表网址确认）
- 混合内容与不安全依赖复查：`docs/55-mixed-content-insecure-dependencies.md`（主枝在分支二，本枝只承接控制台与渲染后请求复测、功能实测与代表网址确认）
- 站内链接与孤立重要页复查：`docs/56-internal-links-canonical-orphan-discovery.md`（主枝在分支二，本枝只承接链接图复抓、清单交叉与索引状态确认）
- 分页与增量加载复查：`docs/57-pagination-incremental-loading-discovery.md`（主枝在分支二，本枝只承接逐页跟链、条目集合交叉与索引状态确认）
- 站内搜索与参数页复查：`docs/58-internal-search-parameter-pages.md`（主枝在分支二，本枝只承接参数请求构成、已收录参数页移出与维护页误伤确认）
- 标签与自动归档页复查：`docs/59-tag-archive-pages-indexing.md`（主枝在分支二，本枝只承接归档分组判定、合并归位与维护枢纽误关确认）
- 新站卡顿九十天复盘：`docs/60-new-site-stall-four-step-diagnosis.md`（主枝在分支二，本枝只承接三十天、六十天、九十天四层判定与换法）
- 附件页与功能页复查：`docs/61-attachment-functional-pages-indexing.md`（主枝在分支二，本枝只承接附件页跳转实测、功能页标记排除与询价页误伤确认）
- 非网页文件复查：`docs/74-non-html-files-indexing.md`（主枝在分支二，本枝只承接文件实际响应核对、重新抓取后分组判定与图片类数据分开确认）
- 视频文件与视频落地页复查：`docs/75-video-files-watch-pages-indexing.md`（主枝在分支二，本枝只承接落地页收录判定、视频收录报告分流与缩略图文件复测）
- 多域名与子域名复查：`docs/76-multi-domain-subdomain-indexing.md`（主枝在分支二，本枝只承接主机名关系判定、重定向落点复测与后台覆盖核对）
- 网址形态变体复查：`docs/77-url-form-variants-indexing.md`（主枝在分支二，本枝只承接形态测试表复测、误伤抽查与代表网址确认）
- 百分号编码、点段与重复斜杠复查：`docs/78-percent-encoding-dot-segment-slash-normalization.md`（主枝在分支二，本枝只承接原始请求复测、处理层归因与代表网址确认）
- 默认端口、末尾问号与片段复查：`docs/79-default-port-empty-query-fragment-equivalence.md`（主枝在分支二，本枝只承接端口与问号原始请求复测、片段信号清零确认与代表网址确认）
- 主机名尾点、编码域名与数字地址复查：`docs/80-hostname-trailing-dot-idn-ip-literal-equivalence.md`（主枝在分支二，本枝只承接解析对照、逐写法原始请求复测与代表网址确认）
- 主机名标签合法性复查：`docs/81-hostname-label-validity-boundaries.md`（主枝在分支二，本枝只承接严格标签检查、解析与证书覆盖复测、服务记录误伤确认）
- 网址凭据与分隔符复查：`docs/82-url-userinfo-authority-delimiters.md`（主枝在分支二，本枝只承接切分对照、无凭据请求复测与泄露收口确认）
- 相对网址与基址解析复查：`docs/83-relative-url-base-resolution.md`（主枝在分支二，本枝只承接解析对照、落点实测与代表网址确认）
- 空格、控制字符与非网址字符复查：`docs/84-url-space-control-invalid-characters.md`（主枝在分支二，本枝只承接原始写法扫描、双口径解析对照与信号回读确认）
- 引号与实体转义复查：`docs/85-url-quotes-entity-escaping.md`（主枝在分支二，本枝只承接定界形态扫描、解码后属性值对照与请求参数确认）
- 重复属性与缺失值复查：`docs/86-duplicate-attributes-missing-values.md`（主枝在分支二，本枝只承接源码分词扫描、存在性三分类对照与信号回读确认）
- 多个同名信号元素复查：`docs/87-multiple-signal-elements.md`（主枝在分支二，本枝只承接信号计数、合并规则集对照与互指映射确认）
- 页面索引报告状态分流复查：`docs/23-page-indexing-report-triage.md`（主枝在分支二，本枝只承接分组判定与数据未更新判断）
- 竞品工具估算复核：`docs/47-competitor-tool-triangulation.md`（主枝在分支四，本枝只承接估算交叉验证与停用判定）
- 知识图谱：`graph/knowledge-graph.md`
- 相关问题卡：数据不变、关键事件数据不可信、页面索引报告状态被误判为全是故障。

## 分支七：入库升级
作用：让新知识进入同一棵树，并能被替换、停用和升级。
- 怎么使用：`docs/02-how-to-use.md`
- 归类地图：`docs/03-classification-map.md`
- 实现记录：`docs/05-implementation-playbook.md`（主枝在分支三，本枝承接没有实现记录不算已采用的入库门槛）
- 持续研究地图：`docs/09-continuous-research-map.md`（主枝在分支四，本枝承接持续搜索、核实、归类和升级顺序）
- 入库规则：`update/INTAKE_PROTOCOL.md`
- 更新规则：`update/UPDATE_PROTOCOL.md`
- 来源登记：`sources/source-registry.md`
- 知识库应用闭环：`docs/52-knowledge-application-loop.md`

## 入库规则
每条新知识必须写清：挂在哪条分支、影响哪一层、对应哪个问题点、解决方法是什么、证据在哪里、验收怎么看、什么情况下停用。只新增一个孤立文档，不更新本树和图谱，不算完成。运营任务应用知识后，还要把成立、未成立或数据未更新的判定回写本树；证据推翻旧方法时停用旧方法。
