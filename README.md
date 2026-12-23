# GasChemOps — 厂务气体化学品系统运维专案

面向半导体厂务（fab utility）**气体化学品输送系统**的运维专案，覆盖特种气体（CF4、C4F8、C4F6、CHF3、CH2F2、CH3F、Ar、O2、H2）从气源柜、气源汇流排、阀箱（VMB）到工艺端的全链路运维管理。

## 项目定位

- 气体化学品管路系统的**巡检、保养、应急处置**知识库与工具集
- 特种气体**压力/流量参数**的结构化数据管理与校验
- DSP 酸液系统、磁悬浮泵等关联子系统的运维参考

## 目录结构

```text
gas-chem-ops/
├── docs/            # 运维文档（架构、巡检、应急、钢瓶转换、安全浓度计算、侦测器选型、换瓶尾气处理、LSC厂牌选型、GDS RFP要点、PCM低压供应单元、毒化物质作业标准、特气TGO分级与双层包容、WET湿式清洗设备与尾气处理深度调查）
├── data/            # 气体物性参数（gases.json、cylinders.json、gas_safety.json）
│   ├── tailgas_treatment_matrix.json # 50种气体换瓶尾气处理(吸附为主)矩阵
│   ├── lsc_selection_matrix.json   # LSC厂牌选型矩阵（五区/105机台对照）
│   ├── gds_rfp_detector_concerns.json # 某厂GDS RFP气体侦测器关注事项
│   ├── pcm_supply_mode_matrix.json # PCM低压供应模式（TPC/MIC两案）矩阵
│   ├── ehs_tgm_dc_standard.json    # Global EHS 气体侦测与双层包容标准摘录（分类/报警/布点/包容）
│   ├── toxic_gas_classification.json # 50 种特气的 TGO 分级 + 腐蚀 + 伴热 + 双层判定结果
│   └── templates/   # 安全计算表 + 钢瓶标准气体体积转换表.xlsx
└── tools/           # 运维小工具（参数校验、钢瓶转换、安全浓度、尾气处理/LSC选型/GDS RFP要点/PCM供应单元/毒化物质作业标准/特气分级生成）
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
10. 毒化物质作业标准：查阅 `docs/toxic-chem-ops-standard.md`——摘录 Global EHS《Toxic Gas Monitoring and Double Containment Standard》（2W4373RQWREN-1568922467-11，Rev.5，2024-04-25）中与气体/液体化学品相关的条款：
   - **分类判据**：HPM（NFPA 704 任一项 3/4 级）、Class I 剧毒（LC50 ≤ 200 ppm）、Class II 毒性（200–3000 ppm，Micron 取保护性 3000）、可燃（≤13% 可燃或跨度 ≥12 个百分点）、可燃液体 Cat 1–4
   - **报警与联锁四级**：毒性 0.5×TLV 调查 / 1×TLV 撤离 / **min(5×TLV, 0.5×IDLH) 自动切断**（环境式侦测器 1×TLV 即切断）；可燃 25%/50% LEL；缺氧 <19.5%；探测能力 20% TLV-TWA 与 5% LEL（原文 §8.1.4 与 §8.1.10 对 LEL 给出 5%/10% 两值，属原文内部不一致，取严）
   - **布点**：排风管测点距箱体 ≥3D（理想 6–10D）、多支管汇合必须测支管而非总管、吹扫排放接点上游、每个 VMB 按「每种气体 1 点」，含 8 类工艺布点指引
   - **双层包容**：Class I 必做、Class II 仅腐蚀性才做；Appendix 1 决策流程逐节点转写；伴热单层例外三条（单卷 316L EP 预置伴热／焊点只在源-箱-端／吹扫钝化）；液体化学品三类材质分层（TMA/HCD/TiCl4 → SS+真空惰气；酸碱/TMAH → PFA+PVC 透明外层；腐蚀性溶剂 PK-HUZ/SST-A47 → PFA+SS304）
   - 含与本仓库既有资料的 7 项差异分析（缺第四级切断点、撤离点 2×TWA 与 1×TLV、ceiling/STEL 口径、5% vs 10% LEL、双层包容新内容等）与 31 项现场查核清单；结构化数据见 `data/ehs_tgm_dc_standard.json`，可用 `python tools/build_ehs_standard.py` 重新生成
11. 特气 TGO 分级与双层包容判定：查阅 `docs/toxic-gas-classification.md`——把仓库 50 种特气按 Appendix 1 流程图逐节点跑一遍，先分级（Class I / Class II / 非 TGO）、再判腐蚀、最后判伴热：
   - **阈值**：Class I 为 LC50 ≤ 200 ppm、Class II 为 200–3000 ppm、>3000 ppm 或本无 LC50 者归非 TGO；Class II 再分腐蚀 / 非腐蚀，只有腐蚀性才继续走双层判定
   - **结果**：Class I 11 种（NO、PH3、B2H6、AsH3、ClF、F2、WF6、TiCl4、SiH2Cl2、POCl3、PCl3）、Class II 腐蚀 6 种（BF3、Cl2、H2S、SO2、BCl3、SiHCl3）、Class II 非腐蚀 2 种（CO、GeH4）、非 TGO 25 种、分级待定 6 种；**TGO 双层名单 18 种，配管双层 21 种**
   - **两个维度**：`dc` 只答 TGO（毒性）维度，`dc_final` 才是配管结论。自燃性气体（SiH4、GeH4、B2H6、PH3、SiH2Cl2）另有 GB 50646-2020 §6.3.5「自燃性…宜采用双套管」与本项目 RFP §2.4.20 的双层要求，而 Global EHS Rev.5 全文无 pyrophoric 条款——**拿 TGO 表直接下料会把 SiH4、GeH4 做成单层**。SiH4、GeH4、HCl 三种即两列不一致项，出图一律用 `dc_final`
   - **简化判据**：流程图等价于「双层 = Class I ∪ (Class II ∩ 腐蚀)」；伴热支路只是给伴热管路留的例外通道（三条替代要求须同时满足 + MOC 批准），不申请例外时伴热与否不影响结论
   - **三个口径陷阱**：① LC50 时长不可混用（WF6 4h 80 ppm 为 Class I、1h 217 ppm 为 Class II）；② 无 LC50≠低毒（硅烷 9600、NF3 6700、氨 4230、HCl 3124 皆判非 TGO，但自燃/腐蚀/刺激另管）；③ 腐蚀性须单独判，不能由毒性推导
   - **三处待裁决 + 一处已裁决**：锗烷已裁决为双层（自燃维度，见 §5.1）；SiH4 同理但属非 TGO；HCl 仅超阈 4% 建议直接按双层；BF3 两套文献差 10 倍；库内 ClF 实为 ClF3 待核
   - 结构化数据见 `data/toxic_gas_classification.json`，可用 `python tools/build_toxic_classification.py` 重新生成
12. 两份规范交叉比对（TSMC F18P4 GDS RFP × MG 140-7-1）：查阅 `docs/gds-rfp-vs-mg-spec-comparison.md`——按七项技术要求（冗余、双 PLC、双电源、电磁阀可维护性、强制供应、VMB bulkhead、超温防护）逐条对读并择优：
   - **总体分野**：TSMC RFP（`F-GBU-06-03-920` V1，15 份，技术条款集中在 01 主文书与 05 电气总则）工程可执行度高、体系完整性低；MG 规范体系完整、颗粒度不均匀。**七项无一可在单边定稿**
   - **TSMC 更强**：24 VDC 并联冗余 + 上下游断路器 + 电压/故障上 FMCS、逐路断电切换试验（失去任一馈线不得降级）、PLC 内存 ≤50%、8 项诊断状态字、2-DO + 闭锁继电器、18 类设备 I/O 点表、双环网、fail-safe 三触发含 PLC 故障且须手动复位
   - **MG 更强**：CPU 切换 ≤10 ms / I/O ≤20 ms、远程控制严禁走通讯、CiR 与固件在线升级、程序异地备援、冗余对象七项逐条点名、机柜三种电源来源、SEMI F47、LOTO、跨全部特气系统的 S7-400H 冗余（TSMC 仅 DIF 区炉管型 VMB 要求 Dual PLC）
   - **两边皆零**：热插拔电磁阀（TSMC 的 Dual Solenoid 是动作冗余、MG 的 double coil 是断电保持，都不是可带电拆装）、VMB bulkhead（TSMC 零命中、MG 仅一句）、超温防护（TSMC 零条、MG 有条款但只覆盖可燃柜，而它自己要求加热的 BCl3/SiCl4/ClF3/WF6 全是腐蚀柜）
   - **加热对象交集仅 2 项**（SiCl4、DCS）：TSMC 为 N2O/NH3/HF/CO2，MG 为 WF6/DCS/C5F8/ClF3/C4F6/BCl3/SiCl4，判定基准不同，合并应取并集十一项
   - 输出含 R-1~R-7 七条可直接进采购规格的推荐条款；两份规范的**比对稿**见 `docs/gds-rfp-vs-mg-spec-comparison.md`
13. 特气系统设计注意事项（**整并版为唯一现行版本**）：查阅 `exports/特气系统设计注意事项_整并版.html`——42 条条款 + 29 项自查 + CL-1~CL-7 可引用措辞，每条附「TSMC / MG」双方对照与择优取值：
   - **七章条款**：冗余（R-01~07）、控制器（C-01~06）、供电（P-01~08）、阀可维护性（V-01~04）、强制供应（F-01~05）、VMB bulkhead（B-01~02）、超温防护（T-01~10）
   - **四处立场冲突已裁决**（§08）：A-1 柜级控制器三层分级（主控必冗余 / 柜级单机 + 独立硬线链 / DIF 型炉窑 VMB 双 PLC）；A-2 DC 盘采纳并联 ORing，取消「书面声明依赖 ATS」；A-3 `double coil`（断电保位）与 `dual solenoid`（动作冗余）分层并存；A-4 bulkhead 材质按气体分档（SUS316L EP 基线 + 腐蚀气体另选）
   - **超温防护独立性**（T-01~10）：传感器、控制器、断开装置、电源四问，四项全「否」才算独立；断开装置不得与温控共用（触点粘连 / SSR 击穿 / 共用辅助触点三种典型失效）
   - **加热对象取并集 11 项**：TSMC 为 N2O/NH3/HF/CO2、MG 为 WF6/DCS/C5F8/ClF3/C4F6/BCl3/SiCl4，交集仅 SiCl4 与 DCS，单取一边会漏项
   - 旧单边稿《特气系统设计注意事项_冗余供电与超温防护》与《GDS规格比对择优_七项技术要求》**已移入 `exports/archive/`**，页面顶部加「已归档」横幅，不再维护；旧 R-2「一律冗余 PLC」已由 A-1 取代
14. WET 湿式清洗设备深度调查（尾气系统与 IPA/丙酮去除）：查阅 `docs/2026-12-23_WET湿式清洗设备深度调查报告_尾气系统与IPA丙酮去除.md`——基于 Micron F11《WET Tool 介绍》31 页 + 台积电厂务季刊三篇勾兑：WET 四类设备（bench 61 台/single 54 台/scrubber/ASHA 干式）、RCA 化学品体系、单片式三大厂牌七型号（DNS SU3000-3300/TEL CELLESTA-I/LAM DVP/EOS）、排水路由全表（WD1/WD2N/WD6D/WD71/WD1S 共管原因）、DNS 尾气去向（XAE/XAL/XOG 共管、SU3200 exhaust box 切换阀、SU3300 DAS 水洗 scrubber）；台积电实测：洗涤塔降温 23→14℃ = IPA -60%、提水 500→1800LPH = -60%、UPW 补水 +35%、AOR 加热 80℃/60min 去除 IPA 91.2%、双沸石转轮 20:1+30:1 + TO 700℃ 破坏效率 99%+；IPA→丙酮衍生物反应链（C₃H₈O+H₂O₂→C₃H₆O+2H₂O）；配套可视化架构图 `docs/WET尾气处理与IPA丙酮去除架构图.html`
15. 数据维护：所有参数以现场 SOP 与供应商 MSDS 为准

## 免责说明

本项目中的参数为参考值，实际运行以现场 SOP、安全规章及供应商技术资料为准。
