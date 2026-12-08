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
```

机器可读数据见 `nodes.json` 和 `edges.json`。新增知识点时先加节点，再补关系，最后更新问题解决卡。
