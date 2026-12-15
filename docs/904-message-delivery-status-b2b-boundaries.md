# 邮件 message/delivery-status 退信状态部分的 B2B 边界：Action 与 Status 逐收件人定结果，delayed 不当退信、delivered 不当买家已读

承接 docs/858（MIME-Version 与 Content-Type）、docs/860（multipart 结构）、docs/863（Content-Disposition 与文件名）、docs/898（message/rfc822 嵌套部分）、docs/899（message/partial 分片部分）、docs/900（message/external-body 外部引用部分）、docs/901（message/global 国际化嵌套部分）、docs/902（message/global-headers 国际化信头部分）、docs/903（message/global-delivery-status 国际化退信状态部分）：国际化对应型已成篇，但它所对应的普通退信状态部分此前只有 docs/902、903 提及、没有成篇，判定退信时最常用的字段反而没有本库口径。结论先行：message/delivery-status 是退信通知里机器可读的状态部分，预期位于 multipart/report 的第二部分（第一部分是人读说明，第三部分可选回传原信或其信头），外层 report-type 参数写 delivery-status。它分两组字段：整封信一组（Reporting-MTA 必填，Original-Envelope-Id、Received-From-MTA、Arrival-Date 可选），每个收件人各一组（Final-Recipient、Action、Status 必填，Original-Recipient、Remote-MTA、Diagnostic-Code、Last-Attempt-Date、Will-Retry-Until 可选），组与组以空行分隔。Action 只有五值：failed、delayed、delivered、relayed、expanded；Status 是三段增强状态码，第一段分成功（2）、暂时性失败（4）、永久性失败（5）。本站判定：逐收件人读 Action 与 Status 定结果，delayed 是仍在重试、不当退信失败；delivered 只说明投递到邮箱系统、不当买家已读；relayed、expanded 只说明转交或展开、不当最终收件人已收到；缺失该部分不当送达证明。本批（2026-12-10）只读核对互联网号码分配机构（IANA）message/delivery-status 登记模板全文 17 行与互联网工程任务组官方标准 RFC 3464 第 1、2、2.1–2.3 节要点。未登录账号、未改本站、未发信、未提交表单、未花钱、未联系任何人。目标层为被询盘进入报价，分支四获客渠道为主枝，分支五询盘成交承接退信判定，账号安全承接状态字段伪造核对边界。

## 目标层与归类
- 知识树位置：分支四“获客渠道”为主枝。对应问题卡：`cards/problem-solution/message-delivery-status-misread.md`。
- 目标层：被询盘进入报价；该部分只登记为退信结果的机器可读字段，不保证报价送达、买家已读、退信终判或询盘成立，现行判定看逐收件人字段内容与实际收信实测。
- 归类：获客渠道、询盘成交、账号安全。
- 采用等级：已采用为本站“先读人读、逐收件人 Action 与 Status 定结果、delayed 不当失败、delivered 不当已读、relayed／expanded 不当最终送达、缺失不反推送达”判定线。本站各出口与收信是否见过该部分本批未盘点，不冒充已执行。

## 核心判断
- 位置分清：预期为 multipart/report 第二部分，外层 report-type 为 delivery-status；第一部分人读说明、第三部分可选原信。判定线（本站推广）：不在第二部分或外层类型对不上时，先查生成方，不直接当标准退信状态部分。
- 逐收件人分清：一封退信可报多个收件人，每人一组字段，结果可以不同。判定线（本站推广）：报价发给多位联系人时逐人判定，不拿一人的 failed 判全组失败，也不拿一人的 delivered 判全组送达。
- Action 五值分清：failed 为投递失败，delayed 为暂时受阻仍在重试，delivered 为已投递，relayed 为转交到可能不再回状态的环境，expanded 为别名或名单展开。判定线（本站推广）：delayed 不触发换地址重发，先看 Will-Retry-Until 与后续通知；relayed、expanded 不写成买家已收到。
- Action 与 Status 合读：暂时性状态码（4 开头）可配 delayed（仍重试）也可配 failed（已放弃），只看状态码分不出是否还在重试。判定线（本站推广）：两字段一起读，Diagnostic-Code 只作原因旁证，不以诊断文本措辞改判。
- delivered 不当已读：投递成功只到邮箱系统层面，买家是否打开、阅读、转发不在该部分语义内。判定线（本站推广）：跟进节奏不以 delivered 代替买家回复或已读证据。
- 参数与编码分清：登记模板写无可选参数，编码须用 7bit 以保非 MIME 阅读器可读；这与 docs/903 国际化对应型的必须 8bit 不同，不可互相套用。判定线（本站推广）：编码合规只说明封装方式，不当状态真实证明。
- 缺失不反推：没有该部分可能只是对方只回人读退信或未请求状态通知。判定线（本站推广）：缺失不当送达证明，也不当退信不可信依据，先读人读部分与原信信头核对。

## 常见误判与误伤
- 已读误判：Action 为 delivered 就断定买家已读报价。
- 延迟误判：delayed 就断定退信失败，立刻换地址或重复发送。
- 转交误判：relayed、expanded 就断定最终收件人已收到。
- 全组误判：多收件人退信只看第一组字段，判全组同一结果。
- 单码误判：只看 Status 第一段定性，不合读 Action，分不清仍重试与已放弃。
- 诊断误判：只看 Diagnostic-Code 文本措辞定原因，不看 Status 代码。
- 编码套用误判：把 docs/903 的 8bit 要求套到本类型，或反过来。
- 缺失反推：没有该部分就断定已送达，或断定退信不可信。

