#!/usr/bin/env python3
"""压力读数基准校验工具（教学参考版）。

用法: python pressure_check.py <气体公式> <读数bar>
示例: python pressure_check.py CF4 14.2
"""
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "gases.json"


def load_baseline() -> dict:
    return json.loads(DATA.read_text(encoding="utf-8"))


def check(gas: str, reading: float, tol: float = 1.0) -> str:
    data = load_baseline()
    for g in data["gases"]:
        if g["formula"].upper() == gas.upper():
            base = g["typical_supply_bar"]
            if abs(reading - base) <= tol:
                return f"[OK] {gas}: {reading} bar 在基准 {base}±{tol} bar 区间内"
            return f"[WARN] {gas}: {reading} bar 偏离基准 {base} bar（容差 ±{tol}），请排查减压阀/管路"
    return f"[ERR] 未在基准库中找到气体 {gas}"


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    print(check(sys.argv[1], float(sys.argv[2])))
