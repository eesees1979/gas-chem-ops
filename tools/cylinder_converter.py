#!/usr/bin/env python3
"""钢瓶气体体积转换工具（教学参考版）。

将高压/液化钢瓶的充装量换算为标准状态气体体积（Nm3）。

用法:
  python cylinder_converter.py <气体公式>            # 输出该气体整瓶 Nm3
  python cylinder_converter.py <气体公式> --kg <n>   # 换算 n kg 气体为 Nm3
  python cylinder_converter.py                      # 列出全部 50 种气体

转换原理:
  压缩气体（理想气体近似）: Nm3 = 钢瓶容积(L) x 充压(bar) / 1.01325
  液化气体:                Nm3 = 充装量(kg) x 22.414 / 摩尔质量(g/mol)
  通用（每公斤气体体积）:  Nm3/kg = 22.414 / 摩尔质量
"""
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "cylinders.json"
STD_BAR = 1.01325
MOLAR_VOLUME = 22.414  # 标准状态下每摩尔气体升数


def load_gases() -> list:
    return json.loads(DATA.read_text(encoding="utf-8"))["gases"]


def find(gas: str):
    for g in load_gases():
        if g["formula"].upper() == gas.upper():
            return g
    return None


def per_kg_nm3(molar_mass: float) -> float:
    """每公斤该气体在标准状态下的体积（Nm3/kg）。"""
    return MOLAR_VOLUME / molar_mass


def cylinder_nm3(g: dict) -> float:
    """整瓶气体的标准体积（Nm3）。"""
    if g["type"] == "compressed":
        return g["cyl_l"] * g["fill_bar"] / STD_BAR
    return g["fill_kg"] * MOLAR_VOLUME / g["molar_mass"]


def show(g: dict, kg: float | None = None) -> None:
    name, m = g["name"], g["molar_mass"]
    if kg is not None:
        print(f"[OK] {g['formula']} ({name}): {kg} kg = {kg * per_kg_nm3(m):.1f} Nm3")
        return
    print(
        f"[OK] {g['formula']} ({name}) [{g['type']}]: "
        f"整瓶约 {cylinder_nm3(g):.0f} Nm3 "
        f"(每公斤 {per_kg_nm3(m):.3f} Nm3/kg)"
    )


def main() -> None:
    args = sys.argv[1:]
    gases = load_gases()
    if not args:
        print(f"共 {len(gases)} 种气体。用法: python cylinder_converter.py <公式> [--kg n]")
        for g in gases:
            show(g)
        return
    gas = args[0]
    g = find(gas)
    if g is None:
        print(f"[ERR] 未找到气体 {gas}，可用公式见 data/cylinders.json")
        sys.exit(1)
    kg = None
    if len(args) >= 3 and args[1] == "--kg":
        kg = float(args[2])
    show(g, kg)


if __name__ == "__main__":
    main()
