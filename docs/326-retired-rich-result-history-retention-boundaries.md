# 停用富媒体结果的历史数据保留边界

停用富媒体结果的展示没了之后，还能不能在效果报告里翻出它停用之前的展示数据？答案分两层：先看停用距今有没有超出效果报告与接口共用的 16 个月保留窗口，再看该类型是不是还留在受支持的搜索展示清单里。操作指南停用已约 39 个月，历史数据三条路都不可查；常见问题停用约 7 个月，仍在窗口内，但类型已移入已停用字段，窗口内历史行是否仍可筛须实测。本篇不写任何一张富媒体结果报告的读数方法——只定停用类型的历史数据还能不能查、从哪条路查、查不到时写什么。结构化数据资格总则见 `docs/19-structured-data-eligibility.md`，效果报告的读数口径见 `docs/295-search-performance-report-filtering-comparison-row-limits.md`，操作指南与常见问题的停用判定见 `docs/325-howto-rich-results-report-retired.md` 与 `docs/306-faq-rich-results-report-retired.md`，练习题的停用判定见 `docs/321-practice-problems-rich-results-report-reading-boundaries.md`。

## 目标层与归类
- 知识树位置：分支六“数据复盘”为主枝，分支二“收录展示”承接搜索展示筛选与结构化数据资格判定。主干位置为被收录 → 被展示，并以页面被收录为前提；本篇判定的是停用类型的历史展示数据，不是当前展示资格。对应问题卡：`cards/problem-solution/retired-rich-result-history-misread.md`。
- 目标层：被展示（历史数据读数）为主，被收录为前提。本篇不回答询盘为什么没来，也不回答标记有效为什么没展示——停用类型的展示本身已经不存在。
- 归类：收录展示、数据复盘。
- 采用等级：已采用的官方口径以谷歌搜索中心流量下降排查指南（2026-12-08 读回）、站长后台帮助《Performance report (Search results): Dimensions and data groupings》（2026-12-08 读回）与站长后台帮助《Start a new bulk data export》（2026-12-08 读回）为准；批量导出旧地址与流量下降排查指南旧地址的 404 只是地址迁移的旁证，见证据与边界。

