# -*- coding: utf-8 -*-
"""生成 docs/toxic-chem-ops-standard.md 与 data/ehs_tgm_dc_standard.json。

来源：Global EHS - Toxic Gas Monitoring and Double Containment Standard
      2W4373RQWREN-1568922467-11，Revision 5，2024-04-25，ECN 101164205
      （Micron Technology, Inc. 内部受控文件，Confidential / Internal Use Only）

本脚本只摘录与「气体 / 液体化学品」工程判据直接相关的条款：物质分类、侦测判据、
报警与联锁设定、采样与布点、反应机制、双层包容、最低文档要求，并给出与本仓库
既有资料（侦测器选型、尾气处理、PCM 供应单元）的对接与差异。
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

META = {
    "title": "毒化物质作业标准（固定式气体侦测 TGM + 双层包容 DC）",
    "standard_id": "2W4373RQWREN-1568922467-11",
    "standard_title": "Global EHS - Toxic Gas Monitoring and Double Containment Standard",
    "revision": "5",
    "revision_date": "2024-04-25",
    "ecn": "101164205",
    "owner": "Global EHS（EHS HEALTH）",
    "classification": "Confidential and Proprietary Information. For Internal Use Only.",
    "translations": ["English", "Traditional Chinese", "Hindi", "Japanese"],
    "source_file": "D:\\ericwang\\01_项目\\01_Project-H\\97_Global Standards\\Global EHS - Toxic Gas Monitoring and Double Containment Standard.pdf",
    "source_pages": 23,
    "scope_sites": {"apply": ["FE", "AT", "TD"], "exclude": ["Construction", "NMS Level 1", "NMS Level 2", "NMS Level 3", "NMS Level 4"]},
    "note": "本文件为条款摘录与工程转写，非受控副本；判定与验收以原文件及现场 MOC 记录为准。",
}

# ---------------- 1. 物质分类判据（§4 Terms and Definitions） ----------------
CLASSES = [
    {
        "name": "HPM（Hazardous Production Material）",
        "zh": "危险性生产物料",
        "criteria": "与半导体制造相关、按 NFPA 704 在健康危害 / 燃烧性 / 不稳定性任一维度评为 3 或 4 级的固、液、气体，且直接用于研发、实验室或生产制程",
        "impact": "落入 HPM 才触发本标准的侦测与包容要求；非 HPM 不适用",
        "ref": "§4 HPM（依 2018 IFC）",
    },
    {
        "name": "Highly Toxic Gas（Class I，2017 TGO）",
        "zh": "剧毒气体",
        "criteria": "1 小时连续吸入（若 1 h 内死亡则按实际时长）对 200–300 g 白化大鼠的 LC50 ≤ 200 ppm（体积），或雾 / 烟 / 尘 LC50 ≤ 2 mg/L",
        "impact": "双层包容**一律必做**，不设条件",
        "ref": "§4 Toxic Gas 定义段",
    },
    {
        "name": "Toxic Gas（Class II，2017 TGO）",
        "zh": "毒性气体",
        "criteria": "同上条件 LC50 > 200 ppm 且 ≤ 3000 ppm，或雾 / 烟 / 尘 > 2 mg/L 且 ≤ 30 mg/L。注：2017 TGO 以 2000 ppm 为界，2000–3000 ppm 间有气体仍归 Class II，Micron 取 3000 ppm 作保护性上限",
        "impact": "**仅当所输送气体对主管路材质有腐蚀性时**才要求双层包容",
        "ref": "§4 Toxic Gas 定义段（含 * 注）",
    },
    {
        "name": "Flammable Gas",
        "zh": "可燃气体",
        "criteria": "20 °C（68 °F）、101.3 kPa（14.7 psia）下，（a）空气中可燃体积比 ≤ 13% 即可点燃，或（b）与空气的可燃范围跨度 ≥ 12 个百分点；限值按 ASTM E 681 测",
        "impact": "要求连续侦测；报警 25% LEL、切断 50% LEL",
        "ref": "§4 Flammable Gas（依 IFC）",
    },
    {
        "name": "Flammable Liquid",
        "zh": "可燃液体",
        "criteria": "闪点 ≤ 93 °C（199.4 °F）。Cat 1：闪点 < 23 °C 且初沸点 ≤ 35 °C；Cat 2：闪点 < 23 °C 且初沸点 > 35 °C；Cat 3：23 °C ≤ 闪点 ≤ 60 °C；Cat 4：60 °C < 闪点 ≤ 93 °C",
        "impact": "挥发性足以产生蒸气者，按 8.1.1 / 8.1.2 纳入气体侦测范围",
        "ref": "§4 Flammable Liquid",
    },
    {
        "name": "Compressed Gas",
        "zh": "压缩气体",
        "criteria": "37.8 °C（100 °F）下绝对压力 > 40 psi（ASTM D-323-72 测定）",
        "impact": "供气系统与钢瓶管理的适用性判定用",
        "ref": "§4 Compressed Gas",
    },
]

# ---------------- 2. 关键限值术语 ----------------
LIMIT_TERMS = [
    {"term": "TLV（Threshold Limit Value）", "zh": "阈限值", "detail": "ACGIH 采纳的工作环境化学物质限值；可是 TWA、STEL 或 C（上限）值。Rev 5 起删除「须取最低 TLV 值」的表述，**允许改用 STEL 或 Ceiling 值**", "ref": "§4 TLV / 修订历史 Rev 5"},
    {"term": "TLV-TWA", "zh": "8 h 时间加权平均", "detail": "8 h/日、40 h/周下几乎所有工人可反复接触而不产生不良效应的浓度", "ref": "§4 TWA"},
    {"term": "STEL", "zh": "短时接触限值", "detail": "15 min 时间加权平均，工作日任一时点不得超过；ACGIH 建议单次 < 15 min、每日 ≤ 4 次、间隔 ≥ 60 min", "ref": "§4 STEL"},
    {"term": "TLV-C（Ceiling）", "zh": "上限值", "detail": "工作暴露的任何时段均不得超越的浓度", "ref": "§4 TLV-C"},
    {"term": "IDLH", "zh": "立即威胁生命与健康浓度", "detail": "30 min 内可逃离且不产生逃逸障碍症状或不可逆健康效应的最高浓度；本标准的自动切断点按 0.5×IDLH 封顶", "ref": "§4 IDLH"},
    {"term": "OEL", "zh": "职业接触限值（统称）", "detail": "含 TLV(ACGIH)、PEL(OSHA)、WEEL(AIHA)、REL(NIOSH) 等", "ref": "§4 OEL"},
    {"term": "UWA（Uncontrolled Work Area）", "zh": "非受控作业区", "detail": "二次包容之外、可能有人停留的任何区域——侦测与报警的设计目标区", "ref": "§4 UWA"},
    {"term": "Physiological Warning Properties", "zh": "生理预警特性", "detail": "可被人员感知（最典型为气味）而起到警示作用的特性。「预警特性差」是强制连续侦测的触发条件之一", "ref": "§4 / §1"},
]

# ---------------- 3. 报警与联锁设定（§8.1.4 / §8.1.9 / §8.1.10） ----------------
ALARM_TOXIC = [
    {"level": "调查/预警 Investigation / Warning", "setting": "≥ 0.5 × TLV（即不得高于 50% TLV）", "action": "向控制站发信号，启动核查：读数有效性、原因、恢复正常的纠正措施", "ref": "§8.1.9 / §4 Investigation Level"},
    {"level": "撤离 Evacuation Alarm", "setting": "≥ 1 × TLV", "action": "同时①触发就地撤离声光②通知控制站已达撤离级③立即通报现场 ERT 到场评估处置", "ref": "§8.1.9"},
    {"level": "自动切断 Automatic Shutoff", "setting": "min(5 × TLV, 0.5 × IDLH)，取两者较小值；**环境式（ambient）侦测器**则在 1 × TLV 即切断", "action": "自动关断被侦测气体的供应", "ref": "§8.1.9"},
]
ALARM_FLAMMABLE = [
    {"level": "区域声光报警", "setting": "25% LEL", "action": "触发区域 horn/strobe", "ref": "§8.1.10"},
    {"level": "自动切断", "setting": "50% LEL", "action": "自动关断气源", "ref": "§8.1.10"},
]
ALARM_OXYGEN = {"setting": "< 19.5% O₂", "action": "区域内与区域各出入通道外侧同时声光报警", "ref": "§8.1.2"}
DETECT_CAPABILITY = {
    "items": [
        {"case": "毒性气体", "requirement": "技术可行时，应能检出低至 20% TLV-TWA", "ref": "§8.1.4"},
        {"case": "可燃气体（§8.1.4 口径）", "requirement": "应能检出低至 5% LEL", "ref": "§8.1.4"},
        {"case": "可燃气体（§8.1.10 口径）", "requirement": "应能检出 10% LEL", "ref": "§8.1.10"},
    ],
    "conflict": "原文 §8.1.4 与 §8.1.10 对可燃气体探测能力给出 5% LEL 与 10% LEL 两个值，属文件内部不一致。工程设计取严（5% LEL），并在 MOC 中记录取值依据。",
}

SAMPLING = {
    "interval": "两次连续采样间隔 ≤ 30 min（IFC Sec. 916.7）；连续式系统的分析允许按周期进行，周期同样不得超过 30 min",
    "basis": "具体可接受采样时间须逐案依暴露风险（气体危害性、储存或使用量、区域常规人数）与设备检出能力确定",
    "ref": "§8.1.5 / §4 Continuous Gas Detection System",
}

MONITOR_POINTS_GENERAL = [
    "使用或储存目标气体的洁净室区域、气柜、排风箱体（exhausted enclosure）与气瓶间，均须设监测点。",
    "布点位置须由风险评估决定，评估须计入气体物理性质（密度、比重、挥发性）、房间/柜体/箱体的气流型态以及与人员的邻近度。",
    "监测封闭式排风设备时，测点原则上设在**排风管内**；须确认测点不被涡流干扰、也不被过度稀释。",
    "排风管测点须位于箱体下游 **≥ 3 倍管径**处，理想为 **6–10 倍管径**，以保证目标气体与排风充分混合。",
    "**多支管汇合（manifold）的排风系统，侦测器必须设在各自的支管上，不得设在汇合后的总管。**",
    "钢瓶吹扫排放（purge vent）直接接入气柜或 VMB 排风时，测点须位于该接点的**上游**。",
    "须遵循设备厂家对取样管径、管长与测点位置的规范。",
    "本更新前已投运的侦测器不强制改造；**所有新建与改造案必须遵循**。",
]

MONITOR_POINTS_PROCESS = [
    {"process": "化学品输送系统 Chemical Delivery System", "strategy": "使用 49% 氢氟酸的化学品输送间须设 1 个以上监测点，可直接设于回风管前方", "ref": "Table 1"},
    {"process": "扩散 / 干法刻蚀 / CVD 机台", "strategy": "测点设于阀箱（若有）排风处，以及机台气体分配箱（可能不止一个）的排风处", "ref": "Table 1"},
    {"process": "气瓶柜与气瓶间 Gas Bunkers & Gas Cabinets", "strategy": "气柜一般应置于气瓶间或专用气瓶室；仅当气体物化性质无法长距离输送等特殊情况才可置于洁净室内。测点设于气柜排风处；吹扫排放直连气柜排风时，测点须在接点上游", "ref": "Table 1"},
    {"process": "臭氧 Ozone", "strategy": "臭氧发生器在 H 类场所（H occupancy）时，可用机载侦测器或厂务侦测单元，但必须接入监控网络以通报 ERT；H 类场所不要求停机，其他场所一经检出必须停机", "ref": "Table 1"},
    {"process": "离子注入 Implant", "strategy": "须监测机台侧柜体排风，并在离子源附近与束线附近各设 1 个室内空气测点", "ref": "Table 1"},
    {"process": "POU 尾气处理设备", "strategy": "TPU® / TCS® / Guardian® 等适用处应监测毒性/可燃气体；测点设于各单元上方或柜体排风管内（视设备而定）。无排风柜体的 POU 不强制，除非现场评估认定必要", "ref": "Table 1"},
    {"process": "带排风二次箱体的泵", "strategy": "输送毒性/可燃气体的工艺泵置于排风二次箱体内时，测点设于该箱体排风管，针对存在的气体/副产物", "ref": "Table 1"},
    {"process": "阀箱 VMB", "strategy": "VMB 可位于洁净室机械室、气瓶间或洁净室内；**每个 VMB 排风中每种存在的气体各设 1 个测点**；吹扫排放直连 VMB 排风时，测点须在接点上游", "ref": "Table 1"},
]
MONITOR_POINTS_NOTES = [
    "环境式（ambient）气体监测 IFC 并不要求；现场可依地方法规或运行需要增设。",
    "增设环境点必须先定义：监测目的、目标气体、检出后的动作。",
    "环境点布点须计入气体密度/比重/挥发性、工艺条件、释放动量与浮力效应、气流、监测区的地形与结构对扩散的影响。",
    "现场应认知环境式监测的局限：因设计者无法控制的因素众多，真实泄漏时其探测成功率可能很低。",
]

REACTION = {
    "variables": ["检出气体种类（内在性质）", "浓度", "测点位置（环境式或封闭式）", "持续时间", "其他因素"],
    "minimum": ["触发就地可听的撤离报警", "向中央控制站发送通报信号", "联锁自动关断被检出的气体供应"],
    "org": [
        "各现场须有受训的 ERT，且须有书面的报警响应程序。",
        "员工、承包商、访客须被告知报警时应如何反应。",
        "须定期实施报警演练与疏散演练，计划性疏散与演练须留档。",
    ],
    "ref": "§8.1.7",
}

COMMS = {
    "rules": [
        "TGMS 须将报警上传至中央控制室，由其通报与派遣 ERT。",
        "TGMS 须经**冗余 PLC 网络**或等效控制系统连接（依 Global Facilities 特气分配系统 BKM 指南）。",
        "报警须声、光兼具，在检出区域**内外**均可感知；声响须与厂内其他报警可区分。",
        "区域外的警示可通过「疏散区各门玻璃可见频闪 + 门后仍可听见的喇叭音量」达成。",
    ],
    "ref": "§8.1.8 / §8.1.9",
}

# ---------------- 4. 双层包容（§8.2） ----------------
DC_CRITERIA = [
    "判据源自 2017 TGO Piping Requirements：**Class I（剧毒）气体一律要求二次包容管路**；**Class II（毒性）气体仅在所输送气体对主管路材质具腐蚀性时**才要求。",
    "逐气要求由 Global EHS Double Containment Matrix 规定（本仓库未取得该矩阵，见 §8 缺口说明）。",
    "2022 年 4 月后，任何偏离该矩阵的做法（矩阵要求双层却做成单层）均须用 Global EHS TGM/Double Containment MOC 表单留档，并经现场与 Global EHS 批准。",
    "新气体/混合气若矩阵未收录，现场须联系 Global EHS 与 PSM 联合评估是否需要双层包容。",
]
DC_FLOW = [
    {"step": 1, "node": "起点：介质为气体或蒸气（Gas/Vapor）", "yes": "转第 2 步", "no": "按液体化学品规则（§6.5）另行判定"},
    {"step": 2, "node": "属 TGO Class I（剧毒）？", "yes": "转第 5 步（判伴热）", "no": "转第 3 步"},
    {"step": 3, "node": "属 TGO Class II（毒性）？", "yes": "转第 4 步", "no": "**单层足够**（不需双层）"},
    {"step": 4, "node": "该气体对主管路材质具腐蚀性？", "yes": "转第 5 步（判伴热）", "no": "**单层足够**（不需双层）"},
    {"step": 5, "node": "该管路需要伴热？", "yes": "转第 6 步（判替代方案）", "no": "**双层包容（必做）**"},
    {"step": 6, "node": "有可行的替代伴热管理方案（Effective alternate heat trace mgmt.）？", "yes": "转第 7 步", "no": "**双层包容（必做）**"},
    {"step": 7, "node": "能否满足三条替代要求（单卷 316L EP 预置伴热／焊点与伴热带接头只在源-箱-端三处／吹扫与钝化）？", "yes": "**单层包容可接受**", "no": "**双层包容（必做）**"},
]
DC_FLOW_NOTE = ("上表由 Appendix 1「Double Containment Selection Process Flowchart」（Figure 3）逐节点转写。"
                "判定顺序为：先分 Class I / Class II（Class II 再判腐蚀性），再判是否需要伴热，"
                "最后由「替代伴热方案是否可行」与「三条替代要求是否满足」两级兜底——任一级不过即回到双层包容。"
                "注意原图两个易混节点：`Effective alternate heat trace mgmt.` 判的是**有无可行的替代伴热管理方式**，"
                "`Fulfill alternative requirements` 判的是**附录三条替代要求是否真的做到**，两者不可合并。")

DC_LINE = [
    "内外管均须**连续焊接**，且两端须终止于排风箱体内（气柜或 VMB）。",
    "内外管之间的环隙（annulus）须为**真空**或充**惰性气体**。",
    "须配置合适的泄漏侦测与报警系统，可采用压力传感器或气体侦测器。",
    "安装细节须依 GFTT 标准执行；报警一经触发，现场须**立即到场**处置泄漏。",
]
DC_HEAT_TRACE = {
    "principle": "需伴热防冷凝的气体管路仍适用双层包容要求；但考虑双层管加伴热的施工难度，在同时满足下列三条替代要求时，**单层包容+伴热可被接受**。该例外**不适用于非伴热管路**。",
    "items": [
        "须使用**单卷 316L 电抛光（EP）管并预置伴热带**：单卷可避免焊接质量不良与坏焊点；预置伴热带可防止磕碰、振动与磨损造成的损伤，并具明显线别识别，避免拆装时误切。",
        "焊点与伴热带接头只允许设在**源头（气柜）、排风气体箱（VMB）、使用端（机台 gas box）**三处；**源到机台之间不得有任何焊点或伴热带接头**。",
        "管路安装须做吹扫与钝化（气体专项吹扫/钝化要求依 GFTT 相关标准或洽 GFTT）。",
    ],
    "ref": "§8.2.3",
}

DC_LIQUID = [
    {
        "class": "不锈钢管路输送的 TMA / HCD / TiCl4",
        "chemicals": "TMA（三甲基铝）、HCD（六氯乙硅烷）、TiCl4（四氯化钛）",
        "requirement": "要求双层包容；内外管环隙须为真空或充惰性气体",
        "ref": "§8.2.4",
    },
    {
        "class": "聚合物（PFA）永久管路输送的酸、碱、TMAH 等",
        "chemicals": "酸性、碱性药液、TMAH 等",
        "requirement": "要求双层包容；**外层为 PVC 材质、须透明**，并须有适当机构以侦测主管路泄漏",
        "ref": "§8.2.4",
    },
    {
        "class": "聚合物（PFA）永久管路输送的腐蚀性溶剂",
        "chemicals": "PK-HUZ、SST-A47 等",
        "requirement": "要求双层包容；**外层必须为 SS304 材质**；主/次包容的泄漏侦测细节依 GFTT 标准或洽 GFTT",
        "ref": "§8.2.4",
    },
]
DC_NOTES = [
    "同一化学品可能同时以气态与液态供应时，只要任一状态判定需双层包容，则**两种供应系统都须做**。",
    "本更新前已投运的气体与化学品系统不强制改造；**所有新建与改造案必须遵循**。",
    "二次包容（SC）定义上即要求「存在机械接头」的场合必须设置；泵的出厂一次包覆/外皮（Figure 1）不视为泵的二次箱体，真空泵是否加排风二次箱体由现场评估决定。",
]

# ---------------- 5. 最低文档与维护（§8.1.11） ----------------
MIN_DOC = [
    "侦测浓度等级（Detection level）",
    "侦测点位置（Location of detection points）",
    "被监测气体或化学品清单（Monitored gases / chemicals）",
    "触发限值（Trigger limits）",
    "触发后动作（Triggered actions）",
    "所用侦测系统型式（Type of system）",
]
MIN_DOC_MAINT = "现场须按厂家/供应商规范或公认良好工程实践，对 TGM 系统实施周期性检查、测试与保养（ITM）。"

# ---------------- 6. 与仓库既有资料的对接与差异 ----------------
GAPS = [
    {
        "item": "报警层级：三级 → 缺第四级「自动切断」与 IDLH 封顶",
        "repo": "docs/gas-leak-detector-selection.md §5.1 对 28 种毒性气体给出 prealarm 0.5× / High 1× / HH 撤离 2×，仅三级，无联锁切断点",
        "std": "本标准除 0.5×TLV（调查）与 1×TLV（撤离）外，另要求自动切断 = min(5×TLV, 0.5×IDLH)；环境式侦测器在 1×TLV 切断",
        "action": "在既有三级之上补「切断级」列：按 min(5×TLV, 0.5×IDLH) 逐气算值，并与 HH 撤离点比序；同时标注环境点与柜内点两套切断逻辑",
    },
    {
        "item": "撤离点口径：2×TWA vs 1×TLV",
        "repo": "以 2× 接触限值作 HH 撤离，比标准更严",
        "std": "撤离级底线为 1×TLV，各现场可更严",
        "action": "更严可接受（§2 允许）；但须同时校验是否低于 0.5×IDLH，否则撤离点本身已进入 IDLH 半区，应改按 IDLH 反推",
    },
    {
        "item": "接触限值取用口径：排除 STEL / Ceiling",
        "repo": "§5.1 裁决第 6 条明确 ceiling/STEL 不纳入 0.5×/1×/2× 计算，理由是 ppb 级不可达",
        "std": "Rev 5 起删除「取最低 TLV」表述，**允许使用 STEL 或 C 值**代替 TWA；替换 PEL/REL 须走 MOC",
        "action": "维持现裁决（可达性理由成立），但须补充：当气体仅有 ceiling 值（如 BF3、HCl）时，按本标准视为合规替代，并在表内注明取值来源与 MOC 依据",
    },
    {
        "item": "可燃气体探测能力：5% LEL 与 10% LEL 并存",
        "repo": "按 25%/50% LEL 设报警与联锁，未规定探测下限",
        "std": "§8.1.4 要求 5% LEL，§8.1.10 要求 10% LEL（原文内部不一致）",
        "action": "选型按 5% LEL 取严；并在选型表注明「以 §8.1.4 为准，§8.1.10 为宽口径」",
    },
    {
        "item": "双层包容：仓库此前无此标准",
        "repo": "docs/ 下无双层包容条款，仅尾气处理有「酸碱不相容须分路」等分路要求",
        "std": "§8.2 全套：Class I 必做、Class II 腐蚀才做、管路配置、伴热例外、液体化学品三类材质分层",
        "action": "本文补齐为常设标准；后续配管/阀箱/尾气设计须同步引用本文 §6",
    },
    {
        "item": "逐气结论缺两份内部矩阵",
        "repo": "无 TGM Matrix / Double Containment Matrix 原文",
        "std": "逐气要求分别由 Global EHS Toxic and Flammable Gas Monitoring Matrix 与 Global EHS Double Containment Matrix 规定；偏离须 MOC",
        "action": "本文只能给判据与流程，不能给逐气结论。取得矩阵后按气体建表并入 data/，与现有 50 气体矩阵并联",
    },
    {
        "item": "液体化学品挥发性纳入侦测的接口",
        "repo": "docs/gas-cabinet-tailgas-treatment.md 只在尾气侧讨论药剂；docs/pcm-low-pressure-supply-architecture.md 讨论低压供气架构，未涉及液体侦测",
        "std": "§8.1.1：挥发性液体化学品若蒸气达到判据，须做气体侦测",
        "action": "化学品间（49% HF）、PFA/TMAH 供液柜的侦测点，按本文 §4 布点规则与 §6 双层要求一并纳入设计包",
    },
]

# ---------------- 7. 现场查核清单 ----------------
CHECKLIST = [
    {"phase": "分类", "item": "目标气体按 LC50 归入 Class I / Class II，并记录判定所依据的 SDS 或 TGO 数据", "ref": "§4"},
    {"phase": "分类", "item": "目标物料按 NFPA 704 判定是否属 HPM（任一项 3 或 4 级）", "ref": "§4"},
    {"phase": "分类", "item": "可燃气体按 ASTM E 681 数据核对是否满足 ≤13% 可燃或跨度 ≥12 个百分点的定义", "ref": "§4"},
    {"phase": "侦测设计", "item": "HPM 气体且生理预警特性差于 OEL 的，已设连续侦测", "ref": "§8.1.2"},
    {"phase": "侦测设计", "item": "液体化学品蒸气的侦测判定已留档（有无、依据）", "ref": "§8.1.1 / §8.1.2"},
    {"phase": "侦测设计", "item": "惰性气体大量释放可能致 O₂ < 19.5% 的位置已做研究并布点", "ref": "§8.1.2"},
    {"phase": "侦测设计", "item": "后段尾气（abatement）监测已选 1–2 条常用气流作泄漏指示，未逐气铺开", "ref": "§8.1.2"},
    {"phase": "设定", "item": "毒性气体三级设定齐备：0.5×TLV 调查、1×TLV 撤离、min(5×TLV, 0.5×IDLH) 切断", "ref": "§8.1.9"},
    {"phase": "设定", "item": "环境式侦测器的切断点已单独设为 1×TLV", "ref": "§8.1.9"},
    {"phase": "设定", "item": "可燃气体 25% LEL 报警、50% LEL 切断", "ref": "§8.1.10"},
    {"phase": "设定", "item": "O₂ < 19.5% 在区域内与各出入通道外侧同时声光", "ref": "§8.1.2"},
    {"phase": "设定", "item": "探测能力满足 20% TLV-TWA（毒性）与 5% LEL（可燃，取严）", "ref": "§8.1.4"},
    {"phase": "布点", "item": "排风管测点距箱体 ≥3D（理想 6–10D），已核风速不超厂家建议", "ref": "§8.1.6"},
    {"phase": "布点", "item": "多支管汇合系统，侦测器设在支管而非总管", "ref": "§8.1.6"},
    {"phase": "布点", "item": "吹扫排放接入排风处，测点位于接点上游", "ref": "Table 1"},
    {"phase": "布点", "item": "每个 VMB 排风按「每种存在的气体各 1 点」配置", "ref": "Table 1"},
    {"phase": "布点", "item": "环境式测点已写明目的、目标气体与检出后动作", "ref": "Table 1 注"},
    {"phase": "采样", "item": "采样间隔 ≤30 min，管长/管径符合厂家规范，T90 计入总量", "ref": "§8.1.5"},
    {"phase": "联锁", "item": "报警联动三件事齐备：就地声光撤离、上传中控、自动关断气源", "ref": "§8.1.7"},
    {"phase": "联锁", "item": "TGMS 经冗余 PLC 网络上传，报警声与厂内其他报警可区分，门外可见频闪", "ref": "§8.1.8 / §8.1.9"},
    {"phase": "双层包容", "item": "Class I 气体已全部双层；Class II 已逐气判定腐蚀性", "ref": "§8.2.1"},
    {"phase": "双层包容", "item": "内外管连续焊接、两端终止于气柜/VMB，环隙为真空或惰气", "ref": "§8.2.2"},
    {"phase": "双层包容", "item": "环隙泄漏侦测（压力传感器或气体侦测器）+ 报警 + 到场程序已建立", "ref": "§8.2.2"},
    {"phase": "双层包容", "item": "伴热单层例外已满足三条替代要求，且非伴热管路未套用该例外", "ref": "§8.2.3"},
    {"phase": "双层包容", "item": "液体化学品按三类分层：SS+真空/惰气、PFA+PVC 透明、腐蚀性溶剂 PFA+SS304", "ref": "§8.2.4"},
    {"phase": "双层包容", "item": "同一化学品气液双态供应的，两套系统都做了双层", "ref": "§8.2.4 注"},
    {"phase": "变更", "item": "任何偏离 TGM / DC 矩阵的做法已用 MOC 表单留档并获现场与 Global EHS 批准", "ref": "§8.1.2 / §8.2.1"},
    {"phase": "变更", "item": "新建/改造案按本标准执行；既有系统是否追溯已有书面结论", "ref": "§8.1.6 / §8.2.4 注"},
    {"phase": "运维", "item": "现场文档含六项：侦测等级、点位、气体清单、触发限值、触发动作、系统型式", "ref": "§8.1.11"},
    {"phase": "运维", "item": "TGM 系统按厂家/良好工程实践做周期性 ITM，记录可追溯", "ref": "§8.1.11"},
    {"phase": "运维", "item": "ERT 受训、有书面报警响应程序、演练与疏散计划留档", "ref": "§8.1.7"},
]

SOURCES = [
    "Global EHS - Toxic Gas Monitoring and Double Containment Standard，2W4373RQWREN-1568922467-11，Rev.5，2024-04-25，ECN 101164205（Micron Technology, Inc. 内部受控文件）",
    "引用之外部依据：2019 International Fire Code（含 Sec. 916.7 Gas Sampling）、International Building Code、SEMI S10 / S18 / S21、ASTM E 681、ASTM D-323-72、2017 TGO Toxic Gas Ordinance Data Book、OSHA 1910.1200 HazCom",
    "引用之内部依据：Global Facilities - Specialty Gas Distribution System BKMs（09005aef8673b75b）、Global Facilities - I&C - TGMS Standard（A3YRXSD74VDV-57553043-347）、Global EHS Toxic and Flammable Gas Monitoring Matrix（QXVDXQ2RU3MX-814452986-144）、Global EHS Double Containment Matrix（QXVDXQ2RU3MX-814452986-142）、Global PSM - Disilane Exhaust（2W4373RQWREN-1568922467-805）、Global PSM - Implant Exhaust（A3YRXSD74VDV-57553043-47）",
]

# ================= 生成 Markdown =================
L = []
a = L.append

a("# 毒化物质作业标准（固定式气体侦测 TGM + 双层包容 DC）")
a("")
a("> **摘录说明**：本文摘录自 *Global EHS - Toxic Gas Monitoring and Double Containment Standard*"
  "（文件号 `2W4373RQWREN-1568922467-11`，Rev. **5**，2024-04-25，ECN 101164205，共 23 页）。")
a("> 原文件为供应商/业主内部受控文件（Confidential and Proprietary，Internal Use Only），**本文不是受控副本**，")
a("> 只保留与气体、液体化学品工程判据直接相关的条款，并标注原文条号，便于回溯核对。")
a("> 凡本文与原文有出入，以原文及现场 MOC 记录为准。")
a("")

a("## 0. 适用范围与定位")
a("")
a("| 项目 | 内容 |")
a("| --- | --- |")
a("| 适用对象 | 固定式气体侦测系统（监控、检出并以电子方式通报非计划释放）；气体与液体化学品的双层包容 |")
a("| 保护对象 | 员工、承包商、访客与公众，针对**生理预警特性差**的危险气体 |")
a("| 适用厂区 | FE、AT、TD |")
a("| 不适用 | Construction、NMS Level 1–4 |")
a("| 明确排除 | 应急响应用便携式侦测器、受限空间进入、工业卫生采样的完整方法 |")
a("| 严格性叠加 | 地方法规、客户特定要求或风险评估更严时，**从更严者**；符合本标准不等于符合当地法规 |")
a("")
a("本标准同时是「毒化物质作业」的前置判据来源：先按 §1 判物质类别，再按 §2–§5 决定侦测，"
  "按 §6 决定管路包容，最后按 §7 建文档、按 §9 自查。")
a("")

a("## 1. 物质分类判据（决定后续一切要求）")
a("")
a("| 分类 | 判据 | 对工程的含义 | 原文 |")
a("| --- | --- | --- | --- |")
for c in CLASSES:
    a(f"| **{c['name']}**<br>{c['zh']} | {c['criteria']} | {c['impact']} | {c['ref']} |")
a("")
a("**判读要点**：")
a("")
a("1. **Class I 与 Class II 的分界在 LC50 = 200 ppm**，不是按气体「有毒/无毒」的直觉判断。AsH₃、PH₃、B₂H₆ 一类按此必落 Class I；Cl₂、HF、WF₆ 等需按实测 LC50 逐气归级。")
a("2. **Class II 的双层包容不是无条件**——只有「该气体对所输送的主管路材质具腐蚀性」时才要求。这是最容易做错的一处：既不能漏判，也不能一律加层造成过度设计。")
a("3. **可燃判据是双条件「或」**：≤13% 可燃 **或** 可燃范围 ≥12 个百分点。所以 LEL 很低但范围窄的气体也可能落入，反之亦然。")
a("4. 分类结果须落到书面（SDS 或 TGO 数据摘录），不能只在会议里口头确认——MOC 审查时这是第一份要看的证据。")
a("")
a("### 1.1 关键限值术语（设定报警时必须区分的几个词）")
a("")
a("| 术语 | 中文 | 要点 | 原文 |")
a("| --- | --- | --- | --- |")
for t in LIMIT_TERMS:
    a(f"| {t['term']} | {t['zh']} | {t['detail']} | {t['ref']} |")
a("")

a("## 2. 何时必须连续监测（§8.1.2）")
a("")
a("触发连续侦测的三类情形：")
a("")
a("1. **HPM 气体，且其生理预警特性高于（差于）可接受的 OEL** —— 依 IFC / IBC，此时必须设连续气体侦测系统。")
a("2. **可燃气体** —— 一律要求连续侦测。")
a("3. **挥发性液体化学品** —— 因挥发度与高蒸气压而产生关注蒸气的，若其蒸气达到上述判据，同样要做气体侦测。")
a("")
a("另外两类需要评估的：")
a("")
a("- **惰性/置换氧气体**（N₂、He、Ar 等）无味、无有效预警特性。当大量释放可能冲垮区域通风、使氧浓度低于 **19.5%** 时，应做研究定位这些位置并设区域侦测（设在呼吸带高度或按气体密度确定的高度）。")
a("- **后段尾气处理设备（abatement）** 的监测：原文明确「**没有唯一最佳做法**」，因为工艺气体在尾气端可能已被反应掉、副产物也未必已知。允许现场选最贴合现有能力、最可能在泄漏时给出信号的方案；**不要求逐气采样**，取 1–2 条常态流动的工艺气或副产物即可，目的是「探到漏」而不是「定性是什么气」。")
a("")
a("> **变更红线**：2022 年 4 月后，任何偏离 TGM 矩阵的做法（气体侦测型式除外）都必须用 Global EHS TGM/Double Containment MOC 表单留档，并经现场与 Global EHS 批准。")
a("")

a("## 3. 报警与联锁设定（§8.1.4 / §8.1.9 / §8.1.10）")
a("")
a("### 3.1 毒性气体：三级设定，第三级是「切断」不是「再报警」")
a("")
a("| 层级 | 设定值 | 触发后动作 | 原文 |")
a("| --- | --- | --- | --- |")
for x in ALARM_TOXIC:
    a(f"| {x['level']} | {x['setting']} | {x['action']} | {x['ref']} |")
a("")
a("**这一条最常被漏掉**：多数现场做到「0.5× 预警 / 1× 撤离」就停了，但标准还要求一个独立的**自动切断点 = min(5×TLV, 0.5×IDLH)**。取小值意味着：TLV 高、IDLH 低的气体（如靠窒息/急性效应致害的）会被 IDLH 卡住，而不是被 5×TLV 放得太宽。")
a("")
a("### 3.2 可燃气体")
a("")
a("| 层级 | 设定值 | 动作 | 原文 |")
a("| --- | --- | --- | --- |")
for x in ALARM_FLAMMABLE:
    a(f"| {x['level']} | {x['setting']} | {x['action']} | {x['ref']} |")
a("")
a("### 3.3 缺氧保护")
a("")
a(f"| 设定 | 动作 | 原文 |")
a(f"| --- | --- | --- |")
a(f"| {ALARM_OXYGEN['setting']} | {ALARM_OXYGEN['action']} | {ALARM_OXYGEN['ref']} |")
a("")
a("### 3.4 探测能力（仪器灵敏度底线）")
a("")
a("| 对象 | 要求 | 原文 |")
a("| --- | --- | --- |")
for d in DETECT_CAPABILITY["items"]:
    a(f"| {d['case']} | {d['requirement']} | {d['ref']} |")
a("")
a(f"> ⚠ **原文内部不一致（须知会）**：{DETECT_CAPABILITY['conflict']}")
a("")
a("### 3.5 采样时间")
a("")
a(f"- {SAMPLING['interval']}")
a(f"- {SAMPLING['basis']}")
a(f"- 原文：{SAMPLING['ref']}")
a("")

a("## 4. 监测点位置（§8.1.6 + Table 1）")
a("")
a("### 4.1 通则")
a("")
for r in MONITOR_POINTS_GENERAL:
    a(f"- {r}")
a("")
a("### 4.2 分工艺布点指引（Table 1）")
a("")
a("| 工艺 / 设备 | 布点策略 | 原文 |")
for p in MONITOR_POINTS_PROCESS:
    a(f"| **{p['process']}** | {p['strategy']} | {p['ref']} |")
a("")
a("### 4.3 环境式（ambient）监测的四条前提")
a("")
for n in MONITOR_POINTS_NOTES:
    a(f"- {n}")
a("")

a("## 5. 反应机制与通信（§8.1.7–§8.1.9）")
a("")
a("反应方式可依「" + "、".join(REACTION["variables"]) + "」调整，但**最低能力**必须包含：")
a("")
for m in REACTION["minimum"]:
    a(f"1. {m}")
a("")
a("组织面：")
a("")
for o in REACTION["org"]:
    a(f"- {o}")
a("")
a("通信与声光：")
a("")
for c in COMMS["rules"]:
    a(f"- {c}")
a(f"- 原文：{COMMS['ref']}")
a("")

a("## 6. 双层包容（Double Containment，§8.2）")
a("")
a("### 6.1 判据")
a("")
for c in DC_CRITERIA:
    a(f"- {c}")
a("")
a("### 6.2 选型决策流程（Appendix 1 / Figure 3 转写）")
a("")
a("```text")
a("Gas / Vapor")
a("├─ TGO Class I ?")
a("│   ├─ Yes ──────────────────────────────▶ 判「需要伴热吗」（见下）")
a("│   └─ No")
a("│       └─ TGO Class II ?")
a("│           ├─ No ───────────────────────▶ 单层足够（不需双层）")
a("│           └─ Yes")
a("│               └─ 气体对主管路腐蚀 ?")
a("│                   ├─ No ───────────────▶ 单层足够（不需双层）")
a("│                   └─ Yes ──────────────▶ 判「需要伴热吗」（见下）")
a("│")
a("└─ 判「需要伴热吗」（Heat Trace ?）")
a("    ├─ No ─────────────────────────────▶ ★ 双层包容（必做）")
a("    └─ Yes")
a("        └─ 有可行的替代伴热管理方案？（Effective alternate heat trace mgmt.）")
a("            ├─ No ─────────────────────▶ ★ 双层包容（必做）")
a("            └─ Yes")
a("                └─ 满足三条替代要求？（Fulfill alternative requirements）")
a("                    ├─ No ─────────────▶ ★ 双层包容（必做）")
a("                    └─ Yes ────────────▶ 单层包容可接受")
a("```")
a("")
a(DC_FLOW_NOTE)
a("")
a("| 节点 | 判断 | 是 | 否 |")
a("| --- | --- | --- | --- |")
for f in DC_FLOW:
    a(f"| {f['step']} | {f['node']} | {f['yes']} | {f['no']} |")
a("")
a("### 6.3 管路配置")
a("")
for r in DC_LINE:
    a(f"- {r}")
a("")
a("### 6.4 伴热管路的单层例外（三条必须同时满足）")
a("")
a(f"{DC_HEAT_TRACE['principle']}")
a("")
for i, h in enumerate(DC_HEAT_TRACE["items"], 1):
    a(f"{i}. {h}")
a("")
a("### 6.5 液体化学品供应系统（按材质分层）")
a("")
a("| 化学品类 | 举例 | 要求 | 原文 |")
a("| --- | --- | --- | --- |")
for d in DC_LIQUID:
    a(f"| {d['class']} | {d['chemicals']} | {d['requirement']} | {d['ref']} |")
a("")
a("补充：")
a("")
for n in DC_NOTES:
    a(f"- {n}")
a("")

a("## 7. 现场最低文档与维护（§8.1.11）")
a("")
a("现场文档至少须含六项：")
a("")
for i, d in enumerate(MIN_DOC, 1):
    a(f"{i}. {d}")
a("")
a(f"{MIN_DOC_MAINT}")
a("")

a("## 8. 与本仓库既有资料的对接与差异")
a("")
a("| # | 差异 / 冲突项 | 本仓库现状 | 本标准要求 | 处置建议 |")
a("| --- | --- | --- | --- | --- |")
for i, g in enumerate(GAPS, 1):
    a(f"| {i} | {g['item']} | {g['repo']} | {g['std']} | {g['action']} |")
a("")
a("**结论性判断**：")
a("")
a("1. 既有侦测器选型与本文在 **可燃 25%/50% LEL、缺氧 19.5%** 上完全一致，无需改动。")
a("2. 毒性气体的**三级设定口径一致**（0.5×/1×），缺的是第四级「自动切断」与 IDLH 封顶，属**补充**而非返工。")
a("3. 双层包容在仓库中是新内容，本文即为常设条款；后续凡涉及配管、VMB、化学品供液的设计包都应引用 §6。")
a("4. 逐气结论（哪一支气体要哪一级报警、要不要双层）依赖两份内部矩阵，**当前无法给出**；本文只提供判据与流程，这点必须在引用时如实说明，不能用推测值填表。")
a("")

a("## 9. 现场查核清单")
a("")
a("按作业阶段排序，逐项对号，可打印张贴或作为验收附件。")
a("")
a("| 阶段 | 查核项 | 依据 |")
a("| --- | --- | --- |")
for c in CHECKLIST:
    a(f"| {c['phase']} | {c['item']} | {c['ref']} |")
a("")

a("## 10. 资料来源")
a("")
for i, s in enumerate(SOURCES, 1):
    a(f"{i}. {s}")
a("")
a("> 使用限制：本文为条款摘录与工程转写，随原文件改版（每两年至少复审一次）而可能失效；引用时须核对原始文件的版本与 Conformance Date。")

doc_text = "\n".join(L)
os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
with open(os.path.join(ROOT, "docs", "toxic-chem-ops-standard.md"), "w", encoding="utf-8") as f:
    f.write(doc_text)

matrix = {
    "meta": META,
    "substance_classes": CLASSES,
    "limit_terms": LIMIT_TERMS,
    "alarm_setpoints": {
        "toxic": ALARM_TOXIC,
        "flammable": ALARM_FLAMMABLE,
        "oxygen_deficiency": ALARM_OXYGEN,
        "detection_capability": DETECT_CAPABILITY,
        "sampling": SAMPLING,
    },
    "monitoring_points": {
        "general": MONITOR_POINTS_GENERAL,
        "by_process": MONITOR_POINTS_PROCESS,
        "ambient_notes": MONITOR_POINTS_NOTES,
    },
    "reaction": REACTION,
    "communications": COMMS,
    "double_containment": {
        "criteria": DC_CRITERIA,
        "flow": DC_FLOW,
        "flow_note": DC_FLOW_NOTE,
        "line_configuration": DC_LINE,
        "heat_trace_exception": DC_HEAT_TRACE,
        "liquid_supply": DC_LIQUID,
        "notes": DC_NOTES,
    },
    "minimum_documentation": {"items": MIN_DOC, "maintenance": MIN_DOC_MAINT},
    "repo_gap_analysis": GAPS,
    "field_checklist": CHECKLIST,
    "sources": SOURCES,
}
with open(os.path.join(ROOT, "data", "ehs_tgm_dc_standard.json"), "w", encoding="utf-8") as f:
    json.dump(matrix, f, ensure_ascii=False, indent=2)

print("doc lines:", len(doc_text.splitlines()))
print("checklist:", len(CHECKLIST), "| processes:", len(MONITOR_POINTS_PROCESS), "| gaps:", len(GAPS))
print("json keys:", list(matrix.keys()))
