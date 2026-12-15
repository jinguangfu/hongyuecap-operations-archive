# 知识图谱

```mermaid
graph TD
  G[客户主动发现网站] --> I[被收录]
  I --> S[被展示]
  S --> C[被点击]
  C --> Q[被询盘进入报价]
  T[技术健康与索引资格] --> I
  K[需求集群与页面意图] --> S
  A[独立板块写作] --> C
  E[案例证据与信任承接] --> Q
  B[B2B 页面承接结构] --> C
  B --> Q
  H[转化检查分类] --> R[询价流程验收]
  R --> Q
  M[询盘测量可信度] --> R
  M --> Q
  M --> D
  IMG[图片被发现与落地承接] --> I
  IMG --> S
  IMG --> C
  IMG --> T
  SD[结构化数据资格与可见内容一致性] --> S
  HL[多语言互指的完整规则与错误处置] --> I
  HL --> S
  PHL[多语言互指缺回指或代码错误导致语言版本对应被忽略] -.阻断.-> S
  SD --> C
  SD --> T
  GBR[GitHub B2B 独立站资料分析] --> I
  GBR --> S
  GBR --> C
  IMP[拆分后如何实现] --> I
  IMP --> Q
  IMP --> U
  BRP[B2B 独立站装修实操手册] --> S
  BRP --> C
  BRP --> Q
  SEOP[搜索运营实操流程] --> I
  SEOP --> S
  SEOP --> SD
  ACS[获客与转化实操流程] --> S
  ACS --> C
  ACS --> Q
  CRM[持续研究地图] --> I
  CRM --> Q
  CRM --> U
  CAN[重复页与规范网址一致性] --> I
  CAN --> S
  CAN --> T
  SM[站点地图只放规范网址与更新时间真实性] --> I
  SM --> CAN
  SM --> T
  PIR[站长后台页面索引报告状态分流与处理顺序] --> I
  PIR --> T
  PIR --> D
  PIR --> CAN
  PIR --> SM
  PERF[搜索效果报告的筛选、比较与行数边界] --> S
  PERF --> C
  PERF --> D
  PPERF[搜索效果报告合计被误读] -.阻断.-> S
  PPERF -.阻断.-> C
  LINKR[站长后台链接报告的读数边界] --> S
  LINKR --> C
  LINKR --> D
  PLINKR[链接报告样本被误读] -.阻断.-> S
  PLINKR -.阻断.-> C
  VIDR[站长后台视频报告的读数边界] --> I
  VIDR --> S
  VIDR --> D
  PVIDR[视频报告合计被误读] -.阻断.-> I
  PVIDR -.阻断.-> S
  VRR[视频富媒体结果报告的读数边界] --> I
  VRR --> S
  VRR --> D
  VRR --> VIDR
  PVRR[视频富媒体结果报告被误读] -.阻断.-> I
  PVRR -.阻断.-> S
  UNP[不可解析结构化数据报告的读数边界] --> I
  UNP --> S
  UNP --> D
  UNP --> VRR
  PUNP[不可解析结构化数据报告被误读] -.阻断.-> I
  PUNP -.阻断.-> S
  BCR[面包屑富媒体结果报告的读数边界] --> I
  BCR --> S
  BCR --> D
  BCR --> SD
  PBCR[面包屑富媒体结果报告被误读] -.阻断.-> I
  PBCR -.阻断.-> S
  FAQ[常见问题富媒体结果报告已停用与标记处置] --> I
  FAQ --> S
  FAQ --> D
  FAQ --> SD
  PFAQ[常见问题富媒体结果报告被误读] -.阻断.-> I
  PFAQ -.阻断.-> S
  MLR[商家展示与产品摘要富媒体结果报告的读数边界] --> I
  MLR --> S
  MLR --> D
  MLR --> SD
  PMLR[商家展示与产品摘要富媒体结果报告被误读] -.阻断.-> I
  PMLR -.阻断.-> S
  RVSR[评价摘要富媒体结果报告的读数边界] --> I
  RVSR --> S
  RVSR --> D
  RVSR --> SD
  RVSR --> MLR
  PRVSR[评价摘要富媒体结果报告被误读] -.阻断.-> I
  PRVSR -.阻断.-> S
  EVSR[事件富媒体结果报告的读数边界] --> I
  EVSR --> S
  EVSR --> D
  EVSR --> SD
  EVSR --> RVSR
  PEVSR[事件富媒体结果报告被误读] -.阻断.-> I
  PEVSR -.阻断.-> S
  DSR[数据集富媒体结果报告的读数边界] --> I
  DSR --> S
  DSR --> D
  DSR --> SD
  DSR --> EVSR
  PDSR[数据集富媒体结果报告被误读] -.阻断.-> I
  PDSR -.阻断.-> S
  MAR[手动处置报告的读数边界] --> I
  MAR --> S
  MAR --> D
  MAR --> SD
  MAR --> DSR
  PMAR[手动处置报告被误读] -.阻断.-> I
  PMAR -.阻断.-> S
  SEC[安全问题报告的读数边界] --> I
  SEC --> S
  SEC --> D
  SEC --> SD
  PSEC[安全问题报告被误读] -.阻断.-> I
  PSEC -.阻断.-> S
  DFR[讨论论坛富媒体结果报告的读数边界] --> I
  DFR --> S
  DFR --> D
  DFR --> SD
  PDFR[讨论论坛富媒体结果报告被误读] -.阻断.-> I
  PDFR -.阻断.-> S
  PROF[个人资料页富媒体结果报告的读数边界] --> I
  PROF --> S
  PROF --> D
  PROF --> SD
  PPROF[个人资料页富媒体结果报告被误读] -.阻断.-> I
  PPROF -.阻断.-> S
  QAP[问答富媒体结果报告的读数边界] --> I
  QAP --> S
  QAP --> D
  QAP --> SD
  PQAP[问答富媒体结果报告被误读] -.阻断.-> I
  PQAP -.阻断.-> S
  EQA[教育问答富媒体结果报告的读数边界] --> I
  EQA --> S
  EQA --> D
  EQA --> SD
  PEQA[教育问答富媒体结果报告被误读] -.阻断.-> I
  PEQA -.阻断.-> S
  HTL[酒店富媒体结果报告的读数边界] --> I
  HTL --> S
  HTL --> D
  HTL --> SD
  PHTL[酒店富媒体结果报告被误读] -.阻断.-> I
  PHTL -.阻断.-> S
  IMD[图片元数据富媒体结果报告的读数边界] --> I
  IMD --> S
  IMD --> D
  IMD --> SD
  PIMD[图片元数据富媒体结果报告被误读] -.阻断.-> I
  PIMD -.阻断.-> S
  JPR[职位发布富媒体结果报告的读数边界] --> I
  JPR --> S
  JPR --> D
  JPR --> SD
  PJPR[职位发布富媒体结果报告被误读] -.阻断.-> I
  PJPR -.阻断.-> S
  MS[数学求解富媒体结果报告的读数边界] --> I
  MS --> S
  MS --> D
  MS --> SD
  PMS[数学求解富媒体结果报告被误读] -.阻断.-> I
  PMS -.阻断.-> S
  PRAC[练习题富媒体结果报告的读数边界] --> I
  PRAC --> S
  PRAC --> D
  PRAC --> SD
  PPRAC[练习题富媒体结果报告被误读] -.阻断.-> I
  PPRAC -.阻断.-> S
  REC[食谱富媒体结果报告的读数边界] --> I
  REC --> S
  REC --> D
  REC --> SD
  PREC[食谱富媒体结果报告被误读] -.阻断.-> I
  PREC -.阻断.-> S
  SUB[订阅内容富媒体结果报告的读数边界] --> I
  SUB --> S
  SUB --> D
  SUB --> SD
  PSUB[订阅内容富媒体结果报告被误读] -.阻断.-> I
  PSUB -.阻断.-> S
  VAC[度假租赁富媒体结果报告的读数边界] --> I
  VAC --> S
  VAC --> D
  VAC --> SD
  PVAC[度假租赁富媒体结果报告被误读] -.阻断.-> I
  PVAC -.阻断.-> S
  HT[操作指南富媒体结果报告已停用与标记处置] --> I
  HT --> S
  HT --> D
  HT --> SD
  PHT[操作指南富媒体结果报告被误读] -.阻断.-> I
  PHT -.阻断.-> S
  RH[停用富媒体结果的历史数据保留边界] --> I
  RH --> S
  RH --> D
  RH --> SD
  PRH[停用富媒体结果历史数据被误读] -.阻断.-> I
  PRH -.阻断.-> S
  GSP[谷歌搜索结果页 FAQ 与操作指南呈现形态实测] --> I
  GSP --> S
  GSP --> D
  GSP --> SD
  PGSP[谷歌搜索结果页 FAQ 与操作指南呈现形态被误读] -.阻断.-> I
  PGSP -.阻断.-> S
  BSP[必应搜索结果页 FAQ 呈现形态实测] --> I
  BSP --> S
  BSP --> D
  BSP --> SD
  PBSP[必应搜索结果页 FAQ 呈现形态被误读] -.阻断.-> I
  PBSP -.阻断.-> S
  RMV[站长后台移除工具的读数边界] --> I
  RMV --> S
  RMV --> DEL
  RMV --> D
  PRMV[移除工具被误读] -.阻断.-> I
  PRMV -.阻断.-> S
  MSG[站长后台消息中心与通知的读数边界] --> I
  MSG --> S
  MSG --> MAR
  MSG --> SEC
  MSG --> D
  PMSG[消息中心与通知被误读] -.阻断.-> I
  PMSG -.阻断.-> S
  SMR[站长后台站点地图报告的读数边界] --> I
  SMR --> S
  SMR --> SM
  SMR --> PIR
  SMR --> D
  PSMR[站点地图报告被误读] -.阻断.-> I
  PSMR -.阻断.-> S
  MFI[移动优先索引与移动版等同性] --> I
  MFI --> S
  MFI --> SD
  MFI --> REN
  MFI --> D
  PMFI[移动版内容或标记少于桌面版导致收录与排名按移动版判定] -.阻断.-> I
  PMFI -.阻断.-> S
  MUR[移动端可用性报告已停用与替代检查] --> I
  MUR --> S
  MUR --> MFI
  MUR --> CWVR
  MUR --> D
  PMUR[还在找已停用的移动端可用性报告] -.阻断.-> I
  PMUR -.阻断.-> S
  BUI[必应站长工具 URL 检查的读数边界] --> I
  BUI --> S
  BUI --> BSP
  BUI --> PIR
  BUI --> D
  PBUI[必应站长工具 URL 检查被误读] -.阻断.-> I
  PBUI -.阻断.-> S
  BSPF[必应站长工具搜索效果报告的读数边界] --> S
  BSPF --> C
  BSPF --> BUI
  BSPF --> PERF
  BSPF --> D
  PBSPF[必应站长工具搜索效果报告被误读] -.阻断.-> S
  PBSPF -.阻断.-> C
  BBL[必应站长工具反向链接报告的读数边界] --> S
  BBL --> C
  BBL --> BUI
  BBL --> BLINK
  BBL --> D
  PBBL[必应站长工具反向链接报告被误读] -.阻断.-> S
  PBBL -.阻断.-> C
  BSM[必应站长工具站点地图报告的读数边界] --> I
  BSM --> S
  BSM --> SM
  BSM --> PIR
  BSM --> D
  PBSM[必应站长工具站点地图报告被误读] -.阻断.-> I
  PBSM -.阻断.-> S
  BUS[必应站长工具 URL 提交与 IndexNow 的读数边界] --> I
  BUS --> S
  BUS --> BUI
  BUS --> BSM
  BUS --> D
  PBUS[必应站长工具 URL 提交被误读] -.阻断.-> I
  PBUS -.阻断.-> S
  INW[必应 IndexNow 接入与读数边界] --> I
  INW --> S
  INW --> BUS
  INW --> BUI
  INW --> D
  PINW[必应 IndexNow 被误读] -.阻断.-> I
  PINW -.阻断.-> S
  WIP[WordPress IndexNow 插件的读数边界] --> I
  WIP --> S
  WIP --> INW
  WIP --> BUI
  WIP --> D
  PWIP[WordPress IndexNow 插件被误读] -.阻断.-> I
  PWIP -.阻断.-> S
  SPI[SEO 插件 IndexNow 提交行为的读数边界] --> I
  SPI --> S
  SPI --> WIP
  SPI --> INW
  SPI --> D
  PSPI[SEO 插件 IndexNow 提交行为被误读] -.阻断.-> I
  PSPI -.阻断.-> S
  KPS[关键词页加固与内链路径] --> I
  KPS --> S
  KPS --> C
  KPS --> KPP
  KPS --> ILINK
  KPS --> D
  PKPS[关键词页加固只改文字、不补内链路径] -.阻断.-> I
  PKPS -.阻断.-> S
  PKPS -.阻断.-> C
  KWC[关键词蚕食判定与处置] --> I
  KWC --> S
  KWC --> C
  KWC --> KPP
  KWC --> KPS
  KWC --> D
  PKWC[关键词蚕食只看页数、不看意图与实际展示] -.阻断.-> I
  PKWC -.阻断.-> S
  PKWC -.阻断.-> C
  TCL[词簇内链结构] --> I
  TCL --> S
  TCL --> C
  TCL --> KPP
  TCL --> KPS
  TCL --> ILINK
  TCL --> D
  PTCL[词簇只有页面、没有链接结构] -.阻断.-> I
  PTCL -.阻断.-> S
  PTCL -.阻断.-> C
  STG[第一批加固目标与链接图入站登记] --> I
  STG --> S
  STG --> C
  STG --> KPP
  STG --> KPS
  STG --> TCL
  STG --> ILINK
  STG --> D
  PSTG[加固目标未定、链接图未登记] -.阻断.-> I
  PSTG -.阻断.-> S
  PSTG -.阻断.-> C
  P11[页面索引报告状态被误判为全是故障] -.阻断.-> I
  P11 -.造成.-> P1
  P11 -.造成.-> P9
  CS[抓取统计与主机状态判读] --> I
  LOG[服务器日志与抓取统计对账和爬虫识别] --> CS
  LOG --> I
  P12[日志与抓取统计对不上被误判为数据损坏] -.阻断.-> I
  REN[渲染与资源加载完整性] --> I
  REN --> T
  REN --> PIR
  P13[浏览器正常但渲染后内容缺失] -.阻断.-> I
  P13 -.造成.-> P1
  ROB[抓取规则文件写作与资源放行边界] --> I
  ROB --> T
  ROB --> REN
  ROB --> PIR
  P14[抓取规则误屏蔽重要页或渲染资源] -.阻断.-> I
  P14 -.造成.-> P1
  P14 -.造成.-> P13
  NOI[禁止收录标记的生效条件与复查顺序] --> I
  NOI --> T
  NOI --> ROB
  NOI --> PIR
  P15[禁止收录标记未生效或误伤重要页] -.阻断.-> I
  P15 -.造成.-> P1
  P14 -.造成.-> P15
  RED[重定向状态码与跳转链对收录的影响] --> I
  RED --> T
  RED --> CAN
  RED --> PIR
  P16[重定向选错状态码或跳转链过长] -.阻断.-> I
  P16 -.造成.-> P1
  P16 -.造成.-> P9
  DEL[页面删除与不存在页处置] --> I
  DEL --> T
  DEL --> RED
  DEL --> PIR
  P17[页面已删除却成软错误页或重要页被误判删除] -.阻断.-> I
  P17 -.造成.-> P1
  P16 -.造成.-> P17
  SRV[服务器错误与限流状态码对收录的影响] --> I
  SRV --> T
  SRV --> CS
  SRV --> PIR
  P18[服务器错误持续未修或临时不可用信号用错] -.阻断.-> I
  P18 -.造成.-> P1
  P18 -.造成.-> PHOST
  ACC[访问拒绝与连接失败的收录处置] --> I
  ACC --> T
  ACC --> SRV
  ACC --> PIR
  P19[访问被拒绝或连接失败导致页面进不了索引] -.阻断.-> I
  P19 -.造成.-> P1
  P19 -.造成.-> PHOST
  CERT[加密连接证书错误对抓取的影响] --> I
  CERT --> T
  CERT --> CAN
  CERT --> ACC
  P20[证书无效导致加密页无法被抓取或被选为规范网址] -.阻断.-> I
  P20 -.造成.-> P1
  P20 -.造成.-> PHOST
  P20 -.造成.-> P9
  P21[加密页加载未加密资源导致代表网址被选成未加密版本或页面功能缺失] -.阻断.-> I
  P21 -.造成.-> P9
  P21 -.造成.-> P13
  P21 -.造成.-> P1
  ILINK[站内链接指向代表网址与孤立重要页发现] --> I
  ILINK --> T
  ILINK --> CAN
  ILINK --> SM
  ILINK --> PIR
  ILINK --> REN
  P22[重要页没有站内链接或链接指向非代表网址导致走不到] -.阻断.-> I
  P22 -.造成.-> P1
  P22 -.造成.-> P9
  P22 -.造成.-> P10
  PAGE[分页与增量加载的链接发现] --> I
  PAGE --> T
  PAGE --> ILINK
  PAGE --> CAN
  PAGE --> REN
  P23[分页链断裂或加载更多按钮导致深层条目走不到] -.阻断.-> I
  P23 -.造成.-> P1
  P23 -.造成.-> P22
  P23 -.造成.-> P9
  SRCH[站内搜索结果页与参数页的收录处置] --> I
  SRCH --> T
  SRCH --> CAN
  SRCH --> ROB
  SRCH --> NOI
  SRCH --> PAGE
  P24[站内搜索结果页与参数页被收录或治理误伤维护页] -.阻断.-> I
  P24 -.造成.-> P1
  P24 -.造成.-> P9
  P24 -.造成.-> P23
  TAG[标签页与自动归档页的收录处置] --> I
  TAG --> T
  TAG --> CAN
  TAG --> NOI
  TAG --> ILINK
  TAG --> PAGE
  P25[标签页与自动归档页被收录或维护分类页被误关] -.阻断.-> I
  P25 -.造成.-> P1
  P25 -.造成.-> P9
  P25 -.造成.-> PTDP
  STALL[新站卡顿的四步诊断与九十天复盘校准] --> I
  STALL --> S
  STALL --> C
  STALL --> ILINK
  STALL --> K
  STALL --> D
  STALL --> KPM
  STALL --> TCDC
  STALL --> NDLG
  P26[新站卡顿只补内容不查发现与选词] -.阻断.-> I
  P26 -.造成.-> P1
  P26 -.造成.-> P2
  P26 -.造成.-> PTDP
  ATT[附件页与功能页的收录处置] --> I
  ATT --> CAN
  ATT --> NOI
  ATT --> IMG
  P27[附件页与功能页被收录或治理误伤图片与询价页] -.阻断.-> I
  P27 -.造成.-> P9
  P27 -.造成.-> P6
  P27 -.造成.-> PTDP
  FILE[非网页文件的收录处置] --> I
  FILE --> S
  FILE --> NOI
  FILE --> CAN
  FILE --> IMG
  PFILE[非网页文件被收录或治理误伤落地页与图片] -.阻断.-> I
  PFILE -.造成.-> P15
  PFILE -.造成.-> P6
  VID[视频文件与视频落地页的收录处置] --> I
  VID --> S
  VID --> FILE
  VID --> SD
  VID --> IMG
  PVID[视频在页面上能播但没有视频收录资格] -.阻断.-> I
  PVID -.造成.-> P6
  PVID -.造成.-> P8
  HOST[多域名与子域名的收录处置] --> I
  HOST --> CAN
  HOST --> ML
  PHOST2[多个域名或子域名都能打开同一套页面导致收录分散] -.阻断.-> I
  PHOST2 -.造成.-> P9
  UFORM[网址形态变体的重复处置] --> I
  UFORM --> S
  UFORM --> CAN
  UFORM --> RED
  PFORM[同一页面有大小写、尾斜杠或默认首页写法导致收录分散] -.阻断.-> I
  PFORM -.造成.-> P9
  PNORM[百分号编码、点段与重复斜杠的归一边界] --> I
  PNORM --> S
  PNORM --> CAN
  PNORM --> RED
  PNORM --> UFORM
  PNORM --> LOG
  PPNORM[编码、点段或重复斜杠写法导致重复、误合并或处理层不一致] -.阻断.-> I
  PPNORM -.造成.-> P9
  PORTQ[默认端口、末尾问号与片段的等价边界] --> I
  PORTQ --> S
  PORTQ --> CAN
  PORTQ --> RED
  PORTQ --> UFORM
  PORTQ --> SRCH
  PORTQ --> HOST
  PPORTQ[显式默认端口、末尾问号或片段写法导致信号不一致或误治理] -.阻断.-> I
  PPORTQ -.造成.-> P9
  HOSTN[主机名尾点、国际化域名编码与地址字面量写法的等价边界] --> I
  HOSTN --> S
  HOSTN --> CAN
  HOSTN --> HOST
  HOSTN --> UFORM
  HOSTN --> RED
  PHOSTN[主机名尾点、编码域名或数字地址写法导致信号分散或误判等价] -.阻断.-> I
  PHOSTN -.造成.-> P9
  HOSTL[主机名标签合法性边界（下划线、空标签与长度超限）] --> I
  HOSTL --> S
  HOSTL --> HOSTN
  HOSTL --> HOST
  HOSTL --> CAN
  PHOSTL[主机名标签不合法导致解析、证书或收录处置误判] -.阻断.-> I
  PHOSTL -.造成.-> P9
  UINFO[网址凭据部分与主机分隔符变体的收录处置] --> I
  UINFO --> S
  UINFO --> HOSTL
  UINFO --> CAN
  UINFO --> UFORM
  PUINFO[网址带凭据或分隔符写法混淆导致主机误判与信号污染] -.阻断.-> I
  PUINFO -.造成.-> P9
  RELURL[相对网址与基址解析的收录处置] --> I
  RELURL --> S
  RELURL --> CAN
  RELURL --> UINFO
  PRELURL[相对网址解析到错误地址或基址标记让整页链接漂移] -.阻断.-> I
  PRELURL -.造成.-> P9
  UCHAR[链接地址中的空格、控制字符与非网址字符处置] --> I
  UCHAR --> S
  UCHAR --> CAN
  UCHAR --> RELURL
  UCHAR --> PNORM
  PUCHAR[链接地址带空格、控制字符或非网址字符导致解析不一致或失败] -.阻断.-> I
  PUCHAR -.造成.-> P9
  UQUOTE[链接地址中的引号与实体转义处置] --> I
  UQUOTE --> S
  UQUOTE --> CAN
  UQUOTE --> UCHAR
  UQUOTE --> PNORM
  PUQUOTE[链接地址引号定界或实体转义错误导致地址被截断或参数被改写] -.阻断.-> I
  PUQUOTE -.造成.-> P9
  UDUP[重复属性与缺失属性值的处置] --> I
  UDUP --> S
  UDUP --> CAN
  UDUP --> UQUOTE
  UDUP --> RELURL
  PDUP[重复属性后写的值被丢弃或空地址被当占位导致链接与信号落点错误] -.阻断.-> I
  PDUP -.造成.-> P9
  MSIG[多个同名信号元素的处置] --> I
  MSIG --> S
  MSIG --> CAN
  MSIG --> NOI
  MSIG --> ML
  MSIG --> UDUP
  PMSIG[多条规范标记、多条禁止收录标记或多条多语言互指并存导致信号被忽略或取更限制者] -.阻断.-> I
  PMSIG -.造成.-> P9
  TITLEEL[标题元素重复与缺失的处置] --> S
  TITLEEL --> C
  TITLEEL --> TITLE
  TITLEEL --> REN
  TITLEEL --> MSIG
  PTITLEEL[同一页标题元素重复、缺失或为空导致搜索标题失控] -.阻断.-> S
  PTITLEEL -.阻断.-> C
  PTITLEEL -.造成.-> P3
  DESCEL[描述元素重复与缺失的处置] --> S
  DESCEL --> C
  DESCEL --> TITLE
  DESCEL --> REN
  DESCEL --> TITLEEL
  PDESCEL[同一页描述元素重复、缺失或为空导致搜索摘要失控] -.阻断.-> S
  PDESCEL -.阻断.-> C
  PDESCEL -.造成.-> P3
  SOCDESC[社交描述元素与标准描述元素的分工] --> S
  SOCDESC --> C
  SOCDESC --> TITLE
  SOCDESC --> DESCEL
  SOCDESC --> TITLEEL
  PSOCDESC[只写社交描述或只靠回退导致搜索摘要与分享卡片一头失控] -.阻断.-> S
  PSOCDESC -.阻断.-> C
  PSOCDESC -.造成.-> PDESCEL
  PSOCDESC -.造成.-> P3
  OGURL[开放图谱网址与规范网址的分工] --> S
  OGURL --> C
  OGURL --> SOCDESC
  POGURL[开放图谱网址与规范网址不一致导致分享对象与搜索代表各走各的] -.阻断.-> S
  POGURL -.阻断.-> C
  POGURL -.造成.-> PSOCDESC
  OGIMG[开放图谱图片与页面首选图的承接] --> S
  OGIMG --> C
  OGIMG --> OGURL
  OGIMG --> IMG
  POGIMG[开放图谱图片与页面首选图不一致导致分享卡片与搜索预览一头失控] -.阻断.-> S
  POGIMG -.阻断.-> C
  POGIMG -.造成.-> P6
  POGIMG -.造成.-> P3
  SCARDIMG[社交卡片图片与开放图谱图片的分工] --> S
  SCARDIMG --> C
  SCARDIMG --> OGIMG
  SCARDIMG --> SOCDESC
  PSCARDIMG[社交卡片图片与开放图谱图片各指一张图或版式缺失导致分享卡片失控] -.阻断.-> S
  PSCARDIMG -.阻断.-> C
  PSCARDIMG -.造成.-> POGIMG
  PSCARDIMG -.造成.-> P3
  OGTYPE[开放图谱类型与页面对象类型的分工] --> S
  OGTYPE --> C
  OGTYPE --> SCARDIMG
  OGTYPE --> SD
  POGTYPE[开放图谱类型选错或与页面对象类型混用导致分享对象分类失控] -.阻断.-> S
  POGTYPE -.阻断.-> C
  POGTYPE -.造成.-> PSCARDIMG
  POGTYPE -.造成.-> P8
  OGSITE[开放图谱站点名与语言区域字段的分工] --> S
  OGSITE --> C
  OGSITE --> OGTYPE
  OGSITE --> LOC[多语言与人工智能搜索资格]
  POGSITE[开放图谱站点名写成标题或语言区域与互指混用导致分享身份与语言失控] -.阻断.-> S
  POGSITE -.阻断.-> C
  POGSITE -.造成.-> POGTYPE
  POGSITE -.造成.-> PWRONGLANG[买家看到错误语言版本]
  OGTITLE[开放图谱标题与页面标题元素的分工] --> S
  OGTITLE --> C
  OGTITLE --> TITLEEL
  OGTITLE --> OGSITE
  POGTITLE[开放图谱标题与标题元素混用导致搜索标题与分享卡片一头失控] -.阻断.-> S
  POGTITLE -.阻断.-> C
  POGTITLE -.造成.-> PTITLEEL
  POGTITLE -.造成.-> P3
  SCARDTITLE[社交卡片标题与开放图谱标题的分工] --> S
  SCARDTITLE --> C
  SCARDTITLE --> OGTITLE
  SCARDTITLE --> SCARDIMG
  PSCARDTITLE[社交卡片标题与开放图谱标题各写一套或靠顺序取舍导致分享卡片失控] -.阻断.-> S
  PSCARDTITLE -.阻断.-> C
  PSCARDTITLE -.造成.-> POGTITLE
  PSCARDTITLE -.造成.-> P3
  SCARDDESC[社交卡片描述与开放图谱描述的分工] --> S
  SCARDDESC --> C
  SCARDDESC --> SCARDTITLE
  SCARDDESC --> SOCDESC
  PSCARDDESC[社交卡片描述与开放图谱描述各写一套或靠顺序取舍导致分享卡片失控] -.阻断.-> S
  PSCARDDESC -.阻断.-> C
  PSCARDDESC -.造成.-> PSCARDTITLE
  PSCARDDESC -.造成.-> P3
  OGFULL[开放图谱必填四项与可选推荐项的整体完整性] --> S
  OGFULL --> C
  OGFULL --> OGTYPE
  OGFULL --> OGURL
  OGFULL --> OGIMG
  OGFULL --> SCARDDESC
  POGFULL[开放图谱必填四项缺项或推荐项缺失导致分享卡片失控] -.阻断.-> S
  POGFULL -.阻断.-> C
  POGFULL -.造成.-> POGTITLE
  POGFULL -.造成.-> P3
  OGVID[开放图谱视频与音频专属属性的适用边界] --> S
  OGVID --> C
  OGVID --> OGTYPE
  OGVID --> OGIMG
  OGVID --> VID
  POGVID[普通页输出视频音频专属属性或视频对象页缺视频组导致分享卡片失控] -.阻断.-> S
  POGVID -.阻断.-> C
  POGVID -.造成.-> POGTYPE
  POGVID -.造成.-> P3
  OGMUS[开放图谱音乐专属属性的适用边界] --> S
  OGMUS --> C
  OGMUS --> OGTYPE
  OGMUS --> OGVID
  OGMUS --> OGIMG
  POGMUS[普通页输出音乐类取值或音乐专属属性导致分享对象分类失控] -.阻断.-> S
  POGMUS -.阻断.-> C
  POGMUS -.造成.-> POGTYPE
  POGMUS -.造成.-> P3
  OGART[开放图谱文章专属属性的适用边界] --> S
  OGART --> C
  OGART --> OGTYPE
  OGART --> OGFULL
  OGART --> OGIMG
  POGART[非文章页输出文章专属属性或文章页缺时间作者导致分享对象事实失控] -.阻断.-> S
  POGART -.阻断.-> C
  POGART -.造成.-> POGTYPE
  POGART -.造成.-> P3
  OGBOOK[开放图谱书籍专属属性的适用边界] --> S
  OGBOOK --> C
  OGBOOK --> OGTYPE
  OGBOOK --> OGFULL
  OGBOOK --> OGIMG
  POGBOOK[非书籍页输出书籍专属属性或书籍页缺作者书号导致分享对象事实失控] -.阻断.-> S
  POGBOOK -.阻断.-> C
  POGBOOK -.造成.-> POGTYPE
  POGBOOK -.造成.-> P3
  OGPROF[开放图谱个人资料专属属性的适用边界] --> S
  OGPROF --> C
  OGPROF --> OGTYPE
  OGPROF --> OGFULL
  OGPROF --> OGIMG
  POGPROF[非人物页输出个人资料专属属性或人物页缺名用户名导致分享对象事实失控] -.阻断.-> S
  POGPROF -.阻断.-> C
  POGPROF -.造成.-> POGTYPE
  POGPROF -.造成.-> P3
  META[Meta 对象类型参考页补核] --> S
  META --> C
  META --> OGTYPE
  META --> OGFULL
  META --> OGART
  PMETA[类型取值不在 Meta 对象类型参考清单内或照旧清单输出导致分享对象分类失控] -.阻断.-> S
  PMETA -.阻断.-> C
  PMETA -.造成.-> POGTYPE
  PMETA -.造成.-> P3
  OGBASE[本站重要页开放图谱输出基线实测] --> S
  OGBASE --> C
  OGBASE --> OGTYPE
  OGBASE --> OGFULL
  OGBASE --> META
  POGBASE[非文章页输出文章类型、首页标题来源不一致导致分享对象分类失控] -.阻断.-> S
  POGBASE -.阻断.-> C
  POGBASE -.造成.-> POGTYPE
  POGBASE -.造成.-> P3
  OGRE[本站 8 页开放图谱修复后复测：插件接口值与实际送达值不一致] --> S
  OGRE --> C
  OGRE --> OGTYPE
  OGRE --> OGFULL
  OGRE --> OGBASE
  POGRE[插件接口值与实际送达值不一致导致复测误判] -.阻断.-> S
  POGRE -.阻断.-> C
  POGRE -.造成.-> POGBASE
  POGRE -.造成.-> P3
  OGDC[本站 8 页开放图谱双来源冲突根因与送达值重测] --> S
  OGDC --> C
  OGDC --> OGTYPE
  OGDC --> OGFULL
  OGDC --> OGBASE
  OGDC --> OGRE
  POGDC[插件接口值与送达值不一致：前端过滤器覆盖了插件输出] -.阻断.-> S
  POGDC -.阻断.-> C
  POGDC -.造成.-> POGRE
  POGDC -.造成.-> P3
  OGLOC[定位覆盖 Yoast 值的代码：主题／WPCode 中 wpseo_* 过滤器与自定义输出的排查方法] --> S
  OGLOC --> C
  OGLOC --> OGTYPE
  OGLOC --> OGFULL
  OGLOC --> OGBASE
  OGLOC --> OGRE
  OGLOC --> OGDC
  PYOAST[覆盖 Yoast 值的代码未定位：接口值与送达值持续不一致，修无处下手] -.阻断.-> S
  PYOAST -.阻断.-> C
  PYOAST -.造成.-> POGDC
  PYOAST -.造成.-> P3
  OGDBG[官方调试器与响应头核实：分享回读的官方入口与登录要求] --> S
  OGDBG --> C
  OGDBG --> OGFULL
  OGDBG --> OGDC
  OGDBG --> OGBASE
  OGHDR[本站 8 页开放图谱响应头实测：状态、内容类型与缓存层对照] --> S
  OGHDR --> C
  OGHDR --> OGFULL
  OGHDR --> OGDC
  OGHDR --> OGDBG
  OGLOC2[本站 8 页开放图谱覆盖代码定位与送达值重测：HY SEO Fix 保留方向] --> S
  OGLOC2 --> C
  OGLOC2 --> OGTYPE
  OGLOC2 --> OGFULL
  OGLOC2 --> OGBASE
  OGLOC2 --> OGRE
  OGLOC2 --> OGDC
  OGLOC2 --> OGLOC
  AIEXP[人工智能曝光的企业画像、解决能力与问答证据] --> S
  AIEXP --> C
  AIEXP --> Q
  AIEXP --> KPM
  PAIX[人工智能曝光只堆问答和企业介绍没有证据] -.阻断.-> S
  PAIX -.造成.-> PTDP
  TCHK[有流量没询盘的七点承接排查] --> C
  TCHK --> Q
  P28[有流量没询盘但承接链路未验通] -.阻断.-> Q
  BIG[获取大客户五步法的校准] --> S
  BIG --> C
  BIG --> Q
  BIG --> KPM
  P29[获取大客户靠复制竞品和爆款] -.阻断.-> Q
  P29 -.造成.-> PTDP
  FLINK[工厂独立站内链的分类、锚文字与维护校准] --> I
  FLINK --> ILINK
  P30[内链过多但重点和指向不清楚] -.阻断.-> I
  P31[同行差距被误判为投入和工具问题] -.阻断.-> Q
  P31 -.造成.-> PTDP
  BLINK[外链资源筛选、锚文字分配与月度计划校准] --> S
  BLINK --> C
  P32[外链只看指标和锚文字比例] -.阻断.-> S
  NIDX[新站收录三步的校准] --> I
  P33[新站三步收录被当成保证] -.阻断.-> I
  FPREC[外贸工厂精准询盘系统] --> S
  FPREC --> C
  FPREC --> Q
  FPREC --> KPM
  P34[工厂询盘多但不精准] -.阻断.-> Q
  TRUST[独立站信任证据四点] --> C
  TRUST --> Q
  P35[信任证据被过度宣称] -.阻断.-> Q
  RECT[独立站整改五点] --> I
  RECT --> S
  RECT --> C
  P36[独立站整改只按口号打勾] -.阻断.-> I
  AFQ[人工智能自动追问的内容选题校准] --> S
  AFQ --> C
  P37[人工智能追问被当成真实需求] -.阻断.-> S
  KDET[关键词调研的详细拆解] --> S
  KDET --> C
  KDET --> Q
  KDET --> K
  KDET --> KPM
  P38[关键词调研只剩工具四列] -.阻断.-> S
  P38 -.造成.-> PTDP
  CS --> T
  CS --> D
  CS --> PIR
  PHOST[抓取下降被误判为页面内容问题] -.阻断.-> I
  PHOST -.造成.-> P1
  P10[站点地图条目与页面状态对不上] -.阻断.-> I
  P10 -.造成.-> P9
  P10 -.造成.-> P1
  P9[系统选了另一个规范网址] -.阻断.-> I
  P9 -.造成.-> P2
  X[外部信号与相关引用] --> S
  BACK[外链策略与避坑] --> X
  BACK --> S
  PEXT[外链虚假繁荣] -.阻断.-> S
  PEXT -.造成.-> P7
  V[内容入库与搜索核实] --> U[升级复盘与停用旧法]
  U --> D[数据复盘与换法]
  D --> G
  SC[站长后台运营] --> D
  SC --> I
  ML[多语种安全运营] --> S
  ML --> K
  PSCD[站长后台数据被误读] -.阻断.-> D
  PMLB[多语种批量上线风险] -.阻断.-> I
  P1[已发现未收录] -.阻断.-> I
  P2[已收录无展示] -.阻断.-> S
  P3[有展示无点击] -.阻断.-> C
  P4[有点击无询盘] -.阻断.-> Q
  P5[关键事件数据不可信] -.阻断.-> Q
  P5 -.造成误判.-> P4
  P6[产品图片未被发现] -.阻断.-> S
  P6 -.造成.-> P2
  P8[结构化数据已加但没有展示资格] -.阻断.-> C
  P8 -.造成.-> P3
  TREE[知识树总入口] --> G
  EIGHT[八个方面建站运营框架] --> B
  EIGHT --> K
  EIGHT --> D
  FOUR[没有询盘四维诊断] --> D
  FOUR --> R
  TITLE[标题描述与点击率诊断] --> C
  P7[没有询盘] -.阻断.-> Q
  PNIFD[外贸独立站没有询盘] -.阻断.-> Q
  PNIFD -.造成.-> PINQ
  P3 -.造成.-> P7
  P4 -.造成.-> P7
  SL[样品台账与成本核算] --> Q
  SL --> ITO
  SL --> LQ
  PR[接单前付款风控检查] --> Q
  PR --> ITO
  QV[报价版本化、十要素核对与守价打法] --> Q
  QV --> ITO
  QV --> LQ
  OG[发信前置校验、三级拒绝名单与客户白名单] --> Q
  OG --> ASYS
  IS[询盘评分、十分钟分级与两小时过渡回复] --> Q
  IS --> ITO
  IS --> LQ
  CB[客户背景调查与报价前五问核对] --> Q
  CB --> LQ
  CB --> ITO
  GEO[生成式搜索四自测基线] --> S
  GEO --> C
  MPS[单变现页三十天集中冲刺] --> S
  MPS --> C
  MPS --> OTEO
  CEA[开发信体检] --> Q
  CEA --> ASYS
  LCE[信用证审核] --> Q
  LCE --> ITO
  PSL[样品寄了不问结果、成本只算快递费导致免费口径越放越宽] -.阻断.-> Q
  PSL -.造成.-> P4
  PSL -.造成.-> PINQ
  PPR[接单不看付款风控、定金盖不住弃货损失、信用证软条款直接接] -.阻断.-> Q
  PPR -.造成.-> P4
  PPR -.造成.-> PINQ
  PQV[已发出报价直接改、改价无原因无存档、压价直接让价] -.阻断.-> Q
  PQV -.造成.-> P4
  PQV -.造成.-> PINQ
  POG[开发信发前不核对、拒绝名单只有二元、已下单客户被开发打扰] -.阻断.-> Q
  POG -.造成.-> P4
  POG -.造成.-> PINQ
  PIS[高分询盘没人先回、过渡回复当正式报价、未回复询盘没有跟进节奏] -.阻断.-> Q
  PIS -.造成.-> P4
  PIS -.造成.-> PINQ
  PCB[报价前没有核对客户、中间商当终端品牌、风险信号命中还报准确价] -.阻断.-> Q
  PCB -.造成.-> P4
  PCB -.造成.-> PINQ
  PGEO[搜索排名好就当人工智能会提到、单次提问下结论、批量生成内容灌水] -.阻断.-> S
  PGEO -.造成.-> P2
  PMPS[力量分散在多页、目标页排不进前三、改动当生效] -.阻断.-> C
  PMPS -.造成.-> P2
  PCEA[开发信事实没有来源、模板腔当正文、改完没有重审就发] -.阻断.-> Q
  PCEA -.造成.-> P4
  PCEA -.造成.-> PINQ
  PLCE[信用证软条款直接接、交单前不核不符点、三类依据混写] -.阻断.-> Q
  PLCE -.造成.-> P4
  PLCE -.造成.-> PINQ
  HO[交接入站：新 AI 从这里开始] --> G
  RFQ[询价表单修复与关键事件验收] --> Q
  RFQ --> ITO
  FL4[四层成果标准与周复盘判定口径] --> I
  FL4 --> S
  FL4 --> C
  FL4 --> Q
  FL4 --> KAL
  IRC[独立复查验收铁律] --> I
  IRC --> C
  IRC --> Q
  SLA[沉默客户激活与跟进节奏] --> Q
  SLA --> CETT
  PFL4[连续两周同一层未成立仍重复旧方法] -.阻断.-> I
  PFL4 -.阻断.-> S
  PFL4 -.阻断.-> C
  PFL4 -.阻断.-> Q
  PFL4 -.造成.-> P7
  PFL4 -.造成.-> PDU
  PIRC[以执行方自称记完成，未做独立复查] -.阻断.-> C
  PIRC -.阻断.-> Q
  PIRC -.造成.-> P5
  PCEV[案例无打码聊天证据仍被放大] -.阻断.-> C
  PCEV -.阻断.-> Q
  PCEV -.造成.-> P4
  PC6S[无素材硬写稿、未过质量门就发布] -.阻断.-> S
  PC6S -.阻断.-> C
  PC6S -.造成.-> P2
  PC6S -.造成.-> PTCDG
  PCCH[缓存插件安全更新受阻] -.阻断.-> C
  PCCH -.阻断.-> Q
  PMQA[移动端视觉验收未完成却记通过] -.阻断.-> C
  PMQA -.阻断.-> Q
  PIMG[图片压缩被工具密钥失效挡住] -.阻断.-> C
  PIMG -.造成.-> PSMP
  PCNR[开发信送达正常仍无回复] -.阻断.-> Q
  PCNR -.造成.-> P7
  PCNR -.造成.-> PINQ
  PHSD[高分询盘未按时回复] -.阻断.-> Q
  PHSD -.造成.-> P4
  PHSD -.造成.-> PINQ
  POSL[商机停滞只看最后动作] -.阻断.-> Q
  POSL -.造成.-> P4
  POSL -.造成.-> PINQ
  PQVO[已发报价被直接改掉] -.阻断.-> Q
  PQVO -.造成.-> P4
  PQVO -.造成.-> PINQ
  PLDO[同一客户被重复开发] -.阻断.-> Q
  PLDO -.造成.-> PINQ
  PRSL[唤醒发给了拒绝或已成交客户] -.阻断.-> Q
  PRSL -.造成.-> P7
  PRSL -.造成.-> PINQ
  PBGA[背景调查把未查到写成没有] -.阻断.-> Q
  PBGA -.造成.-> P4
  PBGA -.造成.-> PINQ
  EGW[事实卡证据分级与老页改写快赢法] --> S
  EGW --> C
  GAC[生成式搜索答案周抽查] --> S
  GAC --> C
  WSC[每周冲刺产量上限与升降档] --> I
  WSC --> Q
  PEGW[事实不分级就写稿] -.阻断.-> C
  POLD[老页排 4–20 名无人改写] -.阻断.-> C
  PGEO2[AI 答案从不提我们却无人抽查] -.阻断.-> S
  PVOL[产量当成绩、收录率掉仍加量] -.阻断.-> I
  FEP[转化页承诺分栏：固定交付与预期成果] --> C
  FEP --> Q
  BFS[询价页买卖双方分工对照] --> C
  BFS --> Q
  PFEP[页面承诺不分固定交付与预期成果] -.阻断.-> Q
  PBFS[询价页只写流程不写分工] -.阻断.-> Q
  TCX[三圈层找客扩池法] --> Q
  PFU[精发跟进节奏、转介与发送时间窗] --> Q
  SCB[发信熔断、退信处置与首发验收] --> Q
  PSI[发信前置校验补项] --> Q
  B2P[免费 B2B 平台背书清单与假询盘验真] --> S
  B2P --> C
  AQ4[文章质量四维、两轮自审与选题台账] --> S
  AQ4 --> C
  DMA[数据成熟度与暴跌报警] --> I
  DMA --> S
  DMA --> C
  DMA --> Q
  KWT[关键词三类分流] --> S
  KWT --> C
  NP7[新页第 7 天验收与流量双轨] --> I
  NP7 --> S
  NP7 --> C
  IQD[询盘口径与去重] --> Q
  PTCX[找客无扩池顺序] -.阻断.-> Q
  PPFU[首封后无跟进节奏] -.阻断.-> Q
  PSCB[发信无熔断无首发验收] -.阻断.-> Q
  PPSI[发信前置校验缺补项] -.阻断.-> Q
  PB2P[无 B2B 平台背书清单] -.阻断.-> S
  PAQ4[文章质量未审就发布] -.阻断.-> C
  PDMA[未成熟数据当结论] -.阻断.-> S
  PDMA -.造成.-> PVOL
  PKWT[关键词不分流] -.阻断.-> C
  PNP7[新页无第 7 天验收] -.阻断.-> S
  PIQD[询盘重复计数] -.阻断.-> Q
  PIQD -.造成.-> PVOL
  BAK[更新与改动前的备份与恢复验收] --> T
  BAK --> I
  BAK --> SRAC
  PBAK[备份做了但从未验证能否恢复] -.阻断.-> I
  PBAK -.阻断.-> SRAC
  CRV[对话复盘六模块与评分] --> Q
  BDS[背调数据状态标注与加权评分] --> Q
  IT7[询盘类型七分法与采购背景五场景] --> Q
  SBT[沉默客户卡点三分法与四轮跟进序列] --> Q
  DBC[存疑客户精简处理与可达性核查] --> Q
  BM5[买家来信五步解读与英文回复转换] --> Q
  PSV[发信前对象核对与页面内容当数据] --> Q
  PPG[发品前检查门与链接别名锁定] --> S
  PPG --> C
  FSN[事实与来源编号制与物流字段核查] --> S
  FSN --> C
  GSC[收录提交前查已收录与确认口径] --> I
  PCRV[买家对话从不复盘，同一类错误反复出现] -.阻断.-> Q
  PBDS[背调报告字段留空、来源不明、断言随手写] -.阻断.-> Q
  PIT7[询盘不分型，模糊需求当明确型号报] -.阻断.-> Q
  PSBT[报价后沉默，空手催单、错分类、轮次被重复消耗] -.阻断.-> Q
  PDBC[存疑客户照常多轮营销，话术发到离职员工与死邮箱] -.阻断.-> Q
  PBM5[买家来信只看字面意思，英文直译、信息编造] -.阻断.-> Q
  PPSV[消息发错对象、页面指令被当成 Kaneko 指令] -.阻断.-> Q
  PPPG[产品页上线前不检查，链接随改名失效，竞品评论冒充自家评价] -.阻断.-> C
  PFSN[页面事实无编号无来源，净重毛重尺寸互写，海关编码随手查] -.阻断.-> C
  PGSC[已收录的页反复提交，确认收录只看横幅漏判] -.阻断.-> I
  KMM[关键词×市场搜索矩阵与域名排除清单] --> Q
  KMM --> CPM
  RPE[规则引擎预筛十条与价格询盘识别] --> Q
  RPE --> KMM
  DNI[经销商不等同低意向与帽子买家角色分类] --> Q
  DNI --> B3A
  RWR[重复出现加权与复合排序（只作并列决胜）] --> Q
  RWR --> CSC
  LLF[线索台账：特殊标记与跟进优先级] --> Q
  LLF --> RWR
  MLM[市场决定开发信语言：拉美西语映射与问句 CTA] --> Q
  MLM --> TRX
  SDR[发送调用默认 dry-run] --> Q
  SDR --> FTD
  BBD[封存与不采用清单（b2b-buyer-discovery）] --> U
  BBD --> SHL
  PKMM[一个词一国翻几十页，翻到的多是黄页和同行广告] -.阻断.-> Q
  PRPE[搜索结果不预筛，供应商推广页混进候选] -.阻断.-> Q
  PDNI[把分销商当“不是真正买家”筛掉] -.阻断.-> Q
  PRWR[两家公司总分相同，先跟进哪家没依据] -.阻断.-> Q
  PLLF[台账看不出哪行是价格询盘、哪行该先跟进] -.阻断.-> Q
  PMLM[给拉美客户写英语信，回复率吃亏；写了西语又机翻腔] -.阻断.-> Q
  PSDR[发送默认值不安全，一次误操作草稿就真发出去了] -.阻断.-> Q
  PBBD[获客工具仓库里有用的方法与不能用的做法混在一起] -.阻断.-> Q
  BLR[海关提单反查：同行反查与已知客户尽调] --> Q
  PBLR[同行反查无阈值、已知客户不尽调就开发] -.阻断.-> Q
  CUS[海关数据避坑十三条与交付检查清单] --> Q
  PCUS[海关名单不过避坑检查就开发] -.阻断.-> Q
  CUS --> BLR
  TRX[海关证据转译与开发信来源禁令] --> Q
  PTRX[开发信暴露海关数据来源] -.阻断.-> Q
  TRX --> CUS
  T3M[市场三层分级与关税筛查] --> Q
  PT3M[只看市场规模不看关税准入就建议进入] -.阻断.-> Q
  BHS[提单检索组合与 HS 候选编码] --> Q
  PBHS[单一关键词检索提单] -.阻断.-> Q
  CSC[海关提单线索专用评分卡（纠正版）] --> Q
  PCSC[无证据维度填低分淘汰线索] -.阻断.-> Q
  CSC --> BLR
  MEH[手动导出交接与收货人遮蔽标记] --> Q
  PMEH[导出受阻就编买家、遮蔽收货人当买家] -.阻断.-> Q
  SEV[供应商寻源证据纪律] --> Q
  PSEV[供应商自述当核实、二次线索当可询价] -.阻断.-> Q
  GA8[GEO 审计清单 P0/P1/P2 与 llms.txt 执行方法] --> S
  GA8 --> C
  PGA8[GEO 无审计、llms.txt 缺失] -.阻断.-> S
  PGA8 -.阻断.-> C
  GA8 --> GAC
  CSI[Content-Signal 来源与效力] --> S
  CSI --> GA8
  PCSI[Content-Signal 写了却无生效通道] -.阻断.-> S
  B3A[背调三增量：先查档、输入门、六段简报] --> Q
  PB3A[背调重复建档、无输入门] -.阻断.-> Q
  B3A --> CB
  ICP[理想客户画像 ICP：定义与字段] --> Q
  PICP[找客没有理想客户画像] -.阻断.-> Q
  ICP --> BDS
  CXC[跨渠道对话上下文归属与冲突规则] --> Q
  PCXC[跨渠道对话上下文丢失、冲突自动覆盖] -.阻断.-> Q
  CXC --> CRV
  CPM[目标国家与产品市场调研五步法] --> Q
  PCPM[市场调研无来源、数字靠估算] -.阻断.-> Q
  DRO[深度研究编排六步法] --> I
  DRO --> S
  DRO --> C
  DRO --> Q
  PDRO[深度研究无编排、单来源结论] -.阻断.-> I
  PDRO -.阻断.-> S
  PDRO -.阻断.-> C
  PDRO -.阻断.-> Q
  IR5[询盘回复：五类卡点与知识边界] --> Q
  PIR5[询盘卡点不明就催单、规格不全就报价] -.阻断.-> Q
  IR5 --> IS
  FRC[跟进原因编码、按次配方与今日清单] --> Q
  PFRC[跟进无原因、无配方、无清单] -.阻断.-> Q
  FRC --> SBT
  FTD[首次触达决策单与动作溯源纪律] --> Q
  PFTD[首次触达无决策单、撞单退信说错话] -.阻断.-> Q
  FTD --> OG
  ODI[按需情报查询法] --> Q
  PODI[日报简报成噪音、情报无动作] -.阻断.-> Q
  S3R[站内三条纪律：单源事实、询盘先落库、占位 noindex] --> Q
  PS3R[站内同一事实三处不同、询盘丢失、占位被收录] -.阻断.-> Q
  SHL[封存与不采用清单：Reddit、短视频、人设专家、芯片类] --> I
  SHL --> S
  SHL --> C
  SHL --> Q
  PSHL[封存与不采用决定无清单、过后又翻出来] -.阻断.-> I
  PSHL -.阻断.-> S
  PSHL -.阻断.-> C
  PSHL -.阻断.-> Q
  1SC[一句话找客户与国家搜索战术] --> Q
  P1SC[一句话找客户无解析字段、无国家战术] -.阻断.-> Q
  1SC --> TCX
  1SC --> PSMT
  PIK[产品图片找客户：图片转关键词与置信度标签] --> Q
  PPIK[误把图片找客户当以图搜图] -.阻断.-> Q
  PIK --> 1SC
  LQG[线索质检：来源等级四级与联系人优先级 P0–P3] --> Q
  PLQG[60 分线低于本站 80 分线，放行弱线索] -.阻断.-> Q
  LQG --> B3A
  LQG --> CSC
  STM[严格模式与弱线索表] --> Q
  PSTM[严格模式默认开，挡掉单渠道真线索] -.阻断.-> Q
  STM --> LQG
  BCD[批量个性化开发信草稿分批与问候规则] --> Q
  PBCD[草稿分批被读成批量群发] -.阻断.-> Q
  BCD --> OG
  BCD --> CETT
  RSR[风险抓取拒绝话术与合规边界] --> Q
  PRSR[高风险抓取请求无拒绝话术，踩平台红线] -.阻断.-> Q
  RSR --> OG
  RSR --> PSMT
  RSC[搜索候选机械预评分与搜索词组合公式] --> Q
  PRSC[搜索候选没评分，凭感觉先联系谁] -.阻断.-> Q
  RSC --> CSC
  CSG[联系方式状态分级] --> Q
  PCSG[联系方式不分状态，电话当 WhatsApp 发] -.阻断.-> Q
  CSG --> BDS
  CSM[CRM 状态机八态与入池映射] --> Q
  PCSM[跟进阶段太粗，停滞不知道卡在哪一步] -.阻断.-> Q
  CSM --> IS
  LAC[开发九步验收与人工确认节点] --> Q
  PLAC[开发任务无验收标准，发完不知道算不算完成] -.阻断.-> Q
  LAC --> OG
  DCR[开发信引用规则] --> Q
  PDCR[开发信断言客户正在采购，无证据] -.阻断.-> Q
  DCR --> CETT
  LBS[LinkedIn 布尔搜索生成器] --> Q
  LBS --> TCX
  LPC[LinkedIn 档案转化自查清单] --> Q
  LOS[LinkedIn 私信格式与垃圾风险机械检查] --> Q
  LOS --> CEA
  LVP[LinkedIn 访客足迹手动节拍器——已评估、不采用] --> Q
  PLBS[LinkedIn 直搜结果太杂筛不到采购决策人] -.阻断.-> Q
  PLPC[LinkedIn 档案看了就走不转化] -.阻断.-> Q
  PLOS[LinkedIn 私信像群发模板被忽略] -.阻断.-> Q
  PLVP[把访客节拍器当成访客挖掘用] -.阻断.-> Q
  TLS[三层搜索公式与市场预设] --> Q
  PTLS[找客没有可直接用的搜索公式] -.阻断.-> Q
  TLS --> ICP
  RFS[规则过滤清单与 0–12 评分分层] --> Q
  PRFS[候选没有统一筛子与评分] -.阻断.-> Q
  RFS --> TLS
  BOS[蓝海选国扫描] --> Q
  PBOS[几个国家市场先做哪个没有排法] -.阻断.-> Q
  BOS --> CPM
  R12[买家回复十二类分类（规则先行）] --> Q
  PR12[买家回信来了不知道是哪种] -.阻断.-> Q
  R12 --> PFU
  SOP[八阶段外联管线与审批门（人工版）] --> Q
  PSOP[外联没有阶段概念，改版文案直接发] -.阻断.-> Q
  SOP --> OG
  DSI[背调信号：域名年龄、技术栈、招聘] --> Q
  PDSI[背调缺三类快信号：域名年龄、技术栈、招聘] -.阻断.-> Q
  DSI --> BDS
  INT[意图监控信号词与官网变化盯防] --> Q
  PINT[目标客户官网变了不知道] -.阻断.-> Q
  INT --> TCX
  DLV[送达率体检：DKIM 选择器与 DMARC 收紧路径] --> Q
  PDLV[发信前不知道发信域名健不健康] -.阻断.-> Q
  DLV --> OG
  DLV --> EDPC
  REJ[dsh-waimao 不采用项与红线对照] --> Q
  PREJ[审过否掉的做法没有清单] -.阻断.-> Q
  REJ --> SHL
  DMC[发件域名上线检查表] --> Q
  BRF[冷邮件 Brief 六格] --> Q
  TDM[Trade Map 选市场] --> Q
  LPQ[询盘页自查三件套] --> C
  LPQ --> Q
  FLD[询盘台账补字段：下一步动作与失败原因] --> Q
  VST[访客识别暂缓] --> S
  B3S[三种预算获客栈] --> Q
  FUN[主动获客漏斗] --> Q
  DRL[送达率红线核实] --> Q
  PDMC[副域名未过上线检查表就发信] -.阻断.-> Q
  PBRF[写信前不填 Brief，价值句随手写] -.阻断.-> Q
  PTDM[只看市场规模不看 Trade Map/Comtrade 就定市场] -.阻断.-> Q
  PLPQ[落地页漏水不修就灌流量] -.阻断.-> C
  PFLD[询盘台账无下一步动作、无失败原因] -.阻断.-> Q
  PVST[无流量就上访客识别] -.阻断.-> S
  PB3S[先买工具后想流程] -.阻断.-> Q
  PFUN[漏斗四段无人负责] -.阻断.-> Q
  PDRL[送达率红线当建议不执行] -.阻断.-> Q
  DRL --> DMC
  TDM --> T3M
  FLD --> IS
  FUN --> TCX
  VST --> DMA
  B3S --> TCX
  BRF --> OG

  PTDP[薄页和重复页] -.造成.-> P1
  PTDP -.造成.-> P9
  PAILT[批量内容低信任] -.造成.-> P1
  PCA[页面内容框架] --> B
  DRG[设计实现门禁] --> B
  LQ[询盘筛选与报价准备] --> Q
  SFS[建站基础安全与速度] --> T
  ITO[询盘到成交推进] --> Q
  PSMP[移动端慢或版面跳动] -.阻断.-> C
  PINQ[询盘停在第一封邮件] -.阻断.-> Q
  PTS[平台与模板选择] --> SFS
  PTS --> Q
  PPTM[平台或模板与业务模型不匹配] -.阻断.-> Q
  KPM[关键词调研与页面规划] --> S
  KPM --> K
  ASYS[获客系统素材库与标准流程] --> Q
  BAD[借力平台分发与原创归属] --> X
  BAD --> C
  PKC[关键词规划导致页面互相抢位] -.阻断.-> S
  PKC -.造成.-> P3
  PBAA[多账号批量复制获客] -.阻断.-> Q
  PSYO[外部转载压过官网原文] -.阻断.-> C
  FIR[快速收录真实顺序] --> I
  PFIM[快速收录误区] -.阻断.-> I
  SGEO[搜索优化人工智能搜索与地域定位] --> S
  SGEO --> C
  TPR[一键翻译插件风险] --> I
  PGTC[地域定位与人工智能搜索混淆] -.阻断.-> S
  POCT[一键翻译被当成多语种搜索方案] -.阻断.-> I
  BQP[真实采购客户筛选页] --> Q
  PUI[询盘很多但不能报价] -.阻断.-> Q
  RFF[排名因素清单与专注原则] --> S
  RFF --> C
  AIW[人工智能辅助搜索优化三步流程] --> C
  PRFCM[排名因素清单误用] -.阻断.-> S
  PAICC[人工智能照抄竞品或补造参数] -.阻断.-> C
  TICS[贸易情报与官方海关站点用法] --> Q
  NDLG[新站九十天运营门槛] --> I
  CFD[搜索足迹发现同行站点] --> S
  PCDB[海关站点被当买家名单] -.阻断.-> Q
  PNDG[九十天日历门槛误用] -.阻断.-> I
  PPFB[平台足迹样本偏差] -.阻断.-> S
  SVIS[短视频询盘筛选系统] --> Q
  OTEO[自然流量获客执行顺序] --> C
  OTEO --> Q
  POTN[有自然流量但没有合格询盘] -.阻断.-> Q
  CTT[竞品工具交叉验证] --> S
  PCTE[竞品工具估算误用] -.阻断.-> S
  TCDC[薄内容需求覆盖检查] --> C
  PTCDG[页面很长但仍是薄内容] -.阻断.-> C
  PRUI[页面可读可用与真实性检查] --> I
  PRUI --> C
  PPUU[页面读不到看不成或不真实] -.阻断.-> I
  KAL[知识库应用闭环] --> TREE
  KAL --> I
  KAL --> Q
  PKNA[知识库只存不用] -.阻断.-> TREE
  CESR[案例证据标准：脱敏聊天记录作证] --> C
  CESR --> Q
  CESR --> TRUST
  C6SM[内容六步法与素材包优先] --> S
  C6SM --> C
  C6SM --> TCDC
  C6SM --> I
  KPP[关键词页面规划：意图、目标页、素材状态、内链入口、验收指标] --> I
  KPP --> S
  KPP --> KPM
  SRAC[网站修复验收清单与源头修复原则] --> C
  SRAC --> Q
  SRAC --> RECT
  SRAC --> I
  FLES[四层成果成立与换法标准（已并入 121）] --> Q
  FLES --> KAL
  FLES --> FL4
  CETT[开发信三触点序列与筛选口径] --> Q
  CETT --> ASYS
  CETT --> OG
  EDPC[发信体检与发信前置校验] --> Q
  EDPC --> OG
  EDPC --> CETT
  PSMT[找客户：社媒挖矿、贸易记录、线索表与背景调查证据分级] --> C
  PSMT --> Q
  PSMT --> ASYS
  PSMT --> CB
  PRFQ[询价流程不可用] -.阻断.-> Q
  PRFQ -.造成.-> P4
  PDU[运营数据不变] -.阻断.-> Q
  PDU -.造成.-> P7
  PSNL[社媒只有动作没有线索] -.阻断.-> C
  PSNL -.造成.-> P7
  ISRS[询盘评分与渠道响应时限（已并入 111）] --> IS
  OSPQ[商机停滞、管线推进与报价版本化纪律（已并入 109 与 111）] --> QV
  OSPQ --> IS
  PABR[站点未达标先投广告] -.阻断.-> C
  PABR -.阻断.-> Q
  WYWM[WY 是已装 WM 技能的上游旧名（1.0.0→1.0.2）] --> Q
  WYWM --> U
  FPRG[产品画像就绪度门] --> Q
  FPRG --> FKE5
  FKE5[关键词五维扩展] --> Q
  FKE5 --> FDR
  FDR[多轮发现 R1/R2/R3] --> Q
  FDR --> FLSD
  FLSD[线索六维评分与域名去重] --> Q
  FLSD --> FODR
  FODR[开发信 1+N 草稿与逐收件人审核] --> Q
  FODR --> FHEB
  FHEB[Hunter 联系人补全：BYOK 与网关代调之变] --> Q
  FHEB --> FODR
  FOCD[官方通道费用与数据流结论] --> Q
  FOCD --> U
  FNAL[FTCS 不采纳清单] --> Q
  FNAL --> U
  CWVR[站长后台核心网页指标报告的读数边界] --> I
  CWVR --> S
  CWVR --> SFS
  CWVR --> FL4
  PCWV[核心网页指标报告被误读] -.阻断.-> I
  PCWV -.阻断.-> S
  HTTPS[站长后台 HTTPS 报告的读数边界] --> I
  HTTPS --> S
  HTTPS --> CERT
  HTTPS --> PIR
  HTTPS --> D
  PHTTPS[站长后台 HTTPS 报告被误读] -.阻断.-> I
  PHTTPS -.阻断.-> S

  PVVNI[短视频播放高但没有询盘] -.阻断.-> Q
  MCID[混合内容与不安全依赖对加密版本规范选择和页面承接的影响] --> I
  MCID --> T
  MCID --> CAN
  MCID --> REN
  MCID --> CERT
  PGBF[同行差距复盘：品牌一致、问答、产品展示与案例证据] --> S
  PGBF --> C
  PGBF --> Q
  ORP[孤立候选页逐页核查与变体地址跳转核查] --> I
  ORP --> S
  ORP --> C
  ORP --> ILINK
  ORP --> STG
  ORP --> FL4
  PORP[孤立候选未逐页核查] -.阻断.-> I
  PORP -.阻断.-> S
  PORP -.阻断.-> C
  DISC[站长后台 Discover 效果报告的读数边界] --> S
  DISC --> C
  DISC --> PERF
  DISC --> FL4
  PDISC[站长后台 Discover 效果报告被误读] -.阻断.-> S
  PDISC -.阻断.-> C
  GNW[站长后台谷歌新闻效果报告的读数边界] --> S
  GNW --> C
  GNW --> PERF
  GNW --> FL4
  GNW --> DISC
  PGNW[站长后台谷歌新闻效果报告被误读] -.阻断.-> S
  PGNW -.阻断.-> C
  URLI[站长后台单网址检查工具的读数边界] --> I
  URLI --> S
  URLI --> PIR
  URLI --> GSC
  URLI --> CAN
  URLI --> FL4
  PURLI[站长后台单网址检查工具被误读] -.阻断.-> I
  PURLI -.阻断.-> S
  FAV[搜索结果站点身份：网站图标与站点名] --> S
  FAV --> C
  FAV --> TITLE
  FAV --> SD
  FAV --> OGSITE
  FAV --> FL4
  PFAV[搜索结果站点身份被误读] -.阻断.-> S
  PFAV -.阻断.-> C
  TLINK[搜索结果标题链接：生成来源与改写分流] --> S
  TLINK --> C
  TLINK --> TITLE
  TLINK --> FAV
  TLINK --> FL4
  PTLINK[搜索结果标题链接被改写后误判处置] -.阻断.-> S
  PTLINK -.阻断.-> C
  SLINK[搜索结果站点链接：自动生成与移除边界] --> S
  SLINK --> C
  SLINK --> TLINK
  SLINK --> FAV
  PSLINK[搜索结果站点链接被误读] -.阻断.-> S
  PSLINK -.阻断.-> C
  BYDATE[搜索结果日期显示：多信号估计、可见日期与改日期边界] --> S
  BYDATE --> C
  BYDATE --> TLINK
  BYDATE --> SD
  PBYDATE[搜索结果日期显示被误读] -.阻断.-> S
  PBYDATE -.阻断.-> C
  SNIP[搜索结果摘要：正文自动生成、描述候选与抑制标记边界] --> S
  SNIP --> C
  SNIP --> TITLE
  SNIP --> TLINK
  PSNIP[搜索结果摘要生成被误读] -.阻断.-> S
  PSNIP -.阻断.-> C
  OLQ[出站链接关系标记：付费、用户生成与不背书的分工] --> I
  OLQ --> S
  OLQ --> BACK
  OLQ --> BLINK
  POLQ[出站链接关系标记被误读] -.阻断.-> I
  POLQ -.阻断.-> S
  PINB[Pinterest 的 B2B 用法：普通 Pin 与文章型富 Pin 可用，零售产品 Pin 不适用] --> S
  PINB --> C
  PINB --> BAD
  PINB --> IMG
  PPINB[Pinterest 被当零售渠道或浏览量被当获客结果] -.阻断.-> S
  PPINB -.阻断.-> C
  YTB[YouTube 的 B2B 用法：长视频与频道链接承接官网，Shorts 描述链接不可点，播放量不算询盘] --> S
  YTB --> C
  YTB --> BAD
  YTB --> SVIS
  PYTB[YouTube 播放量被当获客结果或 Shorts 描述链接被当承接] -.阻断.-> S
  PYTB -.阻断.-> C
  TKB[TikTok 的 B2B 用法：主页链接有门槛，播放量不算询盘] --> S
  TKB --> C
  TKB --> BAD
  TKB --> SVIS
  PTKB[TikTok 播放量被当获客结果或主页链接门槛被误读] -.阻断.-> S
  PTKB -.阻断.-> C
  WAB[WhatsApp Business 的 B2B 用法：企业资料、目录与短链接承接询盘，群发不作获客] --> C
  WAB --> Q
  WAB --> BAD
  WAB --> CXC
  PWAB[WhatsApp 被当群发获客工具或对话量被当询盘] -.阻断.-> C
  PWAB -.阻断.-> Q
  IGB[Instagram 的 B2B 用法：主页五条链接承接官网，帖子链接付费才有，播放量不算询盘] --> S
  IGB --> C
  IGB --> BAD
  IGB --> SVIS
  PIGB[Instagram 播放量被当获客结果或文案网址被当承接] -.阻断.-> S
  PIGB -.阻断.-> C
  FBB[Facebook 主页的 B2B 用法：主页资料与行动按钮承接官网，粉丝数不算询盘] --> S
  FBB --> C
  FBB --> BAD
  FBB --> IGB
  PFBB[Facebook 粉丝数被当获客结果或主页承接未核对就发帖] -.阻断.-> S
  PFBB -.阻断.-> C
  XB[X 的 B2B 用法：主页一个网站链接加置顶帖承接官网，批量推广与买互动停用，浏览量不算询盘] --> S
  XB --> C
  XB --> BAD
  XB --> FBB
  PXB[X 浏览量被当获客结果或批量推广引流] -.阻断.-> S
  PXB -.阻断.-> C
  THR[Threads 的 B2B 用法：主页五条链接承接官网，回复做发现，浏览量不算询盘] --> S
  THR --> C
  THR --> BAD
  THR --> IGB
  PTHR[Threads 浏览量被当获客结果或主页链接未核对就发帖] -.阻断.-> S
  PTHR -.阻断.-> C
  RDT[Reddit 的 B2B 用法：先过社区规则再谈发现，推广链接不是承接位，浏览量不算询盘] --> S
  RDT --> C
  RDT --> BAD
  RDT --> THR
  PRDT[Reddit 推广比例被当全站规则或被处置后换号参与] -.阻断.-> S
  PRDT -.阻断.-> C
  QRA[Quora 的 B2B 用法：回答先站得住，身份先说清，链接只是补充，浏览量不算询盘] --> S
  QRA --> C
  QRA --> BAD
  QRA --> RDT
  PQRA[Quora 回答写成链接导读或同款落款批量推广] -.阻断.-> S
  PQRA -.阻断.-> C
  LKB[LinkedIn 的 B2B 用法：企业主页承接官网，邀请不是广告位，连接数不算询盘] --> S
  LKB --> C
  LKB --> BAD
  LKB --> QRA
  PLKB[LinkedIn 邀请被当广告位或主页承接未核对就加量] -.阻断.-> S
  PLKB -.阻断.-> C
  MAP[地图与本地商家资料的 B2B 用法：先判资格与地区可用性，验证未完成不算承接，地图浏览不算询盘] --> S
  MAP --> C
  MAP --> BAD
  MAP --> LKB
  PMAP[地图资料资格或验证未过就当承接渠道] -.阻断.-> S
  PMAP -.阻断.-> C
  GST[客座文章与伙伴提及的 B2B 用法：免费编辑型才做，链接不是购买标的，发表不算询盘] --> S
  GST --> C
  GST --> BAD
  GST --> MAP
  PGST[客座文章被当付费链接渠道或发表当成果] -.阻断.-> S
  PGST -.阻断.-> C
  POD[播客的 B2B 用法：节目简介与单集说明链接承接官网，收听量不算询盘] --> S
  POD --> C
  POD --> BAD
  POD --> GST
  PPOD[播客收听量被当询盘或说明链接未验收] -.阻断.-> S
  PPOD -.阻断.-> C
  DIR[行业目录与协会展会名录的 B2B 用法：先筛真实受众与审核，低质目录链接不做，条目数不算询盘] --> S
  DIR --> C
  DIR --> BAD
  DIR --> GST
  PDIR[行业目录条目数被当获客结果或低质目录批量提交] -.阻断.-> S
  PDIR -.阻断.-> C
  ADSB[搜索广告与再营销的 B2B 用法：先有承接与转化测量，再谈投放，点击不算询盘] --> S
  ADSB --> C
  ADSB --> M
  PADSB[搜索广告点击被当询盘或未备承接测量就投放] -.阻断.-> S
  PADSB -.阻断.-> C
  NEWSB[官网邮件订阅的 B2B 用法：先取得明确同意再发，订阅数不算询盘] --> C
  NEWSB --> Q
  NEWSB --> BAD
  PNEWSB[邮件订阅名单被当询盘或未经同意导入联系人] -.阻断.-> C
  PNEWSB -.阻断.-> Q
  LIVEB[线上直播答疑的 B2B 用法：先判平台资格与地区可用性，观看量不算询盘] --> S
  LIVEB --> C
  LIVEB --> Q
  LIVEB --> BAD
  PLIVEB[直播观看量被当询盘或平台资格未判就排期] -.阻断.-> S
  PLIVEB -.阻断.-> C
  FPLB[谷歌商家中心免费商品展示的 B2B 用法：先有单产品页与真实总价，展示数不算询盘] --> S
  FPLB --> C
  FPLB --> Q
  FPLB --> BAD
  PFPLB[免费商品展示拿分类页顶替或单件价冒充批量总价] -.阻断.-> S
  PFPLB -.阻断.-> C
  APLB[苹果商家地点卡的 B2B 用法：先判地区功能可用性，中国大陆无品牌与地点管理不硬建，地图浏览不算询盘] --> S
  APLB --> C
  APLB --> Q
  APLB --> BAD
  PAPLB[苹果地点卡地区功能未判就排期认领或把地图浏览当询盘] -.阻断.-> S
  PAPLB -.阻断.-> C
  LFB[Medium 与 Substack 长文的 B2B 用法：官网先发，Medium 设规范链接，Substack 先验源代码，阅读量不算询盘] --> S
  LFB --> C
  LFB --> Q
  LFB --> BAD
  PLFB[长文平台转载压过官网原文或以引流为目的发文] -.阻断.-> S
  PLFB -.阻断.-> C
  DCB[Discord 社区的 B2B 用法：未满一千人不进发现页，不群发私信拉人，成员数不算询盘] --> S
  DCB --> C
  DCB --> Q
  DCB --> BAD
  PDCB[Discord 未满一千人就当发现渠道或群发私信拉人] -.阻断.-> S
  PDCB -.阻断.-> C
  TGB[Telegram 频道与群组的 B2B 用法：公开频道可被搜到，不给陌生人发商业私信，订阅数不算询盘] --> S
  TGB --> C
  TGB --> Q
  TGB --> BAD
  PTGB[给陌生人发 Telegram 商业私信或把订阅浏览当询盘] -.阻断.-> S
  PTGB -.阻断.-> C
  LNB[LINE 官方账号的 B2B 用法：未认证不进应用内搜索，好友数不算询盘] --> S
  LNB --> C
  LNB --> Q
  LNB --> BAD
  PLNB[LINE 未认证账号被当搜索发现渠道或好友数被当询盘] -.阻断.-> S
  PLNB -.阻断.-> C
  KKB[KakaoTalk 频道的 B2B 用法：先过同意与认证两关，频道好友数不算询盘] --> S
  KKB --> C
  KKB --> Q
  KKB --> BAD
  PKKB[KakaoTalk 未经同意群发开发或频道好友数被当询盘] -.阻断.-> S
  PKKB -.阻断.-> C
  ZLB[Zalo 官方账号的 B2B 用法：先过越南号码与经营登记两关，关注数不算询盘] --> S
  ZLB --> C
  ZLB --> Q
  ZLB --> BAD
  PZLB[Zalo 借号借主体建官方账号或关注数被当询盘] -.阻断.-> S
  PZLB -.阻断.-> C
  VBB[Viber 企业账号的 B2B 用法：先判国家可用与微小企业资格，只给已存本站号码的客户主动发，订阅数不算询盘] --> S
  VBB --> C
  VBB --> Q
  VBB --> BAD
  PVBB[Viber 导入名单主动私信开发或订阅数被当询盘] -.阻断.-> S
  PVBB -.阻断.-> C
  SGB[Signal 的 B2B 用法：没有企业账号切换，用户名不是公开主页，群发自动消息禁止] --> S
  SGB --> C
  SGB --> Q
  SGB --> BAD
  PSGB[Signal 用户名被当公开主页或导入名单群发开发] -.阻断.-> S
  PSGB -.阻断.-> C
  SNAPB[Snapchat 的 B2B 用法：公开主页免费可被搜到，未认证没有故事回复，订阅数不算询盘] --> S
  SNAPB --> C
  SNAPB --> Q
  SNAPB --> TKB
  PSNAPB[Snapchat 未认证主页被当完整承接或订阅数被当询盘] -.阻断.-> S
  PSNAPB -.阻断.-> C
  AMBB[苹果商家消息的 B2B 用法：先选批准服务商并过体验审核，客户先开口，未经同意不发推广] --> S
  AMBB --> C
  AMBB --> Q
  AMBB --> APLB
  PAMBB[苹果商家消息被当个人账号直发开发或对话量被当询盘] -.阻断.-> S
  PAMBB -.阻断.-> C
  BLIB[哔哩哔哩的 B2B 用法：先判受众是否对口，商业使用须许可，播放量不算询盘] --> S
  BLIB --> C
  BLIB --> Q
  BLIB --> YTB
  PBLIB[哔哩哔哩批量搬运重复投稿或播放量被当询盘] -.阻断.-> S
  PBLIB -.阻断.-> C
  DYB[抖音的 B2B 用法：先判受众是否对口，未经许可不散布商业广告，播放量不算询盘] --> S
  DYB --> C
  DYB --> Q
  DYB --> BLIB
  PDYB[抖音未经许可散布商业招揽、塞联系方式导流或播放量被当询盘] -.阻断.-> S
  PDYB -.阻断.-> C
  KSB[快手的 B2B 用法：先判受众是否对口，站外私下交易与资料页联系方式有明文边界，播放量不算询盘] --> S
  KSB --> C
  KSB --> Q
  KSB --> DYB
  PKSB[快手引导站外私下交易、资料页塞联系方式或播放量被当询盘] -.阻断.-> S
  PKSB -.阻断.-> C
  XHSB[小红书的 B2B 用法：先判受众是否对口，导流与站外交易有明文边界，收藏量不算询盘] --> S
  XHSB --> C
  XHSB --> Q
  XHSB --> KSB
  PXHSB[小红书笔记塞联系方式导流、伪装素人种草或收藏量被当询盘] -.阻断.-> S
  PXHSB -.阻断.-> C
  WCHB[微信视频号的 B2B 用法：先判受众是否对口，未经平台允许不引导线下或其他平台交易，播放量不算询盘] --> S
  WCHB --> C
  WCHB --> Q
  WCHB --> XHSB
  PWCHB[微信视频号引导线下或其他平台交易、资料过度广告或播放量被当询盘] -.阻断.-> S
  PWCHB -.阻断.-> C
  WOAB[微信公众号的 B2B 用法：先判受众是否对口，诱导关注分享与不完整内容导流有明文边界，阅读量不算询盘] --> S
  WOAB --> C
  WOAB --> Q
  WOAB --> WCHB
  PWOAB[微信公众号诱导关注分享、不完整内容导流或阅读量被当询盘] -.阻断.-> S
  PWOAB -.阻断.-> C
  ZHB[知乎的 B2B 用法：先判受众是否对口，显著位置与变体引流有明文边界，赞同量不算询盘] --> S
  ZHB --> C
  ZHB --> Q
  ZHB --> WOAB
  PZHB[知乎显著位置引流、伪装软文或赞同量被当询盘] -.阻断.-> S
  PZHB -.阻断.-> C
  MSGB[Messenger 的 B2B 用法：买家先开口才有 24 小时窗口，窗口外推广不走普通消息，对话量不算询盘] --> S
  MSGB --> C
  MSGB --> Q
  MSGB --> ZHB
  PMSGB[Messenger 窗口外发推广、标签套名义或对话量被当询盘] -.阻断.-> S
  PMSGB -.阻断.-> C
  SLKB[Slack 的 B2B 用法：先有关系再邀请连接，频道协作要双方付费计划，连接数不算询盘] --> S
  SLKB --> C
  SLKB --> Q
  SLKB --> MSGB
  PSLKB[Slack 批量邀请陌生买家、频道当货架或连接数被当询盘] -.阻断.-> S
  PSLKB -.阻断.-> C
  TRVB[第三方评价平台的 B2B 用法：只能中立邀请真实客户，不挑好评、不给好处，星级不算询盘] --> S
  TRVB --> C
  TRVB --> Q
  PTRVB[只请满意客户写评价、给好处换好评或星级被当询盘] -.阻断.-> S
  PTRVB -.阻断.-> C
  JRB[记者征稿平台的 B2B 用法：真人亲写才可投，人工智能代写与站外私联是明文红线，被引用不算询盘] --> S
  JRB --> C
  JRB --> Q
  PJRB[人工智能代写投稿、解锁私联记者或被引用被当询盘] -.阻断.-> S
  PJRB -.阻断.-> C
  WKB[维基百科与维基数据的 B2B 用法：先有独立显著报道才有条目，自己建条目不换知识面板与人工智能引用] --> S
  WKB --> C
  WKB --> Q
  PWKB[自己建维基条目换知识面板、付费代建不披露或条目被当询盘] -.阻断.-> S
  PWKB -.阻断.-> C
  OSMB[OpenStreetMap 的 B2B 用法：只标实地可核实的店铺事实，名称不塞关键词，标注不算询盘] --> S
  OSMB --> C
  OSMB --> Q
  POSMB[开放地图名称塞关键词、搬店前标未来地址或标注被当询盘] -.阻断.-> S
  POSMB -.阻断.-> C
  YDXB[Yandex 站长工具的 B2B 用法：先验确切域名再交站点地图，加入后台不保证进搜索，提交数不算询盘] --> I
  YDXB --> S
  YDXB --> C
  PYDXB[Yandex 加入后台被当已收录、版本凑数重复催交或提交数被当询盘] -.阻断.-> I
  PYDXB -.阻断.-> S
  BRVB[Brave 搜索的 B2B 用法：独立索引靠可抓取与真实访问发现，重新抓取提交不保证收录，出现不算询盘] --> I
  BRVB --> S
  BRVB --> C
  PBRVB[Brave 重新抓取提交被当收录保证、自访凑发现信号或出现被当询盘] -.阻断.-> I
  PBRVB -.阻断.-> S
  DDGB[DuckDuckGo 的 B2B 用法：传统链接先看必应收录，两个爬虫分工不同，挡人工智能爬虫不挡搜索出现] --> I
  DDGB --> S
  DDGB --> C
  PDDGB[DuckDuckGo 找提交入口、混挡两个爬虫或挡人工智能爬虫被当退出搜索] -.阻断.-> I
  PDDGB -.阻断.-> S
  MJKB[Mojeek 的 B2B 用法：没有手动提交入口，靠真实显著链接被发现，抓取规则第一条匹配记录说了算] --> I
  MJKB --> S
  MJKB --> C
  PMJKB[Mojeek 找手动提交入口、买链接凑发现或抓取规则记录顺序误判] -.阻断.-> I
  PMJKB -.阻断.-> S
  ECSB[Ecosia 的 B2B 用法：结果来自必应、谷歌与欧洲索引三方，先看提供方再判出现] --> I
  ECSB --> S
  ECSB --> C
  PECSB[Ecosia 只当必应镜像、找提交入口或广告买自然排名误判] -.阻断.-> I
  PECSB -.阻断.-> S
  QWB[Qwant 的 B2B 用法：官方维护自有索引、靠 QwantBot 抓取，必应代报不成立] --> I
  QWB --> S
  QWB --> C
  PQWB[Qwant 只当必应镜像、找提交入口或挡错爬虫误判] -.阻断.-> I
  PQWB -.阻断.-> S
  STPB[Startpage 的 B2B 用法：结果源自谷歌与必应、只做匿名中间层，先修源头索引再判出现] --> I
  STPB --> S
  STPB --> C
  PSTPB[Startpage 只当谷歌镜像、找提交入口或向 Startpage 申请移除误判] -.阻断.-> I
  PSTPB -.阻断.-> S
  YEPB[Yep 的 B2B 用法：双爬虫建自有索引、参与 IndexNow，挡任一爬虫都伤出现] --> I
  YEPB --> S
  YEPB --> C
  PYEPB[Yep 只放行一个爬虫、找提交入口或拿评级当排名误判] -.阻断.-> I
  PYEPB -.阻断.-> S
  SZNB[Seznam 的 B2B 用法：自有爬虫与站长后台，添加页与 IndexNow 分工不同，提交不保证收录] --> I
  SZNB --> S
  SZNB --> C
  PSZNB[Seznam 把 IndexNow 通知当收录、后台掉数当删索引或找代提交误判] -.阻断.-> I
  PSZNB -.阻断.-> S
  NVB[Naver 的 B2B 用法：没有搜索登记程序，站长工具只是权限，收集请求不保证曝光] --> I
  NVB --> S
  NVB --> C
  PNVB[Naver 找登记入口、把站长工具当进搜索或收集请求当曝光误判] -.阻断.-> I
  PNVB -.阻断.-> S
  YHB[Yahoo 的 B2B 用法：提交走必应站长工具，自然列表部分来自必应，Slurp 仍要放行] --> I
  YHB --> S
  YHB --> C
  PYHB[Yahoo 找自有提交入口、把必应收录当 Yahoo 出现或挡 Slurp 无所谓误判] -.阻断.-> I
  PYHB -.阻断.-> S
  BDB[百度的 B2B 用法：爬虫放行与提交分开，普通收录只加快发现不保证收录] --> I
  BDB --> S
  BDB --> C
  PBDB[百度把提交当收录、只挡产品爬虫或拿广告爬虫访问当抓取误判] -.阻断.-> I
  PBDB -.阻断.-> S
  S360[360 搜索的 B2B 用法：站长平台与站点地图只助抓取，身份靠官方地址段核对] --> I
  S360 --> S
  S360 --> C
  PS360[360 搜索把提交当收录、拿域名反查判蜘蛛真伪或误挡蜘蛛误判] -.阻断.-> I
  PS360 -.阻断.-> S
  SOG[搜狗的 B2B 用法：先验证再管资源，抓取规则改动几周才见效，提交不保证收录] --> I
  SOG --> S
  SOG --> C
  PSOG[搜狗把填反馈表当收录、改规则几天无变化就断定不遵守或误挡蜘蛛误判] -.阻断.-> I
  PSOG -.阻断.-> S
  SHMB[神马的 B2B 用法：先验证再用站长工具，站点地图不保证抓取索引也不影响排名] --> I
  SHMB --> S
  SHMB --> C
  PSHMB[神马把提交站点地图当收录排名、响应式站交移动适配或按蜘蛛标识开白名单误判] -.阻断.-> I
  PSHMB -.阻断.-> S
  TTS[头条搜索的 B2B 用法：先文件验证再交 XML 站点地图，提交不决定索引与排名，蜘蛛身份靠反向域名核对] --> I
  TTS --> S
  TTS --> C
  PTTS[头条搜索把交站点地图当收录排名、按标识字符串认蜘蛛或拿索引量当出现误判] -.阻断.-> I
  PTTS -.阻断.-> S
  QKS[夸克搜索的 B2B 用法：未找到官方站长提交入口，可核实的阿里侧路径是神马站长平台，同步不等于夸克收录] --> I
  QKS --> S
  QKS --> C
  PQKS[夸克搜索找提交入口、把买搜索服务当交网址或把神马同步当夸克收录误判] -.阻断.-> I
  PQKS -.阻断.-> S
  OAI[OpenAI 三个爬虫的 B2B 用法：搜索引用看 OAI-SearchBot，训练看 GPTBot，用户触发看 ChatGPT-User，三者独立设置] --> I
  OAI --> S
  OAI --> C
  POAI[把挡 GPTBot 当退出 ChatGPT 搜索、拿 ChatGPT-User 当收录开关或用内容信号代替官方标签误判] -.阻断.-> I
  POAI -.阻断.-> S
  PPX[Perplexity 两个代理的 B2B 用法：搜索出现看 PerplexityBot，用户触发看 Perplexity-User，两者都不训练] --> I
  PPX --> S
  PPX --> C
  PPPX[把挡 PerplexityBot 当拒绝训练、拿 Perplexity-User 当收录开关或指望抓取规则挡住用户触发访问误判] -.阻断.-> I
  PPPX -.阻断.-> S
  ANT[Anthropic 三个爬虫的 B2B 用法：搜索看 Claude-SearchBot，训练看 ClaudeBot，用户触发看 Claude-User 且抓取规则能管它] --> I
  ANT --> S
  ANT --> C
  PANT[把挡 ClaudeBot 当退出 Claude 搜索、拿内容信号当不训练信号或靠封地址退出误判] -.阻断.-> I
  PANT -.阻断.-> S
  APL[苹果爬虫的 B2B 用法：搜索出现看 Applebot，训练看 Applebot-Extended 标签，人工智能回答上下文看 nosnippet] --> I
  APL --> S
  APL --> C
  PAPL[把 Applebot-Extended 当训练爬虫、挡它当退出苹果搜索或拿训练标签管回答上下文误判] -.阻断.-> I
  PAPL -.阻断.-> S
  MTAC[Meta 五个爬虫的 B2B 用法：分享卡片看 FacebookExternalHit，Meta AI 引用看 Meta-WebIndexer，训练看 Meta-ExternalAgent，用户触发与安全检查可能绕过抓取规则] --> I
  MTAC --> S
  MTAC --> C
  PMTAC[把 Meta 五个爬虫当一个开关、为拒训练连带挡分享卡片与引用或靠抓取规则挡用户触发误判] -.阻断.-> I
  PMTAC -.阻断.-> S
  CCB[Common Crawl 爬虫 CCBot 的 B2B 用法：它不是某家人工智能公司的爬虫，而是公开存档，挡它同时挡下游训练与搜索索引使用者] --> I
  CCB --> S
  CCB --> C
  PCCB[把 CCBot 当某家训练爬虫打包全挡、放行当进存档被引用或不核身份认冒充者误判] -.阻断.-> I
  PCCB -.阻断.-> S
  AMZ[亚马逊三个爬虫的 B2B 用法：训练看 Amazonbot，搜索出现看 Amzn-SearchBot，用户触发看 Amzn-User 且抓取规则可能管不住它] --> I
  AMZ --> S
  AMZ --> C
  PAMZ[把亚马逊三个爬虫当一个开关、为拒训练连带挡搜索出现或靠抓取规则挡用户触发误判] -.阻断.-> I
  PAMZ -.阻断.-> S
  COH[Cohere 爬虫的 B2B 用法：官方目前没有训练爬虫名单，示例名 Coherebot 不是现行开关，第三方 cohere-ai 说法只作候选] --> I
  COH --> S
  COH --> C
  PCOH[把第三方 cohere-ai 名单当官方训练爬虫、把示例名 Coherebot 当现行开关误判] -.阻断.-> I
  PCOH -.阻断.-> S
  YBOT[You.com 爬虫 YouBot 的 B2B 用法：它是搜索索引爬虫不是训练开关，身份靠签名、反向域名与地址段三核对] --> I
  YBOT --> S
  YBOT --> C
  PYBOT[把 YouBot 当训练爬虫挡掉、放行当保证引用或按自称标识开白名单误判] -.阻断.-> I
  PYBOT -.阻断.-> S
  MIS[Mistral 三个爬虫的 B2B 用法：搜索索引看 MistralAI-Index，用户触发看 MistralAI-User，训练看 MistralAI-Training 且可单独禁止] --> I
  MIS --> S
  MIS --> C
  PMIS[把 Mistral 三个爬虫当一个开关、为拒训练连带挡搜索索引与用户触发或拿旧说法当无训练爬虫误判] -.阻断.-> I
  PMIS -.阻断.-> S
  XAI[xAI／Grok 爬虫的 B2B 用法：官方只确认网页搜索会浏览页面，未公布爬虫标识、抓取规则口径与地址清单，第三方 GrokBot 等名称只作候选] --> I
  XAI --> S
  XAI --> C
  PXAI[把第三方 GrokBot／xAI-SearchBot 名称当官方开关、写了规则当已挡住或放行当保证引用误判] -.阻断.-> I
  PXAI -.阻断.-> S
  DSK[DeepSeek 的 B2B 用法：官方只确认搜索功能与第三方搜索接口，未公布爬虫标识，第三方 DeepSeekBot 等名称只作候选] --> I
  DSK --> S
  DSK --> C
  PDSK[把第三方 DeepSeekBot／DeepSeek-Bot 名称当官方开关、写了规则当已挡住或放行当保证被引用误判] -.阻断.-> I
  PDSK -.阻断.-> S
  KIMI[Kimi 三个爬虫的 B2B 用法：训练看 KimiBot，搜索索引看 Kimi-SearchBot，用户触发看 Kimi-User 且抓取规则可能管不住它] --> I
  KIMI --> S
  KIMI --> C
  PKIMI[把 Kimi 三个爬虫当一个开关、为拒训练连带挡搜索索引与用户触发或封地址段误判] -.阻断.-> I
  PKIMI -.阻断.-> S
  QWEN[千问／Qwen 的 B2B 用法：官方确认联网搜索与公开互联网训练数据，未公布爬虫标识，第三方 QwenBot／TongyiBot 名称只作候选] --> I
  QWEN --> S
  QWEN --> C
  PQWEN[把第三方 QwenBot／TongyiBot 名称当官方开关、写了规则当已挡住或同集团收录当千问已覆盖误判] -.阻断.-> I
  PQWEN -.阻断.-> S
  DBB[豆包／字节跳动的 B2B 用法：Bytespider 一个标识兼头条搜索与模型训练，无单独训练开关，第三方 Doubaobot 名称只作候选] --> I
  DBB --> S
  DBB --> C
  PDBB[把 Bytespider 当可分开的训练开关、照第三方 Doubaobot 名单写规则或拿头条出现代报豆包引用误判] -.阻断.-> I
  PDBB -.阻断.-> S
  WXB[文心／ERNIE 的 B2B 用法：百度官方爬虫表只有 Baiduspider 系列，未公布 ERNIEBot／YiyanBot 标识，第三方名称只作候选] --> I
  WXB --> S
  WXB --> C
  PWXB[把第三方 ERNIEBot／YiyanBot 名称当官方开关、为挡文心误伤 Baiduspider 或拿百度出现代报文心引用误判] -.阻断.-> I
  PWXB -.阻断.-> S
  HYS[腾讯混元／元宝的 B2B 用法：官方只公布训练爬虫 HySpider，未公布元宝搜索爬虫，第三方 YuanbaoBot 名称只作候选] --> I
  HYS --> S
  HYS --> C
  PHYS[把 HySpider 当元宝搜索开关、照第三方 YuanbaoBot 名单写规则或拿搜狗出现代报元宝引用误判] -.阻断.-> I
  PHYS -.阻断.-> S
  GLMB[智谱 GLM 的 B2B 用法：官方训练摘要点名 GLMBot 并称设计上遵守抓取规则，未公布标识字符串与地址清单，第三方 ChatGLM-Spider 只作候选] --> I
  GLMB --> S
  GLMB --> C
  PGLMB[把 GLMBot 当清言搜索开关、照第三方 ChatGLM-Spider 名单写规则或写了分组就报已挡住误判] -.阻断.-> I
  PGLMB -.阻断.-> S
  KAGI[Kagi 搜索的 B2B 用法：自有索引加多方来源，Kagibot 无专属规则时跟随 Googlebot 规则，挡爬虫不等于退出结果] --> I
  KAGI --> S
  KAGI --> C
  PKAGI[把挡 Kagibot 当退出 Kagi、以为通配禁止挡得住 Kagibot 或放行当保证出现误判] -.阻断.-> I
  PKAGI -.阻断.-> S
  MRGB[Marginalia 搜索的 B2B 用法：自有抓取只做英语且偏非商业，中国等地区 IP 受额外审查，未出现先查主机与发现不先改站] --> I
  MRGB --> S
  MRGB --> C
  PMRGB[Marginalia 未出现先归因中国 IP、为小索引换主机或把提交当收录保证误判] -.阻断.-> I
  PMRGB -.阻断.-> S
  SEMRB[SemrushBot 的 B2B 用法：十个工具爬虫各有开关，挡它不影响谷歌收录，只影响工具里看不看得见本站] --> I
  SEMRB --> S
  SEMRB --> C
  PSEMRB[挡 SemrushBot 当伤排名或防竞品、只写一个分组报已挡住全部误判] -.阻断.-> I
  PSEMRB -.阻断.-> S
  MJ12[MJ12bot 的 B2B 用法：分布式链接图谱爬虫，专属分组优先于通配，挡它只影响 Majestic 工具里看不看得见本站] --> I
  MJ12 --> S
  MJ12 --> C
  PMJ12[按 IP 封 MJ12bot、宽带地址当冒充或专属分组以为通配自动叠加误判] -.阻断.-> I
  PMJ12 -.阻断.-> S
  DOTB[DotBot 的 B2B 用法：Moz 链接索引爬虫，改抓取规则要等下一轮索引抓取，挡它只影响 Moz 工具里看不看得见本站] --> I
  DOTB --> S
  DOTB --> C
  PDOTB[挡 DotBot 当伤排名或防竞品、改了抓取规则以为立刻生效或把 Rogerbot 当 DotBot 误判] -.阻断.-> I
  PDOTB -.阻断.-> S
  AHRB[AhrefsBot 的 B2B 用法：它同时供 Ahrefs 工具与 Yep 搜索，挡它不只是挡工具数据，审计爬虫另有开关] --> I
  AHRB --> S
  AHRB --> C
  PAHRB[把 AhrefsBot 当纯工具爬虫挡掉、把 SiteAudit 当 AhrefsBot 或改规则以为立刻生效误判] -.阻断.-> I
  PAHRB -.阻断.-> S
  PINB[Pinterestbot 的 B2B 用法：它既收录本站内容进 Pinterest 发现，又回抓 Pin 落地页更新信息与清坏链，挡它连带发现面与存量 Pin] --> S
  PINB --> C
  PINB --> I
  PPINB[把 Pinterestbot 当纯工具爬虫挡掉、写大抓取延迟降载或以为挡它不影响已发 Pin 误判] -.阻断.-> S
  PPINB -.阻断.-> C
  LINKB[LinkedInBot 的 B2B 用法：官方只公布分享预览要什么，不公布爬虫本身，挡它与缓存天数都不能凭第三方说法定版] --> S
  LINKB --> C
  PLINKB[把 LinkedInBot 当官方公布爬虫挡掉、按标识开白名单或等缓存天数自动更新误判] -.阻断.-> S
  PLINKB -.阻断.-> C
  SLKB2[Slack 链接预览抓取者的 B2B 用法：官方明说不遵守抓取规则，写禁止行挡不住也解释不了预览缺失，三个标识分工不同] --> S
  SLKB2 --> C
  PSLKB2[给 Slack 写禁止行挡预览、写允许行修预览或把三个标识混为一谈误判] -.阻断.-> S
  PSLKB2 -.阻断.-> C
  DISC444[Discordbot 的 B2B 用法：官方公布标识与十秒抓取门槛，不公布是否遵守抓取规则，超限有些是截断有些是整卡不出] --> S
  DISC444 --> C
  PDISC444[把 Discordbot 禁止行当已挡住、按标识开白名单或超限整卡不出误判标签没写] -.阻断.-> S
  PDISC444 -.阻断.-> C
  TG445[Telegram 链接预览的 B2B 用法：官方只公布预览字段，不公布抓取者标识与缓存刷新口径，第三方说法只作候选] --> S
  TG445 --> C
  PTG445[把 Telegram 第三方抓取标识当官方口径、写规则挡预览或旧卡判修改无效误判] -.阻断.-> S
  PTG445 -.阻断.-> C
  DIR446[目录候选表首批三家四关筛选：Europages 先核中国公司资格，Fibre2Fashion 审核与承接未过关，ThomasNet 维持不进] --> S
  DIR446 --> C
  DIR446 --> DIR
  PDIR446[把目录先铺清单当已过四关、资格未核就注册或弱审核目录当背书误判] -.阻断.-> S
  PDIR446 -.阻断.-> C
  EUR447[Europages 中国公司资格证据分级：中国公司在册不等于可自助注册，税号必填与国家不可改是注册前两道硬门槛] --> S
  EUR447 --> C
  EUR447 --> DIR
  PEUR447[把 Europages 中国公司在册当中国可自助注册、税号与国家字段未核就提交误判] -.阻断.-> S
  PEUR447 -.阻断.-> C
  B2B448[B2BMAP 四关筛选：中国营业执照在官方验证清单内，但免费验证与付费徽章口径冲突、免费官网链接未明] --> S
  B2B448 --> C
  B2B448 --> DIR
  PB2B448[把 B2BMAP 免费验证说法当免费拿徽章、官网链接未核就注册误判] -.阻断.-> S
  PB2B448 -.阻断.-> C
  TK449[TradeKey 四关筛选：中国免费帽类条目在册，但免费会员官方明示未经验证，只作候选不作背书] --> S
  TK449 --> C
  TK449 --> DIR
  PTK449[把 TradeKey 免费条目当企业背书、官网字段当可点链接误判] -.阻断.-> S
  PTK449 -.阻断.-> C
  GS450[Global Sources 四关筛选：免费营销站与验证供应商是两回事，免费档权利未明前不作背书] --> S
  GS450 --> C
  GS450 --> DIR
  PGS450[把 Global Sources 免费营销站当验证供应商、产品页在册当官网到达误判] -.阻断.-> S
  PGS450 -.阻断.-> C
  MIC451[中国制造网四关筛选：审核供应商绑定付费会员，免费档只作候选不作背书] --> S
  MIC451 --> C
  MIC451 --> DIR
  PMIC451[把中国制造网免费会员当审核供应商、类目繁荣当免费能见度误判] -.阻断.-> S
  PMIC451 -.阻断.-> C
  TF452[TradeFord 四关筛选：官方条款明文不保证信息准确，免费档只作候选不作背书] --> S
  TF452 --> C
  TF452 --> DIR
  PTF452[把 TradeFord 在册条目当平台背书、方案文案当免费额度误判] -.阻断.-> S
  PTF452 -.阻断.-> C
  FD453[Freshdi 四关筛选：免费档能看需求发报价，但买家详情与匹配被会员挡住，自排第一不作证据] --> S
  FD453 --> C
  FD453 --> DIR
  PFD453[把 Freshdi 自排第一当背书、免费能发报价当能拿到买家资料误判] -.阻断.-> S
  PFD453 -.阻断.-> C
  BCO454[B2BCO 四关筛选：免费注册不限量发产品，但无公开定价页、验证标准未公开、帽类买家需求为空，免费档只作候选不作背书] --> S
  BCO454 --> C
  BCO454 --> DIR
  PBCO454[把 B2BCO 不限量发产品当能见度、验证说法当平台背书误判] -.阻断.-> S
  PBCO454 -.阻断.-> C
  IBU455[IbaadU 四关筛选：免费档可发产品但无核查徽章且成交抽佣，核查标准公开是加分，中国厂家资格与帽类需求未核实] --> S
  IBU455 --> C
  IBU455 --> DIR
  PIBU455[把 IbaadU 核查标准公开当免费条目已核查、免费上架当零成本展示误判] -.阻断.-> S
  PIBU455 -.阻断.-> C
  ABR456[Abraa 四关筛选：免费档不限量发产品但无可见联系方式、无验证徽章、无搜索排名，帽类需求未检出] --> S
  ABR456 --> C
  ABR456 --> DIR
  PABR456[把 Abraa 不限量上架当能见度、在册条目当平台背书误判] -.阻断.-> S
  PABR456 -.阻断.-> C
  AMB457[Ambesa 四关筛选：泛非定位面向非洲企业，中国厂家资格未核实，免费额度登记与官方说法冲突，帽类需求未检出] --> S
  AMB457 --> C
  AMB457 --> DIR
  PAMB457[把 Ambesa 泛非覆盖当中国厂家可入驻、免费微店当官网承接误判] -.阻断.-> S
  PAMB457 -.阻断.-> C
  WLW458[WLW 四关筛选：德语区专业买家对口，但免费标准档只有旧文依据、合同自动续约，中国厂家资格与帽类需求未核实] --> S
  WLW458 --> C
  WLW458 --> DIR
  PWLW458[把 WLW 旧文免费标准档当现行免费入驻、德语区买家量当帽类询盘误判] -.阻断.-> S
  PWLW458 -.阻断.-> C
  TG459[TendersGo 四关筛选：免费 1 店 10 产品核实成立，但条款明文不核查不背书，招投标主业与帽类需求未检出] --> S
  TG459 --> C
  TG459 --> DIR
  PTG459[把 TendersGo 免费虚拟店当已验证背书、招投标覆盖当帽类买家需求误判] -.阻断.-> S
  PTG459 -.阻断.-> C
  SG460[SupplierGO 四关筛选：免费入驻与棒球帽供给成立，但免费 100 个额度无官方明文、验证标识标准未公开、更名残留未清] --> S
  SG460 --> C
  SG460 --> DIR
  PSG460[把 SupplierGO 免费 100 个登记当官方额度、已验证标识当平台背书误判] -.阻断.-> S
  PSG460 -.阻断.-> C
  FAIRE461[Faire 四关筛选：帽类零售需求在场，但这是现货品牌批发交易市场、不是定制代工询盘渠道，中国主体资格未核实] --> S
  FAIRE461 --> C
  FAIRE461 --> DIR
  PFAIRE461[把 Faire 现货品牌批发市场当定制代工询盘渠道、帽类买家在场当定制需求误判] -.阻断.-> S
  PFAIRE461 -.阻断.-> C
  BV462[BizVibe 四关筛选：免费计划存在但注册须绑信用卡、试用扣费口径冲突，商品页明文禁止放官网链接，现货库存要求与定制代工错位] --> S
  BV462 --> C
  BV462 --> DIR
  PBV462[把 BizVibe 免费计划当免费入驻、忽略绑卡与官网链接明文禁止误判] -.阻断.-> S
  PBV462 -.阻断.-> C
  ESG463[Exporters.sg 四关筛选：全球横向市场定位成立，但免费与 30 天试用口径未获官方明文印证，认证绑定付费会员，条款明文不预审不保证，帽类需求未检出] --> S
  ESG463 --> C
  ESG463 --> DIR
  PESG463[把 Exporters.sg 试用与免费说法当官方口径、评级当平台背书误判] -.阻断.-> S
  PESG463 -.阻断.-> C
  TW464[TradeWheel 四关筛选：免费建档发产品与官网字段成立，但电话区号、审核标准与帽类需求未核实，免费条目不作背书] --> S
  TW464 --> C
  TW464 --> DIR
  PTW464[把 TradeWheel 免费建档与审核通过当资格已通、平台背书误判] -.阻断.-> S
  PTW464 -.阻断.-> C
  SUPL465[Supl.biz 四关筛选：俄语区询价撮合定位成立，但中国供应商资格、免费额度与帽类需求未核实，演示档不作入驻] --> S
  SUPL465 --> C
  SUPL465 --> DIR
  PSUPL465[把 Supl.biz 买家接受中国报价与演示档当资格已通、平台背书误判] -.阻断.-> S
  PSUPL465 -.阻断.-> C
  OPT466[OptList 四关筛选：俄语批发目录定位成立，但中国供应商资格、免费额度、帽类需求与官网链接未核实，第三方免费说法不作入驻] --> S
  OPT466 --> C
  OPT466 --> DIR
  POPT466[把 OptList 第三方免费卡与验证说法当资格已通、平台背书误判] -.阻断.-> S
  POPT466 -.阻断.-> C
  FTO467[Foreign Trade Online 四关筛选：官方明文会员与基础服务免费、无金牌会员，但付费推广与终身会员并存，帽类需求与官网链接未核实，免费不作背书] --> S
  FTO467 --> C
  FTO467 --> DIR
  PFTO467[把 Foreign Trade Online 官方免费说法当帽类需求已成立、平台背书误判] -.阻断.-> S
  PFTO467 -.阻断.-> C
  TMA468[themarket.africa 四关筛选：官方明文仍在上线前抢先体验、面向非洲卖家的分类信息平台，免费发帖不等于中国厂家可入驻获客] --> S
  TMA468 --> C
  TMA468 --> DIR
  PTMA468[把 themarket.africa 抢先体验报名与免费发帖当已上线可入驻获客、平台背书误判] -.阻断.-> S
  PTMA468 -.阻断.-> C
  PP469[Parceria Positiva 四关筛选：公开搜索未定位到可核的官方平台主体，名称为葡语通用词，清单登记不能当可入驻渠道] --> S
  PP469 --> C
  PP469 --> DIR
  PPP469[把 Parceria Positiva 清单登记与同名搜索结果当可入驻平台、平台背书误判] -.阻断.-> S
  PPP469 -.阻断.-> C
  ABP470[Africa Business Pages 四关筛选：官方免费条目明文面向非洲企业，帽类条目与中国公司样本存在，但中国厂家免费资格、验证标准与官网链接未核实] --> S
  ABP470 --> C
  ABP470 --> DIR
  PABP470[把 Africa Business Pages 面向非洲企业的免费条目与验证标识当中国厂家可免费入驻、平台背书误判] -.阻断.-> S
  PABP470 -.阻断.-> C
  FOR471[Forie 四关筛选：forie.com 现为 TurkishExporter 土耳其出口平台，免费注册不等于免费获客，中国厂家资格与帽类需求未核实] --> S
  FOR471 --> C
  FOR471 --> DIR
  PFOR471[把 Forie 免费注册与土耳其出口平台定位当中国厂家可免费获客、平台背书误判] -.阻断.-> S
  PFOR471 -.阻断.-> C
  IND472[Indonetwork 四关筛选：印尼本土企业目录与 B2B 市场，免费会员未验证且搜索优先位靠付费档位，中国厂家资格与帽类买家需求未核实] --> S
  IND472 --> C
  IND472 --> DIR
  PIND472[把 Indonetwork 免费会员与帽类供给条目当中国厂家可免费获客、平台背书误判] -.阻断.-> S
  PIND472 -.阻断.-> C
  MDS473[MyDeal Saathi 四关筛选：观望清单只有名称，公开搜索未定位到对应 B2B 平台官方主体，四关均未过] --> S
  MDS473 --> C
  MDS473 --> DIR
  PMDS473[把 MyDeal Saathi 清单名称当可入驻的免费 B2B 平台、近名主体误认误判] -.阻断.-> S
  PMDS473 -.阻断.-> C
  NAA474[Naayatrade 四关筛选：印度本土 B2B 市场卖家须 GST 与 PAN，中国厂家资格未核实，帽类需求未检出] --> S
  NAA474 --> C
  NAA474 --> DIR
  PNAA474[把 Naayatrade 免费上架 20 个与已验证说法当中国厂家可免费获客、平台背书误判] -.阻断.-> S
  PNAA474 -.阻断.-> C
  IM475[IndiaMART 四关筛选：免费卖家账号面向印度卖家、须 10 位手机号验证码，帽类供给在场但中国厂家资格与进口采购意向未核实] --> S
  IM475 --> C
  IM475 --> DIR
  PIM475[把 IndiaMART 免费卖家账号与帽类供给条目当中国厂家可免费获客、平台背书误判] -.阻断.-> S
  PIM475 -.阻断.-> C
  IMP476[Impexly 四关筛选：官网安全证书已过期被浏览器拦截，免费与验证说法只有旧缓存副本，帽类需求未检出] --> S
  IMP476 --> C
  IMP476 --> DIR
  PIMP476[把 Impexly 旧缓存的免费开户与验证徽章说法当现行可入驻、绕过证书警告注册误判] -.阻断.-> S
  PIMP476 -.阻断.-> C
  MLA477[Market Link Africa 四关筛选：只有 2023 年尼日利亚目录上线报道，未定位到可核官网与现行注册口径，帽类需求未检出] --> S
  MLA477 --> C
  MLA477 --> DIR
  PMLA477[把 Market Link Africa 2023 年报道的免费注册说法当现行可入驻、同名主体误认误判] -.阻断.-> S
  PMLA477 -.阻断.-> C
  FLG478[Flagma 四关筛选：分类广告平台官方明文不核信息准确性，广告禁放联系方式与官网链接，帽类条目在场但进口采购意向未核实] --> S
  FLG478 --> C
  FLG478 --> DIR
  PFLG478[把 Flagma 分类广告在册当平台背书、在广告里塞官网链接导流误判] -.阻断.-> S
  PFLG478 -.阻断.-> C
  GD479[谷歌发现流量的 B2B 用法：收录即自动有资格、无需特殊标记，表单与产品页不作主攻，案例与指南文章配大图承接] --> S
  GD479 --> C
  PGD479[把谷歌发现流量当要开通的渠道、拿报价表单页去追或把展示当询盘误判] -.阻断.-> S
  PGD479 -.阻断.-> C
  GN480[谷歌新闻的 B2B 用法：无申请入口、出版页自动生成，工厂内容不作新闻主攻，透明信息顺手补齐] --> S
  GN480 --> C
  PGN480[把谷歌新闻当要申请开通的渠道、拿工厂内容改新闻稿去够资格或把新闻展示当询盘误判] -.阻断.-> S
  PGN480 -.阻断.-> C
  GWS481[谷歌网页故事的 B2B 用法：须有效 AMP 且纯广告故事不合格，工厂不单独建故事线，真实案例素材复用才考虑] --> S
  GWS481 --> C
  PGWS481[把谷歌网页故事当广告位批量生成、纯产品招揽拼故事或把故事展示当询盘误判] -.阻断.-> S
  PGWS481 -.阻断.-> C
  WAB482[WhatsApp 的 B2B 用法：买家先开口承接为主，商业广播是付费且限地区，群发不算发现] --> C
  WAB482 --> Q
  PWAB482[把 WhatsApp 通讯录当获客名单群发、商业广播当免费发现渠道或送达当询盘误判] -.阻断.-> C
  PWAB482 -.阻断.-> Q
  GAIO483[谷歌人工智能概览与人工智能模式的 B2B 用法：收录加摘要资格加纳入开关，没有专用文件与标记捷径] --> S
  GAIO483 --> C
  PGAIO483[把 llms.txt 与专用标记当谷歌人工智能引用捷径、收录未成立就追引用或展示当询盘误判] -.阻断.-> S
  PGAIO483 -.阻断.-> C
  BAIP484[必应人工智能引用报告的 B2B 用法：引用次数不是点击也不是排名，接地查询只是抽样] --> S
  BAIP484 --> C
  PBAIP484[把必应人工智能引用次数当点击或排名、接地查询抽样当全量误判] -.阻断.-> S
  PBAIP484 -.阻断.-> C
  CGS485[ChatGPT 搜索的 B2B 用法：问题会被改写成多条查询送给搜索伙伴，放行只是资格不保证出现] --> S
  CGS485 --> C
  PCGS485[把放行 OAI-SearchBot 当保证被 ChatGPT 引用、拿一次抽查没出现断言没资格或引用当询盘误判] -.阻断.-> S
  PCGS485 -.阻断.-> C
  PXS486[Perplexity 搜索的 B2B 用法：实时搜索加编号引用，来源标签评全站且无标签不等于低质] --> S
  PXS486 --> C
  PPXS486[把 Perplexity 无来源标签当低质或被降权、普通搜索与深度研究抽查混账或引用当询盘误判] -.阻断.-> S
  PPXS486 -.阻断.-> C
  CLW487[Claude 网页搜索的 B2B 用法：开关在买家手里，每条回答带引用，图片结果走必应且带来源链接] --> S
  CLW487 --> C
  PCLW487[把 Claude 没联网回答当搜索没收录、给链接直读当自然引用或引用当询盘误判] -.阻断.-> S
  PCLW487 -.阻断.-> C
  GEM488[Gemini 应用与深度研究的 B2B 用法：来源按钮不是每条回答都有，深度研究默认含谷歌搜索但买家可关掉] --> S
  GEM488 --> C
  PGEM488[把 Gemini 没来源按钮当没收录、关搜索的深度研究报告当资格判定或引用当询盘误判] -.阻断.-> S
  PGEM488 -.阻断.-> C
  MAI489[Meta AI 回答的 B2B 用法：来源在回答下方点开，公开帖子与网页同池被引用，入口在买家已用的应用里] --> S
  MAI489 --> C
  PMAI489[把 Meta AI 没点开来源当没被引用、公开帖子引用当官网收录或引用当询盘误判] -.阻断.-> S
  PMAI489 -.阻断.-> C
  GRK490[Grok 回答的 B2B 用法：是否联网由它自己决定，X 公开帖子与网页同池，引用不保证每条都有] --> S
  GRK490 --> C
  PGRK490[把 Grok 没联网回答当没收录、X 帖子引用当官网收录或引用当询盘误判] -.阻断.-> S
  PGRK490 -.阻断.-> C
  VIB491[Mistral Vibe（原 Le Chat）回答的 B2B 用法：联网开关在买家手里，新闻走通讯社，引用带地球图标与来源面板] --> S
  VIB491 --> C
  PVIB491[把 Mistral Vibe 没开联网当没收录、新闻通讯社回答当官网判定或贴链接直读当自然引用误判] -.阻断.-> S
  PVIB491 -.阻断.-> C
  DSK492[DeepSeek 回答的 B2B 用法：是否联网由模型判断，深度思考会打开网页，贴链接直读与自然搜索分开记] --> S
  DSK492 --> C
  PDSK492[把 DeepSeek 没联网回答当没收录、贴链接直读当自然引用或搜索接口自研当消费端已切换误判] -.阻断.-> S
  PDSK492 -.阻断.-> C
  KIM493[Kimi 回答的 B2B 用法：联网开关开启后仍由模型决定是否搜索，来源按相关性、权威性、时效性筛选，贴链接直读与自然引用分开记] --> S
  KIM493 --> C
  PKIM493[把 Kimi 开关没开或开了没搜索当没收录、提及当引用或贴链接直读当自然引用误判] -.阻断.-> S
  PKIM493 -.阻断.-> C
  QW494[千问回答的 B2B 用法：识别到联网意图或买家主动选择才搜索第三方公开来源并显示参考来源，开发者接口的强制搜索不代报消费端] --> S
  QW494 --> C
  PQW494[把千问没触发联网当没收录、开发者接口来源清单当消费端自然引用或同集团收录当千问已覆盖误判] -.阻断.-> S
  PQW494 -.阻断.-> C
  DB495[豆包回答的 B2B 用法：消费端触发口径官方原文未直读只作候选，开发者侧豆包搜索源与头条、抖音来源分开配置，接口引用不代报消费端] --> S
  DB495 --> C
  PDB495[把豆包协议转引当官方已核实、开发者接口来源清单当消费端自然引用或头条出现当豆包已覆盖误判] -.阻断.-> S
  PDB495 -.阻断.-> C
  WX496[文心回答的 B2B 用法：官方只核实 Baiduspider 开关，消费端触发与千帆接口搜索口径未直读只作候选，百度搜索出现不代报文心引用] --> S
  WX496 --> C
  PWX496[把文心接口转引当官方已核实、百度搜索出现当文心已引用或接口来源清单当消费端自然引用误判] -.阻断.-> S
  PWX496 -.阻断.-> C
  YB497[元宝回答与元宝搜索的 B2B 用法：消费端覆盖全网网页与公众号、视频号，企业接口暂不支持公众号，HySpider 只是训练开关] --> S
  YB497 --> C
  PYB497[把元宝消费端覆盖当企业接口可用、公众号出现当官网被引用或 HySpider 放行当元宝会引用误判] -.阻断.-> S
  PYB497 -.阻断.-> C
  MT498[秘塔AI搜索回答的 B2B 用法：非人工检索第三方网页生成回答，不想被搜到靠按协议联系，官方未公布爬虫标识与抓取规则口径] --> S
  MT498 --> C
  PMT498[把秘塔协议没写爬虫当不遵守抓取规则、改标记当已退出或引用当背书误判] -.阻断.-> S
  PMT498 -.阻断.-> C
  QK499[夸克AI搜索回答的 B2B 用法：非人工检索第三方网页或用户上传内容生成回答，搜索出现不代报回答引用，协议未公布站长开关] --> S
  QK499 --> C
  PQK499[把夸克搜索出现当回答已引用、同集团当同口径或引用当背书误判] -.阻断.-> S
  PQK499 -.阻断.-> C
  SP500[谷歌垃圾内容政策的 B2B 用法：市场页先过门槛页判定、批量页看目的与价值不看工具、客座投稿看是否借宿主排名信号] --> I
  SP500 --> S
  SP500 --> C
  PSP500[把批量市场页当覆盖、改写当原创或客座稿多站分发当获客误判] -.阻断.-> I
  PSP500 -.阻断.-> S
  PSP500 -.阻断.-> C
  PF501[谷歌以人为本内容的 B2B 用法：强页先过自检问题、谁与怎么做与为什么三问，不靠字数与日期续命] --> S
  PF501 --> C
  PPF501[把补字数、改日期或追 E-E-A-T 分数当强页达标误判] -.阻断.-> S
  PPF501 -.阻断.-> C
  CU502[谷歌核心更新的 B2B 用法：掉位先等推出完成再比对，小掉不动、大掉才全站自检，不做快速修复] --> S
  CU502 --> C
  PCU502[把核心更新掉位当处罚、中途改页或快速修复求恢复误判] -.阻断.-> S
  PCU502 -.阻断.-> C
  SE503[谷歌搜索基本要素的 B2B 用法：三件套只给资格不给保证，技术三条是最低门槛，出现在搜索里不花钱] --> I
  SE503 --> S
  SE503 --> C
  PSE503[把满足基本要素当保证收录、把技术达标当排名达标或信付费进搜索误判] -.阻断.-> I
  PSE503 -.阻断.-> S
  PSE503 -.阻断.-> C
  SG504[谷歌搜索优化入门指南的 B2B 用法：先查已收录再动手，改动等几周再判，不追官方明说不用管的项] --> I
  SG504 --> S
  SG504 --> C
  PSG504[把入门指南当排名秘诀、不查已收录就改页或追官方明说不用管的项误判] -.阻断.-> I
  PSG504 -.阻断.-> S
  PSG504 -.阻断.-> C
  HW505[谷歌搜索工作原理的 B2B 用法：抓取、索引、呈现三阶段分开判定，已收录不等于会被呈现] --> I
  HW505 --> S
  HW505 --> C
  PHW505[把已发现当已抓取、已收录当会呈现或付费能加快抓取排名误判] -.阻断.-> I
  PHW505 -.阻断.-> S
  PHW505 -.阻断.-> C
  US506[谷歌网址结构的 B2B 用法：新页网址先过可抓取三条，再谈好懂，参数爆炸先挡后修] --> I
  US506 --> S
  US506 --> C
  PUS506[把改网址当优化、参数页当覆盖或片段切换当新页误判] -.阻断.-> I
  PUS506 -.阻断.-> S
  PUS506 -.阻断.-> C
  FN507[谷歌分面导航的 B2B 用法：先决定筛选网址要不要进搜索，不要就挡抓取，要就守三条] --> I
  FN507 --> S
  FN507 --> C
  PFN507[把筛选组合当页面覆盖、用规范标记或不跟随当已挡抓取误判] -.阻断.-> I
  PFN507 -.阻断.-> S
  PFN507 -.阻断.-> C
  ES508[谷歌电商出现面的 B2B 用法：六个面分开判定，询价站先守搜索与图片，不为购物面编价格] --> I
  ES508 --> S
  ES508 --> C
  PES508[把六个出现面当一件事、为购物面编价格或拿地图商家出现顶产品展示误判] -.阻断.-> I
  PES508 -.阻断.-> S
  PES508 -.阻断.-> C
  FV509[谷歌收藏来源的 B2B 用法：先查域名能否被选，再谈按钮；这是读者个性化，不是排名开关] --> S
  FV509 --> C
  PFV509[把收藏按钮当排名开关、没查资格先装按钮或拿徽章当引用保证误判] -.阻断.-> S
  PFV509 -.阻断.-> C
  TD510[谷歌搜索流量下降的 B2B 用法：先分清是数据、需求还是本站问题，再动手；小站先看有没有量可掉] --> S
  TD510 --> C
  PTD510[把数据异常、季节下跌或小样本波动当本站故障大改误判] -.阻断.-> S
  PTD510 -.阻断.-> C
  FS511[谷歌精选摘要的 B2B 用法：不能标记申请，只能由系统提升；退出分三档，低上限不保证] --> S
  FS511 --> C
  PFS511[把精选摘要当可标记申请、调低长度上限当保证退出或出现当询盘保证误判] -.阻断.-> S
  PFS511 -.阻断.-> C
  CB512[谷歌抓取预算的 B2B 用法：小站先判网址清单是不是被垃圾网址撑大，不把低收录先归咎于预算不够] --> I
  CB512 --> S
  PCB512[把低收录先归咎于抓取预算不够、拿抓取次数当健康线或无过载证据就加服务器误判] -.阻断.-> I
  PCB512 -.阻断.-> S
  SCP513[站长后台资源类型的 B2B 用法：先确认看的是域名资源还是网址前缀资源，再读收录与展示数字] --> I
  SCP513 --> S
  SCP513 --> C
  PSCP513[拿错资源的数字报整站、资源里没有就报没收录或删验证标记导致权限过期误判] -.阻断.-> I
  PSCP513 -.阻断.-> S
  PSCP513 -.阻断.-> C
  SCU514[站长后台用户与权限的 B2B 用法：所有者管人、完整用户干活、受限用户只看，删人还要删验证标记] --> I
  SCU514 --> S
  SCU514 --> C
  PSCU514[给协作方开所有者档图省事、名单删人却留验证标记或看不到用户页报后台故障误判] -.阻断.-> I
  PSCU514 -.阻断.-> S
  PSCU514 -.阻断.-> C
  GT515[谷歌趋势的 B2B 用法：只比相对热度不读搜索量，低量词显示 0 不等于没人搜] --> S
  GT515 --> C
  PGT515[把趋势指数当搜索量、低量词显示 0 就删词或尖峰当需求误判] -.阻断.-> S
  PGT515 -.阻断.-> C
  AC516[谷歌自动补全的 B2B 用法：预测只供发现买家说法，不读搜索量也不当排名] --> S
  AC516 --> C
  PAC516[把自动补全顺序当搜索量排名、没出现就判没需求或照抄预测堆词误判] -.阻断.-> S
  PAC516 -.阻断.-> C
  KP517[谷歌关键词规划师的 B2B 用法：月均搜索只比量级，竞争列是广告竞争不是自然排名难度] --> S
  KP517 --> C
  PKP517[把规划师竞争列当自然排名难度、月均搜索当精确需求或为看量级擅自填付款信息误判] -.阻断.-> S
  PKP517 -.阻断.-> C
  BK518[必应关键词研究的 B2B 用法：展示数是必应口径，不换算谷歌量级也不当市场规模] --> S
  BK518 --> C
  PBK518[把必应展示数换算谷歌量级、相关词当需求证明或照旧接口教程取数误判] -.阻断.-> S
  PBK518 -.阻断.-> C
  PT519[Pinterest 趋势工具的 B2B 用法：指数只读季节与时机，不读搜索量也不当采购需求] --> S
  PT519 --> C
  PPT519[把 Pinterest 趋势指数当搜索量、收藏热当采购需求或受众入口不显示判渠道无效误判] -.阻断.-> S
  PPT519 -.阻断.-> C
  YT520[YouTube 研究页的 B2B 用法：高表现视频只供选题灵感，自有搜索词才证明观众怎样找到你] --> S
  YT520 --> C
  PYT520[把 YouTube 研究页播放量当搜索量、异常倍数当热度或他人爆款当采购需求误判] -.阻断.-> S
  PYT520 -.阻断.-> C
  TT521[TikTok 创意中心趋势与关键词洞察的 B2B 用法：趋势只供选题灵感，广告词热不等于买家在搜] --> S
  TT521 --> C
  PTT521[把 TikTok 趋势热度当搜索量、广告词频当买家搜索词或照旧教程找关键词洞察误判] -.阻断.-> S
  PTT521 -.阻断.-> C
  GAT522[谷歌广告透明中心的 B2B 用法：只看同行在投什么说法，不读花费、点击与效果] --> S
  GAT522 --> C
  PGAT522[把谷歌广告透明中心广告条数当时长预算效果、同行在投当说法已验证或查不到判没投误判] -.阻断.-> S
  PGAT522 -.阻断.-> C
  MAL523[Meta 广告资料库的 B2B 用法：只看同行在投什么说法，普通广告停投即消失、不读花费与效果] --> S
  MAL523 --> C
  PMAL523[把 Meta 广告资料库在投条数当预算效果、查不到判没投或拿政治与欧盟字段套普通广告误判] -.阻断.-> S
  PMAL523 -.阻断.-> C
  LAL524[领英广告资料库的 B2B 用法：只看同行投过什么说法，欧盟与巴西额外字段不外推、不读花费与效果] --> S
  LAL524 --> C
  PLAL524[把领英广告资料库条数当预算效果、欧盟字段套其他市场或查不到判没投误判] -.阻断.-> S
  PLAL524 -.阻断.-> C
  TAL525[TikTok 广告资料库的 B2B 用法：只看欧洲投放同行投过什么说法，查不到先分流覆盖范围、不读花费与转化] --> S
  TAL525 --> C
  PTAL525[把 TikTok 广告资料库查不到判没投、观看区间当预算效果或两库混计误判] -.阻断.-> S
  PTAL525 -.阻断.-> C
  PAR526[Pinterest 广告资源库的 B2B 用法：只看覆盖内国家同行投过什么说法，巴西在册、美国英国不在下拉，查不到先分流国家与广告主名] --> S
  PAR526 --> C
  PPAR526[把 Pinterest 广告资源库查不到判没投、覆盖区间当预算效果或巴西样本外推整个南美误判] -.阻断.-> S
  PPAR526 -.阻断.-> C
  SAG527[Snapchat 广告画廊的 B2B 用法：只看欧盟近 12 个月投过什么说法，覆盖外查不到不判没投、展示量不读花费与转化] --> S
  SAG527 --> C
  PSAG527[把 Snapchat 广告画廊查不到判没投、展示量当预算效果或拿政治广告库字段套普通广告误判] -.阻断.-> S
  PSAG527 -.阻断.-> C
  MAL528[微软广告资料库的 B2B 用法：只看必应在欧洲经济区投过什么说法，查不到不判没投、展示区间不读花费与转化] --> S
  MAL528 --> C
  PMAL528[把微软广告资料库查不到判没投、展示区间当预算效果或定向类型当真实人群误判] -.阻断.-> S
  PMAL528 -.阻断.-> C
  XAR529[X 广告资料库的 B2B 用法：只看欧盟投放同行账号的报告字段，空白表不判没投、展示触达不读花费与转化] --> S
  XAR529 --> C
  PXAR529[把 X 广告资料库空白表判没投、展示触达当预算效果或拿历史政治档案套普通广告误判] -.阻断.-> S
  PXAR529 -.阻断.-> C
  RAIL530[Reddit 广告灵感库的 B2B 用法：精选成功广告不是透明资料库，查不到同行不判没投、预算档不读花费效果] --> S
  RAIL530 --> C
  PRAIL530[把 Reddit 广告灵感库当透明资料库、查不到同行判没投或预算档当花费效果误判] -.阻断.-> S
  PRAIL530 -.阻断.-> C
  AAL531[亚马逊广告资料库的 B2B 用法：只看欧盟九国商店过去一年投过什么说法，查不到先分流覆盖、触达区间不读花费转化] --> S
  AAL531 --> C
  PAAL531[把亚马逊广告资料库覆盖外查不到判没投、联盟内容混计或触达区间当花费转化误判] -.阻断.-> S
  PAAL531 -.阻断.-> C
  QAIL532[Quora 广告灵感库的 B2B 用法：精选在投或近期广告不是透明资料库，查不到同行不判没投、推广回答先学问题结构] --> S
  QAIL532 --> C
  PQAIL532[把 Quora 广告灵感库当透明资料库、查不到同行判没投或推广回答绕过披露误判] -.阻断.-> S
  PQAIL532 -.阻断.-> C
  DSA533[欧盟《数字服务法》第 39 条广告资料库总口径的 B2B 用法：先分平台是否够格、广告是否在欧盟与一年窗内，再谈查不到] --> S
  DSA533 --> C
  PDSA533[把欧盟第 39 条套到所有平台、一年后消失判停投或触达当花费效果误判] -.阻断.-> S
  PDSA533 -.阻断.-> C
  SPOT534[Spotify 广告资料库的 B2B 用法：不在欧盟指定名单内就没有第 39 条建库义务，透明度报告不是广告资料库] --> S
  SPOT534 --> C
  PSPOT534[把 Spotify 透明度报告当广告资料库、不在指定名单判同行没投误判] -.阻断.-> S
  PSPOT534 -.阻断.-> C
  TWIT535[Twitch 广告资料库的 B2B 用法：不在欧盟指定名单内就没有第 39 条建库义务，母公司亚马逊在册不等于 Twitch 在册] --> S
  TWIT535 --> C
  PTWIT535[把亚马逊在指定名单当 Twitch 有广告资料库、不在名单判同行没投误判] -.阻断.-> S
  PTWIT535 -.阻断.-> C
  CGPT536[ChatGPT 广告资料库的 B2B 用法：已被指定不等于资料库已上线，2027 年 1 月前查不到先记义务未到点] --> S
  CGPT536 --> C
  PCGPT536[把 ChatGPT 已被指定当广告资料库已上线、自然回答提及当广告投放误判] -.阻断.-> S
  PCGPT536 -.阻断.-> C
  RBLX537[Roblox 广告资料库的 B2B 用法：已被指定不等于资料库已上线，体验内品牌露出先分广告与品牌体验] --> S
  RBLX537 --> C
  PRBLX537[把 Roblox 已被指定当广告资料库已上线、品牌体验露出当广告投放误判] -.阻断.-> S
  PRBLX537 -.阻断.-> C
  TGT538[移动端点击目标与文字对比度的 B2B 用法：24 像素是下限不是好用线，普通文字守 4.5 比 1] --> C
  TGT538 --> Q
  PTGT538[把 24 像素下限当好用标准、浅灰小字当高级感误判] -.阻断.-> C
  PTGT538 -.阻断.-> Q
  FRM539[询价表单标签、必填与错误提示的 B2B 用法：占位文字不是标签，红框不是错误说明] --> C
  FRM539 --> Q
  PFRM539[把占位文字当标签、红框当错误说明误判] -.阻断.-> C
  PFRM539 -.阻断.-> Q
  LNK540[链接文字与图片替代文字的 B2B 用法：“点击这里”不是路标，装饰图不写空话] --> S
  LNK540 --> C
  LNK540 --> Q
  PLNK540[把“点击这里”当路标、装饰图写空话误判] -.阻断.-> C
  PLNK540 -.阻断.-> Q
  KBD541[键盘走通与焦点可见的 B2B 用法：能用鼠标点不等于能走通，焦点框不能被样式抹掉] --> C
  KBD541 --> Q
  PKBD541[把鼠标点得通当键盘走得通、焦点框抹掉当美观误判] -.阻断.-> C
  PKBD541 -.阻断.-> Q
  RFL542[窄屏重排与放大不丢内容的 B2B 用法：320 像素宽不横滚，放大 200% 不丢询价入口] --> C
  RFL542 --> Q
  PRFL542[把桌面整齐当手机能读、规格表横滚当整页可横滚误判] -.阻断.-> C
  PRFL542 -.阻断.-> Q
  RDE543[询价不重复填写与求助入口一致的 B2B 用法：填过的信息自动带入，联系入口每页同序] --> C
  RDE543 --> Q
  PRDE543[把让买家重填当核对严谨、求助入口每页乱放当设计自由误判] -.阻断.-> C
  PRDE543 -.阻断.-> Q
  SRM544[询价提交前复核与提交后状态确认的 B2B 用法：普通询价不冒充二级强制，成功提示不能只闪一下] --> C
  SRM544 --> Q
  PSRM544[把提交成功闪一下当买家已确认、普通询价套二级复核强制误判] -.阻断.-> C
  PSRM544 -.阻断.-> Q
  DRG545[拖动操作与单指针替代的 B2B 用法：轮播和滑块不能只靠拖，点一下也要能完成] --> C
  DRG545 --> Q
  PDRG545[把拖得顺当能完成、整页套必不可少例外误判] -.阻断.-> C
  PDRG545 -.阻断.-> Q
  AUTH546[登录与验证不能只靠记和抄的 B2B 用法：密码能粘贴、能用密码管理器，验证码不能成唯一门槛] --> C
  AUTH546 --> Q
  PAUTH546[把禁粘贴当安全、验证码当唯一门槛误判] -.阻断.-> C
  PAUTH546 -.阻断.-> Q
  GSCI547[站长后台洞察报告的 B2B 用法：品牌与非品牌分开看，低展示时没有这张卡不等于没有品牌词] --> S
  GSCI547 --> C
  PGSCI547[把洞察卡片当判定、低展示无品牌卡当无品牌词误判] -.阻断.-> S
  PGSCI547 -.阻断.-> C

机器可读数据见 `nodes.json` 和 `edges.json`。新增知识点时先加节点，再补关系，最后更新问题解决卡。
  GSCCA548[站长后台地址变更工具的 B2B 用法：只管换域名或子域名，站内改路径与换主机不用它，提交不等于旧址消失] --> I
  GSCCA548 --> S
  PGSCCA548[把地址变更工具当站内改路径开关、提交当旧址已消失或只迁主域名漏变体误判] -.阻断.-> I
  PGSCCA548 -.阻断.-> S
  WACT549[官网点击聊天链接的 B2B 用法：逐页预填带出来源与帽型，预填不等于已发送、点击不等于询盘] --> C
  WACT549 --> Q
  PWACT549[把全站同一条聊天链接当能分来源、预填当买家已发送或无号码链接当进店误判] -.阻断.-> C
  PWACT549 -.阻断.-> Q
  MT550[官网邮箱与电话链接的 B2B 用法：主题正文只预填不代发，电话链接用全球号码且文字与号码一致] --> C
  MT550 --> Q
  PMT550[把邮箱预填当已发送、电话号码照抄聊天链接纯数字或只放图标按钮误判] -.阻断.-> C
  PMT550 -.阻断.-> Q
  FU551[询价表单标志文件上传的 B2B 用法：可选不必填、类型提示不是校验，服务器白名单与隔离存储才算数] --> C
  FU551 --> Q
  PFU551[把文件类型提示当安全校验、标志上传设必填或上传文件公开可取误判] -.阻断.-> C
  PFU551 -.阻断.-> Q
  FS552[询价表单垃圾防护的 B2B 用法：先蜜罐与限速、验证部件只作升级，拦下不等于买家无效] --> C
  FS552 --> Q
  PFS552[把可见验证码当第一道防线、蜜罐命中就静默丢弃或只装部件不做服务器验证误判] -.阻断.-> C
  PFS552 -.阻断.-> Q
  PN553[询价表单收集点隐私告知的 B2B 用法：提交前说清收什么、为什么、留多久，页脚链接不等于已告知] --> C
  PN553 --> Q
  PPN553[把页脚隐私政策链接当收集点告知、留联系方式当同意营销或照抄模板不写保留期限误判] -.阻断.-> C
  PPN553 -.阻断.-> Q
  DS554[询价表单重复提交防护的 B2B 用法：按钮防双击只是第一层，服务器认同一提交才算数] --> C
  DS554 --> Q
  PDS554[把禁用按钮当防重复、重复询盘当两个买家或同邮箱一律合并误判] -.阻断.-> C
  PDS554 -.阻断.-> Q
  CE555[询价确认邮件的 B2B 用法：只证明收到，不冒充真人进展，更不能被借去骚扰别人] --> C
  CE555 --> Q
  PCE555[把内部通知当买家确认、自动确认当真人进展或整段回显留言误判] -.阻断.-> C
  PCE555 -.阻断.-> Q
  SRC556[询价来源记录的 B2B 用法：来源页、活动参数与引荐域名分开记，缺失不等于直接访问、参数不等于买家身份] --> C
  SRC556 --> Q
  PSRC556[把来源缺失当直接访问、活动参数当买家身份或站内链接乱加参数误判] -.阻断.-> C
  PSRC556 -.阻断.-> Q
  DR557[询价表单填写中断恢复的 B2B 用法：先靠浏览器后退恢复与离开提醒，草稿只存本机短时且提交后清除，附件不能自动找回] --> C
  DR557 --> Q
  PDR557[把草稿自动保存到服务器当询盘、长期存买家联系方式在共享电脑或以为附件也能自动恢复误判] -.阻断.-> C
  PDR557 -.阻断.-> Q
  AF558[询价表单自动填充标记的 B2B 用法：姓名邮箱电话公司国家给对标记，规格数量留言不乱套，自动填入不等于买家确认] --> C
  AF558 --> Q
  PAF558[把关掉自动填充当更安全、给规格字段乱套标记或自动填入当买家已确认误判] -.阻断.-> C
  PAF558 -.阻断.-> Q
  VK559[询价表单手机键盘提示的 B2B 用法：数量弹数字键盘、邮箱电话各对键盘，回车键写下一步还是发送，键盘提示不等于校验] --> C
  VK559 --> Q
  PVK559[把数量格当电话格弹键盘、用键盘提示代替校验或回车写发送却没提交误判] -.阻断.-> C
  PVK559 -.阻断.-> Q
  PH560[询价表单框内灰字提示的 B2B 用法：标签和说明写在框外一直可见，框内灰字一打字就消失、不能当标签也不能独放格式要求] --> C
  PH560 --> Q
  PPH560[把框内灰字当标签、把格式要求只写进灰字或把灰字当预填值误判] -.阻断.-> C
  PPH560 -.阻断.-> Q
  CH561[询价表单选择字段的 B2B 用法：少选项平铺单选多选、下拉只作长名单最后手段，预选不等于买家选择] --> C
  CH561 --> Q
  PCH561[把短清单塞下拉、预选当买家选择或“请选择”带真实值误判] -.阻断.-> C
  PCH561 -.阻断.-> Q
  TA562[询价表单多行留言框的 B2B 用法：开放问题先拆结构化字段、框高按预期量，字数上限没有硬理由就不设、设了不硬截断] --> C
  TA562 --> Q
  PTA562[把规格全塞留言框、字数上限硬截断或框太小误判] -.阻断.-> C
  PTA562 -.阻断.-> Q
  QTY563[询价表单数量字段的 B2B 用法：数量用文本框加数字键盘不用数字类型，起订量写说明不靠最小值硬拦、千分位先归一再判] --> C
  QTY563 --> Q
  PQTY563[把数量格做成数字类型被滚轮改数、用最小值硬拦起订量以下或千分位被拒误判] -.阻断.-> C
  PQTY563 -.阻断.-> Q
  EM564[询价表单邮箱字段的 B2B 用法：邮箱格只收一个回信地址，格式对不等于能收到，拼写提醒只提醒不拦截] --> C
  EM564 --> Q
  PEM564[把邮箱格式对当能收到、用严规矩拒正常邮箱或拼写提醒自动改写误判] -.阻断.-> C
  PEM564 -.阻断.-> Q
  PH565[询价表单电话字段的 B2B 用法：电话选填给联系方式选择、国家码写说明不靠单国严格式硬拦，原文与归一号双落账不自动改写回显] --> C
  PH565 --> Q
  PPH565[把电话设必填挡住只愿邮件的买家、用单国格式拒国际号码或归一后改写回显误判] -.阻断.-> C
  PPH565 -.阻断.-> Q
  NC566[询价表单姓名与公司字段的 B2B 用法：姓名一格收全名不拆名姓，公司选填不逼注册名，原文落账不按空格猜称呼] --> C
  NC566 --> Q
  PNC566[把姓名拆名姓双必填、公司必填逼注册名或按空格猜称呼误判] -.阻断.-> C
  PNC566 -.阻断.-> Q
  DC567[询价表单交货国家与城市字段的 B2B 用法：只收报价要用的国家城市邮编，不收整段收货地址，自动填入的所在国不等于交货国] --> C
  DC567 --> Q
  PDC567[把交货国家按来源地预选、邮编必填拒国际写法或自动填入当交货地误判] -.阻断.-> C
  PDC567 -.阻断.-> Q
  DD568[询价表单期望交期字段的 B2B 用法：先问时间窗与硬期限，不逼精确日期，日历只作辅助不作唯一入口] --> C
  DD568 --> Q
  PDD568[把期望交期逼成精确日期、用日历作唯一入口或把买家期望当已承诺交期误判] -.阻断.-> C
  PDD568 -.阻断.-> Q
  COL569[询价表单颜色字段的 B2B 用法：颜色名和色号原文收，取色器只作辅助、没选不等于选了黑色] --> C
  COL569 --> Q
  PCOL569[把取色器默认黑色当买家选色、只给色块不给颜色名或屏幕色号当面料色准误判] -.阻断.-> C
  PCOL569 -.阻断.-> Q
  SIZ570[询价表单尺码与尺寸字段的 B2B 用法：尺码原文和单位一起收，滑杆只作辅助、没动不等于选了中间码] --> C
  SIZ570 --> Q
  PSIZ570[把滑杆默认中间值当买家选码、裸数不收单位或滑杆数当确切尺寸误判] -.阻断.-> C
  PSIZ570 -.阻断.-> Q
  BUD571[询价表单预算与目标价字段的 B2B 用法：选填收区间和口径，不预填锚点、不当承诺也不作筛选门槛] --> C
  BUD571 --> Q
  PBUD571[把预算必填、裸数猜口径或买家预算当承诺与筛选门槛误判] -.阻断.-> C
  PBUD571 -.阻断.-> Q
  DEC572[询价表单装饰方式与标志位置字段的 B2B 用法：方式和位置分开收、可多处不预选正面，展开追问只展开一个简单问题] --> C
  DEC572 --> Q
  PDEC572[把预选正面刺绣当买家选择、位置单选丢第二处或展开区塞满字段误判] -.阻断.-> C
  PDEC572 -.阻断.-> Q
  FAB573[询价表单面料字段的 B2B 用法：建议列表只作提示、原文照收不归一，没填不等于默认棉] --> C
  FAB573 --> Q
  PFAB573[把建议词表当面料白名单、没填当默认棉或认证说法当本站承诺误判] -.阻断.-> C
  PFAB573 -.阻断.-> Q
  STY574[询价表单帽型款式字段的 B2B 用法：单款单选不预选棒球帽，多款分行收、以上都不是与尚不确定给出口] --> C
  STY574 --> Q
  PSTY574[把预选棒球帽当买家选择、单选丢第二款或选项外款式无处填误判] -.阻断.-> C
  PSTY574 -.阻断.-> Q
  PKG575[询价表单包装与标签字段的 B2B 用法：可多选不预选默认包装，没选、无需定制与尚不确定分开记] --> C
  PKG575 --> Q
  PPKG575[把预选单只袋当买家选择、没选当默认包装或标签吊牌二选一丢一项误判] -.阻断.-> C
  PPKG575 -.阻断.-> Q
  SMP576[询价表单样品需求字段的 B2B 用法：先分清要不要样品、现货样还是定制样，不预选先打样，没选不等于不要样品] --> C
  SMP576 --> Q
  PSMP576[把预选先打样当买家选择、没选当不要样品或现货样定制样不分误判] -.阻断.-> C
  PSMP576 -.阻断.-> Q
  RCH577[询价表单首选回复渠道字段的 B2B 用法：可用渠道可多选、首选只选一个，不预选邮箱，没选不等于同意营销] --> C
  RCH577 --> Q
  PRCH577[把预选邮箱当买家首选、没选当偏好或回复偏好当营销同意误判] -.阻断.-> C
  PRCH577 -.阻断.-> Q
  RLK578[询价表单参考链接字段的 B2B 用法：选填照收原文，没写协议头不硬拦，格式对不等于页面存在或安全] --> C
  RLK578 --> Q
  PRLK578[把没写协议头的链接挡在提交外、格式通过当已核实或打不开就关单误判] -.阻断.-> C
  PRLK578 -.阻断.-> Q
  DLV579[询价表单交货方式偏好字段的 B2B 用法：先问偏好不预选送到门，选了不等于能做，没选不等于无要求] --> C
  DLV579 --> Q
  PDLV579[把预选送到门当买家偏好、选了当能做或没选当无要求误判] -.阻断.-> C
  PDLV579 -.阻断.-> Q
  PAY580[询价表单付款方式偏好字段的 B2B 用法：先问偏好不预选赊账，选了不等于答应，没选不等于接受全款预付] --> C
  PAY580 --> Q
  PPAY580[把预选赊账当买家偏好、选了当答应或没选当接受全款预付误判] -.阻断.-> C
  PPAY580 -.阻断.-> Q
  SHP581[询价表单运输方式偏好字段的 B2B 用法：先问偏好不预选海运，选了不等于有舱位，没选不等于随便走] --> C
  SHP581 --> Q
  PSHP581[把预选海运当买家偏好、选了当有舱位或没选当随便走误判] -.阻断.-> C
  PSHP581 -.阻断.-> Q
  INS582[询价表单验货要求字段的 B2B 用法：先问要不要第三方验货，选了不等于已安排，没选不等于不用验] --> C
  INS582 --> Q
  PINS582[把预选不用验货当买家决定、选了当已安排或没选当免验误判] -.阻断.-> C
  PINS582 -.阻断.-> Q
  USE583[询价表单用途与销售场景字段的 B2B 用法：先问帽子卖给谁、用在哪，不预选零售转卖，没选不等于自用] --> C
  USE583 --> Q
  PUSE583[把预选零售当买家场景、没选当自用或单选丢第二场景误判] -.阻断.-> C
  PUSE583 -.阻断.-> Q
  RPT584[询价表单新单返单改款字段的 B2B 用法：先分新款、照旧返单与改款，不预选新单，填了旧单号不等于照旧价照旧做] --> C
  RPT584 --> Q
  PRPT584[把预选新单当买家类型、填了旧单号当照旧做或没选当新款误判] -.阻断.-> C
  PRPT584 -.阻断.-> Q
  WEB585[询价表单公司网站与网店链接字段的 B2B 用法：选填只作背景核对线索，填了不等于公司已核实，没填不等于没有公司] --> C
  WEB585 --> Q
  PWEB585[把填了公司网站当背景已核实、没填当没有公司或照点陌生链接误判] -.阻断.-> C
  PWEB585 -.阻断.-> Q
  ROLE586[询价表单职位与采购角色字段的 B2B 用法：选填只帮分清跟谁谈，填了不等于有权拍板，没填不等于不是买家] --> C
  ROLE586 --> Q
  PROLE586[把自报职位当有权拍板、没填当不是买家或下拉逼乱选误判] -.阻断.-> C
  PROLE586 -.阻断.-> Q
  LANG587[询价表单首选回复语言字段的 B2B 用法：选填只定回复用什么语言，不按国家或浏览器猜，没选不等于只懂英语] --> C
  LANG587 --> Q
  PLANG587[把按国家猜的语言当买家偏好、没选当只懂英语或选项列了回不了的语言误判] -.阻断.-> C
  PLANG587 -.阻断.-> Q
  TIME588[询价表单方便联系时段与时区字段的 B2B 用法：选填收当地时段加城市时区，没填不等于随时可打，偏移不等于时区] --> C
  TIME588 --> Q
  PTIME588[把没填当随时可打、只记偏移当已定时区或按交货国猜联系时区误判] -.阻断.-> C
  PTIME588 -.阻断.-> Q
  CERT589[询价表单认证与合规要求字段的 B2B 用法：首轮先问要什么文件、管哪个对象，没填不等于无要求，面料证书不等于成品认证] --> C
  CERT589 --> Q
  PCERT589[把没填当无认证要求、面料证书当成品认证或检测报告当认证误判] -.阻断.-> C
  PCERT589 -.阻断.-> Q
  RIGHTS590[询价表单标志与图案授权字段的 B2B 用法：先问权利归属再报价，上传了不等于有权用，没填不等于自有品牌] --> C
  RIGHTS590 --> Q
  PRIGHTS590[把上传当有权用、没填当自有品牌或自报当已核实授权误判] -.阻断.-> C
  PRIGHTS590 -.阻断.-> Q
  CUR591[询价表单报价币种字段的 B2B 用法：选填收三字母代码加币名，不按交货国猜，没选不等于美元] --> C
  CUR591 --> Q
  PCUR591[把货币符号当币种、按交货国猜报价币种或选了当能以该币种结算误判] -.阻断.-> C
  PCUR591 -.阻断.-> Q
  VOL592[询价表单预计年采购量字段的 B2B 用法：选填收区间加周期，预计量是估算不是承诺，没填不等于只做一单] --> C
  VOL592 --> Q
  PVOL592[把预计年采购量当已承诺订单、没填当只做一单或按预计量给价误判] -.阻断.-> C
  PVOL592 -.阻断.-> Q
  DEC593[询价表单决策时间字段的 B2B 用法：选填收时间窗加下一步，决策时间不等于交期，没填不等于没意向] --> C
  DEC593 --> Q
  PDEC593[把自报决策时间当已承诺下单、没填当没意向或决策时间当交期误判] -.阻断.-> C
  PDEC593 -.阻断.-> Q
  BRK594[询价表单数量分配字段的 B2B 用法：分款分色分码逐行收，总数与分配对不上先标记不改数，没填分配不等于平均分] --> C
  BRK594 --> Q
  PBRK594[把没填分配当平均分、加总对不上自动改数或单行低于起订量硬拦整单误判] -.阻断.-> C
  PBRK594 -.阻断.-> Q
  HEARD595[询价表单如何得知我们自报字段的 B2B 用法：选填只作渠道线索，不预选搜索，没填不等于直接访问] --> C
  HEARD595 --> Q
  PHEARD595[把没填得知渠道当直接访问、预选搜索污染数据或自报与技术来源对不上改一边误判] -.阻断.-> C
  PHEARD595 -.阻断.-> Q
  CONSENT596[询价表单营销同意勾选字段的 B2B 用法：默认不勾单独选，提交询价不等于同意营销，没勾不等于拒绝回复] --> C
  CONSENT596 --> Q
  PCONSENT596[把提交询价当同意营销、预勾选当主动同意或没勾当拒绝回复误判] -.阻断.-> C
  PCONSENT596 -.阻断.-> Q
  CONF597[询价提交成功页的 B2B 用法：先确认收到，再写清下一步与何时，成功页不等于已报价] --> C
  CONF597 --> Q
  PCONF597[把一句谢谢当确认、提交成功当已报价或下一步含糊误判] -.阻断.-> C
  PCONF597 -.阻断.-> Q
  CHECK598[询价提交前核对页的 B2B 用法：提交前分组回显原文、没填写未提供、逐项可改回原处，核对页不等于已提交] --> C
  CHECK598 --> Q
  PCHECK598[把核对页当已提交、没填行直接消失或改一项要重填全表误判] -.阻断.-> C
  PCHECK598 -.阻断.-> Q
  START599[询价开始页的 B2B 用法：先说清能问什么、要备什么、还有哪条路，再给开始按钮，开始页不等于已询价] --> C
  START599 --> Q
  PSTART599[把开始页写成宣传页、资格细则全堆开头或没备齐材料就不让开始误判] -.阻断.-> C
  PSTART599 -.阻断.-> Q
  ONE600[询价一页一问的 B2B 用法：长表单先一页只问一件事，短表单不硬拆，拆页不等于已询价] --> C
  ONE600 --> Q
  PONE600[把长表单硬拆成几十页、短表单也一页一问或拆页后返回清空误判] -.阻断.-> C
  PONE600 -.阻断.-> Q
  TASK601[询价任务清单的 B2B 用法：长询价才用任务清单，状态先少后多，清单完成不等于已提交] --> C
  TASK601 --> Q
  PTASK601[把短询价也做成任务清单、状态标满当进度或清单全完成当已提交误判] -.阻断.-> C
  PTASK601 -.阻断.-> Q
  SAVE602[询价保存草稿回来续填的 B2B 用法：每页都能保存，回来先见总览，保存不等于已提交] --> C
  SAVE602 --> Q
  PSAVE602[把保存当已提交、回来找不到草稿或未保存离开不提醒误判] -.阻断.-> C
  PSAVE602 -.阻断.-> Q
  TIMEOUT603[询价会话超时的 B2B 用法：先问要不要超时，真超时先预警给延期，超时后说清存没存] --> C
  TIMEOUT603 --> Q
  PTIMEOUT603[把无预警踢出当安全、倒计时当紧迫感或延期后清数据误判] -.阻断.-> C
  PTIMEOUT603 -.阻断.-> Q
  PROG604[询价进度指示的 B2B 用法：先测无指示，总数不可靠就不写，不用全列式步骤条] --> C
  PROG604 --> Q
  PPROG604[把总数写死又中途变、全列式步骤条吓人或加了进度条当转化保证误判] -.阻断.-> C
  PPROG604 -.阻断.-> Q
  BACK605[询价返回链接的 B2B 用法：每页顶部给返回，浏览器返回也不能坏，回去要看到上次的样子] --> C
  BACK605 --> Q
  PBACK605[只靠浏览器返回、返回后清空重填或提交后返回又重复发送误判] -.阻断.-> C
  PBACK605 -.阻断.-> Q
  ERR606[询价错误摘要的 B2B 用法：顶部先列全部错误并逐条链回字段，只在字段旁报错不算数] --> C
  ERR606 --> Q
  PERR606[只在字段旁报错、顶部摘要与字段说法不一致或摘要链接跳不到字段误判] -.阻断.-> C
  PERR606 -.阻断.-> Q
  FS607[询价字段分组的 B2B 用法：相关字段用分组框加组标题，只靠视觉排版分组不算数] --> C
  FS607 --> Q
  PFS607[只靠视觉排版分组、组标题不是真标题或单选多选没组名误判] -.阻断.-> C
  PFS607 -.阻断.-> Q
  EM608[询价错误提示文案的 B2B 用法：每条提示说清错在哪、怎么改，只写“必填”或“格式不对”不算数] --> C
  EM608 --> Q
  PEM608[只写“必填／格式不对”、两处说法不一致或把接不了写成填写错误误判] -.阻断.-> C
  PEM608 -.阻断.-> Q
  BTN609[询价提交按钮的 B2B 用法：一页一个主按钮，文案写清点了会发生什么，灰着不可点不代替报错] --> C
  BTN609 --> Q
  PBTN609[多个主按钮抢下一步、只写“提交”或按钮灰着不说原因误判] -.阻断.-> C
  PBTN609 -.阻断.-> Q
  HINT610[询价字段提示文字的 B2B 用法：先改好问题本身，提示只补一句，重要信息不藏进提示] --> C
  HINT610 --> Q
  PHINT610[把重要门槛藏进灰色提示、每题都加长提示或拿框内占位字代替标签误判] -.阻断.-> C
  PHINT610 -.阻断.-> Q
  CC611[询价字符计数与字数上限的 B2B 用法：先测不用计数，上限够宽，超了让买家自己删] --> C
  CC611 --> Q
  PCC611[给留言框硬设小上限、打到上限悄悄截断或计数与服务器口径不一致误判] -.阻断.-> C
  PCC611 -.阻断.-> Q
  DATE612[询价日期输入错误与原生控件的 B2B 用法：错误只报最高优先级一档，显示格式不等于落账值] --> C
  DATE612 --> Q
  PDATE612[日期填错只报一句格式不对、原生控件显示顺序当落账顺序或只靠浏览器校验误判] -.阻断.-> C
  PDATE612 -.阻断.-> Q
  TXT613[询价单行文本框宽度与前后缀的 B2B 用法：框宽是长度提示不是上限，前后缀不代替标签] --> C
  TXT613 --> Q
  PTXT613[所有单行框一样宽、只靠单位后缀说清填什么或姓名邮箱开拼写检查误判] -.阻断.-> C
  PTXT613 -.阻断.-> Q
  ACC614[官网折叠内容与问答手风琴的 B2B 用法：所有买家都要看的信息不折叠，折叠只收少数人需要的补充] --> C
  ACC614 --> Q
  PACC614[把起订打样等所有买家要看的信息藏进折叠、问答全折叠图整齐或折叠套折叠误判] -.阻断.-> C
  PACC614 -.阻断.-> Q
  TAB615[官网标签页切换的 B2B 用法：第一页放多数买家最需要的，要横向对比的信息不藏进标签页] --> C
  TAB615 --> Q
  PTAB615[把要横向对比的规格工艺藏进不同标签页、标签写不清或标签多到折行误判] -.阻断.-> C
  PTAB615 -.阻断.-> Q
  TBL616[官网规格对比表的 B2B 用法：要对比的信息并排成表，表题与行列标题说清每一格是什么] --> C
  TBL616 --> Q
  PTBL616[把规格对比拆进标签页或图片、表格无表题行列标题或整页横滚误判] -.阻断.-> C
  PTBL616 -.阻断.-> Q
  SUM617[官网规格摘要清单的 B2B 用法：一款帽子的关键事实一键一值，缺项给补填入口不留空] --> C
  SUM617 --> Q
  PSUM617[把单款规格硬做表格或多款对比拆成摘要清单、缺项留空或更改链接无上下文误判] -.阻断.-> C
  PSUM617 -.阻断.-> Q
  INSET618[官网内嵌提示框的 B2B 用法：只把补充信息与正文区分开，重要门槛不靠它承重] --> C
  INSET618 --> Q
  PINSET618[把重要门槛只放进内嵌提示框、满页提示框或警告样式滥用误判] -.阻断.-> C
  PINSET618 -.阻断.-> Q
  BANNER619[官网通知横幅的 B2B 用法：只报与本页无关的事，与本页有关的信息回正文] --> C
  BANNER619 --> Q
  PBANNER619[把门槛只挂顶部横幅、常驻促销横幅或报错塞进横幅误判] -.阻断.-> C
  PBANNER619 -.阻断.-> Q
  CRUMB620[官网面包屑导航的 B2B 用法：只显示层级路径，不代替主导航与返回链接] --> C
  CRUMB620 --> Q
  PCRUMB620[把面包屑当主导航、进度条或末级链回自己误判] -.阻断.-> C
  PCRUMB620 -.阻断.-> Q
  PAGE621[官网分页导航的 B2B 用法：清单长才分页，当前页与首尾页始终找得到，筛选后回第一页] --> C
  PAGE621 --> Q
  PPAGE621[把短清单硬分页、无限滚动当分页或筛选后停旧页误判] -.阻断.-> C
  PPAGE621 -.阻断.-> Q
  NAV622[官网主导航的 B2B 用法：只放最重要的顶层栏目，不是站点地图，当前栏目要标得出来] --> C
  NAV622 --> Q
  PNAV622[把主导航塞成站点地图、当前栏目无标记或站外链接混排误判] -.阻断.-> C
  PNAV622 -.阻断.-> Q
  SKIP623[官网跳过链接的 B2B 用法：每页第一个焦点直达正文，平时隐藏、聚焦可见] --> C
  SKIP623 --> Q
  PSKIP623[把跳过链接藏到键盘走不到、落点不到正文或塞进导航误判] -.阻断.-> C
  PSKIP623 -.阻断.-> Q
  FOOT624[官网页脚的 B2B 用法：每页底部只承接归属、政策与帮助入口，不当第二个站点地图] --> C
  FOOT624 --> Q
  PFOOT624[把页脚塞成第二个站点地图、帮助入口每页漂移或版权无主体误判] -.阻断.-> C
  PFOOT624 -.阻断.-> Q
  TAG625[官网状态标签的 B2B 用法：只标状态不可点，颜色不单独表意，状态越少越好记] --> C
  TAG625 --> Q
  PTAG625[把状态标签做成可点按钮、只靠颜色区分或状态堆满误判] -.阻断.-> C
  PTAG625 -.阻断.-> Q
  PANEL626[官网成功面板的 B2B 用法：只报已完成的结果，绝不拿来突出促销与规格] --> C
  PANEL626 --> Q
  PPANEL626[把成功面板拿来突出促销规格、面板内塞链接或长文误判] -.阻断.-> C
  PPANEL626 -.阻断.-> Q
  COOKIE627[官网 Cookie 横幅的 B2B 用法：先说清设什么、拒绝和接受一样好点，不遮询价入口] --> C
  COOKIE627 --> Q
  PCOOKIE627[把 Cookie 横幅做成只准接受、遮住询价入口或先设后问误判] -.阻断.-> C
  PCOOKIE627 -.阻断.-> Q
  PHASE628[官网阶段横幅与反馈入口的 B2B 用法：新功能才标试运行，反馈与询盘分开收] --> C
  PHASE628 --> Q
  PPHASE628[把全站挂成测试版、新功能裸奔或反馈冒充询盘误判] -.阻断.-> C
  PPHASE628 -.阻断.-> Q
  TOP629[官网回到顶部链接的 B2B 用法：长页才挂、只挂一个，不遮询价入口] --> C
  TOP629 --> Q
  PTOP629[把回到顶部挂满短页、浮钮遮住询价入口或平滑滚动不顾减少动态误判] -.阻断.-> C
  PTOP629 -.阻断.-> Q
  WARN630[官网警告文本的 B2B 用法：只警告真后果，不拿来催单和突出卖点] --> C
  WARN630 --> Q
  PWARN630[把警告文本当强调工具满页挂、真后果只进提示框或拿警告催单误判] -.阻断.-> C
  PWARN630 -.阻断.-> Q
  PASS631[官网密码输入框的 B2B 用法：默认隐藏可自选显示，允许粘贴与密码管理器，不向买家收密码] --> C
  PASS631 --> Q
  PPASS631[把密码框设成询价门槛、禁粘贴截断或报错泄露哪项错误判] -.阻断.-> C
  PPASS631 -.阻断.-> Q
  HDR632[官网页眉身份层的 B2B 用法：只报自己是谁并链回首页，导航归主导航，不借他人品牌] --> C
  HDR632 --> Q
  PHDR632[把页眉塞满导航、标志点不动或借用他人品牌元素误判] -.阻断.-> C
  PHDR632 -.阻断.-> Q
  EXT633[官网外链与新标签页的 B2B 用法：默认同窗口走，外链在文字里说清去向，新开必须预告] --> C
  EXT633 --> Q
  PEXT633[把外链全设新窗口、去向不说清或新开不预告误判] -.阻断.-> C
  PEXT633 -.阻断.-> Q
  TYPE634[官网标题段落与列表排版的 B2B 用法：标题层级跟着结构走，导语段一页一段，正文小字不承重] --> C
  TYPE634 --> Q
  PTYPE634[把标题当字号工具跳级乱用、导语段满页大字或关键规格藏进小字误判] -.阻断.-> C
  PTYPE634 -.阻断.-> Q
  LAYOUT635[官网页面布局与间距的 B2B 用法：小屏单列先行，正文限行宽，间距用一套阶梯不用随手数] --> C
  LAYOUT635 --> Q
  PLAYOUT635[把正文铺满大屏、间距随手取数或侧栏承重误判] -.阻断.-> C
  PLAYOUT635 -.阻断.-> Q
  COL636[官网颜色的 B2B 用法：按用途命名不抄色值，状态色不挪用，颜色不单独表意] --> C
  COL636 --> Q
  PCOL636[把色值抄满各页、拿报错红做促销或只靠颜色分状态误判] -.阻断.-> C
  PCOL636 -.阻断.-> Q
  IMG637[官网图片的 B2B 用法：先有真需求再上图，照片、插图、图标分工，图里文字分三类] --> S
  IMG637 --> C
  IMG637 --> Q
  PIMG637[把装饰图堆满页面、素材冒充实拍或规格只写在图里误判] -.阻断.-> S
  PIMG637 -.阻断.-> C
  PIMG637 -.阻断.-> Q
  TPL638[官网页面模板骨架的 B2B 用法：一套骨架全站共用，每页只换正文块，页眉页脚不逐页复制] --> C
  TPL638 --> Q
  PTPL638[把页眉页脚逐页复制、每页一套骨架或脚本塞满页头误判] -.阻断.-> C
  PTPL638 -.阻断.-> Q
  UPL639[询价图稿上传的 B2B 用法：非必需不强制上传，格式大小先说清，报错逐类点名] --> C
  UPL639 --> Q
  PUPL639[把图稿上传设成必填、限制只在报错时说或一句“上传失败”走天下误判] -.阻断.-> C
  PUPL639 -.阻断.-> Q
  SRCH640[官网站内搜索框的 B2B 用法：导航找不到时给搜索，词留到结果页，无结果给下一步] --> C
  SRCH640 --> Q
  PSRCH640[把站内搜索藏成图标链接、结果页清空搜索词或无结果只报找不到误判] -.阻断.-> C
  PSRCH640 -.阻断.-> Q
  NF641[官网找不到页面的 B2B 用法：说清找不到、不怪买家，给回栏目与询价的路] --> C
  NF641 --> Q
  PNF641[把找不到页面写成技术报错、自动跳首页或无下一步误判] -.阻断.-> C
  PNF641 -.阻断.-> Q
  LANG642[官网语言切换入口的 B2B 用法：每页可见、用语言本名，不靠国旗不自动跳走] --> C
  LANG642 --> Q
  PLANG642[把语言切换做成国旗图标、按位置自动跳版或切回首页误判] -.阻断.-> C
  PLANG642 -.阻断.-> Q
  UNAV643[官网服务不可用页的 B2B 用法：临时关闭说清何时回来、已填询价怎么办，状态用 503 不冒充正常页] --> I
  UNAV643 --> C
  UNAV643 --> Q
  PUNAV643[把维护页以正常状态返回、只写升级中无恢复时点或 503 拖成长关误判] -.阻断.-> I
  PUNAV643 -.阻断.-> C
  PUNAV643 -.阻断.-> Q
  PRINT644[官网打印与存为 PDF 的 B2B 用法：规格页印出来能转交同事，导航藏起来、联系方式和网址留下来] --> C
  PRINT644 --> Q
  PPRINT644[把打印版当屏幕截图、藏掉联系方式或指望背景色必印误判] -.阻断.-> C
  PPRINT644 -.阻断.-> Q
  ZOOM645[官网产品图放大查看的 B2B 用法：点开看清针脚与面料，关得掉、回得去，不把小图拉糊充大图] --> C
  ZOOM645 --> Q
  PZOOM645[把小图拉糊充放大、放大层关不掉或关后焦点丢失误判] -.阻断.-> C
  PZOOM645 -.阻断.-> Q
  VID646[官网产品视频播放的 B2B 用法：买家点开才播、能暂停，有字幕与文字稿，不自动出声吓人] --> C
  VID646 --> Q
  PVID646[把视频自动出声、无字幕讲解或无暂停控件误判] -.阻断.-> C
  PVID646 -.阻断.-> Q
  DL647[官网文件下载链接的 B2B 用法：目录与规格单点前说清格式大小，下下来文件名认得出，不把跨域链接当能强制下载] --> C
  DL647 --> Q
  PDL647[把下载链接只写点这里、跨域加 download 当能强制下载或文件名乱码误判] -.阻断.-> C
  PDL647 -.阻断.-> Q
  CAR648[官网产品图轮播的 B2B 用法：默认不自动转，买家自己切图看部位，停得住、认得出第几张] --> C
  CAR648 --> Q
  PCAR648[把产品图自动轮播无停止、悬停暂停当合格或无名圆点选图误判] -.阻断.-> C
  PCAR648 -.阻断.-> Q
  ACC649[官网规格与问答折叠展开的 B2B 用法：人人要看的不折叠，折起来的标题说清里面有什么，点得开也关得回] --> C
  ACC649 --> Q
  PACC649[把起订量等承重信息折叠藏起、标题写不清或折叠套折叠误判] -.阻断.-> C
  PACC649 -.阻断.-> Q
  DLG650[官网弹窗对话框的 B2B 用法：买家点开才弹、关得掉回得去，不一进站就盖住正文逼询价] --> C
  DLG650 --> Q
  PDLG650[把落地整屏弹窗逼询价、定时自动弹当主动或关不掉焦点丢失误判] -.阻断.-> C
  PDLG650 -.阻断.-> Q
  TIP651[官网术语悬停提示的 B2B 用法：承重规格写进正文，悬停只补一句，手机键盘也能读到] --> C
  TIP651 --> Q
  PTIP651[把承重规格只放悬停提示、title 充解释或提示关不掉移过去消失误判] -.阻断.-> C
  PTIP651 -.阻断.-> Q
  TOC652[官网页内目录的 B2B 用法：长页才挂目录，目录文字与标题一致，点过去落点不被页眉盖住] --> C
  TOC652 --> Q
  PTOC652[把短页也挂目录、目录文字与标题对不上或点过去落点被固定页眉盖住误判] -.阻断.-> C
  PTOC652 -.阻断.-> Q
  CARD653[官网产品卡片列表的 B2B 用法：一张卡只去一个地方，标题是真链接，整卡可点不吞文字选择] --> C
  CARD653 --> Q
  PCARD653[把整卡脚本跳转、一卡多去向还整卡可点或一排查看详情误判] -.阻断.-> C
  PCARD653 -.阻断.-> Q
  FS654[官网产品筛选与排序的 B2B 用法：筛选是缩小范围、排序只换顺序，已选条件与结果数始终看得见] --> C
  FS654 --> Q
  PFS654[把排序当筛选、已选条件藏起来或筛完零结果当没货误判] -.阻断.-> C
  PFS654 -.阻断.-> Q
  VAR655[官网产品颜色与款式选择器的 B2B 用法：色块带名字、选中看得见，预选不冒充买家选的] --> C
  VAR655 --> Q
  PVAR655[把无名色块当可选、预选颜色当买家选的或变色当选中误判] -.阻断.-> C
  PVAR655 -.阻断.-> Q
  QTY656[官网产品页数量步进器的 B2B 用法：大数量靠手输、加减只微调，默认值不冒充起订量] --> C
  QTY656 --> Q
  PQTY656[把步进器默认值当起订量、只能一格格点到大数量或滚动误改数量误判] -.阻断.-> C
  PQTY656 -.阻断.-> Q
  STK657[官网吸顶页眉与询价条的 B2B 用法：常驻只留一条薄栏，不盖正文不吞焦点，点得到也关得掉] --> C
  STK657 --> Q
  PSTK657[把吸顶页眉加询价条双常驻盖住正文、焦点被整块遮住或手机上占掉半屏误判] -.阻断.-> C
  PSTK657 -.阻断.-> Q
  DRW658[官网手机抽屉菜单的 B2B 用法：按钮写明菜单、开合状态说得清，关得掉也回得去] --> C
  DRW658 --> Q
  PDRW658[把三横线图标当人人懂、抽屉关着链接还能被键盘走到或打开后背景跟着滚误判] -.阻断.-> C
  PDRW658 -.阻断.-> Q
  FLT659[官网悬浮联系按钮的 B2B 用法：只挂一个、带文字说清去向，不盖正文不挡提交，点开不等于询盘] --> C
  FLT659 --> Q
  PFLT659[把悬浮按钮叠成一串盖住正文、只有图标猜去向或挡住提交按钮误判] -.阻断.-> C
  PFLT659 -.阻断.-> Q
  CPY660[官网一键复制联系方式的 B2B 用法：原文先看得见、复制才算数，失败给手动退路，复制不等于询盘] --> C
  CPY660 --> Q
  PCPY660[把复制图标当联系方式、复制失败假报成功或复制次数当询盘误判] -.阻断.-> C
  PCPY660 -.阻断.-> Q
  SHR661[官网把本页转给同事的分享按钮 B2B 用法：系统分享优先、复制链接兜底，取消不报错，分享不等于询盘] --> C
  SHR661 --> Q
  PSHR661[把分享图标当转交入口、取消当错误或分享次数当询盘误判] -.阻断.-> C
  PSHR661 -.阻断.-> Q
  RSL662[官网询价清单的 B2B 用法：多款一起询价不用注册，清单只存买家浏览器，加入不等于询盘] --> C
  RSL662 --> Q
  PRSL662[把询价清单当购物车、逼注册才给收藏或加入次数当询盘误判] -.阻断.-> C
  PRSL662 -.阻断.-> Q
  SGS663[官网站内搜索建议的 B2B 用法：建议只帮找词不替买家选词，手动选中才算数，不选照样能搜] --> C
  SGS663 --> Q
  PSGS663[把搜索建议自动选中当买家本意、用建议限定只能搜站内词或建议点击当询盘误判] -.阻断.-> C
  PSGS663 -.阻断.-> Q
  SNR664[官网站内搜索无结果页的 B2B 用法：明说没找到并回显原词，给改词与询价出路，不把替代款冒充匹配] --> C
  SNR664 --> Q
  PSNR664[把站内搜索无结果当网站坏了、用替代款冒充匹配或无结果次数当询盘误判] -.阻断.-> C
  PSNR664 -.阻断.-> Q
  REL665[官网产品页相关款式推荐的 B2B 用法：同类真款才推荐、标题说清关系，不把随机款与热卖话术冒充相关] --> C
  REL665 --> Q
  PREL665[把随机款当相关款式、用猜你喜欢冒充个性化或推荐点击当询盘误判] -.阻断.-> C
  PREL665 -.阻断.-> Q
  REC666[官网最近浏览款式的 B2B 用法：只帮买家找回看过的款，自动记录不等于买家选中，更不等于询盘] --> C
  REC666 --> Q
  PREC666[把自动记录的最近浏览当买家选中、未同意先记录或浏览次数当询盘误判] -.阻断.-> C
  PREC666 -.阻断.-> Q
  CMP667[官网加入对比与对比托盘的 B2B 用法：买家自己勾选几款并排比，勾选不等于询价清单，更不等于询盘] --> C
  CMP667 --> Q
  PCMP667[把预勾选当买家要比、对比托盘盖住正文或加入对比次数当询盘误判] -.阻断.-> C
  PCMP667 -.阻断.-> Q
  WSH668[官网收藏款式（稍后看）的 B2B 用法：买家主动存下以后再看，收藏不等于询价清单，更不等于询盘] --> C
  WSH668 --> Q
  PWSH668[把预收藏当买家存的、逼注册留邮箱才给收藏或收藏次数当询盘误判] -.阻断.-> C
  PWSH668 -.阻断.-> Q
  SMP669[官网产品页样品索取入口的 B2B 用法：询价是主行动、索样是次行动，两条路分开收、分开记，点索样不等于样品已确认] --> C
  SMP669 --> Q
  PSMP669[把索样与询价双主按钮并排、写未经确认的免费样品或索样点击当询盘误判] -.阻断.-> C
  PSMP669 -.阻断.-> Q
  CALL670[官网预约通话入口的 B2B 用法：先说清谈什么、多久、哪个时区，选了时段不等于已约成，更不等于询盘] --> C
  CALL670 --> Q
  PCALL670[把预约通话与询价双主按钮并排、时段不标时区或选了时段当已约成误判] -.阻断.-> C
  PCALL670 -.阻断.-> Q
  GATE671[官网目录与规格资料下载门槛的 B2B 用法：默认直接下载不留邮箱，营销同意与下载分开，留了邮箱不等于询盘] --> C
  GATE671 --> Q
  PGATE671[把留邮箱换目录当询盘、营销同意绑下载或验证邮件卡住下载误判] -.阻断.-> C
  PGATE671 -.阻断.-> Q
  EST672[官网价格估算器的 B2B 用法：估算不是报价，算不准的项当场说清，不拿最低档当默认价] --> C
  EST672 --> Q
  PEST672[把估算结果当正式报价、必付项后加或最低档当默认价误判] -.阻断.-> C
  PEST672 -.阻断.-> Q
  CUR673[官网货币切换的 B2B 用法：切换只换展示币种，结算币种与汇率口径当场说清，不拿符号冒充币种] --> C
  CUR673 --> Q
  PCUR673[把展示币种当结算币种、只换符号不换算或汇率不写口径误判] -.阻断.-> C
  PCUR673 -.阻断.-> Q
  UNIT674[官网尺寸单位切换的 B2B 用法：原值是生产口径，换算值只供对照，取整不冒充公差] --> C
  UNIT674 --> Q
  PUNIT674[把换算对照值当生产规格、只换单位符号不换算或取整当公差误判] -.阻断.-> C
  PUNIT674 -.阻断.-> Q
  TIME675[官网工厂工作时间与时区展示的 B2B 用法：先写工厂本地时区，买家对照时间只供参考，在线状态不等于能马上回复] --> C
  TIME675 --> Q
  PTIME675[把工作时间当买家本地时间、只写时区缩写或在线状态当回复承诺误判] -.阻断.-> C
  PTIME675 -.阻断.-> Q
  QR676[官网联系二维码的 B2B 用法：二维码只是入口图，旁边必须有文字链接与账号名，扫码不等于询盘] --> C
  QR676 --> Q
  PQR676[把二维码当唯一联系入口、扫码去向不明或扫码次数当询盘误判] -.阻断.-> C
  PQR676 -.阻断.-> Q
  VCARD677[官网保存联系人（vCard 下载）的 B2B 用法：下载前先看得见内容，存下不等于询盘，旧卡不自动更新] --> C
  VCARD677 --> Q
  PVCARD677[把保存联系人当唯一入口、下载次数当询盘或以为旧卡会自动更新误判] -.阻断.-> C
  PVCARD677 -.阻断.-> Q
  CAL678[官网加入日历（.ics 下载）的 B2B 用法：先确认时刻再生成文件，浮动时间不冒充固定时刻，下载不等于已预约] --> C
  CAL678 --> Q
  PCAL678[把加入日历当预约确认、浮动时间当固定时刻或改期后旧事件自动更新误判] -.阻断.-> C
  PCAL678 -.阻断.-> Q
  MAP679[官网地址与地图导航链接的 B2B 用法：文字地址先行，落点与页面地址一致，点导航不等于到访或询盘] --> C
  MAP679 --> Q
  PMAP679[把地图链接当唯一地址、落点对不上或点导航当到访询盘误判] -.阻断.-> C
  PMAP679 -.阻断.-> Q
  CHAT680[官网在线聊天挂件的 B2B 用法：在线状态须与真人值守一致，离线留资不冒充即时回复，开聊不等于询盘] --> C
  CHAT680 --> Q
  PCHAT680[把常亮在线当真人值守、离线留言当即时回复或开聊当询盘误判] -.阻断.-> C
  PCHAT680 -.阻断.-> Q
  CALL681[官网请求回电入口的 B2B 用法：先说清何时回电再收号码，留号不等于询盘，未接通要有后续] --> C
  CALL681 --> Q
  PCALL681[把留号当已回电、没说回电时段就收号码或未接通就当放弃误判] -.阻断.-> C
  PCALL681 -.阻断.-> Q
  HSM682[官网给人看的网站地图页的 B2B 用法：是第二条找页路径，不是可提交的站点地图文件] --> S
  HSM682 --> C
  PHSM682[把给人看的网站地图页当可提交的站点地图文件、地图页过期失效链或拿它代替主导航误判] -.阻断.-> S
  PHSM682 -.阻断.-> C
  FEED683[官网 RSS/Atom 订阅源的 B2B 用法：给阅读器和聚合工具读的更新清单，不是邮件订阅，也不是站点地图] --> S
  FEED683 --> C
  PFEED683[把订阅源当邮件订阅或站点地图、源里塞全文价格承诺或源失效无人知误判] -.阻断.-> S
  PFEED683 -.阻断.-> C
  OSD684[官网浏览器地址栏站内搜索描述的 B2B 用法：让回访买家从地址栏搜本站，不是搜索引擎收录，也不是站内搜索框本身] --> S
  OSD684 --> C
  POSD684[把地址栏站内搜索当搜索引擎收录、描述文件写错搜不到或注册了当买家在用误判] -.阻断.-> S
  POSD684 -.阻断.-> C
  PWA685[官网清单文件与添加到主屏幕的 B2B 用法：给回访买家一个桌面入口，不是应用商店上架，也不是收录信号] --> S
  PWA685 --> C
  PPWA685[把清单文件当收录信号、字段缺项不提示或抓取当已安装误判] -.阻断.-> S
  PPWA685 -.阻断.-> C
  THEME686[官网浏览器主题色与深浅色声明的 B2B 用法：让浏览器外框跟页面配色走，不是深色模式本身，也不是品牌曝光] --> S
  THEME686 --> C
  PTHEME686[把主题色当深色模式、深浅割裂或变色当曝光误判] -.阻断.-> S
  PTHEME686 -.阻断.-> C
  FMT687[官网数字自动识别为电话链接的 B2B 用法：规格数字不被误认成电话，真电话自己做成链接] --> C
  FMT687 --> Q
  PFMT687[把规格数字当电话链接、靠自动识别承接真电话或关了不补链接误判] -.阻断.-> C
  PFMT687 -.阻断.-> Q
  VP688[官网视口声明与缩放的 B2B 用法：按设备宽排版，不禁止买家放大看规格] --> S
  VP688 --> C
  PVP688[把缺视口声明当响应式已好、抄禁止缩放或浏览器忽略禁令当许可误判] -.阻断.-> S
  PVP688 -.阻断.-> C
  CHR689[官网字符集声明的 B2B 用法：头部第一行声明 UTF-8，响应头与页面内声明一致，不让规格与表单乱码] --> S
  CHR689 --> C
  PCHR689[把声明写太靠后、响应头与页面不一致或只声明不按 UTF-8 存误判] -.阻断.-> S
  PCHR689 -.阻断.-> C
  REF690[官网来源页信息泄露策略的 B2B 用法：出站只给站点名，不把带参数的页面地址整串送给外站] --> C
  REF690 --> Q
  PREF690[把没写策略当什么都不送、为归因整串外送或拼写写错当已设误判] -.阻断.-> C
  PREF690 -.阻断.-> Q
  FRAME691[官网页面被外站嵌套控制的 B2B 用法：询价页不被陌生站套框冒充，只允许本站自己嵌套] --> C
  FRAME691 --> Q
  PFRAME691[把没写嵌套控制当没人能套、写进页面声明当已设或用过期放行写法当已放行误判] -.阻断.-> C
  PFRAME691 -.阻断.-> Q
  PERM692[官网浏览器功能权限策略的 B2B 用法：用不上的摄像头、麦克风、定位默认关掉，嵌入框只能收窄不能放大] --> C
  PERM692 --> Q
  PPERM692[把没写权限策略当功能已关、给嵌入框通配放行或关掉全屏连带打坏视频误判] -.阻断.-> C
  PPERM692 -.阻断.-> Q
  HSTS693[官网强制加密连接的 B2B 用法：回访买家不再走明文，子域名与预载先盘点再承诺] --> C
  HSTS693 --> Q
  PHSTS693[把已跳转加密当已强制、子域名没盘点就全域承诺或预载当默认必开误判] -.阻断.-> C
  PHSTS693 -.阻断.-> Q
  NOSNIFF694[官网文件类型嗅探防护的 B2B 用法：浏览器按声明类型处理，不把上传文件猜成网页或脚本] --> C
  NOSNIFF694 --> Q
  PNOSNIFF694[把网页响应带防护当全站文件都带、类型标错靠浏览器猜或防护开了就不用管上传误判] -.阻断.-> C
  PNOSNIFF694 -.阻断.-> Q
  CSP695[官网内容安全策略的 B2B 用法：页面能加载什么先列白名单，只报告不拦截不算已防护] --> C
  CSP695 --> Q
  PCSP695[把只报告当已拦截、没盘点就上严策略拦掉询价或留宽松开关报严格误判] -.阻断.-> C
  PCSP695 -.阻断.-> Q
  COI696[官网跨源隔离的 B2B 用法：没有强功能需求不硬开，硬开先盘点第三方嵌入会不会被拦] --> C
  COI696 --> Q
  PCOI696[为安全评分硬开跨源隔离拦掉聊天统计嵌入、只设一个头就报已隔离或弹窗断开怪表单误判] -.阻断.-> C
  PCOI696 -.阻断.-> Q
  CORP697[官网跨源资源放行声明的 B2B 用法：自家图片脚本谁能嵌先分三档，公开素材与私密接口不混放] --> C
  CORP697 --> Q
  PCORP697[把没写声明当已保护、全站一刀切仅同源拦掉公开素材或公开放行套到私密接口误判] -.阻断.-> C
  PCORP697 -.阻断.-> Q
  CORS698[官网跨源资源共享放行的 B2B 用法：外站脚本能读什么先分公开与带登录态，通配不套私密接口] --> C
  CORS698 --> Q
  PCORS698[把通配放行套到带登录态接口、反射任意来源当名单或预检失败怪表单误判] -.阻断.-> C
  PCORS698 -.阻断.-> Q
  CACHE699[官网缓存控制的 B2B 用法：公开页别让买家看旧版，带登录态响应别进共享缓存] --> C
  CACHE699 --> Q
  PCACHE699[把不缓存当不存储、公开指令套带登录态响应或长缓存同网址改内容误判] -.阻断.-> C
  PCACHE699 -.阻断.-> Q
  ETAG700[官网条件请求与版本标记的 B2B 用法：没变就别重传整页，变了必须给新版] --> C
  ETAG700 --> Q
  PETAG700[把 304 当页面没更新、标记不变内容却变或弱标记当逐字节相同误判] -.阻断.-> C
  PETAG700 -.阻断.-> Q
  VARY701[官网同址多版本声明的 B2B 用法：同一网址给不同买家不同版，先声明按什么分版别串版] --> C
  VARY701 --> Q
  PVARY701[把没声明当缓存会自动分版、按设备分版却不声明或通配声明当万能误判] -.阻断.-> C
  PVARY701 -.阻断.-> Q
  ENC702[官网压缩传输的 B2B 用法：文本页压小再传，已压缩的图片别再压一遍] --> C
  ENC702 --> Q
  PENC702[把已压缩图片再压当优化、压了不声明编码或压缩版串给不支持的买家误判] -.阻断.-> C
  PENC702 -.阻断.-> Q
  CD703[官网下载处置的 B2B 用法：目录先在浏览器里看还是直接落盘由响应头说清，文件名双写不乱码] --> C
  CD703 --> Q
  PCD703[把目录强制下载当都爱存、中文文件名只写普通参数乱码或响应头文件名盖掉链接建议名误判] -.阻断.-> C
  PCD703 -.阻断.-> Q
  CL704[官网内容语言声明的 B2B 用法：响应头说清这页是写给谁看的，不代替正文语言标记与多语言互链] --> C
  CL704 --> Q
  PCL704[把内容语言头当正文语言、加了头当谷歌会按语言推或用已弃用元标签声明误判] -.阻断.-> C
  PCL704 -.阻断.-> Q
  LM705[官网最后修改时间头的 B2B 用法：日期要对着真改动走，部署刷新不算内容更新] --> C
  LM705 --> Q
  PLM705[把部署时间当内容更新、只给日期不给版本标记或拿响应头日期顶站点地图日期误判] -.阻断.-> C
  PLM705 -.阻断.-> Q
  RANGE706[官网分段下载的 B2B 用法：大目录断了能续、查看器先取需要的页，别让买家从头再下] --> C
  RANGE706 --> Q
  PRANGE706[把不支持分段当网速慢、续传不核对版本拼错文件或分段回整份当已优化误判] -.阻断.-> C
  PRANGE706 -.阻断.-> Q
  ALTSVC707[官网备用服务声明的 B2B 用法：新协议先在响应头里预告、后续请求再切换，别把预告当已切换] --> C
  ALTSVC707 --> Q
  PALTSVC707[把发了备用服务预告当买家已走新协议、预告过期还当有效或切换出问题怪页面内容误判] -.阻断.-> C
  PALTSVC707 -.阻断.-> Q
  ST708[官网服务器耗时声明的 B2B 用法：只报服务器内部一段耗时，别当整页打开速度] --> C
  ST708 --> Q
  PST708[把服务器耗时当整页速度、公开响应里暴露内部结构或跨站读不到当没发误判] -.阻断.-> C
  PST708 -.阻断.-> Q
  RA709[官网重试等待声明的 B2B 用法：暂时答不上来就说清等多久再来，别让买家和爬虫乱猜] --> I
  RA709 --> C
  RA709 --> Q
  PRA709[把重试等待写成固定大数、限流不带等待或带了等待当对方一定照等误判] -.阻断.-> I
  PRA709 -.阻断.-> C
  PRA709 -.阻断.-> Q
  LINK710[官网链接关系响应头的 B2B 用法：没有网页头的文件也能说清代表网址，同一信号只选一个载体别互相打架] --> I
  LINK710 --> C
  LINK710 --> Q
  PLINK710[把响应头与页面内规范标记写成两个网址、给目录文件乱指代表页或把预加载提示当收录信号误判] -.阻断.-> I
  PLINK710 -.阻断.-> C
  PLINK710 -.阻断.-> Q
  XR711[官网索引指令响应头的 B2B 用法：没有网页头的文件也能说清收不收录，但先得让爬虫进得来] --> I
  XR711 --> C
  XR711 --> Q
  PXR711[把抓取挡住又发撤下指令、全站文件一刀切不收录或把索引指令当保密误判] -.阻断.-> I
  PXR711 -.阻断.-> C
  PXR711 -.阻断.-> Q
  SC712[官网 Cookie 属性的 B2B 用法：记住买家语言与登录态可以，范围、期限与跨站携带先收紧] --> C
  SC712 --> Q
  PSC712[把 Cookie 范围放满子域、期限拉到最长或跨站无条件携带误判] -.阻断.-> C
  PSC712 -.阻断.-> Q
  CSD713[官网清除站点数据响应头的 B2B 用法：退出与撤回时清干净可以，别顺手把买家偏好和子站一起清掉] --> C
  CSD713 --> Q
  PCSD713[把清除站点数据挂满全站、通配符当简写或清完当服务器也删了误判] -.阻断.-> C
  PCSD713 -.阻断.-> Q
  SPEC714[官网推测加载规则的 B2B 用法：下一页先预取可以，整页预渲染先排除副作用网址] --> C
  SPEC714 --> Q
  PSPEC714[把全站链接一律预渲染、副作用网址也提前打开或预渲染当买家已看过误判] -.阻断.-> C
  PSPEC714 -.阻断.-> Q
  EH715[官网提前提示响应的 B2B 用法：正文还没生成先让浏览器备关键资源，别把提示当正文已到] --> C
  EH715 --> Q
  PEH715[把提前提示当正文已到、全站资源一律预加载或旧协议硬发提示误判] -.阻断.-> C
  PEH715 -.阻断.-> Q
  CH716[官网客户端提示的 B2B 用法：只向买家浏览器要真正用得上的设备信息，别全量索取拼指纹] --> C
  CH716 --> Q
  PCH716[把客户端提示全量索取拼指纹、索取了不用或分版不写 Vary 误判] -.阻断.-> C
  PCH716 -.阻断.-> Q
  FM717[官网请求来源元数据的 B2B 用法：先看请求从哪来再决定放不放，别把跨站一律当攻击也别把没带头当可信] --> C
  FM717 --> Q
  PFM717[把跨站请求一律拦截误伤外链买家、没带来源头当可信或拿它替代表单令牌误判] -.阻断.-> C
  PFM717 -.阻断.-> Q
  REP718[官网浏览器报告通道的 B2B 用法：买家浏览器悄悄报错要能收到，但别把没报告当没问题、别把旧头当新头] --> C
  REP718 --> Q
  PREP718[把旧报告头当新头、只挂新头宣称网络错误已覆盖或零报告当零问题误判] -.阻断.-> C
  PREP718 -.阻断.-> Q
  TAO719[官网跨源资源计时可见性的 B2B 用法：第三方图片脚本慢在哪一段要看得见，别把计时为零当没耗时] --> C
  TAO719 --> Q
  PTAO719[把跨源计时为零当资源没耗时、过了跨源放行当计时可见或通配放行套私密资源误判] -.阻断.-> C
  PTAO719 -.阻断.-> Q
  IDEM720[官网询价防重复提交的 B2B 用法：买家连点或断网重发只算一条询盘，别把同一键改内容当新询盘] --> C
  IDEM720 --> Q
  PIDEM720[把询价连点重发当多条询盘、同一防重键改内容当新询盘或前端禁用按钮当已防重误判] -.阻断.-> C
  PIDEM720 -.阻断.-> Q
  SD721[官网买家省流量偏好的 B2B 用法：买家开了省流量就给轻量版，别把没带信号当网速快、别把轻量版做成缺内容版] --> C
  SD721 --> Q
  PSD721[把没带省流量信号当买家网速快、轻量版删规格询价入口或分版不写 Vary 串版误判] -.阻断.-> C
  PSD721 -.阻断.-> Q
  AL722[官网买家语言偏好的 B2B 用法：浏览器语言只作提示不自动跳走，每种语言有自己的网址、买家自己能切换] --> C
  AL722 --> Q
  PAL722[把浏览器语言当买家决定自动跳走、同址换语言让其他语言版搜不到或无匹配回错误页误判] -.阻断.-> C
  PAL722 -.阻断.-> Q
  FP723[官网资源优先级的 B2B 用法：首屏主图先加载，轮播其余图与非关键脚本靠后，别把全页都标高优先级] --> C
  FP723 --> Q
  PFP723[把全页都标高优先级当加速、轮播其余图抢首屏主图或标高当保证先到误判] -.阻断.-> C
  PFP723 -.阻断.-> Q
  PC724[官网预连接的 B2B 用法：关键第三方域名提前握手，其余只预查域名，别把每个第三方都预连接] --> C
  PC724 --> Q
  PPC724[把每个第三方域名都预连接、给本站域名预连接或字体漏写跨源属性白握手误判] -.阻断.-> C
  PPC724 -.阻断.-> Q
  LAZY725[官网延迟加载的 B2B 用法：首屏外图片与嵌入推迟加载，首屏主图别延迟、主要内容别等交互才出现] --> C
  LAZY725 --> Q
  PLAZY725[把首屏主图也延迟加载、全页图片一律延迟或主要内容等滚动点击才出现误判] -.阻断.-> C
  PLAZY725 -.阻断.-> Q
  RIMG726[官网响应式图片尺寸选择的 B2B 用法：同一张产品图按显示位给浏览器候选档，sizes 写错版式手机也下大图] --> C
  RIMG726 --> Q
  PRIMG726[把 srcset 当自动选图、漏写或写错 sizes 让小屏下大图，或把换裁切与同图换尺寸混为一谈误判] -.阻断.-> C
  PRIMG726 -.阻断.-> Q
  IFMT727[官网图片格式选择的 B2B 用法：产品照片先给 AVIF/WebP、留 JPEG/PNG 回退，格式按内容选不一刀切] --> C
  IFMT727 --> Q
  PIFMT727[把全站图片一律换新格式不留回退、透明图回退 JPEG 或照片文字图同格式误判] -.阻断.-> C
  PIFMT727 -.阻断.-> Q
  DEC728[官网图片解码提示的 B2B 用法：解码只是呈现排队提示不加速下载，静态图默认 auto、动态换图等 decode() 再上屏] --> C
  DEC728 --> Q
  PDEC728[把全站图片一律加 decoding=async 当提速、拿解码提示防空图或给首屏主图同步解码堵住文字误判] -.阻断.-> C
  PDEC728 -.阻断.-> Q
  SVG729[官网 SVG 图标的 B2B 用法：先分装饰、信息与功能三类，内联给名字或隐藏、文件图用 alt，未清洗的外来 SVG 不上站] --> C
  SVG729 --> Q
  PSVG729[把 SVG 图标不分类就内联、图标按钮无名字、装饰图标重复报读或外来 SVG 未清洗原样上站误判] -.阻断.-> C
  PSVG729 -.阻断.-> Q
  CROP730[官网产品图比例与裁切的 B2B 用法：容器先定比例，cover 裁切不拉伸、contain 保全图，主体别被裁掉] --> C
  CROP730 --> Q
  PCROP730[把产品图宽高都写死拉伸变形、cover 裁掉帽型主体或全站一律 cover/contain 误判] -.阻断.-> C
  PCROP730 -.阻断.-> Q
  EMBED731[官网产品图嵌入方式的 B2B 用法：承重产品图用图片元素、纯装饰才用背景图，别让谷歌和读屏都找不到图] --> C
  EMBED731 --> Q
  PEMBED731[把承重产品图只做 CSS 背景图、以为页面看得见就等于能被收录，或纯装饰图也堆 alt 误判] -.阻断.-> C
  PEMBED731 -.阻断.-> Q
  CAP732[官网产品图图注与分组的 B2B 用法：图注给所有人看上下文、alt 替图说话，两者不复制同一句] --> C
  CAP732 --> Q
  PCAP732[把图注与 alt 写成同一句、规格只藏在 alt 里，或图与说明各放各的误判] -.阻断.-> C
  PCAP732 -.阻断.-> Q
  BRK733[官网产品图加载失败兜底的 B2B 用法：图没出来时 alt 与图注先顶上，占位不塌、假图不冒充真款] --> C
  BRK733 --> Q
  PBRK733[把承重产品图 alt 留空藏破图、失效只剩图标，或拿占位图冒充真款误判] -.阻断.-> C
  PBRK733 -.阻断.-> Q
  FN734[官网产品图文件名的 B2B 用法：新图短名说清款式部位、连字符分词，老图不为改名换地址] --> I
  FN734 --> S
  PFN734[把相机原名直接上传、文件名堆词，或为改名批量换掉已收录图片地址误判] -.阻断.-> I
  PFN734 -.阻断.-> S
  WM735[官网产品图水印的 B2B 用法：主图干净看清款式，防盗靠元数据与原图留档，不拿满图水印换点击] --> S
  WM735 --> C
  PWM735[把承重产品主图满图打水印、以为水印本身降排名，或拿水印代替版权元数据误判] -.阻断.-> S
  PWM735 -.阻断.-> C
  COL736[官网产品图颜色准确性的 B2B 用法：导出先转 sRGB 并保留有效配置，一色一图，色差说明不代替实物确认] --> C
  COL736 --> Q
  PCOL736[把宽色域原图剥掉配置直接上站、一图套所有颜色，或拿屏幕色差说明代替色卡与样品确认误判] -.阻断.-> C
  PCOL736 -.阻断.-> Q
  ANG737[官网产品图角度与细节特写的 B2B 用法：主图看全貌，侧背内里与刺绣针脚特写补齐买家判断，不拿同角度重复图凑数] --> C
  ANG737 --> Q
  PANG737[把一张正面图当全部证据、同角度换背景凑图组，或特写只拍好看不拍买家要确认的针脚与扣具误判] -.阻断.-> C
  PANG737 -.阻断.-> Q
  SIZ738[官网产品图尺寸参照与测量口径的 B2B 用法：尺寸图带标注线与测量方法，帽围写可调范围，均码不等于没尺寸] --> C
  SIZ738 --> Q
  PSIZ738[把均码当不用写尺寸、拿手或硬币当参照比大小，或尺寸图与规格表各写一套误判] -.阻断.-> C
  PSIZ738 -.阻断.-> Q
  BG739[官网产品图背景与构图的 B2B 用法：主图纯色底、产品占画面四分之三到九成，场景图另放不抢主图] --> C
  BG739 --> Q
  PBG739[把场景图当主图、产品只占画面一小块，或主图叠字加边框拼多色误判] -.阻断.-> C
  PBG739 -.阻断.-> Q
  LIFE740[官网产品佩戴图与场景图的 B2B 用法：佩戴图补版型判断，不代替纯色主图与尺寸表，生成场景须标示意] --> C
  LIFE740 --> Q
  PLIFE740[把佩戴图当唯一主图、拿模特头围当尺码承诺，或生成场景冒充实拍误判] -.阻断.-> C
  PLIFE740 -.阻断.-> Q
  VAR741[官网产品多色变体图与附加图的 B2B 用法：一色一图对准所选颜色，附加图补角度细节不冒充变体] --> C
  VAR741 --> Q
  PVAR741[把多色拼图当主图、选色后图不切换，或素帽图冒充定制效果误判] -.阻断.-> C
  PVAR741 -.阻断.-> Q
  PKG742[官网产品包装与整箱图的 B2B 用法：包装图补交付判断不代替产品主图，图里数量与实际装箱一致，不露客户信息] --> C
  PKG742 --> Q
  PPKG742[把包装正面图当主图、整箱图数量与实际装箱对不上，或图里露出客户信息误判] -.阻断.-> C
  PPKG742 -.阻断.-> Q
  TXT743[官网产品图叠字与规格信息图的 B2B 用法：主图不叠促销字，规格信息写成页面文字，信息图只作附加且文字有等值文本] --> C
  TXT743 --> Q
  PTXT743[把主图叠满促销字、规格只写在信息图里，或信息图数字与规格表对不上误判] -.阻断.-> C
  PTXT743 -.阻断.-> Q
  SRC744[官网产品图来源与使用权的 B2B 用法：每张图登记来源与授权范围，客户标志与未授权图不上站，压缩不删权利元数据] --> C
  SRC744 --> Q
  PSRC744[把网上找到或客户发来的图直接上站、拿非商业授权图做产品页，或压缩时删掉权利信息误判] -.阻断.-> C
  PSRC744 -.阻断.-> Q
  UPD745[官网产品图更新替换的 B2B 用法：换图用新文件名与新网址，页面、分享图与图片站点地图同步换，旧图不急删] --> C
  UPD745 --> Q
  PUPD745[把新图覆盖旧文件名、只换页面图不换分享图，或换图顺手删旧图误判] -.阻断.-> C
  PUPD745 -.阻断.-> Q
  ZOOM746[官网产品图点击放大（灯箱）的 B2B 用法：放大靠按钮不靠悬停，放大图须真高清，关闭与焦点归位齐全] --> C
  ZOOM746 --> Q
  PZOOM746[把悬停放大当全员可用、拉伸小图冒充高清，或灯箱关不掉焦点丢失误判] -.阻断.-> C
  PZOOM746 -.阻断.-> Q
  DL747[官网产品图下载与防下载的 B2B 用法：买家能存图转交同事，禁用右键挡不住盗图，防盗靠水印与留档] --> C
  DL747 --> Q
  PDL747[把禁用右键当防盗、下载链接跨站失效，或存图绑邮箱误判] -.阻断.-> C
  PDL747 -.阻断.-> Q
  ROT748[官网产品图 360 度拖动旋转的 B2B 用法：旋转是附加看法不代替正侧背静图，拖不动的人有按钮可点，手机上不抢页面滚动] --> C
  ROT748 --> Q
  PROT748[把只有拖动当全员可用、整图禁用手势抢滚动，或首屏预载整圈图误判] -.阻断.-> C
  PROT748 -.阻断.-> Q
  AR749[官网产品 3D 模型与增强现实试看的 B2B 用法：模型是附加看法不代替实拍静图与规格，设备不支持时退回静图，渲染色与尺寸不当实物承诺] --> C
  AR749 --> Q
  PAR749[把只有 3D 模型当全员可看、只备一种格式写全设备可试看，或渲染色与比例当实物承诺误判] -.阻断.-> C
  PAR749 -.阻断.-> Q
  META750[官网产品图元数据隐私清理的 B2B 用法：上站前删定位与设备信息，保留权利与色彩信息，不靠上传程序自动清] --> C
  META750 --> Q
  PMETA750[把原图直接上站当已清理、以为 WordPress 缩图会删定位，或一刀切删光权利与色彩信息误判] -.阻断.-> C
  PMETA750 -.阻断.-> Q
  AILAB751[官网产品图人工智能生成与合成标识的 B2B 用法：生成图页面明说示意、文件留来源类型，实拍与合成不混标] --> C
  AILAB751 --> Q
  PAILAB751[把生成场景图当实拍上站、只藏元数据不页面明说，或实拍图误标生成误判] -.阻断.-> C
  PAILAB751 -.阻断.-> Q
  CMP752[官网产品图前后对比滑杆的 B2B 用法：两图同角度同光线才可比，标签写清哪边是哪边，拖不动有静态并排] --> C
  CMP752 --> Q
  PCMP752[把角度光线都不同的两图硬拼对比、标签不写哪边是哪边，或分隔线只能拖误判] -.阻断.-> C
  PCMP752 -.阻断.-> Q
  HOT753[官网产品图热点标注点的 B2B 用法：点位对准部位、说明点开才算数，正文有同一份说明，点开不等于询盘] --> C
  HOT753 --> Q
  PHOT753[把热点圆点当装饰、说明只靠悬停出现，或点位随缩放漂移指错部位误判] -.阻断.-> C
  PHOT753 -.阻断.-> Q
  THM754[官网产品图缩略图条的 B2B 用法：小图说清是哪张、当前张看得见也读得出，点小图换大图不跳页] --> C
  THM754 --> Q
  PTHM754[把缩略图条当装饰小图、当前张只靠边框颜色区分，或点小图跳页丢位置误判] -.阻断.-> C
  PTHM754 -.阻断.-> Q
  PLC755[官网产品图加载占位与预留空间的 B2B 用法：图没到先留对位置，询价按钮不被顶走，占位不冒充实物颜色] --> C
  PLC755 --> Q
  PPLC755[产品图没写尺寸加载时顶走询价按钮、占位比例写错二次跳版，或模糊占位被当实物颜色误判] -.阻断.-> C
  PPLC755 -.阻断.-> Q
  TRN756[官网产品图透明底的 B2B 用法：透明只在需要换底时用，边缘在深浅底都干净，深色帽不融进深色底] --> C
  TRN756 --> Q
  PTRN756[把透明底当高级感全站抠图、转成 JPEG 变白方块，或深色帽融进深色底与边缘白边误判] -.阻断.-> C
  PTRN756 -.阻断.-> Q
  SHD757[官网产品图阴影与接地感的 B2B 用法：影子跟帽型不跟方框，一张图只留一层影，影子不压暗帽色] --> C
  SHD757 --> Q
  PSHD757[给透明帽图加方框影、烘焙影与代码影叠成双影，或重影压暗帽色误判] -.阻断.-> C
  PSHD757 -.阻断.-> Q
  EXC758[官网产品图与实物一致性的 B2B 用法：图里就是要卖的那顶帽，配件不随货要明说，定制图显示定制效果] --> C
  EXC758 --> Q
  PEXC758[用通用图或旧款图冒充现行款、图里配件不随货未明说，或定制页挂光板图误判] -.阻断.-> C
  PEXC758 -.阻断.-> Q
  ORD759[官网产品图首图与图序的 B2B 用法：首图一眼认出是哪顶帽，后面按角度、细节、场景、包装排，图多不等于图全] --> C
  ORD759 --> Q
  PORD759[把场景图或细节特写放首位、图序随上传先后乱排，或凑张数当图组齐全误判] -.阻断.-> C
  PORD759 -.阻断.-> Q
  CMPQ760[官网产品图压缩质量的 B2B 用法：先定显示尺寸再试压缩档，刺绣针脚与面料纹理看得清才算过，85 不是全站统一档] --> C
  CMPQ760 --> Q
  PCMPQ760[把全站图片套一个低质量档压糊刺绣细节、原图直传拖慢首图，或拿审计对照值当统一导出档误判] -.阻断.-> C
  PCMPQ760 -.阻断.-> Q
  SHP761[官网产品图缩放后锐化的 B2B 用法：先缩到终尺寸再轻锐化，边缘有光晕就是过头，锐化救不回拍糊的图] --> C
  SHP761 --> Q
  PSHP761[先锐化再缩放把边缘压出光晕、全站套一个锐化参数，或拿锐化救拍糊与压糊的图误判] -.阻断.-> C
  PSHP761 -.阻断.-> Q
  NR762[官网产品图降噪的 B2B 用法：先分清亮度噪点与颜色噪点，降噪与保细节一起调，抹平针脚就是过头] --> C
  NR762 --> Q
  PNR762[全图强降噪抹平针脚纹理、只降亮度不管彩色斑点，或拿降噪救欠曝与压缩块误判] -.阻断.-> C
  PNR762 -.阻断.-> Q
  RET763[官网产品图修图的 B2B 用法：只清拍摄带来的灰尘线头，不修掉帽子本身的做工与形状] --> C
  RET763 --> Q
  PRET763[把线头跳针褶皱全修掉、克隆出不存在的针脚，或修图改帽型误判] -.阻断.-> C
  PRET763 -.阻断.-> Q
  STR764[官网产品图拉直与透视校正的 B2B 用法：只校正拍摄倾斜，不把帽型拉成另一顶，斜拍救不回正视图] --> C
  STR764 --> Q
  PSTR764[拿帽檐弧线当水平线拉直、透视拉正帽身改帽型，或斜拍硬拉成正视图误判] -.阻断.-> C
  PSTR764 -.阻断.-> Q
  LENS765[官网产品图镜头校正的 B2B 用法：先用匹配的镜头档案校正桶形与枕形畸变，暗角与紫边分开治，广角近拍拉长的帽型校不回来] --> C
  LENS765 --> Q
  PLENS765[拿镜头校正拉正广角近拍的帽型、用错档案越校越弯，或暗角紫边一键全开误判] -.阻断.-> C
  PLENS765 -.阻断.-> Q
  LEV766[官网产品图曝光与色阶校正的 B2B 用法：先看直方图两端有没有溢出，黑白场只推到数据边缘，中间调提亮不洗白帽色] --> C
  LEV766 --> Q
  PLEV766[把自动色阶当全站一键、黑白场推过数据边缘压死细节，或整图提亮洗白帽色误判] -.阻断.-> C
  PLEV766 -.阻断.-> Q
  WB767[官网产品图白平衡与偏色校正的 B2B 用法：先找本该中性的灰白黑取样校正，混合光源不靠一个色温值套全图，校色在色阶之前] --> C
  WB767 --> Q
  PWB767[把自动白平衡当全站一键、拿帽子本身颜色当中性灰取样，或混合光源只套一个色温值误判] -.阻断.-> C
  PWB767 -.阻断.-> Q
  SAT768[官网产品图饱和度与自然饱和度的 B2B 用法：先分清均匀加饱和与只补弱色，鲜艳帽色先防溢出，调后与色卡对账不靠抢眼] --> C
  SAT768 --> Q
  PSAT768[把均匀饱和一推到底、拿抢眼当验收，或分色调整带偏相邻色误判] -.阻断.-> C
  PSAT768 -.阻断.-> Q
  CUR769[官网产品图曲线与对比度的 B2B 用法：S 形曲线只轻推中间调，暗部针脚与亮部面料不被压死，曲线不代替色阶与偏色校正] --> C
  CUR769 --> Q
  PCUR769[把强 S 曲线当通透秘方、暗部亮部细节压死，或用单通道曲线乱改帽色误判] -.阻断.-> C
  PCUR769 -.阻断.-> Q
  DB770[官网产品图局部减淡与加深的 B2B 用法：只救一小块明暗，范围先选对、曝光小步叠加，刷痕与帽色漂移即退回] --> C
  DB770 --> Q
  PDB770[把减淡加深当整图曝光、范围选错或大曝光一刷到底，刷痕与帽色漂移误判] -.阻断.-> C
  PDB770 -.阻断.-> Q
  CLONE771[官网产品图仿制图章的 B2B 用法：只复制邻近同材质像素清拍摄干扰，不复制针脚刺绣造假，重复纹理即退回] --> C
  CLONE771 --> Q
  PCLONE771[把仿制图章当修复融合、复制针脚刺绣或同一取样点反复盖，重复纹理与造假误判] -.阻断.-> C
  PCLONE771 -.阻断.-> Q
  MASK772[官网产品图图层蒙版的 B2B 用法：遮盖不删像素，白显黑藏灰半透，边缘与抠图范围可回退复查] --> C
  MASK772 --> Q
  PMASK772[把图层蒙版当橡皮擦删像素、涂错图层或灰边当干净抠图，边缘残留与不可回退误判] -.阻断.-> C
  PMASK772 -.阻断.-> Q
  SMART773[官网产品图智能对象的 B2B 用法：缩放变形不动原数据，链接源改一处全更新，栅格化即失去回退] --> C
  SMART773 --> Q
  PSMART773[把普通图层反复缩放、改链接源误伤全站或栅格化唯一副本，糊图与不可回退误判] -.阻断.-> C
  PSMART773 -.阻断.-> Q
  ADJ774[官网产品图调整图层的 B2B 用法：调色不写进像素，默认影响下方全部图层，剪贴与蒙版先限定范围] --> C
  ADJ774 --> Q
  PADJ774[把直接调整写进像素、默认全影响当单图调整或只留合并图，帽色带偏与不可回退误判] -.阻断.-> C
  PADJ774 -.阻断.-> Q
  BATCH775[官网产品图批处理与动作自动化的 B2B 用法：同口径步骤才批量，输出另存不覆盖原图，跑完逐张抽查] --> C
  BATCH775 --> Q
  PBATCH775[把调色参数一键套全站、批处理覆盖原图或跑完不抽查，整批偏色与原图丢失误判] -.阻断.-> C
  PBATCH775 -.阻断.-> Q
  HIST776[官网产品图历史记录与快照的 B2B 用法：只管本次会话回退，关文件即清，版本留档靠另存工程文件] --> C
  HIST776 --> Q
  PHIST776[把历史记录或快照当版本留档、关文件后才发现回不去，或回退后继续编辑丢掉后续状态误判] -.阻断.-> C
  PHIST776 -.阻断.-> Q
  MODE777[官网产品图颜色模式与位深的 B2B 用法：上站用 RGB、印刷才转 CMYK，修图留高位深、交付降 8 位先另存] --> C
  MODE777 --> Q
  PMODE777[把 CMYK 图直接上站、8 位图反复重调出现色带，或降位深覆盖唯一原图误判] -.阻断.-> C
  PMODE777 -.阻断.-> Q
  RES778[官网产品图分辨率与像素尺寸的 B2B 用法：上站清晰看像素尺寸，ppi 只决定印刷物理尺寸，改 ppi 不造细节] --> C
  RES778 --> Q
  PRES778[把改 ppi 当变清晰、小图放大冒充高清，或只报 300dpi 不报像素尺寸误判] -.阻断.-> C
  PRES778 -.阻断.-> Q
  MOIRE779[官网产品图摩尔纹与织纹干涉的 B2B 用法：细密织纹与网眼先换距离角度重拍，局部去摩尔只治假色条纹不抹针脚] --> C
  MOIRE779 --> Q
  PMOIRE779[把摩尔纹当面料本身花纹、全图模糊去纹抹掉织纹，或只看母版不看上站尺寸误判] -.阻断.-> C
  PMOIRE779 -.阻断.-> Q
  FOCUS780[官网产品图景深合成的 B2B 用法：刺绣特写前后都清楚靠多张焦点合成，机位光线不动、步距宁小勿大，合成边缘逐处放大查] --> C
  FOCUS780 --> Q
  PFOCUS780[把收最小光圈当景深合成、步距太大漏焦带，或组内挪帽曝光漂移合成出重影误判] -.阻断.-> C
  PFOCUS780 -.阻断.-> Q
  HDR781[官网产品图包围曝光与高动态合成的 B2B 用法：白帽高光与深色刺绣暗部一张装不下时才包围，机位光圈不动只变快门，合成后先对实物颜色] --> C
  HDR781 --> Q
  PHDR781[把单张拉曝光当高动态、组内变光圈白平衡，或合成过头帽色发灰误判] -.阻断.-> C
  PHDR781 -.阻断.-> Q
  CALIB782[官网产品图校色卡与灰卡标定的 B2B 用法：每场拍摄先拍一张已知颜色的参照，相机配置与白平衡同批锁定，帽色不再靠眼睛猜] --> C
  CALIB782 --> Q
  PCALIB782[把自动白平衡当已标定、校色卡放在与帽子不同的光里，或一张参照套所有场次误判] -.阻断.-> C
  PCALIB782 -.阻断.-> Q
  RAW783[官网产品图 RAW 与 JPEG 拍摄格式的 B2B 用法：承重图留 RAW 母版可重定白平衡曝光，JPEG 只作预览与上站导出] --> C
  RAW783 --> Q
  PRAW783[把直出 JPEG 当母版反复改色、删机内预览连带删 RAW，或转 DNG 后删原厂文件误判] -.阻断.-> C
  PRAW783 -.阻断.-> Q
  TETHER784[官网产品图联机拍摄现场质检的 B2B 用法：拍一张大屏查一张，焦点帽色构图当场改，不等整场拍完才发现虚焦偏色] --> C
  TETHER784 --> Q
  PTETHER784[把相机小屏预览当质检、联机只看构图不放大查焦点，或断线后继续拍以为文件已进电脑误判] -.阻断.-> C
  PTETHER784 -.阻断.-> Q
  NAME785[官网产品图文件命名与版本归档的 B2B 用法：母版名带款色角度序号，上站名短而达意，改版另存不覆盖] --> C
  NAME785 --> Q
  PNAME785[把相机原名直接上站、改版覆盖同名文件，或上站后改名换网址误判] -.阻断.-> C
  PNAME785 -.阻断.-> Q
  BACKUP786[官网产品图母版备份与恢复验证的 B2B 用法：三份两介质一异地，目录与照片分开备，恢复演练过才算备好] --> C
  BACKUP786 --> Q
  PBACKUP786[把目录备份当照片已备、同步盘当备份，或从未恢复演练误判] -.阻断.-> C
  PBACKUP786 -.阻断.-> Q
  EXPORT787[官网产品图导出预设分档的 B2B 用法：上站、买家转交、印刷三档分开导，母版不直发] --> C
  EXPORT787 --> Q
  PEXPORT787[把一份导出图三处通用、母版原图直发买家，或改了预设没改名误判] -.阻断.-> C
  PEXPORT787 -.阻断.-> Q
  CULL788[官网产品图选片与评级标记的 B2B 用法：先旗标分留删、星级分档、颜色分用途，智能选片只作初筛不自动删图] --> C
  CULL788 --> Q
  PCULL788[把智能选片当终判自动删图、三套标记混用，或网格多选误标全批误判] -.阻断.-> C
  PCULL788 -.阻断.-> Q
  KEYWORD789[官网产品图关键词标记与元数据预设的 B2B 用法：层级词表先建再标，内部词不随导出外泄，预设只勾该写的字段] --> C
  KEYWORD789 --> Q
  PKEYWORD789[把自由打词当词表、内部标记随导出发给买家，或元数据预设全勾覆盖误判] -.阻断.-> C
  PKEYWORD789 -.阻断.-> Q
  COLLECT790[官网产品图收藏夹与智能收藏的 B2B 用法：固定清单手工维护，规则清单自动更新，临时组用完即转正或清空] --> C
  COLLECT790 --> Q
  PCOLLECT790[把智能收藏当固定买家清单、删收藏当删母版，或快速收藏长期占用误判] -.阻断.-> C
  PCOLLECT790 -.阻断.-> Q
  VCOPY791[官网产品图虚拟副本的 B2B 用法：同一母版多版本修图不复制文件，导出才成实图，副本名写用途不留 Copy 1] --> C
  VCOPY791 --> Q
  PVCOPY791[把虚拟副本当磁盘备份、收藏里找不到副本当丢失，或副本名不改发错版本误判] -.阻断.-> C
  PVCOPY791 -.阻断.-> Q
  RELINK792[官网产品图目录缺失文件重链的 B2B 用法：先分盘离线、整夹搬移还是单图改名，重链旧记录不重新导入] --> C
  RELINK792 --> Q
  PRELINK792[把缺失预览当原文件、整夹搬移逐图定位，或缺失就重新导入丢旧调整误判] -.阻断.-> C
  PRELINK792 -.阻断.-> Q
  SMART793[官网产品图智能预览离线修图的 B2B 用法：原文件盘不在也能修，导出交付前先看状态标签回连原文件] --> C
  SMART793 --> Q
  PSMART793[把智能预览当母版备份、离线导出当全尺寸交付，或没建预览就拔盘误判] -.阻断.-> C
  PSMART793 -.阻断.-> Q
  PREV794[官网产品图标准预览与 1:1 预览缓存的 B2B 用法：标准预览按屏幕长边够用就好，1:1 只给要放大质检的组提前渲染] --> C
  PREV794 --> Q
  PPREV794[把相机内嵌预览当修后效果、标准预览开到最大，或缓存爆盘就删目录误判] -.阻断.-> C
  PPREV794 -.阻断.-> Q
  IMPORT795[官网产品图导入方式与防重的 B2B 用法：存储卡只用复制、已归档只用添加、移动先有备份，疑似重复靠三字段判定不靠肉眼] --> C
  IMPORT795 --> Q
  PIMPORT795[把添加当复制以为文件已入库、移动导入删掉源文件，或改过名就以为防重失效误判] -.阻断.-> C
  PIMPORT795 -.阻断.-> Q
  CAT796[官网产品图目录完整性检查与优化的 B2B 用法：备份前先查损坏、备份后才优化，跳过备份不等于已备好] --> C
  CAT796 --> Q
  PCAT796[把优化目录当修复损坏、备份弹窗一路跳过，或只备目录以为照片也备了误判] -.阻断.-> C
  PCAT796 -.阻断.-> Q
  SYNC797[官网产品图批量同步修图设置的 B2B 用法：同光同批只同步白平衡曝光等共性项，裁切局部调整逐张核] --> C
  SYNC797 --> Q
  PSYNC797[把全选同步当整批一致、自动同步忘关改串整组，或上一张设置全套下一张误判] -.阻断.-> C
  PSYNC797 -.阻断.-> Q
  PRESET798[官网产品图修图预设的 B2B 用法：只存共性基线不存裁切局部，套用后逐张核帽色，改预设先改名留版] --> C
  PRESET798 --> Q
  PPRESET798[把修图预设当一键成片、保存时全勾带进裁切局部，或改了预设不改名复现不出旧版误判] -.阻断.-> C
  PPRESET798 -.阻断.-> Q
  PROOF799[官网产品图软打样的 B2B 用法：上站前先按目标色域预演帽色溢出，调整只动打样副本不动母版] --> C
  PROOF799 --> Q
  PPROOF799[把屏幕上鲜艳当买家看到的一样、不开色域警告就导出，或在母版上为印刷改色误判] -.阻断.-> C
  PPROOF799 -.阻断.-> Q
  HIST800[官网产品图直方图与溢出警告的 B2B 用法：白帽看高光红警告、黑帽看阴影蓝警告，背景纯白不算溢出] --> C
  HIST800 --> Q
  PHIST800[把直方图铺满当合格、白背景红警告当帽面溢出，或一键自动影调当交付误判] -.阻断.-> C
  PHIST800 -.阻断.-> Q
  FC801[官网强制颜色模式的 B2B 用法：买家开高对比度时按钮边框与选中态还在，帽色色卡不靠背景色传意] --> C
  FC801 --> Q
  PFC801[把高对比度当深色模式、靠阴影渐变分按钮，或全站禁用强制颜色保外观误判] -.阻断.-> C
  PFC801 -.阻断.-> Q
  PC802[官网对比度偏好的 B2B 用法：买家要更强对比时弱边框与次要文字加固，默认版先过下限不靠偏好补救] --> C
  PC802 --> Q
  PPC802[把对比度偏好当默认版补救、custom 当 more，或加固时改动帽色本身误判] -.阻断.-> C
  PPC802 -.阻断.-> Q
  PRT803[官网减少透明度偏好的 B2B 用法：买家要不透明界面时图上文字与弹窗底板改实色，默认版先可读不靠信号补救] --> C
  PRT803 --> Q
  PPRT803[把减少透明度当对比度偏好、默认半透明压图靠信号补救，或不支持的浏览器当已响应误判] -.阻断.-> C
  PPRT803 -.阻断.-> Q
  IC804[官网反色显示信号的 B2B 用法：系统把整页颜色反过来时帽款图反回原色、阴影关掉，颜色名照常给] --> C
  IC804 --> Q
  PIC804[把反色当深色模式、给智能反色再反一次图片，或不支持的浏览器当没反色误判] -.阻断.-> C
  PIC804 -.阻断.-> Q
  DR805[官网动态范围信号的 B2B 用法：买家屏幕能显示高动态范围时帽款图可给高亮版，标准版先站得住、颜色名照常给] --> C
  DR805 --> Q
  PDR805[把 dynamic-range high 当高动态范围已开启、只给高亮版不留标准版，或把视频平面信号当整页信号误判] -.阻断.-> C
  PDR805 -.阻断.-> Q
  CG806[官网色域信号的 B2B 用法：买家屏幕色域更宽时帽款图可给更鲜艳版，sRGB 版先选色准确、颜色名照常给] --> C
  CG806 --> Q
  PCG806[把 color-gamut p3 当帽色与实物一致、只给鲜艳版不留 sRGB 版，或把视频平面信号当整页信号误判] -.阻断.-> C
  PCG806 -.阻断.-> Q
  PRM807[官网减少动态偏好的 B2B 用法：买家开了减少动态就关掉轮播平移与缩放，帽款图与询价入口静止可达] --> C
  PRM807 --> Q
  PPRM807[把 no-preference 当买家喜欢动态、只写样式表脚本轮播照转，或 reduce 下删光状态反馈误判] -.阻断.-> C
  PPRM807 -.阻断.-> Q
  PCS808[官网深色模式偏好的 B2B 用法：买家系统开了深色就整页跟随，帽款图不压暗、表单控件不留白底] --> C
  PCS808 --> Q
  PPCS808[把 light 当买家明示选了浅色、只改背景文字不声明 color-scheme 表单留白底，或给帽款图统一压暗滤镜误判] -.阻断.-> C
  PPCS808 -.阻断.-> Q
  MCB809[官网单色与颜色位深信号的 B2B 用法：买家设备只能显灰阶时靠文字与纹理分帽款，颜色名照常给] --> C
  MCB809 --> Q
  PMCB809[把 monochrome 当买家开了灰阶模式、color 位数高当帽色与实物一致，或低位深下只靠颜色分色卡误判] -.阻断.-> C
  PMCB809 -.阻断.-> Q
  CI810[官网索引色表信号的 B2B 用法：现代真彩屏值为零不等于没颜色，只给索引色设备收装饰、默认版先站得住] --> C
  CI810 --> Q
  PCI810[把 color-index 为零当设备没颜色、条目多当帽色准确，或靠它给现代买家分版本误判] -.阻断.-> C
  PCI810 -.阻断.-> Q
  SCR811[官网脚本可用性信号的 B2B 用法：买家浏览器禁用脚本时帽款信息与询价入口仍可用，只收脚本控件、不藏内容] --> C
  SCR811 --> Q
  PSCR811[把 scripting 为 enabled 当本站脚本已跑通、none 就藏规格与询价入口，或拿它测第三方组件误判] -.阻断.-> C
  PSCR811 -.阻断.-> Q
  DM812[官网显示模式信号的 B2B 用法：买家从桌面图标或全屏打开时导航与询价入口自备，不靠浏览器后退与地址栏] --> C
  DM812 --> Q
  PDM812[把 display-mode 为 standalone 当买家已安装应用、清单请求值当实际模式，或全屏下靠浏览器导航找询价入口误判] -.阻断.-> C
  PDM812 -.阻断.-> Q
  ORI813[官网横竖屏信号的 B2B 用法：买家旋转或分屏时帽款图与询价入口不断，只按视口形状调排版、不当设备判断] --> C
  ORI813 --> Q
  PORI813[把 orientation 当设备横竖、landscape 当桌面大屏，或软键盘弹出翻横屏就重排询价表单误判] -.阻断.-> C
  PORI813 -.阻断.-> Q
  HOV814[官网悬停与指针信号的 B2B 用法：触屏买家不用悬停也能开菜单与询价，悬停只做增强、粗指针放大可点区] --> C
  HOV814 --> Q
  PHOV814[把 hover 为 hover 当买家在用鼠标、菜单只靠悬停打开，或粗指针下可点区仍按鼠标尺寸误判] -.阻断.-> C
  PHOV814 -.阻断.-> Q
  UPD815[官网刷新速度信号的 B2B 用法：慢刷新与打印买家看静态版也完整，动画只给快刷新增强、不代替帽款信息] --> C
  UPD815 --> Q
  PUPD815[把 update 为 fast 当买家喜欢动画、slow 当网速慢藏内容，或 none 下链接与询价入口靠悬停才显形误判] -.阻断.-> C
  PUPD815 -.阻断.-> Q
  RES816[官网像素密度信号的 B2B 用法：高密度屏帽图要够清、低密度买家不陪跑大图，选图交给浏览器描述、不靠媒体查询硬切换] --> C
  RES816 --> Q
  PRES816[把高密度当大屏、全站只发最大图，或用媒体查询逐档硬换承重帽图误判] -.阻断.-> C
  PRES816 -.阻断.-> Q
  AR817[官网宽高比信号的 B2B 用法：宽屏分屏下帽图与询价入口不断，测视口形状不测设备、不用精确比卡档、与同名属性分工] --> C
  AR817 --> Q
  PAR817[把宽比当桌面、精确比卡档，或与同名 aspect-ratio 属性混用误判] -.阻断.-> C
  PAR817 -.阻断.-> Q
  WH818[官网视口宽高信号的 B2B 用法：断点按帽款内容排不下处定、不按设备名单定，窄窗与矮窗下询价入口不断] --> C
  WH818 --> Q
  PWH818[把视口宽度当设备、照抄设备断点表，或只管宽不管矮窗误判] -.阻断.-> C
  PWH818 -.阻断.-> Q
  CQ819[官网容器查询与视口查询分工的 B2B 用法：帽款卡片按所在栏位宽窄换版、整页骨架仍按视口，同一卡片放侧栏与主栏都不挤] --> C
  CQ819 --> Q
  PCQ819[把容器查询当视口查询的替代、只看窗口猜卡片栏宽，或滥用 size 致卡片塌陷误判] -.阻断.-> C
  PCQ819 -.阻断.-> Q
  CSQ820[官网容器样式与滚动状态查询的 B2B 用法：主题变体靠自定义属性、粘性询价条靠滚动状态增强，默认版不靠命中才完整] --> C
  CSQ820 --> Q
  PCSQ820[把样式查询当查普通属性、无值查询当开关，或把滚动状态当承重显形误判] -.阻断.-> C
  PCSQ820 -.阻断.-> Q
  ACQ821[官网锚点定位与锚点容器查询的 B2B 用法：规格说明贴着触发按钮、翻边时箭头跟着换向，不支持时说明仍可达] --> C
  ACQ821 --> Q
  PACQ821[把锚点定位当普通绝对定位、同名锚点全站共用，或把翻边样式写在容器自身误判] -.阻断.-> C
  PACQ821 -.阻断.-> Q
  PV822[官网锚点浮层条件隐藏的 B2B 用法：先翻边保住规格说明、实在放不下才隐藏，承重信息不靠浮层存活] --> C
  PV822 --> Q
  PPV822[把 position-visibility 当溢出修复、默认就隐藏承重说明，或单复数拼写不实测误判] -.阻断.-> C
  PPV822 -.阻断.-> Q
  PTO823[官网锚点浮层首次呈现选位的 B2B 用法：默认位够用就不抢位、空间明显更大才换边，规格说明不因选位跳动] --> C
  PTO823 --> Q
  PPTO823[把 position-try-order 当溢出翻边排序、默认位够用还抢位，或只写选位不给备选位误判] -.阻断.-> C
  PPTO823 -.阻断.-> Q
  PT824[官网锚点浮层简写与备选位成对核对的 B2B 用法：简写省略选位会重置为 normal，备选位清单与选位一次写全] --> C
  PT824 --> Q
  PPT824[把 position-try 简写当只改备选位、省略选位以为保留原值，或自定义备选名无定义还以为会生效误判] -.阻断.-> C
  PPT824 -.阻断.-> Q
  PTR825[官网锚点浮层自定义备选定义的 B2B 用法：定义只管位置尺寸边距与对齐，换位时要关掉旧定位方式，重名以最后定义为准] --> C
  PTR825 --> Q
  PPTR825[把 @position-try 当任意样式块、换位不关旧 position-area，或同名定义以为合并误判] -.阻断.-> C
  PPTR825 -.阻断.-> Q
  PA826[官网锚点浮层区域值的 B2B 用法：九宫格选格不混写两套词，单关键词的隐含第二词先算清，规格说明不盖住触发按钮] --> C
  PA826 --> Q
  PPA826[把 position-area 单关键词当只占一格、混写物理与逻辑词，或以为 inset 仍按页面算误判] -.阻断.-> C
  PPA826 -.阻断.-> Q
  PA827[官网锚点浮层默认锚点成对核对的 B2B 用法：显式命名与隐式调用分开写，normal 不猜、auto 不乱用，规格说明贴对触发按钮] --> C
  PA827 --> Q
  PPA827[把 position-anchor 写了就当已贴附、隐式锚点处处自动，或拿 normal 当已关联误判] -.阻断.-> C
  PPA827 -.阻断.-> Q
  AF828[官网锚点函数 anchor() 与 anchor-size() 的 B2B 用法：边距定位与尺寸跟随分开写，回退值先算清，规格说明不因函数失效飘走] --> C
  AF828 --> Q
  PAF828[把 anchor-size() 写进边距当已贴附、边词不兼容静默回退，或承重说明不写回退误判] -.阻断.-> C
  PAF828 -.阻断.-> Q
  ANS829[官网锚点命名与作用域的 B2B 用法：重复卡片同名必限范围，all 与具名分开选，规格说明贴自己那张卡] --> C
  ANS829 --> Q
  PANS829[把重复卡片共用一个锚点名当各贴各的、作用域写 all 误伤跨区浮层，或以为作用域管隐式关联误判] -.阻断.-> C
  PANS829 -.阻断.-> Q
  AC830[官网锚点居中对齐 anchor-center 的 B2B 用法：边距管贴哪边、居中管对中线，规格说明对准触发按钮] --> C
  AC830 --> Q
  PAC830[把 anchor-center 当普通 center、两轴都写死边距还指望居中，或隐式弹窗不写 auto 误判] -.阻断.-> C
  PAC830 -.阻断.-> Q
  AO831[官网锚点原点对齐 anchor-origin 的 B2B 边界：形式语法里出现不等于现在能用，规格说明仍用 anchor-center] --> C
  AO831 --> Q
  PAO831[把 anchor-origin 当 anchor-center 的现行同义词、看到形式语法就上站，或拿原点对齐代替规格说明居中误判] -.阻断.-> C
  PAO831 -.阻断.-> Q
  BIMI832[邮件品牌标识 BIMI 的 B2B 边界：先把 DMARC 收紧到执行档，再谈收件箱标志，证书与商标归 Kaneko 定] --> Q
  PBIMI832[把加一条 BIMI 记录当显示标志、DMARC 还在监测档就申请证书，或把收件箱标志当送达率保证误判] -.阻断.-> Q
  MTA833[邮件传输加密策略 MTA-STS 与 TLS 报告的 B2B 边界：先开报告看两周，再从测试档切执行档，写错 MX 会挡住买家来信] --> Q
  PMTA833[把 MTA-STS 当发信送达工具、没看报告就切执行档，或策略漏写 MX 挡住买家来信误判] -.阻断.-> Q
  DANE834[邮件 DANE 与 TLSA 记录的 B2B 边界：没有 DNSSEC 就没有 DANE，证书对不上会让买家来信重试到过期] --> Q
  PDANE834[把加一条 TLSA 当开 DANE、没开 DNSSEC 就发布，或证书轮换不更新 TLSA 挡住买家来信误判] -.阻断.-> Q
  ARC835[邮件转发认证链 ARC 的 B2B 边界：转发弄坏 SPF 与 DKIM 时靠中间方封印作证，本站自己加不了记录救回] --> Q
  PARC835[把转发后 DMARC 失败当本站认证没配好、以为加一条 ARC 记录就能救，或中间方不封印还指望收件方放行误判] -.阻断.-> Q
  SPF836[SPF 记录查询上限的 B2B 边界：加发信服务前先数展开后的查询数，超十次整条记录永久错误、不是只影响新加的那家] --> Q
  PSPF836[把 SPF 条目数当查询数、超限后只怪新加的发信服务，或把永久错误当临时故障等自愈误判] -.阻断.-> Q
  RUA837[DMARC 聚合报告 rua 的 B2B 边界：报告指到外部域名没授权会被静默忽略，没报告不等于没人冒用] --> Q
  PRUA837[加了 rua 没收到报告就断定没人冒用、只看 SPF 与 DKIM 原始通过不看对齐，或为未知来源放松 DMARC 策略误判] -.阻断.-> Q
  RUF838[DMARC 失败报告 ruf 与 fo 的 B2B 边界：逐封失败报告含原信内容、多数大收件方不发，只作短期诊断不开常开] --> Q
  PRUF838[开了 ruf 没收到报告就断定认证没问题、把含原信的失败报告常开当日常监控，或 ruf 指向共用邮箱误判] -.阻断.-> Q
  ALIGN839[DMARC 对齐模式与子域策略的 B2B 边界：默认宽松对齐够用，严格对齐和子域分档先盘发信域名再开，pct 已被测试档取代] --> Q
  PALIGN839[把严格对齐当更安全直接开、以为子域自动跟主域同档，或还用 pct 百分比慢慢收紧误判] -.阻断.-> Q
  DKIM840[DKIM 密钥长度与选择器轮换的 B2B 边界：新密钥用新选择器并行过渡，1024 位只是下限不是目标，空 p 等于撤销] --> Q
  PDKIM840[在原选择器原地换 DKIM 密钥、把 1024 位当目标档，或把空 p 当没配好填回去误判] -.阻断.-> Q
  ED841[DKIM Ed25519 双签的 B2B 边界：新算法只作第二签名与 RSA 并行，不同选择器、同一发信域，不单独替代 RSA] --> Q
  PED841[把 Ed25519 当 RSA 的直接替代只签一种、两算法共用一个选择器，或以为验证方必须实现就处处能验误判] -.阻断.-> Q
  PTR842[发信 IP 的 PTR 与正向确认的 B2B 边界：有 PTR 还不够，主机名须解析回同一发信 IP，改记录找 IP 持有方不在域名面板] --> Q
  PPTR842[只查 PTR 有值就宣布发信 IP 没问题、在域名面板加 PTR 记录当修复，或拿 PTR 闭环代替 SPF/DKIM/DMARC 误判] -.阻断.-> Q
  EHLO843[发信 EHLO/HELO 主机名的 B2B 边界：自报主机名须是可解析的主机名，与 PTR 同名是本站判定线，不一致本身不是标准拒收理由] --> Q
  PEHLO843[自报 localhost 或短名当正常、EHLO 与 PTR 不一致就断定必被拒收，或拿 EHLO 名字判 DMARC 对齐误判] -.阻断.-> Q
  SPFHELO844[SPF 的 HELO 身份与空信封的 B2B 边界：HELO 名下也要有 SPF 授权，退信通知的空信封按 postmaster@HELO 名核对] --> Q
  PSPFHELO844[信封 SPF 过了就不管 HELO 名、给 HELO 名加宽松记录保过，或退信通知被拦还按普通邮件查误判] -.阻断.-> Q
  UNSUB845[退订头与一键退订的 B2B 边界：正文退订链接不等于一键退订，两头齐全且被 DKIM 签名覆盖才算数] --> Q
  PUNSUB845[只在正文放退订链接就当一键退订、退订地址只接 GET 不接 POST，或退订头没进 DKIM 签名误判] -.阻断.-> Q
  FBID846[Feedback-ID 投诉归因头的 B2B 边界：标识按批分组不按封唯一，没进 DKIM 签名或量不够就没数据，没数据不等于没投诉] --> Q
  PFBID846[把 Feedback-ID 填成每封唯一值、加头却没进 DKIM 签名，或没看到反馈数据就断定没投诉误判] -.阻断.-> Q
  LISTID847[List-ID 邮件列表标识头的 B2B 边界：一个名单一个稳定标识、只在自有域名命名空间铸造，一对一报价信不套名单头] --> Q
  PLISTID847[把 List-ID 每批换新、借用别人域名命名空间，或给一对一报价信也套名单头误判] -.阻断.-> Q
  LCMD848[List 命令头的 B2B 边界：只加真实存在的命令入口，公告类名单 List-Post 写 NO，命令地址不冒充询盘入口] --> Q
  PLCMD848[把 List-Help 等命令头凑齐全套、公告名单还留可发帖地址，或把命令地址当询盘入口误判] -.阻断.-> Q
  AUTO849[Auto-Submitted 自动回复标识头的 B2B 边界：询盘确认与休假回复标 auto-replied，收到非 no 值不再自动回复，人工报价信不标] --> Q
  PAUTO849[询盘确认信不标 auto-replied、人工报价信标成机器信，或收到机器信还互触发循环误判] -.阻断.-> Q
  XARS850[X-Auto-Response-Suppress 抑制自动回复头的 B2B 边界：只在微软生态请求抑制、按类选值不写 All 一刀切，人工报价信不加] --> Q
  PXARS850[机器信写 All 挡掉退信、人工报价信也抑制不在岗回复，或把厂商抑制头当全网标准误判] -.阻断.-> Q
  MDN851[已读回执请求头 Disposition-Notification-To 的 B2B 边界：只是请求对方可静默忽略，没回执不等于没看，报价信默认不加] --> Q
  PMDN851[给报价信加已读回执催确认、没收到回执就断定买家没看，或把显示回执当已读懂误判] -.阻断.-> Q
  THR852[回复线程头 In-Reply-To 与 References 的 B2B 边界：在原信上回复才挂得住上下文，新写一封同主题不等于同一线程，报价跟进不另起炉灶] --> Q
  PTHR852[新写一封同主题当回复、改主题断线程，或把 References 链截断重排误判] -.阻断.-> Q
  FSR853[From、Sender 与 Reply-To 的 B2B 边界：From 是作者、Reply-To 定回复落点，表单通知别把买家地址塞进 From] --> Q
  PFSR853[把买家邮箱塞进表单通知 From、Reply-To 指向无人看的 noreply，或拿 Sender 当回复地址误判] -.阻断.-> Q
  TCB854[To、Cc 与 Bcc 的 B2B 边界：To 写要行动的人、Cc 只知情，Bcc 藏地址不藏风险、报价信不密送外人] --> Q
  PTCB854[把知情人全塞 To、报价信密送外人，或 Bcc 收件人回复全部暴露误判] -.阻断.-> Q
  RCV855[Received 与 Return-Path 追踪头的 B2B 边界：从上往下是新到旧，只信自家服务器加的那行查延迟与冒用] --> Q
  PRCV855[把 Received 从下往上读反、整链当可信路径，或拿 Return-Path 当回复地址误判] -.阻断.-> Q
  MSGID856[Message-ID 标识头的 B2B 边界：一封信一个全局唯一标识、修订换新，右半域名只保唯一不证身份] --> Q
  PMSGID856[把 Message-ID 当发信人邮箱、重发改版沿用旧标识，或拿右半域名对不上断冒用误判] -.阻断.-> Q
  DATE857[Date 与 Subject 头的 B2B 边界：Date 是定稿待发时刻不是送达时刻，Subject 只给人读、回复只加一个 Re:] --> Q
  PDATE857[把 Date 当送达或阅读时刻、时区偏移读反，或回复叠多个 Re: 与改主题断上下文误判] -.阻断.-> Q
  MIME858[MIME-Version 与 Content-Type 头的 B2B 边界：顶层写 1.0 宣告合规，类型与子类型写实、参数写对，缺失按纯文本 US-ASCII 读] --> Q
  PMIME858[把 MIME-Version 写成别的值或每部分都加、Content-Type 只写大类不写子类型，或附件类型与真实文件对不上误判] -.阻断.-> Q
  CTE859[Content-Transfer-Encoding 头的 B2B 边界：标签必须与实际编码一致，复合体只在最内层编码，不认识的编码按二进制附件读] --> Q
  PCTE859[把含非英文正文标成 7bit、给 multipart 整体套 base64，或自创编码值指望买家邮箱解开误判] -.阻断.-> Q
  MULTI860[multipart 多部分结构的 B2B 边界：分隔线唯一且不进正文，前后言会被忽略，mixed 装独立部分、alternative 装同一内容的多个版本] --> Q
  PMULTI860[把重要话写进 preamble 或 epilogue、分隔线撞进正文，或拿 alternative 装附件与正文误判] -.阻断.-> Q
  REL861[multipart/related 与 Content-ID 的 B2B 边界：内嵌图靠 cid 引用同信图片部分，type 必须与根部分一致，引用对不上图就裂] --> Q
  PREL861[把内嵌图只写 cid 却不带图片部分、Content-ID 两边对不上，或拿 related 装独立附件误判] -.阻断.-> Q
  CDL862[Content-Description 与邮件 Content-Language 头的 B2B 边界：描述只给人看不代替文件名，语言标只声明正文语言不触发翻译] --> Q
  PCDL862[把 Content-Description 当文件名或正文说明、邮件 Content-Language 当翻译开关，或与官网响应头混为一谈误判] -.阻断.-> Q
  CD863[邮件 Content-Disposition 与 filename 参数的 B2B 边界：inline 自动显、attachment 待买家点开，文件名只是建议、非英文走 filename* 编码] --> Q
  PCD863[把 attachment 当强制下载、filename 当最终保存名，或中文文件名直塞参数与路径误判] -.阻断.-> Q
  CMD864[邮件 Content-MD5 头的 B2B 边界：只查传输有没有改坏，不证发件人、不当数字签名] --> Q
  PCMD864[把 Content-MD5 当发件人证明或数字签名、给整组套校验，或校验对不上就断定被篡改误判] -.阻断.-> Q
  CLOC865[邮件 Content-Location 与 Content-Base 头的 B2B 边界：前者给同信图片部分贴网址标签，后者已被现行标准移除、不得再发] --> Q
  PCLOC865[把 Content-Location 当图片真实出处或官网规范址、继续发送 Content-Base，或相对网址对不上就断定图片缺失误判] -.阻断.-> Q
  IMP866[邮件 Importance、Priority 与 Sensitivity 头的 B2B 边界：重要只是提示、优先源自网关语境、敏感不等于保密] --> Q
  PIMP866[把 Importance 标高当加急送达、Priority 当优先通道、Sensitivity 当保密手段，或缺失就反推不重要误判] -.阻断.-> Q
  RBY867[邮件 Reply-By、Expiry-Date 与 Expires 头的 B2B 边界：Reply-By 只是请求回复的时限、Expiry-Date 已废弃，Expires 现可一般使用但过期不等于自动删除] --> Q
  PRBY867[把 Reply-By 当买家必须回复的截止令、继续发送已废弃的 Expiry-Date，或给报价信加 Expires 指望过期自动消失误判] -.阻断.-> Q
  DLV868[邮件 Delivery-Date 与 Deferred-Delivery 头的 B2B 边界：前者是网关记的送达时刻、后者只是延迟投递信息，两者都不供一般使用、都不能当定时发送或送达证明] --> Q
  PDLV868[把 Delivery-Date 当买家已收到报价的证明、给报价信加 Deferred-Delivery 指望定时送达，或缺失就断定未送达误判] -.阻断.-> Q
  LDT869[邮件 Latest-Delivery-Time 与 Originator-Return-Address 头的 B2B 边界：前者只是请求的最晚投递时刻且基础设施不据此行动，后者只是网关语境的发信人回退地址，两者都不供一般使用、不当送达保证或退信去向] --> Q
  PLDT869[把 Latest-Delivery-Time 当最晚送达保证、Originator-Return-Address 当退信或回复去向，或缺失就反推无时限无回退误判] -.阻断.-> Q
  ALT870[邮件 Alternate-Recipient 与 Prevent-NonDelivery-Report 头的 B2B 边界：前者只是网关语境下投递不成时可否转交备选收件人的控制、缺省为允许，后者只是是否要未送达报告的意愿、缺省为生成，两者都不供一般使用、不当转交开关或退信开关] --> Q
  PALT870[把 Alternate-Recipient 当禁止转交或指定备选收件人、Prevent-NonDelivery-Report 当关闭退信，或没退信就断定已送达误判] -.阻断.-> Q
  GDR871[邮件 Generate-Delivery-Report 与 Content-Return 头的 B2B 边界：前者只是网关语境下送达成功时是否要送达报告的意愿、缺省为不生成，后者已废弃、只是未送达通知是否带回内容的旧指示，两者都不当送达证明或退信内容开关] --> Q
  PGDR871[把 Generate-Delivery-Report 当送达回执保证、Content-Return 当退信带回原文开关，或没报告就断定未送达误判] -.阻断.-> Q
  OBS872[邮件 Obsoletes 与 Supersedes 头的 B2B 边界：前者已废弃、后者是其改名版且网关语境不供一般使用，两者都只是指向被更正替换的旧信引用、不当撤回或作废旧报价的开关] --> Q
  POBS872[把 Obsoletes 或 Supersedes 当撤回作废旧报价开关、以为对方邮箱会自动删旧信，或缺失就断定旧报价仍有效误判] -.阻断.-> Q
  CID873[邮件 Content-Identifier 与 X400-Content-Identifier 头的 B2B 边界：前者已废弃、后者是其改名版且网关语境不供一般使用，两者都只是标识信件内容的文本串、不当报价编号或内容指纹] --> Q
  PCID873[把 Content-Identifier 或 X400-Content-Identifier 当报价编号或内容指纹、与 Content-ID 混用，或缺失就断定版本不对误判] -.阻断.-> Q
  INC874[邮件 Incomplete-Copy 头的 B2B 边界：只是网关语境下表示正文部分缺失的指示且不供一般使用，不当附件完整性证明、缺件清单或补发开关] --> Q
  PINC874[把 Incomplete-Copy 当缺件清单或补发开关、缺失就断定资料完整，或带头就判定报价资料无效误判] -.阻断.-> Q
  CKW875[邮件 Comments 与 Keywords 头的 B2B 边界：两者都是可选的信息字段、只供人阅读，不当内部分类标签、搜索索引保证或正文替代] --> Q
  PCKW875[把 Keywords 当邮箱自动分类或搜索保证、把 Comments 当内部备注藏正文，或缺失就断定询盘无主题误判] -.阻断.-> Q
  ENC876[邮件 Encrypted 头的 B2B 边界：已废弃且规范不足、未广泛实现，加头不等于加密，不当保密证明或加密开关] --> Q
  PENC876[把 Encrypted 头当加密开关或保密证明、带头就断定内容已加密，或缺失就断定信件不安全误判] -.阻断.-> Q
  ENC877[邮件 Encoding 头的 B2B 边界：1990 年实验性多部分旧方案，不当现行 MIME 拆分、字符集或传输编码开关] --> Q
  PENC877[把 Encoding 当现行 MIME 多部分拆分或字符集开关、带头就按行数切报价正文，或缺失就断定附件不可读误判] -.阻断.-> Q
  LANG878[邮件 Language 头的 B2B 边界：X.400 网关语境的内容语言代码且不供一般使用，不当现行语言标、翻译或选版开关] --> Q
  PLANG878[把 Language 当现行语言标给报价信加头指望翻译选版、与 Content-Language 和 Accept-Language 混用，或缺失就断定正文语言不明误判] -.阻断.-> Q
  CONV879[邮件 Conversion 与 Conversion-With-Loss 头的 B2B 边界：网关语境下可否转码与可否有损转码的指示且不供一般使用，不当防乱码或保真开关] --> Q
  PCONV879[把 Conversion 或 Conversion-With-Loss 当防乱码保真开关给报价信加头、以为 prohibited 能阻止对方转码，或缺失就断定正文会被改坏误判] -.阻断.-> Q
  MTYPE880[邮件 Message-Type 头的 B2B 边界：只是网关语境下标记 X.400 转来的送达报告且不供一般使用，不当信件分类或送达证明] --> Q
  PMTYPE880[把 Message-Type 当信件分类标签给报价信加头、以为 Delivery Report 值能证明送达，或缺失就断定不是送达报告误判] -.阻断.-> Q
  AUTOSUB881[邮件 Autosubmitted 头的 B2B 边界：无连字符的网关语境自动提交指示且不供一般使用，不当现行 Auto-Submitted 自动回复标识] --> Q
  PAUTOSUB881[把 Autosubmitted 当 Auto-Submitted 给确认信加头、以为带头就能防自动回复循环，或缺失就断定是人工信误判] -.阻断.-> Q
  AUTOFWD882[邮件 Autoforwarded 头的 B2B 边界：网关语境自动转发指示且不供一般使用，不当转发证明或自动回复标识] --> Q
  PAUTOFWD882[把 Autoforwarded 当转发证明或自动回复标识给确认信加头、带头就断定已转发，或缺失就断定没转发误判] -.阻断.-> Q
  DISCX883[邮件 Discarded-X400-IPMS-Extensions 头的 B2B 边界：网关语境下无法映射的 X.400 IPM 扩展丢弃记录且不供一般使用，不当附件丢失清单或补发开关] --> Q
  PDISCX883[把 Discarded-X400-IPMS-Extensions 当附件丢失清单或补发开关、带头就断定内容已损坏，或缺失就断定资料完整误判] -.阻断.-> Q
  DISCM884[邮件 Discarded-X400-MTS-Extensions 头的 B2B 边界：网关语境下无法映射的 X.400 MTS 扩展丢弃记录且不供一般使用，不当投递失败证明或重发开关] --> Q
  PDISCM884[把 Discarded-X400-MTS-Extensions 当投递失败证明或重发开关、带头就断定投递异常，或缺失就断定投递成功误判] -.阻断.-> Q
  DISCR885[邮件 Disclose-Recipients 头的 B2B 边界：X.400 信封属性的收件人名单披露指示且不供一般使用，不当密送隐藏或名单公开开关] --> Q
  PDISCR885[把 Disclose-Recipients 当密送隐藏或名单公开开关、带头就断定其他收件人已披露或已隐藏，或缺失就断定名单安全误判] -.阻断.-> Q
  XCR886[邮件 X400-Content-Return 头的 B2B 边界：网关语境下未送达通知是否带回原文的指示且不供一般使用，不当退信内容控制开关] --> Q
  PXCR886[把 X400-Content-Return 当退信带回或不带回报价原文的开关、带头就断定退信必带原文，或缺失就断定原文不会外泄误判] -.阻断.-> Q
  XCT887[邮件 X400-Content-Type 头的 B2B 边界：网关语境下标记 X.400 内容类型的登记且不供一般使用，不当现行 MIME Content-Type 或附件类型开关] --> Q
  PXCT887[把 X400-Content-Type 当现行 MIME Content-Type 给报价信加头、与 Content-Type 混用，或缺失就断定正文附件类型不明误判] -.阻断.-> Q
  XMTS888[邮件 X400-MTS-Identifier 头的 B2B 边界：网关语境下标记 X.400 消息传输系统标识的登记且不供一般使用，不当现行 Message-ID 或投递追踪编号] --> Q
  PXMTS888[把 X400-MTS-Identifier 当现行 Message-ID 或报价追踪编号给报价信加头、带头就断定可追踪投递，或缺失就断定信件无标识误判] -.阻断.-> Q
  XORG889[邮件 X400-Originator 头的 B2B 边界：网关语境下标记 X.400 发信人的登记且不供一般使用，不当现行 From 或回复落点] --> Q
  PXORG889[把 X400-Originator 当现行 From 或回复落点给报价信加头、带头就断定发信人已核实，或缺失就断定发信人不明误判] -.阻断.-> Q
  XRCV890[邮件 X400-Received 头的 B2B 边界：网关语境下标记 X.400 接收轨迹的登记且不供一般使用，不当现行 Received 或送达证明] --> Q
  PXRCV890[把 X400-Received 当现行 Received 或报价送达证明给报价信加头、带头就断定已送达，或缺失就断定未送达误判] -.阻断.-> Q
  XRCPT891[邮件 X400-Recipients 头的 B2B 边界：网关语境下标记 X.400 收件人的登记且不供一般使用，不当现行 To/Cc/Bcc 或名单可见性开关] --> Q
  PXRCPT891[把 X400-Recipients 当现行 To/Cc/Bcc 或报价信收件人名单给报价信加头、带头就断定名单已披露或已隐藏，或缺失就断定收件人不明误判] -.阻断.-> Q
  XTR892[邮件 X400-Trace 头的 B2B 边界：网关语境下标记 X.400 追踪信息的登记且不供一般使用，不当现行 Received 链或送达追踪开关] --> Q
  PXTR892[把 X400-Trace 当现行 Received 链或报价送达追踪开关给报价信加头、带头就断定路径可追踪已送达，或缺失就断定无追踪误判] -.阻断.-> Q
  CFEAT893[邮件 Content-features 头的 B2B 边界：用媒体特征表达式标注 MIME 正文部分的特征，不当 Content-Type、附件处置或买家设备能力开关] --> Q
  PCFEAT893[把 Content-features 当 Content-Type 或附件开关给报价信加头、带头就断定买家设备能打开附件，或缺失就断定附件不可读误判] -.阻断.-> Q
  CALT894[邮件 Content-Alternative 头的 B2B 边界：登记为有替代内容可用、状态仍为进行中，不当 multipart/alternative 结构或纯文本回退开关] --> Q
  PCALT894[把 Content-Alternative 当 multipart/alternative 结构或纯文本回退开关给报价信加头、带头就断定买家能看到替代版，或缺失就断定没有纯文本版误判] -.阻断.-> Q
  CDUR895[邮件 Content-Duration 头的 B2B 边界：标注音视频正文部分的秒数时长，不当工厂视频实际时长、附件完整或买家已观看证明] --> Q
  PCDUR895[把 Content-Duration 当工厂视频实际时长、附件完整或买家已观看证明给报价信加头、带头就断定视频没问题，或缺失就断定媒体损坏误判] -.阻断.-> Q
  CTTYPE896[邮件 Content-Translation-Type 头的 B2B 边界：只在多语言邮件的语言部分标注原文、人工译或机器译，不当翻译质量、买家语言偏好或自动选版保证] --> Q
  PCTTYPE896[把 Content-Translation-Type 当翻译质量证明或自动选版开关给单语报价信加头、带 human 就断定译文无误，或缺失就断定没有译文误判] -.阻断.-> Q
  MM897[邮件 multipart/multilingual 结构的 B2B 边界：一封信带多语言版本靠前言加语言部分加语言无关部分，不当买家邮箱自动选版或报价可读保证] --> Q
  PMM897[把 multipart/multilingual 当买家邮箱必自动选对语言给报价信套多语言结构、顺序堆各语言版，或缺失就断定买家读不懂误判] -.阻断.-> Q
  MRFC898[邮件 message/rfc822 嵌套部分的 B2B 边界：正文里装一封完整信件用于转发与多语言语言部分，不当原信真实、买家已读或报价送达证明] --> Q
  PMRFC898[把 message/rfc822 当原信真实或买家已读证明给报价信套嵌套部分、整封内层信 base64 编码，或缺失就断定原信不存在误判] -.阻断.-> Q
  MPART899[邮件 message/partial 分片部分的 B2B 边界：大信拆成多封靠 id、number、total 拼回，不当买家邮箱必自动重组或大附件送达保证] --> Q
  PMPART899[把 message/partial 当大附件必自动拼回给报价信分片发送、只发一片就断定完整，或缺失就断定大信发不出误判] -.阻断.-> Q
  MEXT900[邮件 message/external-body 外部引用部分的 B2B 边界：正文不随信、只给取用方式，不当买家必自动取回或大附件送达保证] --> Q
  PMEXT900[把 message/external-body 当买家必自动取回给报价信只放外部引用、引用在就断定附件已到，或缺失就断定大附件发不出误判] -.阻断.-> Q
  MGLOB901[邮件 message/global 国际化嵌套部分的 B2B 边界：装的是含 UTF-8 信头的完整信件，不当买家邮箱必展开或国际化地址送达保证] --> Q
  PMGLOB901[把 message/global 当买家邮箱必展开给报价信套国际化嵌套、带该类型就断定国际化地址必送达，或缺失就断定非英文信头发不出误判] -.阻断.-> Q
  MGH902[邮件 message/global-headers 国际化信头部分的 B2B 边界：只回传 UTF-8 信头、没有正文，不当报价已送达、退信原因已明或原信完整证明] --> Q
  PMGH902[把 message/global-headers 当报价已送达或原信完整证明给报价信套国际化信头部分、带该类型就断定退信原因已明，或缺失就断定退信不可信误判] -.阻断.-> Q
  MGDS903[邮件 message/global-delivery-status 国际化退信状态部分的 B2B 边界：状态字段可带 UTF-8 地址与本地化诊断，不当报价已送达、买家已读或退信终判证明] --> Q
  PMGDS903[把 message/global-delivery-status 当报价已送达或买家已读证明、带该类型就断定退信原因终判，或缺失就断定退信不可信误判] -.阻断.-> Q
  MDS904[邮件 message/delivery-status 退信状态部分的 B2B 边界：Action 与 Status 逐收件人定结果，delayed 不当退信、delivered 不当买家已读] --> Q
  PMDS904[把 message/delivery-status 当买家已读证明、delayed 就断定退信失败，或缺失就断定送达误判] -.阻断.-> Q
  MDN905[邮件 message/disposition-notification 处置通知部分的 B2B 边界：displayed 只说明显示过，不当买家读懂或同意报价] --> Q
  PMDN905[把 message/disposition-notification 的 displayed 当买家读懂同意、deleted 当拒绝报价，或没回执就断定没看误判] -.阻断.-> Q
  MGDN906[邮件 message/global-disposition-notification 国际化处置通知部分的 B2B 边界：UTF-8 封装不升级处置语义，displayed 仍不当读懂同意] --> Q
  PMGDN906[把 message/global-disposition-notification 当更可信的已读证明、旧客户端读不懂就当没回执，或套国际化型就当海外送达更好误判] -.阻断.-> Q
  TRH907[邮件 text/rfc822-headers 信头回传部分的 B2B 边界：只回传原信信头、没有正文，不当报价已送达、退信终判或原信完整证明] --> Q
  PTRH907[把 text/rfc822-headers 当报价已送达或原信完整证明、只看信头定退信原因，或缺失就断定报告不可信误判] -.阻断.-> Q
  MRPT908[邮件 multipart/report 报告容器的 B2B 边界：容器只装人读、机器报告与可选回传，不当退信终判、送达或已读证明] --> Q
  PMRPT908[把 multipart/report 容器当退信终判或送达已读证明、只看 report-type 不读第二部分，或结构不齐就断定报告无效误判] -.阻断.-> Q
  MFR909[邮件 message/feedback-report 反馈报告部分的 B2B 边界：滥用反馈只作待核信号，不当买家投诉成立、账号已封或报价送达证明] --> Q
  PMFR909[把 message/feedback-report 当买家投诉成立或账号已封、只看 Feedback-Type 就自动停发改名单，或缺失就断定发信无风险误判] -.阻断.-> Q
  MTS910[邮件 message/tracking-status 追踪状态部分的 B2B 边界：无回执时最后手段的追踪回应，delivered 不当买家已读、opaque 不当没收到] --> Q
  PMTS910[把 message/tracking-status 的 delivered 当买家已读、delayed 当退信、opaque 或无回应就断定没收到误判] -.阻断.-> Q
  MN911[邮件 message/news 新闻文章部分的 B2B 边界：已废弃类型，转发新闻文章改用 message/rfc822，不当新闻稿或买家询盘证明] --> Q
  PMN911[把 message/news 当新闻稿已发布或买家询盘、仍写进新流程，或把文章提交新闻软件误判] -.阻断.-> Q
  MH912[邮件 message/http 单条 HTTP 报文封装部分的 B2B 边界：装的是单个请求或响应快照，不当买家访问、询盘提交或报价送达证明] --> Q
  PMH912[把 message/http 当买家已访问本站或已提交询盘、把封装响应状态当报价送达，或回放封装请求误判] -.阻断.-> Q
  AH913[邮件 application/http 多条 HTTP 报文流水线封装部分的 B2B 边界：装的是一至多条同类报文，不当访问人数、询盘数或报价送达证明] --> Q
  PAH913[把 application/http 流水线条数当访问人数或询盘数、把其中状态当报价送达，或回放流水线请求误判] -.阻断.-> Q
  WOOL924[含羊毛帽子美国标签要素的 B2B 边界：羊毛与再生羊毛百分比永远单列，四要素齐全才定稿，羊绒与特种毛名称有门槛] --> Q
  PWOOL924[含羊毛帽子只写羊毛混纺不写百分比、低于 5% 就并入其他纤维，或把羊绒特种毛名称当卖点随便写误判] -.阻断.-> Q
  PPWR962[出口帽子欧盟包装经营者义务逐条的 B2B 边界：制造商责任不可转嫁、供应商只交证据、授权代表可选且不能代编技术文件、进口商先核后投放] --> Q
  PPPWR962[把欧盟包装经营者义务读成工厂替签、授权代表全包或进口商只收货误判] -.阻断.-> Q
  PPWR963[出口帽子欧盟包装生产者责任组织、授权与费用调制的 B2B 边界：交组织代办不等于免责、授权要过核验与担保、费用按可回收等级调制不是工厂报价项] --> Q
  PPPWR963[把欧盟包装生产者责任组织代办读成免责、授权读成注册、或把回收费打包进工厂报价误判] -.阻断.-> Q
  PPWR964[出口帽子欧盟包装回收收集与押金系统的 B2B 边界：分类回收管全部包装、押金只管饮料瓶罐，帽子包装不收押金也不承诺回收率] --> Q
  PPPWR964[把欧盟包装押金系统套到帽子包装、或把成员国回收目标读成工厂承诺误判] -.阻断.-> Q
```
  MSHTTP914[邮件 message/s-http 安全 HTTP 报文封装部分的 B2B 边界：已废弃的实验性封装，不当 HTTPS 安全送达或买家询盘证明] --> Q
  PMSHTTP914[把 message/s-http 当 HTTPS 安全送达证明、仍写进新流程，或回放封装请求误判] -.阻断.-> Q
  MBHTTP915[邮件 message/bhttp 二进制 HTTP 报文封装部分的 B2B 边界：单条请求或响应的二进制表示，不当买家访问、询盘提交或加密送达证明] --> Q
  PMBHTTP915[把 message/bhttp 当买家已访问或已提交询盘、把二进制当已加密送达，或回放封装请求误判] -.阻断.-> Q
  MIMDN916[邮件 message/imdn+xml 即时消息处置通知部分的 B2B 边界：displayed 只表示已呈现，不当买家已读懂、同意报价或认证送达证明] --> Q
  PMIMDN916[把 message/imdn+xml 的 displayed 当买家已读懂或同意报价、把 forbidden 当拒绝，或把无回报当没收到误判] -.阻断.-> Q
  MCPIM917[邮件 message/CPIM 即时消息封装部分的 B2B 边界：有限使用的跨协议消息格式，不当买家身份核实、已送达或已加密证明] --> Q
  PMCPIM917[把 message/CPIM 的 From 当买家身份核实、把可能带安全保护当已加密送达，或把封装当已读同意误判] -.阻断.-> Q
  MSIPF918[邮件 message/sipfrag SIP 消息片段部分的 B2B 边界：只是完整 SIP 消息的子集，不当通话已接通、买家已确认或身份已核实证明] --> Q
  PMSIPF918[把 message/sipfrag 片段当完整 SIP 消息、把状态行当通话接通或买家确认，或回放片段误判] -.阻断.-> Q
  MSIP919[邮件 message/sip 完整 SIP 消息封装部分的 B2B 边界：装的是一条完整请求或响应副本，不当新通话、买家确认或身份核实证明] --> Q
  PMSIP919[把 message/sip 封装当新通话或买家已确认、把 From 当身份核实，或回放封装消息误判] -.阻断.-> Q
  AQL920[帽子出货抽样检验（AQL）的 B2B 边界：先写清批、水平与缺陷分级，再谈接收数，抽样通过不当零缺陷保证] --> Q
  PAQL920[把 AQL 数值当缺陷率保证、只报数值不写批量水平与分级，或抽样通过当零缺陷误判] -.阻断.-> Q
  MARK921[出口纸箱唛头与单据一致的 B2B 边界：正唛四要素逐字对单，侧唛与搬运符号分开，物流条码标签不当唛头替代] --> Q
  PMARK921[把唛头当可有可无的印刷、箱面与装箱单提单写法不一致，或拿物流条码标签代替正唛误判] -.阻断.-> Q
  ORIGIN922[出口帽子原产地标记的 B2B 边界：美国逐顶英文国名且不被设计地盖住，欧盟英国先分纤维标签与原产地声明] --> Q
  PORIGIN922[把纸箱唛头当原产地标记、美国货只在外箱写产地或被设计地标签盖住，或把欧盟英国纤维标签当原产地强制误判] -.阻断.-> Q
  FIBER923[出口帽子纤维成分与护理标签的 B2B 边界：美国头饰在纤维法与护理规则外、含羊毛转入羊毛法规，欧盟纤维标签另判] --> Q
  PFIBER923[把美国服装纤维与护理标签套到帽子上、含羊毛仍用头饰豁免，或把联邦不强制当买家与欧盟也不要求误判] -.阻断.-> Q
  CARE925[出口帽子欧盟护理符号的 B2B 边界：欧盟法规不管护理、符号走自愿标准，商标要授权、顺序五件套不拆] --> Q
  PCARE925[把欧盟护理符号当法规强制或随手抄图、只放一个水洗符号，或欧盟不强制就拒绝买家护理要求误判] -.阻断.-> Q
  UKLBL926[出口帽子英国标签的 B2B 边界：大不列颠成分英文强制、护理与产地可选，北爱对齐欧盟法规，符号许可不可转让] --> Q
  PUKLBL926[把英国当欧盟一版标签、成分只写中文或混纺不分部件，或以为买家有护理符号许可工厂就能随便印误判] -.阻断.-> Q
  REO927[出口帽子北爱与欧盟责任经营者的 B2B 边界：没设在欧盟或北爱的责任方就不能上市，进口商默认承接、授权代表须书面委托] --> Q
  PREO927[以为 B2B 供货就与通用产品安全法规无关、随便印一个欧盟地址当责任方，或买家是进口商还另买授权代表误判] -.阻断.-> Q
  EMB928[出口刺绣帽子欧盟英国成分标签的 B2B 边界：绣面达表面积 10% 才强制分开标底布与绣线，7% 装饰重量是另一把尺] --> Q
  PEMB928[把刺绣帽子一律只标帽身成分、用绣线重量 7% 代替绣面 10%，或把缝纫线当绣线误判] -.阻断.-> Q
  EPR929[出口帽子欧盟包装生产者责任的 B2B 边界：通常欧盟进口商是生产者并逐国注册，中国工厂交包装数据，直达终端用户才可能自己成生产者] --> Q
  PEPR929[把中国工厂当欧盟包装生产者拿一国注册号答全欧、以为 B2B 供货不用交包装数据，或直达终端用户仍套进口商承接误判] -.阻断.-> Q
  UKEPR930[出口帽子英国包装生产者责任的 B2B 边界：义务落在设在英国的品牌方或进口商身上并看双门槛，中国工厂交包装材料与重量数据，欧盟注册不顶英国] --> Q
  PUKEPR930[把英国包装责任当欧盟一证通用、以为小批量买家不用报数据就不用交包装重量，或品牌方委托进口就与责任无关误判] -.阻断.-> Q
  PPT931[出口帽子英国塑料包装税的 B2B 边界：税看成品塑料包装部件与再生含量，注册看进口方 10 吨门槛，工厂交逐部件重量与再生证据] --> Q
  PPPT931[把英国塑料包装税当包装生产者责任同一套、以为再生含量达标就不用登记，或口头称再生袋却无证据误判] -.阻断.-> Q
  HH932[出口帽子英国包装家庭与非家庭判定的 B2B 边界：单顶袋与邮寄包装默认家庭，组装与运输包装归非家庭，改判非家庭须三情形之一加证据留 7 年] --> Q
  PHH932[以为卖给英国批发商单顶袋就是非家庭包装、整箱外箱也报家庭，或口头说企业客户就改判非家庭误判] -.阻断.-> Q
  PUBBIN933[出口帽子英国公共垃圾桶类包装的 B2B 边界：清单只列食品饮料烟草等即食类，帽子包装不在清单内，家庭判定后不再重复报] --> Q
  PPUBBIN933[把单顶袋小就当公共垃圾桶类、家庭与公共垃圾桶两处重复报，或清单外就断定不用交材料重量误判] -.阻断.-> Q
  RAM934[出口帽子英国包装可回收性评估分级的 B2B 边界：只有大型生产者须评估家庭包装，红黄绿按材料类别判，无证据自动红色，工厂交成分证据不自称绿色] --> Q
  PRAM934[把可回收性评估当所有买家都要做、单顶袋自称绿色可回收，或缺成分证据还以为能报黄色误判] -.阻断.-> Q
  FLEX935[出口帽子英国单顶软塑料袋可回收性分级的 B2B 边界：软塑料现行与 2027 版都不能绿色，无回收计划证据即红色，工厂交成分不承诺黄色] --> Q
  PFLEX935[把单顶软塑料袋当单材质就能绿色、成分达标就能黄色，或降解袋更环保误判] -.阻断.-> Q
  PAPER936[出口帽子英国纸板吊牌与卡纸可回收性分级的 B2B 边界：纸板可绿色但小尺寸、闪粉覆膜与非纸含量会降级，工厂交尺寸成分不自称绿色] --> Q
  PPAPER936[把纸板吊牌当纸质就绿色、尺寸小无所谓，或覆膜闪粉不影响分级误判] -.阻断.-> Q
  RIGID937[出口帽子英国硬塑料挂钩与定型内托可回收性分级的 B2B 边界：聚乙烯聚丙烯聚酯才有绿色可能，小件炭黑与异材标签会降级，工厂交聚合物尺寸不自称绿色] --> Q
  PRIGID937[把硬塑料挂钩内托当塑料硬就绿色、黑色小件无所谓，或异材标签不影响分级误判] -.阻断.-> Q
  METAL938[出口帽子英国吊牌绳带与金属包装件可回收性分级的 B2B 边界：绳带丝带属其他材料默认红色，钢铝包装件尺寸与非金属占比过线才绿色，帽子本体金属件不算包装] --> Q
  PMETAL938[把吊牌绳带当小件不登记、金属就绿色，或拿帽子本体钢扣眼圈充包装材料误判] -.阻断.-> Q
  FBC939[出口帽子英国覆膜纸板与纸塑复合吊牌内托可回收性分级的 B2B 边界：塑料占比过 5% 转纤维复合类，非纸占比过 15% 红色，双面覆膜与镀铝厚度决定降级] --> Q
  PFBC939[把覆膜吊牌当普通纸板报绿色、塑料占比答不出，或双面覆膜镀铝厚度不登记误判] -.阻断.-> Q
  GLASSWOOD940[出口帽子英国玻璃与木包装件可回收性分级的 B2B 边界：钠钙玻璃才有绿色通路，木件默认红色回收计划才黄色，帽子本体玻璃木饰不算包装] --> Q
  PGLASSWOOD940[把木质吊牌当天然材料报绿色、玻璃不认种类，或本体玻璃木饰误进包装表误判] -.阻断.-> Q
  TAKEBACK941[出口帽子英国包装回收计划证据细则的 B2B 边界：五项标准全过才黄色封顶，品牌专属与要买东西才收都不合格，工厂只索买家证据不自建计划] --> Q
  PTAKEBACK941[把买家口头回收承诺、品牌专属或买东西才收的计划当黄色证据误判] -.阻断.-> Q
  DISPOSAL942[出口帽子英国包装处置费与分级调制的 B2B 边界：费只落在英国大型生产者身上，红色倍数逐年升、绿色折扣靠红色池子再分配，工厂交逐件重量不承诺费额] --> Q
  PDISPOSAL942[把英国包装处置费揽到工厂、红色当小事或承诺绿色节省误判] -.阻断.-> Q
  CONFIRMED943[出口帽子英国 2026–2027 年确认处置费逐项的 B2B 边界：确认费已发布、按吨按材料按分级计费，工厂只交重量数据不承诺费额] --> Q
  PCONFIRMED943[把英国确认处置费当单顶报价、用示意费谈确认年或拿多数评级当逐件结论误判] -.阻断.-> Q
  DRAFT944[出口帽子英国 2027–2029 年红色倍数草案上调与医疗包装例外的 B2B 边界：草案未定稿、现行倍数仍有效，工厂不拿草案数承诺买家] --> Q
  PDRAFT944[把英国调制倍数草案当定稿、把医疗例外套帽子包装或拿草案数承诺买家误判] -.阻断.-> Q
  PPWR945[出口帽子欧盟包装设计与物质要求的 B2B 边界：可回收总要求已适用、设计分级与减量分阶段到 2030 年，工厂交材料与重量证据不自称等级] --> Q
  PPPWR945[把欧盟包装 2030 年分级当现行证书、把空隙率或 PFAS 套错对象误判] -.阻断.-> Q
  PPWR946[出口帽子欧盟塑料包装再生含量目标的 B2B 边界：单顶塑料袋归其他类 2030 年 35%、只认消费后再生料且按工厂年度平均，工厂交来源证据不自称比例] --> Q
  PPPWR946[把帽子塑料袋套接触敏感档、把生产废料算再生或逐袋承诺 35% 误判] -.阻断.-> Q
  PPWR947[出口帽子欧盟包装符合性评估与声明主体的 B2B 边界：声明按包装类型由制造商签、进口商核验留存，工厂作供应商交证据包不替签不称证书] --> Q
  PPPWR947[把欧盟包装声明当工厂证书、一单一份或角色未定就承诺文件误判] -.阻断.-> Q
  PPWR948[出口帽子欧盟包装标签与批次标识的 B2B 边界：现行先做批次号与制造商进口商名称地址，统一分类标签等实施法不自印图样] --> Q
  PPPWR948[把欧盟包装标签全当 2028 年未来事、自印统一图样或漏批次号误判] -.阻断.-> Q
  PPWR949[出口帽子欧盟包装减量与空隙率的 B2B 边界：减量无统一百分比、50% 只管组合运输电商填充，填充料算空隙] --> Q
  PPPWR949[把欧盟 50% 空隙率套到单顶袋、用填充料宣称降空隙或编造减量百分比误判] -.阻断.-> Q
  PPWR950[出口帽子欧盟包装物质限制的 B2B 边界：四种重金属合计上限管全部包装、PFAS 限值只管食品接触，工厂交逐件证据不凭材质宣称达标] --> Q
  PPPWR950[把 PFAS 套帽子包装、重金属读成每种 100 或凭材质宣称达标误判] -.阻断.-> Q
  PPWR951[出口帽子欧盟单次使用包装形式限制的 B2B 边界：2030 年禁的是附件五形式加用途组合，帽子组装膜与单顶袋不自动中招、超薄手提袋要量厚度] --> Q
  PPPWR951[把欧盟 2030 年形式禁令读成全部单次塑料包装禁用、或漏量超薄手提袋厚度误判] -.阻断.-> Q
  PPWR952[出口帽子欧盟可堆肥包装的 B2B 边界：强制可堆肥只点名茶咖啡与果蔬贴标，帽子袋吊牌不自动中招、降解塑料反走回收设计线] --> Q
  PPPWR952[把欧盟强制可堆肥读成全部包装、或把降解袋当合规捷径误判] -.阻断.-> Q
  PPWR953[出口帽子欧盟可重复使用包装的 B2B 边界：纸板组装运输箱不在重复使用目标内、结实不等于可重复使用、称可重复使用须九项标准加回收系统] --> Q
  PPPWR953[把欧盟运输包装重复使用目标读成纸箱必须换周转箱、或把结实当可重复使用误判] -.阻断.-> Q
  PPWR954[出口帽子欧盟生物基塑料包装的 B2B 边界：现行无生物基含量目标、不抵再生含量，2028 年审查后才可能立法] --> Q
  PPPWR954[把欧盟生物基审查读成现行强制换袋、或拿生物基抵再生含量误判] -.阻断.-> Q
  PPWR955[出口帽子欧盟包装分销、履约与上下游追溯的 B2B 边界：分销商供货前查注册标签与主体标识、履约不破坏合规、自有品牌或改包装视为制造商、上下游身份留存 5/10 年] --> Q
  PPPWR955[把欧盟分销履约读成转手无责、或贴牌改包装仍是轻义务误判] -.阻断.-> Q
  PPWR956[出口帽子欧盟包装自由流通与成员国加码的 B2B 边界：合第 5–12 条的包装成员国不得禁限、额外国家要求不得冲突或拦货，但注册缴费与明文弹性仍逐国问] --> Q
  PPPWR956[把欧盟自由流通读成一包通关、或某国要求照单全改误判] -.阻断.-> Q
  PPWR957[出口帽子欧盟包装适用范围与什么算包装的 B2B 边界：不分材料与工商业家庭全覆盖、吊牌算包装而帽子本体部件不算、空包装投放也算] --> Q
  PPPWR957[把欧盟包装范围读成 B2B 不管、或吊牌太小不算包装误判] -.阻断.-> Q
  PPWR958[出口帽子欧盟包装附件一边缘件归类的 B2B 边界：附件一只是指示清单、定义才决定，防尘袋按功能算包装而干燥剂帽撑须逐件留理由] --> Q
  PPPWR958[把欧盟包装附件一读成查表定性、或未点名边缘件不管误判] -.阻断.-> Q
  PPWR959[出口帽子欧盟包装处罚与形式不合规的 B2B 边界：法规不设欧盟统一罚款额、成员国 2027 年 2 月 12 日前定规则，文件缺失持续可被禁售召回] --> Q
  PPPWR959[把欧盟包装处罚读成欧盟统一罚款表、2027 年宽限期或文件缺失无后果误判] -.阻断.-> Q
  PPWR960[出口帽子欧盟包装市场监督与风险处置的 B2B 边界：一国查出风险可扩到全欧盟与边境，合规包装仍有风险也可被要求整改撤回] --> Q
  PPPWR960[把欧盟包装市场监督读成一国查处只影响一国、或文件齐就不会被处置误判] -.阻断.-> Q
  PPWR961[出口帽子欧盟包装协调标准与符合性推定的 B2B 边界：标准须刊欧盟公报才有推定、只推定其覆盖部分，共同规范是标准缺位时的后备] --> Q
  PPPWR961[把欧盟包装协调标准读成有标准号就有符合性推定、或一标盖全部要求误判] -.阻断.-> Q
  PPWR965[出口帽子欧盟包装重复使用鼓励与回收目标的 B2B 边界：回收率是成员国目标不是工厂承诺，成员国可加码但不得拦合规包装] --> Q
  PPPWR965[把欧盟包装全国回收目标读成工厂回收率承诺、或把重复使用鼓励读成帽子包装强制误判] -.阻断.-> Q
  PPWR966[出口帽子欧盟包装回收目标计算规则的 B2B 边界：分母分子都是成员国全国账，复合包装按材料拆、5% 不是免报线] --> Q
  PPPWR966[把欧盟包装回收目标计算规则读成单批回收率算法、或把 5% 读成材料免报线误判] -.阻断.-> Q
  PPWR967[出口帽子欧盟包装回收目标计入重复使用的 B2B 边界：成员国可下调目标最多五个百分点，工厂不拿可重复使用换回收承诺] --> Q
  PPPWR967[把欧盟包装回收目标计入重复使用读成买家自动抵扣、或把运输包装与无系统包装读成可计入误判] -.阻断.-> Q
  PPWR968[出口帽子欧盟包装废弃物预防与管理信息的 B2B 边界：信息义务在欧盟生产者一侧，工厂供材料事实不代写消费者处置说明] --> Q
  PPPWR968[把欧盟包装废弃物信息义务读成工厂袋面印制或官网代发、或把可堆肥读成可家庭堆肥误判] -.阻断.-> Q
  PPWR969[出口帽子欧盟包装报告与数据库的 B2B 边界：报告主体是成员国，工厂只交准确可汇总的逐件数据] --> Q
  PPPWR969[把欧盟包装报告义务读成工厂直报欧盟、或把包装数据库读成公开买家商业数据误判] -.阻断.-> Q
  PPWR970[出口帽子欧盟包装知识应用分层与停写判定：25 篇条文先分三层用，没有真实询盘触发不再逐条成篇] --> Q
  PPPWR970[把欧盟包装法规逐条成篇当覆盖成果、或把预警层数值写进报价承诺误判] -.阻断.-> Q
  CHK971[核对单未实测总账与停建判定：27 份单入口齐全不等于已应用，没有真实触发不再新建同类单] --> Q
  PCHK971[把核对单入口齐全当已应用、或用新建核对单掩盖未实测欠账误判] -.阻断.-> Q
