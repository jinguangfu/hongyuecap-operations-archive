# 知识树总入口

本库不是散文件集合。所有内容挂在同一棵树上：树根是目标，四层结果是主干，业务分支是枝干，文档和问题卡是叶子。新内容入库时必须先挂到分支，再补问题点、解决方法、证据和验收；没有挂到树上的文档不算完成入库。

## 全树复核清单（2026-12-07）
本次把全部知识点重新过了一遍：文档 142 篇、问题卡 138 张（2026-12-07 晚实测，见本批注），图谱节点 289 个（目标 1、层级 4、知识 146、问题 138），关系 787 条。图谱校验通过；图谱节点编号和标题无重复；从树根出发无向可达全部 289 个节点，无孤立节点。
注：此前写的“可达 204 个节点”与图谱实测不符，历次重算已修正，以本次为准。另注（2026-12-07 全量挂载批次核对）：107 至 130 号文档与 200 号文档、交接入站文档（000 号）与全部问题卡均已挂入本树与图谱；磁盘实测编号无重复（每号一份，000 号交接入站与 00 号总览不冲突）；内容级重叠已定夺合并：128 号并入 111 号、129 号并入 109 与 111 号、124 号并入 121 号、问题卡 layer-stalled-two-weeks 并入 four-layer-stalled-two-weeks，四份文件已改为索引叶，不再独立维护；110 与 127、112 与 130 各补分工说明。另注：两张旧问题卡（keyword-map-cannibalization、social-description-confused-with-meta-description）与图谱中同标题节点（problem-keyword-cannibalization、problem-social-description-confused）同题，图谱以既有节点为准，不另建重复节点；唯一无图谱节点的问题卡是已并入的索引叶 layer-stalled-two-weeks。另注：38 篇旧文档（00 至 73 号为主）尚未建图谱节点（建图前的遗留缺口，内容已在树索引中点名），待后续批次按图谱规矩补节点与关系。另注（2026-12-07 trade-ai-skills 批次）：新增 131 至 133 号文档与 4 张问题卡（131 事实卡证据分级与老页改写快赢法、132 生成式搜索答案周抽查、133 每周冲刺产量上限与升降档），图谱新增 7 个节点与 10 条关系；docs/120 补选题六列门三列（前 10 名页型、业务价值 0–3、真实搜索量）。
主枝归属按一条规则判定：每篇文档只算一个主枝；其他分支再次出现时，只算复查或承接引用，不算重复归属。分支六多次引用分支二文档，是因为它承接复测、分组判定和停用决定，不表示那些文档改归分支六。
主枝分布：树根与主干 1 篇；分支一：建站装修承接 9 篇；分支二：收录展示 68 篇；分支三：内容运营 21 篇；分支四：获客渠道 24 篇；分支五：询盘成交 18 篇；分支六：数据复盘 6 篇；分支七：入库升级 5 篇。主枝合计 152 篇，磁盘文档共 152 篇，全部挂入本树。另注（2026-12-07 外部项目 maozhishi-skills 方法挂载批次）：新增 205 至 214 号文档与 10 张问题卡（205 三圈层找客扩池法、206 精发跟进节奏与转介时间窗、207 发信熔断与首发验收、208 发信前置校验补项、209 免费 B2B 平台背书清单与假询盘验真、210 文章质量四维与两轮自审、211 数据成熟度与暴跌报警、212 关键词三类分流、213 新页第 7 天验收与流量双轨、214 询盘口径与去重），图谱新增 20 个节点与 30 条关系；磁盘文档 152 篇、问题卡 148 张全部挂入本树，图谱 309 节点、817 关系，校验通过；唯一无图谱节点的问题卡仍为已并入的索引叶 layer-stalled-two-weeks。另注（2026-12-07 maofuxingmain 批次）：新增 134 至 135 号文档与 2 张问题卡（134 转化页承诺写法：固定交付与预期成果分栏、135 询价页买卖双方分工对照），图谱新增 4 个节点与 6 条关系；磁盘问题卡 138 张，其中问题卡 yoast-filter-override-not-located（与 202 号同批）亦尚未挂入，待开放图谱线程收尾时一并挂载并重算计数。另注（2026-12-07 持续研究第七十批）：新增 203 号文档（官方调试器与响应头核实），图谱新增 1 个节点与 5 条关系；问题卡 yoast-filter-override-not-located 补升级记录（官方调试器与响应头两项已核实），其图谱节点仍待开放图谱线程收尾时一并挂载；202 号与该问题卡仍未挂入本树。另注（2026-12-07 持续研究第七十二批，开放图谱线程收尾）：202 号、204 号、问题卡 yoast-filter-override-not-located 与 dual-source-override-root-cause 全部挂入本树、知识点清单与图谱；磁盘文档 142 篇、问题卡 138 张全部挂入本树，图谱 289 节点、787 关系，校验通过；唯一无图谱节点的问题卡仍为已并入的索引叶 layer-stalled-two-weeks。
- 树根与主干：00 总览：四层结果。
- 分支一：建站装修承接：06 B2B 独立站装修实操手册；10 建站基础、安全与速度；14 高效搭建和运营 B2B 外贸独立站的八个方面；16 图片被发现与图片落地页承接；26 建站平台与模板选择；42 新站九十天运营门槛；117 询价表单修复与关键事件验收；122 独立复查验收铁律；123 站点修复验收清单与源头修复原则。
- 分支二：收录展示：07 搜索运营实操流程；13 外贸独立站没有询盘的四维诊断；15 标题、描述与排名高但点击低；19 结构化数据资格与可见内容一致性；21 重复页与规范网址选择的一致性；22 站点地图只放规范网址与更新时间真实性；23 站长后台页面索引报告状态分流与处理顺序；31 快速收录的真实顺序；32 渲染与资源加载失败对收录判断的影响；36 抓取规则文件写作与资源放行边界；37 禁止收录标记的生效条件与复查顺序；41 重定向状态码与跳转链对收录的影响；48 页面删除与不存在页处置；51 服务器错误与限流状态码对收录的影响；53 访问拒绝与连接失败的收录处置；54 加密连接证书错误对抓取的影响；55 混合内容与不安全依赖对加密版本规范选择和页面承接的影响；56 站内链接指向代表网址与孤立重要页发现；57 分页与增量加载的链接发现；58 站内搜索结果页与参数页的收录处置；59 标签页与自动归档页的收录处置；60 新站卡顿的四步诊断与九十天复盘校准；61 附件页与功能页的收录处置；65 工厂独立站内链的分类、锚文字与维护校准；68 新站收录三步的校准：页脚信息、站点地图与请求收录；71 独立站整改五点：顶部、死链、内容、移动端与导航校准；74 非网页文件的收录处置；75 视频文件与视频落地页的收录处置；76 多域名与子域名的收录处置；77 网址形态变体的重复处置；78 百分号编码、点段与重复斜杠的归一边界；79 默认端口、末尾问号与片段的等价边界；80 主机名尾点、国际化域名编码与地址字面量写法的等价边界；81 主机名标签合法性边界（下划线、空标签与长度超限）；82 网址凭据部分与主机分隔符变体的收录处置；83 相对网址与基址解析的收录处置；84 链接地址中的空格、控制字符与非网址字符处置；85 链接地址中的引号与实体转义处置；86 重复属性与缺失属性值的处置；87 多个同名信号元素的处置；88 标题元素重复与缺失的处置；89 描述元素重复与缺失的处置；90 社交描述元素与标准描述元素的分工；91 开放图谱网址与规范网址的分工；92 开放图谱图片与页面首选图的承接；93 社交卡片图片与开放图谱图片的分工；94 开放图谱类型与页面对象类型的分工；95 开放图谱站点名与语言区域字段的分工；96 开放图谱标题与页面标题元素的分工；97 社交卡片标题与开放图谱标题的分工；98 社交卡片描述与开放图谱描述的分工；99 开放图谱必填四项与可选推荐项的整体完整性；100 开放图谱视频与音频专属属性的适用边界；101 开放图谱音乐专属属性的适用边界；102 开放图谱文章专属属性的适用边界；103 开放图谱书籍专属属性的适用边界；104 开放图谱个人资料专属属性的适用边界；105 Meta 对象类型参考页补核：完整类型列表与本站类型取值的对照；106 本站重要页开放图谱输出基线实测；200 本站 8 页开放图谱修复后复测：插件接口值与实际送达值不一致；201 本站 8 页开放图谱双来源冲突根因与送达值重测；202 定位覆盖 Yoast 值的代码：主题／WPCode 中 wpseo_* 过滤器与自定义输出的排查方法；203 官方调试器与响应头核实：分享回读的官方入口、登录要求与无登录可走的回读路线；204 本站 8 页开放图谱响应头实测：状态、内容类型与缓存层对照；113 生成式搜索四自测基线；132 生成式搜索答案周抽查；114 单变现页三十天集中冲刺；213 新页第 7 天验收与流量双轨。
- 分支三：内容运营：01 知识点清单；04 GitHub B2B 独立站资料分析；05 拆分后如何实现；11 多语言与人工智能搜索资格；25 多语种网站安全运营；33 搜索优化、人工智能搜索与地域定位；34 一键翻译插件的风险与验收；39 排名因素清单的正确用法与专注原则；40 人工智能辅助搜索优化三步流程；46 自然流量获客的执行顺序；49 薄内容的需求覆盖检查；50 页面可读、可用与真实性检查；62 人工智能曝光的企业画像、解决能力与问答证据；72 人工智能自动追问的内容选题校准；118 案例证据标准：脱敏聊天证明；119 内容六步法：素材包先行；120 关键词页面规划表；131 事实卡证据分级与老页改写快赢法；134 转化页承诺写法：固定交付与预期成果分栏；210 文章质量四维、两轮自审与选题台账；212 关键词三类分流。
- 分支四：获客渠道：08 获客与转化实操流程；09 持续研究地图；20 外链策略与避坑；28 关键词调研与页面规划；29 获客系统：素材库与标准流程；30 借力平台分发与原创归属；43 用搜索足迹发现同行站点；44 贸易情报、联系人工具与官方海关站点用法；45 短视频询盘筛选系统；47 竞品工具交叉验证；64 获取大客户五步法的校准：选词、原创、外链与持续运营；66 同行差距复盘：品牌一致、问答、产品展示与案例证据；67 外链资源筛选、锚文字分配与月度计划校准；73 关键词调研的详细拆解：挖词、检测、分组与落页面；110 发信前置校验、三级拒绝名单与客户白名单；115 开发信体检；125 开发信三触点筛选；127 发信前体检；130 找客户系统：社媒挖矿、贸易记录、线索表；205 三圈层找客扩池法；206 精发跟进节奏、转介与发送时间窗；207 发信熔断、退信处置与首发验收；208 发信前置校验补项：单家上限、跨线闸、退订与回复停发；209 免费 B2B 平台背书清单增补与假询盘验真。
- 分支五：询盘成交：12 询盘到成交推进流程；17 询盘测量可信度与关键事件验收；38 真实采购客户筛选页；63 有流量没询盘的七点承接排查；69 外贸工厂精准询盘系统：实力、目录、曝光、内容与转化校准；70 独立站信任证据四点：资质、实拍、口碑与沟通细节校准；107 样品台账与成本核算；108 接单前付款风控检查；109 报价版本化、十要素核对与守价打法；111 询盘评分、十分钟分级与两小时过渡回复；112 客户背景调查与报价前五问核对；116 信用证审核；124 四层成立与换法标准（索引叶，方法见 121）；126 沉默客户激活与跟进节奏；128 询盘评分与渠道响应时限（索引叶，方法见 111）；129 商机停滞与报价版本化纪律（索引叶，方法见 109 与 111）；135 询价页买卖双方分工对照；214 询盘口径与去重。
- 分支六：数据复盘：24 站长后台运营 routine；27 服务器日志与抓取统计对账和爬虫识别；35 抓取统计与主机状态判读；121 四层成果标准与周复盘判定口径；133 每周冲刺产量上限与升降档；211 数据成熟度与暴跌报警。
- 分支七：入库升级：02 怎么使用这个知识库；03 归类地图；18 知识树总入口；52 知识库应用闭环；000 交接入站：新 AI 从这里开始。
复核结论：分支二最厚，网址、主机名、信号元素等细处置已经成串；分支一、分支五、分支七主枝文档偏少，分支六主枝文档少但复查引用多。后续补强先补询盘成交、建站承接、入库应用记录和数据复盘判定，不再优先新增同类网址细枝，除非出现新的证据缺口。
问题卡复核：问题卡是问题叶子，分支正文已按相关问题列出；为便于逐张找回，本页末尾补齐问题卡索引，逐张写明文件名。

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
- 询价表单修复与关键事件验收：`docs/117-rfq-form-repair-key-event-acceptance.md`
- 独立复查验收铁律：`docs/122-independent-recheck-acceptance-iron-rule.md`
- 站点修复验收清单与源头修复原则：`docs/123-site-repair-acceptance-checklist-source-fix-principle.md`
- 相关问题卡：慢速移动页、询价流程损坏、产品图片未被发现、页面读不到看不成或不真实、缓存插件安全更新受阻、图片压缩被工具密钥失效挡住、移动端视觉验收未完成却记通过、以执行方自称记完成未做独立复查。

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
- 标题元素重复与缺失的处置：`docs/88-title-element-duplicate-missing.md`
- 描述元素重复与缺失的处置：`docs/89-meta-description-duplicate-missing.md`
- 社交描述元素与标准描述元素的分工：`docs/90-social-description-vs-meta-description.md`
- 开放图谱网址与规范网址的分工：`docs/91-open-graph-url-vs-canonical.md`
- 开放图谱图片与页面首选图的承接：`docs/92-open-graph-image-preferred-image.md`
- 社交卡片图片与开放图谱图片的分工：`docs/93-social-card-image-open-graph-image.md`
- 开放图谱类型与页面对象类型的分工：`docs/94-open-graph-type-page-object-type.md`
- 开放图谱站点名与语言区域字段的分工：`docs/95-open-graph-site-name-locale.md`
- 开放图谱标题与页面标题元素的分工：`docs/96-open-graph-title-vs-title-element.md`
- 社交卡片标题与开放图谱标题的分工：`docs/97-social-card-title-open-graph-title.md`
- 社交卡片描述与开放图谱描述的分工：`docs/98-social-card-description-open-graph-description.md`
- 开放图谱必填四项与可选推荐项的整体完整性：`docs/99-open-graph-required-four-optional-completeness.md`
- 开放图谱视频与音频专属属性的适用边界：`docs/100-open-graph-video-audio-object-properties.md`
- 开放图谱音乐专属属性的适用边界：`docs/101-open-graph-music-object-properties.md`
- 开放图谱文章专属属性的适用边界：`docs/102-open-graph-article-object-properties.md`
- 开放图谱书籍专属属性的适用边界：`docs/103-open-graph-book-object-properties.md`
- 开放图谱个人资料专属属性的适用边界：`docs/104-open-graph-profile-object-properties.md`
- Meta 对象类型参考页补核：`docs/105-meta-object-types-reference-check.md`
- 工厂独立站内链的分类、锚文字与维护校准：`docs/65-factory-internal-link-maintenance.md`
- 新站收录三步的校准：`docs/68-new-site-indexing-three-steps-calibration.md`
- 独立站整改五点：`docs/71-site-rectification-five-points.md`
- 生成式搜索四自测基线：`docs/113-geo-ai-self-test-baseline.md`
- 生成式搜索答案周抽查：`docs/132-geo-answer-weekly-check.md`
- 单变现页三十天集中冲刺：`docs/114-money-page-sprint.md`
- 相关问题卡：已发现未收录、已收录无展示、有展示无点击、薄页和重复页、结构化数据已加但没有展示资格、规范网址被选成别的页面、站点地图不可信、页面索引报告状态被误判为全是故障、浏览器正常但渲染后内容缺失、抓取规则误屏蔽重要页或渲染资源、产品图片未被发现、快速收录误区、禁止收录标记未生效或误伤重要页、重定向选错状态码或跳转链过长、页面已删除却成软错误页或重要页被误判删除、服务器错误持续未修或临时不可用信号用错、访问被拒绝或连接失败导致页面进不了索引、证书无效导致加密页无法被抓取或被选为规范网址、加密页加载未加密资源导致代表网址被选成未加密版本或页面功能缺失、重要页没有站内链接或链接指向非代表网址导致走不到、分页链断裂或加载更多按钮导致深层条目走不到、站内搜索结果页与参数页被收录或治理误伤维护页、标签页与自动归档页被收录或维护分类页被误关、新站卡顿只补内容不查发现与选词、附件页与功能页被收录或治理误伤图片与询价页、非网页文件被收录或治理误伤落地页与图片、视频在页面上能播但没有视频收录资格、多个域名或子域名都能打开同一套页面导致收录分散、同一页面有大小写、尾斜杠或默认首页写法导致收录分散、编码点段或重复斜杠写法导致重复误合并或处理层不一致、显式默认端口末尾问号或片段写法导致信号不一致或误治理、主机名尾点编码域名或数字地址写法导致信号分散或误判等价、主机名标签不合法导致解析证书或收录处置误判、网址带凭据或分隔符写法混淆导致主机误判与信号污染、相对网址解析到错误地址或基址标记让整页链接漂移、链接地址带空格控制字符或非网址字符导致解析不一致或失败、链接地址引号定界或实体转义错误导致地址被截断或参数被改写、重复属性后写的值被丢弃或空地址被当占位导致链接与信号落点错误、多条规范标记多条禁止收录标记或多条多语言互指并存导致信号被忽略或取更限制者、同一页标题元素重复缺失或为空导致搜索标题失控、同一页描述元素重复缺失或为空导致搜索摘要失控、只写社交描述或只靠回退导致搜索摘要与分享卡片一头失控、开放图谱网址与规范网址不一致导致分享对象与搜索代表各走各的、开放图谱图片与页面首选图不一致导致分享卡片与搜索预览一头失控、社交卡片图片与开放图谱图片各指一张图或版式缺失导致分享卡片失控、开放图谱类型选错或与页面对象类型混用导致分享对象分类失控、开放图谱站点名写成标题或语言区域与互指混用导致分享身份与语言失控、开放图谱标题与标题元素混用导致搜索标题与分享卡片一头失控、社交卡片标题与开放图谱标题各写一套或靠顺序取舍导致分享卡片失控、社交卡片描述与开放图谱描述各写一套或靠顺序取舍导致分享卡片失控、开放图谱必填四项缺项或推荐项缺失导致分享卡片失控、普通页输出视频音频专属属性或视频对象页缺视频组导致分享卡片失控、普通页输出音乐类取值或音乐专属属性导致分享对象分类失控、非文章页输出文章专属属性或文章页缺时间作者导致分享对象事实失控、非书籍页输出书籍专属属性或书籍页缺作者书号导致分享对象事实失控、非人物页输出个人资料专属属性或人物页缺名用户名导致分享对象事实失控、类型取值不在 Meta 对象类型参考清单内或照旧清单输出导致分享对象分类失控、非文章页输出文章类型、首页标题来源不一致导致分享对象分类失控、内链过多但重点和指向不清楚、新站三步收录被当成保证、搜索排名好就当人工智能会提到、单次提问下结论、批量生成内容灌水、力量分散在多页、目标页排不进前三、改动当生效、插件接口值与实际送达值不一致导致复测误判、插件接口值与送达值不一致：前端过滤器覆盖了插件输出、AI 答案从不提我们却无人抽查。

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
- 案例证据标准：脱敏聊天证明：`docs/118-case-evidence-standard-redacted-chat-proof.md`
- 内容六步法：素材包先行：`docs/119-content-six-step-method-material-pack-first.md`
- 关键词页面规划表：`docs/120-keyword-page-plan.md`
- 事实卡证据分级与老页改写快赢法：`docs/131-evidence-graded-writing-old-page-rewrite.md`
- 转化页承诺写法：固定交付与预期成果分栏：`docs/134-conversion-promise-fixed-vs-expected.md`
- 多语种安全运营：`docs/25-multilingual-safe-operations.md`
- 八个方面中的产品内容与本地化：`docs/14-eight-aspect-b2b-site-build-operations.md`
- 相关问题卡：批量内容低信任、语言版本错误、多语种批量上线风险、地域定位与人工智能搜索混淆、一键翻译被当成多语种搜索方案、排名因素清单误用、人工智能照抄竞品、有自然流量但没有合格询盘、页面很长但仍是薄内容、页面读不到看不成或不真实、案例无打码聊天证据仍被放大、无素材硬写稿未过质量门就发布、事实不分级就写稿、老页排 4–20 名无人改写、页面承诺不分固定交付与预期成果。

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
- 发信前置校验、三级拒绝名单与客户白名单：`docs/110-outreach-send-guard.md`
- 开发信体检：`docs/115-cold-email-audit.md`
- 开发信三触点筛选：`docs/125-cold-email-three-touch-screening.md`
- 发信前体检：`docs/127-email-deliverability-pre-send-check.md`
- 找客户系统：社媒挖矿、贸易记录、线索表：`docs/130-prospecting-social-mining-trade-records-lead-table.md`
- 相关问题卡：社媒无线索、未准备好就投放、外链看起来很多但没有有效曝光、多账号批量复制获客、外部转载压过官网原文、平台足迹样本偏差、海关数据被误当买家名单、短视频有播放无询盘、竞品工具估算被误当真实流量、开发信发前不核对、拒绝名单只有二元、已下单客户被开发打扰、开发信事实没有来源、模板腔当正文、改完没有重审就发、开发信送达正常仍无回复、同一客户被重复开发、唤醒发给了拒绝或已成交客户、背景调查把未查到写成没有。

