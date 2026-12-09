# -*- coding: utf-8 -*-
"""
LSC（Local Scrubber / 本地废气处理机）厂牌选型矩阵生成器。

数据来源：某厂《LSC selection rule.ppt》（20 页，NX & RD LSC standard，
含 N45-N20 / RD N20 以下 五区机台-厂牌对照表与 Cost-down 案例）。
厂牌身份经公开资料交叉核实（康肯/臺禹/CS Clean/CSK/DAS/Edwards/ECOSYS）。

输出：
  data/lsc_selection_matrix.json   结构化矩阵
  docs/lsc-brand-selection-matrix.md  人读文档

用法：python tools/build_lsc_selection.py
"""
import json
import os
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(ROOT, "data", "lsc_selection_matrix.json")
DOC_PATH = os.path.join(ROOT, "docs", "lsc-brand-selection-matrix.md")

# ---------------------------------------------------------------------------
# 1. 元数据与判据
# ---------------------------------------------------------------------------
META = OrderedDict([
    ("title", "LSC（Local Scrubber）厂牌选型矩阵"),
    ("description", "某晶圆厂 NX & RD LSC selection rule 经验导入，按厂牌/机型给出制程适用矩阵与五区决策规则。"),
    ("source_document", "LSC selection rule.ppt（20 页，NX & RD LSC standard，F12P4/5/6 厂经验）"),
    ("source_path_local", "D:/ericwang/T社全/0610/LSC selection rule.ppt"),
    ("updated", "2026-12-09"),
    ("basis", "原厂 PPT 选型规则 + 厂商公开资料交叉核实厂牌身份"),
    ("disclaimer",
     "本矩阵为单一晶圆厂历史选型经验，非通用强制标准；厂牌中文名依据公开资料核实，"
     "PPT 未明示厂牌者仅按型号标注。实际选型须以本厂 ESH 规范、NTCC 审核、on-site 测试与供应商最新规格书为准。"),
    ("legend", OrderedDict([
        ("V", "选用 / 配置"),
        ("X", "不配置 / 不适用"),
        ("Na", "不适用（N/A）"),
        ("A/B/C", "制程或机台代次（A 为原表标注）"),
    ])),
])

BASICS = OrderedDict([
    ("definition",
     "Local Scrubber（LSC，本地废气处理单元）为独立废气处理设备，采高温、水洗、触媒等方式分解制程有害废气，"
     "是第一级前端废气处理设备，位于机台 Pump 出口与厂务 SEX 风管之间。"),
    ("why_install", [
        "保障员工生命安全与公司资产：有效处理危害性气体",
        "提升产能：降低 SEX 风管阻塞、腐蚀、积水问题，机台不受后端管路影响",
        "降低环境冲击：使排放废气更接近自然空气",
    ]),
    ("qualification", OrderedDict([
        ("authority", "TSMC ESH 规范（原厂 PPT 引用）"),
        ("toxic_outlet", "toxic gas < 1×STEL"),
        ("flammable_outlet", "flammable gas < 1/10 LEL"),
        ("corrosive_outlet", "corrosive gas < 1×STEL 或 LSC DRE > 90%"),
        ("material", "LSC inlet / outlet chamber tank 材质须符合 FM4910"),
        ("audit", "通过 NTCC 审核"),
    ])),
    ("treatment_types", [
        OrderedDict([("key", "电热水洗"), ("flow", "水洗 → 电热 → 水洗"), ("note", "无明火，CR 内仅允许此型；KT-1000FA / IPI-310B / CDO-863 属此类")]),
        OrderedDict([("key", "燃烧水洗"), ("flow", "燃烧 → 水洗"), ("note", "粉体/腐蚀处理强，产生 CO2 与废水；Edwards Atlas、DAS STYRAX/ESCAPE 属此类")]),
        OrderedDict([("key", "电浆水洗"), ("flow", "电浆 → 水洗"), ("note", "低能耗处理 PFC；CSK-PLASMA、KPL-Series、DAS STYRAX(plasma-wet) 属此类")]),
        OrderedDict([("key", "吸附（滤材）"), ("flow", "吸附桶 / 干式滤材"), ("note", "无明火、无水、常温被动式；CS-250、IPI-DS11、Edwards GRC 属此类")]),
    ]),
    ("area_categories", ["EPI/MOCVD", "CVD/PVD", "DIFF", "IMP", "ETCH"]),
])

# ---------------------------------------------------------------------------
# 2. 厂牌主档（厂牌身份 = PPT 型号代码 → 公开资料核实）
# ---------------------------------------------------------------------------
VENDORS = [
    OrderedDict([
        ("code", "KT"), ("brand", "Kanken Techno 康肯（日本 / 台湾康肯环保设备）"),
        ("models", "KT-1000FA / KT-1000EP / KT-1000HA / KPL-Series"),
        ("principle", "电热式为主；KT-1000HA 为高温型（NF3/C2F6/C3F8，>1100℃），KPL 为电浆式"),
        ("ppt_role", "CVD/PVD/DIFF/ETCH 主力；H2-EPI 大流量专用机型 KT-1000EP；KT-1000FA 单一机台 H2 ≤ 10 slm"),
        ("verified", "是"),
        ("source", "https://www.kanken-techno.co.jp/ ；https://tw66.com.tw/ORG/140535.html"),
    ]),
    OrderedDict([
        ("code", "IPI"), ("brand", "臺禹科機 Integrated Plasma Inc.（台湾）"),
        ("models", "IPI-310A / IPI-310B / IPI-DS11（对应 SGA-310 湿-热-湿、DS-11 干式）"),
        ("principle", "湿-热-湿 / 干式吸附 / 燃烧水洗 / 电浆 / PFC 触媒"),
        ("ppt_role", "DIFF 主力（IPI-310B）；离子注入 IPI-DS11 干式；常作第二来源"),
        ("verified", "是"),
        ("source", "http://www.ipi-tbc.com.tw/about.php"),
    ]),
    OrderedDict([
        ("code", "CS"), ("brand", "CS CLEAN SOLUTIONS（德国，干式吸附领导厂）"),
        ("models", "CS-250 / CS-195DC（CLEANSORB 干式滤材系列）"),
        ("principle", "常温干式化学吸附（granulate chemisorption），被动式、无燃料/水/电力"),
        ("ppt_role", "PPT 第 19 页明确称「CS-250 吸附式 LSC」，取代佳霖 O3 destruct；NiSiX Sputter 主力"),
        ("verified", "是"),
        ("source", "https://www.csclean.com/ ；https://www.cscleansolutions-usa.com/technology/"),
    ]),
    OrderedDict([
        ("code", "CSK"), ("brand", "CSK Inc.（韩国，2016 并入 Atlas Copco；台湾莘湜科技）"),
        ("models", "CSK-PLASMA / CSK-HESTIA / CSK-Hestia-s / CSK-Hestia-T / CSK-COSMOS"),
        ("principle", "电浆水洗 / 燃烧水洗 / 干式吸附（催化化学吸附剂）"),
        ("ppt_role", "ETCH 主力（CSK-PLASMA）；EUV（CSK-COSMOS）；III-V MOCVD（CSK-HESTIA）；CR 内替代方案"),
        ("verified", "是"),
        ("source", "https://expo.semi.org/korea2026/...BoothID=663528 ；https://www.chinatimes.com/newspapers/20180629000556-260210"),
    ]),
    OrderedDict([
        ("code", "DAS"), ("brand", "DAS Environmental Expert（德国戴思环保）"),
        ("models", "DAS DUO / DAS DUE / DAS STYRAX / DAS AQUABATE / DAS SALIX / DAS LARCH"),
        ("principle", "燃烧水洗 / 电浆水洗 / 湿式洗涤 / 静电集尘"),
        ("ppt_role", "EPI（AQUABATE）、ETCH/CVD（STYRAX）、湿式制程（SALIX）；Cost-down 案例由 Edwards Helios 改 DAS STYRAX"),
        ("verified", "是"),
        ("source", "https://www.das-ee.com/zh-hant/waste-gas-treatment/products-overview"),
    ]),
    OrderedDict([
        ("code", "EDWARDS"), ("brand", "Edwards Vacuum（Atlas Copco 集团，英国）"),
        ("models", "EDWARDS-Atlas / Atlas Helios / Atlas TCS / TPU / Kronis / Etch / GRC 干式 / PCS"),
        ("principle", "内燃式燃烧（Alzeta 燃烧器）；GRC 为干式热床吸附；Helios 专用于高流量 H2 EPI/MOCVD"),
        ("ppt_role", "TiN Hard Mask、Metal Etch、EPI/Batch EPI；DRE：NF3>99%、F2>99%、CF4>90%，流量至 1200 slm"),
        ("verified", "是"),
        ("source", "https://www.edwardsvacuum.com/zh-cn/semiconductor/our-products/abatement/atlas"),
    ]),
    OrderedDict([
        ("code", "CDO"), ("brand", "ECOSYS / ATMI CDO（Controlled Decomposition Oxidation）"),
        ("models", "CDO-863 / CDO-859 / CDO-368"),
        ("principle", "受控分解氧化 + 水洗（电阻加热反应段），无燃料、无有毒试剂；FM4910 油箱"),
        ("ppt_role", "Poly / TiN Nitride / SOD curing 等 DIFF 段；CDO-863 专处理 F2 腔体清洗废气"),
        ("verified", "是"),
        ("source", "http://www.shhuihong.net/cpxq?product_id=185 ；US Customs NY J84466"),
    ]),
    OrderedDict([
        ("code", "GDO"), ("brand", "GDO 1886-ST（PPT 标注，厂牌未公开核实）"),
        ("models", "GDO 1886-ST"),
        ("principle", "未公开核实；按 PPT 与 IPI-310B 并列用于 SiN/ALD SiN 判断为湿式/电热类"),
        ("ppt_role", "TEL Indy SiN/ALD SiN 的第二或并列机型"),
        ("verified", "否"),
        ("source", "仅 PPT 第 11 页"),
    ]),
    OrderedDict([
        ("code", "佳霖"), ("brand", "佳霖科技（O3 destruct，PPT 标注）"),
        ("models", "佳霖 O3 destruct"),
        ("principle", "O3 分解装置（非标准 LSC）"),
        ("ppt_role", "F12P4/5/6 CVD 既有 O3 destruct，因安全机制不符 300mm 需求且运行成本过高，CS-250 替换"),
        ("verified", "部分"),
        ("source", "仅 PPT 第 19 页"),
    ]),
]

