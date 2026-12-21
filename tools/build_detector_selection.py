#!/usr/bin/env python3
"""从 cylinders.json 生成气柜/VMB泄漏侦测器选型矩阵与文档。"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CYLINDERS = ROOT / "data" / "cylinders.json"
OUT_JSON = ROOT / "data" / "leak_detection_matrix.json"
OUT_DOC = ROOT / "docs" / "gas-leak-detector-selection.md"

# A=官方公开资料明确列出；B=原理/平台可行但需按气体、量程、标气确认；C=间接指示或特殊定制；-=不宜/未验证
# FTIR: yes=可多组分筛查；limited=原理可行但非一级报警；no=无红外活性/不宜
M = {
    "N2": ("窒息", "氧电池监测O2；不做N2直接探测", "密闭间低位/人员呼吸区", "B", "B", "B", "no", "惰性气体本身无专用安全探头；以缺氧保护为准。"),
    "O2": ("富氧/缺氧", "伽伐尼氧电池", "气柜/VMB排风口及房间呼吸区", "A", "A", "A", "no", "富氧火灾风险与缺氧风险同时考虑。"),
    "Ar": ("窒息", "氧电池监测O2；不做Ar直接探测", "密闭间低位", "B", "B", "B", "no", "氩气重于空气，易在低处积聚。"),
    "H2": ("极易燃/轻质", "NDIR或热导/热线半导体；催化燃烧需防中毒", "释放源上方+厂房最高点", "B", "A", "A", "no", "FTIR无红外活性；不能用普通催化探头覆盖剧毒氢化物。"),
    "He": ("窒息/轻质", "氧电池监测O2；场可用热导检漏", "释放源上方+最高点", "B", "B", "B", "no", "FTIR不可测；便携热导检漏适合维护。"),
    "Ne": ("窒息/轻质", "氧电池监测O2", "释放源上方+最高点", "B", "B", "B", "no", "相对密度<0.75，布点应高位。"),
    "Kr": ("窒息/重质", "氧电池监测O2", "密闭间低位", "B", "B", "B", "no", "FTIR不可测。"),
    "Xe": ("窒息/重质", "氧电池监测O2", "密闭间低位", "B", "B", "B", "no", "FTIR不可测；麻醉性亦需评估。"),
    "Air": ("非危险介质", "一般不设泄漏探测；关注系统异常", "不适用", "-", "-", "-", "no", "空气泄漏不作为有毒/可燃泄漏报警对象。"),
    "CO": ("剧毒+可燃", "专用电化学CO优先；NDIR备用", "柜排风口+低位", "B", "A", "A", "limited", "必须按毒性设报警，不可按LEL设点。"),
    "NO": ("毒性+氧化", "专用电化学NO/NO2", "柜排风口+低位", "B", "B", "A", "limited", "NO在空气中转NO2；取样线和转化误差需确认。"),
    "NF3": ("强温室/稳定性含氟", "热裂解→HF电化学；PAS/NDIR/FTIR", "柜排风口+低位", "A", "A", "A", "limited", "裸电化学通常测不到；热裂解受溶剂与湿度干扰。"),
    "CF4": ("窒息/强温室", "NDIR/PAS/FTIR+O2缺氧；部分方案热裂解", "柜排风口+低位+O2", "B", "B", "B", "limited", "FTIR可筛查，ppb级一级报警不可依赖。"),
    "C2F6": ("窒息/强温室", "NDIR/PAS/FTIR+O2缺氧", "柜排风口+低位+O2", "B", "B", "B", "limited", "需确认具体传感器与量程。"),
    "C3F8": ("窒息/强温室", "NDIR/PAS/FTIR+O2缺氧", "柜排风口+低位+O2", "B", "B", "B", "limited", "COSMOS公开固定式清单未列该气体，需定制确认。"),
    "CHF3": ("可燃+毒性", "专用电化学/热裂解+HF EC；NDIR备用", "柜排风口+低位", "B", "B", "B", "limited", "按毒性与可燃性双重判据，取更严报警值。"),
    "CH2F2": ("可燃+稳定性含氟", "热裂解→HF电化学/NDIR/PAS", "柜排风口+低位", "A", "B", "B", "limited", "汉威公开资料明确热裂解覆盖。"),
    "CH3F": ("可燃+稳定性含氟", "热裂解→HF电化学/NDIR/PAS", "柜排风口+低位", "A", "B", "B", "limited", "汉威公开资料明确热裂解覆盖。"),
    "C4F8": ("窒息/强温室", "NDIR/PAS/FTIR+O2缺氧；热裂解方案需确认", "柜排风口+低位+O2", "B", "B", "B", "limited", "与C4F6不同，勿混用选型结论。"),
    "C4F6": ("可燃+稳定性含氟", "热裂解→HF电化学/PAS/NDIR", "柜排风口+低位", "A", "B", "B", "limited", "汉威公开资料明确热裂解覆盖。"),
    "C5F8": ("窒息/强温室", "热裂解→HF电化学/PAS/NDIR", "柜排风口+低位+O2", "A", "B", "B", "limited", "汉威公开资料明确热裂解覆盖。"),
    "SF6": ("窒息/极强温室", "NDIR/PAS/FTIR+O2缺氧", "柜排风口+低位+O2", "B", "B", "B", "limited", "优先红外/光声，避免把温室气体当普通可燃气体。"),
    "SiH4": ("自燃+剧毒", "专用电化学/热线半导体/NDIR+火焰探测", "柜排风口+低位；高风险柜内冗余", "A", "A", "B", "limited", "管道报警≤50 ppm且联锁切断；环境报警≤5 ppm。"),
    "PH3": ("剧毒+可燃", "ppb级专用电化学或化学纸带", "柜排风口+离地0.3–0.5 m", "B", "A", "B", "limited", "按毒性设点；10%LEL远高于接触限值，绝不可用。"),
    "B2H6": ("自燃+剧毒", "ppb级专用电化学/化学纸带", "柜排风口+低位", "B", "A", "B", "limited", "需确认无氢交叉干扰的专用芯体。"),
    "GeH4": ("自燃+剧毒", "ppb级专用电化学/化学纸带", "柜排风口+低位", "B", "A", "A", "limited", "Honeywell ASH卡匣公开覆盖砷烷/锗烷。"),
    "AsH3": ("剧毒", "ppb级专用电化学或化学纸带", "柜排风口+离地0.3–0.5 m", "A", "A", "A", "limited", "一级报警常需≤0.025 ppm；FTIR不能承担。"),
    "BF3": ("剧毒+腐蚀", "专用酸性气电化学/水解→HF EC", "柜排风口+低位", "B", "B", "B", "limited", "遇湿生成HF；不要与NF3传感器混用。"),
    "ClF": ("极强氧化+腐蚀", "卤素专用电化学或定制FTIR/PAS", "柜排风口+低位", "B", "B", "B", "limited", "ClF≠ClF3；COSMOS公开清单为ClF3，不可直接套用。"),
    "F2": ("强氧化+剧毒+腐蚀", "F2专用电化学", "柜排风口+低位", "B", "A", "B", "no", "FTIR不可测；材质与交叉干扰是选型重点。"),
    "WF6": ("剧毒+腐蚀/遇湿HF", "水解→HF电化学/专用FTIR", "柜排风口+低位", "B", "B", "B", "limited", "常温可凝，采样线需防凝与兼容。"),
    "CH4": ("易燃/轻质", "NDIR %LEL优先；催化燃烧可用", "释放源上方+最高点", "B", "B", "A", "limited", "FTIR可定性但常规不作一级LEL报警。"),
    "C2H4": ("易燃", "NDIR %LEL/催化燃烧", "柜排风口+释放源附近", "B", "B", "A", "limited", "按具体气体标定，不能只按甲烷通用曲线。"),
    "C2H2": ("极易燃/分解风险", "NDIR %LEL；催化燃烧需谨慎", "柜排风口+释放源附近", "B", "B", "A", "limited", "丙酮填料瓶，注意丙酮蒸气干扰。"),
    "C3H8": ("易燃/重质", "NDIR %LEL/催化燃烧", "柜排风口+低位", "B", "B", "A", "limited", "按丙烷标定。"),
    "C4H10": ("易燃/重质", "NDIR %LEL/催化燃烧", "柜排风口+低位", "B", "B", "A", "limited", "按丁烷标定。"),
    "CO2": ("窒息", "NDIR CO2，报警5000 ppm", "柜排风口+低位/人员区", "B", "B", "A", "limited", "GB 50646建议CO2报警值5000 ppm。"),
    "NH3": ("毒性+可燃+刺激", "NH3专用电化学", "释放源上方+柜排风口", "A", "A", "A", "limited", "轻质且强吸附，取样管材质与长度要验证。"),
    "N2O": ("氧化+麻醉/窒息", "专用NDIR或Midas N2O卡匣", "柜排风口+人员区", "B", "B", "A", "limited", "不得按普通不可燃气处理。"),
    "Cl2": ("剧毒+腐蚀+氧化", "Cl2专用电化学", "柜排风口+离地0.3–0.5 m", "A", "A", "A", "no", "FTIR不可测；需卤素交叉灵敏度表。"),
    "HCl": ("毒性+强腐蚀", "HCl专用电化学", "柜排风口+低位", "B", "A", "A", "limited", "强吸附/易溶湿气，采样线需短且防凝。"),
    "H2S": ("剧毒+易燃", "H2S专用电化学", "柜排风口+低位", "A", "A", "A", "limited", "按毒性优先设报警，同时具备可燃风险。"),
    "SO2": ("毒性+腐蚀", "SO2专用电化学", "柜排风口+低位", "B", "B", "A", "limited", "COSMOS公开便携目录有SO2，固定式需确认。"),
    "BCl3": ("剧毒+腐蚀/遇水分解", "水解→HCl EC/专用FTIR/PAS", "柜排风口+低位", "B", "B", "B", "limited", "严禁常规管道直接接湿式电化学；需干法取样或专用方案。"),
    "TiCl4": ("腐蚀/遇水剧烈水解", "水解→HCl EC/FTIR", "柜排风口+低位", "B", "B", "B", "limited", "常温液体，重点监测蒸气与水解产物。"),
    "SiCl4": ("腐蚀/遇水水解HCl", "水解→HCl EC/FTIR", "柜排风口+低位", "B", "B", "B", "limited", "采样线防堵、防凝。"),
    "SiH2Cl2": ("自燃+毒性+腐蚀", "专用电化学（二氯硅烷卡匣）", "柜排风口+低位", "B", "A", "B", "limited", "COSMOS PS-7公开满量程25 ppm。"),
    "SiHCl3": ("易燃+腐蚀/遇水水解", "水解→HCl EC/专用FTIR", "柜排风口+低位", "B", "B", "B", "limited", "沸点较高，需确认采样线加热与吸附损失。"),
    "POCl3": ("剧毒+腐蚀/遇水分解", "水解→HCl EC/FTIR", "柜排风口+低位", "B", "B", "B", "limited", "常温液体，需特殊取样与材质确认。"),
    "PCl3": ("剧毒+腐蚀/遇水分解", "水解→HCl EC/FTIR", "柜排风口+低位", "B", "B", "B", "limited", "常温液体，需特殊取样与材质确认。"),
}

LEGEND = {
    "vendor": {
        "A": "厂商公开资料明确列出该气体或对应专用传感方案",
        "B": "原理或平台可行，但须按具体气体、量程、标气与响应时间向厂商确认",
        "C": "仅间接指示或需特殊定制，不作主探测方案",
        "-": "公开资料不支持或不宜作为该气体主探测方案",
    },
    "ftir": {
        "limited": "有红外活性、可多组分筛查，但不作为ppb级一级报警主探测器",
        "no": "无红外活性或不宜使用FTIR，需配专用传感器",
    },
}

MODELS = [
    {
        "brand": "汉威",
        "model": "GD-HS10（+GD-PU10/NDIR/EC/TDLAS）",
        "position": "气柜/VMB排风口泵吸单点，30 m内",
        "strength": "EC/催化/NDIR/激光模块化；PU10可将NF3、C4F6、C5F8、CH2F2、CH3F等裂解为HF；标配PoE+4–20mA，3路继电器；国产化与本地服务。",
        "limit": "官方指标EC T90<60 s、催化T90<30 s；若按GB 50646吸入式毒性<20 s/可燃<15 s验收，必须取得更快芯体与含管线总响应测试证据。公开资料未给完整逐气型号清单。",
        "source": "https://hanwei.cn/safe_detail_1/609.html",
    },
    {
        "brand": "汉威",
        "model": "GTQ-BS01 / VOCScan800",
        "position": "设备间/厂务区域扩散式可燃、毒气、O2；VOCScan800用于VOC/AMC场景",
        "strength": "GTQ-BS01支持催化/EC/IR/激光/PID/半导体，IP67，Ex db IIC T6 Gb；常见气体T90≤15 s。",
        "limit": "属于区域/扩散式，不应替代气柜、VMB排风管口的强制泵吸监测点。",
        "source": "https://hanwei.cn/safe_detail_1/594.html",
    },
    {
        "brand": "COSMOS",
        "model": "PS-8N / PS-8M / PS-8S（PS-7为上一代）",
        "position": "半导体气柜、VMB、排风管、工艺设备泵吸监测",
        "strength": "0.5 L/min恒流泵吸、预校准可换传感单元、PoE/Modbus-TCP；PS-8支持主机+子机扩展。PS-7公开气体清单覆盖SiH4、PH3、B2H6、AsH3、GeH4、SiH2Cl2、NF3（热裂解）、H2、O2、HCl、F2、Cl2等。",
        "limit": "PS-8官方页面标称毒性报警延迟≤60 s（1.6倍设定值），与GB 50646吸入式毒性<20 s存在差距；必须按项目验收口径实测确认。PS-8非防爆。",
        "source": "https://www.newcosmos-europe.com/images/manuals/NC/ENG/GAE-178-00%20PS-8%20Instruction%20Manual%20for%20Installation%20-%20DECEMBER%202024.pdf",
    },
    {
        "brand": "COSMOS",
        "model": "KD-12II / XP-703DIII / XPS-7II",
        "position": "KD-12II区域扩散式；XP-703DIII/XPS-7II便携检漏",
        "strength": "KD-12II隔爆、就地数显；XP-703DIII可查AsH3/PH3/B2H6/SiH4/H2微量泄漏；XPS-7II可换传感组件并支持NF3。",
        "limit": "便携机用于巡检和定位，不替代固定式连续监测；扩散式KD-12II不能替代排风口采样点。",
        "source": "https://new-cosmos.com.cn/product_1/354.html",
    },
    {
        "brand": "霍尼韦尔",
        "model": "Midas / Midas-S1 / Midas-M",
        "position": "机台旁、气柜、VMB单点或多点泵吸监测",
        "strength": "35+气体、预校准智能传感盒、采样至30 m、500 mL/min、运输时间2–30 s、PoE、Modbus/TCP、3继电器、可选热解模块。",
        "limit": "运输时间上限30 s，未必满足GB 50646吸入式<20/<15 s；须结合具体传感盒T90与管长做总响应验证。",
        "source": "https://automation.honeywell.com/cn/zh/products/gas-and-flame-detection/high-tech-and-semiconductor/midas-gas-detector",
    },
    {
        "brand": "霍尼韦尔",
        "model": "Vertex-C / Vertex / VC4 / SPM-Flex",
        "position": "大型晶圆厂几十至上百点集中式ppb级毒性气体监测；SPM-Flex便携巡检",
        "strength": "Chemcassette化学纸带比色，ppb级、色斑可留证；Vertex-C最多96点、2.2 LPM/点，旧Vertex最多72点/120 m。",
        "limit": "纸带为耗材，运行成本高；须按目标气体确认对应Chemcassette型号和量程，不宜用于普通大宗可燃气。",
        "source": "https://www.honeywell.com.cn/cn/zh/solutions/browse-by-business/industrial-automation/process-measurement-control/high-tech-and-semiconductor/honeywell-vertex-c-cn",
    },
    {
        "brand": "霍尼韦尔",
        "model": "Sensepoint XCD / XRL",
        "position": "一般工业区域与防爆区的可燃、常见毒气、O2监测",
        "strength": "催化/NDIR/EC，IP66，防爆外壳，4–20 mA、继电器、Modbus；XRL支持蓝牙维护。",
        "limit": "公开常见气体清单有限（LEL、O2、CO、H2S、NH3、Cl2、NO、NO2、SO2、CO2等），不能覆盖AsH3/PH3等剧毒特气。",
        "source": "https://www.honeywell.com.cn/cn/zh/products-services/industrial-automation/process-measurement-control/industrial-fixed/sensepoint-xcd",
    },
    {
        "brand": "霍尼韦尔",
        "model": "ACM 150G2 FTIR",
        "position": "多组分混合工艺气/尾气广谱筛查与溯源",
        "strength": "集中式FTIR，公开资料称最多40点、单点最多识别约15种气体，支持Modbus/Profibus/OPC。",
        "limit": "红外无活性气体不可测；对ppb级PH3/AsH3一级报警不适合，需电化学或纸带。",
        "source": "https://www.honeywell.com.cn/products-services/industrial-automation/process-measurement-control/high-tech-and-semiconductor",
    },
]

SOURCES = [
    ("GB 50646-2020《特种气体系统工程技术标准》（条文参考）", "https://www.jianbiaoku.com/webarbs/book/154109/4481863.shtml", "监控点、报警值、响应时间、布点高度、硅烷专项及联锁要求"),
    ("汉威 GD-HS10 官方产品页", "https://hanwei.cn/safe_detail_1/609.html", "原理、30 m泵吸、PoE/4–20mA、50余种气体"),
    ("汉威热裂解方案官方新闻", "https://hanwei.cn/news_detail/159.html", "GD-PU10裂解NF3/C5F8/C4F6/CH2F2/CH3F为HF"),
    ("汉威 GTQ-BS01 官方产品页", "https://hanwei.cn/safe_detail_1/594.html", "区域式可燃/毒气/O2探测器规格"),
    ("New Cosmos PS-7 官方产品页", "https://newcosmos-europe.com/component/content/article/76-ps-7-series-single-channel-gas-detector.html?catid=8&Itemid=101", "23种气体满量程、采样流量、尺寸、认证"),
    ("New Cosmos PS-8 安装手册", "https://www.newcosmos-europe.com/images/manuals/NC/ENG/GAE-178-00%20PS-8%20Instruction%20Manual%20for%20Installation%20-%20DECEMBER%202024.pdf", "用于气柜/排风管/工作区、通讯与输出"),
    ("COSMOS XP-703DIII 中国官网", "https://new-cosmos.com.cn/product_1/354.html", "便携检漏气体与泄漏量"),
    ("Honeywell Midas 官方产品页", "https://automation.honeywell.com/cn/zh/products/gas-and-flame-detection/high-tech-and-semiconductor/midas-gas-detector", "35+气体、30 m、PoE、Modbus/TCP、热解模块"),
    ("Honeywell Vertex-C 官方产品页/数据表", "https://www.honeywell.com.cn/cn/zh/solutions/browse-by-business/industrial-automation/process-measurement-control/high-tech-and-semiconductor/honeywell-vertex-c-cn", "ppb纸带、96点、2.2 LPM"),
    ("Honeywell Sensepoint XCD 官方产品页", "https://www.honeywell.com.cn/cn/zh/products-services/industrial-automation/process-measurement-control/industrial-fixed/sensepoint-xcd", "可燃/毒气/O2、IP66、防爆与输出"),
    ("Honeywell 高科技与半导体产品页", "https://www.honeywell.com.cn/products-services/industrial-automation/process-measurement-control/high-tech-and-semiconductor", "Midas/Vertex/ACM 150G2产品线"),
    ("FTIR限制参考资料", "https://zh.kindle-tech.com/faqs/what-are-the-limitations-of-this-ftir-technique", "同核双原子/单原子红外不可见、水汽干扰、痕量灵敏度限制"),
]


def build_matrix() -> dict:
    gases = json.loads(CYLINDERS.read_text(encoding="utf-8"))["gases"]
    rows = []
    for g in gases:
        formula = g["formula"]
        if formula not in M:
            raise ValueError(f"缺少侦测映射: {formula}")
        hazard, primary, placement, hw, cosmos, honeywell, ftir, note = M[formula]
        rows.append({
            "name": g["name"],
            "formula": formula,
            "cylinder_type": g["type"],
            "primary_hazard": hazard,
            "recommended_principle": primary,
            "placement": placement,
            "vendor_fit": {"hanwei": hw, "cosmos": cosmos, "honeywell": honeywell},
            "ftir": ftir,
            "note": note,
        })
    if len(rows) != 50:
        raise ValueError(f"气体数量应为50，实际 {len(rows)}")
    return {
        "meta": {
            "description": "气柜与VMB泄漏侦测器选型矩阵，基于仓库50种气体清单。",
            "updated": date.today().isoformat(),
            "basis": "GB 50646-2020 条款要点 + 厂商公开资料 + 气体物性/检测原理推导",
            "disclaimer": "A/B/C/- 表示公开资料确认程度，不构成最终采购结论；签约前须取得厂商规格书、交叉灵敏度表、防爆证书、逐气标气测试与总响应时间报告。",
            "legend": LEGEND,
        },
        "models": MODELS,
        "gases": rows,
        "sources": [{"title": t, "url": u, "use": x} for t, u, x in SOURCES],
    }


def md_table(rows: list[dict]) -> str:
    head = (
        "| 气体 | 主导风险 | 推荐主原理 | 安装要点 | 汉威 | COSMOS | 霍尼 | FTIR | 关键限制 |\n"
        "|---|---|---|---|:--:|:--:|:--:|:--:|---|\n"
    )
    lines = []
    for r in rows:
        v = r["vendor_fit"]
        lines.append(
            f"| {r['name']} {r['formula']} | {r['primary_hazard']} | {r['recommended_principle']} | "
            f"{r['placement']} | {v['hanwei']} | {v['cosmos']} | {v['honeywell']} | {r['ftir']} | {r['note']} |"
        )
    return head + "\n".join(lines) + "\n"


def build_doc(matrix: dict) -> str:
    rows = matrix["gases"]
    model_lines = []
    for m in MODELS:
        model_lines.append(
            f"### {m['brand']} · {m['model']}\n\n"
            f"- **定位**：{m['position']}\n"
            f"- **优势**：{m['strength']}\n"
            f"- **边界**：{m['limit']}\n"
            f"- **来源**：{m['source']}\n"
        )
    source_lines = "\n".join(f"{i}. [{t}]({u}) — {x}" for i, (t, u, x) in enumerate(SOURCES, 1))
    return f"""# 气柜与VMB气体泄漏侦测器选型（50种气体）

