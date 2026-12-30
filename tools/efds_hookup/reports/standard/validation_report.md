# EFDS Hook-up P&ID 前置校验报告

- 输入文件：`um_template.csv`
- 解析格式：`csv`；需求条数：**12**
- 气体主表：仓库 5 份 JSON 合并 **101 种**
- 校验发现：ERROR 0 / WARN 7 / INFO 10

## 1. 校验发现（按规则码）

| 规则码 | 级别 | 条数 | 说明 |
|---|---:|---:|---|
| G01 | INFO | 5 |  — 气体命中：三氟化氮 (TGO=B, 危害=强温室/稳定性含氟, 侦测=热裂解→HF电化学；PAS/NDIR/FTIR, 尾气组=稳定含氟温室) |
| G02 | WARN | 5 |  — TGO B 级气体：须双层包容/独立排风/禁与不相容气体共管 |
| G03 | WARN | 2 |  — 可燃气体 LEL=0.014：须可燃侦测与防火间距 |
| G05 | INFO | 5 |  — 尖峰流量 120.0 slpm > 10 SLM：可评估 PCM/VFC 供应模式 |

## 2. Take-off 分支点建议（前 30 组）

| 楼栋 | 楼层 | 系统 | 介质 | 尺寸 | 压力 | 条数 | 流量合计 | 单位 |
|---|---|---|---|---|---|---:|---:|---|
| FAB3 | 2F | PCW | PCW | DN25 | 3.0 | 2 | 75.0 | L/min |
| FAB3 | 2F | Specialty Gas | NF3 | 1/2" | 3.5 | 1 | 120.0 | slpm |
| FAB3 | 2F | Specialty Gas | SiH4 | 1/4" | 2.0 | 1 | 50.0 | slpm |
| FAB3 | 2F | UPW | UPW | 1/2" | 2.5 | 1 | 20.0 | L/min |
| FAB3 | 2F | Exhaust | SEX | DN100 |  | 1 | 0.0 |  |
| FAB3 | 2F | Power | Power |  | 220V | 1 | 12.0 | A |
| FAB3 | 2F | Specialty Gas | WF6 | 1/4" | 1.5 | 1 | 30.0 | slpm |
| FAB3 | 2F | Specialty Gas | 氨气 | 1/2" | 4.0 | 1 | 200.0 | slpm |
| FAB3 | 3F | Exhaust | 酸排 | DN150 |  | 1 | 0.0 |  |
| FAB3 | 3F | UPW | UPW | DN25 | 3.0 | 1 | 60.0 | L/min |
| FAB3 | 3F | Specialty Gas | 氮气 | 1/2" | 5.0 | 1 | 100.0 | slpm |

## 3. BOM 对照汇总

| 系统 | 条数 |
|---|---:|
| Specialty Gas | 5 |
| PCW | 2 |
| UPW | 2 |
| Exhaust | 2 |
| Power | 1 |

阀盘 4 个，加热控制箱 1 个，Take-off 分支点 11 组。

> 详细清单见同目录 `validation_findings.csv` / `takeoff_suggestions.csv` / `bom_summary.csv`。
> 接口匹配、安全间距、材质兼容、现场标高、路径系数与等级库具体规格仍由工程师与厂商等级库校核。
