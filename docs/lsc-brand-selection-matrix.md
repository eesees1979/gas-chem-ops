# LSC（Local Scrubber）厂牌选型矩阵

> 来源：某厂《LSC selection rule.ppt》（20 页，NX & RD LSC standard，F12P4/5/6 经验）。
> 厂牌身份经公开资料交叉核实；本矩阵为单一厂经验，非通用强制标准，实际选型须以本厂 ESH 规范、NTCC 审核与供应商最新规格书为准。

## 1. LSC 定义与安装目的

Local Scrubber（LSC，本地废气处理单元）为独立废气处理设备，采高温、水洗、触媒等方式分解制程有害废气，是第一级前端废气处理设备，位于机台 Pump 出口与厂务 SEX 风管之间。

- 保障员工生命安全与公司资产：有效处理危害性气体
- 提升产能：降低 SEX 风管阻塞、腐蚀、积水问题，机台不受后端管路影响
- 降低环境冲击：使排放废气更接近自然空气

## 2. 合格 LSC 的判据（原厂 ESH 规范）

| 项目 | 要求 |
|---|---|
| 毒性气体出口 | < 1×STEL |
| 可燃气体出口 | < 1/10 LEL |
| 腐蚀性气体出口 | < 1×STEL 或 DRE > 90% |
| 箱体材质 | inlet / outlet chamber tank 符合 FM4910 |
| 审核 | 通过 NTCC 审核 |

## 3. 四种处理工艺

| 工艺 | 流程 | 要点与代表机型 |
|---|---|---|
| 电热水洗 | 水洗 → 电热 → 水洗 | 无明火，CR 内仅允许此型；KT-1000FA / IPI-310B / CDO-863 属此类 |
| 燃烧水洗 | 燃烧 → 水洗 | 粉体/腐蚀处理强，产生 CO2 与废水；Edwards Atlas、DAS STYRAX/ESCAPE 属此类 |
| 电浆水洗 | 电浆 → 水洗 | 低能耗处理 PFC；CSK-PLASMA、KPL-Series、DAS STYRAX(plasma-wet) 属此类 |
| 吸附（滤材） | 吸附桶 / 干式滤材 | 无明火、无水、常温被动式；CS-250、IPI-DS11、Edwards GRC 属此类 |

## 4. 厂牌身份对照（PPT 型号代码 → 公开资料核实）

| 代码 | 厂牌 | 代表机型 | 处理原理 | 在本厂经验中的角色 | 核实 |
|---|---|---|---|---|---|
| KT | Kanken Techno 康肯（日本 / 台湾康肯环保设备） | KT-1000FA / KT-1000EP / KT-1000HA / KPL-Series | 电热式为主；KT-1000HA 为高温型（NF3/C2F6/C3F8，>1100℃），KPL 为电浆式 | CVD/PVD/DIFF/ETCH 主力；H2-EPI 大流量专用机型 KT-1000EP；KT-1000FA 单一机台 H2 ≤ 10 slm | 是 |
| IPI | 臺禹科機 Integrated Plasma Inc.（台湾） | IPI-310A / IPI-310B / IPI-DS11（对应 SGA-310 湿-热-湿、DS-11 干式） | 湿-热-湿 / 干式吸附 / 燃烧水洗 / 电浆 / PFC 触媒 | DIFF 主力（IPI-310B）；离子注入 IPI-DS11 干式；常作第二来源 | 是 |
| CS | CS CLEAN SOLUTIONS（德国，干式吸附领导厂） | CS-250 / CS-195DC（CLEANSORB 干式滤材系列） | 常温干式化学吸附（granulate chemisorption），被动式、无燃料/水/电力 | PPT 第 19 页明确称「CS-250 吸附式 LSC」，取代佳霖 O3 destruct；NiSiX Sputter 主力 | 是 |
| CSK | CSK Inc.（韩国，2016 并入 Atlas Copco；台湾莘湜科技） | CSK-PLASMA / CSK-HESTIA / CSK-Hestia-s / CSK-Hestia-T / CSK-COSMOS | 电浆水洗 / 燃烧水洗 / 干式吸附（催化化学吸附剂） | ETCH 主力（CSK-PLASMA）；EUV（CSK-COSMOS）；III-V MOCVD（CSK-HESTIA）；CR 内替代方案 | 是 |
| DAS | DAS Environmental Expert（德国戴思环保） | DAS DUO / DAS DUE / DAS STYRAX / DAS AQUABATE / DAS SALIX / DAS LARCH | 燃烧水洗 / 电浆水洗 / 湿式洗涤 / 静电集尘 | EPI（AQUABATE）、ETCH/CVD（STYRAX）、湿式制程（SALIX）；Cost-down 案例由 Edwards Helios 改 DAS STYRAX | 是 |
| EDWARDS | Edwards Vacuum（Atlas Copco 集团，英国） | EDWARDS-Atlas / Atlas Helios / Atlas TCS / TPU / Kronis / Etch / GRC 干式 / PCS | 内燃式燃烧（Alzeta 燃烧器）；GRC 为干式热床吸附；Helios 专用于高流量 H2 EPI/MOCVD | TiN Hard Mask、Metal Etch、EPI/Batch EPI；DRE：NF3>99%、F2>99%、CF4>90%，流量至 1200 slm | 是 |
| CDO | ECOSYS / ATMI CDO（Controlled Decomposition Oxidation） | CDO-863 / CDO-859 / CDO-368 | 受控分解氧化 + 水洗（电阻加热反应段），无燃料、无有毒试剂；FM4910 油箱 | Poly / TiN Nitride / SOD curing 等 DIFF 段；CDO-863 专处理 F2 腔体清洗废气 | 是 |
| GDO | GDO 1886-ST（PPT 标注，厂牌未公开核实） | GDO 1886-ST | 未公开核实；按 PPT 与 IPI-310B 并列用于 SiN/ALD SiN 判断为湿式/电热类 | TEL Indy SiN/ALD SiN 的第二或并列机型 | 否 |
| 佳霖 | 佳霖科技（O3 destruct，PPT 标注） | 佳霖 O3 destruct | O3 分解装置（非标准 LSC） | F12P4/5/6 CVD 既有 O3 destruct，因安全机制不符 300mm 需求且运行成本过高，CS-250 替换 | 部分 |

