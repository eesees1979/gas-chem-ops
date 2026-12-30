# EFDS Hook-up P&ID 前置校验与工程规则校核工具

> 定位：**EFDS 的配套工具，不替代 EFDS 自动生成 P&ID / 配电箱图 / BOM**。
> 做 EFDS 导入前的数据体检、Take-off 分支点建议、伴热/材质/安全风险校核、BOM 对照汇总。

## 快速开始

```bash
cd E:\智能体\gas-ops\gas-chem-ops\tools\efds_hookup

# 标准 UM 表模板（CSV，UTF-8 BOM，Excel 可直接打开）
python efds_check.py um_template.csv --out reports/standard

# 真实珠海 70K 多 Sheet UM 表（自动识别 19 sheet 结构，合并单元格向下填充）
python efds_check.py "D:\ericwang\01_项目\99_项目汇报资料\横琴方瑞\横琴方瑞基础材料清单\UM表20220530\CMP\2021mmdd_ Tool UM Table -Zhouhai 70K_TF CMP 14台_AMAT LKP.xlsx" --out reports/zhuhai70k

# 真实 SMIC VMB Take-off 分配表（自动识别 VMB No. / Chemical type / Turn on 表头）
python efds_check.py "D:\ericwang\OneDrive\0. 杭州H專案\12. SMIC参考资料\06 Public\028 Sharing\FAB HOOK UP daily-10-2014\副本VMB take off point dispense plan (3)-Chemical.xlsx" --out reports/vmb_dispense
```

### 回归验证（2026-12-30，`auto` 模式全通过）

| 样本 | 行数 | INFO | WARN | ERROR | Take-off 组 | 识别格式 |
|---|---:|---:|---:|---:|---:|---|
| `um_template.csv` | 12 | 12 | 7 | 0 | 11 | `csv` |
| 珠海 70K CMP 14 台 AMAT LKP | 1076 | 140 | 329 | 90 | 41 | `xlsx_zhuhai_multisheet` |
| SMIC VMB Dispense Form | 276 | 3 | 1 | 20 | 25 | `xlsx_flat` |

三份样本均加载仓库 101 种气体全集，标准模板与 SMIC VMB 各增 D01/D06 两条 GDS 勾兑 INFO；珠海 70K `4.2Detector` sheet 为 14 行 `NA` 占位，说明该厂 GDS 独立发包、UM 表不载侦测明细，工具如实不虚报。真实表 ERROR 主要来自源表本身的空列/重复/口径不齐，属预期体检输出。

## 输入格式

| `--vendor` | 适用 | 识别方式 |
|---|---|---|
| `auto`（默认） | 标准 CSV / 一般扁平 XLSX / 珠海 70K 多 Sheet UM / SMIC VMB Dispense | 按 sheet 名与专用表头签名自动判定 |
| `standard` | 标准扁平 UM 表 | 列名按 `column_map.json` 映射 |
| `zhuhai_70k` | 珠海 70K Tool UM Table（115 份） | 第 6/7 行双表头 + 19 sheet 系统映射 |
| `smic_vmb` | VMB Dispense Form | Chemical type / VMB No. / Stick / Tool ID / EQ Area |

新厂商模板到位：在 `column_map.json` 的 `vendor_aliases` 下加列名映射即可，主脚本不改。

## 输出文件

| 文件 | 内容 |
|---|---|
| `validation_report.md` | 校验总览（按规则码统计 + Take-off 前 30 组 + BOM 汇总 + GDS 勾兑摘要） |
| `validation_findings.csv` | 逐条发现（V01~V09 / H01~H04 / G01~G06 / D01~D06） |
| `takeoff_suggestions.csv` | Take-off 分支点建议（按楼栋/楼层/系统/介质/尺寸/压力分组，流量求和） |
| `bom_summary.csv` | 按系统/材质/接口形式/阀盘/加热控制箱汇总，供 EFDS BOM 对照 |
| `gds_summary.csv` | 气体泄漏侦测器勾兑表（气体/TGO/危害/侦测原理/VMB 布点基准/报警口径/表内侦测形式） |

## 规则体系

- **V01~V09**：必填空值、重复、系统名归一、尺寸口径、单位成对、设备分组一致性、伴热保温与加热控制箱、气体库命中、预留阀
- **H01~H04**：伴热判据（仓库 `toxic_gas_classification.json` heat_trace_rule：常压沸点 ≥+10℃ 需伴热、0~+10℃ 边缘、<0℃ 不需）
- **G01~G06**：仓库 **101 种气体全集**（合并 5 份 JSON）+ TGO 分级 / 安全浓度 / 侦测原理 / 尾气收集组 / PCM-VFC 判据
- **D01~D08**：GDS/GMS 气体侦测器勾兑（101 气体侦测原理与布点、原理禁配、报警分级、联动链、DI/DO 20% 预留、安装高度四档、BOM/TCO 基准；实证见 `rules.json :: gas_detection_rules` 与 `local_data_sources.gas_detection_gds`）

## 数据边界

- 幂等只读：不修改任何输入 UM 表或本机原始资料
- 接口匹配、安全间距、材质兼容、现场标高、路径系数、等级库具体规格仍由工程师与厂商等级库校核
- 本机 Micron Confidential / 用户项目原档（含 `94_TUM` 的 VMB 等级库与分配算法、17 条 UM↔Layout 对账问答、GDS/GMS 发包规格书与点表 BOQ）仅在 `rules.json` 中登记路径索引，不复制、不外发
