# 把 Latest-Delivery-Time 当最晚送达保证、Originator-Return-Address 当退信或回复去向，或缺失就反推无时限无回退误判

## 问题点
邮件 Latest-Delivery-Time 与 Originator-Return-Address 头此前在本库未成篇，容易误判成：加 Latest-Delivery-Time 就保证最晚某时送达、Originator-Return-Address 决定退信或回复去向、没有两头就是无时限无回退。核对口径（RFC 4021 重点节 2.1.66、2.1.67，2026-12-10 只读，未登录未改本站未发信未花钱）：两头均为 RFC 2156 网关语境、不供一般使用，前者只是请求的最晚投递时刻且基础设施不据此行动，后者只是发信人回退地址记录。影响层：被询盘进入报价；判断数据：各出口原信两头存在与生成方、正文时限写法、与 From、Reply-To、Return-Path 对账、外部送达与退信实测。

## 根因候选
- 保证误判：Latest-Delivery-Time 当最晚送达保证。
- 过期误判：指望过期自动退信、报警或撤回。
- 去向误判：Originator-Return-Address 当退信或回复去向。
- 自填误判：发信自填两头冒充承诺或官方地址。
- 缺失误判：没有两头就断定无时限、无回退或不可信。
- 可信误判：凭两头时刻或地址判断来信可信或欺诈。

## 解决方法
时限写正文并靠发送时机与跟进管理，退信去向回信封与 Return-Path，回复去向回 Reply-To，两头不主动生成、缺失不反推。详细流程见 docs/869，相邻分工见 docs/853、855、868。

## 验收证据
出口、残留、时限、去向、外部、误判六项实测记录完成；判定只落在被询盘层，不把两头写成按时送达、过期退信、退信去向、回复、打开或询盘保证。

详细流程见 `docs/869-latest-delivery-time-originator-return-address-b2b-boundaries.md`，相邻分工见 `docs/853`、`docs/855`、`docs/868`。