> 适用对象：半导体厂务气体化学品系统的气柜（Gas Cabinet）、阀箱（VMB）及排风管口。
> 版本：{date.today().isoformat()}。本文为工程选型与教学参考资料，不能替代现场HAZOP/LOPA、SDS、当地法规审查及厂商正式技术协议。

## 1. 结论先行

1. **先定判据，再选品牌**：剧毒气体按接触限值（TLV-TWA/MAC中更严者）设点，可燃气体按%LEL设点，惰性气体按缺氧设点。PH3、AsH3等若按%LEL设点，报警浓度比接触限值高4–5个数量级，属于原则性错误。
2. **气柜/VMB的合规点位是排风管口**，同时建议在柜内释放源附近增设近源点；轻质气体（相对密度≤0.75）在上方及厂房最高点补点，重质气体在释放源下方0.3–0.5 m补点。
3. **没有一种传感器覆盖50种气体**：主流组合是「专用电化学/纸带（剧毒）+ NDIR/热导（可燃、CO2、氟碳）+ 热裂解→HF电化学（稳定含氟）+ 氧电池（窒息）+ FTIR/PAS（多组分筛查）」。
4. **三家定位差异**：汉威胜在国产化、热裂解与本地集成；COSMOS胜在气柜/VMB小型泵吸专机与预校准传感单元；霍尼韦尔胜在ppb级纸带集中系统和完整厂务产品线。
5. **FTIR是补充层，不是一级报警主力**：H2、N2、O2、F2、Cl2及稀有气体红外不可见；PH3/AsH3的ppb报警也超出常规FTIR的可靠定量能力。

