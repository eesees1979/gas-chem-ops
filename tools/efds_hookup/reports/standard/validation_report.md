# EFDS Hook-up P&ID 前置校验报告

- 输入文件：`um_template.csv`
- 解析格式：`csv`；需求条数：**12**
- 气体主表：仓库 5 份 JSON 合并 **101 种**
- 校验发现：ERROR 0 / WARN 7 / INFO 12

## 1. 校验发现（按规则码）

| 规则码 | 级别 | 条数 | 说明 |
|---|---:|---:|---|
| D01 | INFO | 1 | 按 101 种气体全集输出侦测原理（氧电池/EC/纸带/NDIR/FTIR/催化燃烧/PID）与布点建议，惰性气体以 O2 缺氧保护替代直接探测 — GDS 勾兑：命中 5 种气体，按 101 种气体全集输出侦测原理与布点建议 |
| D06 | INFO | 1 | 响应时间与容量预留：侦测报警 ≤1 分钟（反应+采样）；SCADA 状态变更 <2 秒；DI/DO 点数预留主工程 20% 供二次配扩充 — GDS I/O 预留：DI/DO 预留主工程 20% 供二次配侦测器扩充；报警 ≤1 分钟，SCADA 显示 <2 秒 |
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

## 4. GDS 气体侦测器勾兑摘要（D01~D08）

- 命中气体 **5 种**；布点基准：BSGS/GC/VDB/VMB/Scrubber/Tool Gas Box 排风点 + 环境点 + 房间 O2
- 报警口径：半导体常见黄灯 1/2 TLV、红灯 1 TLV；GB/T 50493-2019 可燃 ≤25%/50%LEL、有毒 ≤100%/200%OEL、O2 19.5%/23.5%VOL
- 联动链：红灯 → 声光/PA 广播 → G/C 或 VMB Stick 遮断 + 事故排风启动 + 回授 SCADA；O2 仅警示不遮断；DI/DO 预留 20%

> 详细清单见同目录 `validation_findings.csv` / `takeoff_suggestions.csv` / `bom_summary.csv` / `gds_summary.csv`。
> 接口匹配、安全间距、材质兼容、现场标高、路径系数与等级库具体规格仍由工程师与厂商等级库校核。
