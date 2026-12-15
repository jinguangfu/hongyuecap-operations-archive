# 把 message/disposition-notification 的 displayed 当买家读懂同意、deleted 当拒绝报价，或没回执就断定没看误判

## 问题点
邮件 message/disposition-notification 处置通知部分此前在本库未成篇（docs/851 只管请求头），容易把 displayed 当买家读懂同意、deleted 当拒绝、没回执当没看。核对口径（IANA message/disposition-notification 登记模板全文 84 行与 RFC 8098 第 3、3.1、3.2 节，2026-12-10 只读，未登录未改本站未发信未花钱）：该部分预期位于 multipart/report 第二部分，一份只报一封信一个收件人，Final-Recipient 与 Disposition 必填，处置类型只有 displayed、dispatched、processed、deleted 四种，无参数、编码须 7bit。影响层：被询盘进入报价；判断数据：各出口与收信原信该部分残留与生成方、处置通知人读与字段内容。

## 根因候选
- 读懂误判：displayed 断定买家读懂并同意报价。
- 拒绝误判：deleted 断定买家拒绝、关掉跟进。
- 转交误判：dispatched、processed 断定买家本人已看。
- 自动误判：不看 automatic-action 模式，写成亲手打开。
- 串信误判：不对 Original-Message-ID 与 Final-Recipient 就挂跟进记录。
- 类型扩充误判：把 denied、failed 当标准处置类型。
- 缺失反推：没回执断定没看，立刻催促或重发。

## 解决方法
处置通知先读人读部分，以 Final-Recipient 与 Original-Message-ID 对回原信，四种处置类型与动作、发送模式合读；displayed 只记显示过，deleted 不记拒绝，dispatched／processed 不记本人已看；本站不主动生成该部分，请求头回 docs/851、类型回 docs/858、multipart 结构回 docs/860、退信状态回 docs/904，带该部分不当终判、缺失不反推。详细流程见 docs/905，相邻分工见 docs/851、858、860、904。

## 验收证据
出口、结构、字段、判定、编码、误判六项实测记录完成；判定只落在被询盘层，不把该部分写成买家阅读、理解、同意或询盘保证。

详细流程见 `docs/905-message-disposition-notification-b2b-boundaries.md`，相邻分工见 `docs/851`、`docs/858`、`docs/860`、`docs/904`。