# ---------------------------------------------------------------------------
# 3. 厂牌 × 机型 × 制程 选型矩阵（PPT 五区决策规则提炼）
# ---------------------------------------------------------------------------
BRAND_MODEL_MATRIX = [
    OrderedDict([
        ("brand_code", "KT"), ("model", "KT-1000FA"), ("principle", "电热水洗"),
        ("process_fit", "Hi-k metal gate、ALD-TiN、Cu Barrier/Seed、SiCoNi、Metal Sputter CVD、SiC/DDSiN、OD poly PF/W-plug、spacer OX/HDP/PSG、ELK、TEOS/SiC/SiOC/SiGe、Anneal/DPN、Oxide Wet Etch"),
        ("areas", "CVD/PVD、DIFF、IMP（退火）、ETCH（湿式）"),
        ("gas_fit", "SiH4、SiH2Cl2、WF6、PH3、4MS；一般 CVD/薄膜毒性气体"),
        ("constraints", "单一机台 H2 ≤ 10 slm；CR 内可用；无明火、较吸附式省耗材、无燃烧式 CO2 问题"),
        ("ppt_ref", "页 3/6/7/8/11/12/13"),
    ]),
    OrderedDict([
        ("brand_code", "KT"), ("model", "KT-1000EP"), ("principle", "电热式（大流量 H2 EPI 型）"),
        ("process_fit", "SiGe EPI（AMAT / ASM）、HK Cluster、ms anneal 等大流量 H2 制程"),
        ("areas", "EPI/MOCVD、CVD/PVD、DIFF"),
        ("gas_fit", "H2 > 40 slm（EPI）、H2 > 10 slm（CVD/DIFF）"),
        ("constraints", "依 rule 判断是否需防回火 heating jacket 与 HOT N2"),
        ("ppt_ref", "页 6/7/8/13/16"),
    ]),
    OrderedDict([
        ("brand_code", "KT"), ("model", "KT-1000HA"), ("principle", "高温电热（>1100℃）"),
        ("process_fit", "NF3、C2F6、C3F8 高 GWP 气体腔体清洗"),
        ("areas", "ETCH / CVD 清洗"),
        ("gas_fit", "NF3、C2F6、C3F8"),
        ("constraints", "需高温；成本高于 FA，按 PFC 减排要求选用"),
        ("ppt_ref", "公开资料（PPT 型号表未列，作为 KT 系列补充）"),
    ]),
    OrderedDict([
        ("brand_code", "KT"), ("model", "KPL-Series"), ("principle", "电浆"),
        ("process_fit", "CF4、SF6、PFC 高温分解需求"),
        ("areas", "ETCH"),
        ("gas_fit", "CF4、SF6、PFCs"),
        ("constraints", "电浆式，作为非燃烧式选项"),
        ("ppt_ref", "公开资料（KT 系列补充）"),
    ]),
    OrderedDict([
        ("brand_code", "IPI"), ("model", "IPI-310A / IPI-310B"), ("principle", "湿-热-湿"),
        ("process_fit", "SiN/ALD SiN、Poly、SiN/Nitride/TEOS、SiCN/SiRN、SiN/ALD SiN；第二来源"),
        ("areas", "DIFF 主力、CVD/PVD 第二来源"),
        ("gas_fit", "一般毒性/腐蚀性制程尾气"),
        ("constraints", "DIFF 单一机台 H2 ≤ 10 slm；与 KT-1000FA 并用"),
        ("ppt_ref", "页 8/11/12/15"),
    ]),
    OrderedDict([
        ("brand_code", "IPI"), ("model", "IPI-DS11"), ("principle", "干式吸附"),
        ("process_fit", "NiSiX Sputter、High/Middle current implant、Cluster/Cryo implanter"),
        ("areas", "IMP、CVD/PVD（第二来源）"),
        ("gas_fit", "离子注入剧毒氢化物、金属前驱物"),
        ("constraints", "干式滤材，需穿透管理"),
        ("ppt_ref", "页 11/12/15"),
    ]),
    OrderedDict([
        ("brand_code", "CS"), ("model", "CS-250 / CS-195DC"), ("principle", "常温干式化学吸附"),
        ("process_fit", "NiSiX Sputter、O3 destruct 替换、ms anneal（CS-195DC）"),
        ("areas", "CVD/PVD、CVD O3 处理"),
        ("gas_fit", "PH3、AsH3、SiH4 等剧毒/自燃；O3"),
        ("constraints", "无明火、无水、无废水；饱和即换、废介质按危废；PPT 案例 10 年省 NT$1,488,070（15 set）"),
        ("ppt_ref", "页 11/16/19"),
    ]),
    OrderedDict([
        ("brand_code", "CSK"), ("model", "CSK-PLASMA"), ("principle", "电浆水洗"),
        ("process_fit", "Metal、STI/Recess/Bevel、PR ETCH、Contact/Trench/Via、Poly/Trench、FinFET PORM、PR Asher"),
        ("areas", "ETCH 主力；CR 内安装时的电热式替代"),
        ("gas_fit", "含氟蚀刻气体（CF4、SF6、高流量 PFC）"),
        ("constraints", "有 PFC 或装于 CR 内 → 仅选用非燃烧式 LSC；fire arrest（防回火）多配 V"),
        ("ppt_ref", "页 10/11/13/14"),
    ]),
    OrderedDict([
        ("brand_code", "CSK"), ("model", "CSK-HESTIA / -s / -T"), ("principle", "燃烧水洗 / 干式吸附（依配置）"),
        ("process_fit", "III-V Semiconductor Epitaxy（Aixtron）、GaN on Si、NSD SiCP Epi"),
        ("areas", "MOCVD / EPI / RD ROOM"),
        ("gas_fit", "III-V 族前驱物（AsH3、PH3 等）"),
        ("constraints", "III-V gas 且超危害标准 → Pump outlet 串接吸附式 LSC"),
        ("ppt_ref", "页 13/14/16"),
    ]),
    OrderedDict([
        ("brand_code", "CSK"), ("model", "CSK-COSMOS"), ("principle", "电浆/复合式"),
        ("process_fit", "EUV NXE3100（ASM）"),
        ("areas", "EUV"),
        ("gas_fit", "EUV 制程特殊尾气"),
        ("constraints", "PPT 仅列 P45 LSC(N20) 一格"),
        ("ppt_ref", "页 13"),
    ]),
    OrderedDict([
        ("brand_code", "DAS"), ("model", "DAS DUO / DAS DUE"), ("principle", "燃烧水洗（ESCAPE DUO，双反应器备用）"),
        ("process_fit", "通用 POU；与 STYRAX 组合用于 EPI Cost-down"),
        ("areas", "EPI、ETCH、CVD"),
        ("gas_fit", "多种半导体制程废气"),
        ("constraints", "双反应器可达 >99% 运行时间；闭环低耗水"),
        ("ppt_ref", "页 14/18"),
    ]),
    OrderedDict([
        ("brand_code", "DAS"), ("model", "DAS STYRAX / STRYAX"), ("principle", "燃烧水洗或电浆水洗（可选）"),
        ("process_fit", "SiGe/Si epi、Dual ACP EPI（取代 Edwards Helios）、Metal/STI Etch"),
        ("areas", "EPI、ETCH、CVD"),
        ("gas_fit", "PFC 减排要求；EPI 高流量"),
        ("constraints", "Cost-down 案例：4 set Edwards Helios → 2× STYRAX + DUO，省 3.6 m²、10 年省 NT$62,423,035"),
        ("ppt_ref", "页 13/14/17/18"),
    ]),
    OrderedDict([
        ("brand_code", "DAS"), ("model", "DAS AQUABATE / AQUAbate"), ("principle", "湿式洗涤"),
        ("process_fit", "SiGe/Si epi（ASM Epsilon 3200）"),
        ("areas", "EPI"),
        ("gas_fit", "磊晶/CVD 水溶性尾气"),
        ("constraints", "N28 代次替换 KT-1000EP"),
        ("ppt_ref", "页 13/14"),
    ]),
    OrderedDict([
        ("brand_code", "DAS"), ("model", "DAS SALIX / Salyx"), ("principle", "湿式洗涤"),
        ("process_fit", "N14 FinFET wet clean surface prep（DNS SU3200）"),
        ("areas", "BENCH / 湿式制程"),
        ("gas_fit", "单片湿法清洗废气"),
        ("constraints", "PPT 第 17 页案例：SU-3200 switch box 改湿式 LSC，Tool 省 NT$6,720,000、14.42 m²、5760 CMH"),
        ("ppt_ref", "页 16/17/20"),
    ]),
    OrderedDict([
        ("brand_code", "EDWARDS"), ("model", "EDWARDS-Atlas（TCS/TPU/Etch/Kronis）"), ("principle", "内燃式燃烧水洗"),
        ("process_fit", "TiN Hard Mask、Metal Etch、Si Recess Etch、FinFET Hard Mask Removal、Batch EPI"),
        ("areas", "CVD/PVD、ETCH、EPI"),
        ("gas_fit", "NF3/F2、PFC（ClF3、C2F6、C3F8）、CF4/SF6"),
        ("constraints", "DRE NF3>99%、F2>99%、CF4>90%；流量至 1200 slm；燃烧式在 CR 内受限"),
        ("ppt_ref", "页 11/13/14/16"),
    ]),
    OrderedDict([
        ("brand_code", "EDWARDS"), ("model", "Atlas Helios"), ("principle", "燃烧式（H2 专用）"),
        ("process_fit", "低压 EPI / MOCVD 高流量 H2 制程"),
        ("areas", "EPI / MOCVD"),
        ("gas_fit", "高流量 H2 + 毒性载气"),
        ("constraints", "Cost-down 案例中被 DAS STYRAX 取代（装机空间与总成本）"),
        ("ppt_ref", "页 17/18 + 公开资料"),
    ]),
    OrderedDict([
        ("brand_code", "CDO"), ("model", "CDO-863 / CDO-368"), ("principle", "受控分解氧化 + 水洗"),
        ("process_fit", "Poly、TiN Nitride、SOD curing（STI fill）"),
        ("areas", "DIFF"),
        ("gas_fit", "F2 腔体清洗（CDO-863 专用）、一般含氟"),
        ("constraints", "无燃料/有毒试剂、FM4910 油箱；Semi S2/CE"),
        ("ppt_ref", "页 12/15 + 公开资料"),
    ]),
    OrderedDict([
        ("brand_code", "GDO"), ("model", "GDO 1886-ST"), ("principle", "未核实（湿式/电热类）"),
        ("process_fit", "SiN/ALD SiN（TEL Indy）"),
        ("areas", "CVD/PVD、DIFF"),
        ("gas_fit", "一般 SiN 制程尾气"),
        ("constraints", "厂牌未公开核实，须向供应商确认 DRE 与 FM4910 材质"),
        ("ppt_ref", "页 11/12"),
    ]),
]

