#!/usr/bin/env python3
"""混合气体安全浓度计算工具（教学参考版）。

依据 ISO 10156:2017 / GB/T 34710.3-2017，实现分享 Excel 模板中的两套计算：
  1) 可燃性判定：方法一 x 值法 + 方法二 左/右比较法
  2) 爆炸极限计算：LEL混、UEL混、实际浓度 C、落入爆炸区判定、UEL 混合变化

用法:
  python gas_safety.py list                        # 列出气体库
  python gas_safety.py find 氢气                    # 查某气体参数
  python gas_safety.py flammable H2=7 CO2=93       # 可燃性判定（B.1 应为不可燃）
  python gas_safety.py flammable H2=2 CH4=8 Ar=25 He=65   # B.2 应为可燃
  python gas_safety.py explosive H2=10 CH4=30 N2=60 --mix 0.15
      # 爆炸极限：前若干为可燃组分，惰性组分按 Kk 计；--mix 为可燃小计掺混比例
  python gas_safety.py selftest                    # 用标准附录 B 两实例自检

数据: data/gas_safety.json。Tci/LEL/UEL 以小数存储，输入体积分数填百分数数值（7 表示 7%）。
免责: 参数为参考值，实际以现场 SOP、安全规章及供应商技术资料为准。
"""
import argparse
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "gas_safety.json"

# 常见别名（公式 -> 库内名称），便于按现场习惯输入
ALIAS = {
    "H2": "氢气", "CH4": "甲烷", "CO": "一氧化碳", "NH3": "氨",
    "H2S": "硫化氢", "PH3": "磷化氢", "SiH4": "硅烷", "B2H6": "乙硼烷",
    "AsH3": "砷化氢", "GeH4": "锗烷", "C2H4": "乙烯", "C2H2": "乙炔",
    "C3H8": "丙烷", "C4H10": "正丁烷", "N2": "氮气", "CO2": "二氧化碳",
    "O2": "氧气", "Ar": "氩气", "He": "氦气", "Ne": "氖气", "Kr": "氪气",
    "Xe": "氙气", "SF6": "六氟化硫", "CF4": "四氟化碳", "C3F8": "八氟丙烷",
    "N2O": "氧化亚氮(笑气)", "Cl2": "氯气", "F2": "氟气", "H2O": "水蒸气",
}


def load_db() -> dict:
    return json.loads(DATA.read_text(encoding="utf-8"))


def build_index(db: dict) -> dict:
    idx = {}
    for g in db["gases"]:
        idx[g["name"]] = g
        idx[g["name"].lower()] = g
        idx[g["en"].lower()] = g
    for formula, name in ALIAS.items():
        if name in idx:
            idx[formula.lower()] = idx[name]
    return idx


def lookup(token: str, idx: dict) -> dict:
    g = idx.get(token.lower()) or idx.get(token)
    if g is None:
        raise ValueError(f"气体库中未找到: {token}")
    return g


def parse_pairs(tokens, idx):
    """解析 NAME=VOL 列表，返回 [(gas, vol)]。"""
    out = []
    for t in tokens:
        if "=" not in t:
            raise ValueError(f"参数格式应为 气体名=体积分数，收到: {t}")
        name, vol = t.split("=", 1)
        try:
            v = float(vol)
        except ValueError:
            raise ValueError(f"体积分数不是数值: {vol}")
        out.append((lookup(name, idx), v))
    return out


def check_total(pairs, tol=1e-6):
    total = sum(v for _, v in pairs)
    if abs(total - 100.0) > tol:
        raise ValueError(f"体积分数合计应为 100%，当前为 {total:.6g}%，请先调整配比")
    return total


def flammable(pairs):
    """方法一 x 与 方法二 左/右；返回判定字典。"""
    check_total(pairs)
    flamm = [(g, v) for g, v in pairs if g["group"] == "flammable"]
    inert = [(g, v) for g, v in pairs if g["group"] == "inert"]
    oxidizing = [(g, v) for g, v in pairs if g["group"] == "oxidizing"]

    # H18 = ΣAi/100 + ΣKk·Bk/100
    h = (sum(v for _, v in flamm) + sum(g["kk"] * v for g, v in inert)) / 100.0
    if h == 0:
        raise ValueError("分母为 0，无法计算")
    # x = Σ (Ai/100/H) / Tci
    x = sum((v / 100.0 / h) / g["tci"] for g, v in flamm)
    # 左 = Σ Ai/100·(1/Tci - 1)；右 = Σ Kk·Bk/100
    left = sum(v / 100.0 * (1.0 / g["tci"] - 1.0) for g, v in flamm)
    right = sum(g["kk"] * v / 100.0 for g, v in inert)
    is_flammable = x > 1.0 or left > right
    result = {
        "h": h, "x": x, "left": left, "right": right,
        "verdict": "可燃气体" if is_flammable else "不可燃气体",
        "oxidizing_warning": bool(oxidizing),
    }
    return result


