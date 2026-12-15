# 把 scripting 为 enabled 当本站脚本已跑通、none 就藏规格与询价入口，或拿它测第三方组件误判

## 问题点
脚本可用性信号（scripting）此前在本库未成篇，容易误判成：enabled 就是本站脚本已下载执行没报错、none 就该藏内容只留启用提示，或拿它判断第三方聊天、统计、验证码是否在场。官方口径（MDN 官方 scripting 页全文 87 行与 CSS 工作组官方《Media Queries Level 5》第 9 节第 3044–3168 行，2026-12-10 只读读回，未登录未改本站未花钱）：三值 none／initial-only／enabled、按同域脚本是否可跑判定、不做逐脚本细粒度检测、部分扩展拦截时可能不如预期、Baseline Widely available。影响层：被点击 → 被询盘进入报价；判断数据：无脚本时帽款信息与询价入口是否还在、表单提交是否另行实测、第三方组件是否逐个测。

## 根因候选
- enabled 当跑通：可用性登记成本站脚本成败。
- none 藏内容：禁用脚本藏规格、色卡与入口。
- initial-only 当 enabled：加载后不可交互当可用。
- 测第三方组件：同域可跑误判第三方在场。
- 依赖命中显示：扩展拦截或不支持时丢内容。

## 解决方法
默认版先站得住；none 收脚本控件不藏内容；initial-only 给静态替代；enabled 只做增强、表单另行实测；第三方逐个测。详细流程见 docs/811，索引色表见 docs/810，减少动态见 docs/807。

## 验收证据
默认版、none、enabled、initial-only、扩展拦截、第三方六项实测记录完成；判定只落在被点击与被询盘层，不把脚本判定写成点击或询盘保证。

详细流程见 `docs/811-scripting-media-feature-b2b-boundaries.md`，索引色表见 `docs/810`，减少动态见 `docs/807`。
