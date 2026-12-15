
# 把 message/delivery-status 当买家已读证明、delayed 就断定退信失败，或缺失就断定送达误判

## 问题点
邮件 message/delivery-status 退信状态部分此前在本库未成篇（只有 docs/902、903 提及），容易被当成买家已读或送达的证明，delayed 也容易被误判为退信失败。核对口径（IANA message/delivery-status 登记模板全文 17 行与 RFC 3464 第 1、2、2.1–2.3 节，2026-12-10 只读，未登录未改本站未发信未花钱）：该部分预期位于 multipart/report 第二部分，分整封与逐收件人字段组，Action 五值（failed、delayed、delivered、relayed、expanded）与 Status 三段增强状态码合读，无可选参数、编码须 7bit。影响层：被询盘进入报价；判断数据：各出口与退信原信该部分残留与生成方、退信人读与逐收件人状态字段。

## 根因候选
- 已读误判：delivered 断定买家已读报价。
- 延迟误判：delayed 断定退信失败，立刻换地址重发。
- 转交误判：relayed、expanded 断定最终收件人已收到。
- 全组误判：多收件人只看第一组字段判全组结果。
- 单码误判：只看 Status 不合读 Action，分不清仍重试与已放弃。
- 诊断误判：只看 Diagnostic-Code 措辞定原因。
- 编码套用误判：把 docs/903 的 8bit 要求互相套用。
- 缺失反推：无该部分断定已送达或退信不可信。

## 解决方法
退信先读人读部分，逐收件人以 Action 与 Status 合读定结果，Diagnostic-Code 只作旁证；delayed 先看 Will-Retry-Until 与后续通知，delivered 不写成已读，relayed／expanded 不写成最终送达；本站不主动生成该部分，类型回 docs/858、multipart 结构回 docs/860、附件处置回 docs/863、普通嵌套回 docs/898、分片回 docs/899、外部引用回 docs/900、国际化完整嵌套回 docs/901、国际化信头回 docs/902、国际化退信状态回 docs/903，带该部分不当终判、缺失不反推。详细流程见 docs/904，相邻分工见 docs/858、860、863、898、899、900、901、902、903。

## 验收证据
出口、结构、字段、判定、编码、误判六项实测记录完成；判定只落在被询盘层，不把该部分写成报价送达、买家已读、退信终判或询盘保证。

详细流程见 `docs/904-message-delivery-status-b2b-boundaries.md`，相邻分工见 `docs/858`、`docs/860`、`docs/863`、`docs/898`、`docs/899`、`docs/900`、`docs/901`、`docs/902`、`docs/903`。
