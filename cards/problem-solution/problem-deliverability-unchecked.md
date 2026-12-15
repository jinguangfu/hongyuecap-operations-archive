# 发信前不知道发信域名健不健康，DKIM 选择器不会查

## 问题点

发信前不知道发信域名健不健康：SPF、DKIM、DMARC 三样缺哪样心里没数；DKIM 不知道选择器就查不到，查不到又不敢写没有；DMARC 从 none 收到 quarantine 的路径也没有口径；带病首发事后才发现进垃圾箱。影响层：被询盘进入报价；判断数据：送达率体检表、四项查到与否。

## 根因候选

- 体检没有选择器清单：DKIM 只查一个选择器就下结论，查不到的那个选择器可能恰好就是服务商用的。
- DMARC 没有收紧路径：none 与 quarantine 之间没有步骤口径，收紧不敢动，不收紧又不合规。
- 体检不是发信前置项：首封发出去了才想起没体检，缺项没有待办。

## 解决方法

按 255 篇体检：MX + 服务商识别、SPF（`+all` 标警）、DMARC（先 `p=none` 再收紧到 quarantine）、DKIM 按顺序试 9 个常见选择器（google、default、selector1、selector2、s1、m1、k1、dkim、mail），公钥 `p=` 至少 8 个 base64 字符才算有效；查不到标“没查到”，不写“没有”；首封开发信前必跑，任一项缺失先记待办，不带病首发；DMARC 收紧与 Postmaster 注册待 Kaneko 定，未定前只查现状、不改 DNS。

## 验收证据

一份送达率体检表：SPF、DKIM（九选择器逐项）、DMARC、MX 四项各一行查到与否；缺失项有处置记录。

## 升级记录

2026-12-07：新增本卡。方法见 `docs/291-deliverability-dkim-selectors-dmarc-path.md`；并入草稿见 dsh-waimao-analysis-20261207.md 附录 B6，待 Kaneko 确认后安装。
