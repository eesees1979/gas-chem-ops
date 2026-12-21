# PCM 低压气体供应模式单元说明

> **定位**：FRP/RFP 中的 PCM（Pressure Control Module，压力控制模块）用于低压气体的供应模式架构。本单元将其从既有 GC→VMB 直供架构中单独列出，基于两份设计概念文件深度研究，并提出与既有系统的差异化说明。
>
> **来源**：TPC PCM 設計介紹 20200902.pdf（台湾 Puritic）、VFC 產品介紹 20200114-1R(1).pdf（MIC-M3 Gas Division）。

## 1. 结论先行

1. **PCM 的本质**：在 GC 与 VMB 之间插入一个「流量为纲」的缓冲单元——TPC 用 MFC + Buffer tube 微压差收集，MIC 用 VFC 流量控制柜（出口 12±1 psig / 70 slpm）。两者都把「换瓶瞬态压力波」隔离在单元内，不再传导至工艺端。
2. **与既有系统的核心差异**：既有 GC→VMB 是「压力调节 + 直供」模式，换瓶时压力波幅直接冲击机台；PCM/VFC 是「流量控制 + 缓冲收集」模式，换瓶时后端机台不受影响，且 GC 数量大幅减少（1 套 VFC 取代 12 套 GC）。
3. **适用判据**：日均换瓶 ≥3 支或尖峰流量 >10 SLM、EPI 低蒸气压工艺、空间紧张——满足任一即应评估 PCM/VFC。
4. **两案定位**：TPC PCM 偏「GC 模式延伸 + 集气管收集」，MIC VFC 偏「大流量低压系统整合 + 磁感加热 + 双 PLC 冗余」。选型时按认证矩阵、流量需求、冗余要求比对。

## 2. 既有系统基线（对比参照）

```text
气源（钢瓶/现场制气）
   │
   ▼
气源柜 Gas Cabinet ── 压力调节、切断阀、安全阀
   │
   ▼
阀箱 VMB ── 分气、二次减压、监控点
   │
   ▼
工艺端 Gas Panel ── 终端调压、过滤器、流量计
```

RFP F18P4 第 5 项对 PCM 的定义：DCS（Tonner type）、HF、WF6、SiCl4 压力控制模块，**每 2 路 supply loop 互锁**。既有系统的特征：压力调节为主、换瓶瞬态压力波直接传至机台、三级压力监控。

## 3. TPC PCM 案：MFC + Buffer tube 微压差收集

### 3.1 开发目的

- 解决气瓶柜(GC)钢瓶直接供气至后端机台(VMB)的问题：换瓶时 VMB 气源压力产生大波幅变动，影响生产晶圆品质及产能
- EPI 制程需求增大、设备数量增多，低蒸气压气体设备数量相对增加，提供有效率与节省成本的方案

### 3.2 核心概念

**GC 模式 + MFC + Buffer tube（集气管），利用两者间微差压力进行特气收集；前端气源停止（换瓶）时不影响后端机台**

### 3.3 特点与优势

**特点**：
- 有别于一般气瓶柜(G/C)由钢瓶直接供气至后端机台(VMB)模式
- PCM 运用 G/C 模式，发展出利用 MFC 搭配集气管(Buffer tube)的收集功能
- 利用两者间微差之压力来进行特气收集
- 前端气源停止送气（换钢瓶）时，亦不影响后端机台使用
- 减少 VMB 气源压力波幅过大造成的不良率提升

**优势**：
- 已通过 SEMI-S2 设备认证及防爆电气设备 TS 认证，安全性提升
- 精确资料控制模式及配合盘面阀件区功能，设计已涵盖业界单机 GC
- 特殊集气设计功能提供后端机台平稳供气压力
- 降低更换钢瓶造成的过大压力波幅
- 达成品质提升、产能提升及品质稳定目标

### 3.4 设备尺寸

- 高 2100 mm × 宽 1100 mm × 总深 798 mm（箱体深 600 mm）

### 3.5 供应模式对比

| 维度 | 常规 GC 直供模式 | PCM 供应模式 |
| --- | --- | --- |
| 拓扑 | Gas Cabinet → VMB（4 stick，1 set） | Gas Cabinet → PCM → VMB（4 stick，4 sets） |
| 服务机台 | 1 VMB → 2 Chamber | 1 VMB → 4 Chamber |
| 流量 | 供应流量小 | 供应流量大 |
| 控制 | 流量控制不稳定 | 流量控制稳定 |
| GC 数量 | 需求 Gas Cabinet 数量多 | 需求 Gas Cabinet 数量少，增加无尘室使用空间 |
| 钢瓶加热 | 影响供应稳定度因素大 | 影响供应稳定度因素小 |