# ---------------------------------------------------------------------------
# 4. 五区决策规则（PPT 页 5-10）
# ---------------------------------------------------------------------------
AREA_RULES = [
    OrderedDict([
        ("area", "EPI/MOCVD"), ("ppt_page", 6),
        ("rules", [
            "是否安装于 CR 内 → 是：CR 内只允许安装电热式 LSC",
            "是否有含 III-V 族 GAS → 是：Pump outlet 需串接吸附式 LSC",
            "H2 flow > 40 slm → 是：需使用大流量 H2 EPI type LSC；否：使用一般 Etch 燃烧式",
            "依现场空间大小及 gas flow 选择适合的 LSC 与台数",
            "NEW TOOL 有 LSC 未曾使用过的 GAS → 请原厂提供该 GAS DRE 评估与使用上限",
            "依 gas 需求确认除 H2 外其余 GAS DRE & flow 皆符合标准",
            "依 rule 选择是否需要防回火 heating jacket / HOT N2",
        ]),
        ("brand_hint", "KT-1000EP（大流量 H2）、DAS AQUABATE / STYRAX + DUO、CSK-HESTIA（III-V）、Edwards Atlas Helios"),
    ]),
    OrderedDict([
        ("area", "CVD/PVD"), ("ppt_page", 7),
        ("rules", [
            "Chamber 含 III-V 族 gas 且超过危害标准 → 是：Pump outlet 需串接吸附式 LSC",
            "H2 flow > 10 slm → 是：使用 KT-1000EP；否：使用 KT-1000FA（单一机台 H2 ≤ 10 slm）",
            "依现场空间及 gas flow 选择 LSC 与台数",
            "NEW TOOL 新 GAS → 原厂提供 DRE 评估及使用上限",
            "依 gas 需求确认除 H2 外其余 GAS DRE & flow 符合标准",
            "依 rule 选择防回火 heating jacket / HOT N2",
        ]),
        ("brand_hint", "KT-1000FA 主力、CS-250（NiSiX）、IPI-310B 第二来源、Edwards Atlas、GDO 1886-ST"),
    ]),
    OrderedDict([
        ("area", "DIFF"), ("ppt_page", 8),
        ("rules", [
            "是否安装于 CR 内 → 否：若无特殊需求将以电热式为主",
            "Chamber 含 III-V 族 gas 且超过危害标准 → 是：Pump outlet 需串接吸附式 LSC",
            "H2 flow > 10 slm → 是：使用 KT-1000EP；否：使用 IPI-310B & KT-1000FA（单一机台 H2 ≤ 10 slm）",
            "NEW TOOL 新 GAS → 原厂提供 DRE 评估及使用上限",
            "依 gas 需求确认除 H2 外其余 GAS DRE & flow 符合标准",
            "依 rule 选择防回火 heating jacket / HOT N2",
        ]),
        ("brand_hint", "IPI-310B / IPI-310A 主力、CDO-863/368、KT-1000FA/EP、GDO 1886-ST"),
    ]),
    OrderedDict([
        ("area", "IMP"), ("ppt_page", 9),
        ("rules", [
            "Tool 是否使用燃烧性 gas → 否：依 GAS 需求选适合 LSC 并安装在 DRY LSC 前端",
            "是否在 CR 内安装 → 是：依燃烧性 GAS 种类及用量选适合的电热式 LSC，安装在 DRY LSC 前端",
            "依现场空间及 gas flow 选择 LSC 与台数",
            "NEW TOOL 新 GAS → 原厂提供 DRE 评估及使用上限",
            "依 gas 需求确认除 H2 外其余 GAS DRE & flow 符合标准",
            "依 rule 选择防回火 heating jacket / HOT N2",
        ]),
        ("brand_hint", "IPI-DS11（干式）、CS-250、Edwards Atlas、KT-1000FA + CS-250 组合"),
    ]),
    OrderedDict([
        ("area", "ETCH"), ("ppt_page", 10),
        ("rules", [
            "是否有 PFC's gas → 是：只能选用非燃烧式 LSC；否：可依 TOOL GAS 评估其他非燃烧式 LSC 是否适合",
            "是否安装于 CR 内 → 是：只能选用非燃烧式 LSC",
            "Chamber 含 III-V 族 gas 且超过危害标准 → 是：Pump outlet 需串接吸附式 LSC",
            "否（一般情形）：使用一般 Etch 燃烧式",
            "依现场空间及 gas flow 选择 LSC 与台数",
            "NEW TOOL 新 GAS → 原厂提供 DRE 评估及使用上限",
            "依 gas 需求确认除 H2 外其余 GAS DRE & flow 符合标准",
            "依 rule 选择防回火 heating jacket / HOT N2",
        ]),
        ("brand_hint", "CSK-PLASMA 主力、DAS STYRAX、Edwards Atlas Etch、KT-1000HA/KPL（PFC）、一般 Etch 燃烧式"),
    ]),
]

