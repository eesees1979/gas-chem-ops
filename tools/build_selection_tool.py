# -*- coding: utf-8 -*-
"""特种气体选型速查工具构建器
--------------------------------------------------
把仓库既有数据（gases.json / cylinders.json / gas_safety.json）与理研计器选型逻辑
（公众号文章 + 厂商公开资料）统一成「特种气体」选型数据集，输出：
  1. web/specialty-gas-selection.html   交互式选型速查工具（自包含单文件）
  2. exports/特种气体选型速查表.xlsx     多 sheet 数据底表

用法：python tools/build_selection_tool.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
WEB = os.path.join(ROOT, "web")
EXPORTS = os.path.join(ROOT, "exports")
os.makedirs(EXPORTS, exist_ok=True)

# ---------------------------------------------------------------- 数据装载
gases = json.load(open(os.path.join(DATA, "gases.json"), encoding="utf8"))["gases"]
cylinders = json.load(open(os.path.join(DATA, "cylinders.json"), encoding="utf8"))["gases"]
safety = json.load(open(os.path.join(DATA, "gas_safety.json"), encoding="utf8"))["gases"]

# 九种特种气体（核心范围）
SCOPE = ["CF4", "C4F8", "C4F6", "CHF3", "CH2F2", "CH3F", "Ar", "O2", "H2"]

CN = {
    "CF4": "四氟化碳", "C4F8": "八氟环丁烷", "C4F6": "六氟丁二烯",
    "CHF3": "三氟甲烷", "CH2F2": "二氟甲烷", "CH3F": "三氟甲烷(替代物)",
    "Ar": "氩气", "O2": "氧气", "H2": "氢气",
}
RISK = {  # 风险分组依照理研小程序口径：有毒/有害 · 可燃/爆炸 · O₂缺氧/富氧 · 半导体特殊气体
    "CF4": ["半导体特殊气体"], "C4F8": ["半导体特殊气体"], "C4F6": ["半导体特殊气体"],
    "CHF3": ["可燃/爆炸(微燃)", "半导体特殊气体"], "CH2F2": ["可燃/爆炸(微燃)", "半导体特殊气体"],
    "CH3F": ["可燃/爆炸(微燃)", "半导体特殊气体"], "Ar": ["O₂缺氧/富氧"],
    "O2": ["O₂缺氧/富氧(富氧助燃)"], "H2": ["可燃/爆炸"],
    # 其余钢瓶气体（按理研小程序分类口径补齐）
    "N2": ["O₂缺氧/富氧"], "He": ["O₂缺氧/富氧"], "Ne": ["O₂缺氧/富氧"],
    "Kr": ["O₂缺氧/富氧"], "Xe": ["O₂缺氧/富氧"], "Air": [],
    "CO": ["有毒/有害"], "NO": ["有毒/有害"],
    "NF3": ["半导体特殊气体"], "C2F6": ["半导体特殊气体"], "C3F8": ["半导体特殊气体"],
    "C5F8": ["半导体特殊气体"], "SF6": ["O₂缺氧/富氧"], "CO2": ["O₂缺氧/富氧"],
    "CH4": ["可燃/爆炸"], "C2H4": ["可燃/爆炸"], "C2H2": ["可燃/爆炸"],
    "C3H8": ["可燃/爆炸"], "C4H10": ["可燃/爆炸"],
    "NH3": ["有毒/有害"], "N2O": ["有毒/有害"], "Cl2": ["有毒/有害"], "HCl": ["有毒/有害"],
    "H2S": ["有毒/有害"], "SO2": ["有毒/有害"],
    "SiH4": ["可燃/爆炸", "半导体特殊气体"],
    "PH3": ["有毒/有害", "半导体特殊气体"], "B2H6": ["有毒/有害", "可燃/爆炸", "半导体特殊气体"],
    "GeH4": ["有毒/有害", "半导体特殊气体"], "AsH3": ["有毒/有害", "半导体特殊气体"],
    "BF3": ["有毒/有害", "半导体特殊气体"], "ClF": ["有毒/有害", "半导体特殊气体"],
    "F2": ["有毒/有害", "半导体特殊气体"], "WF6": ["有毒/有害", "半导体特殊气体"],
    "BCl3": ["有毒/有害", "半导体特殊气体"], "TiCl4": ["有毒/有害"], "SiCl4": ["有毒/有害"],
    "SiH2Cl2": ["有毒/有害", "可燃/爆炸(微燃)", "半导体特殊气体"],
    "SiHCl3": ["有毒/有害", "可燃/爆炸(微燃)", "半导体特殊气体"],
    "POCl3": ["有毒/有害"], "PCl3": ["有毒/有害"],
}
# 检测原理：依照理研计器小程序产品匹配口径
# —— GD-81D 公开目标气清单（300+ 传感器）+ GX 系列样册 + 公众号文章；清单未覆盖的标「待导出确认」
RIKEN_PRINCIPLE = {
    # 九种核心
    "CF4": "理研公开清单未列 CF4 —— 小程序导出待确认（氟碳类通常 NDIR/半导体式）",
    "C4F8": "理研公开清单未列 C4F8 —— 小程序导出待确认（氟碳类通常 NDIR/半导体式）",
    "C4F6": "半导体式 / 热线半导体式 / NDIR（GD-81D 公开目标气清单确认含 C4F6）",
    "CHF3": "理研公开清单未列 CHF3 —— 小程序导出待确认（微可燃，通常半导体式主探测）",
    "CH2F2": "理研公开清单未列 CH2F2 —— 小程序导出待确认（微可燃，通常半导体式主探测）",
    "CH3F": "理研公开清单未列 CH3F —— 小程序导出待确认（微可燃，通常半导体式主探测）",
    "Ar": "不设专用探测器：用 O₂ 传感器监测缺氧（恒电位电解式/隔膜伽伐尼电池，GD-81D ESF/OSU、GX 系列）",
    "O2": "恒电位电解式 / 隔膜伽伐尼电池式（GD-81D ESF/OSU 双级 L-LL/L-H/H-HH；GX-3R O₂ 传感器）",
    "H2": "接触燃烧式 / 热线半导体式（GD-81D NCF/SHF；GX-3R 经 HC 可燃传感器 27 种气体换算）",
    # 其余钢瓶气体（理研 GD-81D 公开清单覆盖的）
    "CH4": "接触燃烧式 / 热线半导体式（GD-81D NCF/SHF；GX-3R 新陶瓷催化 HC 项）",
    "C2H4": "接触燃烧式（GD-81D NCF）",
    "C2H2": "接触燃烧式（GD-81D NCF）",
    "C3H8": "接触燃烧式（GD-81D NCF）",
    "C4H10": "接触燃烧式（GD-81D NCF）",
    "CO": "恒电位电解式（GD-81D ESF；GX-3R 四合一 CO 项）",
    "H2S": "恒电位电解式（GD-81D ESF；GX-3R / HS-04 H2S 项）",
    "NH3": "半导体式 / 恒电位电解式（GD-81D SGF/ESF，按浓度选型）",
    "Cl2": "恒电位电解式（GD-81D ESF）",
    "HCl": "恒电位电解式 / 半导体式（GD-81D ESF/SGF）",
    "SO2": "恒电位电解式（GD-81D ESF）",
    "NO": "恒电位电解式（GD-81D ESF）",
    "CO2": "非分散红外 NDIR（GD-81D IRF/IRU）",
    "N2O": "恒电位电解式 / NDIR（GD-81D ESF/IRF）",
    "NF3": "半导体式 / 热线半导体式（GD-81D SGF/SHF）",
    "SiH4": "半导体式 / 热线半导体式（GD-81D SGF/SHF）",
    "PH3": "半导体式 / 恒电位电解式（GD-81D SGF/ESF 专用传感器）",
    "B2H6": "半导体式 / 电化学（GD-81D 专用传感器）",
    "GeH4": "半导体式（GD-81D 专用传感器）",
    "AsH3": "半导体式 / 电化学（TP-70D / GD-81D，文章 AsH3 关联 8 款）",
    "F2": "半导体式 / 热线半导体式（GD-81D SGF/SHF）",
    "C4F6": "半导体式 / 热线半导体式 / NDIR（GD-81D 公开清单确认含 C4F6）",
    "C5F8": "NDIR / 半导体式（GD-81D IRF/SGF，公开清单含 C5F8）",
    # 惰性 / 不适用
    "N2": "惰性气体，不设探测器（缺氧环境用 O₂ 传感器监测）",
    "He": "惰性气体，不设探测器",
    "Ne": "惰性气体，不设探测器",
    "Kr": "惰性气体，不设探测器",
    "Xe": "惰性气体，不设探测器",
    "Air": "不适用探测器",
    # 理研公开清单未覆盖 —— 待小程序导出确认
    "C2F6": "理研公开清单未列 C2F6 —— 小程序导出待确认（氟碳类通常 NDIR/半导体式）",
    "C3F8": "理研公开清单未列 C3F8 —— 小程序导出待确认（氟碳类通常 NDIR/半导体式）",
    "SF6": "理研公开清单未列 SF6 —— 小程序导出待确认",
    "BF3": "理研公开清单未列 BF3 —— 小程序导出待确认（半导体式为主）",
    "ClF": "理研公开清单未列 ClF —— 小程序导出待确认",
    "WF6": "理研公开清单未列 WF6 —— 小程序导出待确认（升华气，通常半导体式）",
    "BCl3": "理研公开清单未列 BCl3 —— 小程序导出待确认（清单含 TEB/TMB 等硼系前驱体）",
    "TiCl4": "理研公开清单未列 TiCl4 —— 小程序导出待确认",
    "SiCl4": "理研公开清单未列 SiCl4 —— 小程序导出待确认",
    "SiH2Cl2": "理研公开清单未列 SiH2Cl2 —— 小程序导出待确认",
    "SiHCl3": "理研公开清单未列 SiHCl3 —— 小程序导出待确认",
    "POCl3": "理研公开清单未列 POCl3 —— 小程序导出待确认",
    "PCl3": "理研公开清单未列 PCl3 —— 小程序导出待确认",
}
DEFAULT_PRINCIPLE = "理研小程序导出待确认（公开资料未覆盖该气体）"

# 理研计器产品（公众号文章 + 厂商公开资料核实；文章口径 79 款，此处为已核实部分）
PRODUCTS = [
    {"model": "GD-81D", "type": "固定式", "form": "壁挂检测头，2-in1 双传感器",
     "principle": "接触燃烧式 / 半导体式 / 热线半导体式 / 恒电位电解式 / 隔膜伽伐尼电池式 / NDIR / 热粒子化式",
     "sampling": "泵吸入式（约 0.5 L/min），自动流量调节",
     "targets": "300+ 传感器；公开清单含 C4F6、H2、O2、NF3、PH3、SiH4、AsH3、GeH4 等",
     "scope_gas": ["C4F6", "H2", "O2"], "other": "CF4/C4F8/CHF3/CH2F2/CH3F 待向厂商确认专用方案",
     "use": "半导体厂房固定式监测，PoE/4-20mA，远程 Web 监控，静音泵",
     "source": "global.rikenkeiki.co.jp/products/gd-81d"},
    {"model": "GX-3R", "type": "便携式", "form": "四合一（扩散式）",
     "principle": "新陶瓷催化 + 恒电位电解",
     "sampling": "扩散式，可选手动吸气",
     "targets": "CH4/HC、CO、H2S、O₂（可燃气体 27 种切换）",
     "scope_gas": ["H2", "O2"], "other": "H2 经 HC 传感器换算 readings",
     "use": "约 100 g 全球最轻，IP66/68，巡检/受限空间",
     "source": "rikenkeiki.com.my/product/gx-3r"},
    {"model": "GX-3R Pro", "type": "便携式", "form": "五合一（扩散式）",
     "principle": "新陶瓷催化 + 恒电位电解",
     "sampling": "扩散式",
     "targets": "可燃、O₂、CO、H2S、SO₂ 或 CO₂ 选配",
     "scope_gas": ["H2", "O2"], "other": "",
     "use": "IP66/68（2 m/1 h），倒地/恐慌报警",
     "source": "理研公众号文章"},
    {"model": "GX-Force", "type": "便携式", "form": "四合一",
     "principle": "R 系列传感器（催化/电化学）",
     "sampling": "扩散式",
     "targets": "CH4/HC、O₂、CO、H2S；27 种可燃气体换算表",
     "scope_gas": ["H2", "O2"], "other": "",
     "use": "约 300 g，IP67，3 m 跌落，30 h 续航，USB-C",
     "source": "product.rikenkeiki.co.jp GX-Force 样册"},
    {"model": "GX-6000", "type": "便携式", "form": "六合一（泵吸式）",
     "principle": "催化/电化学/PID 选配",
     "sampling": "泵吸式（远程取样）",
     "targets": "HC、O₂、CO、H2S + 2 路毒性/VOC（PID 10.6/10.0/11.7 eV）",
     "scope_gas": ["H2", "O2"], "other": "",
     "use": "最小六气体泵吸式，巡检远程取样",
     "source": "rikenkeiki-me.com"},
    {"model": "GX-9000", "type": "便携式", "form": "六合一（泵吸式）",
     "principle": "催化/电化学/PID",
     "sampling": "泵吸式",
     "targets": "最多 6 气体（含 PID VOC）",
     "scope_gas": ["H2", "O2"], "other": "",
     "use": "蓝牙，IP66/68 等效，1.5 m 跌落",
     "source": "理研公众号文章 + 经销商资料"},
    {"model": "HS-04", "type": "便携式", "form": "单一气体（H2S）",
     "principle": "电化学",
     "sampling": "扩散式",
     "targets": "H2S",
     "scope_gas": [], "other": "",
     "use": "H2S 专用轻量机型（文章产品目录）",
     "source": "理研公众号文章"},
    {"model": "TP-70D", "type": "固定式", "form": "毒性气体（AsH3 等特殊气体）",
     "principle": "电化学/半导体（按气体选配）",
     "sampling": "扩散/泵吸按配置",
     "targets": "AsH3 等毒性特殊气体（文章：AsH3 关联 8 款之一）",
     "scope_gas": [], "other": "",
     "use": "半导体毒性气监测（文章示例：AsH3 → TP-70D）",
     "source": "理研公众号文章"},
]

# 国产电子特气厂商（多厂商并列，不做背书不做排序；公开来源检索于 2026-12-21）
VENDORS = [
    {"name": "华特气体（华特股份）", "tags": ["特种气体国产化领军", "ASML/Gigaphoton 认证", "客户覆盖率>90%"],
     "profile": "广东华特气体股份有限公司，特种气体国产化民族厂商，参与制定 28 项国家标准；半导体刻蚀/光刻用含氟气体为核心。",
     "products": "6N 高纯氩气、C2F6、蚀刻用氟碳气体（CF4/C4F8 类）、含氟混合气、半导体光刻气",
     "source": "www.huategas.com 公司官网及公开资料"},
    {"name": "金宏气体", "tags": ["科创板 688106", "超纯氨市占率 50%+", "7N 超纯氨国产化"],
     "profile": "苏州金宏气体股份有限公司，超纯氨打破国外垄断、填补国内空白并创立国家行业标准；电子级超高纯气体达替代进口水平。",
     "products": "超纯氨（7N）、高纯氧化亚氮、高纯二氧化碳、高纯氢、八氟环丁烷 C4F8、六氟丁二烯 C4F6、一氟甲烷 CH3F、硅烷混合气、电子级氧/氮",
     "source": "金宏气体 2023/2024 年年度报告"},
    {"name": "南大光电", "tags": ["创业板 300346", "NF3 产能 4000 t/a", "C4F6 产能 60 t/a"],
     "profile": "江苏南大光电材料股份有限公司，三大业务：前驱体材料、电子特气、光刻胶；高纯含氟电子特气供应台积电/中芯国际/华虹等。",
     "products": "三氟化氮 NF3（4.6N）、六氟化硫 SF6（电子级 5N）、六氟丁二烯 C4F6、磷烷/砷烷/三氟化硼安全源",
     "source": "natachem.com 电子特气产品页；南大光电（淄博）官网"},
]

# 气体 × 厂商供应矩阵（每条带来源；「—」= 公开资料未检索到该厂商该气体条目）
VENDOR_GASES = [
    # 华特气体
    {"vendor": "华特气体（华特股份）", "formula": "Ar", "product": "6N 高纯氩气", "grade": "6N", "source": "华特官网公开产品"},
    {"vendor": "华特气体（华特股份）", "formula": "C2F6", "product": "C2F6 特气", "grade": "—", "source": "华特官网公开产品"},
    {"vendor": "华特气体（华特股份）", "formula": "CF4", "product": "蚀刻用氟碳气体（CF4 类）", "grade": "—", "source": "华特江苏基地公开项目信息（蚀刻用氟碳气体）"},
    {"vendor": "华特气体（华特股份）", "formula": "C4F8", "product": "蚀刻用氟碳气体（C4F8 类）", "grade": "—", "source": "同上口径，具体型号待厂商样册确认"},
    # 金宏气体
    {"vendor": "金宏气体", "formula": "NH3", "product": "超纯氨", "grade": "7N 电子级", "source": "金宏 2023 年报"},
    {"vendor": "金宏气体", "formula": "N2O", "product": "高纯氧化亚氮", "grade": "电子级", "source": "金宏 2023 年报"},
    {"vendor": "金宏气体", "formula": "CO2", "product": "高纯二氧化碳", "grade": "电子级", "source": "金宏 2023 年报"},
    {"vendor": "金宏气体", "formula": "H2", "product": "高纯氢", "grade": "电子级", "source": "金宏 2023 年报"},
    {"vendor": "金宏气体", "formula": "C4F8", "product": "八氟环丁烷", "grade": "电子级", "source": "金宏 2024 年报"},
    {"vendor": "金宏气体", "formula": "C4F6", "product": "六氟丁二烯", "grade": "电子级", "source": "金宏 2024 年报"},
    {"vendor": "金宏气体", "formula": "CH3F", "product": "一氟甲烷", "grade": "电子级", "source": "金宏 2024 年报"},
    {"vendor": "金宏气体", "formula": "SiH4", "product": "硅烷混合气", "grade": "电子级", "source": "金宏 2023 年报"},
    {"vendor": "金宏气体", "formula": "O2", "product": "电子级氧（大宗载气）", "grade": "电子级", "source": "金宏 2023 年报"},
    {"vendor": "金宏气体", "formula": "N2", "product": "电子级氮（大宗载气）", "grade": "电子级", "source": "金宏 2023 年报"},
    # 南大光电
    {"vendor": "南大光电", "formula": "NF3", "product": "三氟化氮", "grade": "4.6N；47L/440L/bundle/8800L/13200L/18800L", "source": "natachem.com 电子特气页"},
    {"vendor": "南大光电", "formula": "SF6", "product": "六氟化硫", "grade": "电子级 5N；47L/440L/880L", "source": "natachem.com 电子特气页"},
    {"vendor": "南大光电", "formula": "C4F6", "product": "六氟丁二烯", "grade": "淄博基地产能 60 t/a", "source": "zbnata.com 公开资料"},
    {"vendor": "南大光电", "formula": "PH3", "product": "磷烷安全源 PH3 AGS / 磷化氢", "grade": "5N7 / 6N、6N5；0.44–6.6 L", "source": "natachem.com 电子特气页"},
    {"vendor": "南大光电", "formula": "AsH3", "product": "砷化氢 / 安全源砷烷 AsH3 AGS", "grade": "6N、6N5 / 5N5；40L、0.44–6.6 L", "source": "natachem.com 电子特气页"},
    {"vendor": "南大光电", "formula": "BF3", "product": "三氟化硼安全源 BF3 AGS", "grade": "3N；0.44–6.6 L", "source": "natachem.com 电子特气页"},
]

# 行业-气体映射（文章 8 大行业 × 半导体 6 工艺；semiconductor 工艺含文章示例气体）
INDUSTRIES = [
    {"name": "半导体/电子制造", "icon": "◈", "processes": [
        {"name": "特殊气体供应/气柜", "gases": ["PH3", "AsH3", "B2H6", "SiH4", "GeH4", "NF3", "HCl", "HF", "HBr", "Cl2", "F2", "NH3", "H2Se", "BCl3"]},
        {"name": "CVD/ALD", "gases": ["SiH4", "NH3", "TEOS", "TMA", "TMB", "TEB", "GeH4", "ALD 前驱体"]},
        {"name": "刻蚀", "gases": ["CF4", "C4F8", "C4F6", "CHF3", "CH2F2", "CH3F", "NF3", "Cl2", "BCl3", "O2", "Ar"]},
        {"name": "离子注入/扩散", "gases": ["BF3", "PH3", "B2H6", "AsH3", "GeH4", "SiH4", "O2", "Ar", "H2"]},
        {"name": "清洗/溶剂工艺", "gases": ["HF", "NH3", "NMP", "IPA", "HF 混酸"]},
        {"name": "洁净室/厂务", "gases": ["O2", "N2", "Ar", "H2", "CO2", "VOC"]},
    ]},
    {"name": "锂电池/新能源", "icon": "▣", "processes": [
        {"name": "涂布/烘干", "gases": ["NMP", "甲苯", "碳酸二甲酯"]},
        {"name": "NMP 回收", "gases": ["NMP"]},
        {"name": "化成", "gases": ["CO", "CO2", "H2", "电解液挥发"]},
    ]},
    {"name": "石油化工", "icon": "⛽", "processes": [
        {"name": "储罐/反应/输送/装卸/检维修", "gases": ["H2S", "CO", "CH4", "NH3", "Cl2", "HCl", "苯系物"]},
    ]},
    {"name": "化工", "icon": "⚗", "processes": [
        {"name": "反应/储存/输送/检维修", "gases": ["Cl2", "HCl", "NH3", "H2S", "CO", "甲苯"]},
    ]},
    {"name": "船舶/海运", "icon": "⚓", "processes": [
        {"name": "机舱/货舱/泵舱/受限空间", "gases": ["H2S", "CO", "CH4", "O2 缺氧"]},
    ]},
    {"name": "污水/环境", "icon": "≈", "processes": [
        {"name": "污水池/污泥/沼气/受限空间", "gases": ["H2S", "CH4", "CO2", "O2 缺氧"]},
    ]},
    {"name": "氢能/燃料电池", "icon": "H₂", "processes": [
        {"name": "制氢/储氢/输氢/加氢", "gases": ["H2", "O2"]},
    ]},
    {"name": "钢铁/工业能源", "icon": "⊞", "processes": [
        {"name": "高炉/转炉/煤气/锅炉/检修", "gases": ["CO", "CH4", "H2S", "O2 缺氧"]},
    ]},
]

# ---------------------------------------------------------------- 统一数据集
def find_safety(formula):
    for g in safety:
        if g.get("formula") == formula or g.get("en", "").lower() == formula.lower():
            return g
    return None

def find_cyl(formula):
    for g in cylinders:
        if g["formula"] == formula:
            return g
    return None

# 供应压力口径：压缩气体填「充压」，液化气体填「20°C 蒸气压」；数据源：气体行业饱和蒸气压表（20°C，MPa→bar）
VAP20 = {  # 20 °C 饱和蒸气压（bar）
    "NH3": (8.6, "行业蒸气压表 0.857 MPa"), "Cl2": (6.7, "行业蒸气压表 0.671 MPa"),
    "SO2": (3.4, "行业蒸气压表 0.345 MPa"), "H2S": (17.6, "行业蒸气压表 1.76 MPa"),
    "C3H8": (8.5, "行业蒸气压表 0.85 MPa"), "C4H10": (2.3, "行业蒸气压表 0.23 MPa"),
    "CO2": (57.1, "超临界高压液化 5.71 MPa"), "N2O": (51.2, "行业蒸气压表 5.12 MPa"),
    "HCl": (15.3, "约 1.53 MPa"),
    "TiCl4": (0.013, "Sigma 9.6 mmHg @20 °C"), "BCl3": (1.5, "Sigma 1128 mmHg @20 °C"),
    "POCl3": (0.053, "化源网克劳修斯计算 5.33 kPa"),
    "SiCl4": (0.26, "ChemicalBook 26 kPa @20 °C"), "SiHCl3": (0.66, "65.8 kPa @20 °C"),
    "SiH2Cl2": (1.64, "163.6 kPa @20 °C"), "PCl3": (0.13, "Sigma 100 mmHg @20 °C"),
}

def supply_text(cyl, typical_bar=None):
    """供应压力一行：压缩气体 = 充压；液化气体 = 20 °C 蒸气压。"""
    if not cyl:
        return "—"
    if cyl["type"] == "compressed":
        bar = cyl.get("fill_bar") or 0
        txt = f"充压 {bar} bar"
        if typical_bar:
            txt += f" → 减压供应典型 {typical_bar} bar"
        return txt
    if cyl["formula"] in VAP20:
        v, src = VAP20[cyl["formula"]]
        return f"蒸气压 {v} bar（20 °C，{src}）"
    if cyl["formula"] in ("CH4", "C2H4"):
        return "超临界气体（临界温度低于 20 °C），无饱和蒸气压，按充装量估算"
    if cyl["formula"] == "C2H2":
        return "溶解乙炔（丙酮多孔填料瓶），瓶压约 1.5 MPa"
    return "蒸气压数据待补（按充装量估算）"

scope_gases = []
for f in SCOPE:
    base = next((g for g in gases if g["formula"] == f), {})
    cyl = find_cyl(f)
    sc = find_safety(f)
    scope_gases.append({
        "name": CN[f], "formula": f, "category": base.get("category", ""),
        "supply_bar": base.get("typical_supply_bar"),
        "supply_text": supply_text(cyl, base.get("typical_supply_bar")),
        "risk": RISK.get(f, []),
        "principle": RIKEN_PRINCIPLE.get(f, DEFAULT_PRINCIPLE),
        "cylinder": {"name": cyl["name"], "type": cyl["type"], "cyl_l": cyl["cyl_l"],
                     "fill_bar": cyl.get("fill_bar"), "fill_kg": cyl.get("fill_kg"),
                     "molar_mass": cyl.get("molar_mass")} if cyl else None,
        "safety": {"tci": sc.get("tci"), "lel": sc.get("lel"), "uel": sc.get("uel"),
                  "note": sc.get("note", "")} if sc else None,
        "notes": base.get("notes", ""),
    })

# 钢瓶 Nm3 换算（压缩：V×P/1.01325；液化：kg×22.414/MW）
for g in scope_gases:
    c = g["cylinder"]
    if not c:
        continue
    if c["type"] == "compressed":
        c["nm3"] = round(c["cyl_l"] * (c["fill_bar"] or 0) / 1.01325, 1)
        c["convert_note"] = "压缩气体：Nm³ ≈ 容积(L)×充压(bar)÷1.01325"
    else:
        c["nm3"] = round((c["fill_kg"] or 0) * 22.414 / c["molar_mass"], 1)
        c["convert_note"] = "液化气体：Nm³ ≈ 充装量(kg)×22.414÷摩尔质量"

# 特种气体全目录：50 种钢瓶气体统一纳入（九种核心在前并高亮，其余按仓库数据整理）
SCOPE_SET = set(SCOPE)
cyl_by_formula = {c["formula"]: c for c in cylinders}
all_gases = []
for f in SCOPE:  # 九种核心在前
    g = next((x for x in scope_gases if x["formula"] == f), None)
    if g:
        g["is9"] = True
        all_gases.append(g)
for c in cylinders:  # 其余 41 种
    if c["formula"] in SCOPE_SET:
        continue
    sc = find_safety(c["formula"])
    cyl = {"name": c["name"], "type": c["type"], "cyl_l": c["cyl_l"],
           "fill_bar": c.get("fill_bar"), "fill_kg": c.get("fill_kg"),
           "molar_mass": c.get("molar_mass")}
    if cyl["type"] == "compressed":
        cyl["nm3"] = round(cyl["cyl_l"] * (cyl["fill_bar"] or 0) / 1.01325, 1)
    else:
        cyl["nm3"] = round((cyl["fill_kg"] or 0) * 22.414 / cyl["molar_mass"], 1)
    risk = RISK.get(c["formula"], ["理研小程序导出确认"])
    all_gases.append({
        "name": c["name"], "formula": c["formula"], "category": "钢瓶气体",
        "supply_bar": None, "supply_text": supply_text(c),
        "risk": risk, "principle": RIKEN_PRINCIPLE.get(c["formula"], DEFAULT_PRINCIPLE),
        "cylinder": cyl,
        "safety": {"tci": sc.get("tci"), "lel": sc.get("lel"), "uel": sc.get("uel"),
                   "note": sc.get("note", "")} if sc else None,
        "notes": c.get("note", ""), "is9": False,
    })

dataset = {
    "meta": {
        "title": "特种气体选型速查工具",
        "desc": "特种气体全目录（50 种钢瓶气体统一纳入，九种核心高亮）× 理研计器产品匹配 × 国产多厂商并列 × 行业工艺反查；"
                "风险分组与推荐检测原理均依照理研计器小程序口径（有毒/有害 · 可燃/爆炸 · O₂缺氧/富氧 · 半导体特殊气体）；"
                "多厂商并列按公开参数整理、非官方推荐、不做排序倾向。",
        "updated": "2026-12-21",
        "sources": [
            "理研计器公众号《正式上线 | 理研计器微信小程序来了》（2026-12-18）：403 检测对象 / 79 产品 / 8 行业",
            "global.rikenkeiki.co.jp/products/gd-81d、rikenkeiki.com.my GX-3R、GX-Force 样册等厂商公开资料",
            "国产厂商公开资料（2026-12-21 检索）：华特气体官网 www.huategas.com、金宏气体 2023/2024 年年度报告、南大光电 natachem.com 电子特气页及 zbnata.com",
            "仓库既有数据：gases.json / cylinders.json / gas_safety.json（ISO 10156、GB/T 34710.3）",
        ],
        "disclaimer": "教学/选型线索用途；理研产品匹配以官方规格书为准，钢瓶数值以钢瓶铭牌为准；"
                     "多厂商并列按公开参数整理、非官方推荐、不做排序倾向；标「待补/待确认」条目需向厂商或小程序导出后补全。",
    },
    "scope_gases": scope_gases,
    "all_gases": all_gases,
    "products": PRODUCTS,
    "vendors": VENDORS,
    "vendor_gases": VENDOR_GASES,
    "industries": INDUSTRIES,
    "cylinders": cylinders,   # 50 种全量（换算参考）
    "safety": safety,         # 80 种全量（Tci/LEL/UEL）
}

# ---------------------------------------------------------------- 1) HTML 工具
def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

html = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>特种气体选型速查工具</title>
<style>
:root{--blue:#006699;--blue2:#0e7fa8;--ink:#1b2733;--grey:#5b6b7a;--line:#dce5ec;--bg:#f4f7fa;--card:#fff;--red:#c0392b;--org:#e67e22;--grn:#1e8e5a}
*{box-sizing:border-box;margin:0;padding:0}
body{font:14px/1.65 "Microsoft YaHei","PingFang SC",sans-serif;background:var(--bg);color:var(--ink)}
header{background:linear-gradient(135deg,var(--blue),var(--blue2));color:#fff;padding:22px 28px}
header h1{font-size:22px;letter-spacing:1px}
header p{opacity:.92;margin-top:6px;font-size:12.5px}
nav{display:flex;gap:4px;background:#fff;border-bottom:1px solid var(--line);padding:0 20px;position:sticky;top:0;z-index:9;flex-wrap:wrap}
nav button{border:0;background:none;padding:13px 18px;font:600 14px inherit;color:var(--grey);cursor:pointer;border-bottom:3px solid transparent}
nav button.on{color:var(--blue);border-bottom-color:var(--blue)}
main{max-width:1180px;margin:0 auto;padding:22px 20px 60px}
section{display:none}
section.on{display:block}
h2{font-size:17px;color:var(--blue);margin-bottom:4px}
.sub{color:var(--grey);font-size:12.5px;margin-bottom:16px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 18px;box-shadow:0 1px 3px rgba(16,42,67,.06)}
.card h3{font-size:16px}
.card .f{color:var(--blue2);font-weight:700;margin-left:8px;font-family:Consolas,monospace}
.chips{margin:8px 0 10px;display:flex;flex-wrap:wrap;gap:6px}
.chip{font-size:11.5px;padding:2px 10px;border-radius:20px;background:#e8f1f6;color:#0b5e86}
.chip.r{background:#fdecea;color:var(--red)}
.chip.o{background:#fdf1e3;color:#b35f14}
.chip.g{background:#e9f7ef;color:var(--grn)}
table{width:100%;border-collapse:collapse;background:#fff;font-size:13px}
th{background:var(--blue);color:#fff;padding:9px 10px;text-align:left;font-weight:600;white-space:nowrap}
td{border-bottom:1px solid var(--line);padding:8px 10px;vertical-align:top}
tr:nth-child(even) td{background:#f8fafc}
input[type=search],select{padding:8px 12px;border:1px solid var(--line);border-radius:8px;font:13px inherit;background:#fff}
.toolbar{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:14px;align-items:center}
.toolbar label{font-size:12.5px;color:var(--grey)}
.kv{display:grid;grid-template-columns:88px 1fr;gap:4px 10px;font-size:13px;margin-top:8px}
.kv b{color:var(--grey);font-weight:600}
.ok{color:var(--grn);font-weight:700}
.warn{color:var(--org);font-weight:700}
.bad{color:var(--red);font-weight:700}
.hint{background:#fff8e8;border-left:4px solid var(--org);padding:9px 13px;border-radius:6px;font-size:12.5px;color:#7a5210;margin-top:10px}
.note{font-size:12px;color:var(--grey);margin-top:8px}
.ind-card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin-bottom:12px}
.ind-card h3{font-size:15px;color:var(--blue)}
.ind-card .procs{margin-top:8px}
.ind-card .proc{margin:6px 0 2px;font-weight:600;font-size:13.5px}
.ind-card .gas-line{font-size:12.5px;color:var(--grey);line-height:1.8}
.tag9{display:inline-block;background:var(--blue);color:#fff;border-radius:4px;padding:0 6px;font-size:11.5px;margin-right:4px}
footer{max-width:1180px;margin:0 auto;padding:0 20px 40px;color:var(--grey);font-size:12px}
@media print{nav{display:none}section{display:block!important}}
</style>
</head>
<body>
<header>
  <h1>特种气体选型速查工具</h1>
  <p>特种气体全目录（50 种钢瓶气体统一纳入，<span style="background:#fff;color:#006699;border-radius:4px;padding:0 6px">九种核心高亮</span>）× 理研计器产品匹配 × <b>国产多厂商并列</b> × 行业工艺反查 · 数据源与免责声明见页脚</p>
</header>
<nav id="nav">
  <button data-t="gases" class="on">气体速查</button>
  <button data-t="products">产品匹配</button>
  <button data-t="vendors">多厂商匹配</button>
  <button data-t="industries">行业工艺反查</button>
  <button data-t="cyl">钢瓶换算</button>
  <button data-t="safety">安全浓度</button>
  <button data-t="records">选型留痕</button>
  <button data-t="about">数据来源与声明</button>
</nav>
<main>
  <section id="t-gases" class="on">
    <h2>特种气体全目录（50 种）</h2>
    <p class="sub">九种核心在前并高亮；供应压力按充压/蒸气压填实，<br>风险分组与推荐检测原理均依照理研计器小程序口径（有毒/有害 · 可燃/爆炸 · O₂缺氧/富氧 · 半导体特殊气体）。</p>
    <div class="toolbar"><input type="search" id="gSearch" placeholder="搜索气体名称 / 化学式，如 CHF3 或 氨"></div>
    <div class="grid" id="gasGrid"></div>
  </section>
  <section id="t-products">
    <h2>理研计器产品匹配</h2>
    <p class="sub">按气体/形态/检测原理检索理研计器已核实产品（文章口径共 79 款，此处为已核实 8 款，其余待补）。</p>
    <div class="toolbar">
      <input type="search" id="pSearch" placeholder="搜索型号 / 气体 / 原理，如 C4F6 或 半导体式">
      <select id="pType"><option value="">全部形态</option><option>固定式</option><option>便携式</option></select>
      <select id="pGas"><option value="">全部气体</option></select>
    </div>
    <div style="overflow-x:auto"><table id="pTable"></table></div>
    <p class="note" id="pNote"></p>
  </section>
  <section id="t-vendors">
    <h2>多厂商匹配（国产电子特气）</h2>
    <p class="sub">按气体反查各厂商供应情况，<b>多厂商并列、不做背书、不做排序</b>；全部条目来自公开资料并标注来源，规格以厂商官方规格书为准。</p>
    <div class="toolbar">
      <input type="search" id="vSearch" placeholder="搜索气体 / 厂商，如 C4F6 或 金宏">
      <select id="vVendor"><option value="">全部厂商</option></select>
    </div>
    <div id="vCards" class="grid" style="margin-bottom:18px"></div>
    <div style="overflow-x:auto"><table id="vTable"></table></div>
    <p class="note" id="vNote"></p>
  </section>
  <section id="t-industries">
    <h2>行业 × 工艺反查</h2>
    <p class="sub">8 大行业场景展开工艺，<span class="tag9">蓝标</span>为九种特种气体（其余为文章示例气体）。</p>
    <div id="indWrap"></div>
  </section>
  <section id="t-cyl">
    <h2>50 种钢瓶换算</h2>
    <p class="sub">输入容积/充压或充装量即得 Nm³（压缩气体：V×P÷1.01325；液化气体：kg×22.414÷摩尔质量）。</p>
    <div class="card" style="max-width:560px;margin-bottom:16px">
      <div class="kv">
        <b>气体</b><select id="cSel"></select>
        <b>钢瓶容积</b><input id="cylL" type="number" value="40" style="width:110px"> L
        <b>充压 / 充装量</b><input id="fill" type="number" value="150" style="width:110px"> <span id="fillUnit">bar</span>
        <b>换算结果</b><b id="cResult" class="ok">—</b>
      </div>
      <p class="note" id="cNote"></p>
    </div>
    <div style="overflow-x:auto"><table id="cTable"></table></div>
  </section>
  <section id="t-safety">
    <h2>80 种气体安全浓度</h2>
    <p class="sub">Tci / LEL / UEL（ISO 10156:2017 / GB/T 34710.3-2017；null = 公开资料未收录可靠数据）。</p>
    <div class="toolbar"><input type="search" id="sSearch" placeholder="搜索气体名称 / 化学式"></div>
    <div style="overflow-x:auto"><table id="sTable"></table></div>
  </section>
  <section id="t-records">
    <h2>选型留痕（A1 席位订阅核心功能）</h2>
    <p class="sub">记录每次选型动作（气体 + 产品 + 时间），本地保存、一键导出 CSV —— 供设计选型留档与合规自查追溯。</p>
    <div class="card" style="max-width:720px">
      <div class="kv">
        <b>气体</b><select id="rGas"></select>
        <b>记录类型</b><select id="rType"><option>理研产品匹配</option><option>国产厂商供应</option><option>钢瓶规格</option><option>安全浓度</option><option>其他</option></select>
        <b>型号 / 产品</b><input id="rItem" type="text" placeholder="如 GD-81D 或 金宏 7N 超纯氨" style="width:280px">
        <b>备注</b><input id="rNote" type="text" placeholder="工艺/项目/用途（选填）" style="width:280px">
      </div>
      <div style="margin-top:12px"><button id="rAdd" style="background:var(--blue);color:#fff;border:0;border-radius:8px;padding:9px 22px;font:600 14px inherit;cursor:pointer">＋ 记入选型</button>
        <button id="rExport" style="background:#fff;color:var(--blue);border:1px solid var(--blue);border-radius:8px;padding:9px 18px;font:600 14px inherit;cursor:pointer;margin-left:8px">导出 CSV</button>
        <button id="rClear" style="background:#fff;color:var(--red);border:1px solid var(--red);border-radius:8px;padding:9px 18px;font:600 14px inherit;cursor:pointer;margin-left:8px">清空记录</button></div>
      <p class="note" id="rMsg"></p>
    </div>
    <div style="overflow-x:auto;margin-top:14px"><table id="rTable"></table></div>
  </section>
  <section id="t-about">
    <h2>数据来源与免责声明</h2>
    <p class="sub">本工具为教学与选型线索用途；所有数据可溯源，产品规格以厂商官方规格书为准。</p>
    <div class="card" style="max-width:860px">
      <h3 style="font-size:15px;color:var(--blue);margin-bottom:8px">数据来源（可溯源）</h3>
      <ol style="padding-left:22px;line-height:2">
        __ABOUT_SOURCES__
      </ol>
      <h3 style="font-size:15px;color:var(--blue);margin:16px 0 8px">免责声明与合规口径</h3>
      <ul style="padding-left:22px;line-height:2">
        <li>本工具为<b>教学与选型线索用途</b>，不构成工程选型结论；选型由用户结合工艺自行判断。</li>
        <li>「推荐检测原理」与「风险分组」依照理研计器小程序口径标注（风险四分法：有毒/有害 · 可燃/爆炸 · O₂缺氧/富氧 · 半导体特殊气体）；理研公开清单未覆盖的气体标「待导出确认」。</li>
        <li><b>多厂商并列、按公开参数匹配、非官方推荐、不做排序倾向</b>——厂商付费获得的是「出现在权威数据旁」的曝光位与线索，不是排名。</li>
        <li>引用理研计器数据时明确标注出处，<b>不冒用理研名义</b>；产品规格以厂商官方规格书为准，钢瓶数值以钢瓶铭牌为准。</li>
        <li>标「待补/待确认」条目需向厂商或小程序导出后补全；数据以最新官方标准为准。</li>
        <li>选型留痕记录仅保存在本地浏览器（localStorage），不上传任何服务器；导出 CSV 由用户自行保管。</li>
      </ul>
      <h3 style="font-size:15px;color:var(--blue);margin:16px 0 8px">修订记录（changelog）</h3>
      <table id="aboutLog" style="font-size:13px"></table>
    </div>
  </section>
</main>
<footer>
  数据来源：① 理研计器公众号《正式上线｜理研计器微信小程序来了》（2026-12-18，403 检测对象 / 79 产品 / 8 大行业）；
  ② 理研计器官网 GD-81D 公开目标气清单与 GX-3R / GX-Force 样册（推荐检测原理均按此口径）；
  ③ 国产厂商公开资料（2026-12-21 检索）：华特气体官网、金宏气体 2023/2024 年年度报告、南大光电 natachem.com 电子特气页（多厂商匹配页全部条目带来源标注）；
  ④ 供应压力：压缩气体按钢瓶充压、液化气体按 20 °C 饱和蒸气压（行业蒸气压表 / Sigma / 化源网）；
  ⑤ 本仓库 gases.json / cylinders.json / gas_safety.json（ISO 10156、GB/T 34710.3）。
  「推荐检测原理」与「风险分组」均依照理研计器小程序口径标注（风险四分法：有毒/有害 · 可燃/爆炸 · O₂缺氧/富氧 · 半导体特殊气体）；理研公开清单未覆盖的气体标「待导出确认」。
  <b>多厂商并列、按公开参数匹配、非官方推荐、不做排序倾向</b>；本工具为教学与选型线索用途，产品规格以厂商官方规格书为准，钢瓶数值以钢瓶铭牌为准。
</footer>
<script>
const DATA = __DATA__;
const $ = (s)=>document.querySelector(s);
document.querySelectorAll('#nav button').forEach(b=>b.onclick=()=>{
  document.querySelectorAll('#nav button').forEach(x=>x.classList.remove('on'));
  document.querySelectorAll('main section').forEach(x=>x.classList.remove('on'));
  b.classList.add('on'); $('#t-'+b.dataset.t).classList.add('on');
});
const esc = (s)=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const chip = (t,cls='')=>`<span class="chip ${cls}">${esc(t)}</span>`;
const sc = DATA.scope_gases;
const ag = DATA.all_gases;

/* ---- 气体卡片（50 种全目录，九种核心在前高亮） ---- */
function renderGases(){
  const q = $('#gSearch').value.trim().toLowerCase();
  const list = ag.filter(g=>!q || (g.name+g.formula).toLowerCase().includes(q));
  $('#gasGrid').innerHTML = list.map(g=>{
    const c=g.cylinder, s=g.safety;
    const riskHtml = g.risk.map(r=>chip(r,/可燃/.test(r)?'o':/缺氧/.test(r)?'g':/半导体/.test(r)?'b':'r')).join('');
    const hint = g.formula==='Ar'?'氩气为窒息性气体，不设专用探测器，用 O₂ 传感器监测缺氧（双级 L-LL/L-H/H-HH）'
      :g.formula==='O2'?'富氧环境助燃风险，O₂ 传感器双级报警，同时关注可燃气体传感器'
      :g.formula==='H2'?'极易燃：接触燃烧式/热线半导体式主探测，泄漏探测与紧急切断必配'
      :g.is9?'优先按推荐原理选型；微可燃气体（CHF3/CH2F2/CH3F）泄漏探测必配并联动紧急切断'
      : g.principle.includes('理研')?'理研小程序导出后按其产品矩阵确认专用传感器'
      :'按理研产品矩阵选配传感器（电化学/半导体/NDIR/催化），毒性腐蚀气体向厂商确认专用方案';
    return `<div class="card"${g.is9?' style="border:2px solid var(--blue)"':''}>
    <h3>${g.is9?'<span class="tag9">核心</span> ':''}${esc(g.name)}<span class="f">${esc(g.formula)}</span></h3>
    <div class="chips">${riskHtml}${chip(g.category)}${g.is9?'<span class="chip g">九种核心</span>':''}</div>
    <div class="kv">
      <b>供应压力</b><span>${esc(g.supply_text)}</span>
      <b>推荐原理</b><span>${esc(g.principle)||'<i style="color:#5b6b7a">理研小程序导出待确认</i>'}</span>
      <b>钢瓶</b><span>${c?esc(c.name)+' · '+c.cyl_l+' L · '+(c.fill_bar?c.fill_bar+' bar':c.fill_kg+' kg'):'—'} ≈ <b>${c?c.nm3:'—'} Nm³</b></span>
      <b>安全浓度</b><span>${s?`Tci ${s.tci==null?'—':(s.tci*100).toFixed(1)+'%'} · LEL ${s.lel==null?'—':(s.lel*100).toFixed(1)+'%'} · UEL ${s.uel==null?'—':(s.uel*100).toFixed(1)+'%'}`:'数据待补，见安全浓度页'}</span>
      <b>备注</b><span>${esc(g.notes||'—')}</span>
    </div>
    ${g.is9||g.formula==='Ar'||g.formula==='O2'||g.formula==='H2'?`<div class="hint">选型提示：${esc(hint)}</div>`:''}
  </div>`;
  }).join('') || '<p class="sub">无匹配气体</p>';
}
$('#gSearch').addEventListener('input', renderGases);
renderGases();

/* ---- 产品匹配 ---- */
const pGasSel=$('#pGas');
sc.forEach(g=>{const o=document.createElement('option');o.value=g.formula;o.textContent=g.name+' '+g.formula;pGasSel.appendChild(o);});
function renderProducts(){
  const q=$('#pSearch').value.trim().toLowerCase(),
        ty=$('#pType').value, gs=$('#pGas').value;
  const rows=DATA.products.filter(p=>{
    if(ty&&p.type!==ty)return false;
    if(gs&&!p.scope_gas.includes(gs))return false;
    if(!q)return true;
    return (p.model+p.principle+p.targets+p.use).toLowerCase().includes(q);
  });
  $('#pTable').innerHTML=`<tr><th>型号</th><th>形态</th><th>检测原理</th><th>取样方式</th><th>覆盖气体(本工具范围)</th><th>应用要点</th></tr>`+
    rows.map(p=>`<tr><td><b>${esc(p.model)}</b></td><td>${esc(p.type)}</td><td>${esc(p.principle)}</td><td>${esc(p.sampling)}</td>
      <td>${p.scope_gas.length?p.scope_gas.map(f=>{const g=sc.find(x=>x.formula===f);return g?esc(g.name):f}).join('、'):'<span class="warn">不直接覆盖</span>'}${p.other?`<br><span class="warn">${esc(p.other)}</span>`:''}</td>
      <td>${esc(p.use)}</td></tr>`).join('')||'<tr><td colspan="6">无匹配产品</td></tr>';
  $('#pNote').textContent=`已核实 ${DATA.products.length} 款（理研小程序公告口径共 79 款；其余 71 款需小程序导出或厂商资料补全后追加到 data/riken_products.json）。`;
}
['input','change'].forEach(ev=>{$('#pSearch').addEventListener(ev,renderProducts);$('#pType').addEventListener(ev,renderProducts);pGasSel.addEventListener(ev,renderProducts);});
renderProducts();

/* ---- 多厂商匹配 ---- */
const vNames = DATA.vendors.map(v=>v.name);
const vSel=$('#vVendor');
vNames.forEach(n=>{const o=document.createElement('option');o.value=n;o.textContent=n;vSel.appendChild(o);});
const vMap = {};  // formula -> [{vendor, product, grade, source}]
DATA.vendor_gases.forEach(v=>{(vMap[v.formula]=vMap[v.formula]||[]).push(v);});
function gasName(f){const g=sc.find(x=>x.formula===f)||ag.find(x=>x.formula===f);return g?(g.name+' '+f):f;}
function renderVendors(){
  const q=$('#vSearch').value.trim().toLowerCase(), vf=$('#vVendor').value;
  const gases=Object.keys(vMap).filter(f=>{
    if(vf&&!vMap[f].some(v=>v.vendor===vf))return false;
    if(!q)return true;
    return f.toLowerCase().includes(q)||vMap[f].some(v=>(v.vendor+v.product+v.grade).toLowerCase().includes(q));
  });
  $('#vTable').innerHTML=`<tr><th>气体</th><th>${esc(vNames[0])}</th><th>${esc(vNames[1])}</th><th>${esc(vNames[2])}</th></tr>`+
    gases.map(f=>{
      const cell=v=>{const e=vMap[f].find(x=>x.vendor===v);return e?`<span class="ok">${esc(e.product)}</span><br><span style="font-size:11.5px;color:#5b6b7a">${esc(e.grade)}<br>来源：${esc(e.source)}</span>`:'<span style="color:#c8d2da">—</span>';};
      return `<tr><td><b>${esc(gasName(f))}</b></td>${vNames.map(cell).join('')}</tr>`;
    }).join('')||'<tr><td colspan="4">无匹配气体</td></tr>';
  $('#vNote').textContent=`共 ${DATA.vendor_gases.length} 条供应记录、覆盖 ${Object.keys(vMap).length} 种气体；「—」= 公开资料未检索到该厂商该气体条目，欢迎厂商补充（AI 初筛 + 人工复核后入库）。`;
}
$('#vCards').innerHTML=DATA.vendors.map(v=>`<div class="card">
  <h3>${esc(v.name)}</h3>
  <div class="chips">${v.tags.map(t=>chip(t)).join('')}</div>
  <div class="kv"><b>厂商定位</b><span>${esc(v.profile)}</span>
    <b>代表产品</b><span>${esc(v.products)}</span>
    <b>资料来源</b><span>${esc(v.source)}</span></div>
</div>`).join('');
['input','change'].forEach(ev=>{$('#vSearch').addEventListener(ev,renderVendors);vSel.addEventListener(ev,renderVendors);});
renderVendors();

/* ---- 行业工艺 ---- */
$('#indWrap').innerHTML=DATA.industries.map(ind=>`<div class="ind-card">
  <h3>${ind.icon} ${esc(ind.name)}</h3>
  <div class="procs">${ind.processes.map(pr=>`<div class="proc">${esc(pr.name)}</div>
    <div class="gas-line">${(pr.gases||[]).map(g=>{
      const is9=sc.some(s=>s.name===g||s.formula===g||(g.includes('O₂')&&s.formula==='O2'));
      return `<span class="${is9?'tag9':''}">${esc(g)}</span>`}).join(' ')}</div>`).join('')}</div>
</div>`).join('');

/* ---- 钢瓶换算 ---- */
const cSel=$('#cSel');
DATA.cylinders.forEach((c,i)=>{const o=document.createElement('option');o.value=i;o.textContent=`${c.name} ${c.formula} · ${c.cyl_l}L`;cSel.appendChild(o);});
function recompute(){
  const c=DATA.cylinders[cSel.value], L=parseFloat($('#cylL').value)||0, F=parseFloat($('#fill').value)||0;
  $('#fillUnit').textContent=c.type==='compressed'?'bar':'kg';
  if(isNaN(L)||isNaN(F)||L<=0||F<=0){$('#cResult').textContent='—';$('#cNote').textContent='';return;}
  let nm3, note;
  if(c.type==='compressed'){nm3=L*F/1.01325;note=`压缩气体：Nm³ ≈ ${L} L × ${F} bar ÷ 1.01325 ≈ ${nm3.toFixed(1)} Nm³（标准状态）`;}
  else{nm3=F*22.414/c.molar_mass;note=`液化气体：Nm³ ≈ ${F} kg × 22.414 ÷ ${c.molar_mass} g/mol ≈ ${nm3.toFixed(1)} Nm³（按理想气体估算）`;}
  $('#cResult').textContent=nm3.toFixed(1)+' Nm³';
  $('#cNote').textContent=note+'。实际以钢瓶铭牌与供应商规格为准。';
}
cSel.onchange=recompute;$('#cylL').oninput=recompute;$('#fill').oninput=recompute;
recompute();
$('#cTable').innerHTML=`<tr><th>气体</th><th>化学式</th><th>类型</th><th>容积(L)</th><th>充压/充装量</th><th>满瓶约Nm³</th><th>备注</th></tr>`+
  DATA.cylinders.map((c,i)=>{
    const is9=sc.some(s=>s.formula===c.formula);
    const fill=c.type==='compressed'?c.fill_bar+' bar':c.fill_kg+' kg';
    const nm3=c.type==='compressed'?(c.cyl_l*c.fill_bar/1.01325).toFixed(1):(c.fill_kg*22.414/c.molar_mass).toFixed(1);
    return `<tr${is9?' style="background:#e8f1f6"':''}><td><b>${esc(c.name)}</b>${is9?' <span class="tag9">特种气体</span>':''}</td>
      <td style="font-family:Consolas,monospace">${esc(c.formula)}</td><td>${c.type==='compressed'?'压缩':'液化'}</td>
      <td>${c.cyl_l}</td><td>${fill}</td><td><b>${nm3}</b></td><td style="font-size:12px;color:#5b6b7a">${esc(c.note||'')}</td></tr>`;
  }).join('');

/* ---- 安全浓度 ---- */
function renderSafety(){
  const q=$('#sSearch').value.trim().toLowerCase();
  const rows=DATA.safety.filter(g=>!q||(g.name+g.en+g.formula||'').toLowerCase().includes(q));
  const pct=v=>v==null?'—':(v*100).toFixed(1)+'%';
  $('#sTable').innerHTML=`<tr><th>气体</th><th>化学式</th><th>分组</th><th>Tci</th><th>LEL</th><th>UEL</th><th>来源备注</th></tr>`+
    rows.map(g=>`<tr><td><b>${esc(g.name)}</b>${g.en?'<br><span style="color:#5b6b7a;font-size:11.5px">'+esc(g.en)+'</span>':''}</td>
      <td style="font-family:Consolas,monospace">${esc(g.formula||'')}</td><td>${esc(g.category)}</td>
      <td>${g.tci==null?'—':(g.tci*100).toFixed(1)+'%'}</td><td>${pct(g.lel)}</td><td>${pct(g.uel)}</td><td style="font-size:12px;color:#5b6b7a">${esc(g.note||'')}</td></tr>`).join('')||'<tr><td colspan="7">无匹配气体</td></tr>';
}
$('#sSearch').addEventListener('input',renderSafety);renderSafety();

/* ---- 选型留痕（localStorage + CSV 导出） ---- */
const rGas=$('#rGas');
ag.forEach(g=>{const o=document.createElement('option');o.value=g.formula;o.textContent=(g.is9?'【核心】':'')+g.name+' '+g.formula;rGas.appendChild(o);});
const RKEY='sgst_records_v1';
function loadRecs(){try{return JSON.parse(localStorage.getItem(RKEY))||[]}catch(e){return[]}}
function saveRecs(rs){localStorage.setItem(RKEY,JSON.stringify(rs));}
let recs=loadRecs();
function renderRecs(){
  $('#rTable').innerHTML=recs.length?`<tr><th>时间</th><th>气体</th><th>记录类型</th><th>型号 / 产品</th><th>备注</th><th>操作</th></tr>`+
    recs.map((r,i)=>`<tr><td style="font-size:12px">${esc(r.time)}</td><td><b>${esc(r.gas)}</b></td><td>${esc(r.type)}</td><td>${esc(r.item)}</td><td style="font-size:12px;color:#5b6b7a">${esc(r.note||'')}</td>
      <td><button data-del="${i}" style="border:0;background:none;color:var(--red);cursor:pointer;font-size:12.5px">删除</button></td></tr>`).join('')
    :'<tr><td colspan="6" style="color:#5b6b7a">暂无选型记录——在上方「记入选型」记录每次选型动作，导出 CSV 留档。</td></tr>';
  document.querySelectorAll('#rTable button[data-del]').forEach(b=>b.onclick=()=>{
    recs.splice(+b.dataset.del,1);saveRecs(recs);renderRecs();
    $('#rMsg').textContent='已删除 1 条记录。';
  });
}
$('#rAdd').onclick=()=>{
  const gas=rGas.value, type=$('#rType').value, item=$('#rItem').value.trim(), note=$('#rNote').value.trim();
  if(!item){$('#rMsg').textContent='请填写「型号 / 产品」。';return;}
  recs.push({time:new Date().toLocaleString('zh-CN'),gas,type,item,note});
  saveRecs(recs);renderRecs();
  $('#rItem').value='';$('#rNote').value='';
  $('#rMsg').textContent=`已记录：${gas} · ${type} · ${item}（共 ${recs.length} 条）。`;
};
$('#rExport').onclick=()=>{
  if(!recs.length){$('#rMsg').textContent='暂无记录可导出。';return;}
  const head=['时间','气体','记录类型','型号/产品','备注'];
  const lines=[head.join(',')].concat(recs.map(r=>[r.time,r.gas,r.type,r.item,(r.note||'').replace(/,/g,'，')].map(v=>'"'+String(v).replace(/"/g,'""')+'"').join(',')));
  const blob=new Blob(['\\ufeff'+lines.join('\\r\\n')],{type:'text/csv;charset=utf8'});
  const a=document.createElement('a');a.href=URL.createObjectURL(blob);
  a.download=`选型留痕_${new Date().toISOString().slice(0,10)}.csv`;a.click();URL.revokeObjectURL(a.href);
  $('#rMsg').textContent=`已导出 ${recs.length} 条记录（CSV，Excel 可直接打开）。`;
};
$('#rClear').onclick=()=>{
  if(!recs.length)return;
  if(confirm(`确定清空全部 ${recs.length} 条选型记录？此操作不可恢复。`)){recs=[];saveRecs(recs);renderRecs();$('#rMsg').textContent='记录已清空。';}
};
renderRecs();

/* ---- 数据来源与声明（changelog） ---- */
$('#aboutLog').innerHTML=`<tr><th>版本</th><th>日期</th><th>更新内容</th></tr>`+
  [['v1.2','2026-12-21','V1 完成：新增「选型留痕」页签（记录+CSV 导出，A1 付费核心）与「数据来源与声明」页签（来源可溯源+免责声明+changelog）'],
   ['v1.1','2026-12-21','新增「多厂商匹配」页签（华特/金宏/南大光电 20 条供应记录，带来源）；修复厂商名口径与模板转义两处 bug'],
   ['v1.0','2026-12-18','首次发布：50 种特种气体全目录 × 理研产品匹配 × 行业工艺反查 × 钢瓶换算 × 安全浓度（5 页签）']
  ].map(r=>`<tr><td><b>${esc(r[0])}</b></td><td>${esc(r[1])}</td><td>${esc(r[2])}</td></tr>`).join('');
</script>
</body>
</html>
"""