## 2. 设计依据与硬约束

依据 GB 50646-2020 第5.2节（工程实施应以现行正式标准文本和当地要求为准）：

| 项目 | 要求 |
|---|---|
| 必设点位 | 自燃性、易燃性、剧毒性、毒性、腐蚀性气体的气瓶柜和VMB**排风管口**；工艺设备排气口；废气处理装置排风出口；惰性气体可能窒息区域 |
| 可燃报警 | 一级≤25%LEL，二级≤50%LEL |
| 毒性报警 | 一级≤50%×TLV-TWA（或适用MAC），二级≤100%×TLV-TWA；取法规/SDS中更严值 |
| 氧气报警 | 一级≤19.5% O2，二级≤18% O2 |
| CO2报警 | 宜设CO2探测器，报警值5000 ppm |
| 响应时间 | 扩散式：易燃<20 s、毒性<40 s、O2<20 s；吸入式：易燃<15 s、毒性<20 s、O2<15 s |
| 布点高度 | 相对密度≤0.75：释放源上方+厂房最高点；>0.75：释放源下方离地0.3–0.5 m |
| 硅烷专项 | 排风管道报警≤50 ppm并联锁切断气源；环境报警≤5 ppm且环境报警不应自动切断输送 |
| 其他 | 自燃性气体柜宜配紫外/红外火焰探测；易燃气体柜按规范配置水喷淋；确认泄漏后切断阀自动关闭并反馈；事故排风与泄漏/切断信号联锁；不相容气体排风不得共用 |