## 5. 厂牌 × 机型 × 制程选型矩阵

| 厂牌 | 机型 | 原理 | 适配制程 | 适用区域 | 适配气体 | 关键约束 | PPT 页 |
|---|---|---|---|---|---|---|---|
| KT | KT-1000FA | 电热水洗 | Hi-k metal gate、ALD-TiN、Cu Barrier/Seed、SiCoNi、Metal Sputter CVD、SiC/DDSiN、OD poly PF/W-plug、spacer OX/HDP/PSG、ELK、TEOS/SiC/SiOC/SiGe、Anneal/DPN、Oxide Wet Etch | CVD/PVD、DIFF、IMP（退火）、ETCH（湿式） | SiH4、SiH2Cl2、WF6、PH3、4MS；一般 CVD/薄膜毒性气体 | 单一机台 H2 ≤ 10 slm；CR 内可用；无明火、较吸附式省耗材、无燃烧式 CO2 问题 | 页 3/6/7/8/11/12/13 |
| KT | KT-1000EP | 电热式（大流量 H2 EPI 型） | SiGe EPI（AMAT / ASM）、HK Cluster、ms anneal 等大流量 H2 制程 | EPI/MOCVD、CVD/PVD、DIFF | H2 > 40 slm（EPI）、H2 > 10 slm（CVD/DIFF） | 依 rule 判断是否需防回火 heating jacket 与 HOT N2 | 页 6/7/8/13/16 |
| KT | KT-1000HA | 高温电热（>1100℃） | NF3、C2F6、C3F8 高 GWP 气体腔体清洗 | ETCH / CVD 清洗 | NF3、C2F6、C3F8 | 需高温；成本高于 FA，按 PFC 减排要求选用 | 公开资料（PPT 型号表未列，作为 KT 系列补充） |
| KT | KPL-Series | 电浆 | CF4、SF6、PFC 高温分解需求 | ETCH | CF4、SF6、PFCs | 电浆式，作为非燃烧式选项 | 公开资料（KT 系列补充） |
| IPI | IPI-310A / IPI-310B | 湿-热-湿 | SiN/ALD SiN、Poly、SiN/Nitride/TEOS、SiCN/SiRN、SiN/ALD SiN；第二来源 | DIFF 主力、CVD/PVD 第二来源 | 一般毒性/腐蚀性制程尾气 | DIFF 单一机台 H2 ≤ 10 slm；与 KT-1000FA 并用 | 页 8/11/12/15 |
| IPI | IPI-DS11 | 干式吸附 | NiSiX Sputter、High/Middle current implant、Cluster/Cryo implanter | IMP、CVD/PVD（第二来源） | 离子注入剧毒氢化物、金属前驱物 | 干式滤材，需穿透管理 | 页 11/12/15 |
| CS | CS-250 / CS-195DC | 常温干式化学吸附 | NiSiX Sputter、O3 destruct 替换、ms anneal（CS-195DC） | CVD/PVD、CVD O3 处理 | PH3、AsH3、SiH4 等剧毒/自燃；O3 | 无明火、无水、无废水；饱和即换、废介质按危废；PPT 案例 10 年省 NT$1,488,070（15 set） | 页 11/16/19 |
| CSK | CSK-PLASMA | 电浆水洗 | Metal、STI/Recess/Bevel、PR ETCH、Contact/Trench/Via、Poly/Trench、FinFET PORM、PR Asher | ETCH 主力；CR 内安装时的电热式替代 | 含氟蚀刻气体（CF4、SF6、高流量 PFC） | 有 PFC 或装于 CR 内 → 仅选用非燃烧式 LSC；fire arrest（防回火）多配 V | 页 10/11/13/14 |
| CSK | CSK-HESTIA / -s / -T | 燃烧水洗 / 干式吸附（依配置） | III-V Semiconductor Epitaxy（Aixtron）、GaN on Si、NSD SiCP Epi | MOCVD / EPI / RD ROOM | III-V 族前驱物（AsH3、PH3 等） | III-V gas 且超危害标准 → Pump outlet 串接吸附式 LSC | 页 13/14/16 |
| CSK | CSK-COSMOS | 电浆/复合式 | EUV NXE3100（ASM） | EUV | EUV 制程特殊尾气 | PPT 仅列 P45 LSC(N20) 一格 | 页 13 |
| DAS | DAS DUO / DAS DUE | 燃烧水洗（ESCAPE DUO，双反应器备用） | 通用 POU；与 STYRAX 组合用于 EPI Cost-down | EPI、ETCH、CVD | 多种半导体制程废气 | 双反应器可达 >99% 运行时间；闭环低耗水 | 页 14/18 |
| DAS | DAS STYRAX / STRYAX | 燃烧水洗或电浆水洗（可选） | SiGe/Si epi、Dual ACP EPI（取代 Edwards Helios）、Metal/STI Etch | EPI、ETCH、CVD | PFC 减排要求；EPI 高流量 | Cost-down 案例：4 set Edwards Helios → 2× STYRAX + DUO，省 3.6 m²、10 年省 NT$62,423,035 | 页 13/14/17/18 |
| DAS | DAS AQUABATE / AQUAbate | 湿式洗涤 | SiGe/Si epi（ASM Epsilon 3200） | EPI | 磊晶/CVD 水溶性尾气 | N28 代次替换 KT-1000EP | 页 13/14 |
| DAS | DAS SALIX / Salyx | 湿式洗涤 | N14 FinFET wet clean surface prep（DNS SU3200） | BENCH / 湿式制程 | 单片湿法清洗废气 | PPT 第 17 页案例：SU-3200 switch box 改湿式 LSC，Tool 省 NT$6,720,000、14.42 m²、5760 CMH | 页 16/17/20 |
| EDWARDS | EDWARDS-Atlas（TCS/TPU/Etch/Kronis） | 内燃式燃烧水洗 | TiN Hard Mask、Metal Etch、Si Recess Etch、FinFET Hard Mask Removal、Batch EPI | CVD/PVD、ETCH、EPI | NF3/F2、PFC（ClF3、C2F6、C3F8）、CF4/SF6 | DRE NF3>99%、F2>99%、CF4>90%；流量至 1200 slm；燃烧式在 CR 内受限 | 页 11/13/14/16 |
| EDWARDS | Atlas Helios | 燃烧式（H2 专用） | 低压 EPI / MOCVD 高流量 H2 制程 | EPI / MOCVD | 高流量 H2 + 毒性载气 | Cost-down 案例中被 DAS STYRAX 取代（装机空间与总成本） | 页 17/18 + 公开资料 |
| CDO | CDO-863 / CDO-368 | 受控分解氧化 + 水洗 | Poly、TiN Nitride、SOD curing（STI fill） | DIFF | F2 腔体清洗（CDO-863 专用）、一般含氟 | 无燃料/有毒试剂、FM4910 油箱；Semi S2/CE | 页 12/15 + 公开资料 |
| GDO | GDO 1886-ST | 未核实（湿式/电热类） | SiN/ALD SiN（TEL Indy） | CVD/PVD、DIFF | 一般 SiN 制程尾气 | 厂牌未公开核实，须向供应商确认 DRE 与 FM4910 材质 | 页 11/12 |