about_sources = "".join(f"<li>{esc(s)}</li>" for s in dataset["meta"]["sources"])
html = html.replace("__ABOUT_SOURCES__", about_sources)
html = html.replace("__DATA__", json.dumps(dataset, ensure_ascii=False, separators=(",", ":")))
out_html = os.path.join(WEB, "specialty-gas-selection.html")
with open(out_html, "w", encoding="utf8") as f:
    f.write(html)
print("wrote", out_html, len(html), "bytes")

# ---------------------------------------------------------------- 2) Excel
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def gas_cn(formula):
    for g in gases:
        if g["formula"] == formula:
            return g.get("name", formula)
    for c in cylinders:
        if c["formula"] == formula:
            return c["name"]
    return CN.get(formula, formula)

wb = Workbook()
HDR = PatternFill("solid", fgColor="006699")
HDRF = Font(color="FFFFFF", bold=True, size=11)
THIN = Border(*[Side(style="thin", color="D5DEE6")] * 4)
WARNF = Font(color="C0392B", bold=True)

def style_sheet(ws, widths, freeze="A2"):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for cell in ws[1]:
        cell.fill, cell.font, cell.border = HDR, HDRF, THIN
        cell.alignment = Alignment(vertical="center")
    ws.freeze_panes = freeze

# Sheet1 特种气体全目录（50 种）
ws = wb.active
ws.title = "特种气体全目录"
ws.append(["气体", "化学式", "核心", "类别", "供应压力（充压/蒸气压）", "风险分组", "推荐检测原理", "钢瓶规格", "满瓶约Nm³", "Tci", "LEL", "UEL", "备注"])
for g in all_gases:
    c, s = g["cylinder"], g["safety"]
    ws.append([g["name"], g["formula"], "★九种核心" if g["is9"] else "",
               g["category"], g["supply_text"],
               "、".join(g["risk"]) or "—",
               g["principle"] or "理研小程序导出待确认",
               f"{c['name']} {c['cyl_l']}L {'充压'+str(c['fill_bar'])+'bar' if c['type']=='compressed' else '充装'+str(c['fill_kg'])+'kg'}",
               c["nm3"],
               s["tci"] if s and s["tci"] is not None else "—",
               s["lel"] if s and s["lel"] is not None else "—",
               s["uel"] if s and s["uel"] is not None else "—",
               g["notes"]])
