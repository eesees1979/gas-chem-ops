# -*- coding: utf-8 -*-
"""生成 docs/toxic-gas-classification.md 与 data/toxic_gas_classification.json。

功能：把仓库 50 种特气按 Global EHS《Toxic Gas Monitoring and Double Containment
Standard》Appendix 1 的判定流程逐节点跑一遍，输出「先分级、再判腐蚀、最后判伴热」
的三段式分类结果。

判定流程（与 Appendix 1 Figure 3 一致，本脚本第 dc_of() 逐节点实现）：
    Gas/Vapor
      ├ TGO Class I ? ── Yes ────────────────────────────┐
      └ No → TGO Class II ? ── No ──→ 单层足够          │
                 └ Yes → 对主管路腐蚀 ? ── No ──→ 单层足够
                            └ Yes ────────────────────┤
                                                      ▼
                                              需要伴热 ?
                                      ├ No ──→ 双层包容（必做）
                                      └ Yes → 有可行替代伴热管理 ?
                                                 ├ No ──→ 双层包容（必做）
                                                 └ Yes → 满足三条替代要求 ?
                                                            ├ No ──→ 双层包容（必做）
                                                            └ Yes → 单层包容可接受

运行：python tools/build_toxic_classification.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

META = {
    "title": "特气 TGO 分级与双层包容判定（50 种气体）",
    "basis_standard": "Global EHS - Toxic Gas Monitoring and Double Containment Standard, Rev.5 (2024-04-25), §4 与 Appendix 1",
    "thresholds": {"class1_max_ppm": 200, "class2_max_ppm": 3000},
    "lcf_convention": "以 1 小时大鼠吸入 LC50 为准；仅有 4 小时值时按原文注明时长并标 C 级",
    "updated": "2026-12-11",
    "gas_count": 50,
    "disclaimer": "LC50 取自公开 SDS / AEGL / RTECS 文献，非厂内受控 SDS；分级结论须以厂内 SDS 原件与 MOC 记录复核后方可用于设计。",
}

# ---------------------------------------------------------------------------
# 气体数据
#   f=分子式  en=英文名  cn=中文名  cas=CAS  lc=LC50(ppm)  dur=染毒时长  sp=种属
#   grade=数据等级 A(多源一致/SDS 明确) B(单一可靠来源) C(推定或文献冲突)
#   corr=对主管路材质腐蚀性(None=不适用)  bp=沸点(°C)  note=备注
#   prov=无可靠 LC50 时的暂定级  src=LC50 出处
# ---------------------------------------------------------------------------
G = [
    dict(f="N2", en="Nitrogen", cn="氮气", cas="7727-37-9", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-195.8, src="简单窒息性气体，不设 LC50",
         note="风险为缺氧，按 O2 19.5%/18% 管理；不属 TGO"),
    dict(f="O2", en="Oxygen", cn="氧气", cas="7782-44-7", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-183.0, src="不设 LC50", note="富氧风险；不属 TGO"),
    dict(f="Ar", en="Argon", cn="氩气", cas="7440-37-1", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-185.9, src="简单窒息性气体", note="同 N2"),
    dict(f="H2", en="Hydrogen", cn="氢气", cas="1333-74-0", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-252.9, src="不设 LC50", note="按可燃气体管理（LEL 4.0%）；不属 TGO"),
    dict(f="He", en="Helium", cn="氦气", cas="7440-59-7", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-268.9, src="简单窒息性气体", note="同 N2"),
    dict(f="Ne", en="Neon", cn="氖气", cas="7440-01-9", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-246.1, src="简单窒息性气体", note="同 N2"),
    dict(f="Kr", en="Krypton", cn="氪气", cas="7439-90-9", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-153.2, src="简单窒息性气体", note="同 N2"),
    dict(f="Xe", en="Xenon", cn="氙气", cas="7440-63-3", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-108.1, src="简单窒息性气体", note="同 N2"),
    dict(f="Air", en="Air", cn="空气", cas="132259-10-0", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-194.3, src="不设 LC50", note="非危险介质"),
    dict(f="CO", en="Carbon monoxide", cn="一氧化碳", cas="630-08-0", lc=1807, dur="4h", sp="大鼠", grade="B",
         corr=False, bp=-191.5, src="RTECS / 厂商 SDS（常见值 1807 ppm/4h）",
         note="可燃且剧毒；TLV 25 ppm，报警须按毒性设点，不可按 LEL"),
    dict(f="NO", en="Nitric oxide", cn="一氧化氮", cas="10102-43-9", lc=115, dur="4h", sp="大鼠", grade="B",
         corr=True, bp=-151.8, src="RTECS（LC50 115 ppm/4h）",
         note="在空气中迅速氧化为 NO2；NO2 毒性更强，腐蚀判定按生成硝酸计"),
    dict(f="NF3", en="Nitrogen trifluoride", cn="三氟化氮", cas="7783-54-2", lc=6700, dur="4h", sp="大鼠", grade="B",
         corr=False, bp=-129.1, src="厂商 SDS（LC50 约 6700 ppm/4h）",
         note="本身低毒，但高温分解生成 HF；不属 TGO，尾气与裂解段另管"),
    dict(f="CF4", en="Carbon tetrafluoride", cn="四氟化碳", cas="75-73-0", lc=None, dur="", sp="", grade="B",
         corr=None, bp=-127.8, src="未见可靠吸入 LC50（PFC，简单窒息为主）", note="强温室气体；不属 TGO"),
    dict(f="C2F6", en="Hexafluoroethane", cn="六氟乙烷", cas="76-16-4", lc=None, dur="", sp="", grade="B",
         corr=None, bp=-78.2, src="未见可靠吸入 LC50", note="PFC；不属 TGO"),
    dict(f="C3F8", en="Octafluoropropane", cn="八氟丙烷", cas="76-19-7", lc=None, dur="", sp="", grade="B",
         corr=None, bp=-36.7, src="未见可靠吸入 LC50", note="PFC；不属 TGO"),
    dict(f="CHF3", en="Trifluoromethane", cn="三氟甲烷", cas="75-46-7", lc=None, dur="", sp="", grade="C",
         corr=None, bp=-82.1, src="公开资料未见一致 LC50；TLV 1000 ppm",
         note="TLV 1000 ppm 偏严，若取得 LC50 可能落入 Class II，须以 SDS 确认"),
    dict(f="CH2F2", en="Difluoromethane", cn="二氟甲烷", cas="75-10-5", lc=None, dur="", sp="", grade="C",
         corr=None, bp=-52.0, src="公开资料未见一致 LC50", note="可燃；TLV 1000 ppm"),
    dict(f="CH3F", en="Fluoromethane", cn="氟甲烷", cas="593-53-3", lc=None, dur="", sp="", grade="C",
         corr=None, bp=-78.4, src="公开资料未见一致 LC50", note="可燃；以氟计接触限值偏严，须以 SDS 确认"),
    dict(f="C4F8", en="Octafluorocyclobutane", cn="八氟环丁烷", cas="115-25-3", lc=None, dur="", sp="", grade="B",
         corr=None, bp=-6.0, src="未见可靠吸入 LC50", note="PFC，常压下近饱和；不属 TGO"),
    dict(f="C4F6", en="Hexafluoro-1,3-butadiene", cn="六氟丁二烯", cas="685-63-2", lc=None, dur="", sp="", grade="C",
         corr=None, bp=5.9, src="公开资料未见一致 LC50", note="沸点 5.9 °C，汽化输送可能需伴热；不属 TGO 但需核"),
    dict(f="C5F8", en="Octafluorocyclopentene", cn="全氟甲基环戊烯", cas="559-40-0", lc=None, dur="", sp="", grade="B",
         corr=None, bp=27.0, src="未见可靠吸入 LC50", note="沸点 27 °C，属高沸点氟碳，汽化输送通常需伴热；不属 TGO"),
    dict(f="SF6", en="Sulfur hexafluoride", cn="六氟化硫", cas="2551-62-4", lc=None, dur="", sp="", grade="B",
         corr=None, bp=-63.8, src="未见可靠吸入 LC50（简单窒息）", note="极强温室气体；不属 TGO"),
    dict(f="SiH4", en="Silane", cn="硅烷", cas="7803-62-5", lc=9600, dur="4h", sp="大鼠", grade="A",
         corr=False, bp=-111.9, src="RTECS VV1400000；NIOSH（LC50 9600 ppm/4h）",
         note="★ 自燃气体，LC50 极高故不属 TGO；包容要求来自自燃性/可燃性条款，不得据本条放松"),
    dict(f="PH3", en="Phosphine", cn="磷化氢", cas="7803-51-2", lc=11, dur="4h", sp="大鼠", grade="A",
         corr=False, bp=-87.7, src="US EPA AEGL / NIOSH / 多源一致（11 ppm/4h）",
         note="TLV 0.3 ppm；按毒性设点，10% LEL 远高于接触限值"),
    dict(f="B2H6", en="Diborane", cn="乙硼烷", cas="19287-45-7", lc=40, dur="4h", sp="大鼠", grade="A",
         corr=False, bp=-92.5, src="NRC AEGL Vol.3（4h 40~80 ppm；15min 159~182 ppm）",
         note="自燃；4h 取 40、15min 取 159，两种时长均落 Class I"),
    dict(f="GeH4", en="Germane", cn="锗烷", cas="7782-65-2", lc=310, dur="4h", sp="大鼠", grade="B",
         corr=False, bp=-88.5, src="厂商 SDS（310 ppm/4h）；EPA 临时 AEGL 引小鼠 2h 约 440 ppm",
         note="★ 全表唯一「Class II 且非腐蚀」→ 流程图判单层；**但配管按双层**"
              "（自燃 + TLV 0.2 ppm），推导见 §5.1、裁决见 §6.1"),
    dict(f="AsH3", en="Arsine", cn="砷化氢", cas="7784-42-1", lc=178, dur="1h", sp="大鼠", grade="A",
         corr=False, bp=-62.5, src="AIGA Code of Practice Arsine（178 ppm/1h）；RTECS 另有 45 ppm/4h",
         note="TLV 0.05 ppm；1h 与 4h 值均落 Class I，结论稳定"),
    dict(f="BF3", en="Boron trifluoride", cn="三氟化硼", cas="7637-07-2", lc=436, dur="4h", sp="大鼠", grade="C",
         corr=True, bp=-99.9, src="Rusch 1986 / MAK（1210 mg/m³ ≈ 436 ppm）；另有台湾劳安卡 110 mg/m³ ≈ 40 ppm",
         note="★ 两套文献相差约 10 倍：取 436 为 Class II、取 40 为 Class I。两者均导向双层，结论不变"),
    dict(f="ClF", en="Chlorine trifluoride", cn="氯化氟（三氟化氯）", cas="7790-91-2", lc=137, dur="1h", sp="大鼠", grade="C",
         corr=True, bp=11.75, src="厂商 SDS / 文献（137 ppm/1h，C 级）",
         note="★ 库内记作 ClF，实为 ClF3（三氟化氯）；若确为单氟化氯则无可靠毒理数据，须核实物料"),
    dict(f="F2", en="Fluorine", cn="氟气", cas="7782-41-4", lc=185, dur="1h", sp="大鼠", grade="B",
         corr=True, bp=-188.1, src="文献 LC50 185 ppm/1h（另有 122 ppm/1h）",
         note="★ 185 紧贴 200 阈值；换用 4h 值会显著下移，仍属 Class I，但分级依据须写明时长"),
    dict(f="WF6", en="Tungsten hexafluoride", cn="六氟化钨", cas="7783-82-6", lc=80, dur="4h", sp="大鼠", grade="A",
         corr=True, bp=17.1, src="林德/Messer/Air Liquide SDS 一致（80 ppm/4h）；另有 217 ppm/1h",
         note="★ 时长敏感：4h 为 Class I、1h 为 Class II。沸点 17.1 °C，必须伴热"),
    dict(f="CH4", en="Methane", cn="甲烷", cas="74-82-8", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-161.5, src="简单窒息 + 可燃，不设 LC50", note="按可燃气体管理；不属 TGO"),
    dict(f="C2H4", en="Ethylene", cn="乙烯", cas="74-85-1", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-103.7, src="不设 LC50", note="可燃；不属 TGO"),
    dict(f="C2H2", en="Acetylene", cn="乙炔", cas="74-86-2", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-84.0, src="不设 LC50", note="极易燃 + 分解风险；不属 TGO"),
    dict(f="C3H8", en="Propane", cn="丙烷", cas="74-98-6", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-42.1, src="不设 LC50", note="可燃；不属 TGO"),
    dict(f="C4H10", en="Butane", cn="丁烷", cas="106-97-8", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-0.5, src="不设 LC50", note="可燃；不属 TGO"),
    dict(f="CO2", en="Carbon dioxide", cn="二氧化碳", cas="124-38-9", lc=None, dur="", sp="", grade="A",
         corr=None, bp=-78.5, src="不设 LC50（窒息 + 酸中毒）", note="报警 5000 ppm；不属 TGO"),
    dict(f="NH3", en="Ammonia", cn="氨", cas="7664-41-7", lc=4230, dur="1h", sp="小鼠", grade="B",
         corr=False, bp=-33.3, src="文献 4230 ppm/1h（小鼠）", note=">3000 ppm，按判据不属 TGO；强刺激 + 可燃"),
    dict(f="N2O", en="Nitrous oxide", cn="一氧化二氮", cas="10024-97-2", lc=None, dur="", sp="", grade="C",
         corr=None, bp=-88.5, src="公开值分歧（有 500 ppm/4h 记载，疑为窒息性实验值）",
         note="★ 若采信 500 ppm 则为 Class II 非腐蚀 → 单层；须以 SDS 定，见 §8"),
    dict(f="Cl2", en="Chlorine", cn="氯气", cas="7782-50-5", lc=293, dur="1h", sp="大鼠", grade="A",
         corr=True, bp=-34.0, src="RTECS / Stanford LCSS / 福建环境应急手册一致（293 ppm/1h）",
         note="TLV 0.5 ppm；干氯对 316L 尚可，湿氯强腐蚀"),
    dict(f="HCl", en="Hydrogen chloride", cn="氯化氢", cas="7647-01-0", lc=3124, dur="1h", sp="大鼠", grade="B",
         corr=True, bp=-85.1, src="NRC AEGL Vol.10 引 1h LC50 3124 ppm",
         note="★ 仅超 3000 阈值 4%，属判据临界；若按 4h 值会落入 Class II 腐蚀 → 双层"),
    dict(f="H2S", en="Hydrogen sulfide", cn="硫化氢", cas="7783-06-4", lc=444, dur="4h", sp="大鼠", grade="A",
         corr=True, bp=-60.3, src="RTECS / ChemicalBook（444 ppm）",
         note="TLV 10 ppm；对多数金属生成硫化物，判腐蚀"),
    dict(f="SO2", en="Sulfur dioxide", cn="二氧化硫", cas="7446-09-5", lc=2520, dur="1h", sp="大鼠", grade="B",
         corr=True, bp=-10.0, src="文献 LC50 2520 ppm", note="遇水生成亚硫酸，判腐蚀"),
    dict(f="BCl3", en="Boron trichloride", cn="三氯化硼", cas="10294-34-5", lc=2541, dur="1h", sp="大鼠", grade="B",
         corr=True, bp=12.6, src="RTECS / 文献（2541 ppm/1h）",
         note="遇水水解生成 HCl；沸点 12.6 °C，必须伴热"),
    dict(f="TiCl4", en="Titanium tetrachloride", cn="四氯化钛", cas="7550-45-0", lc=13, dur="4h", sp="大鼠", grade="C",
         corr=True, bp=136.4, src="文献 100 mg/m³/4h，按 M=189.7 换算 ≈13 ppm（C 级）",
         note="★ 由 mg/m³ 换算而来，原文单位为质量浓度；沸点 136 °C，全表最高，伴热最严格"),
    dict(f="SiCl4", en="Silicon tetrachloride", cn="四氯化硅", cas="10026-04-7", lc=None, dur="", sp="", grade="C",
         corr=True, bp=57.6, src="公开 LC50 分歧大（1000~8000 ppm 均有记载），不予采用",
         note="★ 分级待定，但腐蚀 + 沸点 57.6 °C 需伴热 → 无论 I 或 II 均为双层，结论稳健"),
    dict(f="SiH2Cl2", en="Dichlorosilane", cn="二氯硅烷", cas="4109-96-0", lc=157, dur="4h", sp="大鼠", grade="B",
         corr=True, bp=8.3, src="Air Liquide SDS（157 ppm/4h）；RTECS 大鼠 215 ppm、小鼠 144 ppm/4h",
         note="★ 三套值跨 200 阈值（144 为 I、215 为 II）。腐蚀 + 伴热 → 双层，结论不变"),
    dict(f="SiHCl3", en="Trichlorosilane", cn="三氯硅烷", cas="10025-78-2", lc=271, dur="2h", sp="小鼠", grade="C",
         corr=True, bp=31.8, src="中文 MSDS 引 1500 mg/m³/2h，按 M=135.44 换算 ≈271 ppm（C 级）",
         note="★ 2h 值换算所得，非标准时长；腐蚀 + 伴热 → 双层"),
    dict(f="POCl3", en="Phosphorus oxychloride", cn="三氯氧磷", cas="10025-87-3", lc=48.4, dur="4h", sp="大鼠", grade="A",
         corr=True, bp=105.8, src="NRC AEGL Vol.10（Weeks 1964；48.4 ppm/4h，豚鼠 52.5）",
         note="水解生成磷酸 + HCl；沸点 105.8 °C，必须伴热"),
    dict(f="PCl3", en="Phosphorus trichloride", cn="三氯化磷", cas="7719-12-2", lc=104.3, dur="4h", sp="大鼠", grade="A",
         corr=True, bp=76.1, src="NRC AEGL Vol.10（Weeks 1964；104.3 ppm/4h，豚鼠 50.1）",
         note="水解生成 HCl + 亚磷酸；沸点 76.1 °C，必须伴热"),
]

HT_RULE = ("以常压沸点为判据：沸点 ≥ +10 °C 判「需伴热」（汽化输送会冷凝，须伴热或全程保温）；"
           "0 ~ +10 °C 判「边缘」（视供应压力与环境温度定，按需伴热从严）；< 0 °C 判「不需」（本身是常压气体）")

# 无 LC50 但毒性非主导危害者（简单窒息 / 可燃），按非 TGO 处理。
# 依据：这类气体的风险由缺氧（O2 19.5%/18%）或可燃（25%/50% LEL）章节管，
# 标准中 TGO 定义本身以 LC50 为唯一入口，无 LC50 即无从落入 Class I/II。
NON_TGO_NO_LC = {
    "N2", "O2", "Ar", "H2", "He", "Ne", "Kr", "Xe", "Air",
    "CF4", "C2F6", "C3F8", "C4F8", "C5F8", "SF6",
    "CH4", "C2H4", "C2H2", "C3H8", "C4H10", "CO2",
}

# 自燃性（pyrophoric）气体：在空气中 54 °C 以下可自发燃烧者。
# 本表在册 5 种：SiH4、GeH4、B2H6、PH3（纯气）、SiH2Cl2。
# 依据：GB 50646-2020 §6.3.5「具有自燃性、剧毒性、强腐蚀性的特种气体，宜采用双套管设计」；
#       本项目 RFP F-GBU-06-03-920 §2.4.20/21/25（SiH4、Si2H6、MMS 采双层 + stop spacer + PT→GIS）。
# 注意：这一维度与 TGO 判据正交——Global EHS Rev.5 全文无 pyrophoric 条款，只管毒性。
PYROPHORIC = {"SiH4", "GeH4", "B2H6", "PH3", "SiH2Cl2"}

# 既非 TGO 双层、也非自燃，但工程上仍判双层者
DC_OVERRIDE = {
    "HCl": "腐蚀性（遇水成盐酸）+ LC50 3124 仅超阈 4%，取严按双层",
}


def cls_of(g):
    """按 LC50 分级：≤200 Class I；200~3000 Class II；>3000 非 TGO。"""
    if g.get("lc"):
        if g["lc"] <= 200:
            return "I"
        if g["lc"] <= 3000:
            return "II"
        return "N"
    if g["f"] in NON_TGO_NO_LC:
        return "N"
    return "NA"


def ht_of(g, cls):
    """仅 Class I、Class II-腐蚀、以及「分级待定但腐蚀」会走到「需要伴热」节点。"""
    reaches = cls == "I" or (cls == "II" and g.get("corr")) or (cls == "NA" and g.get("corr"))
    if not reaches:
        return "—"
    bp = g["bp"]
    if bp >= 10:
        return "是"
    if bp >= 0:
        return "边缘"
    return "否"


def dc_of(g, cls, ht):
    """逐节点实现 Appendix 1 流程图。返回 (结论, 判定路径, 例外通道说明)。"""
    if cls == "NA":
        return "待定", "无可靠 LC50 → 无法定级", ""
    if cls == "N":
        return "不适用", "LC50 > 3000 ppm → 不属 TGO，双层要求不适用", ""
    if cls == "II" and not g.get("corr"):
        return "单层足够", "Class II → 对主管路无腐蚀 → 流程图在此枝直接判单层", ""
    # 到这里 = Class I，或 Class II 且腐蚀 → 进入「需要伴热」节点
    head = "Class I" if cls == "I" else "Class II 且腐蚀"
    if ht == "否":
        return "双层（必做）", f"{head} → 不需伴热 → 双层（必做）", ""
    exc = ("单层例外通道：须同时满足三条替代要求（单卷 316L EP 预置伴热 / 焊点与伴热带接头仅在"
           "源-箱-端三处 / 吹扫与钝化）并经 MOC 批准；未获批即为双层")
    return "双层（必做）", f"{head} → 需伴热 → 未满足三条替代要求 → 双层（必做）", exc


def enrich():
    out = []
    for i, g in enumerate(G, 1):
        cls = cls_of(g)
        ht = ht_of(g, cls)
        conclusion, path, exception = dc_of(g, cls, ht)
        rec = dict(g)
        rec.update({"no": i, "tgo_class": cls, "heat_trace": ht,
                    "dc": conclusion, "dc_path": path, "dc_exception": exception})
        # 无可靠 LC50 但腐蚀且需伴热的，按「分级待定、结论稳健」输出工程结论
        if cls == "NA" and g.get("corr") and g["bp"] >= 10:
            rec["dc"] = "双层（必做）"
            rec["dc_path"] = f"无可靠 LC50 → 分级待定；腐蚀 + 沸点 {g['bp']} °C 需伴热 → 双层（分级不确定但结论稳健）"
        # 第二维度：dc 只答「TGO 维度要不要双层」，dc_final 才是配管结论。
        # 自燃气体与 HCl 在 TGO 维度会被判单层/不适用，必须在此取严。
        pyro = g["f"] in PYROPHORIC
        final = rec["dc"]
        if final.startswith("双层"):
            basis = "TGO 维度已判双层"
        elif pyro:
            final = "双层（必做）"
            basis = "TGO 维度不要求；按自燃性条款判双层（GB 50646 §6.3.5、RFP §2.4.20）"
        elif g["f"] in DC_OVERRIDE:
            final = "双层（必做）"
            basis = DC_OVERRIDE[g["f"]]
        else:
            basis = "与 TGO 维度一致"
        rec.update({"pyrophoric": pyro, "dc_final": final, "dc_final_basis": basis})
        out.append(rec)
    return out


def md_table(rows):
    h = ("| # | 气体 | LC50 (ppm) | 时长 / 种属 | 数据级 | TGO 等级 | 腐蚀性 | 沸点 °C | 伴热 | "
         "双层(TGO) | 配管 |")
    s = "|---:|:---|:---|:---|:---:|:---:|:---:|---:|:---:|:---|:---|"
    out = [h, s]
    for r in rows:
        cls = {"I": "**Class I**", "II": "Class II", "N": "非 TGO", "NA": "待定"}[r["tgo_class"]]
        if r["tgo_class"] == "NA":
            cls = "**待定**"
        corr = "—" if r["corr"] is None else ("**是**" if r["corr"] else "否")
        lc = f"{r['lc']:g}" if r["lc"] else "—"
        dur = f"{r['dur']} / {r['sp']}" if r["dur"] else "—"
        fin = r["dc_final"]
        if fin != r["dc"]:
            fin = f"**{fin}**"
        out.append(f"| {r['no']} | {r['f']} {r['cn']} | {lc} | {dur} | {r['grade']} | {cls} | "
                   f"{corr} | {r['bp']:g} | {r['heat_trace']} | {r['dc']} | {fin} |")
    return "\n".join(out)


def build_md(rows):
    import collections
    c_cls = collections.Counter(r["tgo_class"] for r in rows)
    c_dc = collections.Counter(r["dc"] for r in rows)
    L = []
    a = L.append

    a("# 特气 TGO 分级与双层包容判定（50 种气体）")
    a("")
    a("> 依据 `Global EHS - Toxic Gas Monitoring and Double Containment Standard` Rev.5（2024-04-25，"
      "`2W4373RQWREN-1568922467-11`）§4 定义与 Appendix 1 判定流程图，把仓库 50 种特气逐节点跑一遍。")
    a(">")
    a("> 本章只做**第一段：分级 + 腐蚀 + 伴热**，输出「谁要双层包容」。侦测器选型、报警设定、"
      "尾气处理不在本章范围，见 `docs/gas-leak-detector-selection.md` 与 `docs/gas-cabinet-tailgas-treatment.md`。")
    a("")
    a("**结果速览**")
    a("")
    a("| 分级 | 数量 | 气体 | 双层包容 |")
    a("|:---|---:|:---|:---|")
    cls1 = [r["f"] for r in rows if r["tgo_class"] == "I"]
    cls2c = [r["f"] for r in rows if r["tgo_class"] == "II" and r["corr"]]
    cls2n = [r["f"] for r in rows if r["tgo_class"] == "II" and not r["corr"]]
    clsN = [r["f"] for r in rows if r["tgo_class"] == "N"]
    clsNA = [r["f"] for r in rows if r["tgo_class"] == "NA"]
    a(f"| Class I（剧毒，LC50 ≤ 200 ppm） | {len(cls1)} | {'、'.join(cls1)} | **全部必做** |")
    a(f"| Class II 且腐蚀 | {len(cls2c)} | {'、'.join(cls2c)} | **全部必做** |")
    a(f"| Class II 非腐蚀 | {len(cls2n)} | {'、'.join(cls2n)} | CO 单层；**GeH4 判单层但配管双层**（自燃，见 §5.1） |")
    a(f"| 非 TGO（LC50 > 3000 ppm 或无 LC50 的窒息/可燃气体） | {len(clsN)} | {'、'.join(clsN)} | 本章不适用；**SiH4 自燃、HCl 腐蚀 → 配管双层**（§5.1） |")
    a(f"| 分级待定（无可靠 LC50） | {len(clsNA)} | {'、'.join(clsNA)} | 5 个待定 + SiCl4 已定 |")
    a("")
    n_tgo_dc = c_dc["双层（必做）"]
    n_final = sum(1 for r in rows if r["dc_final"].startswith("双层"))
    a(f"**TGO 双层名单合计 {n_tgo_dc} 种**：Class I 全量 + Class II 腐蚀性全量 + SiCl4。")
    a("")
    a(f"**配管双层合计 {n_final} 种**：上述 {n_tgo_dc} 种 + 三个「本章判单层、实际要双层」的例外——"
      "SiH4（自燃）、GeH4（自燃 + 剧毒）、HCl（腐蚀，仅超阈 4%）。"
      "两套数分别对应「与标准对账」和「下料出图」，不要混用，详见 §5.1。")
    a("")

    # ---- 1 判据 ----
    a("## 1. 判据与数据口径")
    a("")
    a("### 1.1 分级阈值")
    a("")
    a("| 等级 | 判据（§4） | 工程后果 |")
    a("|:---|:---|:---|")
    a("| Class I 剧毒 | 1 h 连续吸入对 200–300 g 白化大鼠 LC50 ≤ 200 ppm | 双层包容**一律必做**，不设条件 |")
    a("| Class II 毒性 | 同上，LC50 > 200 且 ≤ 3000 ppm | **仅当对主管路材质腐蚀**才要求双层 |")
    a("| 非 TGO | LC50 > 3000 ppm，或无 LC50 定义 | 本章不适用；由缺氧/可燃章节管 |")
    a("")
    a("> 2017 TGO 以 2000 ppm 为 Class II 上限，Micron 取保护性的 3000 ppm。"
      "本章按 3000 ppm 判，故 HCl（3124 ppm）落在非 TGO 一侧——仅超阈 4%，见 §6.3。")
    a("")
    a("### 1.2 三个必须知道的口径陷阱")
    a("")
    a("**① 时长不可混用。** LC50 是浓度×时间的函数，同一气体 10 min / 1 h / 4 h 可差数倍。"
      "标准定义写的是 **1 h 大鼠**，但多数厂商 SDS 只给 4 h 值。用 4 h 值去比 1 h 阈值会系统性偏严，"
      "极端情况会跨级：")
    a("")
    a("| 气体 | 1 h 值 | 4 h 值 | 分级后果 |")
    a("|:---|:---|:---|:---|")
    a("| WF6 | 217 ppm → Class II | 80 ppm → **Class I** | 跨级 |")
    a("| SiH2Cl2 | 小鼠 144 ppm/4h → Class I | 大鼠 215 ppm → **Class II** | 跨级 |")
    a("| AsH3 | 178 ppm → Class I | 45 ppm → Class I | 不跨级 |")
    a("| B2H6 | 15 min 159 ppm → Class I | 40 ppm → Class I | 不跨级 |")
    a("")
    a("本章的处理：**凡有 1 h 值优先用 1 h**（AsH3、F2、Cl2、ClF、HCl、SO2、BCl3、NH3），"
      "其余用 4 h 并在表中明标时长，数据级降为 B/C。**同一张表里混着两种时长，这是已知缺陷**——"
      "要做严格分级必须向厂商索取统一 1 h 大鼠数据。")
    a("")
    a("**② 无 LC50 不等于低毒。** 硅烷 LC50 9600 ppm、NF3 6700 ppm、NH3 4230 ppm，"
      "按判据都不属 TGO —— 但硅烷自燃、NF3 高温分解出 HF、氨强刺激。"
      "**分级判据只管「要不要双层包容」，不管「危不危险」**，不能用本章结论替代可燃/腐蚀/窒息章节（§6.2）。")
    a("")
    a("**③ 腐蚀性不是毒性的附属，要单独判。** 判定口径：对主管路材质（316L EP / SS316L）有腐蚀，"
      "或遇水水解生成 HF / HCl 者，记为「腐蚀」。干氯、干 HCl 对 316L 尚可，但工程上一律按腐蚀处理"
      "（湿气侵入是常态而非例外）。")
    a("")
    a("### 1.3 数据等级")
    a("")
    a("| 级 | 含义 |")
    a("|:---:|:---|")
    a("| A | 多源一致或厂商 SDS 明确给出该值（如 AsH3 178/1h、PH3 11/4h、Cl2 293/1h） |")
    a("| B | 单一可靠来源（RTECS / AEGL / 单一厂商 SDS），未见冲突 |")
    a("| C | 推定、换算所得或文献存在数量级冲突（BF3、TiCl4、SiHCl3、ClF） |")
    a("")
    a("### 1.4 伴热判据")
    a("")
    a(f"{HT_RULE}")
    a("")
    a("伴热需求只有「是/边缘」两种会进入例外讨论；判「否」的气体（AsH3、PH3、B2H6、F2、Cl2、H2S、SO2 等）"
      "本身是常压气体，冷凝不构成风险。")
    a("")

    # ---- 2 流程图 ----
    a("## 2. 流程图怎么读：伴热支路是「例外通道」，不是豁免条件")
    a("")
    a("```text")
    a("Gas / Vapor")
    a("├─ TGO Class I ?")
    a("│   ├─ Yes ──────────────────────────────▶ 判「需要伴热吗」")
    a("│   └─ No")
    a("│       └─ TGO Class II ?")
    a("│           ├─ No ───────────────────────▶ 单层足够")
    a("│           └─ Yes")
    a("│               └─ 气体对主管路腐蚀 ?")
    a("│                   ├─ No ───────────────▶ 单层足够")
    a("│                   └─ Yes ──────────────▶ 判「需要伴热吗」")
    a("│")
    a("└─ 判「需要伴热吗」")
    a("    ├─ No ─────────────────────────────▶ ★ 双层包容（必做）")
    a("    └─ Yes")
    a("        └─ 有可行的替代伴热管理方案？")
    a("            ├─ No ─────────────────────▶ ★ 双层包容（必做）")
    a("            └─ Yes")
    a("                └─ 满足三条替代要求？")
    a("                    ├─ No ─────────────▶ ★ 双层包容（必做）")
    a("                    └─ Yes ────────────▶ 单层包容可接受")
    a("```")
    a("")
    a("**关键理解：伴热否 / 有替代 / 满足三条，三条路里只有最后一条通向「单层」。**"
      "换句话说——")
    a("")
    a("- 不申请例外时，**伴热与否不影响结论**：Class I 和 Class II-腐蚀 都得双层；")
    a("- 伴热支路唯一的作用，是给「必须伴热的管路」留一条极窄的例外通道；")
    a("- 三条替代要求是并列关系（全部满足才行）：单卷 316L EP 预置伴热 / 焊点与伴热带接头只在"
      "源-箱-端三处 / 吹扫与钝化。实务上单卷定长 + 现场零焊点很难同时成立，"
      "**所以本章 18 种气体全部判双层，没有一种走例外**。")
    a("")
    a("因此可以再简化成一句话：**双层名单 = Class I ∪ (Class II ∩ 腐蚀)**。"
      "这条简化式与流程图等价，日常审图照这个查即可，不必每次重跑流程图。")
    a("")

    # ---- 3 总表 ----
    a("## 3. 分类结果总表（50 种）")
    a("")
    a(md_table(rows))
    a("")
    a("> 「腐蚀性」栏对非 TGO 与待定气体记「—」，因为这些气体不会走到腐蚀判定节点，填了也没有意义。")
    a("")
    a("> 「双层(TGO)」是照流程图跑出来的结论，用于与标准对账；**「配管」才是下料依据**。"
      "两列不一致的加粗显示，共 3 种（SiH4、GeH4、HCl），理由见 §5.1。")
    a("")

    # ---- 4 分组 ----
    a("## 4. 分组视图")
    a("")
    a("### 4.1 Class I 剧毒（11 种，全部双层）")
    a("")
    for r in [x for x in rows if x["tgo_class"] == "I"]:
        a(f"- **{r['f']} {r['cn']}** — LC50 {r['lc']:g} ppm（{r['dur']}/{r['sp']}，{r['grade']} 级）；"
          f"沸点 {r['bp']:g} °C → 伴热「{r['heat_trace']}」；{r['note']}")
    a("")
    a("### 4.2 Class II 且腐蚀（6 种，全部双层）")
    a("")
    for r in [x for x in rows if x["tgo_class"] == "II" and x["corr"]]:
        a(f"- **{r['f']} {r['cn']}** — LC50 {r['lc']:g} ppm（{r['dur']}，{r['grade']} 级）；"
          f"沸点 {r['bp']:g} °C → 伴热「{r['heat_trace']}」；{r['note']}")
    a("")
    a("### 4.3 Class II 且非腐蚀（2 种）—— 全表唯一能判「单层」的 TGO")
    a("")
    for r in [x for x in rows if x["tgo_class"] == "II" and not x["corr"]]:
        a(f"- **{r['f']} {r['cn']}** — LC50 {r['lc']:g} ppm（{r['dur']}）。按流程图：Class II → 非腐蚀 → "
          f"**单层足够**。{r['note']}")
    a("")
    a("这两条是全表最需要人工复核的结论：CO 保持单层，GeH4 因自燃改判双层（§5.1）。")
    a("")

    a("### 4.4 非 TGO（25 种）")
    a("")
    groups = [
        ("简单窒息性 / 空气", ["N2", "O2", "Ar", "He", "Ne", "Kr", "Xe", "Air", "CO2"]),
        ("可燃烃 / 氢", ["H2", "CH4", "C2H4", "C2H2", "C3H8", "C4H10"]),
        ("PFC / 含氟稳定气体", ["CF4", "C2F6", "C3F8", "C4F8", "C5F8", "SF6", "NF3"]),
        ("LC50 > 3000 ppm 的刺激性/腐蚀性气体", ["SiH4", "HCl", "NH3"]),
    ]
    for name, fs in groups:
        a(f"**{name}**：{'、'.join(fs)}")
        a("")
    a("其中 SiH4（9600）、NF3（6700）、NH3（4230）、HCl（3124）四种有明确 LC50 且刚过 3000 阈值，"
      "属「判据上不是 TGO、工程上仍高危」，单独说明见 §6.2。**SiH4 与 HCl 的配管仍为双层**"
      "（自燃 / 腐蚀），见 §5.1。")
    a("")
    a("**本章 25 种「非 TGO」里，只有 SiH4、HCl 需要双层**，其余 23 种（窒息性、可燃烃、PFC、NF3、NH3）"
      "按单层配置，包容需求由各自的缺氧/可燃/腐蚀章节决定。")
    a("")

    a("### 4.5 分级待定（6 种：无可靠 LC50）")
    a("")
    for r in [x for x in rows if x["tgo_class"] == "NA"]:
        a(f"- **{r['f']} {r['cn']}** — {r['src']}；沸点 {r['bp']:g} °C。{r['note']}")
    a("")
    a("这 6 种对**双层名单没有影响**：CHF3、CH2F2、CH3F、C4F6、N2O 皆非腐蚀且沸点 < 10 °C，"
      "即便定成 Class II 也只判单层；SiCl4 已按「腐蚀 + 需伴热」直接判双层。"
      "所以本章 18 种的双层结论不受这 6 个待定项影响——**这是可以带条件出图的**。")
    a("")

    # ---- 5 双层名单 ----
    a("## 5. 双层包容名单（18 种）")
    a("")
    a("按配管施工视角重排，逐气给出伴热与例外可能性：")
    a("")
    a("| 气体 | 分级依据 | 伴热 | 例外可能性 | 配管要点 |")
    a("|:---|:---|:---:|:---|:---|")
    tips = {
        "NO": "在管内即氧化为 NO2，内管材质按硝酸工况考虑",
        "PH3": "ppb 级泄漏即可超标，双层内管优先 EP 级",
        "B2H6": "自燃，双层外管须防负压失效",
        "AsH3": "TLV 0.05 ppm，焊点氦检从严",
        "BF3": "水解生成 HF，内管须无水无脂",
        "ClF": "强氧化 + 强腐蚀，材质须钝化（Ni/蒙乃尔）",
        "F2": "干氟可钝化 316L，但湿气即灾难，双层外管兼作泄漏捕集",
        "WF6": "沸点 17 °C，伴热温度与压力联锁，防固化堵管",
        "Cl2": "干氯可，湿氯强腐蚀；双层外管排气接洗涤",
        "H2S": "生成金属硫化物，内管避免铜合金",
        "SO2": "遇水成亚硫酸，坡度与排凝",
        "BCl3": "沸点 12.6 °C，水解成 HCl，伴热 + 全氦检",
        "TiCl4": "沸点 136 °C 全表最高，伴热温度上限严控，水解剧烈",
        "SiCl4": "沸点 57.6 °C，水解生成 HCl + SiO2 堵管",
        "SiH2Cl2": "沸点 8.3 °C 且自燃，伴热与防火花并重",
        "SiHCl3": "沸点 31.8 °C，易燃 + 水解，伴热区须防爆",
        "POCl3": "沸点 105.8 °C，水解成磷酸 + HCl",
        "PCl3": "沸点 76.1 °C，水解成亚磷酸 + HCl",
    }
    for r in rows:
        if not r["dc"].startswith("双层"):
            continue
        if r["tgo_class"] == "NA":
            basis = "待定（按腐蚀 + 伴热从严重）"
        elif r["tgo_class"] == "I":
            basis = f"Class I {r['lc']:g}"
        else:
            basis = f"Class II 腐蚀 {r['lc']:g}"
        exc = "无（伴热，例外需 MOC）" if r["heat_trace"] == "是" else (
            "无（伴热边缘）" if r["heat_trace"] == "边缘" else "无（不需伴热，无例外通道）")
        a(f"| {r['f']} {r['cn']} | {basis} | {r['heat_trace']} | {exc} | {tips.get(r['f'], '')} |")
    a("")
    a("> 「例外可能性」栏全是「无」，是因为例外通道要求同时满足三条替代要求，而当前 50 种气体"
      "无一具备该条件的工程证据。若后续确有单卷预置伴热方案，按 §2 三条逐条举证后再走 MOC。")
    a("")
    a(f"> 本表是 **TGO 维度**的 {n_tgo_dc} 种。配管口径还要叠加 §5.1 的 3 种（SiH4、GeH4、HCl），"
      f"合计 {n_final} 种；两套数不要混用。")
    a("")

    # ---- 5.1 自燃维度 ----
    a("### 5.1 自燃性气体：本标准判据之外的另一半（SiH4 / GeH4 / Si2H6 / B2H6 / PH3 / SiH2Cl2）")
    a("")
    a("**先给结论：自燃性气体按国标与项目 RFP 都是双层；但本章的 TGO 流程图会把 SiH4、GeH4 判成单层。"
      "两个答案都成立，因为它们回答的不是同一个问题——一个判毒性，一个判自燃。**")
    a("")
    a("#### 三套口径对照")
    a("")
    a("| 判据来源 | 适用范围 | 对自燃气体的口径 | 落到 SiH4 / GeH4 |")
    a("|:---|:---|:---|:---|")
    a("| Global EHS Rev.5 §8.2.1 | **只针对 TGO**（按 LC50 定义） | **不管**——全文无 pyrophoric 条款 "
      "| SiH4 非 TGO → 单层；GeH4 Class II 非腐蚀 → 单层 |")
    a("| GB 50646-2020 §6.3.5 | 特种气体管道设计 | 「具有**自燃性**、剧毒性、强腐蚀性的特种气体，"
      "宜采用双套管设计」 | 双层 |")
    a("| 本项目 RFP F-GBU-06-03-920 | F18P4 特气供应系统 | §2.4.20/21/25：自燃（**SiH4、Si2H6、MMS**）"
      "采双层管 + stop spacer + PT 连 GIS | 双层（强制） |")
    a("")
    a("原文核对：Global EHS Rev.5 共 23 页，检索 `pyrophoric` / `silane` / `germane` **零命中**；"
      "§8.2.1 的双层判据只有两句——Class I 全量、Class II 且腐蚀。"
      "所以「流程图判硅烷单层」不等于「标准允许硅烷单层」，而是**这份标准不管这件事**。"
      "乙硅烷另有独立文件 `Global PSM - Minimum Requirements for Disilane`（本标准 §5 References 引用），"
      "可佐证自燃气体走的是另一条规范线。")
    a("")
    a("#### 为什么自燃必须双层（机制，不是保守加码）")
    a("")
    a("1. **没有响应时间窗**。毒性气体泄漏靠「侦测 → 报警 → 撤离/切断」，有分钟级缓冲；"
      "SiH4 接触空气即自燃（约 1.4% 以上可不需点火源），GeH4 同理。"
      "侦测器来不及动作，只能靠物理屏障把泄漏关在环形空间里。")
    a("2. **火焰看不见、会回燃**。硅烷火焰近乎透明、辐射热低，人员难以察觉；"
      "火焰可沿管内向上游回燃（flashback），故 RFP 另要求 **stop spacer**。")
    a("3. **外管就是捕集腔**。环形空间抽真空/充惰气 + PT 或侦测，是唯一能在 primary 失效第一秒发现的"
      "手段——构造要求与 §8.2.2 对 TGO 的双层完全一致。")
    a("")
    a("#### 但「双层」不等于「全程双层」——按管段分")
    a("")
    a("| 管段 | 做法 | 依据 |")
    a("|:---|:---|:---|")
    a("| BSGS / 气柜 → Fab 气体沟、HPM → Fab | **双层 + stop spacer + PT→GIS** | RFP §2.4.20~25 |")
    a("| 气柜内钢瓶 → pigtail → 阀组 | 单层，但整体处于排风 enclosure | "
      "GB 50646 §6.1.4（机械连接置于排风罩内）；柜体本身即第二层包容 |")
    a("| 穿越不使用此类气体的房间 | 套管或双层管 | GB 50646 §6.1.5 |")
    a("| VMB / VDB → tool 末端 | 本项目按 RFP 纳入双层；既有厂多为单层 + tool 端 enclosure | "
      "RFP D-07 涵盖 VMB/VDB |")
    a("")
    a("#### 混合气不降级")
    a("")
    a("GeH4 在 fab 内多以 **1% GeH4/H2** 使用（本项目 RFP 第 6 项 gas mixer 即列此配比）。"
      "稀释降低的是自燃倾向，不改变毒性——GeH4 TLV 0.2 ppm，1% 混合气泄漏后仍可迅速到 ppm 级。"
      "故混合气同样走双层，报警按 GeH4 组分设点。")
    a("")
    a("#### 本章的处理")
    a("")
    a("- 表内 `dc` 字段**保留 TGO 维度原判**，供与标准对账、应对稽核；")
    a("- 新增 `pyrophoric` 与 `dc_final` 字段，`dc_final` 是**配管结论**（已按上表取严）；")
    a("- **出图、报价、MOC 一律用 `dc_final`，不用 `dc`。**")
    a("")

    # ---- 6 裁决 ----
    a("## 6. 裁决记录与待裁决项")
    a("")
    a("### 6.1 锗烷：已裁决为双层（原「单层悖论」）")
    a("")
    a("原判：LC50 310 ppm（4 h 大鼠）→ Class II 非腐蚀 → 流程图**单层足够**。")
    a("裁决：**配管双层**。两条独立理由都指向双层——自燃维度（GB 50646-2020 §6.3.5 把「自燃性」"
      "与「剧毒性、强腐蚀性」并列为双套管情形；本项目 RFP §2.4.20 明列自燃气体双层）"
      "与毒性维度（TLV 0.2 ppm、与砷烷同为溶血剂，工程上应按 Class I 精神处理）。推导见 §5.1。")
    a("")
    a("保留原判记录的价值，在于证明「本章单层」与「实际双层」并不矛盾，而是维度不同；"
      "任何拿 TGO 表直接下料的动作都会在这里翻车。")
    a("")
    a("CO 仍为单层：LC50 1807 ppm 落 Class II 非腐蚀，且不自燃、不腐蚀。"
      "其风险是剧毒 + 可燃，靠毒性报警联锁与通风控制，不靠双层。"
      "注意 CO 的报警必须按 TLV 25 ppm 设点，不能按 LEL——10% LEL 已远超致死浓度。")
    a("")
    a("### 6.2 硅烷、HCl、氨落在「非 TGO」意味着什么")
    a("")
    a("| 气体 | LC50 | 为什么不是 TGO | 但要注意 |")
    a("|:---|:---|:---|:---|")
    a("| SiH4 | 9600 ppm/4h | 硅烷本身低毒，致死靠窒息而非毒性 | **自燃**（空气中自燃，爆炸极限 0.8–98%），双层来自自燃条款 |")
    a("| NF3 | 6700 ppm/4h | 本身近乎惰性 | 高温分解生成 HF，尾气端与裂解段才是风险点 |")
    a("| NH3 | 4230 ppm/1h（小鼠） | 略超 3000 阈值 | 强刺激 + 可燃，TLV 25 ppm，报警按毒性设点 |")
    a("| HCl | 3124 ppm/1h | **仅超阈 4%** | 见 §6.3，是全表最脆弱的判定 |")
    a("")
    a("### 6.3 三个「翻个身就变级」的判定")
    a("")
    a("| 气体 | 现判 | 若换口径 | 后果 |")
    a("|:---|:---|:---|:---|")
    a("| HCl | 非 TGO（3124/1h vs 3000 阈） | 用 4 h 值（约 1300–2000 ppm）→ Class II 且腐蚀 | **从「不适用」变「双层必做」** |")
    a("| WF6 | Class I（80/4h） | 用 1 h 值 217 ppm → Class II | 结论不变（仍双层），但分级标签变 |")
    a("| SiH2Cl2 | Class I（157/4h 大鼠） | 用 215 ppm（RTECS 大鼠）→ Class II | 结论不变（仍双层） |")
    a("")
    a("HCl 这一条建议**直接按双层设计**：超阈只有 4%，落在测量与换算误差内，"
      "而且 HCl 是强腐蚀气体、遇水即盐酸，工程上没有任何理由给它单层。"
      "把它记作「非 TGO 但按双层设计」并在备注写清理由，比争 4% 更有意义。")
    a("")
    a("### 6.4 BF3 的两套文献差 10 倍")
    a("")
    a("Rusch 1986 / 德国 MAK：1210 mg/m³ ≈ **436 ppm**（Class II）；"
      "台湾劳安所 A 卡 / 工研院危害卡：110 mg/m³ ≈ **40 ppm**（Class I）。")
    a("两者相差 10 倍，但**两条路都通向双层**（Class I 直判；Class II 因腐蚀也判），"
      "所以工程结论不受影响。本章取 436（一手文献），并在数据里保留冲突记录。")
    a("")
    a("### 6.5 库内「ClF」到底是什么")
    a("")
    a("仓库气体清单写作 **ClF**，但半导体行业常用的是 **ClF3（三氟化氯，腔体清洗）**，"
      "单氟化氯 ClF 几乎不作工艺气体。本章按 ClF3 取值（137 ppm/1h，C 级）。"
      "**须核实物料实际是哪个**：若是 ClF，则无可靠毒理数据，需按「未知高毒 + 强腐蚀」从严处理。")
    a("")

    # ---- 7 衔接 ----
    a("## 7. 与厂内既有资料的衔接")
    a("")
    a("| 既有资料 | 本章的增量 | 建议动作 |")
    a("|:---|:---|:---|")
    a("| `docs/gas-leak-detector-selection.md`（50 气体 × 侦测器） | 给出 TGO 等级与双层要求 | 在该矩阵加两列「TGO 等级」「双层」，与本表 join（分子式为主键） |")
    a("| `docs/toxic-chem-ops-standard.md` §8 报警四级 | 本章只判包容，不判报警 | 双层名单内气体一律适用「min(5×TLV, 0.5×IDLH) 自动切断」 |")
    a("| `data/gas_safety.json`（LEL/可燃性） | 非 TGO 气体的可燃判据在那里 | SiH4/H2/CH4 等按该库判可燃，本章不重复 |")
    a("| `data/ehs_tgm_dc_standard.json` | 本章是其 Appendix 1 的落地执行 | 两份 JSON 可交叉校验：等级阈值应一致 |")
    a("")
    a("**建议的 join 键是分子式**（`formula`）。50 种气体的分子式在 `leak_detection_matrix.json`、"
      "`gas_safety.json`、本章 JSON 三处一致，可直接做三表关联，不需要人工对照。")
    a("")

    # ---- 8 待核 ----
    a("## 8. 待核清单")
    a("")
    a("出图前须闭环的项，按优先级：")
    a("")
    a("| 优先级 | 事项 | 涉及气体 | 需要什么 |")
    a("|:---:|:---|:---|:---|")
    a("| P1 | 统一 LC50 时长口径 | 全表 | 向厂商索取 1 h 大鼠吸入 LC50；至少补齐 WF6、SiH2Cl2、SiHCl3 的 1 h 值 |")
    a("| P1 | 核实 ClF 物料 | ClF | MSDS + 瓶身标签，确认是 ClF3 还是 ClF |")
    a("| P1 | HCl 定级 | HCl | 决策：按双层设计（建议）还是按非 TGO 单层 |")
    a("| P2 | 自燃气体的双层范围 | SiH4、Si2H6、GeH4、PH3 | 已定双层（§5.1）；"
      "待确认的是管段边界（VMB→tool 是否纳入）与 stop spacer 间距 |")
    a("| P2 | 混合气是否降级 | 1%GeH4/H2、稀释 PH3 | 与厂内 EHS 确认：混合气是否仍按纯气双层，"
      "或可只做单层 + 柜内 enclosure |")
    a("| P2 | 6 个待定项 | CHF3、CH2F2、CH3F、C4F6、N2O、SiCl4 | 厂内 SDS 原件 |")
    a("| P2 | BF3 文献取舍 | BF3 | 确认厂内 SDS 采用哪套值，并在 MOC 记录 |")
    a("| ~~P2~~ | ~~锗烷双层需求~~ | GeH4 | **已闭环**：判双层，见 §5.1 / §6.1 |")
    a("| P3 | TiCl4 换算复核 | TiCl4 | 原文 100 mg/m³/4h 的出处，确认换算基数 |")
    a("")
    n_lc = sum(1 for r in rows if r["lc"])
    n_non = sum(1 for r in rows if not r["lc"] and r["tgo_class"] == "N")
    n_na = sum(1 for r in rows if not r["lc"] and r["tgo_class"] == "NA")
    a(f"## 附录 A　LC50 取值与出处（有 LC50 的 {n_lc} 种）")
    a("")
    a("| 气体 | LC50 取值 | 出处 / 依据 | 备注 |")
    a("|:---|:---|:---|:---|")
    for r in rows:
        if not r["lc"]:
            continue
        a(f"| {r['f']} | {r['lc']:g} ppm / {r['dur']} / {r['sp']} | {r['src']} | {r['grade']} 级 |")
    a("")
    a(f"> 剩余 {len(rows) - n_lc} 种无 LC50：{n_non} 种为简单窒息 / 可燃 / PFC（本不设 LC50，"
      f"归非 TGO），{n_na} 种见 §4.5 待定。")
    a("")
    a("---")
    a("")
    a(f"*本表由 `tools/build_toxic_classification.py` 生成，数据源 `data/toxic_gas_classification.json`。"
      f"更新日期 {META['updated']}。*")
    a("")
    a("**免责**：LC50 取自公开 SDS / AEGL / RTECS 文献，非厂内受控 SDS；"
      "分级结论须以厂内 SDS 原件与 MOC 记录复核后方可用于设计。")
    return "\n".join(L)


def main():
    rows = enrich()
    payload = {"meta": META, "heat_trace_rule": HT_RULE, "gases": rows}
    pj = os.path.join(ROOT, "data", "toxic_gas_classification.json")
    with open(pj, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    print("wrote", pj, len(rows), "gases")

    pm = os.path.join(ROOT, "docs", "toxic-gas-classification.md")
    with open(pm, "w", encoding="utf-8") as f:
        f.write(build_md(rows))
    print("wrote", pm)

    import collections
    print("class:", dict(collections.Counter(r["tgo_class"] for r in rows)))
    print("dc:", dict(collections.Counter(r["dc"] for r in rows)))


if __name__ == "__main__":
    main()