**关键提醒：核对“总响应时间”而不是只看传感器T90。** 采样管长度、过滤器、除湿、泵与通信延迟都计入现场响应。公开资料中汉威GD-HS10电化学T90<60 s、COSMOS PS-8毒性报警延迟≤60 s、Midas运输时间2–30 s；这些指标不能直接证明满足GB 50646的吸入式<20 s要求，必须向厂商索取含实际管长与过滤条件的测试报告。

## 3. 按危险特性选检测原理

| 气体组 | 代表气体 | 主导判据 | 推荐主原理 | 避开的做法 |
|---|---|---|---|---|
| V/IV族氢化物 | AsH3、PH3、B2H6、GeH4、SiH4 | 剧毒/自燃 | ppb级专用电化学或化学纸带；硅烷加火焰探测 | 用通用%LEL催化探头代替毒性探测 |
| 稳定含氟气 | NF3、C4F6、C5F8、CH2F2、CH3F | 稳定性/温室/部分可燃 | 热裂解→HF电化学；PAS/NDIR/FTIR交叉验证 | 假设裸EC可直接测NF3 |
| 卤素/酸性腐蚀气 | F2、Cl2、HCl、BF3、ClF | 剧毒+腐蚀+氧化 | 专用耐腐蚀EC，必须审交叉灵敏度 | 无过滤片共用一支EC覆盖多个卤素 |
| 遇水分解氯化物 | BCl3、SiCl4、TiCl4、POCl3、PCl3、WF6 | 腐蚀/水解HCl | 干法取样+专用方案；水解→HCl EC；FTIR/PAS筛查 | 让水汽在采样线内先水解、造成堵管与读数失真 |
| 可燃烃/氢 | H2、CH4、C2H4、C2H2、C3H8、C4H10 | 爆炸/轻质积聚 | NDIR %LEL优先；TCD/热线用于H2检漏；催化需防中毒 | 在含硅/硫/卤素环境长期依赖催化珠 |
| 窒息/惰性 | N2、Ar、He、Ne、Kr、Xe、Air | 缺氧 | 氧电池（19.5%/18%）；高纯氢/氦可补TCD检漏 | 为每种惰性气体寻找不存在的“泄漏探头” |
| 氧化/麻醉 | O2、N2O | 富氧/缺氧/助燃 | 氧电池或N2O专用NDIR/EC | 当作普通不可燃气忽略 |
| 常见毒气 | CO、NO、NH3、H2S、SO2、CO2 | 毒性 | 对应专用EC或NDIR | 用可燃通道替代毒性通道 |

