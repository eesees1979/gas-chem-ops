#!/usr/bin/env python3
"""从 cylinders.json 生成《钢瓶标准气体体积转换表.xlsx》。"""
import json
import subprocess
import sys
from pathlib import Path

try:
    import openpyxl
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "openpyxl>=3.1.0"])
    import openpyxl

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter


def xl_color(css_hex: str) -> str:
    value = css_hex.removeprefix("#").upper()
    if len(value) != 6:
        raise ValueError(f"Expected #RRGGBB, got: {css_hex}")
    return "FF" + value


XL_PRIMARY = xl_color("#006699")
XL_HEADER_TXT = xl_color("#FFFFFF")
XL_INPUT = xl_color("#E8F2F8")
XL_CALC = xl_color("#F2F4F7")
XL_BORDER = xl_color("#D5DCE4")
XL_WARN = xl_color("#FFF4E5")
XL_MUTED = xl_color("#646A73")

thin = Side(style="thin", color=XL_BORDER)
border = Border(left=thin, right=thin, top=thin, bottom=thin)
center = Alignment(horizontal="center", vertical="center", wrap_text=True)
left = Alignment(horizontal="left", vertical="center", wrap_text=True)
right = Alignment(horizontal="right", vertical="center")

SRC = Path(r"E:/智能体/WorkBuddy/automation-2026-12-07-10-09-02/gas-chem-ops/data/cylinders.json")
OUT = Path(r"E:/智能体/WorkBuddy/automation-2026-12-07-10-09-02/gas-chem-ops/data/templates/钢瓶标准气体体积转换表.xlsx")

gases = json.loads(SRC.read_text(encoding="utf-8"))["gases"]
STD_BAR = 1.01325
MOLAR_VOL = 22.414

wb = Workbook()
wb.properties.title = "钢瓶标准气体体积转换表"

# ---------------- Sheet1: 转换总表 ----------------
ws = wb.active
ws.title = "转换总表"

# 锚点：第1行标题、第2行表头、第3~52行数据（50种）
HEADER_ROW = 2
DATA_START = 3
DATA_END = DATA_START + len(gases) - 1

headers = ["序号", "气体名称", "分子式", "类型", "摩尔质量(g/mol)",
           "钢瓶容积(L)", "充压(bar)", "充装量(kg)", "整瓶Nm³", "每公斤Nm³", "备注"]
for col, name in enumerate(headers, 1):
    c = ws.cell(HEADER_ROW, col, name)
    c.fill = PatternFill("solid", fgColor=XL_PRIMARY)
    c.font = Font(bold=True, color=XL_HEADER_TXT, size=11)
    c.alignment = center
    c.border = border

ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(headers))
t = ws.cell(1, 1, "钢瓶标准气体体积转换表（50 种常用气体 · 高压压缩 / 液化）")
t.font = Font(bold=True, size=15, color=XL_PRIMARY)
t.alignment = center

for i, g in enumerate(gases):
    r = DATA_START + i
    is_comp = g["type"] == "compressed"
    ws.cell(r, 1, i + 1)
    ws.cell(r, 2, g["name"])
    ws.cell(r, 3, g["formula"])
    ws.cell(r, 4, "压缩" if is_comp else "液化")
    ws.cell(r, 5, g["molar_mass"])
    ws.cell(r, 6, g["cyl_l"])
    ws.cell(r, 7, g["fill_bar"] if is_comp else None)
    ws.cell(r, 8, None if is_comp else g["fill_kg"])
    # 整瓶 Nm3：按类型分支，除法分母空/0 保护
    ws.cell(r, 9,
            f'=IF(D{r}="压缩",'
            f'IF(OR(F{r}="",F{r}=0,G{r}="",G{r}=0),"",F{r}*G{r}/{STD_BAR}),'
            f'IF(OR(H{r}="",H{r}=0,E{r}="",E{r}=0),"",H{r}*{MOLAR_VOL}/E{r}))')
    # 每公斤 Nm3
    ws.cell(r, 10, f'=IF(OR(E{r}="",E{r}=0),"",{MOLAR_VOL}/E{r})')
    ws.cell(r, 11, g.get("note", ""))
    for col in range(1, len(headers) + 1):
        c = ws.cell(r, col)
        c.border = border
        c.alignment = left if col == 11 else (right if col in (5, 6, 7, 8, 9, 10) else center)
        if col in (6, 7, 8):
            c.fill = PatternFill("solid", fgColor=XL_INPUT)  # 手填规格
        if col in (9, 10):
            c.fill = PatternFill("solid", fgColor=XL_CALC)   # 公式列
        if col == 9:
            c.number_format = "0.0"
        if col == 10:
            c.number_format = "0.000"

widths = {"A": 7, "B": 18, "C": 12, "D": 9, "E": 17, "F": 14,
          "G": 12, "H": 12, "I": 13, "J": 13, "K": 34}
for col, w in widths.items():
    ws.column_dimensions[col].width = w