style_sheet(ws, [18, 10, 11, 14, 12, 18, 38, 24, 11, 8, 8, 8, 28])

# Sheet2 理研产品匹配
ws = wb.create_sheet("理研产品匹配")
ws.append(["型号", "形态", "检测原理", "取样方式", "目标气体", "覆盖本工具九气体", "应用要点", "资料来源"])
for p in PRODUCTS:
    ws.append([p["model"], p["type"], p["principle"], p["sampling"], p["targets"],
               "、".join(p["scope_gas"]) or "不直接覆盖", p["use"], p["source"]])
style_sheet(ws, [12, 9, 44, 22, 40, 18, 34, 40])

# Sheet2b 多厂商匹配（国产电子特气供应矩阵）
ws = wb.create_sheet("多厂商匹配")
ws.append(["厂商", "气体", "产品", "等级/规格", "资料来源"])
for v in VENDOR_GASES:
    ws.append([v["vendor"], gas_cn(v["formula"]), v["product"], v["grade"], v["source"]])
for vinfo in VENDORS:
    ws.append([f"【厂商卡】{vinfo['name']}", "", vinfo["products"], "；".join(vinfo["tags"]), vinfo["source"]])
style_sheet(ws, [16, 12, 34, 30, 40])

# Sheet3 行业工艺映射
ws = wb.create_sheet("行业工艺映射")
ws.append(["行业", "工艺", "关联气体（蓝底=九种特种气体）"])
for ind in INDUSTRIES:
    for pr in ind["processes"]:
        ws.append([ind["name"], pr["name"], "、".join(pr["gases"])])