# ---------------------------------------------------------------------------
# 5. 制程-机台-厂牌对照（PPT 页 11-16，压缩为核心字段）
# 列：module, process, tool, lsc_primary(n40/45 或 RD), lsc_alt, in_cr, heat_jacket, fire_arrest, hot_n2
# ---------------------------------------------------------------------------
N45_N20_TABLES = [
    OrderedDict([
        ("generation", "N45-N20"), ("scope", "PVD / CVD"), ("ppt_page", 11),
        ("columns", ["module", "process", "tool_type", "LSC(N40/45)", "LSC(N28)", "P45(N20)", "P6(N20)", "second_source", "in_CR", "heating_jacket", "fire_arrest", "hot_N2"]),
        ("rows", [
            ["PVD", "Hi-k metal gate", "ASM", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "KT-1000FA", "X", "V", "X"],
            ["PVD", "ALD-TiN", "AMAT Endura/Encore II", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "Na", "V", "V", "X"],
            ["PVD", "Cu Barrier/Seed", "AMAT Endura/Hitachi", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "Na", "X", "V", "X"],
            ["PVD", "SiCoNi", "AMAT Endura", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "Na", "V", "V", "X"],
            ["PVD", "NiSiX Sputter", "AMAT Endura", "CS-250", "CS-250", "CS-250", "CS-250", "IPI-DS11", "Na", "V", "V", "X"],
            ["PVD", "Metal Sputter CVD", "AMAT Endura", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "Na", "X", "V", "X"],
            ["PVD", "TiN Hard Mask", "TEL Trias", "NA", "NA", "EDWARDS-Atlas", "EDWARDS-Atlas", "NA", "CSK-PLASMA", "V", "V", "X"],
            ["CVD", "SiC/DDSiN/UV_SEL/APF/PRO/SiON/OD poly/W-plug", "AMAT Producer", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "Na", "V", "V", "X"],
            ["CVD", "spacer OX/HDP/PSG", "AMAT Producer/ASM", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "Na", "X", "V", "X"],
            ["CVD", "ELK_UV/flow CVD", "AMAT Producer", "KT-1000FA+O3 destruct", "KT-1000FA+O3 destruct", "KT-1000FA+O3 destruct", "KT-1000FA+O3 destruct", "IPI-310B+CS-250", "Na", "V", "V", "X"],
            ["CVD", "ELK_dep/harp/STI_gap", "AMAT Producer", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "Na", "V", "X", "X"],
            ["CVD", "SiC/SiOC", "Novellus Excel", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "Na", "V", "V", "X"],
            ["CVD", "TEOS/SiC/SiOC/SiGe", "Novellus Vector", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "Na", "V", "X", "X"],
            ["CVD", "SiN/ALD SiN", "TEL Indy", "NA", "IPI-310A/B", "IPI-310B", "GDO 1886-ST", "GDO 1886-ST", "Na", "V", "X", "V"],
        ]),
    ]),
    OrderedDict([
        ("generation", "N45-N20"), ("scope", "DIFF / IMP"), ("ppt_page", 12),
        ("columns", ["module", "process", "tool_type", "LSC(N40/45)", "LSC(N28)", "P45(N20)", "P6(N20)", "second_source", "in_CR", "heating_jacket", "fire_arrest", "hot_N2"]),
        ("rows", [
            ["DIFF", "SiN/ALD SiN", "TEL Indy", "NA", "IPI-310A/B", "IPI-310B", "GDO 1886-ST", "GDO 1886-ST", "Na", "V", "X", "V"],
            ["DIFF", "Poly", "TEL Formula", "CDO-863", "IPI-310A/B", "IPI-310B", "IPI-310B", "GDO 1886-ST", "Na", "X", "V", "X"],
            ["DIFF", "SiN/Nitride/TEOS", "TEL Formula", "CDO-863", "IPI-310A/B", "IPI-310B", "IPI-310B", "GDO 1886-ST", "Na", "V", "X", "V"],
            ["DIFF", "SiN/HK Seal/Offset Spacer-OX", "HIKE-ALDINNA", "CDO-863", "IPI-310A/B", "IPI-310B", "IPI-310B", "GDO 1886-ST", "Na", "V", "X", "V"],
            ["DIFF", "TiN Nitride", "HIKE", "NA", "IPI-310B", "IPI-310B", "IPI-310B", "GDO 1886-ST", "Na", "V", "X", "V"],
            ["DIFF", "Anneal/DPN/HK Treatment/Gate2 OX/ISSG", "AMAT Centura", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "Na", "X", "V", "X"],
            ["IMP", "High current", "Varian", "CS-250", "CS-250", "CS-250", "CS-250", "IPI-DS11", "Na", "X", "X", "X"],
            ["IMP", "Middle current", "Varian/Axcelis", "CS-250", "CS-250", "CS-250", "CS-250", "IPI-DS11", "Na", "X", "X", "X"],
            ["IMP", "N22 FinFET plasma doping", "VSEA", "NA", "NA", "KT-1000FA+CS-250", "NA", "NA", "Na", "X", "X", "X"],
            ["IMP", "Hi Energy", "Varian/ABiT", "CS-250", "CS-250", "CS-250", "CS-250", "IPI-DS11", "Na", "X", "X", "X"],
        ]),
    ]),
    OrderedDict([
        ("generation", "N45-N20"), ("scope", "ETCH / EPI / MOCVD / EUV"), ("ppt_page", 13),
        ("columns", ["module", "process", "tool_type", "LSC(N40/45)", "LSC(N28)", "P45(N20)", "P6(N20)", "second_source", "in_CR", "heating_jacket", "fire_arrest", "hot_N2"]),
        ("rows", [
            ["ETCH", "Metal", "LAM", "EDWARDS-Atlas", "EDWARDS-Atlas", "EDWARDS-Atlas", "EDWARDS-Atlas", "CSK-HESTIA", "CSK-PLASMA", "V", "V", "X"],
            ["ETCH", "STI/Recess/Bevel/spacer", "LAM", "DAS-DUO", "DAS-DUO", "DAS-DUO", "DAS-DUO", "EDWARDS-Atlas", "CSK-PLASMA", "X", "V", "X"],
            ["ETCH", "PR ETCH", "Mattson/Novellus/AMAT", "DAS-DUO", "DAS-DUO", "DAS-DUO", "DAS-DUO", "CSK-PLASMA", "CSK-PLASMA", "X", "V", "X"],
            ["ETCH", "Contact/Trench/Via", "TEL/Lam", "DAS-DUO", "DAS-DUO", "DAS-DUO", "DAS-DUO", "EDWARDS-Atlas", "CSK-PLASMA", "X", "V", "X"],
            ["ETCH", "Oxide Wet Etch", "TEL Certas", "KT-1000FA", "KT-1000FA", "KT-1000FA", "KT-1000FA", "IPI-310B", "CSK-PLASMA", "V", "V", "X"],
            ["ETCH", "Poly/Trench (High Metal gate)", "HITACHI", "EDWARDS-Atlas", "EDWARDS-Atlas", "EDWARDS-Atlas", "EDWARDS-Atlas", "DAS-DUO", "CSK-PLASMA", "X", "V", "X"],
            ["EPI", "SiGe EPI", "AMAT", "KT-1000EP", "DAS-AQUABATE", "EDWARDS-Helios", "EDWARDS-Helios", "DAS-STRYAX", "KT-1000EP", "X", "V", "X"],
            ["EPI", "SiGe EPI", "ASM", "KT-1000EP", "DAS-AQUABATE", "EDWARDS-Helios", "EDWARDS-Helios", "DAS-STRYAX", "KT-1000EP", "X", "V", "X"],
            ["MOCVD", "III-V Semiconductor Epitaxy", "Aixtron/大陽日酸", "CSK-HESTIA+CS-250", "CSK-HESTIA+CS-250", "CSK-HESTIA+CS-250", "CSK-HESTIA+CS-250", "NA", "Na", "V", "V", "X"],
            ["EUV", "EUV NXE3100", "ASM", "NA", "NA", "CSK-COSMOS", "NA", "NA", "Na", "X", "V", "X"],
        ]),
    ]),
    OrderedDict([
        ("generation", "RD (N20 以下)"), ("scope", "ETCH / EPI / CVD"), ("ppt_page", 14),
        ("columns", ["area", "tool_id", "process", "vendor", "model", "technology", "LSC", "fire_arrest", "heating_jacket", "hot_N2"]),
        ("rows", [
            ["ETCH", "GEGCT1", "FinFET Device", "TEL", "nFusion", "N16", "DAS DUE", "V", "X", "X"],
            ["ETCH", "GEPAL1", "n/p MOS poly removal", "LAM", "Kiyo3X", "N16", "Edwards Atlas", "V", "X", "X"],
            ["ETCH", "HEPAH3", "HK/Metal Gate Etch", "Hitachi", "M-8190XT", "ATRD", "Edwards Atlas", "V", "X", "X"],
            ["ETCH", "HEPOH3", "FinFET PORM Etch", "Hitachi", "M-8190XT", "N16", "CSK-Plasma", "V", "X", "X"],
            ["ETCH", "HEPOL1", "FinFET poly etch", "LAM", "Kiyo3X", "ATRD", "Edwards Atlas", "V", "X", "X"],
            ["ETCH", "HEPOL3", "Si Recess Etch (45nm)", "LAM", "Kiyo3X", "N16", "DAS DUO", "V", "X", "X"],
            ["ETCH", "HESDA1", "FinFET Hard Mask Removal", "AMAT", "PRODUCER", "N16", "Edwards Atlas", "V", "X", "X"],
            ["ETCH", "HESDL5", "FinFET STI/SSD/Spacer Etch", "LAM", "KIYO EX(3C)", "N16", "DAS DUO", "V", "X", "X"],
            ["ETCH", "HESWL3", "FEOL OD/Gate/Spacer/SSD etch", "LAM", "KIYO EX(3C)", "ATRD", "DAS DUO", "V", "X", "X"],
            ["ETCH", "HEPOL4", "CPO/PO/PORM/NSSD/PSSD", "LAM", "KIYO EX(3C)", "ATRD", "CSK-Plasma", "X", "X", "X"],
            ["ETCH", "GESDA3", "FEOL FinFET", "AMAT", "PRODUCER", "N16", "DAS DUO", "V", "X", "X"],
            ["ETCH", "HEPRN1", "PR Asher (w/o CF4)", "Novellus", "Gamma Express", "N16", "CSK-Plasma", "X", "X", "X"],
            ["EPI", "GCEPAA", "NSD SiCP Epi", "AMAT", "Dual Acp", "N16/N14", "CSK-Hestia", "V", "X", "X"],
            ["EPI", "GCEPS4", "SiGe/Si epi", "ASM", "Epsilon 3200", "ATRD", "DAS aquabate", "V", "X", "X"],
            ["EPI", "HCEPK1", "Batch type EPI", "HKE", "EPI", "N16", "Edwards-Atlas", "V", "X", "X"],
            ["EPI", "JCEPA1", "SiGe/Si epi", "AMAT", "Dual Acp", "N16/N14", "Edwards Helios", "V", "X", "X"],
            ["EPI", "JCEPA5", "SiGe/Si epi", "AMAT", "Dual Acp", "N16/N14", "Edwards Helios", "V", "X", "X"],
            ["CVD", "GCSOA2", "N20 M0 low-temp oxide", "AMAT", "PRODUCER GT", "N10", "KT-1000FA", "V", "X", "X"],
            ["CVD", "GDPNAC", "IL and treatment", "AMAT", "DPN", "N16", "KT-1000FA", "V", "X", "X"],
            ["CVD", "GEGCT1", "FinFET Device", "TEL", "nFusion", "N16", "DAS DUE", "V", "X", "X"],
            ["CVD", "HCAPN2", "Pre-treat, Etch/CMP stop layer", "-", "VECTOR EXCEL", "N10", "KT-1000FA", "V", "V", "X"],
            ["CVD", "HCBDA6", "BEOL ELK/UV", "AMAT", "PRODUCER GT", "N16", "KT-1000FA", "X", "V", "X"],
            ["CVD", "HCCOA1", "BEOL Co Cap & Block", "AMAT", "PRODUCER GT", "N16/N10", "KT-1000FA+KT1000EP+IPI-310B+O3 destruct", "V", "X", "X"],
            ["CVD", "HCFLA1", "STI Gap Fill", "AMAT", "Alectrona (2C)", "N16", "KT-1000FA+O3 destruct", "V", "V", "X"],
            ["CVD", "HCFLA2", "N14 ILD0 GF", "AMAT", "FCVD", "N16", "KT-1000FA+O3 destruct", "V", "V", "X"],
            ["CVD", "HCHPA3", "HDP PSG (16nm)", "AMAT", "PRODUCER GT", "N16", "KT-1000FA", "V", "V", "X"],
            ["CVD", "HCSCNB", "BEOL ESL", "Novellus", "VECTOR EXCEL", "N16", "KT-1000FA", "X", "V", "X"],
        ]),
    ]),
    OrderedDict([
        ("generation", "RD (N20 以下)"), ("scope", "IMP / DIFF"), ("ppt_page", 15),
        ("columns", ["area", "tool_id", "process", "vendor", "model", "technology", "LSC", "fire_arrest", "heating_jacket", "hot_N2"]),
        ("rows", [
            ["IMP", "GIHIV1", "Cluster/Cryo implanter", "Varian", "HCS+", "N16/N14", "IPI-DS11", "X", "X", "X"],
            ["IMP", "GIPDV1", "FinFET Device", "Varian", "Plad", "N16", "KT-1000FA+CS-250", "X", "X", "X"],
            ["IMP", "HIHIVA", "High Current Implant", "Varian", "VIISTA HCS", "N16/N14", "CS-250", "X", "X", "X"],
            ["IMP", "HIHIVH", "High Current Implant", "Varian", "VIISTA HCS", "N16/N14", "CS-250", "X", "X", "X"],
            ["IMP", "HIMIS1", "Medium current Imp", "SEN", "M MC3GP", "N16", "CS-250", "X", "X", "X"],
            ["IMP", "JIMIS1", "Medium current Imp", "SEN", "M MC3GP", "N16/N14", "CS-250", "X", "X", "X"],
            ["DIFF", "GDANT1", "Side-wall seal for HK/MG", "TEL", "Indy plus", "ATRD", "IPI-310B", "X", "V", "V"],
            ["DIFF", "GDANT3", "CESL Stress SiN", "TEL", "Indy plus", "N16", "IPI-310B", "X", "V", "V"],
            ["DIFF", "GDANT4", "ALD Spacer for OD/Poly DPT", "TEL", "Indy plus", "N16", "IPI-310B", "X", "V", "V"],
            ["DIFF", "GDDPT1", "Amorphous POLY gate", "TEL", "A-303i", "ATRD", "CDO-368", "V", "X", "X"],
            ["DIFF", "GDPNAC", "IL and treatment", "AMAT", "DPN", "N16", "KT-1000FA", "V", "X", "X"],
            ["DIFF", "GDPOF5", "1D1C a-Si", "TEL", "FORMULA", "N16", "IPI-310B", "V", "X", "X"],
            ["DIFF", "GDPOFA", "DP Poly Core (OD loop)", "TEL", "FORMULA", "N16", "IPI-310B", "V", "X", "X"],
            ["DIFF", "GDSBT1", "SOD curing (STI fill)", "TEL", "Indy plus", "ATRD", "CDO-368", "V", "X", "X"],
            ["DIFF", "GDZRT1", "ALD ZrO2 deposition", "TEL", "Indy plus", "SMDP", "IPI-310B", "V", "V", "V"],
            ["DIFF", "HDANT1", "MSW Spacer SiN", "TEL", "Indy plus", "N16", "IPI-310B", "X", "V", "V"],
            ["DIFF", "HDHTK1", "HTO", "HKE", "Quixace", "ATRD", "IPI-310B", "X", "X", "X"],
            ["DIFF", "HDLOK2", "N14 MSW/DSW spacer oxide", "HKE", "ALDINNA", "N16", "IPI-310B", "V", "X", "X"],
            ["DIFF", "HDSPK1", "spacer seal, ALD SiRN", "HKE", "ALDINNA", "ATRD", "IPI-310B", "V", "X", "X"],
            ["DIFF", "HDSRK3", "SICN", "HKE", "ALDINNA", "ATRD", "IPI-310B", "V", "V", "V"],
            ["DIFF", "HDSRK4", "N14 KH Seal SiN (SiCN/SiOCN)", "HKE", "ALDINNA", "N16", "IPI-310B", "V", "V", "V"],
            ["DIFF", "HDSRK5", "N14 KH Seal SiCN", "HKE", "ALDINNA", "N16", "IPI-310B", "V", "V", "V"],
            ["DIFF", "JDPOF4", "N14/DP Poly Core (OD loop)", "TEL", "FORMULA", "N16", "IPI-310B", "V", "X", "X"],
            ["DIFF", "JDPOF6", "P D-POLY", "TEL", "FORMULA", "N16", "IPI-310B", "V", "X", "X"],
            ["DIFF", "JDSRK2", "SICON", "HKE", "ALDINNA", "N16", "IPI-310B", "V", "V", "V"],
            ["DIFF", "JDSRK3", "SIRN", "HKE", "ALDINNA", "N16", "IPI-310B", "V", "V", "V"],
            ["DIFF", "JDTNK2", "N14 MG process (TiN/TiON)", "HKE", "ALDINNA", "N16", "IPI-310B", "V", "V", "V"],
        ]),
    ]),
    OrderedDict([
        ("generation", "RD (N20 以下)"), ("scope", "PVD / RD ROOM / BENCH"), ("ppt_page", 16),
        ("columns", ["area", "tool_id", "process", "vendor", "model", "technology", "LSC", "fire_arrest", "heating_jacket", "hot_N2"]),
        ("rows", [
            ["PVD", "HSHKA1", "HK Cluster", "AMAT", "HK Cluster", "N16", "KT1000EP", "V", "X", "X"],
            ["PVD", "HSCTA2", "Integrated contact glue layer+WC", "AMAT", "Endura2 (6C)", "N16", "KT-1000FA", "X", "X", "X"],
            ["PVD", "HSHKS1", "Cluster HK tool", "ASM", "Eagle XP", "N16", "KT-1000FA", "V", "X", "X"],
            ["PVD", "HSMGAB", "RPG - Al fill (NMOS)", "AMAT", "Harp (Producer SE)", "N16", "KT-1000FA", "V", "V", "X"],
            ["PVD", "HSMGAD", "Metal Gate Dep", "AMAT", "Endura II", "N16", "KT-1000FA", "V", "V", "X"],
            ["PVD", "HSMGS1", "ALD Ta(C)N", "ASM", "EmerALD", "N16", "KT-1000FA", "V", "X", "X"],
            ["PVD", "HSNIA1", "NiSi: PVD Ni Deposition", "AMAT", "Endura2 (6C)", "N16", "KT-1000FA", "V", "V", "X"],
            ["PVD", "HSSBA8", "BEOL B/S", "AMAT", "EnCoReII-Ru", "N16", "KT-1000FA", "V", "X", "X"],
            ["PVD", "HSHMT1", "Metal Hard mask", "TEL", "Trias e+", "N16", "Edwards Atlas", "V", "V", "X"],
            ["RD ROOM", "GODC17", "Metal Gate Dep (RFDC-TiN)", "AMAT", "Endura II", "N10", "KT1000EP", "V", "X", "X"],
            ["RD ROOM", "GODC18", "low temp ALD dielectric II", "Novellus", "CFD", "N10", "KT1000FA", "X", "X", "X"],
            ["RD ROOM", "GODC06", "III-V Semiconductor Epitaxy", "Aixtron", "Crius (12\")", "FPMP", "CSK-Hestia-s", "V", "X", "X"],
            ["RD ROOM", "GODC02", "GaN on Si", "Aixtron", "G5", "SMDP", "CSK-Hestia-T", "V", "X", "X"],
            ["RD ROOM", "GODC16", "SiGe, Ge and III-V based gate", "LAM", "KiyoEX+Flex EL", "N10", "CS-250+CSK-plasma", "V", "X", "X"],
            ["RD ROOM", "GODC15", "N10 High-k deposition", "ASM", "Eagle XP", "N10", "KT1000FA", "V", "X", "X"],
            ["RD ROOM", "GODC19", "ms anneal", "AMAT", "Mozart", "FPMP", "CS-195DC", "V", "X", "X"],
            ["BENCH", "GEHCS3", "N14 FinFET wet clean surface prep", "DNS", "SU3200", "N20/16", "DAS Salyx", "X", "X", "X"],
        ]),
    ]),
]