## 4. 三家厂商型号比较

{chr(10).join(model_lines)}

### 4.1 工程配置建议

| 场景 | 推荐组合 | 理由 |
|---|---|---|
| 先进制程、剧毒点位多、要求ppb证据留存 | 霍尼韦尔 Vertex-C（纸带集中）+ Midas-S1/Midas-M（单点补充）+ Sensepoint XCD（可燃/常见毒气/O2） | ppb级、纸带色斑可追溯、点位数密度高 |
| 气柜/VMB就地、洁净室维护友好 | COSMOS PS-8/PS-7（预校准可换传感单元）+ KD-12II区域点 + XP-703DIII/XPS-7II巡检 | 体积小、免现场配气校准、SEMI/CE资料完整 |
| 国产替代、含NF3等稳定含氟气体、需本地集成 | 汉威 GD-HS10 + GD-PU10 + NDIR/专用EC模块 + GTQ-BS01区域点 | 热裂解覆盖稳定含氟气体、PoE/4–20mA、本地服务与GDS集成 |
| 混合工艺气/尾气/未知泄漏溯源 | 上述任一主探测系统 + FTIR（ACM 150G2或同类） | 多组分同时识别、非接触/光学、可发现未知组分 |
| 教学/中试小系统 | 汉威GD-HS10或COSMOS PS-7为主；便携机做检漏演示 | 成本与维护平衡，便于展示传感器差异 |

