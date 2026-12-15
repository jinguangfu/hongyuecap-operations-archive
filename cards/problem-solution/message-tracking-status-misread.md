# 把 message/tracking-status 的 delivered 当买家已读、delayed 当退信、opaque 或无回应就断定没收到误判

## 问题点
邮件 message/tracking-status 追踪状态部分此前在本库没有成篇，容易把 delivered 当买家已读同意、delayed 当退信失败、transferred／relayed 当最终送达、opaque 或无回应断定没收到而重复发送，或按 multipart/report 报告容器分流误读。核对口径（RFC 3886 全文 800 行，2026-12-10 只读，未登录未改本站未发信未花钱）：追踪是无 DSN／MDN 回执时最后手段的按请求查询，只定义状态格式；回应正文是 multipart/related 不是报告容器；delivered 不表示已读，delayed 是在队列等投递，opaque 是可能见过也可能没见过；恶意服务器可返回虚假信息，转发与列表地址受保密保护。影响层：被询盘进入报价；判断数据：本站邮箱追踪支持、收到的回应容器与逐收件人 Action／Status。

## 根因候选
- 已读误判：delivered 断定买家已读、同意报价。
- 退信误判：delayed 断定退信失败、地址无效。
- 终判误判：transferred／relayed／expanded 断定最终送达本人。
- 没收到误判：opaque 或无回应断定没收到、重复发送。
- 容器误判：按 report-type 分流，或多部分合并成一个结论。
- 保密误判：猜测或追问转发地址与列表成员。

## 解决方法
先认 multipart/related 容器与来源，用逐信字段对回原信，再逐收件人合读 Action 与 Status；delivered 不当已读、delayed 不当退信、opaque 不当没收到、缺失不反推；未核来源不自动改跟进。详细流程见 docs/910，相邻分工见 docs/904、905、908、909。

## 验收证据
来源、容器、对信、逐收件人、语义、误判六项实测记录完成；判定只落在被询盘层，不把该部分写成报价送达、买家已读、同意报价或询盘保证。

详细流程见 `docs/910-message-tracking-status-b2b-boundaries.md`，相邻分工见 `docs/904`、`docs/905`、`docs/908`、`docs/909`。