## 6. 五大区域决策规则（PPT 页 5-10）

### 6.1 EPI/MOCVD（PPT 第 6 页）

- 是否安装于 CR 内 → 是：CR 内只允许安装电热式 LSC
- 是否有含 III-V 族 GAS → 是：Pump outlet 需串接吸附式 LSC
- H2 flow > 40 slm → 是：需使用大流量 H2 EPI type LSC；否：使用一般 Etch 燃烧式
- 依现场空间大小及 gas flow 选择适合的 LSC 与台数
- NEW TOOL 有 LSC 未曾使用过的 GAS → 请原厂提供该 GAS DRE 评估与使用上限
- 依 gas 需求确认除 H2 外其余 GAS DRE & flow 皆符合标准
- 依 rule 选择是否需要防回火 heating jacket / HOT N2

**厂牌提示**：KT-1000EP（大流量 H2）、DAS AQUABATE / STYRAX + DUO、CSK-HESTIA（III-V）、Edwards Atlas Helios

### 6.2 CVD/PVD（PPT 第 7 页）

- Chamber 含 III-V 族 gas 且超过危害标准 → 是：Pump outlet 需串接吸附式 LSC
- H2 flow > 10 slm → 是：使用 KT-1000EP；否：使用 KT-1000FA（单一机台 H2 ≤ 10 slm）
- 依现场空间及 gas flow 选择 LSC 与台数
- NEW TOOL 新 GAS → 原厂提供 DRE 评估及使用上限
- 依 gas 需求确认除 H2 外其余 GAS DRE & flow 符合标准
- 依 rule 选择防回火 heating jacket / HOT N2

**厂牌提示**：KT-1000FA 主力、CS-250（NiSiX）、IPI-310B 第二来源、Edwards Atlas、GDO 1886-ST

### 6.3 DIFF（PPT 第 8 页）

- 是否安装于 CR 内 → 否：若无特殊需求将以电热式为主
- Chamber 含 III-V 族 gas 且超过危害标准 → 是：Pump outlet 需串接吸附式 LSC
- H2 flow > 10 slm → 是：使用 KT-1000EP；否：使用 IPI-310B & KT-1000FA（单一机台 H2 ≤ 10 slm）
- NEW TOOL 新 GAS → 原厂提供 DRE 评估及使用上限
- 依 gas 需求确认除 H2 外其余 GAS DRE & flow 符合标准
- 依 rule 选择防回火 heating jacket / HOT N2