## 分支五：询盘成交
作用：把点击变成可报价询盘，再推进到订单。
- 询盘成交：`docs/12-inquiry-to-order-sop.md`
- 没有询盘四维诊断中的页面设计：`docs/13-no-inquiry-four-dimension-diagnosis.md`
- 真实采购客户筛选页：`docs/38-buyer-qualification-pages.md`
- 测量可信度与关键事件：`docs/17-measurement-integrity-key-events.md`
- 有流量没询盘的七点承接排查：`docs/63-traffic-no-inquiries-seven-checks.md`
- 外贸工厂精准询盘系统：`docs/69-factory-precise-inquiries-system.md`
- 独立站信任证据四点：`docs/70-trust-evidence-four-points.md`
- 样品台账与成本核算：`docs/107-sample-ledger.md`
- 接单前付款风控检查：`docs/108-payment-risk-check.md`
- 报价版本化、十要素核对与守价打法：`docs/109-quotation-versioning.md`
- 询盘评分、十分钟分级与两小时过渡回复：`docs/111-inquiry-scoring-sla.md`
- 客户背景调查与报价前五问核对：`docs/112-customer-background-check.md`
- 信用证审核：`docs/116-lc-expert.md`
- 四层成立与换法标准（索引叶，方法见 121）：`docs/124-four-layer-establishment-and-swap-standard.md`
- 沉默客户激活与跟进节奏：`docs/126-silent-client-activation-followup-rhythm.md`
- 询盘评分与渠道响应时限（索引叶，方法见 111）：`docs/128-inquiry-scoring-response-sla.md`
- 商机停滞与报价版本化纪律（索引叶，方法见 109 与 111）：`docs/129-opportunity-stall-pipeline-quotation-versioning.md`
- 询价页买卖双方分工对照：`docs/135-inquiry-page-buyer-factory-responsibility-split.md`
- 相关问题卡：有点击无询盘、询盘停滞、关键事件数据不可信、没有询盘四维诊断、询盘不合格、有流量没询盘但承接链路未验通、工厂询盘多但不精准、信任证据被过度宣称、样品寄了不问结果、成本只算快递费导致免费口径越放越宽、接单不看付款风控、定金盖不住弃货损失、信用证软条款直接接、已发出报价直接改、改价无原因无存档、压价直接让价、高分询盘没人先回、过渡回复当正式报价、未回复询盘没有跟进节奏、报价前没有核对客户、中间商当终端品牌、风险信号命中还报准确价、信用证软条款直接接、交单前不核不符点、三类依据混写、商机停滞只看最后动作、已发报价被直接改掉、询价页只写流程不写分工，买家不知道自己要准备什么。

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
- 标题元素重复与缺失复查：`docs/88-title-element-duplicate-missing.md`（主枝在分支二，本枝只承接标题元素计数、搜索标题回读与改写原因判定）
- 描述元素重复与缺失复查：`docs/89-meta-description-duplicate-missing.md`（主枝在分支二，本枝只承接描述元素计数、多查询摘要回读与改写原因判定）
- 社交描述与标准描述分工复查：`docs/90-social-description-vs-meta-description.md`（主枝在分支二，本枝只承接三类描述计数、搜索与分享分开回读与缓存状态判定）
- 开放图谱网址与规范网址分工复查：`docs/91-open-graph-url-vs-canonical.md`（主枝在分支二，本枝只承接两个信号计数、代表网址对照与搜索分享分开回读判定）
- 开放图谱图片与页面首选图复查：`docs/92-open-graph-image-preferred-image.md`（主枝在分支二，本枝只承接首选图三类计数、图片文件实测与搜索分享分开回读判定）
- 社交卡片图片与开放图谱图片分工复查：`docs/93-social-card-image-open-graph-image.md`（主枝在分支二，本枝只承接四类字段计数、两个图片字段对照与逐平台回读判定）
- 开放图谱类型与页面对象类型分工复查：`docs/94-open-graph-type-page-object-type.md`（主枝在分支二，本枝只承接三类类型计数、取值与类别对照与逐平台回读判定）
- 开放图谱站点名与语言区域字段分工复查：`docs/95-open-graph-site-name-locale.md`（主枝在分支二，本枝只承接四类字段计数、站点名与语言区域对照、备用集合与互指集合判定）
- 开放图谱标题与标题元素分工复查：`docs/96-open-graph-title-vs-title-element.md`（主枝在分支二，本枝只承接四类标题计数、搜索标题与分享卡片分开回读判定）
- 社交卡片标题与开放图谱标题分工复查：`docs/97-social-card-title-open-graph-title.md`（主枝在分支二，本枝只承接两个标题字段计数、文档顺序对照与逐平台回读判定）
- 开放图谱必填四项与可选推荐项完整性复查：`docs/99-open-graph-required-four-optional-completeness.md`（主枝在分支二，本枝只承接四项与推荐集计数、缺项组合定级与逐平台回读判定）
- 开放图谱视频与音频专属属性复查：`docs/100-open-graph-video-audio-object-properties.md`（主枝在分支二，本枝只承接三组计数、类型与专属属性对照与逐平台回读判定）
- 开放图谱音乐专属属性复查：`docs/101-open-graph-music-object-properties.md`（主枝在分支二，本枝只承接四类音乐对象计数、类型与专属属性对照与逐平台回读判定）
- 开放图谱文章专属属性复查：`docs/102-open-graph-article-object-properties.md`（主枝在分支二，本枝只承接六项字段计数、时间作者栏目标签对照与逐平台回读判定）
- 开放图谱书籍专属属性复查：`docs/103-open-graph-book-object-properties.md`（主枝在分支二，本枝只承接四项字段计数、作者书号日期标签对照与逐平台回读判定）
- 开放图谱个人资料专属属性复查：`docs/104-open-graph-profile-object-properties.md`（主枝在分支二，本枝只承接四项字段计数、名用户名性别对照与逐平台回读判定）
- Meta 对象类型参考页补核复查：`docs/105-meta-object-types-reference-check.md`（主枝在分支二，本枝只承接 13 个类型对照、取值与类别核对与逐平台回读判定）
- 本站重要页开放图谱输出基线实测复查：`docs/106-site-open-graph-output-baseline.md`（主枝在分支二，本枝只承接 8 页基线计数、类型与四项对照与逐平台回读判定）
- 本站 8 页开放图谱修复后复测：`docs/200-site-open-graph-remeasurement-served-vs-plugin.md`（主枝在分支二，本枝只承接复测计数、接口值与送达值对照与逐平台回读判定）
- 本站 8 页开放图谱双来源冲突根因与送达值重测：`docs/201-site-open-graph-dual-source-root-cause-served-remeasurement.md`（主枝在分支二，本枝只承接根因三处分开排查、送达值重测计数、缺项组合再定级与逐平台回读判定）
- 官方调试器与响应头核实复查：`docs/203-official-debuggers-response-headers-share-readback.md`（主枝在分支二，本枝只承接调试器登录判定、响应头对照与逐平台回读判定）
- 页面索引报告状态分流复查：`docs/23-page-indexing-report-triage.md`（主枝在分支二，本枝只承接分组判定与数据未更新判断）
- 竞品工具估算复核：`docs/47-competitor-tool-triangulation.md`（主枝在分支四，本枝只承接估算交叉验证与停用判定）
- 知识图谱：`graph/knowledge-graph.md`
- 四层成果标准与周复盘判定口径：`docs/121-four-layer-outcome-standards-weekly-review-verdicts.md`
- 每周冲刺产量上限与升降档：`docs/133-weekly-sprint-volume-caps-scale.md`
- 相关问题卡：数据不变、关键事件数据不可信、页面索引报告状态被误判为全是故障、连续两周同一层未成立仍重复旧方法、以执行方自称记完成未做独立复查、产量当成绩、收录率掉仍加量。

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
- 交接入站：新 AI 从这里开始：`docs/000-handover-start-here.md`

