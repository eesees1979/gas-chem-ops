# -*- coding: utf-8 -*-
"""生成 docs/pcm-low-pressure-supply-architecture.md 与 data/pcm_supply_mode_matrix.json。

来源：TPC PCM 設計介紹 20200902.pdf（台湾Puritic）、MIC VFC 產品介紹 20200114.pdf（MIC-M3）。
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

META = {
    "title": "PCM 低压气体供应模式单元说明（TPC / MIC 两案）",
    "source_files": [
        "TPC PCM 設計介紹 20200902.pdf（Taiwan Puritic Corp.，2020/9/2）",
        "VFC 產品介紹-20200114-1R(1).pdf（MIC-M3 Gas Division，2020/1/14）",
    ],
    "note": "FRP/RFP 中的 PCM 指 Pressure Control Module（压力控制模块），用于低压大流量气体供应，本单元说明将其架构单独列出并与既有 GC→VMB 直供架构做差异化对比。",
}

# TPC PCM 案
TPC = {
    "vendor": "Taiwan Puritic Corp.（台湾普力提克）",
    "product": "Pressure Control Module（PCM）",
    "core_concept": "GC 模式 + MFC + Buffer tube（集气管），利用两者间微差压力进行特气收集；前端气源停止（换瓶）时不影响后端机台",
    "purpose": [
        "解决气瓶柜(GC)钢瓶直接供气至后端机台(VMB)的问题：换瓶时 VMB 气源压力产生大波幅变动，影响生产晶圆品质及产能",
        "EPI 制程需求增大、设备数量增多，低蒸气压气体设备数量相对增加，提供有效率与节省成本的方案",
    ],
    "features": [
        "有别于一般气瓶柜(G/C)由钢瓶直接供气至后端机台(VMB)模式",
        "PCM 运用 G/C 模式，发展出利用 MFC 搭配集气管(Buffer tube)的收集功能",
        "利用两者间微差之压力来进行特气收集",
        "前端气源停止送气（换钢瓶）时，亦不影响后端机台使用",
        "减少 VMB 气源压力波幅过大造成的不良率提升",
    ],
    "advantages": [
        "已通过 SEMI-S2 设备认证及防爆电气设备 TS 认证，安全性提升",
        "精确资料控制模式及配合盘面阀件区功能，设计已涵盖业界单机 GC",
        "特殊集气设计功能提供后端机台平稳供气压力",
        "降低更换钢瓶造成的过大压力波幅",
        "达成品质提升、产能提升及品质稳定目标",
    ],
    "equipment_size": {"height_mm": 2100, "width_mm": 1100, "total_depth_mm": 798, "box_depth_mm": 600},
    "supply_modes": [
        {
            "mode": "常规 GC 直供模式",
            "topology": "Gas Cabinet → VMB（4 stick，1 set）",
            "fanout": "1 VMB → 2 Chamber",
            "flow": "供应流量小",
            "control": "流量控制不稳定",
            "gc_count": "需求 Gas Cabinet 数量多",
            "heating": "钢瓶加热影响供应稳定度因素大",
        },
        {
            "mode": "PCM 供应模式",
            "topology": "Gas Cabinet → PCM → VMB（4 stick，4 sets）",
            "fanout": "1 VMB → 4 Chamber",
            "flow": "供应流量大",
            "control": "流量控制稳定",
            "gc_count": "需求 Gas Cabinet 数量少，增加无尘室使用空间",
            "heating": "钢瓶加热影响供应稳定度因素小",
        },
    ],
    "single_gc_mode": "Single Gas Cabinet with one PCM supply mode：Gas Cabinet*1 + PCM*1 + Total of 4 VMB + One Stick for 1 VMB + GIB*1",
    "scope": {
        "supplier": [
            "DCS Pressure Control Module (PCM) 一台",
            "磁波加热系统一台",
            "DCS 气柜钢瓶磁波加热毯 2 件",
            "DCS PCM 盘面磁波保温加热工程",
            "DCS 气柜至 PCM 设备与 PCM 设备至 GIB 阀箱管路采用保温包覆",
            "PCM 设备与磁波加热系统电力连接（现场需提供电盘）",
            "PCM 设备与磁波加热系统监控系统连接及上线",
        ],
        "owner": [
            "DCS 气柜一台",
            "PCM 设备放置区（防爆区）",
            "磁波加热系统电控箱放置区（非防爆区）",
            "GIB 阀箱至 VMB 阀箱、VMB 阀箱至 Tool 管路采用双层管并抽真空设计与包覆保温",
            "DCS PCM 设备 Utilities 施工（CDA / N2 / Exhaust / Vent / Sprinkler）",
            "AC 220V/50A 电盘",
        ],
    },
}

# MIC VFC 案
MIC = {
    "vendor": "MIC-M3 Gas Division（美商积体电路? 原文仅 MIC-M3）",
    "product": "Vapor Flow Control（VFC）Gas Cabinet — 大流量低压气体供应系统",
    "core_concept": "以流量控制取代传统压力控制：BSGS 起源 8psi，VFC 柜出口 12±1 psig / 最高 70 slpm，一套 VFC 供应 10 台机台（UP）",
    "origin": "BSGS Vapor Flow Control GC（8psi）→ 一般气柜 AP1400 series flow curve（One GC → One Tool）",
    "system_overview": "One VFC To 10 Tools UP；Tonner Cabinet (1+1) + VFC Cabinet",
    "outlet_spec": "12±1 psig / up to 70 slpm",
    "dcs_flow_planning": [
        "例1：某厂 DCS 用量 1 支/天，DCS 钢瓶 40L（36.9 kg），估算供应流量 x = 5.7 SLM",
        "例2：DCS 钢瓶更换 3 支/天 → 平均使用流量约 17 SLM，或尖峰流量大于 10 SLM，建议采用 VFC 供应系统",
        "例3：Tonner 填充量 400 kg，以平均流量 20 SLM 计算，约可使用 70 hr（剩余 5% 残余量）",
    ],
    "main_components": {
        "gas": "SiH2Cl2 (DCS) – 423L Tonner",
        "max_flow": "70 slpm (1+1)",
        "max_transfer_pressure": "12±1 psig",
        "mfc_mfm": "Brooks Ex-proof series",
        "valve_fitting": "Fujikin / Kitz",
        "plc": "Omron (Dual)",
        "heating_power": "8 kW",
        "system_power": "1Φ 100-240Vac 50/60Hz < 3A",
        "communication": "EtherNet/IP compliance",
        "weight": "VFC cabinet 1130 kg / Tonner cabinet 3500 kg",
    },
    "comparison_vs_others": {
        "control_method": "流量控制（MIC） vs 压力控制（其他同业）",
        "supply_flow": ">60 SLM（MIC） vs <30 SLM（其他同业）",
        "integration": "系统整合（MIC） vs 拼装（其他同业）",
        "structure": "1+1（MIC） vs N+1（其他同业）",
        "pressure_regulation": "无需调压（MIC） vs 需调压（其他同业）",
        "service": "Local 即时服务（MIC） vs 限制多（其他同业）",
        "cost": "建置成本较低（MIC） vs 较高（其他同业）",
    },
    "product_features": [
        "精准控制气体供应量，稳定气体供应，提高制程稳定度",
        "缩减小尺寸钢瓶需求，节省成本及空间",
        "减少人力更换钢瓶，降低人力成本",
        "系统整合，安全性高",
    ],
    "certifications": [
        "地震评估结构计算（可耐震 7 级以上）",
        "SEMI S1 / S2 / S5 / S6 / S8 / S10 / S14 / S18 / S22 / F14",
        "CGA G-13（矽烷与矽烷混合物储存与操作）",
        "IECEx 国际防爆认证 IEC60079",
        "FM 7-7（半导体制造厂相关设备）",
        "FM 7-108（矽烷）",
        "中华民国新型专利",
    ],
    "application": "1 套 VFC 系统取代 12 套 GC 供应：DCS VFC 2+2 DCS MVMB#1 To 12 VMB / total 120 slpm",
    "induction_heating": {
        "input": "3Φ3W 220V",
        "output_power": "3 kW",
        "frequency": "20~40 KHz",
        "temp_controller": "Omron E5CC",
        "sensor": "PT100",
        "interface": "4~20mA, RS485",
        "vs_traditional": [
            "加热效率 90% vs 30~35%",
            "周界温度不受影响（加热毯外围测温 <70°C）vs 会感热",
            "空调节能效果佳（可节约 30%）vs 低",
            "加热线圈寿命长（2~3 年无衰减）vs 短",
            "钢瓶残余量低（约 5%）vs 高",
        ],
        "safety": [
            "防水/防爆设计控制箱",
            "过电流/过温/断线侦测及快速保险丝",
            "独立 NFB 以及温控 PID 高温限制",
            "风扇故障检知",
            "EMO 开关",
            "特低频率电磁波 <1 mG（人体不受影响）",
            "两组感温点（PT-100）确保气体加热安全性",
            "温度开关双重保护",
            "防燃矽胶垫（UL 认证，符合防火 94HB 等级 E54153）",
            "可接收 VFC 控制信号，温度达 alarm 设定点直接由 VFC 系统对磁感加热器 Shut down",
        ],
    },
    "control_system": {
        "plc": "Omron Dual（PLC A / PLC B）",
        "redundancy": "Dual Power Redundant System + Redundant Module 110/230V AC",
        "hmi": "HMI Dual PLC System",
        "io": "输入单元 / 逻辑单元 / 输出单元；Air Valve、Solenoid Valve、MFC",
        "comm": "RS-422/485/Modbus Ethernet SCADA",
    },
}

# 既有系统（本项目 docs/architecture.md + RFP F18P4 记录）
EXISTING = {
    "architecture": "气源（钢瓶/现场制气）→ 气源柜 Gas Cabinet（压力调节、切断阀、安全阀）→ VMB（分气、二次减压、监控点）→ 工艺端 Gas Panel（终端调压、过滤器、流量计）",
    "rfp_pcm_scope": "RFP F18P4 第 5 项：PCM（DCS Tonner type、HF、WF6、SiCl4 压力控制模块，每 2 路 supply loop 互锁）",
    "characteristics": [
        "GC 直供 VMB：换瓶瞬间压力波幅直接传至机台",
        "压力调节为主：调压器 + 压力变送器",
        "VMB 二次减压后分气至机台",
        "监控：气源柜出口、VMB 分支、工艺端入口三级压力监控",
    ],
}

# 差异化对比
DIFFERENCES = [
    {
        "dimension": "控制变量",
        "existing": "压力控制（调压器稳压）",
        "tpc_pcm": "MFC + Buffer tube 微压差收集（流量为纲）",
        "mic_vfc": "流量控制（MFC 精准控制供应量）",
        "impact": "压力控制无法消除换瓶瞬态压力波；流量控制在换瓶时仍可维持稳定流量输出",
    },
    {
        "dimension": "换瓶瞬态",
        "existing": "换瓶时 VMB 压力大波幅，直接影响良率",
        "tpc_pcm": "前端气源停止（换瓶）时不影响后端机台，Buffer tube 吸收压力波",
        "mic_vfc": "1 套 VFC 取代 12 套 GC，Tonner 400kg 供 70 hr，换瓶频率大幅下降",
        "impact": "换瓶扰动被隔离在 PCM/VFC 单元内，不再传导至工艺端",
    },
    {
        "dimension": "供应拓扑",
        "existing": "GC → VMB（4 stick 1 set，1 VMB → 2 Chamber）",
        "tpc_pcm": "GC → PCM → VMB（4 stick 4 sets，1 VMB → 4 Chamber）",
        "mic_vfc": "VFC → 10 Tools UP；VFC 2+2 → MVMB#1 → 12 VMB / 120 slpm",
        "impact": "GC 数量减少，无尘室空间释放；单 VMB 服务机台数翻倍",
    },
    {
        "dimension": "流量能力",
        "existing": "供应流量小，流量控制不稳定",
        "tpc_pcm": "供应流量大，流量控制稳定",
        "mic_vfc": ">60 SLM（同业 <30 SLM），出口 12±1 psig / 70 slpm",
        "impact": "满足 EPI 等大流量低压工艺；大钢瓶（Tonner）替代多支小钢瓶",
    },
    {
        "dimension": "钢瓶加热",
        "existing": "钢瓶加热影响供应稳定度因素大（传统加热毯）",
        "tpc_pcm": "磁波加热系统 + 加热毯，PCM 盘面磁波保温",
        "mic_vfc": "磁感加热 3kW/20-40kHz，效率 90%（传统 30-35%），周界 <70°C，线圈 2-3 年无衰减，残余 ~5%",
        "impact": "加热效率与均匀性提升，降低对供应稳定度的干扰；空调可省 30%",
    },
    {
        "dimension": "冗余设计",
        "existing": "单机 GC 单 PLC（一般配置）",
        "tpc_pcm": "SEMI-S2 + TS 防爆认证",
        "mic_vfc": "Omron 双 PLC（A/B）+ 双电源冗余 + 1+1 结构",
        "impact": "控制层单点故障不再导致供气中断；符合 SEMI S1/S2/S14 等全系列",
    },
    {
        "dimension": "认证体系",
        "existing": "一般气柜（SEMI F14 指引）",
        "tpc_pcm": "SEMI-S2 + 防爆电气 TS",
        "mic_vfc": "SEMI S1/S2/S5/S6/S8/S10/S14/S18/S22/F14 + CGA G-13 + IECEx IEC60079 + FM 7-7/7-108 + 耐震 7 级 + 新型专利",
        "impact": "认证覆盖地震、火灾、矽烷、电气、人因工程等全维度",
    },
    {
        "dimension": "施工界面",
        "existing": "GC→VMB 直连，管路保温简单",
        "tpc_pcm": "供应商：PCM+磁波加热+加热毯+管路保温+电力监控；业主：气柜+防爆区+双层管抽真空+Utilities+电盘",
        "mic_vfc": "VFC 柜 + Tonner 柜 (1+1) 系统整合交付",
        "impact": "界面划分清晰，PCM 单元作为独立施工包，便于验收与维护",
    },
    {
        "dimension": "运维模式",
        "existing": "频繁换瓶（1 支/天量级），人力成本高",
        "tpc_pcm": "换瓶扰动隔离，GC 数量减少",
        "mic_vfc": "1 套 VFC 取代 12 套 GC，换瓶频率下降，人力成本降低，小钢瓶需求缩减",
        "impact": "TCO 优化：空间、人力、能耗、良率四重收益",
    },
    {
        "dimension": "适用气体",
        "existing": "一般特种气体（按气柜规格选配）",
        "tpc_pcm": "EPI 低蒸气压气体、特气收集",
        "mic_vfc": "SiH2Cl2 (DCS) 为主，423L Tonner 大流量场景",
        "impact": "PCM/VFC 面向低压大流量场景，与高压直供气柜互补而非替代",
    },
]

# 选型判据
SELECTION_CRITERIA = [
    "日均更换钢瓶 ≥3 支 或 尖峰流量 >10 SLM → 建议采用 VFC/PCM 供应系统（MIC 判据）",
    "EPI 等低蒸气压工艺、供应流量大、对压力波幅敏感 → TPC PCM 模式",
    "需 SEMI-S2/TS 或 SEMI 全系列 + IECEx + FM 认证 → 依厂商认证矩阵比对",
    "无尘室空间紧张、GC 数量多 → PCM/VFC 减少 GC 数量释放空间",
    "换瓶频率高、人力成本高 → VFC 大钢瓶（Tonner）方案",
    "磁波/磁感加热 vs 传统加热毯：效率、周界温度、线圈寿命、残余量四维比对",
    "控制层冗余要求（双 PLC/双电源）→ MIC 案；否则 TPC 案已含 SEMI-S2",
]

DOC = []
a = DOC.append
a("# PCM 低压气体供应模式单元说明")
a("")
a("> **定位**：FRP/RFP 中的 PCM（Pressure Control Module，压力控制模块）用于低压气体的供应模式架构。本单元将其从既有 GC→VMB 直供架构中单独列出，基于两份设计概念文件深度研究，并提出与既有系统的差异化说明。")
a(">")
a("> **来源**：TPC PCM 設計介紹 20200902.pdf（台湾 Puritic）、VFC 產品介紹 20200114-1R(1).pdf（MIC-M3 Gas Division）。")
a("")
a("## 1. 结论先行")
a("")
a("1. **PCM 的本质**：在 GC 与 VMB 之间插入一个「流量为纲」的缓冲单元——TPC 用 MFC + Buffer tube 微压差收集，MIC 用 VFC 流量控制柜（出口 12±1 psig / 70 slpm）。两者都把「换瓶瞬态压力波」隔离在单元内，不再传导至工艺端。")
a("2. **与既有系统的核心差异**：既有 GC→VMB 是「压力调节 + 直供」模式，换瓶时压力波幅直接冲击机台；PCM/VFC 是「流量控制 + 缓冲收集」模式，换瓶时后端机台不受影响，且 GC 数量大幅减少（1 套 VFC 取代 12 套 GC）。")
a("3. **适用判据**：日均换瓶 ≥3 支或尖峰流量 >10 SLM、EPI 低蒸气压工艺、空间紧张——满足任一即应评估 PCM/VFC。")
a("4. **两案定位**：TPC PCM 偏「GC 模式延伸 + 集气管收集」，MIC VFC 偏「大流量低压系统整合 + 磁感加热 + 双 PLC 冗余」。选型时按认证矩阵、流量需求、冗余要求比对。")
a("")
a("## 2. 既有系统基线（对比参照）")
a("")
a("```text")
a("气源（钢瓶/现场制气）")
a("   │")
a("   ▼")
a("气源柜 Gas Cabinet ── 压力调节、切断阀、安全阀")
a("   │")
a("   ▼")
a("阀箱 VMB ── 分气、二次减压、监控点")
a("   │")
a("   ▼")
a("工艺端 Gas Panel ── 终端调压、过滤器、流量计")
a("```")
a("")
a("RFP F18P4 第 5 项对 PCM 的定义：DCS（Tonner type）、HF、WF6、SiCl4 压力控制模块，**每 2 路 supply loop 互锁**。既有系统的特征：压力调节为主、换瓶瞬态压力波直接传至机台、三级压力监控。")
a("")
a("## 3. TPC PCM 案：MFC + Buffer tube 微压差收集")
a("")
a("### 3.1 开发目的")
a("")
for p in TPC["purpose"]:
    a(f"- {p}")
a("")
a("### 3.2 核心概念")
a("")
a(f"**{TPC['core_concept']}**")
a("")
a("### 3.3 特点与优势")
a("")
a("**特点**：")
for f in TPC["features"]:
    a(f"- {f}")
a("")
a("**优势**：")
for adv in TPC["advantages"]:
    a(f"- {adv}")
a("")
a("### 3.4 设备尺寸")
a("")
a(f"- 高 {TPC['equipment_size']['height_mm']} mm × 宽 {TPC['equipment_size']['width_mm']} mm × 总深 {TPC['equipment_size']['total_depth_mm']} mm（箱体深 {TPC['equipment_size']['box_depth_mm']} mm）")
a("")
a("### 3.5 供应模式对比")
a("")
a("| 维度 | 常规 GC 直供模式 | PCM 供应模式 |")
a("| --- | --- | --- |")
a("| 拓扑 | Gas Cabinet → VMB（4 stick，1 set） | Gas Cabinet → PCM → VMB（4 stick，4 sets） |")
a("| 服务机台 | 1 VMB → 2 Chamber | 1 VMB → 4 Chamber |")
a("| 流量 | 供应流量小 | 供应流量大 |")
a("| 控制 | 流量控制不稳定 | 流量控制稳定 |")
a("| GC 数量 | 需求 Gas Cabinet 数量多 | 需求 Gas Cabinet 数量少，增加无尘室使用空间 |")
a("| 钢瓶加热 | 影响供应稳定度因素大 | 影响供应稳定度因素小 |")
a("")
a(f"**单气柜模式**：{TPC['single_gc_mode']}")
a("")
a("### 3.6 工程范围划分")
a("")
a("**供应商施工范围**：")
for s in TPC["scope"]["supplier"]:
    a(f"- {s}")
a("")
a("**业主工程范围**：")
for o in TPC["scope"]["owner"]:
    a(f"- {o}")
a("")
a("## 4. MIC VFC 案：大流量低压系统整合")
a("")
a("### 4.1 开发起源与系统概观")
a("")
a(f"- 起源：{MIC['origin']}")
a(f"- 系统概观：{MIC['system_overview']}")
a(f"- 出口规格：{MIC['outlet_spec']}")
a("")
a("### 4.2 DCS 用量需求规划（选型判据）")
a("")
for p in MIC["dcs_flow_planning"]:
    a(f"- {p}")
a("")
a("### 4.3 主要元件与规格")
a("")
a("| 项目 | 规格 |")
a("| --- | --- |")
for k, v in MIC["main_components"].items():
    a(f"| {k} | {v} |")
a("")
a("### 4.4 与同业比较")
a("")
a("| 维度 | MIC | 其他同业 |")
a("| --- | --- | --- |")
c = MIC["comparison_vs_others"]
a(f"| 控制方式 | {c['control_method'].split('（')[0]} | {c['control_method'].split(' vs ')[1].split('（')[0]} |")
a(f"| 供应量 | {c['supply_flow'].split('（')[0]} | {c['supply_flow'].split(' vs ')[1].split('（')[0]} |")
a(f"| 产品结合性 | {c['integration'].split('（')[0]} | {c['integration'].split(' vs ')[1].split('（')[0]} |")
a(f"| 设备构造 | {c['structure'].split('（')[0]} | {c['structure'].split(' vs ')[1].split('（')[0]} |")
a(f"| 调压需求 | {c['pressure_regulation'].split('（')[0]} | {c['pressure_regulation'].split(' vs ')[1].split('（')[0]} |")
a(f"| 服务效率 | {c['service'].split('（')[0]} | {c['service'].split(' vs ')[1].split('（')[0]} |")
a(f"| 建置成本 | {c['cost'].split('（')[0]} | {c['cost'].split(' vs ')[1].split('（')[0]} |")
a("")
a("### 4.5 产品特点与优势")
a("")
for f in MIC["product_features"]:
    a(f"- {f}")
a("")
a("### 4.6 特殊专利及安全认证")
a("")
for c_ in MIC["certifications"]:
    a(f"- {c_}")
a("")
a(f"**应用实绩**：{MIC['application']}")
a("")
a("### 4.7 Tonner 磁感加热系统")
a("")
h = MIC["induction_heating"]
a("| 项目 | 规格 |")
a("| --- | --- |")
a(f"| 输入电压 | {h['input']} |")
a(f"| 输出功率 | {h['output_power']} |")
a(f"| 工作频率 | {h['frequency']} |")
a(f"| 温控器 | {h['temp_controller']} |")
a(f"| 感温器 | {h['sensor']} |")
a(f"| 数字接口 | {h['interface']} |")
a("")
a("**磁感加热 vs 传统加热**：")
a("")
a("| 维度 | 磁感加热 | 传统加热 |")
a("| --- | --- | --- |")
pairs = [("加热效率", "90%", "30~35%"), ("周界温度", "不受影响（加热毯外围测温 <70°C）", "会感热"), ("空调节能", "佳（可节约 30%）", "低"), ("加热线圈寿命", "长（2~3 年无衰减）", "短"), ("钢瓶残余量", "低（约 5%）", "高")]
for dim, v1, v2 in pairs:
    a(f"| {dim} | {v1} | {v2} |")
a("")
a("**安全防护**：")
for s in h["safety"]:
    a(f"- {s}")
a("")
a("### 4.8 VFC 控制系统")
a("")
cs = MIC["control_system"]
a(f"- PLC：{cs['plc']}（{cs['redundancy']}）")
a(f"- HMI：{cs['hmi']}")
a(f"- I/O：{cs['io']}")
a(f"- 通讯：{cs['comm']}")
a("")
a("## 5. 与既有系统的差异化说明（十维对比）")
a("")
a("| 维度 | 既有系统（GC→VMB 直供） | TPC PCM | MIC VFC | 差异影响 |")
a("| --- | --- | --- | --- | --- |")
for d in DIFFERENCES:
    a(f"| {d['dimension']} | {d['existing']} | {d['tpc_pcm']} | {d['mic_vfc']} | {d['impact']} |")
a("")
a("### 5.1 差异化的工程意义")
a("")
a("1. **瞬态隔离**：换瓶压力波被 PCM/VFC 单元吸收，工艺端压力稳定度从「受换瓶影响」变为「不受影响」——这是良率与产能的直接收益。")
a("2. **拓扑简化**：GC 数量减少（TPC：4 sets 覆盖 4 VMB；MIC：1 套 VFC 取代 12 套 GC），无尘室空间释放，管路与监控点同步减少。")
a("3. **控制范式转变**：从「压力调节」到「流量控制」，配合 MFC 实现精准供应量控制，制程稳定度提升。")
a("4. **加热技术升级**：磁波/磁感加热效率 90%（传统 30-35%），周界 <70°C，线圈寿命 2-3 年，残余量 ~5%——加热对供应稳定度的干扰大幅降低。")
a("5. **冗余与认证**：MIC 双 PLC + 双电源冗余；TPC SEMI-S2 + TS；MIC 全系列 SEMI + IECEx + FM——控制层单点故障不再导致供气中断。")
a("")
a("## 6. 选型判据与建议")
a("")
for i, c_ in enumerate(SELECTION_CRITERIA, 1):
    a(f"{i}. {c_}")
a("")
a("## 7. 与既有专案资料的衔接")
a("")
a("- 既有侦测器选型（`docs/gas-leak-detector-selection.md`）：PCM/VFC 单元的 GIB/VMB 出口仍须按 50 气体矩阵配置侦测器；换瓶尾气处理（`docs/gas-cabinet-tailgas-treatment.md`）的 A/B/C/N 分级适用于 PCM 单元的排风与残气。")
a("- RFP F18P4 的 PCM 项（DCS Tonner/HF/WF6/SiCl4，每 2 路 supply loop 互锁）：本单元说明为其提供架构参照；实际选型须以 RFP 原文与厂牌报价为准。")
a("- LSC 选型（`docs/lsc-brand-selection-matrix.md`）：PCM/VFC 单元若配置 LSC，按五区规则选型。")
a("")
a("## 8. 资料来源")
a("")
a("1. TPC PCM 設計介紹 20200902.pdf — Taiwan Puritic Corp.（台湾普力提克），2020/9/2")
a("2. VFC 產品介紹-20200114-1R(1).pdf — MIC-M3 Gas Division，2020/1/14")
a("3. 既有系统基线：`docs/architecture.md`、RFP F18P4 第 5 项 PCM 定义")
a("")
a("> 说明：本文为工程经验提炼，不能取代原厂文件与现场 SOP；设备尺寸、流量、认证等数据以原厂最新版本为准。")

doc_text = "\n".join(DOC)
with open(os.path.join(ROOT, "docs", "pcm-low-pressure-supply-architecture.md"), "w", encoding="utf-8") as f:
    f.write(doc_text)

matrix = {
    "meta": META,
    "tpc_pcm": TPC,
    "mic_vfc": MIC,
    "existing_system": EXISTING,
    "differences": DIFFERENCES,
    "selection_criteria": SELECTION_CRITERIA,
}
with open(os.path.join(ROOT, "data", "pcm_supply_mode_matrix.json"), "w", encoding="utf-8") as f:
    json.dump(matrix, f, ensure_ascii=False, indent=2)

print("doc lines:", len(DOC))
print("json keys:", list(matrix.keys()))