def explosive(pairs, mix_ratio):
    """爆炸极限：LEL混/UEL混/C/是否落入爆炸区/UEL 混合变化。

    mix_ratio: 可燃小计的掺混比例（0~1），实际浓度 C = 可燃小计 × mix_ratio。
    """
    check_total(pairs)
    flamm = [(g, v) for g, v in pairs if g["group"] == "flammable"]
    inert = [(g, v) for g, v in pairs if g["group"] == "inert"]
    oxidizing = [(g, v) for g, v in pairs if g["group"] == "oxidizing"]
    if not flamm:
        raise ValueError("未提供可燃组分，无法计算爆炸极限")
    missing = [g["name"] for g, _ in flamm if g.get("uel") is None]
    if missing:
        return {"error": "UEL 数据缺失，无法判定", "missing": missing}

    subtotal = sum(v for _, v in flamm)
    if subtotal == 0:
        raise ValueError("可燃小计为 0")
    # LEL混 = 100 / Σ(Vi/可燃小计 / LELi)
    lel_mix = 100.0 / sum((v / subtotal) / g["lel"] for g, v in flamm)
    uel_mix = 100.0 / sum((v / subtotal) / g["uel"] for g, v in flamm)
    # 掺混前加权 UEL（体积分数加权）
    uel_weighted = sum(v * g["uel"] for g, v in flamm) / subtotal * 100.0
    uel_shift = uel_mix - uel_weighted
    c = subtotal * mix_ratio
    return {
        "flammable_subtotal": subtotal,
        "inert_subtotal": sum(v for _, v in inert),
        "mix_ratio": mix_ratio,
        "lel_mix": lel_mix,
        "uel_mix": uel_mix,
        "uel_weighted": uel_weighted,
        "uel_shift_pp": uel_shift,
        "concentration": c,
        "in_explosive_range": lel_mix <= c <= uel_mix,
        "verdict": "落入爆炸区" if lel_mix <= c <= uel_mix else "未落入爆炸区",
        "oxidizing_warning": bool(oxidizing),
    }


def fmt(v, digits=6):
    return f"{v:.{digits}f}".rstrip("0").rstrip(".")


def cmd_list(db, args):
    groups = args.group
    print(f"气体库共 {len(db['gases'])} 种"
          f"（可燃 {db['meta']['counts']['flammable']} / "
          f"惰性 {db['meta']['counts']['inert']} / "
          f"氧化性 {db['meta']['counts']['oxidizing']}）")
    for g in db["gases"]:
        if groups and g["group"] not in groups:
            continue
        if g["group"] == "flammable":
            uel = fmt(g["uel"] * 100, 1) + "%" if g.get("uel") is not None else "未收录"
            detail = f"Tci={fmt(g['tci']*100,1)}%  LEL={fmt(g['lel']*100,1)}%  UEL={uel}"
        elif g["group"] == "inert":
            detail = f"Kk={fmt(g['kk'], 2)}"
        else:
            detail = "标准不适用"
        print(f"  [{g['group']:<10}] {g['name']:<16} {g['en']:<28} {detail}")


def cmd_find(db, args):
    idx = build_index(db)
    g = lookup(args.keyword, idx)
    print(json.dumps(g, ensure_ascii=False, indent=2))


def cmd_flammable(db, args):
    idx = build_index(db)
    pairs = parse_pairs(args.components, idx)
    r = flammable(pairs)
    print(f"可燃性判定（{len(pairs)} 组分，合计 100%）")
    print(f"  H = {fmt(r['h'])}")
    print(f"  方法一 x = {fmt(r['x'])}  (>1 判可燃)")
    print(f"  方法二 左 = {fmt(r['left'])} ，右 = {fmt(r['right'])}  (左>右 判可燃)")
    print(f"  结论: {'🔴 ' if r['verdict']=='可燃气体' else '🟢 '}{r['verdict']}")
    if r["oxidizing_warning"]:
        print("  ⚠ 含氧化性气体，ISO 10156 标准不适用，须另行评估")