## 入库规则
每条新知识必须写清：挂在哪条分支、影响哪一层、对应哪个问题点、解决方法是什么、证据在哪里、验收怎么看、什么情况下停用。只新增一个孤立文档，不更新本树和图谱，不算完成。运营任务应用知识后，还要把成立、未成立或数据未更新的判定回写本树；证据推翻旧方法时停用旧方法。

## 问题卡索引（复核补齐）
以下逐张列出问题卡文件名，便于从总入口找回每一张叶子；分支归属仍以各分支的“相关问题卡”和图谱问题节点为准。
- 访问被拒绝或连接失败导致页面进不了索引：`cards/problem-solution/access-denied-connection-failure.md`
- 站点未达标先投广告：`cards/problem-solution/ads-before-ready.md`
- 批量内容低信任：`cards/problem-solution/ai-content-low-trust.md`
- 人工智能照抄竞品或补造参数：`cards/problem-solution/ai-copy-competitor-content.md`
- 人工智能曝光只堆问答和企业介绍没有证据：`cards/problem-solution/ai-exposure-no-evidence.md`
- 人工智能追问被当成真实需求：`cards/problem-solution/ai-followup-questions-overtrusted.md`
- 附件页与功能页被收录或治理误伤图片与询价页：`cards/problem-solution/attachment-functional-pages-indexed.md`
- 外链只看指标和锚文字比例：`cards/problem-solution/backlink-metric-anchor-myth.md`
- 获取大客户靠复制竞品和爆款：`cards/problem-solution/big-client-copycat-acquisition.md`
- 多账号批量复制获客：`cards/problem-solution/bulk-account-acquisition.md`
- 系统选了另一个规范网址：`cards/problem-solution/canonical-chosen-different.md`
- 有点击无询盘：`cards/problem-solution/clicks-no-inquiries.md`
- 把竞品工具估算当真实实力：`cards/problem-solution/competitor-tool-estimates.md`
- 抓取下降被误判为页面内容问题：`cards/problem-solution/crawl-drop-host-availability.md`
- 把海关站点当买家名单：`cards/problem-solution/customs-data-buyer-myth.md`
- 运营数据不变：`cards/problem-solution/data-unchanged.md`
- 显式默认端口、末尾问号或片段写法导致信号不一致或误治理：`cards/problem-solution/default-port-empty-query-fragment-variants.md`
- 页面已删除却成软错误页或重要页被误判删除：`cards/problem-solution/deleted-page-soft404.md`
- 已发现未收录：`cards/problem-solution/discovered-not-indexed.md`
- 重复属性后写的值被丢弃或空地址被当占位导致链接与信号落点错误：`cards/problem-solution/duplicate-attributes-missing-values.md`
- 多个域名或子域名都能打开同一套页面导致收录分散：`cards/problem-solution/duplicate-hostnames-index-split.md`
- 外链看起来很多但没有有效曝光：`cards/problem-solution/external-links-false-prosperity.md`
- 工厂询盘多但不精准：`cards/problem-solution/factory-inquiries-unqualified.md`
- 快速收录误区：`cards/problem-solution/fast-indexing-myths.md`
- 把地域定位和人工智能搜索混为一谈：`cards/problem-solution/geo-term-confusion.md`
- 主机名标签不合法导致解析、证书或收录处置误判：`cards/problem-solution/hostname-label-invalid.md`
- 主机名尾点、编码域名或数字地址写法导致信号分散或误判等价：`cards/problem-solution/hostname-trailing-dot-idn-ip-literal-variants.md`
- 证书无效导致加密页无法被抓取或被选为规范网址：`cards/problem-solution/https-certificate-crawl-failure.md`
- 产品图片未被发现或图片点击进不来：`cards/problem-solution/images-not-discovered.md`
- 有展示无点击：`cards/problem-solution/impressions-no-clicks.md`
- 页面索引报告状态被误判为全是故障：`cards/problem-solution/index-report-misjudged.md`
- 已收录无展示：`cards/problem-solution/indexed-no-impressions.md`
- 询盘停在第一封邮件：`cards/problem-solution/inquiry-stalled.md`
- 内链过多但重点和指向不清楚：`cards/problem-solution/internal-links-noise.md`
- 站内搜索结果页与参数页被收录或治理误伤维护页：`cards/problem-solution/internal-search-parameter-pages-indexed.md`
- 关键词规划导致页面互相抢位：`cards/problem-solution/keyword-map-cannibalization.md`
- 关键词调研只剩工具四列：`cards/problem-solution/keyword-research-shallow.md`
- 知识库只存不用：`cards/problem-solution/knowledge-not-applied.md`
- 日志与抓取统计对不上被误判为数据损坏：`cards/problem-solution/log-stats-mismatch.md`
- 关键事件看似已设置但数据不可信：`cards/problem-solution/measurement-not-trustworthy.md`
- 加密页加载未加密资源导致代表网址被选成未加密版本或页面功能缺失：`cards/problem-solution/mixed-content-insecure-dependencies.md`
- 多语种批量上线风险：`cards/problem-solution/multilingual-batch-risk.md`
- 多条规范标记、多条禁止收录标记或多条多语言互指并存导致信号被忽略或取更限制者：`cards/problem-solution/multiple-signal-elements-conflict.md`
- 新站卡顿只补内容不查发现与选词：`cards/problem-solution/new-site-stall-misdiagnosed.md`
- 按九十天日历推进但结果未成立：`cards/problem-solution/ninety-day-calendar-gate.md`
- 外贸独立站没有询盘：`cards/problem-solution/no-inquiries-four-dimensions.md`
- 禁止收录标记未生效或误伤重要页：`cards/problem-solution/noindex-not-effective.md`
- 非网页文件被收录或治理误伤落地页与图片：`cards/problem-solution/non-html-files-indexed.md`
- 一键翻译被当成多语种搜索方案：`cards/problem-solution/one-click-translation-seo.md`
- 有自然流量但没有合格询盘：`cards/problem-solution/organic-traffic-no-inquiries.md`
- 重要页没有站内链接或链接指向非代表网址导致走不到：`cards/problem-solution/orphan-important-page-undiscovered.md`
- 页面读不到、看不成或不真实：`cards/problem-solution/page-unreadable-unusable-deceptive.md`
- 分页链断裂或加载更多按钮导致深层条目走不到：`cards/problem-solution/pagination-load-more-undiscovered.md`
- 同行差距被误判为投入和工具问题：`cards/problem-solution/peer-gap-misjudged.md`
- 编码、点段或重复斜杠写法导致重复、误合并或处理层不一致：`cards/problem-solution/percent-encoding-dot-slash-variants.md`
- 平台足迹样本被当市场全貌：`cards/problem-solution/platform-footprint-sample-bias.md`
- 平台或模板与业务模型不匹配：`cards/problem-solution/platform-template-mismatch.md`
- 新站三步收录被当成保证：`cards/problem-solution/quick-indexing-guarantee-myth.md`
- 把排名因素清单当加分公式：`cards/problem-solution/ranking-factor-checklist-misuse.md`
- 重定向选错状态码或跳转链过长：`cards/problem-solution/redirect-chain-error.md`
- 相对网址解析到错误地址或基址标记让整页链接漂移：`cards/problem-solution/relative-url-base-resolution.md`
- 浏览器正常但渲染后内容缺失：`cards/problem-solution/rendered-content-missing.md`
- 询价流程不可用：`cards/problem-solution/rfq-flow-broken.md`
- 抓取规则误屏蔽重要页或渲染资源：`cards/problem-solution/robots-txt-misblock.md`
- 站长后台数据被误读：`cards/problem-solution/search-console-misread.md`
- 服务器错误持续未修或临时不可用信号用错：`cards/problem-solution/server-error-temporary-unavailable.md`
- 独立站整改只按口号打勾：`cards/problem-solution/site-rectification-slogan.md`
- 站点地图条目与页面状态对不上：`cards/problem-solution/sitemap-untrusted.md`
- 移动端慢或版面跳动：`cards/problem-solution/slow-mobile-pages.md`
- 社媒只有动作没有线索：`cards/problem-solution/social-no-leads.md`
- 结构化数据已加但没有展示资格：`cards/problem-solution/structured-data-ineligible.md`
- 外部转载压过官网原文：`cards/problem-solution/syndication-outranks-original.md`
- 标签页与自动归档页被收录或维护分类页被误关：`cards/problem-solution/tag-archive-pages-indexed.md`
- 页面很长但仍是薄内容：`cards/problem-solution/thin-content-demand-gap.md`
- 薄页和重复页：`cards/problem-solution/thin-duplicate-pages.md`
- 同一页标题元素重复、缺失或为空导致搜索标题失控：`cards/problem-solution/title-element-duplicate-missing.md`
- 同一页描述元素重复、缺失或为空导致搜索摘要失控：`cards/problem-solution/meta-description-duplicate-missing.md`
- 只写社交描述或只靠回退导致搜索摘要与分享卡片一头失控：`cards/problem-solution/social-description-confused-with-meta-description.md`
- 开放图谱网址与规范网址不一致导致分享对象与搜索代表各走各的：`cards/problem-solution/open-graph-url-vs-canonical.md`
- 开放图谱图片与页面首选图不一致导致分享卡片与搜索预览一头失控：`cards/problem-solution/open-graph-image-preferred-image.md`
- 社交卡片图片与开放图谱图片各指一张图或版式缺失导致分享卡片失控：`cards/problem-solution/social-card-image-open-graph-image.md`
- 开放图谱类型选错或与页面对象类型混用导致分享对象分类失控：`cards/problem-solution/open-graph-type-page-object-type.md`
- 开放图谱站点名写成标题或语言区域与互指混用导致分享身份与语言失控：`cards/problem-solution/open-graph-site-name-locale.md`
- 开放图谱标题与标题元素混用导致搜索标题与分享卡片一头失控：`cards/problem-solution/open-graph-title-vs-title-element.md`
- 社交卡片标题与开放图谱标题各写一套或靠顺序取舍导致分享卡片失控：`cards/problem-solution/social-card-title-open-graph-title.md`
- 社交卡片描述与开放图谱描述各写一套或靠顺序取舍导致分享卡片失控：`cards/problem-solution/social-card-description-open-graph-description.md`
- 开放图谱必填四项缺项或推荐项缺失导致分享卡片失控：`cards/problem-solution/open-graph-required-four-optional-completeness.md`
- 普通页输出视频音频专属属性或视频对象页缺视频组导致分享卡片失控：`cards/problem-solution/open-graph-video-audio-object-properties.md`
- 普通页输出音乐类取值或音乐专属属性导致分享对象分类失控：`cards/problem-solution/open-graph-music-object-properties.md`
- 非文章页输出文章专属属性或文章页缺时间作者导致分享对象事实失控：`cards/problem-solution/open-graph-article-object-properties.md`
- 非书籍页输出书籍专属属性或书籍页缺作者书号导致分享对象事实失控：`cards/problem-solution/open-graph-book-object-properties.md`
- 非人物页输出个人资料专属属性或人物页缺名用户名导致分享对象事实失控：`cards/problem-solution/open-graph-profile-object-properties.md`
- 类型取值不在 Meta 对象类型参考清单内或照旧清单输出导致分享对象分类失控：`cards/problem-solution/meta-object-types-reference-check.md`
- 非文章页输出文章类型、首页标题来源不一致导致分享对象分类失控：`cards/problem-solution/site-open-graph-output-baseline.md`
- 插件接口值与实际送达值不一致导致复测误判：`cards/problem-solution/served-head-plugin-head-mismatch.md`
- 有流量没询盘但承接链路未验通：`cards/problem-solution/traffic-no-inquiries.md`
- 信任证据被过度宣称：`cards/problem-solution/trust-evidence-overclaimed.md`
- 询盘很多但不能报价：`cards/problem-solution/unqualified-inquiries.md`
- 同一页面有大小写、尾斜杠或默认首页写法导致收录分散：`cards/problem-solution/url-form-variants-duplicates.md`
- 链接地址引号定界或实体转义错误导致地址被截断或参数被改写：`cards/problem-solution/url-quotes-entity-escaping.md`
- 链接地址带空格、控制字符或非网址字符导致解析不一致或失败：`cards/problem-solution/url-space-control-invalid-characters.md`
- 网址带凭据或分隔符写法混淆导致主机误判与信号污染：`cards/problem-solution/url-userinfo-authority-delimiter-confusion.md`
- 视频在页面上能播但没有视频收录资格：`cards/problem-solution/video-not-indexed-watch-page.md`
- 短视频播放高但没有询盘：`cards/problem-solution/video-views-no-inquiries.md`
- 买家看到错误语言版本：`cards/problem-solution/wrong-language-version.md`
- 样品寄了不问结果、成本只算快递费导致免费口径越放越宽：`cards/problem-solution/sample-ledger.md`
- 接单不看付款风控、定金盖不住弃货损失、信用证软条款直接接：`cards/problem-solution/payment-risk-check.md`
- 已发出报价直接改、改价无原因无存档、压价直接让价：`cards/problem-solution/quotation-versioning.md`
- 开发信发前不核对、拒绝名单只有二元、已下单客户被开发打扰：`cards/problem-solution/outreach-send-guard.md`
- 高分询盘没人先回、过渡回复当正式报价、未回复询盘没有跟进节奏：`cards/problem-solution/inquiry-scoring-sla.md`
- 报价前没有核对客户、中间商当终端品牌、风险信号命中还报准确价：`cards/problem-solution/customer-background-check.md`
- 搜索排名好就当人工智能会提到、单次提问下结论、批量生成内容灌水：`cards/problem-solution/geo-ai-self-test-baseline.md`
- 力量分散在多页、目标页排不进前三、改动当生效：`cards/problem-solution/money-page-sprint.md`
- 开发信事实没有来源、模板腔当正文、改完没有重审就发：`cards/problem-solution/cold-email-audit.md`
- 信用证软条款直接接、交单前不核不符点、三类依据混写：`cards/problem-solution/lc-expert.md`
- 连续两周同一层未成立仍重复旧方法：`cards/problem-solution/four-layer-stalled-two-weeks.md`
- 以执行方自称记完成，未做独立复查：`cards/problem-solution/independent-recheck-skipped.md`
- 案例无打码聊天证据仍被放大：`cards/problem-solution/case-evidence-missing.md`
- 无素材硬写稿、未过质量门就发布：`cards/problem-solution/content-published-without-material-pack.md`
- 缓存插件安全更新受阻：`cards/problem-solution/cache-plugin-security-update-blocked.md`
- 移动端视觉验收未完成却记通过：`cards/problem-solution/mobile-visual-qa-incomplete.md`
- 图片压缩被工具密钥失效挡住：`cards/problem-solution/image-compression-blocked-by-invalid-key.md`
- 连续两周同一层未成立仍重复旧方法（已并入 four-layer-stalled-two-weeks）：`cards/problem-solution/layer-stalled-two-weeks.md`
- 开发信送达正常仍无回复：`cards/problem-solution/cold-email-no-reply-despite-deliverability.md`
- 高分询盘未按时回复：`cards/problem-solution/high-score-inquiry-delayed.md`
- 商机停滞只看最后动作：`cards/problem-solution/opportunity-stalled-last-activity.md`
- 已发报价被直接改掉：`cards/problem-solution/quotation-overwritten.md`
- 同一客户被重复开发：`cards/problem-solution/lead-duplicate-outreach.md`
- 唤醒发给了拒绝或已成交客户：`cards/problem-solution/reactivation-hit-suppression-list.md`
- 背景调查把未查到写成没有：`cards/problem-solution/background-unverified-as-absent.md`
- 事实不分级就写稿：`cards/problem-solution/evidence-ungraded-writing.md`
- 老页排 4–20 名无人改写：`cards/problem-solution/old-page-rank-4-20-unrewritten.md`
- AI 答案从不提我们却无人抽查：`cards/problem-solution/geo-never-mentioned-unchecked.md`
- 产量当成绩、收录率掉仍加量：`cards/problem-solution/volume-as-result.md`
- 页面承诺不分固定交付与预期成果：`cards/problem-solution/promise-no-fixed-vs-expected.md`
- 询价页只写流程不写分工，买家不知道自己要准备什么：`cards/problem-solution/inquiry-page-no-responsibility-split.md`
- 找客库存不够时无扩池顺序，搜不到就换词或放宽标准：`cards/problem-solution/no-prospecting-expansion-order.md`
- 首封之后无跟进节奏，或跟进只写“请问考虑得怎么样”：`cards/problem-solution/followup-no-rhythm.md`
- 发信无熔断、无首发验收，硬退与投诉出现后仍继续发：`cards/problem-solution/no-send-circuit-breaker.md`
- 同一家公司一天发十几个邮箱、同一联系人被多条线重复触达、退订后仍在发：`cards/problem-solution/pre-send-interception-gaps.md`
- 买家搜公司名只看到官网一条结果，无第三方档案佐证；平台询盘不验真就当成果：`cards/problem-solution/no-b2b-endorsement-list.md`
- 文章开头不命中痛点、数字无出处、选题与旧文重复，却照常发布：`cards/problem-solution/article-quality-unchecked.md`
- 数据没到齐就下涨跌结论；基线本来就是 0 的归零当成暴跌报：`cards/problem-solution/immature-data-as-conclusion.md`
- 关键词只报排名不分流，临界词无人冲、有量无询盘的词只改词不改页、询盘硬安到某个词头上：`cards/problem-solution/keywords-no-triage.md`
- 新页上线后无人验收收录与 AI 引用；搜索流量与 AI 引荐流量混成一个数报：`cards/problem-solution/new-page-no-day7-acceptance.md`
- 同一人多渠道重复算成多条询盘；新接渠道的历史消息算成新增；日界按服务器时区切：`cards/problem-solution/inquiry-double-counted.md`
