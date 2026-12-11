# -*- coding: utf-8 -*-
"""把 toxic_gas_classification.json 导成配管视角的 CSV 素材（供建表引擎使用）。

输出三份：
  piping_double.csv    配管双层 21 种
  piping_single.csv    非双层 29 种（配管单层 24 + 分级待定 5，用「配管状态」区分）
  piping_all.csv       50 种全表对照（dc vs dc_final）
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "data", "toxic_gas_classification.json")
OUT = os.path.join(ROOT, ".sheet-materials", "20261211_133637")

# 配管要点：18 种来自 docs/toxic-gas-classification.md §5，另 3 种（SiH4/GeH4/HCl）为本次补充
TIPS = {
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
    "SiH4": "自燃，1.4% 以上遇空气即燃；外管兼作捕集，配 stop spacer 防回燃",
    "GeH4": "自燃 + TLV 0.2 ppm；1% 混合气同样双层，报警按 GeH4 组分设点",
    "HCl": "强腐蚀，遇水成盐酸；内管 EP + 外管 PT 监测",
}

SINGLE_TIPS = {
    "窒息": "单层 SS316L EP，末端限流与泄压；关注缺氧（<19.5%）",
    "可燃": "单层 SS316L，防静电接地，25%/50% LEL 报警与切断",
    "PFC": "单层，常温吸附无效；NF3 注意高温分解生成 HF",
    "刺激": "单层，强刺激 + 可燃，报警按 TLV 设点不按 LEL",
    "CO": "单层；剧毒 + 可燃，报警按 TLV 25 ppm 设点，不可按 LEL",
}


def basis_of(r):
    """双层依据：TGO 判据 / 自燃 / 腐蚀取严。"""
    if r["dc"].startswith("双层"):
        if r["tgo_class"] == "I":
            return "TGO Class I"
        if r["tgo_class"] == "II":
            return "TGO Class II + 腐蚀"
        return "分级待定，腐蚀 + 伴热从严重"
    if r["pyrophoric"]:
        return "自燃（非 TGO 判据）"
    if r["f"] == "HCl":
        return "腐蚀取严（LC50 仅超阈 4%）"
    return "—"


def exception_of(r):
    if not r["dc"].startswith("双层"):
        return "—"
    if r["heat_trace"] == "是":
        return "可申请：三条替代要求 + MOC"
    if r["heat_trace"] == "边缘":
        return "可申请（伴热边缘）：三条 + MOC"
    return "无（不需伴热，无例外通道）"


def kind_of(r):
    f = r["f"]
    if f == "CO":
        return "CO"
    if f in ("N2", "O2", "Ar", "He", "Ne", "Kr", "Xe", "Air", "CO2"):
        return "窒息"
    if f in ("H2", "CH4", "C2H4", "C2H2", "C3H8", "C4H10"):
        return "可燃"
    if f in ("CF4", "C2F6", "C3F8", "C4F8", "C5F8", "SF6", "NF3"):
        return "PFC"
    return "刺激"


COLS = ["序号", "气体", "中文名", "CAS", "TGO等级", "LC50(ppm)", "时长/种属",
        "腐蚀性", "沸点(°C)", "伴热", "双层依据", "配管判定", "例外通道", "配管要点"]


def row_of(r, idx):
    corr = "—" if r["corr"] is None else ("是" if r["corr"] else "否")
    return [idx, r["f"], r["cn"], r["cas"],
            {"I": "Class I", "II": "Class II", "N": "非 TGO", "NA": "待定"}[r["tgo_class"]],
            r["lc"] if r["lc"] else "—",
            f"{r['dur']} / {r['sp']}" if r["dur"] else "—",
            corr, r["bp"], r["heat_trace"], basis_of(r),
            "双层" if r["dc_final"].startswith("双层") else ("待定" if r["dc"] == "待定" else "单层"),
            exception_of(r), TIPS.get(r["f"], "")]


def main():
    d = json.load(open(SRC, encoding="utf-8"))
    gs = d["gases"]
    os.makedirs(OUT, exist_ok=True)

    dbl = [r for r in gs if r["dc_final"].startswith("双层")]
    sgl = [r for r in gs if not r["dc_final"].startswith("双层")]

    # 双层清单：Class I → Class II 腐蚀 → SiCl4（待定-腐蚀）→ 自燃（SiH4/GeH4）→ HCl 取严
    def grp_dbl(r):
        b = basis_of(r)
        if b == "TGO Class I":
            return 0
        if b == "TGO Class II + 腐蚀":
            return 1
        if b.startswith("分级待定"):
            return 2
        if b.startswith("自燃"):
            return 3
        return 4

    dbl.sort(key=lambda r: (grp_dbl(r), r["no"]))

    # 非双层清单：先配管单层，再分级待定
    sgl.sort(key=lambda r: (1 if r["dc"] == "待定" else 0, r["no"]))

    with open(os.path.join(OUT, "piping_double.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for i, r in enumerate(dbl, 1):
            w.writerow(row_of(r, i))

    with open(os.path.join(OUT, "piping_single.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLS[:11] + ["配管状态", "配管判定", "例外通道", "配管要点"])
        for i, r in enumerate(sgl, 1):
            st = "分级待定" if r["dc"] == "待定" else "配管单层"
            tips = SINGLE_TIPS.get(kind_of(r), "")
            w.writerow(row_of(r, i)[:11] + [st, row_of(r, i)[11],
                                            row_of(r, i)[12], tips])

    with open(os.path.join(OUT, "piping_all.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["序号", "气体", "中文名", "TGO等级", "LC50(ppm)", "腐蚀性", "沸点(°C)",
                    "伴热", "双层(TGO维度)", "配管(dc_final)", "两列是否一致", "备注"])
        for r in gs:
            same = "是" if r["dc"] == r["dc_final"] else "否"
            w.writerow([r["no"], r["f"], r["cn"], r["tgo_class"], r["lc"] or "—",
                        "—" if r["corr"] is None else ("是" if r["corr"] else "否"),
                        r["bp"], r["heat_trace"], r["dc"], r["dc_final"], same, r["note"]])

    print("double", len(dbl), "single", len(sgl), "->", OUT)


if __name__ == "__main__":
    main()