**厂牌提示**：IPI-310B / IPI-310A 主力、CDO-863/368、KT-1000FA/EP、GDO 1886-ST

### 6.4 IMP（PPT 第 9 页）

- Tool 是否使用燃烧性 gas → 否：依 GAS 需求选适合 LSC 并安装在 DRY LSC 前端
- 是否在 CR 内安装 → 是：依燃烧性 GAS 种类及用量选适合的电热式 LSC，安装在 DRY LSC 前端
- 依现场空间及 gas flow 选择 LSC 与台数
- NEW TOOL 新 GAS → 原厂提供 DRE 评估及使用上限
- 依 gas 需求确认除 H2 外其余 GAS DRE & flow 符合标准
- 依 rule 选择防回火 heating jacket / HOT N2

**厂牌提示**：IPI-DS11（干式）、CS-250、Edwards Atlas、KT-1000FA + CS-250 组合

### 6.5 ETCH（PPT 第 10 页）

- 是否有 PFC's gas → 是：只能选用非燃烧式 LSC；否：可依 TOOL GAS 评估其他非燃烧式 LSC 是否适合
- 是否安装于 CR 内 → 是：只能选用非燃烧式 LSC
- Chamber 含 III-V 族 gas 且超过危害标准 → 是：Pump outlet 需串接吸附式 LSC
- 否（一般情形）：使用一般 Etch 燃烧式
- 依现场空间及 gas flow 选择 LSC 与台数
- NEW TOOL 新 GAS → 原厂提供 DRE 评估及使用上限
- 依 gas 需求确认除 H2 外其余 GAS DRE & flow 符合标准
- 依 rule 选择防回火 heating jacket / HOT N2

**厂牌提示**：CSK-PLASMA 主力、DAS STYRAX、Edwards Atlas Etch、KT-1000HA/KPL（PFC）、一般 Etch 燃烧式

### NTCC 审核流程（PPT 第 5 页）

1. LSC selection 依区域分 5 类（EPI/MOCVD、CVD/PVD、DIFF、IMP、ETCH）
2. 依据 NTCC 决议 on-site 测试 LSC 是否符合预期标准
3. 否 → 将结果告知 EMSP 并讨论是否重新评估
4. 是 → 是否属于 NEW LSC NTCC CASE？
5. NEW CASE 是 → 将完整会议记录与测试结果告知 OPT；于 300mm LSC O.I 新增 LSC PM O.I 与 PM check list
6. 结案并记录

## 7. 制程-机台-厂牌对照表（PPT 页 11-16）

### 7.1 N45-N20 PVD / CVD（PPT 第 11 页）

| module | process | tool_type | LSC(N40/45) | LSC(N28) | P45(N20) | P6(N20) | second_source | in_CR | heating_jacket | fire_arrest | hot_N2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PVD | Hi-k metal gate | ASM | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | KT-1000FA | X | V | X |
| PVD | ALD-TiN | AMAT Endura/Encore II | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | Na | V | V | X |
| PVD | Cu Barrier/Seed | AMAT Endura/Hitachi | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | Na | X | V | X |
| PVD | SiCoNi | AMAT Endura | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | Na | V | V | X |
| PVD | NiSiX Sputter | AMAT Endura | CS-250 | CS-250 | CS-250 | CS-250 | IPI-DS11 | Na | V | V | X |
| PVD | Metal Sputter CVD | AMAT Endura | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | Na | X | V | X |
| PVD | TiN Hard Mask | TEL Trias | NA | NA | EDWARDS-Atlas | EDWARDS-Atlas | NA | CSK-PLASMA | V | V | X |
| CVD | SiC/DDSiN/UV_SEL/APF/PRO/SiON/OD poly/W-plug | AMAT Producer | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | Na | V | V | X |
| CVD | spacer OX/HDP/PSG | AMAT Producer/ASM | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | Na | X | V | X |
| CVD | ELK_UV/flow CVD | AMAT Producer | KT-1000FA+O3 destruct | KT-1000FA+O3 destruct | KT-1000FA+O3 destruct | KT-1000FA+O3 destruct | IPI-310B+CS-250 | Na | V | V | X |
| CVD | ELK_dep/harp/STI_gap | AMAT Producer | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | Na | V | X | X |
| CVD | SiC/SiOC | Novellus Excel | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | Na | V | V | X |
| CVD | TEOS/SiC/SiOC/SiGe | Novellus Vector | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | Na | V | X | X |
| CVD | SiN/ALD SiN | TEL Indy | NA | IPI-310A/B | IPI-310B | GDO 1886-ST | GDO 1886-ST | Na | V | X | V |

### 7.2 N45-N20 DIFF / IMP（PPT 第 12 页）