def cmd_explosive(db, args):
    idx = build_index(db)
    pairs = parse_pairs(args.components, idx)
    r = explosive(pairs, args.mix)
    if "error" in r:
        print(f"⚠ {r['error']}: {', '.join(r['missing'])}")
        return
    print(f"爆炸极限计算（可燃小计 {fmt(r['flammable_subtotal'],2)}%，"
          f"惰性小计 {fmt(r['inert_subtotal'],2)}%，掺混比例 {fmt(r['mix_ratio'],4)}）")
    print(f"  LEL混 = {fmt(r['lel_mix'],4)}%")
    print(f"  UEL混 = {fmt(r['uel_mix'],4)}%")
    print(f"  掺混前加权 UEL = {fmt(r['uel_weighted'],4)}%")
    print(f"  UEL 混合变化 = {fmt(r['uel_shift_pp'],4)} 百分点（负值=上限收窄）")
    print(f"  实际浓度 C = {fmt(r['concentration'],4)}%")
    print(f"  结论: {'💥 ' if r['in_explosive_range'] else '🟢 '}{r['verdict']}")
    if r["oxidizing_warning"]:
        print("  ⚠ 含氧化性气体，ISO 10156 标准不适用，须另行评估")


def cmd_selftest(db, args):
    idx = build_index(db)
    cases = [
        ("B.1", ["H2=7", "CO2=93"], lambda r: not (r["x"] > 1 or r["left"] > r["right"]),
         0.869, "不可燃"),
        ("B.2", ["H2=2", "CH4=8", "Ar=25", "He=65"],
         lambda r: (r["x"] > 1 or r["left"] > r["right"]), 1.560, "可燃"),
    ]
    ok = True
    for name, comps, pred, expected_x, expected_verdict in cases:
        r = flammable(parse_pairs(comps, idx))
        passed = pred(r) and abs(r["x"] - expected_x) < 0.001
        print(f"[{name}] x={fmt(r['x'])}（期望 {expected_x}）  "
              f"左={fmt(r['left'])} 右={fmt(r['right'])}  "
              f"判定={r['verdict']}（期望 {expected_verdict}）  "
              f"{'PASS' if passed else 'FAIL'}")
        ok = ok and passed
    # 爆炸极限演示：B.2 组分 + 掺混 0.15 -> LEL混 4.29 / UEL混 18.75 / C=6
    r = explosive(parse_pairs(["H2=10", "CH4=30", "N2=60"], idx), 0.15)
    demo_ok = (abs(r["lel_mix"] - 4.2927) < 0.01 and abs(r["uel_mix"] - 18.75) < 0.01
               and abs(r["uel_shift_pp"] + 11.25) < 0.01 and r["in_explosive_range"])
    print(f"[爆炸极限演示] LEL混={fmt(r['lel_mix'],4)} UEL混={fmt(r['uel_mix'],4)} "
          f"UEL变化={fmt(r['uel_shift_pp'],4)} C={fmt(r['concentration'],4)} "
          f"结论={r['verdict']}  {'PASS' if demo_ok else 'FAIL'}")
    ok = ok and demo_ok
    if not ok:
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd")
    p = sub.add_parser("list", help="列出气体库")
    p.add_argument("--group", choices=["flammable", "inert", "oxidizing"], action="append")
    p.set_defaults(func=cmd_list)
    p = sub.add_parser("find", help="查气体参数")
    p.add_argument("keyword")
    p.set_defaults(func=cmd_find)
    p = sub.add_parser("flammable", help="可燃性判定")
    p.add_argument("components", nargs="+", help="气体=体积分数% ，如 H2=7 CO2=93")
    p.set_defaults(func=cmd_flammable)
    p = sub.add_parser("explosive", help="爆炸极限计算")
    p.add_argument("components", nargs="+", help="气体=体积分数% ，合计 100")
    p.add_argument("--mix", type=float, default=1.0, help="可燃小计掺混比例（0~1）")
    p.set_defaults(func=cmd_explosive)
    p = sub.add_parser("selftest", help="标准附录 B 实例自检")
    p.set_defaults(func=cmd_selftest)

    args = parser.parse_args()
    if not args.cmd:
        parser.print_help()
        return
    db = load_db()
    try:
        args.func(db, args)
    except (ValueError, KeyError) as exc:
        print(f"[ERR] {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