## 核心判断
- 效果报告与接口共用 16 个月窗口，窗口之外的数据不在报告里。谷歌搜索中心流量下降排查指南写明：把日期筛选改成“最近 16 个月”（“Change the date range to include 16 months… select Last 16 months”）；想延长 16 个月，只能用站长后台接口或批量导出把数据拉出来存在自己的系统里（“If you'd like to extend the 16 months, you could use the Search Analytics API or bulk data exports to pull data and store it in your systems.”）。16 个月是报告与接口都能回看的最长范围，不是默认范围；默认视图只显示最近 3 个月。超出窗口的数据，报告里没有、接口也拉不到。
- 搜索展示筛选只列有展示记录的类型，停用类型不在受支持清单里。维度与分组页写明：筛选列表只列出本站有过展示记录的类型（“The filter feature list shows filter options only for types for which your site has recorded impressions.”）；受支持的搜索展示类型表里没有操作指南、也没有常见问题；两者都被移入“已停用字段”一节——“对批量导出用户而言，这些字段出现在 BigQuery 结构里，但它们在近期日期里的值为空”（“For users of bulk data export, these fields appear in the BigQuery schema, but their values in recent dates is NULL”），其中操作指南对应接口值 `TPF_HOWTO`、常见问题对应 `TPF_FAQ`。类型一旦停用，就不再是可筛的展示形态；筛选里没有这一行，不等于报告坏了。
- 批量导出不补历史，首次导出只含导出当天的数据。批量导出帮助页写明：首次导出在配置成功后最多 48 小时内发生，首次导出只包含导出当天的数据（“The first export will happen up to 48 hours after your successful configuration in Search Console. The first export includes data for the day of the export.”）；想看配置之前的数据，用接口或报告（“If you want to see historical data that precedes your initial setup, use the Search Console API or the reports.”）——而接口与报告同为 16 个月窗口。批量导出从配置当天起往后累积，不往前补；停用之前没配导出，停用之后再配也拿不到停用之前的数据。
- 操作指南：2023 年 9 月之前的展示历史数据，三条路均不可查，定稿。操作指南富媒体结果 2023 年 9 月 14 日全面停用（桌面端与移动端都不再显示），距 2026-12-08 约 39 个月，超出 16 个月保留期约 23 个月。三条路分开判定：效果报告里选不到 2023 年 9 月之前的日期范围；接口与报告共用同一窗口，同样拉不到；批量导出只从配置日起往后累积，且操作指南字段在近期日期里的值为空。唯一例外是当时已导出并自行保存的副本——报告里没有，不等于当初存下来的文件也没有；要找旧数据，先找当初的导出文件，不要在报告里翻。`docs/325` 里“2023 年 9 月之前的展示历史数据是否保留”未核实项就此关闭，定稿为不可查。
- 常见问题：停用仍在窗口内，但历史行是否仍可筛须实测，收窄未核实。常见问题富媒体结果 2026 年 5 月 7 日起不再显示，距 2026-12-08 约 7 个月，仍在 16 个月窗口内；但该类型已从受支持清单移入已停用字段，近期批量导出值为空。官方原文没有明说：窗口内、停用之前的历史值，是否仍能在效果报告的搜索展示筛选中看到。只按官方原文能定稿的是：该类型已不是受支持的展示形态，近期数据为空；窗口内历史行能不能筛出来，须以有过常见问题展示的站点的效果报告实际显示为准。本站无 `FAQPage` 标记、无常见问题展示，无法实测，所以本站口径仍记未核实——但不再是“是否保留完全未知”，而是收窄为“官方已定型一半，缺一次有展示站点的实测”。`docs/306` 里对应的未核实句按此收窄。
- 练习题同理，同一收窄口径适用。练习题富媒体结果 2026 年 1 月起撤掉报告与测试支持、1 月 6 日撤掉文档，距 2026-12-08 约 11 个月，同样在 16 个月窗口内；其“有没有练习题搜索外观筛选”仍按 `docs/321` 未核实登记，不因本篇改判。本篇不替练习题定历史数据结论，只说明窗口算法相同：停用距今在 16 个月以内时，历史数据是否仍可筛，须以有过该类型展示的站点实测为准；在 16 个月以外时，三条路均不可查。
- 本站没有可查的旧数据，不作问题。本站 8 页（含首页）全部核查完毕、均无 `HowTo` 标记（`docs/325`），`FAQPage` 标记输出亦未核实有（`docs/306`）；本站效果报告最新数据仍是 2 页收录、7 天 3 展示 1 点击，没有任何停用类型的展示记录。历史数据不可查，对本站没有实际损失；不要为追旧数据去配批量导出——配了也只能从当天起往后累积，拿不到停用之前的数据。

## 常见误判与误伤
- 把“报告里翻不到旧数据”当成账号故障或报告故障：超出 16 个月窗口的数据本来就不在报告里，翻不到是保留期到了，不是故障。
- 把“搜索展示筛选里没有操作指南／常见问题”当成筛选坏了：类型已停用、已移入已停用字段，筛选里没有这一行是预期状态。
- 停用之后才配批量导出，指望它补回停用之前的数据：首次导出只含导出当天的数据，不往前补；配了也拿不到。
- 把接口当成能突破 16 个月的路：接口与报告共用同一窗口，接口拉不到报告里没有的日期。
- 把“批量导出数据会一直累积”读成“能补历史”：累积是从配置当天起往后累积，不是往前回填。
- 拿操作指南的“约 39 个月、已出窗口”去套常见问题：常见问题停用约 7 个月前，仍在窗口内，两者的判定不同，不要混用。
- 把“常见问题仍在窗口内”读成“历史行一定能筛出来”：官方原文没有明说窗口内历史行是否仍可筛，须实测，不凭窗口推断。
- 把本站“没有旧数据”当成缺失：本站从未有过这两种展示，没有旧数据可丢，不作问题，不列入修补排期。