# ---------------------------------------------------------------------------
# 6. 与本项目 50 种气体尾气处理分级的交叉对应
# ---------------------------------------------------------------------------
CROSS_REFERENCE = OrderedDict([
    ("basis", "docs/gas-cabinet-tailgas-treatment.md 的 A/B/C/N 四级（data/tailgas_treatment_matrix.json）"),
    ("mapping", [
        OrderedDict([
            ("grade", "A 吸附为主（14 种：PH3/AsH3/BF3/WF6/NH3/Cl2/HCl/H2S/SO2/BCl3/TiCl4/SiCl4 等）"),
            ("lsc_brand", "CS-250、IPI-DS11、Edwards GRC（干式吸附）；KT-1000FA（电热）亦可"),
            ("note", "PPT IMP 区 High/Middle/Hi Energy 全用 CS-250 + IPI-DS11 第二来源，与 A 级干式吸附原则一致"),
        ]),
        OrderedDict([
            ("grade", "B 需条件（6 种：SiH4/B2H6/GeH4/SiH2Cl2/SiHCl3/NO）"),
            ("lsc_brand", "CS-250（干式）、KT-1000FA + O3 destruct、CSK-HESTIA + CS-250（III-V）"),
            ("note", "PPT 对 III-V 族 gas 且超标者要求 Pump outlet 串接吸附式 LSC；自燃气需防回火 heating jacket / HOT N2"),
        ]),
        OrderedDict([
            ("grade", "C 专家评估（21 种：H2/CO/NF3/CF4/C2F6/C3F8/CHF3/F2 等）"),
            ("lsc_brand", "KT-1000HA（高温 NF3/C2F6/C3F8）、KPL/CSK-PLASMA（PFC）、CDO-863（F2）、KT-1000EP / Atlas Helios（大流量 H2）"),
            ("note", "PFC → 非燃烧式 LSC；H2 > 40 slm（EPI）或 > 10 slm（CVD/DIFF）→ 大流量 H2 机型；F2 用 CDO-863 免燃料水洗"),
        ]),
        OrderedDict([
            ("grade", "N 无需处理（9 种：N2/O2/Ar/He/Ne/Kr/Xe/Air/CO2）"),
            ("lsc_brand", "不配置 LSC"),
            ("note", "PPT 选型表未列惰性气体 LSC；维持通风 + O2/LEL 监测"),
        ]),
    ]),
])

