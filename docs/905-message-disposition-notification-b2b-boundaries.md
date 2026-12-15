# 邮件 message/disposition-notification 处置通知部分的 B2B 边界：displayed 只说明显示过，不当买家读懂或同意报价

承接 docs/851（Disposition-Notification-To 已读回执请求头）、docs/858（MIME-Version 与 Content-Type）、docs/860（multipart 结构）、docs/904（message/delivery-status 退信状态部分）：851 管"我方能否请求回执"，904 管"投递成败的机器可读状态"，本篇补回执真正回来时那一部分的读法——此前只有请求头成篇，处置通知的机器可读部分没有本库口径。结论先行：message/disposition-notification 是处置通知里机器可读的部分，预期位于 multipart/report 的第二部分，外层 report-type 写 disposition-notification；第一部分是人读说明，第三部分可选回传原信或其信头。它只描述一封信对一个收件人的处置。必填字段只有 Final-Recipient 与 Disposition；Reporting-UA、MDN-Gateway、Original-Recipient、Original-Message-ID、Error 与扩展字段按条件出现。Disposition 由动作模式、发送模式与处置类型三段组成，处置类型只有四种：displayed、dispatched、processed、deleted。本站判定：displayed 只说明内容被显示给读邮箱的人，不保证已读或读懂，更不当同意报价；dispatched、processed 说明转交或规则处理、买家未必看过；deleted 说明已删除、买家可能看过也可能没看、还可能恢复；没收到处置通知不当买家没看（对方可静默忽略请求，见 docs/851）。本批（2026-12-10）只读核对互联网号码分配机构（IANA）message/disposition-notification 登记模板全文 84 行与互联网工程任务组官方标准 RFC 8098 第 3、3.1、3.2 节要点。未登录账号、未改本站、未发信、未提交表单、未花钱、未联系任何人。目标层为被询盘进入报价，分支四获客渠道为主枝，分支五询盘成交承接报价跟进判断，账号安全承接回执伪造与隐私边界。

## 目标层与归类
- 知识树位置：分支四"获客渠道"为主枝。对应问题卡：`cards/problem-solution/message-disposition-notification-misread.md`。
- 目标层：被询盘进入报价；该部分只登记为处置结果的机器可读字段，不保证买家阅读、理解、同意报价或询盘成立，现行判定看字段内容与买家实际回复。
- 归类：获客渠道、询盘成交、账号安全。
- 采用等级：已采用为本站"先读人读、Final-Recipient 与 Original-Message-ID 对回原信、四种处置类型分开读、displayed 不当读懂同意、deleted 不当拒绝、缺失不反推未读"判定线。本站各出口与收信是否见过该部分本批未盘点，不冒充已执行；是否给某类信开回执请求仍归 docs/851 与 Kaneko 定。

## 核心判断
- 位置分清：预期为 multipart/report 第二部分，外层 report-type 为 disposition-notification；一份处置通知只报一封信、一个收件人，多位收件人各一份。判定线（本站推广）：不在第二部分或外层类型对不上时，先查生成方，不直接当标准处置通知部分。
- 与退信状态分清：docs/904 的 message/delivery-status 报投递成败，本篇报投递成功之后的处置；两者 report-type 不同、字段不同。判定线（本站推广）：退信判定回 904，跟进判断读本篇，不互相替代。
- 必填分清：Final-Recipient 与 Disposition 必填；Original-Message-ID 在原信有 Message-ID 时必填，用来对回原信；Original-Recipient 只在原信带该头或可靠可得时出现。判定线（本站推广）：对不上原信编号或收件人的处置通知不挂到该报价跟进记录上。
- 四种处置分清：displayed 为已显示（不保证读或懂）；dispatched 为已转交（打印、传真、转发等，未必先显示）；processed 为规则或服务器处理（未显示，可能没有真人）；deleted 为已删除（可能看过、可能没看、可能恢复）。判定线（本站推广）：只有 displayed 可记"显示过"，其余三种不记已读，deleted 不记拒绝。
- 模式合读：动作模式分 manual-action 与 automatic-action，发送模式分 MDN-sent-manually 与 MDN-sent-automatically，两段都必填且各选一。判定线（本站推广）：automatic-action 的 displayed 也可能来自规则或自动配置，不当买家本人亲手打开的铁证，跟进措辞不写"你已看过报价"。
- 修饰与错误分清：处置修饰可带 error，Error 字段补文本说明；未知修饰可被静默忽略且不得回错误信。判定线（本站推广）：带 error 先读 Error 文本，不把修饰当第五种处置类型。
- 参数与编码分清：登记模板写无必填、无可选参数，内容为 US-ASCII 文本、编码须 7bit；非 ASCII 文本需求指向国际化对应型 message/global-disposition-notification。判定线（本站推广）：编码合规只说明封装方式，不当回执真实证明；回执可伪造，见账号安全边界。
- 缺失不反推：对方可静默忽略请求、默认不发回执（docs/851），没收到处置通知什么也证明不了。判定线（本站推广）：缺失不当未读证明，不据此催促或换地址重发。