style_sheet(ws, [18, 20, 80])

# Sheet4 钢瓶换算（50 种）
ws = wb.create_sheet("钢瓶换算")
ws.append(["气体", "化学式", "摩尔质量", "类型", "钢瓶容积(L)", "充压(bar)/充装量(kg)", "满瓶约Nm³", "备注"])
for c in cylinders:
    if c["type"] == "compressed":
        nm3 = round(c["cyl_l"] * c["fill_bar"] / 1.01325, 1)
        fill = f'{c["fill_bar"]} bar'
    else:
        nm3 = round(c["fill_kg"] * 22.414 / c["molar_mass"], 1)
        fill = f'{c["fill_kg"]} kg'
    ws.append([c["name"], c["formula"], c["molar_mass"], "压缩" if c["type"] == "compressed" else "液化",
               c["cyl_l"], fill, nm3, c.get("note", "")])
style_sheet(ws, [20, 10, 11, 8, 12, 18, 12, 26])

# Sheet5 安全浓度（80 种）
ws = wb.create_sheet("安全浓度")
ws.append(["气体", "英文名", "化学式", "分组", "Tci", "LEL", "UEL", "来源备注"])
for g in safety:
    ws.append([g["name"], g.get("en", ""), g.get("formula", ""), g["category"],
               g.get("tci") if g.get("tci") is not None else "—",
               g.get("lel") if g.get("lel") is not None else "—",
               g.get("uel") if g.get("uel") is not None else "—",
               g.get("note", "")])
style_sheet(ws, [16, 16, 10, 10, 9, 9, 9, 44])

out_xlsx = os.path.join(EXPORTS, "特种气体选型速查表.xlsx")
wb.save(out_xlsx)
print("wrote", out_xlsx)