# ---------------------------------------------------------------------------
# 7. Cost-down / Quality upgrade 案例（PPT 页 17-20）
# ---------------------------------------------------------------------------
COST_DOWN = [
    OrderedDict([
        ("case", "N20 Dual ACP EPI：Edwards Helios → DAS STYRAX"),
        ("ppt_page", 18),
        ("change", "原 4 set Edwards Helios → 2× DAS STYRAX + DAS DUO"),
        ("benefit", "减少 3.6 m² 装机空间（P6 base 同 bay 可多装 2 set tool）；P6 9 set tool 10 年省 NT$62,423,035"),
        ("driver", "装机空间缩小 + 总拥有成本降低"),
    ]),
    OrderedDict([
        ("case", "CVD 佳霖 O3 destruct → CS-250 吸附式 LSC"),
        ("ppt_page", 19),
        ("change", "F12P4/5/6 CVD 既有佳霖 O3 destruct → CS-250 干式吸附 LSC"),
        ("benefit", "12FP45 共 15 set，10 年省 NT$1,488,070"),
        ("driver", "原安全机制不符 300mm 需求、运行成本过高；CS-250 维持 O3 处理安全并 cost down"),
    ]),
    OrderedDict([
        ("case", "SU-3200 Switch Box → 湿式 LSC（DAS SALIX 类）"),
        ("ppt_page", 20),
        ("change", "Switch Box（初设成本 NTD 9.72 亿）→ 开发 Local Scrubber 替代"),
        ("benefit", "每 tool 省 NT$6,720,000；节省 14.42 m²；AAS flow 省 5760 CMH"),
        ("driver", "降低初设与运行成本、改善空气污染"),
    ]),
]

