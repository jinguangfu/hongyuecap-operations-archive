# 邮件 message/global-delivery-status 国际化退信状态部分的 B2B 边界：状态字段可带 UTF-8 地址与本地化诊断，不当报价已送达、买家已读或退信终判证明

承接 docs/858（MIME-Version 与 Content-Type）、docs/860（multipart 结构）、docs/863（Content-Disposition 与文件名）、docs/898（message/rfc822 嵌套部分）、docs/899（message/partial 分片部分）、docs/900（message/external-body 外部引用部分）、docs/901（message/global 国际化嵌套部分）、docs/902（message/global-headers 国际化信头部分）：国际化完整嵌套与只回信头已成篇，但退信里承载状态字段本身的国际化类型此前只有 docs/902 与变更记录提及、没有成篇。结论先行：message/global-delivery-status 是 message/delivery-status 的国际化对应型，语法相同但三处不同——字符集为 UTF-8、各字段可含 UTF-8（Diagnostic-Code 亦可，宜用 i-default 语言）；非 ASCII 地址宜用 utf-8-address 形式，ORCPT 的 7 位编码形式应上转回该形式写入 Original-Recipient；新增可选 Localized-Diagnostic 字段，每例带语言标签、与 Diagnostic-Code 文本等价，各例语言标签不得重复。它预期是 multipart/report 的第二部分，无必填或可选参数；必须用 8bit 传输编码，经 7 位传输环境时可用 quoted-printable 或 base64。它不证明报价已送达、不证明买家已读、不单独构成退信终判，更不保证询盘成立。本站收到带该类型的退信时，先读人读部分，再以状态字段（Action、Status、Diagnostic-Code、Localized-Diagnostic、Original/Final-Recipient）定原因并核对收件人，信头或完整嵌套部分只作旁证；本站不主动生成该类型。本批（2026-12-10）只读核对互联网号码分配机构（IANA）message/global-delivery-status 登记模板全文 84 行与互联网工程任务组官方标准 RFC 6533 第 4.1、4.4、6.4 节要点。未登录账号、未改本站、未发信、未提交表单、未花钱、未联系任何人。目标层为被询盘进入报价，分支四获客渠道为主枝，分支五询盘成交承接退信判定，账号安全承接状态字段伪造与相似字符核对边界。

## 目标层与归类
- 知识树位置：分支四“获客渠道”为主枝。对应问题卡：`cards/problem-solution/message-global-delivery-status-misread.md`。
- 目标层：被询盘进入报价；该类型只登记为退信状态字段的 UTF-8 封装方式，不保证报价送达、买家已读、退信终判或询盘成立，现行判定看状态字段内容与实际收信实测。
- 归类：获客渠道、询盘成交、账号安全。
- 采用等级：已采用为本站“退信先读人读、状态字段定原因核收件人、信头只作旁证、不主动生成、带该类型不当终判、缺失不反推”判定线。本站各出口与收信是否见过该类型本批未盘点，不冒充已执行。

## 核心判断
- 语义分清：装的是退信状态字段，与 docs/901 装完整信件、docs/902 只回信头不同，也与普通状态部分 message/delivery-status 分工（后者 7 位）。判定线（本站推广）：看到该类型只说明“状态字段可带 UTF-8”，不说明报价送达或买家态度。
- 三处差异分清：UTF-8 字符集、非 ASCII 地址用 utf-8-address 且 ORCPT 上转、可选 Localized-Diagnostic 带语言标签且各例不重。判定线（本站推广）：本地化诊断只作读懂原因的辅助，终判仍看 Status 与 Diagnostic-Code 代码，不以译文措辞改判。
- 位置与等价处理分清：预期为 multipart/report 第二部分；处理 multipart/report 须把该类型当 message/delivery-status 等价处理，并预期六种新旧类型任意组合；信息无损时可用普通状态部分替代。判定线（本站推广）：不在第二部分或普通信里主动套该类型，先查生成方设置。
- 参数与编码分清：无必填或可选参数；必须 8bit，7 位环境可用 quoted-printable 或 base64。这与 docs/898、899、900 的编码限制不同，不可互相套用。判定线（本站推广）：编码合规只说明封装方式，不当状态真实证明。
- 客户端升级边界：旧格式客户端需升级才能解释新格式，新类型只是便于识别差异。判定线（本站推广）：本站邮箱显示为未知附件时先看原信结构与人读部分，不直接断定退信无效。
- 带该类型不当终判、缺失不反推：没有该类型是普通退信常态，ASCII 状态另有 message/delivery-status。判定线（本站推广）：缺失不作为退信不可信依据；带该类型也不作为退信真实、发信人已核实、报价已送达或买家已读依据。

## 常见误判与误伤
- 送达误判：退信里带该类型就断定报价已送达或买家已读。
- 终判误判：只看类型不断状态字段，或只看本地化译文定原因不看 Status 代码。
- 生成误判：在普通报价信里主动套该类型当更规范或提升送达。
- 位置误判：不在 multipart/report 第二部分也当标准退信状态部分。
- 编码套用误判：把 docs/898、899、900、901、902 的编码限制套到本类型，或反过来。
- 未知附件误判：邮箱显示未知附件就断定退信无效，不看原信结构。
- 地址误判：utf-8-address 与 ORCPT 上转差异对不上就断定原地址写错。
- 缺失反推：没有该类型就断定退信不可信、原信不存在需重发。

