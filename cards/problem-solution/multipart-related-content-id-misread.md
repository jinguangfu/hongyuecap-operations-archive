# 把内嵌图只写 cid 却不带图片部分、Content-ID 两边对不上，或拿 related 装独立附件误判

## 问题点
multipart/related 与 Content-ID 此前在本库未成篇（docs/860 只登记 mixed 与 alternative 并把 related 留待后续），容易误判成：HTML 里写了 cid 引用图就会显示、图片部分带不带无所谓、related 与 mixed 装什么都一样。核对口径（互联网工程任务组官方标准 RFC 2387 与 RFC 2392，均为 1998 年 8 月标准轨道，官方页全文 925 行与 422 行，2026-12-10 只读，未登录未改本站未发信未花钱）：related 装彼此引用、单独拆开显示不完整的复合对象；type 必填且须与根部分类型一致，不一致行为未定义；start 以 Content-ID 定根、缺省第一部分为根；cid 引用去掉前缀套尖括号即对应 Content-ID，两边逐字对账；Content-ID 必须全局唯一；认识 related 的客户端忽略内部 Content-Disposition 类型。影响层：被询盘进入报价；判断数据：各出口原信 related 结构、cid 引用与 Content-ID 对账。

## 根因候选
- 只写引用误判：正文写 cid，图片部分没随信发出。
- 对账误判：cid 与 Content-ID 差字符或尖括号写错边。
- 根误判：type 与根不一致，或图片排第一又无 start。
- 复用误判：多图共用写死的 Content-ID，只显一张或串图。
- 装错误判：独立报价附件塞进 related，附件形态消失。

## 解决方法
related 只装 HTML 正文加它引用的图片，独立附件走 mixed；type 与根部分类型一致，正文放第一或 start 明确指向正文；正文每个 cid 与图片部分 Content-ID 逐字对账、尖括号只在头里；被引用图片全部随信带齐、类型编码自带写对；Content-ID 逐图唯一生成不写死、不塞内部信息；裂图按带齐、对账、type、根顺序、类型编码五项顺序查生成端，不先怪买家邮箱。详细流程见 docs/861，相邻分工见 docs/858、859、860。

## 验收证据
出口、引用对账、带齐、根、唯一、外部六项实测记录完成；判定只落在被询盘层，不把该结构写成送达、阅读、回复或询盘保证。

详细流程见 `docs/861-multipart-related-content-id-b2b-boundaries.md`，相邻分工见 `docs/858`、`docs/859`、`docs/860`。