QUALITY_TARGETS = ["减少厂区空间使用", "增加 PM cycle time", "降低 alarm 机率"]
COST_TARGETS = [
    "不同 LSC 应用于同制程下选择最低 COST",
    "改变既有 LSC 应用方式达到 cost down",
    "变更整体废气处理方式集中处理达到 cost down",
]

NTCC_FLOW = [
    "LSC selection 依区域分 5 类（EPI/MOCVD、CVD/PVD、DIFF、IMP、ETCH）",
    "依据 NTCC 决议 on-site 测试 LSC 是否符合预期标准",
    "否 → 将结果告知 EMSP 并讨论是否重新评估",
    "是 → 是否属于 NEW LSC NTCC CASE？",
    "NEW CASE 是 → 将完整会议记录与测试结果告知 OPT；于 300mm LSC O.I 新增 LSC PM O.I 与 PM check list",
    "结案并记录",
]

SOURCES = [
    OrderedDict([("id", "S1"), ("type", "内部经验"), ("title", "LSC selection rule.ppt（20 页，某厂 NX & RD LSC standard）"), ("path", "D:/ericwang/T社全/0610/LSC selection rule.ppt")]),
    OrderedDict([("id", "S2"), ("type", "厂商公开"), ("title", "Kanken Techno KT-1000FA/HA、KPL 系列"), ("url", "https://www.kanken-techno.co.jp/")]),
    OrderedDict([("id", "S3"), ("type", "厂商公开"), ("title", "臺禹科機 IPI Local Scrubber 产品系列"), ("url", "http://www.ipi-tbc.com.tw/about.php")]),
    OrderedDict([("id", "S4"), ("type", "厂商公开"), ("title", "CS CLEAN SOLUTIONS 干式化学吸附技术"), ("url", "https://www.csclean.com/")]),
    OrderedDict([("id", "S5"), ("type", "厂商公开"), ("title", "CSK Inc. / Atlas Copco 废气处理与 SEMICON 展商资料"), ("url", "https://expo.semi.org/korea2026/Public/eBooth.aspx?IndexInList=79&ListByBooth=true&BoothID=663528")]),
    OrderedDict([("id", "S6"), ("type", "厂商公开"), ("title", "DAS Environmental Expert 使用端废气处理系统"), ("url", "https://www.das-ee.com/zh-hant/waste-gas-treatment/products-overview")]),
    OrderedDict([("id", "S7"), ("type", "厂商公开"), ("title", "Edwards Atlas 减排系列（TCS/TPU/Kronis/Etch/Helios）"), ("url", "https://www.edwardsvacuum.com/zh-cn/semiconductor/our-products/abatement/atlas")]),
    OrderedDict([("id", "S8"), ("type", "厂商/法规"), ("title", "ECOSYS CDO863（FM4910、Semi S2/CE）；US Customs NY J84466"), ("url", "http://www.shhuihong.net/cpxq?product_id=185")]),
]


def build_matrix():
    return OrderedDict([
        ("meta", META),
        ("basics", BASICS),
        ("vendors", VENDORS),
        ("brand_model_matrix", BRAND_MODEL_MATRIX),
        ("area_rules", AREA_RULES),
        ("n45_n20_tables", N45_N20_TABLES),
        ("cross_reference", CROSS_REFERENCE),
        ("cost_down", OrderedDict([
            ("quality_targets", QUALITY_TARGETS),
            ("cost_targets", COST_TARGETS),
            ("cases", COST_DOWN),
        ])),
        ("ntcc_flow", NTCC_FLOW),
        ("sources", SOURCES),
    ])


