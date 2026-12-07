# 跨渠道对话上下文丢失、冲突自动覆盖

## 问题点

同一个客户邮件和 WhatsApp 各说各的：邮件里谈 500 件，WhatsApp 里说 300 件，最后按哪边报价都不知道；两家同名公司被并成一家，报价发错了人。影响层：被询盘进入报价。

## 根因候选

- 无归属规则：只凭公司名合并客户，同名公司并错。
- 冲突自动覆盖：新消息直接覆盖旧数量/价格，无复核。
- 无跨渠道读取：报价前不看另一渠道的草稿与未决问题。
- 日志存全文：原始消息被改写或复制后失去原样。

## 解决方法

按 237 号执行：Conversation / Message / Trade Case 三层模型；归属置信度 high / medium / unassigned，多可能 Case 人工确认；跨渠道先读 Draft、Quote、Open Questions、Next Action；数量/交期/价格冲突进复核、不自动覆盖；原始消息不可变，日志只存引用 ID。

## 验收证据

一份跨渠道归属记录：每条消息附 Case、渠道、归属置信度、冲突复核记录；日志只存引用 ID 不存全文。

详细流程见 `docs/237-cross-channel-conversation-context.md`。

## 升级记录

2026-12-07：新增本卡。源自 ITch8/customs-data-skills conversation-context；本地 conversation-review 无归属与跨渠道冲突规则。
