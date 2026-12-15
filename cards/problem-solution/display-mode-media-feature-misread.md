# 把 display-mode 为 standalone 当买家已安装应用、清单请求值当实际模式，或全屏下靠浏览器导航找询价入口误判

## 问题点
显示模式信号（display-mode）此前在本库未成篇，容易误判成：standalone 就是买家已安装应用、清单里请求的模式就是实际呈现，或独立与全屏下仍可靠浏览器后退与地址栏找询价入口。官方口径（MDN 官方 display-mode 页全文 112 行与清单 display 成员页全文 127 行，2026-12-10 只读读回，未登录未改本站未花钱）：六值 browser／fullscreen／minimal-ui／picture-in-picture／standalone／window-controls-overlay、媒体特性反映实际模式而非清单请求、不支持时按 fullscreen → standalone → minimal-ui → browser 回退、清单全屏与元素全屏是两回事、值适用于顶层与子上下文、Baseline Widely available。影响层：被点击 → 被询盘进入报价；判断数据：无浏览器导航时站内返回与询价入口是否可达、判定是否看实际命中、是否拿信号给买家分层。

## 根因候选
- standalone 当已安装：呈现像独立应用登记成安装与意向证据。
- 请求值当实际值：忽略回退链，按清单值验收。
- 靠浏览器导航：独立或全屏下藏站内返回与目录。
- minimal-ui 假设控件：以为后退刷新必留。
- 全屏元素为空误判：清单全屏当没全屏。

## 解决方法
默认版先站得住；standalone／fullscreen 自备站内导航与询价入口；minimal-ui 不假设控件；判定看实际命中不看请求值；不以信号给买家分层。详细流程见 docs/812，脚本可用性见 docs/811，索引色表见 docs/810。

## 验收证据
默认版、standalone、fullscreen、minimal-ui、回退、子上下文六项实测记录完成；判定只落在被点击与被询盘层，不把显示模式判定写成点击或询盘保证。

详细流程见 `docs/812-display-mode-media-feature-b2b-boundaries.md`，脚本可用性见 `docs/811`，索引色表见 `docs/810`。
