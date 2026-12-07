# 导出受阻就编买家、遮蔽收货人当买家

## 问题点

提单平台一弹登录墙就想办法绕过去，绕不过就凭印象编几家买家交差；收货人一栏写着 To Order、银行名字，也照样当成买家开发——开发信发给了银行和货代。影响层：被询盘进入报价。

## 根因候选

- 绕墙：登录墙、验证码被当成要绕过的障碍，而不是停止信号。
- 编造：无数据时凭印象补买家行。
- 遮蔽当买家：To Order、银行、AMS 遮蔽收货人直接进评分。

## 解决方法

按 232 号执行：遇登录墙/验证码/免费额度上限即停爬，改手动导出 CSV/Excel 交接（source=user_export + 文件名 + 行数 + 导出日期）；遮蔽收货人打标 consignee_masked_or_to_order / possible_ams_confidentiality，走 Notify Party、发货人反查、关联名恢复路径；恢复不了只写“公开收货人被遮蔽”。

## 验收证据

一份导出交接记录：source=user_export + 文件名 + 行数 + 导出日期 + 解析后的去重/过检/评分/起草记录；遮蔽收货人标记表。

详细流程见 `docs/232-manual-export-handoff-consignee-masking.md`。

## 升级记录

2026-12-07：新增本卡。源自 ITch8/customs-data-skills customs-lead-sop Step 4c 与 customs-pitfalls Pitfall 3；本地此前无 To Order、银行收货人、AMS 保密的任何表述。