ws.freeze_panes = "D3"
ws.auto_filter.ref = f"A{HEADER_ROW}:K{DATA_END}"
ws.row_dimensions[1].height = 30
ws.row_dimensions[HEADER_ROW].height = 32
ws.sheet_properties.tabColor = XL_PRIMARY

# ---------------- Sheet2: 快速计算器 ----------------
calc = wb.create_sheet("快速计算器")
calc.column_dimensions["A"].width = 22
calc.column_dimensions["B"].width = 20
calc.column_dimensions["C"].width = 4
calc.column_dimensions["M"].width = 18
calc.merge_cells("A1:B1")
c = calc["A1"]
c.value = "钢瓶体积快速计算器"
c.font = Font(bold=True, size=15, color=XL_PRIMARY)
c.alignment = center
calc.row_dimensions[1].height = 30

rows = [
    (3, "选择气体", "氢气"),
    (4, "瓶型", '=IFERROR(VLOOKUP(B3,转换总表!$B$3:$K$52,3,FALSE),"")'),
    (5, "整瓶 Nm³", '=IFERROR(VLOOKUP(B3,转换总表!$B$3:$K$52,8,FALSE),"")'),
    (6, "每公斤 Nm³", '=IFERROR(VLOOKUP(B3,转换总表!$B$3:$K$52,9,FALSE),"")'),
    (8, "输入公斤数 kg", 5),
    (9, "标准体积 Nm³ →", '=IF(OR(B8="",B6="",B6=0),"",B8*B6)'),
    (11, "输入标准体积 Nm³", 100),
    (12, "质量 kg →", '=IF(OR(B11="",B6="",B6=0),"",B11/B6)'),
]
for r, label, value in rows:
    a = calc.cell(r, 1, label)
    a.font = Font(bold=(r in (9, 12)), size=11)
    a.alignment = left
    b = calc.cell(r, 2, value)
    b.alignment = center
    b.border = border
    a.border = border
    if r in (4, 5, 6, 9, 12):
        b.fill = PatternFill("solid", fgColor=XL_CALC)
    else:
        b.fill = PatternFill("solid", fgColor=XL_INPUT)
    if r in (6, 9, 12):
        b.number_format = "0.000"
    if r == 5:
        b.number_format = "0.0"

# 隐藏辅助列 M：气体名列表，供下拉引用
for i, g in enumerate(gases):
    calc.cell(DATA_START - 2 + i, 13, g["name"])
calc.column_dimensions["M"].hidden = True
dv = DataValidation(type="list", formula1=f"=$M$1:$M${len(gases)}", allow_blank=False)
dv.error = "请从下拉列表中选择气体"
dv.errorTitle = "无效气体"
dv.showErrorMessage = True
calc.add_data_validation(dv)
dv.add(calc["B3"])
calc.sheet_properties.tabColor = XL_PRIMARY

# ---------------- Sheet3: 换算说明 ----------------
doc = wb.create_sheet("换算说明")
doc.column_dimensions["A"].width = 18
doc.column_dimensions["B"].width = 78
notes = [
    ("标准状态", "0 °C、1.01325 bar，每摩尔理想气体体积 22.414 L。"),
    ("压缩气体", "Nm³ = 钢瓶容积(L) × 充压(bar) ÷ 1.01325（理想气体近似，按常规 40 L / 150 bar 瓶估算）。"),
    ("液化气体", "Nm³ = 充装量(kg) × 22.414 ÷ 摩尔质量(g/mol)（按液量充装换算）。"),
    ("每公斤体积", "Nm³/kg = 22.414 ÷ 摩尔质量(g/mol)，用于任意质量换算。"),
    ("颜色约定", "浅蓝底 = 可手填规格/输入；浅灰底 = 公式计算，请勿覆盖。"),
    ("特种瓶", "硅烷 SiH4 按 50 bar、六氟化钨 WF6 按 30 bar、液氯按 500 kg 大瓶估算。"),
    ("乙炔", "溶解于丙酮的多孔填料瓶，按充装量估算。"),
    ("免责", "所有数值为参考估算，实际充装量以钢瓶铭牌、现场 SOP 与供应商规格为准。"),
    ("数据来源", "gas-chem-ops/data/cylinders.json（50 种气体）。"),
]
doc.merge_cells("A1:B1")
c = doc["A1"]
c.value = "换算原理与使用说明"
c.font = Font(bold=True, size=15, color=XL_PRIMARY)
c.alignment = center
doc.row_dimensions[1].height = 30
for i, (k, v) in enumerate(notes):
    r = 3 + i
    a = doc.cell(r, 1, k)
    a.font = Font(bold=True, color=XL_PRIMARY)
    a.fill = PatternFill("solid", fgColor=XL_INPUT)
    a.alignment = center
    a.border = border
    b = doc.cell(r, 2, v)
    b.alignment = left
    b.border = border
    if k == "免责":
        b.fill = PatternFill("solid", fgColor=XL_WARN)
doc.sheet_properties.tabColor = XL_PRIMARY

wb.save(OUT)
print(f"saved {OUT} sheets={wb.sheetnames} gases={len(gases)}")