def md_escape(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def build_doc(m):
    L = []
    a = L.append
    a("# LSC（Local Scrubber）厂牌选型矩阵")
    a("")
    a("> 来源：某厂《LSC selection rule.ppt》（20 页，NX & RD LSC standard，F12P4/5/6 经验）。")
    a("> 厂牌身份经公开资料交叉核实；本矩阵为单一厂经验，非通用强制标准，实际选型须以本厂 ESH 规范、NTCC 审核与供应商最新规格书为准。")
    a("")
    a("## 1. LSC 定义与安装目的")
    a("")
    a(BASICS["definition"])
    a("")
    for item in BASICS["why_install"]:
        a("- " + item)
    a("")
    a("## 2. 合格 LSC 的判据（原厂 ESH 规范）")
    a("")
    q = BASICS["qualification"]
    a("| 项目 | 要求 |")
    a("|---|---|")
    a("| 毒性气体出口 | < 1×STEL |")
    a("| 可燃气体出口 | < 1/10 LEL |")
    a("| 腐蚀性气体出口 | < 1×STEL 或 DRE > 90% |")
    a("| 箱体材质 | inlet / outlet chamber tank 符合 FM4910 |")
    a("| 审核 | 通过 NTCC 审核 |")
    a("")
    a("## 3. 四种处理工艺")
    a("")
    a("| 工艺 | 流程 | 要点与代表机型 |")
    a("|---|---|---|")
    for t in BASICS["treatment_types"]:
        a("| %s | %s | %s |" % (t["key"], t["flow"], md_escape(t["note"])))
    a("")
    a("## 4. 厂牌身份对照（PPT 型号代码 → 公开资料核实）")
    a("")
    a("| 代码 | 厂牌 | 代表机型 | 处理原理 | 在本厂经验中的角色 | 核实 |")
    a("|---|---|---|---|---|---|")
    for v in VENDORS:
        a("| %s | %s | %s | %s | %s | %s |" % (
            md_escape(v["code"]), md_escape(v["brand"]), md_escape(v["models"]),
            md_escape(v["principle"]), md_escape(v["ppt_role"]), v["verified"]))
    a("")
    a("## 5. 厂牌 × 机型 × 制程选型矩阵")
    a("")
    a("| 厂牌 | 机型 | 原理 | 适配制程 | 适用区域 | 适配气体 | 关键约束 | PPT 页 |")
    a("|---|---|---|---|---|---|---|---|")
    for m in BRAND_MODEL_MATRIX:
        a("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
            m["brand_code"], md_escape(m["model"]), md_escape(m["principle"]),
            md_escape(m["process_fit"]), md_escape(m["areas"]), md_escape(m["gas_fit"]),
            md_escape(m["constraints"]), m["ppt_ref"]))
    a("")
    a("## 6. 五大区域决策规则（PPT 页 5-10）")
    a("")
    for r in AREA_RULES:
        a("### 6.%d %s（PPT 第 %d 页）" % (AREA_RULES.index(r) + 1, r["area"], r["ppt_page"]))
        a("")
        for rule in r["rules"]:
            a("- " + rule)
        a("")
        a("**厂牌提示**：" + r["brand_hint"])
        a("")
    a("### NTCC 审核流程（PPT 第 5 页）")
    a("")
    for i, s in enumerate(NTCC_FLOW, 1):
        a("%d. %s" % (i, s))
    a("")
    a("## 7. 制程-机台-厂牌对照表（PPT 页 11-16）")
    a("")
    for t in N45_N20_TABLES:
        a("### 7.%d %s %s（PPT 第 %d 页）" % (
            N45_N20_TABLES.index(t) + 1, t["generation"], t["scope"], t["ppt_page"]))
        a("")
        cols = t["columns"]
        a("| " + " | ".join(cols) + " |")
        a("|" + "---|" * len(cols))
        for row in t["rows"]:
            a("| " + " | ".join(md_escape(c) for c in row) + " |")
        a("")
    a("## 8. 与 50 种气体换瓶尾气处理分级的交叉对应")
    a("")
    a("对应 `docs/gas-cabinet-tailgas-treatment.md` 的 A/B/C/N 四级：")
    a("")
    a("| 尾气分级 | 推荐 LSC 厂牌/机型 | 说明 |")
    a("|---|---|---|")
    for x in CROSS_REFERENCE["mapping"]:
        a("| %s | %s | %s |" % (md_escape(x["grade"]), md_escape(x["lsc_brand"]), md_escape(x["note"])))
    a("")
    a("## 9. Cost-down 与质量提升案例（PPT 页 17-20）")
    a("")
    a("**质量提升目标**：" + "；".join(QUALITY_TARGETS))
    a("")
    a("**成本降低目标**：" + "；".join(COST_TARGETS))
    a("")
    a("| 案例 | 变更 | 效益 | 驱动 |")
    a("|---|---|---|---|")
    for c in COST_DOWN:
        a("| %s（第 %d 页） | %s | %s | %s |" % (
            md_escape(c["case"]), c["ppt_page"], md_escape(c["change"]),
            md_escape(c["benefit"]), md_escape(c["driver"])))
    a("")
    a("## 10. 选型落地建议")
    a("")
    a("1. **先定工艺约束**：CR 内仅电热式；有 PFC 或 CR 内 ETCH 仅非燃烧式；III-V gas 超标必须 Pump outlet 串接吸附式。")
    a("2. **再定 H2 流量**：EPI > 40 slm 用大流量 H2 机型（KT-1000EP / Atlas Helios）；CVD/DIFF > 10 slm 用 KT-1000EP，否则 KT-1000FA / IPI-310B。")
    a("3. **毒性/剧毒气体**：优先干式吸附（CS-250、IPI-DS11）并配置穿透监测；与本项目 A 级吸附为主原则一致。")
    a("4. **PFC 减排**：KT-1000HA（>1100℃）或 CSK-PLASMA / KPL 电浆式，DRE 按 NF3>99%、CF4>90% 验收。")
    a("5. **安全附件**：依 rule 配置防回火 heating jacket 与 HOT N2；FM4910 箱体材质；出口 <1×STEL、可燃 <1/10 LEL。")
    a("6. **新气体准入**：NEW TOOL 新 GAS 必须请原厂提供 DRE 评估与使用上限，经 NTCC on-site 测试，必要时修订 LSC O.I 与 PM check list。")
    a("7. **厂牌核对**：GDO 1886-ST、佳霖 O3 destruct 厂牌未公开核实，签约前须确认 DRE、材质与 FM4910 证明。")
    a("")
    a("## 11. 数据来源")
    a("")
    for s in SOURCES:
        if "url" in s:
            a("- [%s] %s — %s" % (s["id"], s["title"], s["url"]))
        else:
            a("- [%s] %s — `%s`" % (s["id"], s["title"], s["path"]))
    a("")
    return "\n".join(L)


def main():
    m = build_matrix()
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with open(DOC_PATH, "w", encoding="utf-8") as f:
        f.write(build_doc(m))
    print("OK: %s" % JSON_PATH)
    print("OK: %s" % DOC_PATH)
    print("vendors=%d brand_models=%d area_rules=%d tables=%d rows=%d cost_cases=%d sources=%d" % (
        len(VENDORS), len(BRAND_MODEL_MATRIX), len(AREA_RULES), len(N45_N20_TABLES),
        sum(len(t["rows"]) for t in N45_N20_TABLES), len(COST_DOWN), len(SOURCES)))


if __name__ == "__main__":
    main()