## 复查顺序
1. 先定读数对象：写清要查的是哪一个停用类型、哪一段日期、从哪条路查（效果报告、接口、批量导出）；没定对象的读数不作判定。
2. 先算停用距今：停用日期减今天，大于 16 个月直接定不可查，不启动报告排查；小于 16 个月再往下走。
3. 再查类型状态：核对维度与分组页的受支持清单与已停用字段表——类型在受支持清单里才有筛选项，在已停用字段里则近期值为空。
4. 再查批量导出配置日：导出配在停用之前，才可能有停用之前的数据；配在停用之后，首次导出只含配置当天的数据，不往前补。
5. 再找当时自存的副本：报告、接口、导出三条路都不可查时，只剩当时已导出并自行保存的文件；没有副本就记“无旧数据可查”，不继续翻报告。
6. 窗口内类型须实测：停用距今小于 16 个月的类型，须在有过该类型展示的站点上打开效果报告，看搜索展示筛选里有没有该类型的历史行；本站无展示，无法实测的记未核实，不凭窗口推断。
7. 停用与替换：同一层连续两周未成立且读数口径已按本篇核对无误时，停旧方法、换新方法并记录替换原因；不因报告里没有停用类型项而停掉读数本身。

## 执行渠道
谷歌搜索中心流量下降排查指南（16 个月窗口与延长办法）、站长后台帮助《Performance report (Search results): Dimensions and data groupings》（受支持搜索展示类型表与已停用字段表、筛选只列有展示记录的类型）、站长后台帮助《Start a new bulk data export》（首次导出只含导出当天的数据、不补历史）、效果报告（日期筛选与搜索展示筛选，默认最近 3 个月、最长 16 个月）、站长后台接口（与报告共用 16 个月窗口）、批量导出（从配置日起往后累积）、富媒体结果报告（仍在的类型才按 `docs/299` 口径读数与验证）、四层周复盘判定（`docs/121-four-layer-outcome-standards-weekly-review-verdicts.md`）。

## 输入材料
停用日期核对记录（操作指南 2023 年 9 月 14 日、常见问题 2026 年 5 月 7 日、练习题 2026 年 1 月）、停用距今与 16 个月窗口的对照（操作指南约 39 个月、常见问题约 7 个月、练习题约 11 个月）、受支持搜索展示类型表与已停用字段表读回记录、批量导出配置日期与首次导出日期、当时自存的导出副本清单（有无、日期、存放位置）、效果报告快照（查看日期、日期范围、搜索展示筛选里有无该类型）。

## 验收证据
- 窗口成立：16 个月窗口已按流量下降排查指南原文核对，默认 3 个月、最长 16 个月已分清；超出窗口的数据未被当成故障。
- 清单成立：受支持类型表与已停用字段表已按维度与分组页原文核对，操作指南与常见问题均在已停用字段里、接口值分别为 `TPF_HOWTO` 与 `TPF_FAQ`、近期批量导出值为空已记入。
- 导出成立：首次导出只含导出当天的数据、不往前补已按批量导出帮助页原文核对；未把批量导出当成补历史的路。
- 操作指南成立：停用距今约 39 个月、超出窗口约 23 个月已算清，三条路均不可查已定稿；`docs/325` 未核实项已关闭。
- 常见问题成立：停用距今约 7 个月、仍在窗口内已算清，窗口内历史行是否仍可筛已记为须实测的收窄未核实；`docs/306` 未核实句已按此收窄，未写成已清空，也未写成仍可查。
- 本站成立：本站无这两种展示、无旧数据可丢已登记，不作问题；未为追旧数据新配批量导出。
- 判定成立：历史数据判定只落在“被展示”一层，未把旧数据不可查当成收录、点击或询盘问题。

## 停用条件
- 超出 16 个月窗口的数据被当成报告故障、账号故障或接口故障。
- 搜索展示筛选里没有停用类型被当成筛选坏了。
- 停用之后才配批量导出，却指望它补回停用之前的数据。
- 接口被当成能突破 16 个月的路。
- “批量导出数据会一直累积”被读成能补历史。
- 操作指南的判定被套到常见问题上，或常见问题的“仍在窗口内”被读成历史行一定能筛出来。
- 本站没有旧数据被当成缺失，或为追旧数据新配批量导出。
- 历史数据判定被推到收录、点击或询盘层。