## 5. 50种气体适用性矩阵

**厂商列图例：**

- **A**：厂商公开资料明确列出该气体或对应专用传感方案；
- **B**：原理或平台可行，但须按具体气体、量程、标气和响应时间向厂商确认；
- **C**：仅间接指示或需特殊定制，不作主探测方案；
- **—**：公开资料不支持或不宜作为该气体主探测方案。

**FTIR列图例：**

- **limited**：有红外活性、可多组分筛查，但不作为ppb级一级报警主探测器；
- **no**：无红外活性或不宜使用FTIR，需配专用传感器。

{md_table(rows)}

## 6. FTIR与其他方案评估

### 6.1 FTIR适用边界

| 维度 | 评价 |
|---|---|
| 优势 | 一次采样多组分定性/定量；能识别未知组分与谱库比对；无电化学电解液消耗，不易“中毒”；适合尾气、混合工艺气与泄漏溯源 |
| 盲区 | H2、N2、O2、F2、Cl2等同核双原子和He/Ne/Ar/Kr/Xe单原子气体无红外活性 |
| 灵敏度 | 常规FTIR多为ppm级，难以承担PH3（一级常≤0.15 ppm）、AsH3（一级常≤0.025 ppm）的一级报警 |
| 干扰 | 水汽强吸收；多组分谱峰重叠需方法开发与实际基体标气；酸/氟/颗粒污染光学窗口 |
| 工程形态 | 推荐抽取式集中FTIR或开路扫描成像；不宜直接替代气柜/VMB排风口的专用快速报警点 |
| 定位 | **补充筛查与溯源层**，不是一级安全联锁主判据 |

