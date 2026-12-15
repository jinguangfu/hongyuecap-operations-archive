# 把 Content-Identifier 或 X400-Content-Identifier 当报价编号或内容指纹、与 Content-ID 混用，或缺失就断定版本不对误判

## 问题点
邮件 Content-Identifier 与 X400-Content-Identifier 头此前在本库未成篇，容易误判成：加 X400-Content-Identifier 就能给报价编号、两头同值即内容相同、缺失就说明版本不对。核对口径（RFC 4021 重点节 2.1.47、2.1.68，2026-12-10 只读，未登录未改本站未发信未花钱）：Content-Identifier 状态已废弃、后被 RFC 2156 改动以避免与 MIME 字段混淆；X400-Content-Identifier 为其改名版、RFC 2156 网关语境、不供一般使用；两者都只是标识信件内容的文本串。影响层：被询盘进入报价；判断数据：各出口原信两头存在与生成方、正文报价编号、台账记录、对方确认记录、外部展示实测。

## 根因候选
- 编号误判：X400-Content-Identifier 当报价编号。
- 指纹误判：同值当内容相同、异值当内容被改。
- 废弃误判：继续发送 Content-Identifier，或把来信该头当版本证明。
- 混淆误判：与 Content-ID、Message-ID 混用。
- 缺失误判：缺失就断定报价无编号或版本不对。
- 可信误判：凭两头判断来信可信或版本已统一。

## 解决方法
编号写进正文并进台账，核版靠正文、附件与对方确认，Content-Identifier 已废弃不再发送、残留清除。详细流程见 docs/873，相邻分工见 docs/856、861、872。

## 验收证据
出口、残留、编号、核版、外部、误判六项实测记录完成；判定只落在被询盘层，不把两头写成唯一性、去重、核版、版本统一或询盘保证。

详细流程见 `docs/873-content-identifier-x400-content-identifier-b2b-boundaries.md`，相邻分工见 `docs/856`、`docs/861`、`docs/872`。