| module | process | tool_type | LSC(N40/45) | LSC(N28) | P45(N20) | P6(N20) | second_source | in_CR | heating_jacket | fire_arrest | hot_N2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DIFF | SiN/ALD SiN | TEL Indy | NA | IPI-310A/B | IPI-310B | GDO 1886-ST | GDO 1886-ST | Na | V | X | V |
| DIFF | Poly | TEL Formula | CDO-863 | IPI-310A/B | IPI-310B | IPI-310B | GDO 1886-ST | Na | X | V | X |
| DIFF | SiN/Nitride/TEOS | TEL Formula | CDO-863 | IPI-310A/B | IPI-310B | IPI-310B | GDO 1886-ST | Na | V | X | V |
| DIFF | SiN/HK Seal/Offset Spacer-OX | HIKE-ALDINNA | CDO-863 | IPI-310A/B | IPI-310B | IPI-310B | GDO 1886-ST | Na | V | X | V |
| DIFF | TiN Nitride | HIKE | NA | IPI-310B | IPI-310B | IPI-310B | GDO 1886-ST | Na | V | X | V |
| DIFF | Anneal/DPN/HK Treatment/Gate2 OX/ISSG | AMAT Centura | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | Na | X | V | X |
| IMP | High current | Varian | CS-250 | CS-250 | CS-250 | CS-250 | IPI-DS11 | Na | X | X | X |
| IMP | Middle current | Varian/Axcelis | CS-250 | CS-250 | CS-250 | CS-250 | IPI-DS11 | Na | X | X | X |
| IMP | N22 FinFET plasma doping | VSEA | NA | NA | KT-1000FA+CS-250 | NA | NA | Na | X | X | X |
| IMP | Hi Energy | Varian/ABiT | CS-250 | CS-250 | CS-250 | CS-250 | IPI-DS11 | Na | X | X | X |

### 7.3 N45-N20 ETCH / EPI / MOCVD / EUV（PPT 第 13 页）

| module | process | tool_type | LSC(N40/45) | LSC(N28) | P45(N20) | P6(N20) | second_source | in_CR | heating_jacket | fire_arrest | hot_N2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ETCH | Metal | LAM | EDWARDS-Atlas | EDWARDS-Atlas | EDWARDS-Atlas | EDWARDS-Atlas | CSK-HESTIA | CSK-PLASMA | V | V | X |
| ETCH | STI/Recess/Bevel/spacer | LAM | DAS-DUO | DAS-DUO | DAS-DUO | DAS-DUO | EDWARDS-Atlas | CSK-PLASMA | X | V | X |
| ETCH | PR ETCH | Mattson/Novellus/AMAT | DAS-DUO | DAS-DUO | DAS-DUO | DAS-DUO | CSK-PLASMA | CSK-PLASMA | X | V | X |
| ETCH | Contact/Trench/Via | TEL/Lam | DAS-DUO | DAS-DUO | DAS-DUO | DAS-DUO | EDWARDS-Atlas | CSK-PLASMA | X | V | X |
| ETCH | Oxide Wet Etch | TEL Certas | KT-1000FA | KT-1000FA | KT-1000FA | KT-1000FA | IPI-310B | CSK-PLASMA | V | V | X |
| ETCH | Poly/Trench (High Metal gate) | HITACHI | EDWARDS-Atlas | EDWARDS-Atlas | EDWARDS-Atlas | EDWARDS-Atlas | DAS-DUO | CSK-PLASMA | X | V | X |
| EPI | SiGe EPI | AMAT | KT-1000EP | DAS-AQUABATE | EDWARDS-Helios | EDWARDS-Helios | DAS-STRYAX | KT-1000EP | X | V | X |
| EPI | SiGe EPI | ASM | KT-1000EP | DAS-AQUABATE | EDWARDS-Helios | EDWARDS-Helios | DAS-STRYAX | KT-1000EP | X | V | X |
| MOCVD | III-V Semiconductor Epitaxy | Aixtron/大陽日酸 | CSK-HESTIA+CS-250 | CSK-HESTIA+CS-250 | CSK-HESTIA+CS-250 | CSK-HESTIA+CS-250 | NA | Na | V | V | X |
| EUV | EUV NXE3100 | ASM | NA | NA | CSK-COSMOS | NA | NA | Na | X | V | X |

### 7.4 RD (N20 以下) ETCH / EPI / CVD（PPT 第 14 页）

