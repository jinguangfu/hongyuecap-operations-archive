# LinkedIn 直搜结果太杂筛不到采购决策人

## 问题点

在 LinkedIn 上找帽子买家，关键词直搜结果太杂：招人的、卖设备的、同行销售全混在一起；逐条翻等于大海捞针，筛不到采购决策人。影响层：被询盘进入报价。

## 根因候选

- 只用单个关键词直搜，无布尔组合、无职位与公司限定。
- 无种子扩展：没有从最精准的一条结果扩到同类公司与同类职位。
- 搜索结果只看标题，不做官网/公司页交叉验证，候选人身份存疑。

## 解决方法

用布尔语法拼 LinkedIn 人物搜索链接：`AND`、`OR`、`NOT`、双引号精确短语、括号分组，字段限定 `title:`、`company:`；例：`title:(buyer OR "purchasing manager" OR "sourcing manager") AND (cap OR hat OR headwear) NOT recruiter`。生成器只出链接，浏览器手动打开、手动翻结果；每条用官网/公司页交叉验证；只记公开业务联系方式，不猜邮箱；无结果先放宽词、再换圈层，不放宽筛选标准凑数；遇登录墙/验证即停。

## 验收证据

一条可复用的布尔搜索链接 + 逐条核对后的候选人清单（每人附官网或公开页面交叉证据与核对日期）。

详细流程见 `docs/301-linkedin-boolean-search-generator.md`。

## 升级记录

2026-12-07：新增本卡。源自 iguoxing/linkedin-b2b-toolkit 布尔搜索生成器；并入 prospecting 技能草稿，待 Kaneko 确认后才装。