### 6.2 其他值得评估的技术

| 技术 | 适用 | 优势 | 限制 |
|---|---|---|---|
| 光声光谱PAS/QCL | NF3、SF6、CF4、CH4、CO2等 | 选择性好、可较低检出限、无湿电池 | 需确认具体气体检出限与共存组分影响 |
| 化学纸带比色 | AsH3、PH3等剧毒气体 | ppb级、反应选择性、色斑可留证 | 耗材成本、需逐气确认纸带型号 |
| 催化燃烧 | 一般可燃烃/氢 | 便宜、响应快、输出%LEL | 硅、硫、卤素会中毒；不能用于剧毒按毒性设点 |
| NDIR | 可燃烃、CO2、部分含氟气体 | 抗中毒、选择性好、寿命长 | 红外无活性气体不可测；低端分辨率需匹配报警值 |
| 热导TCD | H2、He等异常气体背景 | 对H2/He高灵敏度、结构简单 | 选择性差，背景气变化会漂移；不用于剧毒定量 |
| PID | VOC/AMC、部分有机蒸气 | ppb–ppm、便携 | 不覆盖多数无机特气；灯寿命与湿度影响 |
| TDLAS | 特定气体开放光路或管道在线 | 快速、选择性强 | 逐气定制，不代表广谱；H2测量难度高 |
| 氧电池 | N2/Ar/He等窒息风险 | 直接对应人员安全判据 | 不能识别具体泄漏气体，仅作缺氧保护 |
| GC/MS、拉曼 | 未知组分实验室/专项分析 | 广谱确证；拉曼可覆盖部分红外非活性分子 | 不适合作为秒级安全联锁主探测器 |