| area | tool_id | process | vendor | model | technology | LSC | fire_arrest | heating_jacket | hot_N2 |
|---|---|---|---|---|---|---|---|---|---|
| ETCH | GEGCT1 | FinFET Device | TEL | nFusion | N16 | DAS DUE | V | X | X |
| ETCH | GEPAL1 | n/p MOS poly removal | LAM | Kiyo3X | N16 | Edwards Atlas | V | X | X |
| ETCH | HEPAH3 | HK/Metal Gate Etch | Hitachi | M-8190XT | ATRD | Edwards Atlas | V | X | X |
| ETCH | HEPOH3 | FinFET PORM Etch | Hitachi | M-8190XT | N16 | CSK-Plasma | V | X | X |
| ETCH | HEPOL1 | FinFET poly etch | LAM | Kiyo3X | ATRD | Edwards Atlas | V | X | X |
| ETCH | HEPOL3 | Si Recess Etch (45nm) | LAM | Kiyo3X | N16 | DAS DUO | V | X | X |
| ETCH | HESDA1 | FinFET Hard Mask Removal | AMAT | PRODUCER | N16 | Edwards Atlas | V | X | X |
| ETCH | HESDL5 | FinFET STI/SSD/Spacer Etch | LAM | KIYO EX(3C) | N16 | DAS DUO | V | X | X |
| ETCH | HESWL3 | FEOL OD/Gate/Spacer/SSD etch | LAM | KIYO EX(3C) | ATRD | DAS DUO | V | X | X |
| ETCH | HEPOL4 | CPO/PO/PORM/NSSD/PSSD | LAM | KIYO EX(3C) | ATRD | CSK-Plasma | X | X | X |
| ETCH | GESDA3 | FEOL FinFET | AMAT | PRODUCER | N16 | DAS DUO | V | X | X |
| ETCH | HEPRN1 | PR Asher (w/o CF4) | Novellus | Gamma Express | N16 | CSK-Plasma | X | X | X |
| EPI | GCEPAA | NSD SiCP Epi | AMAT | Dual Acp | N16/N14 | CSK-Hestia | V | X | X |
| EPI | GCEPS4 | SiGe/Si epi | ASM | Epsilon 3200 | ATRD | DAS aquabate | V | X | X |
| EPI | HCEPK1 | Batch type EPI | HKE | EPI | N16 | Edwards-Atlas | V | X | X |
| EPI | JCEPA1 | SiGe/Si epi | AMAT | Dual Acp | N16/N14 | Edwards Helios | V | X | X |
| EPI | JCEPA5 | SiGe/Si epi | AMAT | Dual Acp | N16/N14 | Edwards Helios | V | X | X |
| CVD | GCSOA2 | N20 M0 low-temp oxide | AMAT | PRODUCER GT | N10 | KT-1000FA | V | X | X |
| CVD | GDPNAC | IL and treatment | AMAT | DPN | N16 | KT-1000FA | V | X | X |
| CVD | GEGCT1 | FinFET Device | TEL | nFusion | N16 | DAS DUE | V | X | X |
| CVD | HCAPN2 | Pre-treat, Etch/CMP stop layer | - | VECTOR EXCEL | N10 | KT-1000FA | V | V | X |
| CVD | HCBDA6 | BEOL ELK/UV | AMAT | PRODUCER GT | N16 | KT-1000FA | X | V | X |
| CVD | HCCOA1 | BEOL Co Cap & Block | AMAT | PRODUCER GT | N16/N10 | KT-1000FA+KT1000EP+IPI-310B+O3 destruct | V | X | X |
| CVD | HCFLA1 | STI Gap Fill | AMAT | Alectrona (2C) | N16 | KT-1000FA+O3 destruct | V | V | X |
| CVD | HCFLA2 | N14 ILD0 GF | AMAT | FCVD | N16 | KT-1000FA+O3 destruct | V | V | X |
| CVD | HCHPA3 | HDP PSG (16nm) | AMAT | PRODUCER GT | N16 | KT-1000FA | V | V | X |
| CVD | HCSCNB | BEOL ESL | Novellus | VECTOR EXCEL | N16 | KT-1000FA | X | V | X |

### 7.5 RD (N20 以下) IMP / DIFF（PPT 第 15 页）

| area | tool_id | process | vendor | model | technology | LSC | fire_arrest | heating_jacket | hot_N2 |
|---|---|---|---|---|---|---|---|---|---|
| IMP | GIHIV1 | Cluster/Cryo implanter | Varian | HCS+ | N16/N14 | IPI-DS11 | X | X | X |
| IMP | GIPDV1 | FinFET Device | Varian | Plad | N16 | KT-1000FA+CS-250 | X | X | X |
| IMP | HIHIVA | High Current Implant | Varian | VIISTA HCS | N16/N14 | CS-250 | X | X | X |
| IMP | HIHIVH | High Current Implant | Varian | VIISTA HCS | N16/N14 | CS-250 | X | X | X |
| IMP | HIMIS1 | Medium current Imp | SEN | M MC3GP | N16 | CS-250 | X | X | X |
| IMP | JIMIS1 | Medium current Imp | SEN | M MC3GP | N16/N14 | CS-250 | X | X | X |
| DIFF | GDANT1 | Side-wall seal for HK/MG | TEL | Indy plus | ATRD | IPI-310B | X | V | V |
| DIFF | GDANT3 | CESL Stress SiN | TEL | Indy plus | N16 | IPI-310B | X | V | V |
| DIFF | GDANT4 | ALD Spacer for OD/Poly DPT | TEL | Indy plus | N16 | IPI-310B | X | V | V |
| DIFF | GDDPT1 | Amorphous POLY gate | TEL | A-303i | ATRD | CDO-368 | V | X | X |
| DIFF | GDPNAC | IL and treatment | AMAT | DPN | N16 | KT-1000FA | V | X | X |
| DIFF | GDPOF5 | 1D1C a-Si | TEL | FORMULA | N16 | IPI-310B | V | X | X |
| DIFF | GDPOFA | DP Poly Core (OD loop) | TEL | FORMULA | N16 | IPI-310B | V | X | X |
| DIFF | GDSBT1 | SOD curing (STI fill) | TEL | Indy plus | ATRD | CDO-368 | V | X | X |
| DIFF | GDZRT1 | ALD ZrO2 deposition | TEL | Indy plus | SMDP | IPI-310B | V | V | V |
| DIFF | HDANT1 | MSW Spacer SiN | TEL | Indy plus | N16 | IPI-310B | X | V | V |
| DIFF | HDHTK1 | HTO | HKE | Quixace | ATRD | IPI-310B | X | X | X |
| DIFF | HDLOK2 | N14 MSW/DSW spacer oxide | HKE | ALDINNA | N16 | IPI-310B | V | X | X |
| DIFF | HDSPK1 | spacer seal, ALD SiRN | HKE | ALDINNA | ATRD | IPI-310B | V | X | X |
| DIFF | HDSRK3 | SICN | HKE | ALDINNA | ATRD | IPI-310B | V | V | V |
| DIFF | HDSRK4 | N14 KH Seal SiN (SiCN/SiOCN) | HKE | ALDINNA | N16 | IPI-310B | V | V | V |
| DIFF | HDSRK5 | N14 KH Seal SiCN | HKE | ALDINNA | N16 | IPI-310B | V | V | V |
| DIFF | JDPOF4 | N14/DP Poly Core (OD loop) | TEL | FORMULA | N16 | IPI-310B | V | X | X |
| DIFF | JDPOF6 | P D-POLY | TEL | FORMULA | N16 | IPI-310B | V | X | X |
| DIFF | JDSRK2 | SICON | HKE | ALDINNA | N16 | IPI-310B | V | V | V |
| DIFF | JDSRK3 | SIRN | HKE | ALDINNA | N16 | IPI-310B | V | V | V |
| DIFF | JDTNK2 | N14 MG process (TiN/TiON) | HKE | ALDINNA | N16 | IPI-310B | V | V | V |

