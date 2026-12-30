# -*- coding: utf-8 -*-
"""EFDS Hook-up P&ID 前置校验与工程规则校核工具（自我配套版）

功能（不替代 EFDS 自动生成 P&ID）：
  1. UM 表导入与列名映射（标准扁平 CSV / 珠海 70K 多 Sheet xlsx / SMIC VMB Dispense Form）
  2. 需求数据校验 V01~V09（空值、重复、系统名归一、尺寸口径、单位、设备分组、伴热保温）
  3. Take-off 分支点建议（按楼栋/楼层/系统/介质/尺寸/压力分组，流量求和）
  4. 工程规则校核 H01~H04（伴热判据）、G01~G06（101 种气体全集/TGO/安全浓度/侦测/尾气/PCM）
  5. BOM 对照汇总（按系统、材质、接口形式、阀盘、加热控制箱、预留阀）

数据权威：gas-ops 仓库 5 份气体 JSON 合并全集 101 种 + 伴热/侦测/尾气/PCM 矩阵。
用法：python efds_check.py <UM表.csv/.xlsx> [--out 输出目录] [--vendor auto|standard|zhuhai_70k|smic_vmb]
"""
import argparse
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
DATA = os.path.join(REPO, 'data')


def load_json(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def norm_key(s):
    s = str(s or '')
    s = re.sub(r'[（(\[].*?[)）\]]', '', s)
    return re.sub(r'[\s\-—·]', '', s).strip().lower()


def build_gas_master():
    """合并仓库全部 5 份气体 JSON，得 101 种气体全集（与 merge_all_gases.py 同口径）。"""
    gases = load_json(os.path.join(DATA, 'gases.json'))['gases']
    safety = load_json(os.path.join(DATA, 'gas_safety.json'))['gases']
    cyl = load_json(os.path.join(DATA, 'cylinders.json'))['gases']
    tgo_doc = load_json(os.path.join(DATA, 'toxic_gas_classification.json'))
    leak = load_json(os.path.join(DATA, 'leak_detection_matrix.json'))['gases']
    tail = load_json(os.path.join(DATA, 'tailgas_treatment_matrix.json'))['gases']

    master = {}

    def put(name, **kw):
        k = norm_key(name)
        if not k or k in ('na', 'none', 'null', 'nan', '-'):
            return None
        if k not in master:
            master[k] = {'name': name, 'en': '', 'f': '', 'cat': '', 'grp': '',
                         'bar': None, 'cyl': '', 'tgo': '', 'tgo_class': '', 'heat_trace': '',
                         'dc': '', 'bp': None, 'haz': '', 'detect': '', 'tci': None,
                         'lel': None, 'uel': None, 'tail_group': '', 'adsorption': '', 'src': []}
        r = master[k]
        for f, v in kw.items():
            if v in (None, '', [], 'NA', 'na'):
                continue
            if f == 'src':
                if v not in r['src']:
                    r['src'].append(v)
            elif r[f] in (None, '', []):
                r[f] = v
        return r

    for g in safety:
        put(g['name'], en=g.get('en', ''), grp=g.get('group', ''),
            tci=g.get('tci'), lel=g.get('lel'), uel=g.get('uel'), src='安全库')
    for g in gases:
        put(g['name'], en=g.get('formula', ''), f=g.get('formula', ''),
            cat=g.get('category', ''), bar=g.get('typical_supply_bar'), src='特气清单')
    for g in cyl:
        put(g['name'], f=g.get('formula', ''),
            cyl=f"{g.get('cyl_l')}L/{g.get('fill_bar')}bar", src='钢瓶库')
    for g in tgo_doc['gases']:
        put(g.get('cn', ''), en=g.get('en', ''), f=g.get('f', ''),
            tgo=g.get('grade', ''), tgo_class=g.get('tgo_class', ''),
            heat_trace=g.get('heat_trace', ''), dc=g.get('dc', ''),
            bp=g.get('bp'), src='TGO分级')
    for g in leak:
        put(g['name'], f=g.get('formula', ''), haz=g.get('primary_hazard', ''),
            detect=g.get('recommended_principle', ''), src='侦测矩阵')
    for g in tail:
        put(g['name'], tail_group=g.get('collection_group', ''),
            adsorption=g.get('adsorption_grade', ''), src='尾气矩阵')

    # 英文/分子式索引，方便 NF3 / SiH4 / WF6 等直接命中
    by_formula = {}
    for k, r in master.items():
        for alias in (r['f'], r['en'], r['name']):
            ak = norm_key(alias)
            if ak and ak not in ('na', 'none'):
                by_formula.setdefault(ak, r)
    return master, by_formula, tgo_doc.get('heat_trace_rule', '')


def lookup_gas(medium, master, by_formula):
    k = norm_key(medium)
    if not k or k in ('na', 'none', 'null', 'nan', '-'):
        return None
    if k in master:
        return master[k]
    if k in by_formula:
        return by_formula[k]
    # 去掉常见后缀如 96% / -IN / 气体
    k2 = re.sub(r'\d+(?:\.\d+)?\s*%', '', k).strip()
    k2 = re.sub(r'[-_](in|out|sup|return)$', '', k2)
    hit = master.get(k2) or by_formula.get(k2)
    if hit:
        return hit
    if k2.endswith('气'):
        return master.get(k2[:-1]) or by_formula.get(k2[:-1])
    return None


def normalize_system(val, cmap):
    s = str(val or '').strip()
    if not s:
        return '', False
    # 全词或包含匹配，按标准名长度降序避免误判
    for std, aliases in sorted(cmap['system_normalization'].items(), key=lambda x: -len(x[0])):
        for a in aliases:
            if s.lower() == a.lower():
                return std, std != s
    for std, aliases in sorted(cmap['system_normalization'].items(), key=lambda x: -len(x[0])):
        for a in aliases:
            if a.lower() in s.lower():
                return std, std != s
    return s, False


def build_alias_index(cmap, vendor='standard'):
    idx = {}
    for key, names in cmap['vendor_aliases']['standard'].items():
        for n in names:
            idx[norm_key(n)] = key
    if vendor == 'smic_vmb':
        for key, n in cmap['vendor_aliases']['smic_vmb_dispense'].items():
            idx[norm_key(n)] = key
    return idx


def map_row(row, alias_idx):
    out = {}
    for k, v in row.items():
        if k is None:
            continue
        key = alias_idx.get(norm_key(k))
        if key and (out.get(key) in (None, '')):
            out[key] = str(v).strip() if v is not None else ''
    return out


def is_blank(v):
    return v is None or str(v).strip() in ('', 'NA', 'na', 'N/A', 'None', 'none', 'null', '-', '—')


def read_csv_um(path, alias_idx):
    with open(path, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    return [map_row(r, alias_idx) for r in rows], 'csv'


def read_xlsx_um(path, alias_idx, cmap, vendor='auto'):
    import openpyxl
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    out = []
    fmt = 'xlsx_flat'
    sheet_map = cmap['vendor_aliases'].get('zhuhai_70k_sheet_map', {})
    is_zhuhai = any(s.strip() in sheet_map for s in wb.sheetnames)
    if vendor == 'zhuhai_70k' or (vendor == 'auto' and is_zhuhai):
        fmt = 'xlsx_zhuhai_multisheet'
        for sn in wb.sheetnames:
            sn_clean = sn.strip()
            if sn_clean not in sheet_map:
                continue
            sys_name = sheet_map[sn_clean]
            ws = wb[sn]
            # 真实 UM 表表头在第 6/7 行
            header_row = None
            raw_rows = list(ws.iter_rows(max_row=min(ws.max_row, 12), values_only=True))
            for i, r in enumerate(raw_rows[:8]):
                cells = [str(c).strip() for c in r if c is not None and str(c).strip()]
                if 'ToolID' in cells or 'Tool ID' in cells:
                    header_row = i
                    break
            if header_row is None:
                continue
            # 两行表头合并（第 6 行主标题 + 第 7 行 Max/Min 子标题）
            h1 = [str(c).strip() if c is not None else '' for c in raw_rows[header_row]]
            h2 = [str(c).strip() if c is not None else '' for c in raw_rows[header_row + 1]] if header_row + 1 < len(raw_rows) else []
            merged = []
            for j, a in enumerate(h1):
                b = h2[j] if j < len(h2) else ''
                if b and b.lower() in ('max', 'min', 'avg', 'idle', 'material', 'fitting type', 'fitting size (inch)', 'fitting size (inch/mm/a)'):
                    merged.append(f'{a} {b}' if a else b)
                else:
                    merged.append(a)
            # 按列位置向后填充合并的表头（Excel 合并单元格）
            last = ''
            for j, a in enumerate(merged):
                if a:
                    last = a
                else:
                    merged[j] = last
            carry = {}
            for r in ws.iter_rows(min_row=header_row + 2, values_only=True):
                d = {}
                for j, v in enumerate(r):
                    if j < len(merged) and merged[j]:
                        d[merged[j]] = v
                m = map_row(d, alias_idx)
                if not any(not is_blank(x) for x in m.values()):
                    continue
                # Excel 合并单元格向下填充（ToolID / 序号 / 楼层 / 部件名称 / Unit Code）
                for cf in ('tool_id', 'seq', 'floor', 'part_name', 'unit_code', 'building'):
                    if is_blank(m.get(cf)) and cf in carry:
                        m[cf] = carry[cf]
                    elif not is_blank(m.get(cf)):
                        carry[cf] = m[cf]
                m.setdefault('system', sys_name)
                # 真实 UM 表压力/流量分 Max/Min 列，需要合成
                pmax = m.get('pressure_max')
                if not m.get('pressure') and pmax:
                    m['pressure'] = pmax
                out.append(m)
        wb.close()
        return out, fmt
    # 一般扁平 xlsx（含 VMB Dispense Form）
    ws = wb[wb.sheetnames[0]]
    raw = list(ws.iter_rows(values_only=True))
    hi = next((i for i, r in enumerate(raw[:8]) if any('Tool ID' in str(c) or 'ToolID' in str(c) for c in r if c is not None)), 1)
    headers = [str(c).strip() if c is not None else '' for c in raw[hi]]
    last = ''
    for j, a in enumerate(headers):
        if a: last = a
        else: headers[j] = last
    for r in raw[hi + 1:]:
        d = {headers[j]: v for j, v in enumerate(r) if j < len(headers) and headers[j]}
        m = map_row(d, alias_idx)
        if any(not is_blank(x) for x in m.values()):
            if vendor == 'smic_vmb':
                m.setdefault('system', 'Chemical')
            out.append(m)
    wb.close()
    return out, fmt


def detect_vendor_from_headers(um_path, cmap):
    """自动判别 SMIC VMB Dispense Form 等专用表头，避免列名映射漏挂。"""
    import openpyxl
    # 仅用专用列作签名，避免与珠海 70K 的 Tool ID / Stick / Chemical 等通用列冲突
    smic = cmap['vendor_aliases']['smic_vmb_dispense']
    sig = {norm_key(smic[k]) for k in ('valve_panel', 'medium', 'spare_valve')}
    try:
        wb = openpyxl.load_workbook(um_path, read_only=True, data_only=True)
        ws = wb[wb.sheetnames[0]]
        hits = 0
        for r in ws.iter_rows(max_row=8, values_only=True):
            cells = [norm_key(c) for c in r if c is not None]
            hits = max(hits, len(set(cells) & sig))
            if hits >= 2:
                break
        wb.close()
        return 'smic_vmb' if hits >= 2 else 'auto'
    except Exception:
        return 'auto'


def run(um_path, out_dir=None, vendor='auto'):
    cmap = load_json(os.path.join(HERE, 'column_map.json'))
    rules = load_json(os.path.join(HERE, 'rules.json'))
    master, by_formula, heat_rule = build_gas_master()
    ext = os.path.splitext(um_path)[1].lower()
    detected = None
    if vendor == 'auto' and ext in ('.xlsx', '.xlsm'):
        detected = detect_vendor_from_headers(um_path, cmap)
        if detected != 'auto':
            vendor = detected
    alias_idx = build_alias_index(cmap, vendor)
    if ext == '.csv':
        rows, fmt = read_csv_um(um_path, alias_idx)
    elif ext in ('.xlsx', '.xlsm'):
        rows, fmt = read_xlsx_um(um_path, alias_idx, cmap, vendor)
    else:
        raise ValueError('仅支持 CSV / XLSX / XLSM 输入')

    out_dir = out_dir or os.path.join(HERE, 'reports')
    os.makedirs(out_dir, exist_ok=True)
    findings = []
    row_gas = {}
    takeoff = defaultdict(lambda: {'flow_sum': 0.0, 'count': 0, 'rows': [], 'unit': ''})

    def add(code, level, row_idx, msg, detail=''):
        findings.append({'code': code, 'level': level, 'row': row_idx, 'msg': msg, 'detail': detail})

    group_map = defaultdict(set)
    seen = set()
    true_flags = set(cmap['insulation_flag']['true_values'])
    req_fields = cmap['required_by_format'].get(fmt, cmap['required_by_format']['csv'])
    req_names = {f['key']: f['name'] for f in cmap['standard_fields']}
    size_res = [re.compile(p, re.I) for p in cmap['size_patterns']]
    flow_units = set(cmap['unit_vocabulary']['flow'])
    pressure_units = set(cmap['unit_vocabulary']['pressure'])
    power_units = set(cmap['unit_vocabulary']['power'])
    all_units = flow_units | pressure_units | power_units

    for i, r in enumerate(rows, 1):
        seq = r.get('seq', '')
        tool = r.get('tool_id', '')
        sys_raw = r.get('system', '')
        sys_std, changed = normalize_system(sys_raw, cmap)
        if changed:
            r['system'] = sys_std
            add('V03', 'WARN', i, f"系统名归一：{sys_raw} → {sys_std}")
        medium = r.get('medium', '')
        size = r.get('size', '')
        pressure = r.get('pressure', '')
        flow = r.get('flow', '')
        unit = r.get('unit', '')
        insul = r.get('insulation', '')
        heat_box = r.get('heat_box', '')

        # V01 必填（按输入格式采用对应必填集，避免厂商表无此列时误报）
        for key in req_fields:
            if key == 'size' and sys_std == 'Power':
                continue  # 电气回路无管径
            if is_blank(r.get(key)):
                add('V01', 'ERROR', i, f"必填字段「{req_names.get(key, key)}」为空", f"tool={tool} sys={sys_std}")
        # V02 重复（仅当接口与介质均非空时才判重，避免合并单元格/空行误报）
        dup_key = (tool, seq, sys_std, r.get('interface', ''), medium)
        if not is_blank(r.get('interface')) and not is_blank(medium) and dup_key in seen:
            add('V02', 'ERROR', i, f"重复需求项 {dup_key}")
        seen.add(dup_key)
        # V04 尺寸格式
        if not is_blank(size) and not any(p.search(size) for p in size_res):
            add('V04', 'WARN', i, f"接口尺寸格式非标准：{size}", f"tool={tool}")
        # V05 单位
        if (not is_blank(pressure) or not is_blank(flow)) and is_blank(unit):
            add('V05', 'WARN', i, '压力/流量已填但单位为空')
        elif not is_blank(unit) and unit not in all_units:
            add('V05', 'WARN', i, f"单位不在词表内：{unit}")
        # V06 设备分组一致性
        if not is_blank(seq):
            group_map[seq].add((r.get('building', ''), r.get('floor', ''), tool))
        # V07 伴热保温与加热控制箱
        need_heat = insul.strip() in true_flags
        if need_heat and is_blank(heat_box):
            add('V07', 'ERROR', i, '隔热保温/加热需求为 E/是，但加热控制箱编号为空', f"tool={tool} medium={medium}")
        # V09 预留阀
        sv = r.get('spare_valve', '')
        if not is_blank(sv) and sv.lower() not in ('auto', 'manual', 'spare', 'none', '是', '否', 'y', 'n'):
            add('V09', 'WARN', i, f"预留阀控制方式非标准：{sv}")

        # V08 + G01~G05 气体规则
        g = lookup_gas(medium, master, by_formula)
        row_gas[i] = g
        if sys_std == 'Specialty Gas' or g:
            if g:
                add('G01', 'INFO', i,
                    f"气体命中：{g['name']} (TGO={g['tgo'] or '-'}, 危害={g['haz'] or '-'}, 侦测={g['detect'] or '-'}, 尾气组={g['tail_group'] or '-'})",
                    f"TCI={g['tci']} LEL={g['lel']} 伴热判据={g['heat_trace']}")
                if g['tgo'] in ('A', 'B') or g['tgo_class'] in ('A', 'B'):
                    add('G02', 'WARN', i, f"TGO {g['tgo'] or g['tgo_class']} 级气体：须双层包容/独立排风/禁与不相容气体共管", g['name'])
                if g['lel'] is not None:
                    add('G03', 'WARN', i, f"可燃气体 LEL={g['lel']}：须可燃侦测与防火间距", g['name'])
                # H02~H04 伴热判据
                ht = str(g['heat_trace'] or '')
                if '需伴热' in ht and not need_heat and is_blank(r.get('trace_method')):
                    add('H02', 'WARN', i, f"{g['name']} 按常压沸点判「需伴热」，但 UM 表未标加热需求", heat_rule[:80])
                elif '边缘' in ht and not need_heat:
                    add('H03', 'WARN', i, f"{g['name']} 伴热判「边缘」，须按供应压力与环境温度从严确认", heat_rule[:80])
                elif '不需' in ht and need_heat:
                    add('H04', 'INFO', i, f"{g['name']} 判「不需伴热」但 UM 表标 E，复核是否现场另设保温")
                # G05 PCM/VFC 判据
                try:
                    fv = float(flow)
                    if 'slpm' in unit.lower() and fv > 10:
                        add('G05', 'INFO', i, f"尖峰流量 {fv} slpm > 10 SLM：可评估 PCM/VFC 供应模式")
                except (ValueError, TypeError):
                    pass
            elif sys_std == 'Specialty Gas' and not is_blank(medium):
                add('V08', 'INFO', i, f"介质「{medium}」未命中仓库 101 种气体全集，需人工确认/补录", f"tool={tool}")

        # Take-off 分组
        tk = (r.get('building', ''), r.get('floor', ''), sys_std, medium, size, pressure)
        t = takeoff[tk]
        t['count'] += 1
        t['rows'].append(f"{tool}/{r.get('interface', '')}")
        t['unit'] = unit
        try:
            t['flow_sum'] += float(flow)
        except (ValueError, TypeError):
            pass

    # 多 Sheet 厂商 UM 表的「序号」是单表内部部件序号，不做跨表分组一致性判定
    if fmt == 'csv':
        for seq, vals in group_map.items():
            if len(vals) > 1:
                add('V06', 'ERROR', 0, f"序号 {seq} 对应多组楼栋/楼层/设备编号，须核对分组：{sorted(vals)}")

    # D01~D08 气体泄漏侦测器（GDS/GMS）勾兑
    gds = rules.get('gas_detection_rules', {})
    gds_by_gas = defaultdict(lambda: {'n': 0, 'g': None, 'styles': set()})
    for i, g in row_gas.items():
        if not g:
            continue
        e = gds_by_gas[g['name']]
        e['n'] += 1
        e['g'] = g
        st = str(rows[i - 1].get('detector') or '').strip()
        if st:
            e['styles'].add(st)
    forbid = {
        'CH2F2': ('催化燃烧', 'LEL'),
        'CH3F': ('热解电化学',),
        'C4F8': ('Vertex',),
        'C5F8': ('Vertex',),
    }
    for i, g in row_gas.items():
        if not g:
            continue
        f = str(g['f'] or '').upper()
        st = str(rows[i - 1].get('detector') or '')
        if f in forbid and st and any(k in st for k in forbid[f]):
            add('D02', 'WARN', i, f"{g['name']} 侦测原理须复核：{forbid[f]} 不适用或存在交叉干扰", st)

    gds_path = os.path.join(out_dir, 'gds_summary.csv')
    with open(gds_path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['气体', '分子式', 'TGO', '危害', '仓库侦测原理', 'VMB布点基准', '报警口径', '需求条数', '表内侦测形式'])
        for name, e in sorted(gds_by_gas.items(), key=lambda x: -x[1]['n']):
            g = e['g']
            w.writerow([name, g['f'], g['tgo'], g['haz'], g['detect'],
                        gds.get('placement_matrix', {}).get('VMB', ''),
                        '半导体常见 黄1/2TLV·红1TLV；GB/T50493 有毒≤100%/200%OEL、可燃≤25%/50%LEL、O2 19.5%/23.5%VOL',
                        e['n'], '; '.join(sorted(e['styles']))])
    if gds_by_gas:
        add('D01', 'INFO', 0, f"GDS 勾兑：命中 {len(gds_by_gas)} 种气体，按 101 种气体全集输出侦测原理与布点建议", '详见 gds_summary.csv')
        add('D06', 'INFO', 0, 'GDS I/O 预留：DI/DO 预留主工程 20% 供二次配侦测器扩充；报警 ≤1 分钟，SCADA 显示 <2 秒')

    # 输出 Take-off 建议 CSV
    tk_path = os.path.join(out_dir, 'takeoff_suggestions.csv')
    with open(tk_path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['楼栋', '楼层', '系统', '介质', '尺寸', '压力', '需求条数', '流量合计', '单位', '需求明细(工具/接口)'])
        for k, v in sorted(takeoff.items(), key=lambda x: (x[0][0], x[0][1], x[0][2], x[0][3])):
            w.writerow(list(k) + [v['count'], round(v['flow_sum'], 4), v['unit'], '; '.join(v['rows'][:8])])

    # 输出 findings CSV
    fd_path = os.path.join(out_dir, 'validation_findings.csv')
    with open(fd_path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['规则码', '级别', '行号', '说明', '详情'])
        for x in findings:
            w.writerow([x['code'], x['level'], x['row'], x['msg'], x['detail']])

    # BOM 对照汇总
    sys_cnt = Counter(r.get('system', '') for r in rows)
    mat_cnt = Counter(r.get('material', '') for r in rows if not is_blank(r.get('material')))
    fit_cnt = Counter(r.get('fitting_type', '') for r in rows if not is_blank(r.get('fitting_type')))
    panel_set = sorted(set(r.get('valve_panel', '') for r in rows if not is_blank(r.get('valve_panel'))))
    box_set = sorted(set(r.get('heat_box', '') for r in rows if not is_blank(r.get('heat_box'))))
    bom_path = os.path.join(out_dir, 'bom_summary.csv')
    with open(bom_path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['类别', '项目', '数量/条数', '备注'])
        for k, v in sys_cnt.most_common(): w.writerow(['系统', k, v, ''])
        for k, v in mat_cnt.most_common(): w.writerow(['接口材质', k, v, '与等级库核对'])
        for k, v in fit_cnt.most_common(): w.writerow(['接口形式', k, v, '与等级库核对'])
        w.writerow(['阀盘', '数量', len(panel_set), '; '.join(panel_set)])
        w.writerow(['加热控制箱', '数量', len(box_set), '; '.join(box_set)])
        w.writerow(['Take-off 分支点', '数量', len(takeoff), '按楼栋/楼层/系统/介质/尺寸/压力分组'])

    # Markdown 报告
    lv = Counter(x['level'] for x in findings)
    md = []
    md.append('# EFDS Hook-up P&ID 前置校验报告\n')
    md.append(f'- 输入文件：`{um_path}`')
    md.append(f'- 解析格式：`{fmt}`；需求条数：**{len(rows)}**')
    md.append(f'- 气体主表：仓库 5 份 JSON 合并 **{len(master)} 种**')
    md.append(f'- 校验发现：ERROR {lv["ERROR"]} / WARN {lv["WARN"]} / INFO {lv["INFO"]}')
    md.append('')
    md.append('## 1. 校验发现（按规则码）\n')
    md.append('| 规则码 | 级别 | 条数 | 说明 |')
    md.append('|---|---:|---:|---|')
    by_code = defaultdict(lambda: {'level': '', 'n': 0, 'ex': ''})
    for x in findings:
        c = by_code[x['code']]
        c['level'] = x['level']
        c['n'] += 1
        if not c['ex']: c['ex'] = x['msg'][:100]
    code_desc = {k: v['name'] for k, v in rules['um_validation'].items()}
    code_desc.update({c['id']: c['desc'] for c in gds.get('checks', [])})
    for code, v in sorted(by_code.items()):
        md.append(f"| {code} | {v['level']} | {v['n']} | {code_desc.get(code, '')} — {v['ex']} |")
    md.append('')
    md.append('## 2. Take-off 分支点建议（前 30 组）\n')
    md.append('| 楼栋 | 楼层 | 系统 | 介质 | 尺寸 | 压力 | 条数 | 流量合计 | 单位 |')
    md.append('|---|---|---|---|---|---|---:|---:|---|')
    for k, v in list(sorted(takeoff.items(), key=lambda x: -x[1]['count']))[:30]:
        md.append('| ' + ' | '.join(str(x) for x in k) + f" | {v['count']} | {round(v['flow_sum'], 3)} | {v['unit']} |")
    md.append('')
    md.append('## 3. BOM 对照汇总\n')
    md.append('| 系统 | 条数 |')
    md.append('|---|---:|')
    for k, v in sys_cnt.most_common(): md.append(f'| {k} | {v} |')
    md.append(f"\n阀盘 {len(panel_set)} 个，加热控制箱 {len(box_set)} 个，Take-off 分支点 {len(takeoff)} 组。")
    md.append('')
    if gds_by_gas:
        md.append('## 4. GDS 气体侦测器勾兑摘要（D01~D08）\n')
        md.append(f'- 命中气体 **{len(gds_by_gas)} 种**；布点基准：BSGS/GC/VDB/VMB/Scrubber/Tool Gas Box 排风点 + 环境点 + 房间 O2')
        md.append('- 报警口径：半导体常见黄灯 1/2 TLV、红灯 1 TLV；GB/T 50493-2019 可燃 ≤25%/50%LEL、有毒 ≤100%/200%OEL、O2 19.5%/23.5%VOL')
        md.append('- 联动链：红灯 → 声光/PA 广播 → G/C 或 VMB Stick 遮断 + 事故排风启动 + 回授 SCADA；O2 仅警示不遮断；DI/DO 预留 20%')
        md.append('')
    md.append('> 详细清单见同目录 `validation_findings.csv` / `takeoff_suggestions.csv` / `bom_summary.csv` / `gds_summary.csv`。')
    md.append('> 接口匹配、安全间距、材质兼容、现场标高、路径系数与等级库具体规格仍由工程师与厂商等级库校核。')
    md_path = os.path.join(out_dir, 'validation_report.md')
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md) + '\n')

    return {'rows': len(rows), 'findings': dict(lv), 'takeoff': len(takeoff),
            'gases': len(master), 'fmt': fmt, 'report': md_path}


def main():
    ap = argparse.ArgumentParser(description='EFDS Hook-up P&ID 前置校验与工程规则校核')
    ap.add_argument('um', help='UM 表路径（CSV / XLSX）')
    ap.add_argument('--out', help='报告输出目录，默认 tools/efds_hookup/reports')
    ap.add_argument('--vendor', default='auto', choices=['auto', 'standard', 'zhuhai_70k', 'smic_vmb'])
    a = ap.parse_args()
    res = run(a.um, a.out, a.vendor)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
