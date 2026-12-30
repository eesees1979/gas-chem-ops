# EFDS Hook-up P&ID 自我配套方案（八步流程 × 全机数据源）

> 编制日期：2026-12-30
> 定位：以用户提供的 EFDS Hook-up P&ID 八步流程为主干，挂接 **gas-ops 仓库**、**WorkBuddy 知识库** 与 **本机 D:\ericwang 等资料夹** 的真实数据，形成可自检、可追溯、可持续更新的二次配配套体系。
> 边界：本方案只做「前置数据校验 + 工程规则校核 + BOM 对照」，不替代 EFDS 自动生成 P&ID / 配电箱图 / BOM；接口匹配、安全间距、材质兼容、现场标高、路径系数与等级库具体规格仍由工程师与厂商等级库校核。

---

## 0. 资产版图（三层）

| 层 | 位置 | 核心资产 |
|---|---|---|
| **A. 工程规则与气体主表** | `E:\智能体\gas-ops\gas-chem-ops\` | 101 种气体全集（5 份 JSON 合并）、TGO 分级与伴热判据、安全浓度、侦测矩阵、尾气收集组、PCM/VFC、LSC、`tools/export_piping_list.py`、`web/specialty-gas-selection.html` |
| **B. 知识沉淀与教学** | `E:\智能体\Workbuddy知识库\` | 化学品 sizing 模板（31 sheet + 通用公式）、氮气 Hook-up 校核、WET 排水路由、防爆电气/接地规范、特气系统设计指引、二次配市场与阀件对标 |
| **C. 本机真实工程数据** | `D:\ericwang\` 等 | 珠海 70K UM 表 115 份（19 sheet/份）、TI 成都 Cbump Utility Matrix、富芯 12 英寸 UM 多版本、晶和 V11 Utility Matrix、Zensemi FSIM、SMIC VMB Take-off 分配表、`98_Hook up` 规则库、Micron 体系 Global Facilities 标准库 100+ 份、各项目 P&ID 与材料表；**GDS/GMS 专批 20 项**（富芯/荣芯发包规格书、侦测器布点规划、五厂布点对比、侦测器清单与 BOQ、480 点 TCO、94_TUM 20 气体四级矩阵） |

> **保密边界**：`97_Global Standards` 与用户项目原档含 Micron Confidential / 业主受控文件，本方案仅在 `tools/efds_hookup/rules.json` 登记路径索引，不复制正文、不外发。

---

## 1. 基础数据准备（对应 EFDS「先准备基础数据」）

### 1.1 UM 表——真实字段来自本机 115 份 UM 表

真实珠海 70K Tool UM Table 每份含 19 个 sheet：

```
Tool List | 1.Foundation | 2.Electrical | 3.Bulk Gas | 4.1Special Gas |
4.2Detector | 4.3 Special Gas Regulator Box | 5.Natural Gas | 6.Vacuum |
7.Water(CW_ROR_LSR) | 9.PCW | 10.UPW | 11.Chemical | 12.Exhaust |
14.Drain | 17.AMC Filter | (13/15/16 不用贴)
```

公共列：`ToolID | Type | Contact | 序号 | 部件名称 | Unit Code | 楼层[1F/2F/3F]`，其后按系统展开：
- **4.1Special Gas**：`Type 特气名称 | Pressure Max(psi)/Min(psi) | Flow Rate(LPM) Max/Idle | 是否有加热需求[是/否] | 加热温度（℃） | 气压供应方式 正压/负压 | 内管 Connection(Material/Fitting Type/Fitting Size) | VMB需求点位 | remark`
- **3.Bulk Gas**：`Type 大宗气体名称 | Pressure Max/Min(kgf/cm2) | Flow Rate(LPM) | Connection | 是否需Regulator`
- **2.Electrical**：`Phase 相数 | Voltage(V) | Wires 线数 | Freq(Hz) | 是否UPS | Power(KVA) Max/Avg/Idle | 主Breaker(A) | Ground Resistance(Ω) | 谐波符合GB14549`
- **9.PCW / 10.UPW**：`流体种类(PCWS/PCWR 或 UPWS/UPWR) | Inlet Pressure | Flow Rate | 需接循环回水管 | Consumption | Connection`
- **11.Chemical**：`Chemical Type | Usage Flow[Conti/Pulse] | Double Tube[是/否] | 内管 Connection | 外管 Connection`
- **12.Exhaust**：`Exhaust Type | Static Pressure(Pa) | Exhaust Flow(CMH) | 排气方向[上排/侧排/下排] | Outlet Temp | 自带风机 | Connection`
- **14.Drain**：`Drain Type | Flow Rate | Temp | 化学成分 | Drain Flow[Conti/Pulse] | 是否含O3 | 是否易凝固沉淀 | 是否压力排水`
- **4.2Detector / 4.3 Regulator Box / 17.AMC Filter**：侦测器需求、调压箱与開Tee、AMC Filter 数量与更换周期

映射到工具标准字段：`tools/efds_hookup/column_map.json`（`standard_fields` + `vendor_aliases.zhuhai_70k_sheet_map`）。

### 1.2 设备分组

UM 表真实列「序号」即 EFDS 要求的分组键：主机台与附属机台共用同一序号，确保同一机台的系统汇总到一张图。标准模板中对应 `seq`，校验规则 **V06** 检查分组一致性（多 Sheet 厂商表的「序号」为单表内部部件序号，不做跨表判重）。

### 1.3 系统类型标准化

`column_map.json :: system_normalization` 已把五大标准名与真实 UM 表别名打通：

| 标准名 | 真实别名 / 来源 |
|---|---|
| Power | Electrical / 2.Electrical / 电力 / 配电柜 UM 表 |
| PCW | 9.PCW / PCWS / PCWR / Process Cooling Water |
| UPW | 10.UPW / UPWS / UPWR / 纯水及排水 UM 表 |
| Exhaust | 12.Exhaust / SEX / 排气 |
| Specialty Gas | 4.1Special Gas / 3.Bulk Gas / CDA / GN2 / PN2 / Natural Gas / Vacuum |
| Chemical / Drain / Foundation / Detector / AMC Filter | 11.Chemical / 14.Drain / 1.Foundation / 4.2Detector / 17.AMC Filter（真实 sheet 扩展） |

规则 **V03** 自动归一并提示，避免同名不同写法导致匹配错误。

### 1.4 等级库

| 来源 | 内容 | 状态 |
|---|---|---|
| `D:\ericwang\01_项目\01_Project-H\97_Global Standards\07_Chemical化学品\Global Facilities - Chemical - Approved & Compatible Material Specifications...pdf` | 化学品与浆料系统已批准兼容材料规格（12 页）——事实上的材料等级库 | 已登记索引，Micron Confidential |
| 同目录 `08_Gas气体` | UHP Stainless Steel Guidelines / Specialty Gas Distribution System / Bulk Gas Supply / Liquid Dispense Systems | 已登记索引 |
| 同目录 `04_Mechanical` / `09_UPW_WWT` / `05_Electrical` / `06_I&C` | PCW / UPW / Process Exhaust / Process Vacuum / Naming Convention / Base Build vs Tool Install Scope | 已登记索引 |
| `D:\ericwang\98_Hook up\050.Hook-up Rule\P3 hookup rule\P3 HOOKUP FINAL` | F12P3 Gas / PCW / Plastic & UPW / Chemical / Exhaust / Vacuum / Move in / CAD P3 规则 | 已登记索引（旧 .ppt 二进制） |
| `D:\ericwang\OneDrive\...\Handbook\5. Hookup` | FCH-H-03 PCW PV CW Hook up.doc / FCH-H-04 UPW hook up.doc | 已登记索引 |
| `D:\ericwang\01_项目\99_项目汇报资料\深圳鹏新旭\...\G012~G014 材料表` | 气体动力 / 供电 / 暖通材料表 | BOM 对照样本 |
| `D:\ericwang\01_项目\01_Project-H\94_TUM\TUM VMB Quantity\20250711\...SCES Proposed Chemical & Slurry VMB - 20250711.xlsx` | **真实 VMB 等级库与分配算法**：4 类 VMB/MHB/MHEB 材质配置（FM4910 PP / SS + PFA / ECTFE / FluoroLine® Plus ESD，LPOC 1/2"~1.5"）+ POU→RFQ VMB 算法 | 已登记索引，Micron Confidential，有真实样本可对照 |
| `D:\ericwang\02_氣化系統\...\侦测器设计参考\GMS系统设计规范书(1).docx` | **GDS 侦测器设定等级表**：30 种气体代码/量程/TLV/ALM1/ALM2/型号（PS-6AH / PS-2CD / PS-2CK3 / MST）+ 四类连锁 | 已登记索引，业主受控 |
| `D:\ericwang\...\10-GDS-GMS系统品牌表.pdf` + `GMS BOQ-2020.02.21-报价...xlsx` | **GDS/GMS 推荐品牌与单价**：电化学 Riken/Cosmos/Honeywell/谱育，纸带 Honeywell/DOD；电化学单价 6500 RMB（NF3 13000 / N2O 15600 / O2 6760） | 已登记索引，业主受控 |
| `D:\ericwang\...\杭州富芯侦测器清单 20200825 v1.xlsx` + `DOD vs New Cosmos电化学 480点...xlsx` | **33 种气体侦测器清单（P1 968 / P2 840 / 总 1808）+ 480 点十年 TCO 模型** | 已登记索引，业主受控 |

**仍待厂商正式等级库补齐**：管道等级（材质/壁厚/压力等级/连接方式）、阀门与管件规格库、伴热保温材料统计规则、路径系数与预留长度、阀盘标准配置（**94_TUM 已给出 8-stick VMB 与 RFQ 算法样本，正式项目仍须厂商签核**）、电缆型号与桥架填充率、GDS 逐气可侦测清单与报警联动矩阵（**本机已有 30/33 种设定与品牌 BOQ 样本，正式项目须厂商签核**）。

### 1.5 气体泄漏侦测器（GDS/GMS）常规做法 —— 本机实证勾兑

> 规则库落点：`tools/efds_hookup/rules.json :: gas_detection_rules`（**D01~D08**）与 `local_data_sources.gas_detection_gds`（20 项路径索引）。全部为业主受控资料，仅登记路径与结构化指标，不复制正文、不外发。
> 方法：以 **GB/T 50493-2019**（知识库 `gas_detector_cheatsheet` / `gas_detector_diagram` 速查图）+ **晶圆厂 GMS&GDS 发包规格书**（富芯 11514 / 荣芯 PDD / 承揽规范）+ **五厂布点对比**（增芯 FAB1 GDS 方案）+ **美光 94_TUM 20 气体四级矩阵** 四方勾兑，覆盖仓库 **101 种气体全集**。

**(1) 体系分工与发包边界**
- **GMS**（Gas Monitoring System）：SCADA 图控站 / RIO PLC / 报警管理 / GC·VMB·Purifier·Analyzer 状态汇整；状态变更到屏幕报警显示 **<2 秒**（富芯 11514）。
- **GDS**（Gas Detection System）：现场探头 / 采样管路 / 声光警示 / 遮断与事故排风联动；**宜独立设置、按特别重要负荷供电**（GB/T 50493-2019）。
- 常见 **GMS&GDS 合并发包**（富芯 `HFX-GC04-SYS-011`），但房间级事故排风联动按 **GMS / 消防 / 大宗气站包商 / 手动启动** 划分责任包（富芯《全厂气体侦测区域统计》《事故排风需求统计表》）。
- **实证边界**：珠海 70K UM 表 `4.2Detector` sheet 为 14 行 `NA` 占位 → 说明该厂 GDS 独立于主 UM 表发包，必须以独立侦测器清单/点表勾兑，不可从 UM 表假设「无侦测器需求」。

**(2) 标准布点矩阵（设备排风点 + 环境点 + 房间 O2）**

| 位置 | 半导体常规布点（本机《半导体厂/面板厂：侦测器布点说明》） |
|---|---|
| BSGS | 本身排风点 1 + 设备附近环境点 1 + Pigtail Box 排风点 1 + Y 瓶接口 1 |
| GC | 本身排风点 1 + 设备附近环境点 1 |
| VDB / VMB | 本身排风点 1（面板厂口径另加附近环境点 1） |
| Local Scrubber | 本身排风点 1 + 附近环境点 1；**处理多种气体时每种气体均须各设** |
| Tool | 每个 Gas Box 排风点 1 + 高架地板下机台对应气体环境点（面板厂另要求每组 pump / scrubber 各 1 组环境点） |
| O2 | FMCS/ERC/控制室/消控室、特气房/气体间、纯化间/CQC 间、钢瓶存储间、使用特气或大宗气的密闭房间各 1；洁净区适量；距地坪 1.5~2.0m 呼吸带 |

**五厂横向对比**（增芯 `增芯项目FAB1--GDS方案_20211215.pptx`，6 维）：中芯 S / 长存 Y / 晶合 N 布「机台环境」，富芯 F / 美光 M 不布；美光 M 独有「回风夹道」；中芯 S 特气间加 O2/H2 侦测；五厂均布 GC/VMB、机台 Gas Box、pump & scrubber。

**(3) 报警分级与联动链**
- **半导体常见两级**：黄灯 Warning = **1/2 TLV**、红灯 Alarm = **1 TLV**；可燃 H2/天然气 黄 **0.6%-vol / 15%LEL** → 红 **1.2%-vol / 30%LEL**；**O2 红/黄灯仅输出警示灯，不联动遮断**（承揽规范 + GMS 规范书 30 气设定表）。
- **GB/T 50493-2019**：可燃一级 ≤25%LEL、二级 ≤50%LEL；有毒一级 ≤100%OEL、二级 ≤200%OEL；O2 欠氧 ≤19.5%VOL / 富氧 ≥23.5%VOL；同级同时触发**有毒优先于可燃**；声光警报器安装高度 ≥2.2m。
- **美光 LH 四级**：LDL / Investigation / Horn-Strobe / AutoShutdown（94_TUM Global EHS 20 气体矩阵）。
- **联动链**：红灯 → 探头红灯闪烁 + Local Alarm + PA 广播 + 遮断（G/C Shutdown、VMB 全 Stick 关闭、对应 VMB Stick 关闭）+ 事故排风机启动 + 回授 SCADA；**地震两轴两点以上报警 → 全场 G/C Shutdown**。
- **性能与容量**：报警 ≤**1 分钟**（反应+采样）；SCADA 显示 <**2 秒**；DI/DO 点数预留主工程 **20%** 供二次配扩充；每 24 小时自检 Sensor 状态。

**(4) 侦测原理选型与禁配判据（D02）**
- **电化学 EC**：NH3 / HCl / HF / HBr / Cl2 / WF6 / SiH2Cl2 / BCl3 / CO / CH4 / SO2 / CLF3 等
- **纸带 Chemcassette**：SiH4 / PH3 / B2H6 / AsH3 / GeH4 / BF3 / GeF4 / F2 / COS（Hydride Tape / Mineral Acid Tape；Honeywell Vertex 8 点/分析仪、最多 72 点系统）
- **FTIR / NDIR**：CH2F2 / CH3F / C4F6 / C5F8 / NF3 / N2O / C4F8
- **催化燃烧 / PID**：H2 / CH4 / 可燃蒸汽（%LEL）；**O2 用伽伐尼氧电池**，惰性气体（N2/Ar/He）不做直接探测，以缺氧保护替代
- **关键禁配**：**CH₂F₂ 毒化催化 bead LEL 探头 → 须 FTIR**；**CH₃F 热解 EC 有交叉干扰**；**C₄F₈ / C₅F₈ Honeywell Vertex 无法侦测**（本机存有厂商证明）；C₄F₆ 供应商 OEL 0.5 ppm。

**(5) 安装高度（GB/T 50493-2019，分子量/29 四档）**
≤0.8 轻于空气 → 释放源上方 2.0m 内（封闭/半开厂房最高点加设）；0.8~1.0 略轻 → 上方 0.5~1.0m；1.0~1.2 略重 → 下方 0.5~1.0m；≥1.2 重于空气 → 距地坪 0.3~0.6m；O2 不按密度分类，1.5~2.0m 呼吸带。

**(6) BOM 与十年 TCO 基准**
- 富芯侦测器清单 33 种气体：**P1 968 / P2 840 / 合计 1808 点**；其中主系统 610/537、二次配 358/303；答疑明确「**1 个 VMB 供应出去 6 条 Hookup 管路计算二次配侦测量**」——可直接与 Take-off 点联动重算。
- 荣芯 GMS BOQ 单价基准：普通电化学 **6500 RMB/点**，NF3 **13000**、N2O **15600**、O2 **6760**（O2 80 点、H2 47 点）。
- 480 点十年 TCO：电化学初始 **240 万** vs 纸带 **600 万**（2.5 倍），但**第 3 年起电化学耗材反超**，十年耗材电化学 693.6 万 vs 纸带 535.36 万，**电化学累计多 158.24 万**。

---

## 2. 八步操作 × 配套挂接

### 步骤 1：新建项目并导入 UM 表

- **EFDS 内**：选择项目模板 → 导入整理好的 UM 表 → 生成结构化需求数据库
- **本机可直接导入的真实样本**：
  - 珠海 70K UM 表 115 份（`D:\ericwang\01_项目\99_项目汇报资料\横琴方瑞\横琴方瑞基础材料清单\UM表20220530`）
  - TI 成都 Cbump Utility Matrix（`Cbump Utility Matrix_0703.xlsx`，含 Phase-1/2 与 Tool list）
  - 富芯 12 英寸 UM 多版本（`UM表20200722-v0.0` → `20201209-v3.9-sent`，版本链可作变更联动教学）
  - 晶和 V11 Utility matrix 15 份（按制程分区）
  - Zensemi 机台 FSIM 汇总 / 荣芯宁波 FSIM 特气问题汇总
- **前置体检**：`python tools/efds_hookup/efds_check.py <UM表>`，自动识别 CSV / 珠海 70K 多 Sheet / 一般扁平 XLSX
- **GDS 勾兑（D01）**：UM 表 `4.2Detector` sheet 若仅占位（珠海 70K 为 14 行 `NA`），须并行导入独立 GDS 侦测器清单/点表（富芯清单、增芯特气点表、荣芯 GMS BOQ），避免漏算侦测器需求

### 步骤 2：检查并修正需求数据

- **工具规则 V01~V09**：空值、重复、系统名归一、尺寸口径、单位成对、设备分组一致性、伴热保温与加热控制箱、气体库命中、预留阀
- **本机真实反例库**：`Utility-Matrix检讨问题记录.xlsx`、`荣芯宁波一厂机台FSIM汇总 - 特气-问题汇总.xlsx`
- **94_TUM「17 条 UM↔Layout 对账问答」**（`20250613 tum and layout (added with response).pptx`，20 页，含 Micron response）：逐条记录业主对账意见与结论——
  - **Tool ID 缺失/错写**：TUM 与 Layout 均缺 Tool ID（补 `LHD3T-3`）、「OLUS」需查 Automation TUM、Layout 中 `LHWWG-03` 实为 `LHWWG-3`、`LHOOM-61/LHD3T-3` 待补；对应规则 **V01/V02**
  - **同 ID 不同位置 / Layout 查无此 ID**：同两把工具不同 ID 却同一位置、`LHDDE-72` 实际在 L3；对应规则 **V02/V06**
  - **计算口径不一致**：同电压但不同计算公式（业主更新 Phase 1B1/2B1/2B2 TUM 公式）、**Total Flow Rate 算错**（业主更新流量）；对应规则 **V04/V05**
  - **工具数量不一致**：Layout 数量比 TUM 更准确，以 Layout 为准同步修订 Tool List / TUM / Layout；对应规则 **V02/V06**，与 EFDS 步骤 8 变更联动一致
  - 17 条中 8 条已答复、9 条待业主回复，可作为「UM 导入前对帐清单」直接复用（Micron Confidential，仅路径索引，不复制正文）
- **仓库校核工具**：`tools/pressure_check.py`（供应压力）、`web/specialty-gas-selection.html`（气体选型速查）
- **知识库勾兑**：`化学品供料sizing通用公式模板.xlsx`（管径/流速/峰值流量）、`2026-12-28_氮气需求与设计量...md`（Hook-up 校核公式与模组×用途双轴矩阵）
- **GDS 勾兑（D01~D05）**：按 101 气体全集核对侦测原理（禁配见 D02）、报警分级（1/2 TLV / 1 TLV 与 GB/T 50493-2019）、布点覆盖（设备排风点+环境点+O2）与联动责任包；工具新增 `gds_summary.csv` 逐气输出

### 步骤 3：生成并分配 Take-off 点

- **EFDS 内**：按流量/压力/接口尺寸与预设规则自动生成分支点；已有 Take-off 数据可直接导入并自动匹配
- **工具输出**：`takeoff_suggestions.csv`——按 `楼栋 + 楼层 + 系统 + 介质 + 尺寸 + 压力` 分组，流量求和、列需求明细
- **本机真实分配样本**：`副本VMB take off point dispense plan (3)-Chemical.xlsx`（278 行，Chemical type / VMB No. / Stick / Tool ID / EQ Area / Turn on / Remark）、`Take off.xlsx`（野村）、`N2-UPW-2-1005-F11Take off 详图-全区.pdf`
- **SYC 工程规则**（`空管所业务-特气、化学、二次配.pptx`）：**实时核算 take off 点、支管负载，负载不足及时报警**；HOOK UP 最短化；TTTM 同类机台管线一致化；Sub-main 鱼骨图分布规划
- **仓库勾兑**：`data/cylinders.json` 钢瓶充装量、`data/pcm_supply_mode_matrix.json`（日均换瓶≥3 支或尖峰>10 SLM → PCM/VFC）
- **GDS 勾兑（D03/D08）**：侦测器点数随 Take-off 组重算；富芯答疑口径「**1 个 VMB 供应出去 6 条 Hookup 管路计算二次配侦测量**」，可与 `takeoff_suggestions.csv` 的 VMB 组数直接联动估算二次配侦测点（富芯 P1 主系统 610 / 二次配 358、P2 537 / 303）

### 步骤 4：配置连接关系与伴热

- **EFDS 内**：确认主管接口、设备接口、管线走向、伴热方式与加热控制箱编号；隔热保温列填「E」时须补充加热控制箱编号
- **工具规则 H01~H04**：V07 强制校验 `E/是 → heat_box 必填`；并按仓库 `toxic_gas_classification.json :: heat_trace_rule` 反查：
  > 常压沸点 ≥ +10℃ 判「需伴热」；0~+10℃ 判「边缘」（从严）；< 0℃ 判「不需」
- **规则库**：`D:\ericwang\98_Hook up\050.Hook-up Rule\P3 hookup rule\P3 HOOKUP FINAL\`（Gas / PCW / Chemical / Exhaust / Vacuum / Plastic & UPW）、`FCH-H-03/04 Hook up.doc`
- **知识库勾兑**：WET 排水路由 `WD1/WD2N/WD6D/WD71/WD1S`、防爆区接地与版本红线、特气系统设计指引中的 12 项受控条件
- **GDS 勾兑（D05/D06）**：GC/VMB/Scrubber 红灯遮断须回授 SCADA 并联动事故排风机；防爆区设备符合 GB 3836；泵吸式采样 1/4" 不锈钢卡套、500 ml/min；DI/DO 预留主工程 20%

### 步骤 5：选择阀盘与管线规格

- **EFDS 内**：调用项目等级库，统一管道/管件/阀门规格；按管径计算流量负荷、自动计算分支管径、预留阀自动/手动控制
- **工具输出**：`bom_summary.csv` 汇总材质/接口形式/阀盘/加热控制箱，供与 EFDS 等级库选型对照
- **真实阀盘资料**：`VMB Dispense Form`（VMB No. / Stick / Spare）、`YW1-23038...VMB TBOX EBOX 20240228.dwg`、`气体系统_供应单元介绍_VMB.pptx`
- **仓库勾兑**：101 气体全集 + TGO 分级 + 安全浓度 + 侦测矩阵 + 尾气收集组 + `lsc_selection_matrix.json`、`tools/gas_safety.py`、`tools/export_piping_list.py`
- **知识库勾兑**：FITOK/YUTAKA 阀件接口对标、化学品 sizing 通用公式、Global Standards `Approved & Compatible Material Specifications`
- **GDS 勾兑（D04/D06）**：VMB 本身排风点必设对应气体侦测器；GC/VMB 红灯遮断与 Local Alarm 纳入阀盘 I/O 清单；DI/DO 预留 20%

#### 5.1 VMB 等级库与分配算法（94_TUM 真实样本可对照）

> 来源：`D:\ericwang\01_项目\01_Project-H\94_TUM\TUM VMB Quantity\20250711\...SCES Proposed Chemical & Slurry VMB - 20250711.xlsx`（10 sheet）与 `Phase 1&2B1_Set 1&2&3 TUM For Chemical & Slurry 20250613 - SCES Proposed Chemical & Slurry VMB.xlsx` 的 `Proposal` sheet。**Micron Confidential，只摘录结构化算法与指标，不复制受控正文、不外发。**

**分配算法链（可直接对照 EFDS 阀盘配置与 Take-off 分配）**：

```
TUM 明细（WS Code / Main or Support / Level / POU / AF Avg Flowrate / Total Flow Rate）
  → 按化学品汇总 POU 与总流量
  → Max. VMB Qty = 理论上限（8 sticks / VMB）
  → POU Utilised / % POU Utilised（按区域与 8-stick 容量核算）
  → RFQ VMB Qty（采购数，按 Area / Sub-Area / Row 分配 stick 矩阵）
  → Total Points = Σ(sticks) × 8