## 7. 采购与验收必须索要的资料

1. 逐气传感器型号、量程、检出限、报警设定点与线性/精度；
2. **交叉灵敏度表**（尤其F2/Cl2/HCl/HF、PH3/H2、NH3/胺类、可燃烃之间）；
3. 含实际采样管长、过滤器、除湿装置的总响应时间测试报告；
4. 一级/二级报警继电器、故障继电器、4–20 mA、Modbus/TCP、PoE等I/O清单；
5. 防爆等级、防护等级、CE/SEMI/CCCEx等适用证书；与区域划分匹配；
6. 与实际基体接近的标气验证报告；热裂解方案须提供溶剂与湿度干扰数据；
7. 传感器寿命、耗材、校准周期、备件交期与旧件回收方案；
8. 采样管材质（PTFE/PFA/316L）、吸附/冷凝风险与伴热需求；
9. 与GDS/FGS/PLC的因果矩阵：一级报警、二级报警、风机故障、切断阀反馈、人工确认逻辑；
10. 不相容气体排风隔离、事故排风不得随火灾报警停机的联锁验证记录。

## 8. 资料来源

{source_lines}
"""


def main() -> None:
    matrix = build_matrix()
    OUT_JSON.write_text(json.dumps(matrix, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_DOC.write_text(build_doc(matrix), encoding="utf-8")
    n = len(matrix["gases"])
    print(f"已生成 {OUT_JSON.relative_to(ROOT)}（{n}种气体）")
    print(f"已生成 {OUT_DOC.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
