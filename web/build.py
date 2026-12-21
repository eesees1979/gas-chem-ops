# -*- coding: utf-8 -*-
"""从 data/cylinders.json 生成单文件网页版钢瓶转换表（index.html）。

数据更新方法：修改 ../data/cylinders.json 后重跑本脚本，网页与 Excel/命令行工具即保持同源。
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(BASE, "..", "data", "cylinders.json"))
OUT = os.path.join(BASE, "index.html")

with open(SRC, encoding="utf-8") as f:
    src = json.load(f)

gases = []
for i, g in enumerate(src["gases"], 1):
    m = float(g["molar_mass"])
    perkg = 22.414 / m
    if g["type"] == "compressed":
        total = float(g["cyl_l"]) * float(g["fill_bar"]) / 1.01325
    else:
        total = float(g["fill_kg"]) * perkg
    gases.append({
        "i": i,
        "name": g["name"],
        "formula": g["formula"],
        "type": "压缩" if g["type"] == "compressed" else "液化",
        "typeKey": g["type"],
        "mass": m,
        "cylL": g["cyl_l"],
        "fillBar": g.get("fill_bar"),
        "fillKg": g.get("fill_kg"),
        "total": total,
        "perkg": perkg,
        "note": g.get("note", ""),
    })

data_js = json.dumps(gases, ensure_ascii=False, separators=(",", ":"))

HTML = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>钢瓶标准气体体积转换表 · 气体监控</title>
<style>
:root{
  --primary:#006699; --primary-dark:#004d73; --primary-light:#e8f3fa;
  --bg:#f4f7fa; --card:#ffffff; --text:#1f2937; --muted:#6b7280;
  --line:#e5e7eb; --compressed:#e8f4fb; --liquefied:#fff4e5;
  --warn:#b45309; --ok:#047857;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
  font-size:14px;line-height:1.6;-webkit-font-smoothing:antialiased}
header{background:linear-gradient(135deg,#006699 0%,#004d73 100%);color:#fff;padding:26px 20px 22px}
header .inner{max-width:1180px;margin:0 auto}
h1{margin:0;font-size:24px;font-weight:650;letter-spacing:.5px}
.subtitle{margin-top:6px;opacity:.88;font-size:13px}
.badge{display:inline-block;margin-top:12px;padding:3px 10px;border:1px solid rgba(255,255,255,.45);
  border-radius:99px;font-size:12px;opacity:.92}
nav{background:var(--card);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:5}
nav .inner{max-width:1180px;margin:0 auto;display:flex;gap:4px;padding:0 20px;overflow-x:auto}
nav button{border:0;background:none;padding:14px 18px;font-size:14px;color:var(--muted);
  cursor:pointer;white-space:nowrap;border-bottom:3px solid transparent;font-family:inherit}
nav button:hover{color:var(--primary)}
nav button.active{color:var(--primary);border-bottom-color:var(--primary);font-weight:600}
main{max-width:1180px;margin:22px auto;padding:0 20px 40px}
section{display:none}
section.active{display:block}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;
  box-shadow:0 1px 3px rgba(0,0,0,.04);padding:18px;margin-bottom:18px}
.toolbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:14px}
input,select{font-family:inherit;font-size:14px;padding:9px 11px;border:1px solid #d1d5db;
  border-radius:8px;background:#fff;color:var(--text);outline:none}
input:focus,select:focus{border-color:var(--primary);box-shadow:0 0 0 3px rgba(0,102,153,.12)}
#search{flex:1;min-width:220px}
.count{margin-left:auto;color:var(--muted);font-size:13px}
.table-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:10px}
table{width:100%;border-collapse:collapse;min-width:960px;font-size:13px}
thead th{position:sticky;top:0;background:var(--primary-light);color:var(--primary-dark);
  font-weight:600;text-align:right;padding:11px 10px;white-space:nowrap;cursor:pointer;user-select:none;
  border-bottom:2px solid #c9e2f1}
thead th:first-child,thead th:nth-child(2),thead th:nth-child(3),thead th:nth-child(4){text-align:left}
thead th:hover{background:#d9ecf7}
thead th .arrow{opacity:.45;font-size:11px;margin-left:3px}
tbody td{padding:9px 10px;text-align:right;border-bottom:1px solid #f0f2f5;white-space:nowrap}
tbody td:first-child,tbody td:nth-child(2),tbody td:nth-child(3),tbody td:nth-child(4){text-align:left}
tbody tr{cursor:pointer}
tbody tr:hover{background:#f6fbff}
tbody tr:last-child td{border-bottom:0}
.tag{display:inline-block;padding:2px 8px;border-radius:99px;font-size:12px;font-weight:500}
.tag.c{background:var(--compressed);color:#0b5d84}
.tag.l{background:var(--liquefied);color:var(--warn)}
.num{font-variant-numeric:tabular-nums}
.strong{font-weight:600;color:var(--primary-dark)}
.note-cell{color:var(--muted);font-size:12px;max-width:190px;overflow:hidden;text-overflow:ellipsis}
.empty{padding:40px;text-align:center;color:var(--muted)}
.calc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.field{margin-bottom:16px}
.field label{display:block;font-size:13px;color:var(--muted);margin-bottom:6px}
.field select,.field input{width:100%}
.metrics{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin:4px 0 18px}
.metric{background:#f8fafc;border:1px solid var(--line);border-radius:10px;padding:12px}
.metric .k{font-size:12px;color:var(--muted)}
.metric .v{font-size:19px;font-weight:650;color:var(--primary-dark);font-variant-numeric:tabular-nums}
.metric .u{font-size:12px;color:var(--muted);margin-left:3px}
.io-row{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.io-row span{color:var(--muted);font-size:18px}
.result{background:linear-gradient(135deg,#e8f3fa,#f4f9fc);border:1px solid #c9e2f1;
  border-radius:10px;padding:16px;text-align:center;margin-top:8px}
.result .big{font-size:22px;font-weight:700;color:var(--primary-dark);font-variant-numeric:tabular-nums}
.result .small{font-size:12px;color:var(--muted);margin-top:6px}
.formula{font-size:12px;color:var(--muted);background:#f8fafc;border-radius:8px;
  padding:10px 12px;margin-top:12px;word-break:break-all}
.tip{border-left:3px solid var(--primary);background:#f8fafc;padding:10px 12px;
  border-radius:0 8px 8px 0;font-size:13px;color:#374151;margin-top:12px}
h2{font-size:17px;margin:0 0 14px;color:var(--primary-dark)}
h3{font-size:15px;margin:20px 0 8px;color:var(--primary-dark)}
.notes{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px}
.notes p{margin:6px 0;color:#374151}
.notes code{background:#f3f4f6;padding:2px 5px;border-radius:4px;font-size:12px}
table.mini{min-width:0;font-size:13px}
table.mini td,table.mini th{text-align:left;padding:7px 8px}
footer{text-align:center;color:var(--muted);font-size:12px;padding:0 20px 30px}
@media(max-width:640px){
  header{padding:20px 16px}
  h1{font-size:20px}
  main{padding:0 12px 30px}
  .card{padding:14px}
  nav .inner{padding:0 12px}
  .count{margin-left:0;width:100%}
}
</style>
</head>
<body>
<header><div class="inner">
  <h1>钢瓶标准气体体积转换表</h1>
  <div class="subtitle">50 种常用气体 · 高压压缩 / 液化 · 标准状态 0 °C、1.01325 bar</div>
  <div class="badge">数据来源：gas-chem-ops / data / cylinders.json · 更新 2026-12-08</div>
</div></header>
<nav><div class="inner">
  <button class="active" data-tab="table">转换总表</button>
  <button data-tab="calc">快速计算器</button>
  <button data-tab="notes">换算说明</button>
</div></nav>
<main>
  <section id="table" class="active">
    <div class="card">
      <div class="toolbar">
        <input id="search" type="search" placeholder="搜索气体名称或分子式，例如：氢气 / CF4 / SiH4">
        <select id="typeFilter">
          <option value="all">全部类型</option>
          <option value="compressed">压缩气体</option>
          <option value="liquefied">液化气体</option>
        </select>
        <span class="count" id="count"></span>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr>
            <th data-key="i">序号<span class="arrow">↕</span></th>
            <th data-key="name">气体名称<span class="arrow">↕</span></th>
            <th data-key="formula">分子式<span class="arrow">↕</span></th>
            <th data-key="type">类型<span class="arrow">↕</span></th>
            <th data-key="mass">摩尔质量 g/mol<span class="arrow">↕</span></th>
            <th data-key="cylL">钢瓶容积 L<span class="arrow">↕</span></th>
            <th data-key="fill">充压 / 充装量<span class="arrow">↕</span></th>
            <th data-key="total">整瓶 Nm³<span class="arrow">↕</span></th>
            <th data-key="perkg">每公斤 Nm³<span class="arrow">↕</span></th>
            <th>备注</th>
          </tr></thead>
          <tbody id="tbody"></tbody>
        </table>
      </div>
      <div class="tip">点击任意一行可跳转到快速计算器并自动选中该气体。表头可点击排序。</div>
    </div>
  </section>

  <section id="calc">
    <div class="calc-grid">
      <div class="card">
        <h2>选择气体</h2>
        <div class="field">
          <label for="gasSelect">气体（名称 / 分子式）</label>
          <select id="gasSelect"></select>
        </div>
        <div class="metrics">
          <div class="metric"><div class="k">类型</div><div class="v" id="mType">—</div></div>
          <div class="metric"><div class="k">摩尔质量</div><div class="v" id="mMass">—<span class="u">g/mol</span></div></div>
          <div class="metric"><div class="k">整瓶标准体积</div><div class="v" id="mTotal">—<span class="u">Nm³</span></div></div>
          <div class="metric"><div class="k">每公斤标准体积</div><div class="v" id="mPerkg">—<span class="u">Nm³/kg</span></div></div>
        </div>
        <div class="tip" id="gasNote"></div>
      </div>
      <div class="card">
        <h2>双向换算</h2>
        <div class="io-row">
          <input id="kgInput" type="number" min="0" step="0.1" placeholder="输入质量">
          <span>kg</span>
        </div>
        <div class="io-row">
          <input id="nmInput" type="number" min="0" step="0.1" placeholder="输入标准体积">
          <span>Nm³</span>
        </div>
        <div class="result">
          <div class="big" id="resultText">—</div>
          <div class="small" id="bottleText"></div>
        </div>
        <div class="formula" id="formulaText"></div>
      </div>
    </div>
  </section>

  <section id="notes">
    <div class="notes">
      <div class="card">
        <h2>换算原理</h2>
        <h3>标准状态</h3>
        <p>0 °C、1.01325 bar，每摩尔理想气体体积 <code>22.414 L</code>。Nm³ 即该状态下的气体体积。</p>
        <h3>压缩气体</h3>
        <p><code>Nm³ = 钢瓶容积(L) × 充压(bar) ÷ 1.01325</code><br>理想气体近似，按常规 40 L / 150 bar 瓶估算。</p>
        <h3>液化气体</h3>
        <p><code>Nm³ = 充装量(kg) × 22.414 ÷ 摩尔质量(g/mol)</code><br>按液相充装质量换算。</p>
        <h3>每公斤体积</h3>
        <p><code>Nm³/kg = 22.414 ÷ 摩尔质量(g/mol)</code>，用于任意质量换算。</p>
      </div>
      <div class="card">
        <h2>使用与约定</h2>
        <h3>表格颜色</h3>
        <p><span class="tag c">压缩</span> 高压气瓶，按容积与充压估算；<span class="tag l">液化</span> 液化充装，按质量估算。</p>
        <h3>特种瓶注意</h3>
        <p>SiH₄ 充压仅 50 bar、WF₆ 30 bar（常温为固体，按升华气估算）；液氯为 500 kg 大瓶；乙炔为溶解于丙酮的多孔填料瓶；多种氯硅烷常温为液体。</p>
        <h3>数据来源与免责</h3>
        <p>数据来自 <code>gas-chem-ops/data/cylinders.json</code>，与 Excel 模板及命令行工具同源。充装量、钢瓶容积为典型参考值，<strong>实际以钢瓶铭牌、供应商规格与现场 SOP 为准</strong>。本工具仅供工程估算，不作为计量结算依据。</p>
      </div>
    </div>
  </section>
</main>
<footer>gas-chem-ops · 气体监控体系 · 单文件离线网页，可直接保存或打印</footer>

<script>
const GASES = __DATA__;
let sortKey = 'i', sortAsc = true;

const $ = id => document.getElementById(id);
const fmt = (v, d) => Number(v).toLocaleString('zh-CN', {minimumFractionDigits:d, maximumFractionDigits:d});
const fillText = g => g.fillBar != null ? g.fillBar + ' bar' : g.fillKg + ' kg';

function renderTable(){
  const q = $('search').value.trim().toLowerCase();
  const t = $('typeFilter').value;
  let rows = GASES.filter(g => (t === 'all' || g.typeKey === t) &&
    (!q || g.name.toLowerCase().includes(q) || g.formula.toLowerCase().includes(q)));
  rows.sort((a,b) => {
    let x = a[sortKey], y = b[sortKey];
    if (sortKey === 'fill'){ x = a.fillBar != null ? a.fillBar : a.fillKg; y = b.fillBar != null ? b.fillBar : b.fillKg; }
    if (typeof x === 'string') return sortAsc ? x.localeCompare(y,'zh') : y.localeCompare(x,'zh');
    return sortAsc ? x - y : y - x;
  });
  $('count').textContent = '共 ' + rows.length + ' 种气体';
  if (!rows.length){ $('tbody').innerHTML = '<tr><td colspan="10" class="empty">没有匹配的气体</td></tr>'; return; }
  $('tbody').innerHTML = rows.map(g => '<tr data-i="' + g.i + '">' +
    '<td>' + g.i + '</td>' +
    '<td class="strong">' + g.name + '</td>' +
    '<td>' + g.formula + '</td>' +
    '<td><span class="tag ' + (g.typeKey === 'compressed' ? 'c' : 'l') + '">' + g.type + '</span></td>' +
    '<td class="num">' + g.mass + '</td>' +
    '<td class="num">' + g.cylL + '</td>' +
    '<td class="num">' + fillText(g) + '</td>' +
    '<td class="num strong">' + fmt(g.total,1) + '</td>' +
    '<td class="num">' + fmt(g.perkg,3) + '</td>' +
    '<td class="note-cell">' + (g.note || '') + '</td></tr>').join('');
}

document.querySelectorAll('thead th[data-key]').forEach(th => {
  th.addEventListener('click', () => {
    const k = th.dataset.key;
    if (sortKey === k) sortAsc = !sortAsc;
    else { sortKey = k; sortAsc = true; }
    document.querySelectorAll('thead th .arrow').forEach(a => a.textContent = '↕');
    th.querySelector('.arrow').textContent = sortAsc ? '↑' : '↓';
    renderTable();
  });
});

$('search').addEventListener('input', renderTable);
$('typeFilter').addEventListener('change', renderTable);

function switchTab(name){
  document.querySelectorAll('nav button').forEach(b => b.classList.toggle('active', b.dataset.tab === name));
  document.querySelectorAll('main section').forEach(s => s.classList.toggle('active', s.id === name));
  window.scrollTo({top:0, behavior:'smooth'});
}
document.querySelectorAll('nav button').forEach(b => b.addEventListener('click', () => switchTab(b.dataset.tab)));

function selectGas(i){
  const g = GASES.find(x => x.i === Number(i));
  if (!g) return;
  $('gasSelect').value = String(g.i);
  $('mType').innerHTML = '<span class="tag ' + (g.typeKey === 'compressed' ? 'c' : 'l') + '">' + g.type + '</span>';
  $('mMass').innerHTML = g.mass + '<span class="u">g/mol</span>';
  $('mTotal').innerHTML = fmt(g.total,1) + '<span class="u">Nm³</span>';
  $('mPerkg').innerHTML = fmt(g.perkg,3) + '<span class="u">Nm³/kg</span>';
  $('gasNote').textContent = g.note ? '注意：' + g.note + '。充装参数为典型参考值，实际以钢瓶铭牌为准。'
    : '充装参数为典型参考值，实际以钢瓶铭牌与供应商规格为准。';
  $('formulaText').textContent = g.typeKey === 'compressed'
    ? '整瓶：' + g.cylL + ' L × ' + g.fillBar + ' bar ÷ 1.01325 = ' + fmt(g.total,1) + ' Nm³；每公斤：22.414 ÷ ' + g.mass + ' = ' + fmt(g.perkg,3) + ' Nm³/kg'
    : '整瓶：' + g.fillKg + ' kg × 22.414 ÷ ' + g.mass + ' = ' + fmt(g.total,1) + ' Nm³；每公斤：22.414 ÷ ' + g.mass + ' = ' + fmt(g.perkg,3) + ' Nm³/kg';
  $('kgInput').value = '';
  $('nmInput').value = '';
  $('resultText').textContent = '—';
  $('bottleText').textContent = '';
}

$('tbody').addEventListener('click', e => {
  const tr = e.target.closest('tr[data-i]');
  if (tr){ selectGas(tr.dataset.i); switchTab('calc'); }
});

const groups = {compressed:[], liquefied:[]};
GASES.forEach(g => groups[g.typeKey].push(g));
$('gasSelect').innerHTML =
  '<optgroup label="压缩气体">' + groups.compressed.map(g => '<option value="' + g.i + '">' + g.name + '（' + g.formula + '）</option>').join('') + '</optgroup>' +
  '<optgroup label="液化气体">' + groups.liquefied.map(g => '<option value="' + g.i + '">' + g.name + '（' + g.formula + '）</option>').join('') + '</optgroup>';

$('gasSelect').addEventListener('change', e => selectGas(e.target.value));

function currentGas(){ return GASES.find(g => g.i === Number($('gasSelect').value)); }

$('kgInput').addEventListener('input', e => {
  const g = currentGas(), v = parseFloat(e.target.value);
  if (!g || isNaN(v) || v < 0){ $('nmInput').value = ''; $('resultText').textContent = '—'; return; }
  const nm = v * g.perkg;
  $('nmInput').value = nm.toFixed(3);
  $('resultText').textContent = fmt(v,3) + ' kg = ' + fmt(nm,2) + ' Nm³';
  $('bottleText').textContent = '相当于 ' + fmt(nm / g.total,2) + ' 瓶（整瓶 ' + fmt(g.total,1) + ' Nm³）';
});

$('nmInput').addEventListener('input', e => {
  const g = currentGas(), v = parseFloat(e.target.value);
  if (!g || isNaN(v) || v < 0){ $('kgInput').value = ''; $('resultText').textContent = '—'; return; }
  const kg = v / g.perkg;
  $('kgInput').value = kg.toFixed(3);
  $('resultText').textContent = fmt(v,2) + ' Nm³ = ' + fmt(kg,3) + ' kg';
  $('bottleText').textContent = '相当于 ' + fmt(v / g.total,2) + ' 瓶（整瓶 ' + fmt(g.total,1) + ' Nm³）';
});

renderTable();
selectGas(4);
</script>
</body>
</html>
'''

with open(OUT, "w", encoding="utf-8") as f:
    f.write(HTML.replace("__DATA__", data_js))

print("generated:", OUT)
print("gases:", len(gases))