```

真实数值样本（Phase 1 / 0613→0704 版）：

| 化学品 | Max. VMB Qty | POU Available | POU Utilised | % POU Utilised | RFQ VMB Qty |
|---|---:|---:|---:|---:|---:|
| H2O2-30% | 11 | 88 | 44 | 50% | 5 |
| H2SO4-96% | 3 | 24 | 18 | 75% | 2 |
| MO2-5%/0.2% | 6 | 48 | 28 | 58.3% | 1 |
| EDTA | 2 | 16 | 9 | 56.3% | 1 |

`Proposal` sheet 汇总 30 种化学品：**Max. VMB 116 → RFQ VMB 54**；IPA 从 0512 的 36 POU 增至 0613 的 **53 POU（+17）**，VMB 5→7；分区矩阵按 Litho / WET / CMP Area × Sub-Area × Row 排布 8-stick VMB。

**真实 VMB / MHB / MHEB 材质等级配置（`Distribution Box type_Chemical`）**：

| 类型 | 适用化学品 | 箱体 / 内衬 | 阀体与隔膜 | LPOC |
|---|---|---|---|---|
| 8-stick VMB Type-1 | H2O2 30%、MCPQ-71D、NH4OH 29%、HF 49%、TMAH 0.063%、MO2 0.2%、Oxide B、Mixed Acid、HSP700-9、EDTA、CU-8508、DEV4262、Diluted AC010、HNO3 70%、TS202、HF100:1、TMAH 25%、MCPQ-45L（酸/碱/氧化剂） | FM4910 PP / PFA | Inner PFA，Body ECTFE，Diaphragm PTFE/EPDM | — |
| 8-stick VMB Type-2 | H2SO4 96%、H3PO4 85%（酸） | FM4910 PP / PFA | Inner PFA，Body ECTFE，Diaphragm PTFE/EPDM | 3/4" |
| 8-stick VMB Type-3 | Formic Acid（腐蚀性溶剂） | SS / PFA | FluoroLine® Plus ESD，Body ECTFE，Diaphragm PTFE/EPDM | 1/2" |
| 8-stick VMB Type-4 | IPA、PGMEA、Mesitylene、1,3-Dioxolane、RER900、Thinner A/W、OR431（溶剂） | SS / SS | Inner SS，Body ECTFE，Diaphragm PTFE/EPDM | — |
| MHB / MHEB Type-1~3 | 酸 / 溶剂分型 | FM4910 PP 或 SS / PFA | ECTFE / PTFE/EPDM（Type-3 内衬 SS） | 1"~1.5"（含 Supply/Return LPOC） |

**气体侧配套判据**：同目录 `Global EHS Toxic and Flammable Gas Monitoring Matrix_LH.pdf` 给出 20 种气体的 LDL / Investigation / Horn-Strobe / AutoShutdown 四级阈值与探测器选型——CH₂F₂ 会毒化催化 bead LEL 探头须用 FTIR、CH₃F 热解 EC 有交叉干扰、C₄F₆ 供应商 OEL 0.5 ppm、HCl Mineral Acid Tape（0.5/1/2/10 ppm）、SiH₄ 与 TMS/3MS Hydride Tape（0.3/2.5/5/25 ppm）；与仓库 101 气体侦测矩阵、知识库美光 Global EHS 双语版三方勾兑。

**状态变更**：原「阀盘标准配置与化学品材质等级库待厂商补齐」→ **已有 94_TUM 真实样本可对照**；正式项目导入 EFDS 时仍须以厂商正式等级库与业主签核为准，路径系数、预留长度、电缆型号与桥架填充率仍需补齐。

### 步骤 6：生成并校核 P&ID 图纸

- **EFDS 内**：按机台+系统生成工艺流程图、管道仪表图、供配电系统图、配电箱系统图；检查设备位号、接口编号、管线号、流向、阀门符号、系统边界
- **本机 P&ID 样本**：`2. 系统P&ID图.zip`（YMTC_FAB2a_UNIT P&ID）、住友 `007 Chem/Slurry Equipment PID`、`18P1_P&ID圖.pdf`、`211004_TSMC16P1B_UPW_P&ID（all）.pdf`、`F23A-1-MSH-LAY...VMB Layout`
- **命名与符号标准**：Global Standards `06_I&C仪表控制\Global Facilities - I&C - Naming Convention.pdf`、`05_Electrical\Electrical Specification.pdf`
- **安全复核**：`特气系统设计_标准_受控条件_检测仪器.md`（SEMI/GB 标准、12 项受控条件、16 类检测仪器、P0/P1/P2 清单）
- **GDS 勾兑（D05/D07）**：P&ID 标注 GDS 独立回路、声光警报与事故排风/遮断联动；探测器安装高度按 GB/T 50493-2019 分子量/29 四档，O2 距地坪 1.5~2.0m

### 步骤 7：导出图纸与物料清单

- **EFDS 内**：一键导出全部机台/系统/配电箱图纸 + BOM；动力管线长度按路径系数、预留长度计算；电缆长度按回路路径计算
- **对照样本**：`G012/G013/G014 材料表（一~三）`、`EP28/EP29 设备材料表`、`H004/H005 主要材料表`、`材料表-1.xlsx`
- **仓库工具**：`tools/export_piping_list.py` → `exports/特气配管包容清单.xlsx`
- **SYC 标准化成果**：二次配图纸构成标准化——管道材料表 + 典型接管平面图；BIM 正向设计减少碰撞
- **GDS 勾兑（D08）**：BOM 增列 `gds_summary.csv`（逐气侦测原理/布点基准/报警口径）+ 侦测器清单（富芯 1808 点 / 33 种气体）+ GMS BOQ 单价基准（6500 / 13000 / 15600 / 6760 RMB）+ 电化学 vs 纸带 480 点十年 TCO 模型

### 步骤 8：处理变更并重新联动

- **EFDS 内**：修改 UM 表或 Take-off 数据后重新导入，同步调整 P&ID、配电箱图与 BOM
- **本机变更链样本**：富芯 12 英寸 UM 表 v0.0 → v3.9 全版本序列（`20200722` → `20200904 v1.1` → `20200918 v3.0` → `20201204 v3.8` → `20201209 v3.9`）
- **配套做法**：每次版本更新重跑 `efds_check.py --out reports/<版本>`，对 `takeoff_suggestions.csv`、`bom_summary.csv` 与 `gds_summary.csv` 做版本 diff，再导入 EFDS 触发联动；同步复核侦测器点数、DI/DO 20% 预留与报警联动矩阵

---

## 3. 注意事项（EFDS 原文 × 本地落地）

| EFDS 注意事项 | 本地落地 |
|---|---|
| 正式项目启用前先让厂商提供安装包、许可配置、UM 表模板和等级库 | `column_map.json` 已预置 5 套真实列名映射；新厂商到位只加映射，不改主脚本；等级库路径在 `rules.json :: local_data_sources` 逐项登记；**94_TUM 已提供 8-stick VMB 分配算法与 4 类材质等级库真实样本**，正式项目仍须厂商签核 |
| 系统负责数据联动和批量出图，接口匹配、安全间距、材质兼容、现场标高仍由工程师校核 | 工具仅出建议与风险提示，所有 ERROR/WARN 需工程师签核 |
| 特气、高温水、高压水、强腐蚀化学品管线需按项目规范单独复核材质、吹扫、检漏和安全联锁 | 调仓库 TGO 分级、安全浓度、侦测矩阵、尾气收集组 + Global Standards `UHP Stainless Steel Guidelines` / `Approved & Compatible Material Specifications` / `TGMS` + `rules.json :: gas_detection_rules`（D01~D08：侦测原理禁配、报警分级、联动链、安装高度与责任包） |

---

## 4. 工具使用速查

```bash
cd E:\智能体\gas-ops\gas-chem-ops\tools\efds_hookup
python efds_check.py <UM表.csv/.xlsx> [--out 输出目录] [--vendor auto|standard|zhuhai_70k|smic_vmb]
```

输出 5 份：`validation_report.md`、`validation_findings.csv`、`takeoff_suggestions.csv`、`bom_summary.csv`、`gds_summary.csv`（气体泄漏侦测器勾兑表）。

已实测通过（`auto` 模式，含 D01~D08 勾兑）：

| 样本 | 行数 | INFO | WARN | ERROR | Take-off 组 |
|---|---:|---:|---:|---:|---:|
| `um_template.csv` | 12 | 12 | 7 | 0 | 11 |
| 珠海 70K CMP 14 台 AMAT LKP | 1076 | 140 | 329 | 90 | 41 |
| SMIC VMB Dispense Form | 276 | 3 | 1 | 20 | 25 |

三份均命中仓库 101 种气体全集；珠海 70K `4.2Detector` 为 14 行 `NA` 占位，如实不虚报侦测需求。

---

## 5. 与知识库/仓库的双向索引

- **条件式归档总览与知识库入口**：`E:\智能体\Workbuddy知识库\02_原始资料\Hook up project\Hook_up_Project_总档案.md`（A 可公开自产 / B 受控派生输出 / C 受控原档仅路径索引 + EFDS 流程原文 + 本方案全文；2026-12-30 同类档案揉合版，共 11 文件）
- **数据源与调研索引**：`E:\智能体\Workbuddy知识库\02_原始资料\Hook up project\Hook_up_Project_数据源与调研索引.md`（全机 **52 项**路径索引 + 94_TUM 五大亮点 + GDS 详读调研三篇合一）
- **设计指引与受控条件**：`E:\智能体\Workbuddy知识库\02_原始资料\Hook up project\Hook_up_Project_特气系统设计指引与受控条件.md`
- **本机校验报告汇编（受控不外发）**：`E:\智能体\Workbuddy知识库\02_原始资料\Hook up project\Hook_up_Project_本机校验报告_受控不外发\Hook_up_Project_校验报告汇编.md`（3 组 × 5 文件 = 15 → 1，完整内嵌 CSV）
- **仓库规则与数据源索引**：`tools/efds_hookup/rules.json`（`cross_references` + `local_data_sources`）
- **仓库列名映射**：`tools/efds_hookup/column_map.json`
- **企业蓝导览页**：`E:\智能体\Workbuddy知识库\02_原始资料\Hook up project\Hook_up_Project_导览.html`
- **94_TUM 真实样本索引**：`D:\ericwang\01_项目\01_Project-H\94_TUM`（11 项逐条登记于 `rules.json :: local_data_sources.micron_lighthouse_h_tum`，含 VMB 等级库/分配算法、17 条 UM↔Layout 对账问答、20 气体侦测矩阵、24+7 份 SDS、Rev 1.1→2.3/Rev 28.1 版本链；Micron Confidential，仅路径索引）