### 7.6 RD (N20 以下) PVD / RD ROOM / BENCH（PPT 第 16 页）

| area | tool_id | process | vendor | model | technology | LSC | fire_arrest | heating_jacket | hot_N2 |
|---|---|---|---|---|---|---|---|---|---|
| PVD | HSHKA1 | HK Cluster | AMAT | HK Cluster | N16 | KT1000EP | V | X | X |
| PVD | HSCTA2 | Integrated contact glue layer+WC | AMAT | Endura2 (6C) | N16 | KT-1000FA | X | X | X |
| PVD | HSHKS1 | Cluster HK tool | ASM | Eagle XP | N16 | KT-1000FA | V | X | X |
| PVD | HSMGAB | RPG - Al fill (NMOS) | AMAT | Harp (Producer SE) | N16 | KT-1000FA | V | V | X |
| PVD | HSMGAD | Metal Gate Dep | AMAT | Endura II | N16 | KT-1000FA | V | V | X |
| PVD | HSMGS1 | ALD Ta(C)N | ASM | EmerALD | N16 | KT-1000FA | V | X | X |
| PVD | HSNIA1 | NiSi: PVD Ni Deposition | AMAT | Endura2 (6C) | N16 | KT-1000FA | V | V | X |
| PVD | HSSBA8 | BEOL B/S | AMAT | EnCoReII-Ru | N16 | KT-1000FA | V | X | X |
| PVD | HSHMT1 | Metal Hard mask | TEL | Trias e+ | N16 | Edwards Atlas | V | V | X |
| RD ROOM | GODC17 | Metal Gate Dep (RFDC-TiN) | AMAT | Endura II | N10 | KT1000EP | V | X | X |
| RD ROOM | GODC18 | low temp ALD dielectric II | Novellus | CFD | N10 | KT1000FA | X | X | X |
| RD ROOM | GODC06 | III-V Semiconductor Epitaxy | Aixtron | Crius (12") | FPMP | CSK-Hestia-s | V | X | X |
| RD ROOM | GODC02 | GaN on Si | Aixtron | G5 | SMDP | CSK-Hestia-T | V | X | X |
| RD ROOM | GODC16 | SiGe, Ge and III-V based gate | LAM | KiyoEX+Flex EL | N10 | CS-250+CSK-plasma | V | X | X |
| RD ROOM | GODC15 | N10 High-k deposition | ASM | Eagle XP | N10 | KT1000FA | V | X | X |
| RD ROOM | GODC19 | ms anneal | AMAT | Mozart | FPMP | CS-195DC | V | X | X |
| BENCH | GEHCS3 | N14 FinFET wet clean surface prep | DNS | SU3200 | N20/16 | DAS Salyx | X | X | X |

## 8. 与 50 种气体换瓶尾气处理分级的交叉对应

对应 `docs/gas-cabinet-tailgas-treatment.md` 的 A/B/C/N 四级：

| 尾气分级 | 推荐 LSC 厂牌/机型 | 说明 |
|---|---|---|
| A 吸附为主（14 种：PH3/AsH3/BF3/WF6/NH3/Cl2/HCl/H2S/SO2/BCl3/TiCl4/SiCl4 等） | CS-250、IPI-DS11、Edwards GRC（干式吸附）；KT-1000FA（电热）亦可 | PPT IMP 区 High/Middle/Hi Energy 全用 CS-250 + IPI-DS11 第二来源，与 A 级干式吸附原则一致 |
| B 需条件（6 种：SiH4/B2H6/GeH4/SiH2Cl2/SiHCl3/NO） | CS-250（干式）、KT-1000FA + O3 destruct、CSK-HESTIA + CS-250（III-V） | PPT 对 III-V 族 gas 且超标者要求 Pump outlet 串接吸附式 LSC；自燃气需防回火 heating jacket / HOT N2 |
| C 专家评估（21 种：H2/CO/NF3/CF4/C2F6/C3F8/CHF3/F2 等） | KT-1000HA（高温 NF3/C2F6/C3F8）、KPL/CSK-PLASMA（PFC）、CDO-863（F2）、KT-1000EP / Atlas Helios（大流量 H2） | PFC → 非燃烧式 LSC；H2 > 40 slm（EPI）或 > 10 slm（CVD/DIFF）→ 大流量 H2 机型；F2 用 CDO-863 免燃料水洗 |
| N 无需处理（9 种：N2/O2/Ar/He/Ne/Kr/Xe/Air/CO2） | 不配置 LSC | PPT 选型表未列惰性气体 LSC；维持通风 + O2/LEL 监测 |

## 9. Cost-down 与质量提升案例（PPT 页 17-20）

**质量提升目标**：减少厂区空间使用；增加 PM cycle time；降低 alarm 机率

**成本降低目标**：不同 LSC 应用于同制程下选择最低 COST；改变既有 LSC 应用方式达到 cost down；变更整体废气处理方式集中处理达到 cost down

| 案例 | 变更 | 效益 | 驱动 |
|---|---|---|---|
| N20 Dual ACP EPI：Edwards Helios → DAS STYRAX（第 18 页） | 原 4 set Edwards Helios → 2× DAS STYRAX + DAS DUO | 减少 3.6 m² 装机空间（P6 base 同 bay 可多装 2 set tool）；P6 9 set tool 10 年省 NT$62,423,035 | 装机空间缩小 + 总拥有成本降低 |
| CVD 佳霖 O3 destruct → CS-250 吸附式 LSC（第 19 页） | F12P4/5/6 CVD 既有佳霖 O3 destruct → CS-250 干式吸附 LSC | 12FP45 共 15 set，10 年省 NT$1,488,070 | 原安全机制不符 300mm 需求、运行成本过高；CS-250 维持 O3 处理安全并 cost down |
| SU-3200 Switch Box → 湿式 LSC（DAS SALIX 类）（第 20 页） | Switch Box（初设成本 NTD 9.72 亿）→ 开发 Local Scrubber 替代 | 每 tool 省 NT$6,720,000；节省 14.42 m²；AAS flow 省 5760 CMH | 降低初设与运行成本、改善空气污染 |

## 10. 选型落地建议

1. **先定工艺约束**：CR 内仅电热式；有 PFC 或 CR 内 ETCH 仅非燃烧式；III-V gas 超标必须 Pump outlet 串接吸附式。
2. **再定 H2 流量**：EPI > 40 slm 用大流量 H2 机型（KT-1000EP / Atlas Helios）；CVD/DIFF > 10 slm 用 KT-1000EP，否则 KT-1000FA / IPI-310B。
3. **毒性/剧毒气体**：优先干式吸附（CS-250、IPI-DS11）并配置穿透监测；与本项目 A 级吸附为主原则一致。
4. **PFC 减排**：KT-1000HA（>1100℃）或 CSK-PLASMA / KPL 电浆式，DRE 按 NF3>99%、CF4>90% 验收。
5. **安全附件**：依 rule 配置防回火 heating jacket 与 HOT N2；FM4910 箱体材质；出口 <1×STEL、可燃 <1/10 LEL。
6. **新气体准入**：NEW TOOL 新 GAS 必须请原厂提供 DRE 评估与使用上限，经 NTCC on-site 测试，必要时修订 LSC O.I 与 PM check list。
7. **厂牌核对**：GDO 1886-ST、佳霖 O3 destruct 厂牌未公开核实，签约前须确认 DRE、材质与 FM4910 证明。

## 11. 数据来源

- [S1] LSC selection rule.ppt（20 页，某厂 NX & RD LSC standard） — `D:/ericwang/T社全/0610/LSC selection rule.ppt`
- [S2] Kanken Techno KT-1000FA/HA、KPL 系列 — https://www.kanken-techno.co.jp/
- [S3] 臺禹科機 IPI Local Scrubber 产品系列 — http://www.ipi-tbc.com.tw/about.php
- [S4] CS CLEAN SOLUTIONS 干式化学吸附技术 — https://www.csclean.com/
- [S5] CSK Inc. / Atlas Copco 废气处理与 SEMICON 展商资料 — https://expo.semi.org/korea2026/Public/eBooth.aspx?IndexInList=79&ListByBooth=true&BoothID=663528
- [S6] DAS Environmental Expert 使用端废气处理系统 — https://www.das-ee.com/zh-hant/waste-gas-treatment/products-overview
- [S7] Edwards Atlas 减排系列（TCS/TPU/Kronis/Etch/Helios） — https://www.edwardsvacuum.com/zh-cn/semiconductor/our-products/abatement/atlas
- [S8] ECOSYS CDO863（FM4910、Semi S2/CE）；US Customs NY J84466 — http://www.shhuihong.net/cpxq?product_id=185