## 复查顺序
1. 出口分流：逐个出口分询盘确认、报价信、表单通知、人工跟进与收到的退信，列该类型的生成方与残留，普通信是否误套。
2. 结构实测：真见时是否位于 multipart/report 第二部分、状态字段是否完整，是否本可用 message/delivery-status 无损替代。
3. 字段实测：Action、Status、Diagnostic-Code、Localized-Diagnostic 语言标签是否各例不重，Original/Final-Recipient 是否为 utf-8-address。
4. 编码实测：是否 8bit，经 7 位环境时是否用了 quoted-printable 或 base64，是否误带参数。
5. 判定实测：退信原因是否以人读与状态代码为准、本地化诊断只作辅助，信头只核对收件人、主题与标识。
6. 误判实测：是否以该类型有无代替送达、已读、退信真实与发信人核对判定。

## 实现步骤
1. 输入材料：IANA message/global-delivery-status 登记模板、RFC 6533 第 4.1、4.4、6.4 节，docs/858、860、863、898、899、900、901、902，本站各出口与退信原信结构（未盘点）。目标层：被询盘进入报价。执行渠道：先盘各出口与退信该类型残留与生成方，改后用实际退信样本复核。
2. 处理层：分出口与退信 → 先读人读、状态字段定原因核收件人、信头只作旁证、不主动生成 → 三处差异与编码分清、相邻事项回相邻篇 → 带该类型不当终判、缺失不反推。
3. 验收证据：出口、结构、字段、编码、判定、误判六项实测记录。未实测前不宣称已验收。
4. 停用条件：当拿该类型当报价已送达、买家已读或退信终判证明，或缺失反推退信不可信时停用该结论，先回到国际化退信状态口径；官方定义或登记变化时更新本篇。

## 证据与边界
- 互联网号码分配机构官方登记模板 message/global-delivery-status（2026-12-10 读回全文 84 行，模板由 RFC 6533 更新）：类型 message、子类型 global-delivery-status，无必填或可选参数；含 UTF-8 退信属性，必须用 8bit，经 7 位传输环境可用 quoted-printable 或 base64；功能类似 message/delivery-status，旧客户端需升级解释；发布规范 RFC 6533，应用方为支持退信生成或解析的 SMTP 服务器与邮件客户端，建议扩展名 .u8dsn，用途 COMMON，预期为 multipart/report 第二部分。
- 互联网工程任务组官方标准 RFC 6533《Internationalized Delivery Status and Disposition Notifications》（2012 年 2 月，标准轨道）第 4.1、4.4、6.4 节要点：语法同 message/delivery-status 三处修改——UTF-8 字符集且 Diagnostic-Code 可含 UTF-8 宜 i-default、非 ASCII 地址宜 utf-8-address 且 ORCPT 形式上转写入 Original-Recipient、新增可选 Localized-Diagnostic 带语言标签且各例不重；处理 multipart/report 须等价处理六种任意组合，无损时可用普通状态部分。
- 口径并列：官方为国际化退信状态封装与报告等价处理语义，本站 B2B 把判定落到“先读人读、状态字段定原因核收件人、本地化诊断只作辅助、信头只作旁证、不主动生成、带该类型不当终判、缺失不反推”为本站推广，不作报价送达、买家已读、退信终判或询盘保证。第三方“套国际化状态部分提升海外送达”等说法本批未回官方核实，只作候选未采用；各邮箱对该类型的实际呈现未逐一核实。微信、小红书、知乎等平台本批未进入原文，未核实不写成没有内容。
- 本站数据：docs/858 登记 MIME-Version 与 Content-Type，docs/860 登记 multipart 结构，docs/863 登记 Content-Disposition 与文件名，docs/898 登记 message/rfc822，docs/899 登记 message/partial，docs/900 登记 message/external-body，docs/901 登记 message/global，docs/902 登记 message/global-headers；本批未盘点本站各出口与退信该类型存在与生成现状，不写成有或没有，也不写成已验收。
- 未核实：本站各出口与退信该类型存在与生成方、外部收信呈现、各邮箱对该类型的实际行为。未核实内容不写成没有，也不写成已验收。

## 实现记录
- 目标层：被询盘进入报价。
- 输入材料：IANA message/global-delivery-status 登记模板、RFC 6533 第 4.1、4.4、6.4 节，docs/858、860、863、898、899、900、901、902、本站现状（未盘点）。
- 验收证据：出口、结构、字段、编码、判定、误判六项判定线已登记；本站现状未实测，未完成前不宣称已验收。
- 停用条件：见实现步骤第 4 条。
- 应用对账（2026-12-10）：此前为未应用候选（本站现状未盘点、未实测、无承接清单）；本轮已落入邮件结构分流核对单对应节（收到退信、回执、反馈报告、转发嵌套或陌生邮件结构时按触发情形使用，只定读信与判定顺序，不自动动作）。首个真实样本按单处理并回写线程记录后才记已实测，未处理前不宣称已验收；同类冷门邮件结构主题停写，新类型只在核对单加一行。
