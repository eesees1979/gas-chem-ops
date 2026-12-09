# GasChemOps — 厂务气体化学品系统运维专案

面向半导体厂务（fab utility）**气体化学品输送系统**的运维专案，覆盖特种气体（CF4、C4F8、C4F6、CHF3、CH2F2、CH3F、Ar、O2、H2）从气源柜、气源汇流排、阀箱（VMB）到工艺端的全链路运维管理。

## 项目定位

- 气体化学品管路系统的**巡检、保养、应急处置**知识库与工具集
- 特种气体**压力/流量参数**的结构化数据管理与校验
- DSP 酸液系统、磁悬浮泵等关联子系统的运维参考

## 目录结构

```text
gas-chem-ops/
├── docs/            # 运维文档（架构、巡检、应急、钢瓶转换、安全浓度计算、侦测器选型、换瓶尾气处理、LSC厂牌选型、GDS RFP要点、PCM低压供应单元）
├── data/            # 气体物性参数（gases.json、cylinders.json、gas_safety.json）
│   ├── tailgas_treatment_matrix.json # 50种气体换瓶尾气处理(吸附为主)矩阵
│   ├── lsc_selection_matrix.json   # LSC厂牌选型矩阵（五区/105机台对照）
│   ├── gds_rfp_detector_concerns.json # 某厂GDS RFP气体侦测器关注事项
│   ├── pcm_supply_mode_matrix.json # PCM低压供应模式（TPC/MIC两案）矩阵
│   └── templates/   # 安全计算表 + 钢瓶标准气体体积转换表.xlsx
└── tools/           # 运维小工具（参数校验、钢瓶转换、安全浓度、尾气处理/LSC选型/GDS RFP要点/PCM供应单元生成）
```

## 快速开始

1. 查阅 `docs/` 下的系统架构与巡检手册
2. 用 `tools/pressure_check.py` 校验现场采集的压力读数是否在基准区间
3. 用 `tools/cylinder_converter.py` 将钢瓶充装量换算为标准气体体积（Nm³），覆盖 50 种常用气体；配套 Excel 模板 `data/templates/钢瓶标准气体体积转换表.xlsx`（总表 + 快速计算器 + 说明）
4. 用 `tools/gas_safety.py` 做混合气体可燃性判定与爆炸极限计算（含 UEL 混合变化），详见 `docs/gas-safety.md`
   - `python tools/gas_safety.py selftest` 可用标准附录 B.1/B.2 实例自检
   - 气体库 `data/gas_safety.json` 含 62 可燃 + 14 惰性 + 4 氧化性，另有 Excel 原模板归档在 `data/templates/`
5. 气柜/VMB泄漏侦测选型：查阅 `docs/gas-leak-detector-selection.md`，按气体特性、厂商公开型号与FTIR边界配置（50种气体适用性矩阵、汉威/COSMOS/霍尼型号比较、FTIR评估）。矩阵表新增「报警设定」列（毒性气体按接触限值三级设点 0.5×/1×/2×、可燃按%LEL、惰性按缺氧）；28种毒性气体逐气接触限值、STEL/IDLH参照、探测器可达性及四项口径裁定见第 5.1 节。配套结构化矩阵与生成脚本存于本地专案目录。
6. 气柜换瓶尾气处理：查阅 `docs/gas-cabinet-tailgas-treatment.md`，以干式吸附为主、按吸附适用性 A/B/C/N 分级（A 吸附为主 / B 需条件 / C 专家评估 / N 无需处理）；C 类（PFC、自燃氢化物、强氧化、可燃烃氢等）逐气给出专家模式替代工艺评估；结构化矩阵见 `data/tailgas_treatment_matrix.json`，可用 `python tools/build_tailgas_treatment.py` 重新生成
   - 设计要点：遇水分解物禁湿洗、自燃气与强氧化禁活性炭、SiH4-NF3 及酸碱不相容须分路、双床串联+穿透监测
7. LSC（Local Scrubber）厂牌选型：查阅 `docs/lsc-brand-selection-matrix.md`，基于某厂《LSC selection rule.ppt》经验——按厂牌/机型给出 CVD/PVD、DIFF、IMP、ETCH、EPI/MOCVD 五区选型矩阵，含合格判据（<1×STEL / <1/10 LEL / FM4910 / NTCC）、四种处理工艺、105 条机台-厂牌对照、与 50 气体尾气 A/B/C/N 分级交叉对应及 3 个 Cost-down 案例；厂牌代码已核实为康肯 KT、臺禹 IPI、CS Clean、CSK、DAS、Edwards、ECOSYS CDO。结构化矩阵见 `data/lsc_selection_matrix.json`，可用 `python tools/build_lsc_selection.py` 重新生成
8. 某厂 GDS RFP 重点与侦测器关注事项：查阅 `docs/gds-rfp-detector-key-concerns.md`，该 RFP 中 **GDS=Gas Distribution System（气体供应系统）**，侦测器属 GMS/GIS（多为 others scope）；提炼 8 大系统项、10 条侦测相关条目（易燃柜 Dual-IR/UVIR、自燃气体 FM-3260 光学火焰侦测、FTIR GD 配气接口（CDA 60 组、GN2 40 组）、双层管 PT→GIS、LSC 压力/色变报警）、8 类关注事项及 6 项须澄清的空白（无报警设定值/无厂牌型号/无布点图/无校正周期）。结构化数据见 `data/gds_rfp_detector_concerns.json`，可用 `python tools/build_gds_rfp_concerns.py` 重新生成；侦测器选型文档第 9 节已加实务补充
9. PCM 低压气体供应模式单元说明：查阅 `docs/pcm-low-pressure-supply-architecture.md`——RFP 中的 PCM（Pressure Control Module）用于低压气体供应，本单元将其架构单独列出：TPC 案（MFC + Buffer tube 微压差收集，GC→PCM→VMB，1 VMB→4 Chamber）与 MIC VFC 案（流量控制，出口 12±1 psig/70 slpm，1 套 VFC 取代 12 套 GC，磁感加热 90% 效率，双 PLC 冗余），含与既有 GC→VMB 直供系统的十维差异化对比、选型判据（日均换瓶≥3 支或尖峰>10 SLM 即应评估）与施工界面划分；结构化数据见 `data/pcm_supply_mode_matrix.json`，可用 `python tools/build_pcm_supply_doc.py` 重新生成
10. 数据维护：所有参数以现场 SOP 与供应商 MSDS 为准

## 免责说明

本项目中的参数为参考值，实际运行以现场 SOP、安全规章及供应商技术资料为准。