**单气柜模式**：Single Gas Cabinet with one PCM supply mode：Gas Cabinet*1 + PCM*1 + Total of 4 VMB + One Stick for 1 VMB + GIB*1

### 3.6 工程范围划分

**供应商施工范围**：
- DCS Pressure Control Module (PCM) 一台
- 磁波加热系统一台
- DCS 气柜钢瓶磁波加热毯 2 件
- DCS PCM 盘面磁波保温加热工程
- DCS 气柜至 PCM 设备与 PCM 设备至 GIB 阀箱管路采用保温包覆
- PCM 设备与磁波加热系统电力连接（现场需提供电盘）
- PCM 设备与磁波加热系统监控系统连接及上线

**业主工程范围**：
- DCS 气柜一台
- PCM 设备放置区（防爆区）
- 磁波加热系统电控箱放置区（非防爆区）
- GIB 阀箱至 VMB 阀箱、VMB 阀箱至 Tool 管路采用双层管并抽真空设计与包覆保温
- DCS PCM 设备 Utilities 施工（CDA / N2 / Exhaust / Vent / Sprinkler）
- AC 220V/50A 电盘

## 4. MIC VFC 案：大流量低压系统整合

### 4.1 开发起源与系统概观

- 起源：BSGS Vapor Flow Control GC（8psi）→ 一般气柜 AP1400 series flow curve（One GC → One Tool）
- 系统概观：One VFC To 10 Tools UP；Tonner Cabinet (1+1) + VFC Cabinet
- 出口规格：12±1 psig / up to 70 slpm

### 4.2 DCS 用量需求规划（选型判据）

- 例1：某厂 DCS 用量 1 支/天，DCS 钢瓶 40L（36.9 kg），估算供应流量 x = 5.7 SLM
- 例2：DCS 钢瓶更换 3 支/天 → 平均使用流量约 17 SLM，或尖峰流量大于 10 SLM，建议采用 VFC 供应系统
- 例3：Tonner 填充量 400 kg，以平均流量 20 SLM 计算，约可使用 70 hr（剩余 5% 残余量）

### 4.3 主要元件与规格

| 项目 | 规格 |
| --- | --- |
| gas | SiH2Cl2 (DCS) – 423L Tonner |
| max_flow | 70 slpm (1+1) |
| max_transfer_pressure | 12±1 psig |
| mfc_mfm | Brooks Ex-proof series |
| valve_fitting | Fujikin / Kitz |
| plc | Omron (Dual) |
| heating_power | 8 kW |
| system_power | 1Φ 100-240Vac 50/60Hz < 3A |
| communication | EtherNet/IP compliance |
| weight | VFC cabinet 1130 kg / Tonner cabinet 3500 kg |

### 4.4 与同业比较

| 维度 | MIC | 其他同业 |
| --- | --- | --- |
| 控制方式 | 流量控制 | 压力控制 |
| 供应量 | >60 SLM | <30 SLM |
| 产品结合性 | 系统整合 | 拼装 |
| 设备构造 | 1+1 | N+1 |
| 调压需求 | 无需调压 | 需调压 |
| 服务效率 | Local 即时服务 | 限制多 |
| 建置成本 | 建置成本较低 | 较高 |

### 4.5 产品特点与优势

- 精准控制气体供应量，稳定气体供应，提高制程稳定度
- 缩减小尺寸钢瓶需求，节省成本及空间
- 减少人力更换钢瓶，降低人力成本
- 系统整合，安全性高

### 4.6 特殊专利及安全认证

- 地震评估结构计算（可耐震 7 级以上）
- SEMI S1 / S2 / S5 / S6 / S8 / S10 / S14 / S18 / S22 / F14
- CGA G-13（矽烷与矽烷混合物储存与操作）
- IECEx 国际防爆认证 IEC60079
- FM 7-7（半导体制造厂相关设备）
- FM 7-108（矽烷）
- 中华民国新型专利

**应用实绩**：1 套 VFC 系统取代 12 套 GC 供应：DCS VFC 2+2 DCS MVMB#1 To 12 VMB / total 120 slpm

