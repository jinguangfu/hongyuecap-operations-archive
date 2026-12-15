# SEO 插件 IndexNow 提交行为被误读

## 问题点
四家 SEO 插件的 IndexNow 提交行为容易被混读：Yoast 免费版被当成有 IndexNow；AIOSEO 免费版被当成有 IndexNow；Rank Math 的 Instant Indexing 被当成谷歌收录；两个提交者并行被当成双保险；Yoast 与 AIOSEO 没有官方提交记录被当成没提交；提交成功被读成已收录。影响层：被收录 → 被展示；判断数据：插件记录（是哪一家、版本、免费还是付费、开关状态）、触发与拦截实测记录、提交记录、必应站长工具 IndexNow 活动记录。

## 根因候选
- 免费付费分界不清：Yoast 只有 Premium 才有，AIOSEO 只有 Basic 档起，Rank Math 与 SEOPress 免费版就有；不查档位就默认有。
- 模块没启用就默认在发：Rank Math 须启用 Instant Indexing 模块，SEOPress 须启用功能并勾选自动提交。
- 重复提交：官方 IndexNow 插件与 SEO 插件的 IndexNow 功能同时开着，两把密钥重复通知；SEOPress 后台已有同类插件提醒。
- 名字陷阱：Rank Math 的 Instant Indexing 走 IndexNow，谷歌 Indexing API 是另一个独立插件。
- 记录有无当成发没发：Yoast 与 AIOSEO 官方文档未写提交记录，没记录可查不等于没提交，去必应站长工具看活动。
- 提交成功读成已收录：收录取决于各搜索引擎规则，另查 URL 检查。
- 只为 IndexNow 换插件或付费升级：四家最终向同一个通用入口发通知，提交效果没有档次差别，换插件的迁移风险大于收益。

## 解决方法
先查本站 SEO 插件是哪一家、免费还是付费、IndexNow 开没开，只留一个提交者；已付费 Yoast Premium 用它自带的，Yoast 免费版加装官方 Microsoft IndexNow 插件，不只为 IndexNow 换插件或升级；再按四家对照表逐项记录触发、拦截、手动提交、记录与密钥现状，官方未写的记未核实；再用新建更新删除各一次测触发、抽 noindex 页测拦截；提交记录只记各家自己发出的，完整活动去必应站长工具；收录去 URL 检查。验收时四家分界、触发、拦截、记录、密钥、二选一判定均已登记，判定只落在被收录 → 被展示一层。

## 验收证据
定义、触发、拦截、记录、密钥、二选一判定均按 `docs/341` 登记；官方未写项未编造；第三方价格与安装量数字未采用。

详细流程见 `docs/341-seo-plugin-indexnow-submission-reading-boundaries.md`，官方 IndexNow 插件见 `docs/340-wordpress-indexnow-plugin-reading-boundaries.md`，IndexNow 协议见 `docs/339-bing-indexnow-reading-boundaries.md`，URL 检查见 `docs/334-bing-url-inspection-reading-boundaries.md`。

## 升级记录
2026-12-08（持续研究第一百五十七批）：四家官方文档页全文读回（Yoast 发布文章 2022-06-28 发布、2025-07-01 更新；Rank Math 知识库 2022-01-25 发布、2023-09-26 更新；AIOSEO 文档页最后更新 2026-08-14；SEOPress 官方指南），免费付费分界、触发范围、拦截口径、提交记录与密钥管理分开定稿，只留一个提交者与本站三档二选一判定定稿。仍未核实：本站 Yoast 免费还是付费、是否已有提交者在发布、四家现行版本号。