## 复查顺序
1. 出口分流：逐个出口分询盘确认、报价信、表单通知、人工跟进与收到的退信，列该部分的生成方与残留，普通信是否误套。
2. 结构实测：真见时是否位于 multipart/report 第二部分、外层 report-type 是否为 delivery-status，整封组与逐收件人组是否以空行分隔。
3. 字段实测：Reporting-MTA、Final-Recipient、Action、Status 四项必填是否齐全，多收件人是否逐组判定。
4. 判定实测：Action 与 Status 是否合读，delayed 是否先看 Will-Retry-Until，delivered 是否未被写成已读，relayed／expanded 是否未被写成最终送达。
5. 编码实测：是否 7bit、是否误带参数，与 docs/903 国际化对应型是否分开。
6. 误判实测：是否以该部分有无代替送达、已读、退信真实与发信人核对判定。

## 实现步骤
1. 输入材料：IANA message/delivery-status 登记模板、RFC 3464 第 1、2、2.1–2.3 节，docs/858、860、863、898、899、900、901、902、903，本站各出口与退信原信结构（未盘点）。目标层：被询盘进入报价。执行渠道：先盘各出口与退信该部分残留与生成方，改后用实际退信样本复核。
2. 处理层：分出口与退信 → 先读人读、逐收件人 Action 与 Status 定结果、诊断只作旁证、不主动生成 → 五值与编码分清、相邻事项回相邻篇 → 带该部分不当终判、缺失不反推。
3. 验收证据：出口、结构、字段、判定、编码、误判六项实测记录。未实测前不宣称已验收。
4. 停用条件：当拿 delivered 当买家已读、delayed 当退信失败、relayed／expanded 当最终送达，或缺失反推送达时停用该结论，先回到退信状态口径；官方定义或登记变化时更新本篇。

## 证据与边界
- 互联网号码分配机构官方登记模板 message/delivery-status（2026-12-10 读回全文 17 行，模板标注依据 RFC 1894）：类型 message、子类型 delivery-status，无可选参数；编码须用 7bit 以保非 MIME 邮件阅读器可读；安全考虑见该备忘录第 4 节。媒体类型登记表（2026-12-02 更新）该行引用同为 RFC 1894。
- 互联网工程任务组官方标准 RFC 3464《An Extensible Message Format for Delivery Status Notifications》（2003 年 1 月，标准轨道）第 1、2、2.1–2.3 节要点：退信通知为 multipart/report，report-type 为 delivery-status，第一部分人读说明、第二部分为 message/delivery-status、第三部分可选回传原信；状态部分分整封与逐收件人字段组，Action 五值与 Status 三段增强状态码合读，通知可报投递失败、延迟、成功等情形。
- 口径并列：登记模板与登记表仍引用已被 RFC 3464 取代的 RFC 1894，字段与结构口径以 RFC 3464 为准、登记行引用滞后并列登记，不以旧引用否定现行格式。本站 B2B 把判定落到“先读人读、逐收件人 Action 与 Status 定结果、delayed 不当失败、delivered 不当已读、relayed／expanded 不当最终送达、缺失不反推”为本站推广，不作报价送达、买家已读、退信终判或询盘保证。第三方“解析该部分即可自动判定买家意向”等说法本批未回官方核实，只作候选未采用；各邮箱对该部分的实际呈现未逐一核实。微信、小红书、知乎等平台本批未进入原文，未核实不写成没有内容。
- 本站数据：docs/858 登记 MIME-Version 与 Content-Type，docs/860 登记 multipart 结构，docs/863 登记 Content-Disposition 与文件名，docs/898 登记 message/rfc822，docs/899 登记 message/partial，docs/900 登记 message/external-body，docs/901 登记 message/global，docs/902 登记 message/global-headers，docs/903 登记 message/global-delivery-status；本批未盘点本站各出口与退信该部分存在与生成现状，不写成有或没有，也不写成已验收。
- 未核实：本站各出口与退信该部分存在与生成方、外部收信呈现、各邮箱对该部分的实际行为。未核实内容不写成没有，也不写成已验收。

## 实现记录
- 目标层：被询盘进入报价。
- 输入材料：IANA message/delivery-status 登记模板、RFC 3464 第 1、2、2.1–2.3 节，docs/858、860、863、898、899、900、901、902、903、本站现状（未盘点）。
- 验收证据：出口、结构、字段、判定、编码、误判六项判定线已登记；本站现状未实测，未完成前不宣称已验收。
- 停用条件：见实现步骤第 4 条。
- 应用对账（2026-12-10）：此前为未应用候选（本站现状未盘点、未实测、无承接清单）；本轮已落入邮件结构分流核对单对应节（收到退信、回执、反馈报告、转发嵌套或陌生邮件结构时按触发情形使用，只定读信与判定顺序，不自动动作）。首个真实样本按单处理并回写线程记录后才记已实测，未处理前不宣称已验收；同类冷门邮件结构主题停写，新类型只在核对单加一行。