### 4.7 Tonner 磁感加热系统

| 项目 | 规格 |
| --- | --- |
| 输入电压 | 3Φ3W 220V |
| 输出功率 | 3 kW |
| 工作频率 | 20~40 KHz |
| 温控器 | Omron E5CC |
| 感温器 | PT100 |
| 数字接口 | 4~20mA, RS485 |

**磁感加热 vs 传统加热**：

| 维度 | 磁感加热 | 传统加热 |
| --- | --- | --- |
| 加热效率 | 90% | 30~35% |
| 周界温度 | 不受影响（加热毯外围测温 <70°C） | 会感热 |
| 空调节能 | 佳（可节约 30%） | 低 |
| 加热线圈寿命 | 长（2~3 年无衰减） | 短 |
| 钢瓶残余量 | 低（约 5%） | 高 |

**安全防护**：
- 防水/防爆设计控制箱
- 过电流/过温/断线侦测及快速保险丝
- 独立 NFB 以及温控 PID 高温限制
- 风扇故障检知
- EMO 开关
- 特低频率电磁波 <1 mG（人体不受影响）
- 两组感温点（PT-100）确保气体加热安全性
- 温度开关双重保护
- 防燃矽胶垫（UL 认证，符合防火 94HB 等级 E54153）
- 可接收 VFC 控制信号，温度达 alarm 设定点直接由 VFC 系统对磁感加热器 Shut down

### 4.8 VFC 控制系统

- PLC：Omron Dual（PLC A / PLC B）（Dual Power Redundant System + Redundant Module 110/230V AC）
- HMI：HMI Dual PLC System
- I/O：输入单元 / 逻辑单元 / 输出单元；Air Valve、Solenoid Valve、MFC
- 通讯：RS-422/485/Modbus Ethernet SCADA

## 5. 与既有系统的差异化说明（十维对比）

| 维度 | 既有系统（GC→VMB 直供） | TPC PCM | MIC VFC | 差异影响 |
| --- | --- | --- | --- | --- |
| 控制变量 | 压力控制（调压器稳压） | MFC + Buffer tube 微压差收集（流量为纲） | 流量控制（MFC 精准控制供应量） | 压力控制无法消除换瓶瞬态压力波；流量控制在换瓶时仍可维持稳定流量输出 |
| 换瓶瞬态 | 换瓶时 VMB 压力大波幅，直接影响良率 | 前端气源停止（换瓶）时不影响后端机台，Buffer tube 吸收压力波 | 1 套 VFC 取代 12 套 GC，Tonner 400kg 供 70 hr，换瓶频率大幅下降 | 换瓶扰动被隔离在 PCM/VFC 单元内，不再传导至工艺端 |
| 供应拓扑 | GC → VMB（4 stick 1 set，1 VMB → 2 Chamber） | GC → PCM → VMB（4 stick 4 sets，1 VMB → 4 Chamber） | VFC → 10 Tools UP；VFC 2+2 → MVMB#1 → 12 VMB / 120 slpm | GC 数量减少，无尘室空间释放；单 VMB 服务机台数翻倍 |
| 流量能力 | 供应流量小，流量控制不稳定 | 供应流量大，流量控制稳定 | >60 SLM（同业 <30 SLM），出口 12±1 psig / 70 slpm | 满足 EPI 等大流量低压工艺；大钢瓶（Tonner）替代多支小钢瓶 |
| 钢瓶加热 | 钢瓶加热影响供应稳定度因素大（传统加热毯） | 磁波加热系统 + 加热毯，PCM 盘面磁波保温 | 磁感加热 3kW/20-40kHz，效率 90%（传统 30-35%），周界 <70°C，线圈 2-3 年无衰减，残余 ~5% | 加热效率与均匀性提升，降低对供应稳定度的干扰；空调可省 30% |
| 冗余设计 | 单机 GC 单 PLC（一般配置） | SEMI-S2 + TS 防爆认证 | Omron 双 PLC（A/B）+ 双电源冗余 + 1+1 结构 | 控制层单点故障不再导致供气中断；符合 SEMI S1/S2/S14 等全系列 |
| 认证体系 | 一般气柜（SEMI F14 指引） | SEMI-S2 + 防爆电气 TS | SEMI S1/S2/S5/S6/S8/S10/S14/S18/S22/F14 + CGA G-13 + IECEx IEC60079 + FM 7-7/7-108 + 耐震 7 级 + 新型专利 | 认证覆盖地震、火灾、矽烷、电气、人因工程等全维度 |
| 施工界面 | GC→VMB 直连，管路保温简单 | 供应商：PCM+磁波加热+加热毯+管路保温+电力监控；业主：气柜+防爆区+双层管抽真空+Utilities+电盘 | VFC 柜 + Tonner 柜 (1+1) 系统整合交付 | 界面划分清晰，PCM 单元作为独立施工包，便于验收与维护 |
| 运维模式 | 频繁换瓶（1 支/天量级），人力成本高 | 换瓶扰动隔离，GC 数量减少 | 1 套 VFC 取代 12 套 GC，换瓶频率下降，人力成本降低，小钢瓶需求缩减 | TCO 优化：空间、人力、能耗、良率四重收益 |
| 适用气体 | 一般特种气体（按气柜规格选配） | EPI 低蒸气压气体、特气收集 | SiH2Cl2 (DCS) 为主，423L Tonner 大流量场景 | PCM/VFC 面向低压大流量场景，与高压直供气柜互补而非替代 |