## 常见误判与误伤
- 读懂误判：displayed 就断定买家读懂并同意报价条款。
- 拒绝误判：deleted 就断定买家拒绝报价、关掉跟进。
- 转交误判：dispatched、processed 就断定买家本人已看。
- 自动误判：automatic-action 不看模式，写成买家亲手打开。
- 串信误判：不对 Original-Message-ID 与 Final-Recipient，把回执挂到另一封报价信。
- 类型扩充误判：把第三方说法里的 denied、failed 当标准处置类型（官方只有四种，error 是修饰）。
- 缺失反推：没回执就断定没看、立刻催促或重发。

## 复查顺序
1. 出口分流：逐个出口分询盘确认、报价信、表单通知、人工跟进与收到的处置通知，列该部分的生成方与残留，普通信是否误套。
2. 结构实测：真见时是否位于 multipart/report 第二部分、外层 report-type 是否为 disposition-notification，是否一封信一个收件人。
3. 字段实测：Final-Recipient、Disposition 两项必填是否齐全，Original-Message-ID 是否对回原信。
4. 判定实测：四种处置是否分开读，displayed 是否未被写成读懂同意，deleted 是否未被写成拒绝，模式两段是否合读。
5. 编码实测：是否 7bit、是否误带参数，与国际化对应型是否分开。
6. 误判实测：是否以该部分有无代替阅读、理解、同意与发信人核对判定。

## 实现步骤
1. 输入材料：IANA message/disposition-notification 登记模板、RFC 8098 第 3、3.1、3.2 节，docs/851、858、860、904，本站各出口与处置通知原信结构（未盘点）。目标层：被询盘进入报价。执行渠道：先盘各出口与收信该部分残留与生成方，改后用实际处置通知样本复核。
2. 处理层：分出口与处置通知 → 先读人读、对回原信、四种处置与模式合读、不主动生成 → 相邻事项回相邻篇 → 带该部分不当终判、缺失不反推。
3. 验收证据：出口、结构、字段、判定、编码、误判六项实测记录。未实测前不宣称已验收。
4. 停用条件：当拿 displayed 当读懂同意、deleted 当拒绝、dispatched／processed 当本人已看，或缺失反推未读时停用该结论，先回到处置通知口径；官方定义或登记变化时更新本篇。

## 证据与边界
- 互联网号码分配机构官方登记模板 message/disposition-notification（2026-12-10 读回全文 84 行，依据 RFC 8098）：类型 message、子类型 disposition-notification，无必填与可选参数；编码须用 7bit 以保非 MIME 邮件阅读器可读，内容为 US-ASCII 文本；安全考虑见 RFC 8098 第 6 节；媒体类型登记表（2026-12-02 更新）该行引用 RFC 8098。
- 互联网工程任务组官方标准 RFC 8098《Message Disposition Notification》（2017 年 2 月，标准轨道，STD 85）第 3、3.1、3.2 节要点：处置通知为 multipart/report、report-type 为 disposition-notification，一份只报一封信一个收件人；该部分字段中 Final-Recipient 与 Disposition 必填，Disposition 含动作模式、发送模式与四种处置类型，displayed 不保证已读或读懂，deleted 后可能恢复，error 为修饰并配 Error 字段。
- 口径并列：第三方页面把处置类型列为六种（含 denied、failed）与官方四种口径冲突，以 RFC 8098 为准、第三方说法只作候选未采用。本站 B2B 把判定落到"先读人读、对回原信、四种处置分开读、displayed 不当读懂同意、deleted 不当拒绝、缺失不反推未读"为本站推广，不作买家阅读、理解、同意或询盘保证。回执可伪造、Reporting-UA 可泄露客户端信息，真实性与隐私边界回账号安全；各邮箱对该部分的实际呈现未逐一核实。微信、小红书、知乎等平台本批未进入原文，未核实不写成没有内容。
- 本站数据：docs/851 登记回执请求头，docs/858 登记 MIME-Version 与 Content-Type，docs/860 登记 multipart 结构，docs/904 登记退信状态部分；本批未盘点本站各出口与收信该部分存在与生成现状，不写成有或没有，也不写成已验收。
- 未核实：本站各出口与收信该部分存在与生成方、外部收信呈现、各邮箱对该部分的实际行为。未核实内容不写成没有，也不写成已验收。

## 实现记录
- 目标层：被询盘进入报价。
- 输入材料：IANA message/disposition-notification 登记模板、RFC 8098 第 3、3.1、3.2 节，docs/851、858、860、904、本站现状（未盘点）。
- 验收证据：出口、结构、字段、判定、编码、误判六项判定线已登记；本站现状未实测，未完成前不宣称已验收。
- 停用条件：见实现步骤第 4 条。
- 应用对账（2026-12-10）：此前为未应用候选（本站现状未盘点、未实测、无承接清单）；本轮已落入邮件结构分流核对单对应节（收到退信、回执、反馈报告、转发嵌套或陌生邮件结构时按触发情形使用，只定读信与判定顺序，不自动动作）。首个真实样本按单处理并回写线程记录后才记已实测，未处理前不宣称已验收；同类冷门邮件结构主题停写，新类型只在核对单加一行。