## 证据与边界
已采用的官方口径：谷歌搜索中心《Debug Google Search Traffic Drops》（2026-12-08 读回全文，298 行；地址 https://developers.google.cn/search/docs/monitor-debug/debugging-search-traffic-drops?hl=en）——“Change the date range to include 16 months… Choose the Date filter on top of the chart and select Last 16 months.”；“If you'd like to extend the 16 months, you could use the Search Analytics API or bulk data exports to pull data and store it in your systems.”；默认视图显示最近 3 个月的数据。站长后台帮助《Performance report (Search results): Dimensions and data groupings》（2026-12-08 读回全文，219 行；地址 https://support.google.com/webmasters/answer/17011259?hl=en）——“The filter feature list shows filter options only for types for which your site has recorded impressions.”；受支持搜索展示类型表共 19 类（AMP 文章、AMP 非富媒体结果、AMP 图片结果、讨论论坛、教育问答、职位详情、职位列表、数学求解、媒体操作、商家展示、练习题、产品摘要、问答富媒体结果、食谱画廊、食谱富媒体结果、评价摘要、订阅内容、翻译结果、视频、网络故事），其中没有操作指南、也没有常见问题；“Deprecated fields”一节——“For users of bulk data export, these fields appear in the BigQuery schema, but their values in recent dates is NULL”，表中含操作指南富媒体结果（`TPF_HOWTO`／`is_tpf_howto`）与常见问题富媒体结果（`TPF_FAQ`／`is_tpf_faq`）。站长后台帮助《Start a new bulk data export》（2026-12-08 读回全文，87 行；地址 https://support.google.com/webmasters/answer/12917675）——“The first export will happen up to 48 hours after your successful configuration in Search Console. The first export includes data for the day of the export.”；“If you want to see historical data that precedes your initial setup, use the Search Console API or the reports.”；“Data will be accumulated forever for your project, unless you set an expiration time for your data.”（自配置日起往后累积）。停用日期沿用 `docs/325`、`docs/306`、`docs/321` 已采用的官方口径（操作指南 2023 年 9 月 14 日全面停用、常见问题 2026 年 5 月 7 日起不再显示、练习题 2026 年 1 月起撤支持），本批不再重读。地址迁移旁证（本批实测）：流量下降排查指南旧地址 https://developers.google.com/search/docs/monitoring-debugger/debugging-traffic-drops 直接取用返回 404、实时浏览器复核亦为 404、无重定向，现行地址为 https://developers.google.cn/search/docs/monitor-debug/debugging-search-traffic-drops；批量导出帮助旧猜地址 https://support.google.com/webmasters/answer/12913525 直接取用与实时浏览器复核均返回 404（“Sorry, this page can't be found.”），正确地址为 https://support.google.com/webmasters/answer/12917675（由流量下降排查指南页内链接取到）。未进入微信、小红书、知乎等平台原文，只核对官方文档与可打开的公开页面；未核实内容不写成没有。边界：常见问题窗口内历史行是否仍可筛、必应搜索实际是否在个别结果里呈现过步骤片段，仍按未核实登记；本站效果报告最新数据仍是 2 页收录、7 天 3 展示 1 点击，无停用类型展示记录。公开安全：本篇不含客户邮箱、价格、银行信息、原始聊天截图、账号凭据或未公开订单细节。

## 实施记录（本批）
- 目标层被展示（历史数据读数）；输入材料为三页官方文档全文读回（流量下降排查指南 298 行、维度与分组页 219 行、批量导出页 87 行）与停用日期沿用口径；执行渠道为官方文档读回与本站状态对照；验收证据为操作指南历史数据定稿不可查、常见问题收窄为须实测的未核实、`docs/325` 与 `docs/306` 同步更新、知识点清单与知识树同步挂载；停用条件见本篇。公开同步未推送（多并行线程在途、编号碰撞待父级协调，本地同步记录最后仍为 481658dc；本轮只读核查远程主分支见更新记录）。
- 应用对账（2026-12-10）：此前无应用对账行、无统一承接清单；与本站品类无关或官方已停用，只防误用与误读，不投入加标记；本轮已落入站长后台、搜索结果呈现与内链加固核对单第 1 节（内部文件 search-console-serp-link-checklist-20261210.md，触发时逐项填写，不改站、不提交收录、不开号、不花钱）。首个真实触发情形填写并回写实测记录后才记已实测，未填完不宣称已验收；收录、展示、点击只认站长后台与本站数据，播放、收藏、订阅不算询盘。