### 5.1 差异化的工程意义

1. **瞬态隔离**：换瓶压力波被 PCM/VFC 单元吸收，工艺端压力稳定度从「受换瓶影响」变为「不受影响」——这是良率与产能的直接收益。
2. **拓扑简化**：GC 数量减少（TPC：4 sets 覆盖 4 VMB；MIC：1 套 VFC 取代 12 套 GC），无尘室空间释放，管路与监控点同步减少。
3. **控制范式转变**：从「压力调节」到「流量控制」，配合 MFC 实现精准供应量控制，制程稳定度提升。
4. **加热技术升级**：磁波/磁感加热效率 90%（传统 30-35%），周界 <70°C，线圈寿命 2-3 年，残余量 ~5%——加热对供应稳定度的干扰大幅降低。
5. **冗余与认证**：MIC 双 PLC + 双电源冗余；TPC SEMI-S2 + TS；MIC 全系列 SEMI + IECEx + FM——控制层单点故障不再导致供气中断。

## 6. 选型判据与建议

1. 日均更换钢瓶 ≥3 支 或 尖峰流量 >10 SLM → 建议采用 VFC/PCM 供应系统（MIC 判据）
2. EPI 等低蒸气压工艺、供应流量大、对压力波幅敏感 → TPC PCM 模式
3. 需 SEMI-S2/TS 或 SEMI 全系列 + IECEx + FM 认证 → 依厂商认证矩阵比对
4. 无尘室空间紧张、GC 数量多 → PCM/VFC 减少 GC 数量释放空间
5. 换瓶频率高、人力成本高 → VFC 大钢瓶（Tonner）方案
6. 磁波/磁感加热 vs 传统加热毯：效率、周界温度、线圈寿命、残余量四维比对
7. 控制层冗余要求（双 PLC/双电源）→ MIC 案；否则 TPC 案已含 SEMI-S2

## 7. 与既有专案资料的衔接

- 既有侦测器选型（`docs/gas-leak-detector-selection.md`）：PCM/VFC 单元的 GIB/VMB 出口仍须按 50 气体矩阵配置侦测器；换瓶尾气处理（`docs/gas-cabinet-tailgas-treatment.md`）的 A/B/C/N 分级适用于 PCM 单元的排风与残气。
- RFP F18P4 的 PCM 项（DCS Tonner/HF/WF6/SiCl4，每 2 路 supply loop 互锁）：本单元说明为其提供架构参照；实际选型须以 RFP 原文与厂牌报价为准。
- LSC 选型（`docs/lsc-brand-selection-matrix.md`）：PCM/VFC 单元若配置 LSC，按五区规则选型。

## 8. 资料来源

1. TPC PCM 設計介紹 20200902.pdf — Taiwan Puritic Corp.（台湾普力提克），2020/9/2
2. VFC 產品介紹-20200114-1R(1).pdf — MIC-M3 Gas Division，2020/1/14
3. 既有系统基线：`docs/architecture.md`、RFP F18P4 第 5 项 PCM 定义

> 说明：本文为工程经验提炼，不能取代原厂文件与现场 SOP；设备尺寸、流量、认证等数据以原厂最新版本为准。