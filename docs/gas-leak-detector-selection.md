# 气柜与VMB气体泄漏侦测器选型（50种气体）

> 适用对象：半导体厂务气体化学品系统的气柜（Gas Cabinet）、阀箱（VMB）及排风管口。
> 版本：2026-12-09。本文为工程选型与教学参考资料，不能替代现场HAZOP/LOPA、SDS、当地法规审查及厂商正式技术协议。

## 1. 结论先行

1. **先定判据，再选品牌**：剧毒气体按接触限值（TLV-TWA/MAC中更严者）设点，可燃气体按%LEL设点，惰性气体按缺氧设点。PH3、AsH3等若按%LEL设点，报警浓度比接触限值高4–5个数量级，属于原则性错误。
2. **气柜/VMB的合规点位是排风管口**，同时建议在柜内释放源附近增设近源点；轻质气体（相对密度≤0.75）在上方及厂房最高点补点，重质气体在释放源下方0.3–0.5 m补点。
3. **没有一种传感器覆盖50种气体**：主流组合是「专用电化学/纸带（剧毒）+ NDIR/热导（可燃、CO2、氟碳）+ 热裂解→HF电化学（稳定含氟）+ 氧电池（窒息）+ FTIR/PAS（多组分筛查）」。
4. **三家定位差异**：汉威胜在国产化、热裂解与本地集成；COSMOS胜在气柜/VMB小型泵吸专机与预校准传感单元；霍尼韦尔胜在ppb级纸带集中系统和完整厂务产品线。
5. **FTIR是补充层，不是一级报警主力**：H2、N2、O2、F2、Cl2及稀有气体红外不可见；PH3/AsH3的ppb报警也超出常规FTIR的可靠定量能力。
6. **报警设定已数值化**：毒性/剧毒气体按接触限值（TLV-TWA/MAC 取严者）三级设点——0.5× prealarm / 1× High / 2× HH 撤离，28 种气体逐气数值见第 5.1 节；可燃气体按 25%/50%LEL，惰性气体按 O₂ 19.5%/18% 缺氧保护。注意 TLV-TWA 是 8h 均值，2×TWA 作撤离点偏保守但覆盖不了瞬时峰值，须与 STEL/IDLH 及工程联锁交叉校验。

## 2. 设计依据与硬约束

依据 GB 50646-2020 第5.2节（工程实施应以现行正式标准文本和当地要求为准）：

| 项目 | 要求 |
|---|---|
| 必设点位 | 自燃性、易燃性、剧毒性、毒性、腐蚀性气体的气瓶柜和VMB**排风管口**；工艺设备排气口；废气处理装置排风出口；惰性气体可能窒息区域 |
| 可燃报警 | 一级≤25%LEL，二级≤50%LEL |
| 毒性报警 | 一级≤50%×TLV-TWA（或适用MAC），二级≤100%×TLV-TWA；取法规/SDS中更严值 |
| 氧气报警 | 一级≤19.5% O2，二级≤18% O2 |
| CO2报警 | 宜设CO2探测器，报警值5000 ppm |
| 响应时间 | 扩散式：易燃<20 s、毒性<40 s、O2<20 s；吸入式：易燃<15 s、毒性<20 s、O2<15 s |
| 布点高度 | 相对密度≤0.75：释放源上方+厂房最高点；>0.75：释放源下方离地0.3–0.5 m |
| 硅烷专项 | 排风管道报警≤50 ppm并联锁切断气源；环境报警≤5 ppm且环境报警不应自动切断输送 |
| 其他 | 自燃性气体柜宜配紫外/红外火焰探测；易燃气体柜按规范配置水喷淋；确认泄漏后切断阀自动关闭并反馈；事故排风与泄漏/切断信号联锁；不相容气体排风不得共用 |

**关键提醒：核对“总响应时间”而不是只看传感器T90。** 采样管长度、过滤器、除湿、泵与通信延迟都计入现场响应。公开资料中汉威GD-HS10电化学T90<60 s、COSMOS PS-8毒性报警延迟≤60 s、Midas运输时间2–30 s；这些指标不能直接证明满足GB 50646的吸入式<20 s要求，必须向厂商索取含实际管长与过滤条件的测试报告。

## 3. 按危险特性选检测原理

| 气体组 | 代表气体 | 主导判据 | 推荐主原理 | 避开的做法 |
|---|---|---|---|---|
| V/IV族氢化物 | AsH3、PH3、B2H6、GeH4、SiH4 | 剧毒/自燃 | ppb级专用电化学或化学纸带；硅烷加火焰探测 | 用通用%LEL催化探头代替毒性探测 |
| 稳定含氟气 | NF3、C4F6、C5F8、CH2F2、CH3F | 稳定性/温室/部分可燃 | 热裂解→HF电化学；PAS/NDIR/FTIR交叉验证 | 假设裸EC可直接测NF3 |
| 卤素/酸性腐蚀气 | F2、Cl2、HCl、BF3、ClF | 剧毒+腐蚀+氧化 | 专用耐腐蚀EC，必须审交叉灵敏度 | 无过滤片共用一支EC覆盖多个卤素 |
| 遇水分解氯化物 | BCl3、SiCl4、TiCl4、POCl3、PCl3、WF6 | 腐蚀/水解HCl | 干法取样+专用方案；水解→HCl EC；FTIR/PAS筛查 | 让水汽在采样线内先水解、造成堵管与读数失真 |
| 可燃烃/氢 | H2、CH4、C2H4、C2H2、C3H8、C4H10 | 爆炸/轻质积聚 | NDIR %LEL优先；TCD/热线用于H2检漏；催化需防中毒 | 在含硅/硫/卤素环境长期依赖催化珠 |
| 窒息/惰性 | N2、Ar、He、Ne、Kr、Xe、Air | 缺氧 | 氧电池（19.5%/18%）；高纯氢/氦可补TCD检漏 | 为每种惰性气体寻找不存在的“泄漏探头” |
| 氧化/麻醉 | O2、N2O | 富氧/缺氧/助燃 | 氧电池或N2O专用NDIR/EC | 当作普通不可燃气忽略 |
| 常见毒气 | CO、NO、NH3、H2S、SO2、CO2 | 毒性 | 对应专用EC或NDIR | 用可燃通道替代毒性通道 |

## 4. 三家厂商型号比较

### 汉威 · GD-HS10（+GD-PU10/NDIR/EC/TDLAS）

- **定位**：气柜/VMB排风口泵吸单点，30 m内
- **优势**：EC/催化/NDIR/激光模块化；PU10可将NF3、C4F6、C5F8、CH2F2、CH3F等裂解为HF；标配PoE+4–20mA，3路继电器；国产化与本地服务。
- **边界**：官方指标EC T90<60 s、催化T90<30 s；若按GB 50646吸入式毒性<20 s/可燃<15 s验收，必须取得更快芯体与含管线总响应测试证据。公开资料未给完整逐气型号清单。
- **来源**：https://hanwei.cn/safe_detail_1/609.html

### 汉威 · GTQ-BS01 / VOCScan800

- **定位**：设备间/厂务区域扩散式可燃、毒气、O2；VOCScan800用于VOC/AMC场景
- **优势**：GTQ-BS01支持催化/EC/IR/激光/PID/半导体，IP67，Ex db IIC T6 Gb；常见气体T90≤15 s。
- **边界**：属于区域/扩散式，不应替代气柜、VMB排风管口的强制泵吸监测点。
- **来源**：https://hanwei.cn/safe_detail_1/594.html

### COSMOS · PS-8N / PS-8M / PS-8S（PS-7为上一代）

- **定位**：半导体气柜、VMB、排风管、工艺设备泵吸监测
- **优势**：0.5 L/min恒流泵吸、预校准可换传感单元、PoE/Modbus-TCP；PS-8支持主机+子机扩展。PS-7公开气体清单覆盖SiH4、PH3、B2H6、AsH3、GeH4、SiH2Cl2、NF3（热裂解）、H2、O2、HCl、F2、Cl2等。
- **边界**：PS-8官方页面标称毒性报警延迟≤60 s（1.6倍设定值），与GB 50646吸入式毒性<20 s存在差距；必须按项目验收口径实测确认。PS-8非防爆。
- **来源**：https://www.newcosmos-europe.com/images/manuals/NC/ENG/GAE-178-00%20PS-8%20Instruction%20Manual%20for%20Installation%20-%20DECEMBER%202024.pdf

### COSMOS · KD-12II / XP-703DIII / XPS-7II

- **定位**：KD-12II区域扩散式；XP-703DIII/XPS-7II便携检漏
- **优势**：KD-12II隔爆、就地数显；XP-703DIII可查AsH3/PH3/B2H6/SiH4/H2微量泄漏；XPS-7II可换传感组件并支持NF3。
- **边界**：便携机用于巡检和定位，不替代固定式连续监测；扩散式KD-12II不能替代排风口采样点。
- **来源**：https://new-cosmos.com.cn/product_1/354.html

### 霍尼韦尔 · Midas / Midas-S1 / Midas-M

- **定位**：机台旁、气柜、VMB单点或多点泵吸监测
- **优势**：35+气体、预校准智能传感盒、采样至30 m、500 mL/min、运输时间2–30 s、PoE、Modbus/TCP、3继电器、可选热解模块。
- **边界**：运输时间上限30 s，未必满足GB 50646吸入式<20/<15 s；须结合具体传感盒T90与管长做总响应验证。
- **来源**：https://automation.honeywell.com/cn/zh/products/gas-and-flame-detection/high-tech-and-semiconductor/midas-gas-detector

### 霍尼韦尔 · Vertex-C / Vertex / VC4 / SPM-Flex

- **定位**：大型晶圆厂几十至上百点集中式ppb级毒性气体监测；SPM-Flex便携巡检
- **优势**：Chemcassette化学纸带比色，ppb级、色斑可留证；Vertex-C最多96点、2.2 LPM/点，旧Vertex最多72点/120 m。
- **边界**：纸带为耗材，运行成本高；须按目标气体确认对应Chemcassette型号和量程，不宜用于普通大宗可燃气。
- **来源**：https://www.honeywell.com.cn/cn/zh/solutions/browse-by-business/industrial-automation/process-measurement-control/high-tech-and-semiconductor/honeywell-vertex-c-cn

### 霍尼韦尔 · Sensepoint XCD / XRL

- **定位**：一般工业区域与防爆区的可燃、常见毒气、O2监测
- **优势**：催化/NDIR/EC，IP66，防爆外壳，4–20 mA、继电器、Modbus；XRL支持蓝牙维护。
- **边界**：公开常见气体清单有限（LEL、O2、CO、H2S、NH3、Cl2、NO、NO2、SO2、CO2等），不能覆盖AsH3/PH3等剧毒特气。
- **来源**：https://www.honeywell.com.cn/cn/zh/products-services/industrial-automation/process-measurement-control/industrial-fixed/sensepoint-xcd

### 霍尼韦尔 · ACM 150G2 FTIR

- **定位**：多组分混合工艺气/尾气广谱筛查与溯源
- **优势**：集中式FTIR，公开资料称最多40点、单点最多识别约15种气体，支持Modbus/Profibus/OPC。
- **边界**：红外无活性气体不可测；对ppb级PH3/AsH3一级报警不适合，需电化学或纸带。
- **来源**：https://www.honeywell.com.cn/products-services/industrial-automation/process-measurement-control/high-tech-and-semiconductor


### 4.1 工程配置建议

| 场景 | 推荐组合 | 理由 |
|---|---|---|
| 先进制程、剧毒点位多、要求ppb证据留存 | 霍尼韦尔 Vertex-C（纸带集中）+ Midas-S1/Midas-M（单点补充）+ Sensepoint XCD（可燃/常见毒气/O2） | ppb级、纸带色斑可追溯、点位数密度高 |
| 气柜/VMB就地、洁净室维护友好 | COSMOS PS-8/PS-7（预校准可换传感单元）+ KD-12II区域点 + XP-703DIII/XPS-7II巡检 | 体积小、免现场配气校准、SEMI/CE资料完整 |
| 国产替代、含NF3等稳定含氟气体、需本地集成 | 汉威 GD-HS10 + GD-PU10 + NDIR/专用EC模块 + GTQ-BS01区域点 | 热裂解覆盖稳定含氟气体、PoE/4–20mA、本地服务与GDS集成 |
| 混合工艺气/尾气/未知泄漏溯源 | 上述任一主探测系统 + FTIR（ACM 150G2或同类） | 多组分同时识别、非接触/光学、可发现未知组分 |
| 教学/中试小系统 | 汉威GD-HS10或COSMOS PS-7为主；便携机做检漏演示 | 成本与维护平衡，便于展示传感器差异 |

## 5. 50种气体适用性矩阵

**厂商列图例：**

- **A**：厂商公开资料明确列出该气体或对应专用传感方案；
- **B**：原理或平台可行，但须按具体气体、量程、标气和响应时间向厂商确认；
- **C**：仅间接指示或需特殊定制，不作主探测方案；
- **—**：公开资料不支持或不宜作为该气体主探测方案。

**FTIR列图例：**

- **limited**：有红外活性、可多组分筛查，但不作为ppb级一级报警主探测器；
- **no**：无红外活性或不宜使用FTIR，需配专用传感器。

| 气体 | 主导风险 | 推荐主原理 | 安装要点 | 汉威 | COSMOS | 霍尼 | FTIR | 报警设定(pre/High/HH) | 关键限制 |
|---|---|---|---|:--:|:--:|:--:|:--:|---|---|
| 氮气 N2 | 窒息 | 氧电池监测O2；不做N2直接探测 | 密闭间低位/人员呼吸区 | B | B | B | no | 缺氧：O₂ 19.5%/18% | 惰性气体本身无专用安全探头；以缺氧保护为准。 |
| 氧气 O2 | 富氧/缺氧 | 伽伐尼氧电池 | 气柜/VMB排风口及房间呼吸区 | A | A | A | no | O₂ 19.5%（缺氧）/富氧 | 富氧火灾风险与缺氧风险同时考虑。 |
| 氩气 Ar | 窒息 | 氧电池监测O2；不做Ar直接探测 | 密闭间低位 | B | B | B | no | 缺氧：O₂ 19.5%/18% | 氩气重于空气，易在低处积聚。 |
| 氢气 H2 | 极易燃/轻质 | NDIR或热导/热线半导体；催化燃烧需防中毒 | 释放源上方+厂房最高点 | B | A | A | no | 可燃：25%LEL / 50%LEL | FTIR无红外活性；不能用普通催化探头覆盖剧毒氢化物。 |
| 氦气 He | 窒息/轻质 | 氧电池监测O2；场可用热导检漏 | 释放源上方+最高点 | B | B | B | no | 缺氧：O₂ 19.5%/18% | FTIR不可测；便携热导检漏适合维护。 |
| 氖气 Ne | 窒息/轻质 | 氧电池监测O2 | 释放源上方+最高点 | B | B | B | no | 缺氧：O₂ 19.5%/18% | 相对密度<0.75，布点应高位。 |
| 氪气 Kr | 窒息/重质 | 氧电池监测O2 | 密闭间低位 | B | B | B | no | 缺氧：O₂ 19.5%/18% | FTIR不可测。 |
| 氙气 Xe | 窒息/重质 | 氧电池监测O2 | 密闭间低位 | B | B | B | no | 缺氧：O₂ 19.5%/18% | FTIR不可测；麻醉性亦需评估。 |
| 空气 Air | 非危险介质 | 一般不设泄漏探测；关注系统异常 | 不适用 | - | - | - | no | 不设（非危险介质） | 空气泄漏不作为有毒/可燃泄漏报警对象。 |
| 一氧化碳 CO | 剧毒+可燃 | 专用电化学CO优先；NDIR备用 | 柜排风口+低位 | B | A | A | limited | 接触限值17.5ppm：8.8/17.5/35ppm | 必须按毒性设报警，不可按LEL设点。 |
| 一氧化氮 NO | 毒性+氧化 | 专用电化学NO/NO2 | 柜排风口+低位 | B | B | A | limited | 接触限值25ppm：12.5/25/50ppm | NO在空气中转NO2；取样线和转化误差需确认。 |
| 三氟化氮 NF3 | 强温室/稳定性含氟 | 热裂解→HF电化学；PAS/NDIR/FTIR | 柜排风口+低位 | A | A | A | limited | 接触限值10ppm：5/10/20ppm | 裸电化学通常测不到；热裂解受溶剂与湿度干扰。 |
| 四氟化碳 CF4 | 窒息/强温室 | NDIR/PAS/FTIR+O2缺氧；部分方案热裂解 | 柜排风口+低位+O2 | B | B | B | limited | 缺氧：O₂ 19.5%/18% + NDIR筛查 | FTIR可筛查，ppb级一级报警不可依赖。 |
| 六氟乙烷 C2F6 | 窒息/强温室 | NDIR/PAS/FTIR+O2缺氧 | 柜排风口+低位+O2 | B | B | B | limited | 缺氧：O₂ 19.5%/18% | 需确认具体传感器与量程。 |
| 八氟丙烷 C3F8 | 窒息/强温室 | NDIR/PAS/FTIR+O2缺氧 | 柜排风口+低位+O2 | B | B | B | limited | 缺氧：O₂ 19.5%/18% | COSMOS公开固定式清单未列该气体，需定制确认。 |
| 三氟甲烷 CHF3 | 可燃+毒性 | 专用电化学/热裂解+HF EC；NDIR备用 | 柜排风口+低位 | B | B | B | limited | 接触限值1000ppm：500/1000/2000ppm(待确认) | 按毒性与可燃性双重判据，取更严报警值。 |
| 二氟甲烷 CH2F2 | 可燃+稳定性含氟 | 热裂解→HF电化学/NDIR/PAS | 柜排风口+低位 | A | B | B | limited | 接触限值1000ppm：500/1000/2000ppm(待确认) | 汉威公开资料明确热裂解覆盖。 |
| 氟甲烷 CH3F | 可燃+稳定性含氟 | 热裂解→HF电化学/NDIR/PAS | 柜排风口+低位 | A | B | B | limited | 接触限值3.2ppm(as F)：1.6/3.2/6.4ppm(待确认) | 汉威公开资料明确热裂解覆盖。 |
| 八氟环丁烷 C4F8 | 窒息/强温室 | NDIR/PAS/FTIR+O2缺氧；热裂解方案需确认 | 柜排风口+低位+O2 | B | B | B | limited | 缺氧：O₂ 19.5%/18% | 与C4F6不同，勿混用选型结论。 |
| 六氟丁二烯 C4F6 | 可燃+稳定性含氟 | 热裂解→HF电化学/PAS/NDIR | 柜排风口+低位 | A | B | B | limited | 缺氧：O₂ 19.5%/18% + 热裂解筛查 | 汉威公开资料明确热裂解覆盖。 |
| 全氟甲基环戊烯 C5F8 | 窒息/强温室 | 热裂解→HF电化学/PAS/NDIR | 柜排风口+低位+O2 | A | B | B | limited | 缺氧：O₂ 19.5%/18%(待确认) | 汉威公开资料明确热裂解覆盖。 |
| 六氟化硫 SF6 | 窒息/极强温室 | NDIR/PAS/FTIR+O2缺氧 | 柜排风口+低位+O2 | B | B | B | limited | 缺氧：O₂ 19.5%/18% | 优先红外/光声，避免把温室气体当普通可燃气体。 |
| 硅烷 SiH4 | 自燃+剧毒 | 专用电化学/热线半导体/NDIR+火焰探测 | 柜排风口+低位；高风险柜内冗余 | A | A | B | limited | 接触限值5ppm：2.5/5/10ppm + LEL优先 | 管道报警≤50 ppm且联锁切断；环境报警≤5 ppm。 |
| 磷化氢 PH3 | 剧毒+可燃 | ppb级专用电化学或化学纸带 | 柜排风口+离地0.3–0.5 m | B | A | B | limited | 接触限值0.2ppm：0.1/0.2/0.4ppm | 按毒性设点；10%LEL远高于接触限值，绝不可用。 |
| 乙硼烷 B2H6 | 自燃+剧毒 | ppb级专用电化学/化学纸带 | 柜排风口+低位 | B | A | B | limited | 接触限值0.1ppm：50ppb/0.1/0.2ppm | 需确认无氢交叉干扰的专用芯体。 |
| 锗烷 GeH4 | 自燃+剧毒 | ppb级专用电化学/化学纸带 | 柜排风口+低位 | B | A | A | limited | 接触限值0.2ppm：0.1/0.2/0.4ppm | Honeywell ASH卡匣公开覆盖砷烷/锗烷。 |
| 砷化氢 AsH3 | 剧毒 | ppb级专用电化学或化学纸带 | 柜排风口+离地0.3–0.5 m | A | A | A | limited | 接触限值9.4ppb：4.7/9.4/18.8ppb | 一级报警常需≤0.025 ppm；FTIR不能承担。 |
| 三氟化硼 BF3 | 剧毒+腐蚀 | 专用酸性气电化学/水解→HF EC | 柜排风口+低位 | B | B | B | limited | 接触限值1ppm(ceiling)：0.5/1/2ppm | 遇湿生成HF；不要与NF3传感器混用。 |
| 氯化氟 ClF | 极强氧化+腐蚀 | 卤素专用电化学或定制FTIR/PAS | 柜排风口+低位 | B | B | B | limited | 接触限值0.1ppm(按ClF3)：50ppb/0.1/0.2ppm | ClF≠ClF3；COSMOS公开清单为ClF3，不可直接套用。 |
| 氟气 F2 | 强氧化+剧毒+腐蚀 | F2专用电化学 | 柜排风口+低位 | B | A | B | no | 接触限值0.1ppm：50ppb/0.1/0.2ppm | FTIR不可测；材质与交叉干扰是选型重点。 |
| 六氟化钨 WF6 | 剧毒+腐蚀/遇湿HF | 水解→HF电化学/专用FTIR | 柜排风口+低位 | B | B | B | limited | 接触限值3ppm：1.5/3/6ppm(待确认,按HF) | 常温可凝，采样线需防凝与兼容。 |
| 甲烷 CH4 | 易燃/轻质 | NDIR %LEL优先；催化燃烧可用 | 释放源上方+最高点 | B | B | A | limited | 可燃：25%LEL / 50%LEL | FTIR可定性但常规不作一级LEL报警。 |
| 乙烯 C2H4 | 易燃 | NDIR %LEL/催化燃烧 | 柜排风口+释放源附近 | B | B | A | limited | 可燃：25%LEL / 50%LEL | 按具体气体标定，不能只按甲烷通用曲线。 |
| 乙炔 C2H2 | 极易燃/分解风险 | NDIR %LEL；催化燃烧需谨慎 | 柜排风口+释放源附近 | B | B | A | limited | 可燃：25%LEL / 50%LEL | 丙酮填料瓶，注意丙酮蒸气干扰。 |
| 丙烷 C3H8 | 易燃/重质 | NDIR %LEL/催化燃烧 | 柜排风口+低位 | B | B | A | limited | 可燃：25%LEL / 50%LEL | 按丙烷标定。 |
| 丁烷 C4H10 | 易燃/重质 | NDIR %LEL/催化燃烧 | 柜排风口+低位 | B | B | A | limited | 可燃：25%LEL / 50%LEL | 按丁烷标定。 |
| 二氧化碳 CO2 | 窒息 | NDIR CO2，报警5000 ppm | 柜排风口+低位/人员区 | B | B | A | limited | 5000ppm(GB 50646)：2500/5000/10000ppm参考 | GB 50646建议CO2报警值5000 ppm。 |
| 氨 NH3 | 毒性+可燃+刺激 | NH3专用电化学 | 释放源上方+柜排风口 | A | A | A | limited | 接触限值25ppm：12.5/25/50ppm | 轻质且强吸附，取样管材质与长度要验证。 |
| 一氧化二氮 N2O | 氧化+麻醉/窒息 | 专用NDIR或Midas N2O卡匣 | 柜排风口+人员区 | B | B | A | limited | 接触限值25ppm：12.5/25/50ppm | 不得按普通不可燃气处理；NIOSH REL针对废弃麻醉气体，工艺气须SDS确认并结合氧含量监测。 |
| 氯气 Cl2 | 剧毒+腐蚀+氧化 | Cl2专用电化学 | 柜排风口+离地0.3–0.5 m | A | A | A | no | 接触限值0.35ppm：0.17/0.35/0.7ppm | FTIR不可测；需卤素交叉灵敏度表。 |
| 氯化氢 HCl | 毒性+强腐蚀 | HCl专用电化学 | 柜排风口+低位 | B | A | A | limited | 接触限值5ppm(ceiling)：2.5/5/10ppm | 强吸附/易溶湿气，采样线需短且防凝。 |
| 硫化氢 H2S | 剧毒+易燃 | H2S专用电化学 | 柜排风口+低位 | A | A | A | limited | 接触限值1ppm：0.5/1/2ppm | 按毒性优先设报警，同时具备可燃风险。 |
| 二氧化硫 SO2 | 毒性+腐蚀 | SO2专用电化学 | 柜排风口+低位 | B | B | A | limited | 接触限值2ppm：1/2/4ppm | COSMOS公开便携目录有SO2，固定式需确认。 |
| 三氯化硼 BCl3 | 剧毒+腐蚀/遇水分解 | 水解→HCl EC/专用FTIR/PAS | 柜排风口+低位 | B | B | B | limited | 接触限值2ppm：1/2/4ppm(待确认,按HCl) | 严禁常规管道直接接湿式电化学；需干法取样或专用方案。 |
| 四氯化钛 TiCl4 | 腐蚀/遇水剧烈水解 | 水解→HCl EC/FTIR | 柜排风口+低位 | B | B | B | limited | 接触限值5ppm：2.5/5/10ppm(待确认) | 常温液体，重点监测蒸气与水解产物。 |
| 四氯化硅 SiCl4 | 腐蚀/遇水水解HCl | 水解→HCl EC/FTIR | 柜排风口+低位 | B | B | B | limited | 接触限值5ppm：2.5/5/10ppm(待确认) | 采样线防堵、防凝。 |
| 二氯硅烷 SiH2Cl2 | 自燃+毒性+腐蚀 | 专用电化学（二氯硅烷卡匣） | 柜排风口+低位 | B | A | B | limited | 接触限值2ppm：1/2/4ppm(待确认,按HCl) | COSMOS PS-7公开满量程25 ppm。 |
| 三氯硅烷 SiHCl3 | 易燃+腐蚀/遇水水解 | 水解→HCl EC/专用FTIR | 柜排风口+低位 | B | B | B | limited | 接触限值5ppm：2.5/5/10ppm(待确认) | 沸点较高，需确认采样线加热与吸附损失。 |
| 三氯氧磷 POCl3 | 剧毒+腐蚀/遇水分解 | 水解→HCl EC/FTIR | 柜排风口+低位 | B | B | B | limited | 接触限值0.1ppm：50ppb/0.1/0.2ppm | 常温液体，需特殊取样与材质确认。 |
| 三氯化磷 PCl3 | 剧毒+腐蚀/遇水分解 | 水解→HCl EC/FTIR | 柜排风口+低位 | B | B | B | limited | 接触限值0.2ppm：0.1/0.2/0.4ppm | 常温液体，需特殊取样与材质确认。 |

## 5.1 毒性/剧毒气体接触限值与三级报警设定（28种）

> 用户设定原则：**剧毒/毒性气体按接触限值（TLV-TWA / MAC 中更严者）设点**，prealarm = 0.5×、High = 1×、HH 撤离 = 2×。换算条件统一为 **25 °C、1 atm，ppm = mg/m³ × 24.45 / 分子量**。本表为教学与工程参考资料，须以项目适用法规、供应商 SDS 及现场 HAZOP 最终确认。

| 气体 | 接触限值(ppm) | 取值依据(取严者) | prealarm 0.5× | High 1× | HH撤离 2× | STEL/IDLH参照 | 可达性 | 备注 |
|---|---|---|---|---|---|---|---|---|
| 磷化氢 PH₃ | 0.2 | GBZ MAC 0.3 mg/m³≈0.216 ppm，严于 ACGIH/NIOSH 0.3 ppm | 0.1 ppm(100 ppb) | 0.2 ppm | 0.4 ppm | STEL 1 ppm；IDLH 50 ppm | 可达 | 剧毒+自燃，叠加燃爆联锁 |
| 砷化氢 AsH₃ | 0.0094（9.4 ppb） | GBZ MAC 0.03 mg/m³≈9.4 ppb，严于 ACGIH 0.05 ppm；ceiling 已裁定不纳入 | 4.7 ppb | 9.4 ppb | 18.8 ppb | NIOSH REL C 0.6 ppb[15min]；IDLH 3 ppm(Ca) | 纸带可达／电化学临界 | **重点剧毒品**；纸带(LAL 1 ppb)主检，电化学(LDL 5 ppb)>prealarm 4.7 ppb 且混放气柜交叉严重，**不参与设点、仅作趋势参考**；建议撤离参照 STEL 收紧 |
| 硅烷 SiH₄ | 5 | ACGIH/NIOSH 5 ppm；GBZ 未列 | 2.5 ppm | 5 ppm | 10 ppm | 无 STEL；IDLH N.D. | 可达 | **自燃/爆炸主导，LEL 应为第一判据**；部分国家 OEL 0.5 ppm |
| 乙硼烷 B₂H₆ | 0.1 | ACGIH/NIOSH/OSHA 0.1 ppm | 50 ppb | 0.1 ppm | 0.2 ppm | 无 STEL；IDLH 15 ppm | 可达 | 自燃性可燃气体，另设 LEL 主判据 |
| 锗烷 GeH₄ | 0.2 | NIOSH REL TWA 0.2 ppm(0.6 mg/m³) | 100 ppb | 0.2 ppm | 0.4 ppm | 无 STEL；IDLH N.D. | **临界** | prealarm 贴住纸带 LAL=100 ppb、T50≈245 s；须供应商确认 |
| 三氟化氮 NF₃ | 10 | ACGIH/NIOSH/OSHA 10 ppm | 5 ppm | 10 ppm | 20 ppm | 无 STEL；IDLH 1000 ppm | **临界** | 热解→HF 的 LDL 3.6–4 ppm，5 ppm 仅 1.4×；可考察 PAS/TDLAS |
| 三氟化硼 BF₃ | 1 (ceiling) | NIOSH REL C / ACGIH TLV C 1 ppm | 0.5 ppm | 1 ppm | 2 ppm | ceiling 1 ppm；IDLH 25 ppm | 可达 | **本身即上限值，2× 已明确超限**，见裁决第2条 |
| 氟气 F₂ | 0.1 | NIOSH REL/OSHA PEL TWA 0.1 ppm，严于 ACGIH 1 ppm | 50 ppb | 0.1 ppm | 0.2 ppm | ACGIH STEL 2 ppm；IDLH 25 ppm | **临界** | 50 ppb prealarm ≈ LAL；来源差异大，须确认口径 |
| 六氟化钨 WF₆ | 3 | 无独立官方 TLV；按 HF 3 ppm 行业惯例 | 1.5 ppm | 3 ppm | 6 ppm | 参照 HF IDLH 30 ppm | 可达 | 待确认；遇水水解 HF，实际多按 HF/F⁻ 计 |
| 一氧化碳 CO | 17.5 | GBZ PC-TWA 20 mg/m³≈17.5 ppm，严于 ACGIH 25 ppm | 8.8 ppm | 17.5 ppm | 35 ppm | NIOSH C 200 ppm；IDLH 1200 ppm | 可达 | 无色无味须独立侦测；注意 TLV 版本 |
| 一氧化氮 NO | 25 | NIOSH REL/OSHA PEL TWA 25 ppm | 12.5 ppm | 25 ppm | 50 ppm | 无 STEL；IDLH 100 ppm | 可达 | **NO 迅速氧化为 NO₂（更毒）**，须交叉校验 |
| 氨 NH₃ | 25 | ACGIH/NIOSH 25 ppm，严于 GBZ PC-TWA 20 mg/m³≈28.7 ppm | 12.5 ppm | 25 ppm | 50 ppm | ACGIH STEL 35 ppm；IDLH 300 ppm | 可达 | 强吸附，取样管材质与长度要验证 |
| 氯气 Cl₂ | 0.35 | GBZ MAC 1 mg/m³≈0.345 ppm，严于 ACGIH 0.5 ppm | 0.17 ppm | 0.35 ppm | 0.7 ppm | ACGIH STEL 1 ppm；IDLH 10 ppm | 可达 | MAC 类，见裁决第2条；加酸气过滤片 |
| 氯化氢 HCl | 5 | NIOSH REL C / ACGIH TLV C 5 ppm；GBZ MAC 7.5 mg/m³≈5.03 ppm | 2.5 ppm | 5 ppm | 10 ppm | ceiling 5 ppm；IDLH 50 ppm | 可达 | ceiling 类，2× 已超限 |
| 硫化氢 H₂S | 1 | ACGIH TLV-TWA 1 ppm[2010]，严于 GBZ MAC 10 mg/m³≈7.2 ppm | 0.5 ppm | 1 ppm | 2 ppm | ACGIH STEL 5 ppm；IDLH 100 ppm | 可达 | **版本差异大**（旧 10 ppm），须锁定；嗅觉疲劳不可靠 |
| 二氧化硫 SO₂ | 2 | GBZ PC-TWA 5 mg/m³≈1.91 ppm ≈ ACGIH 2 ppm | 1 ppm | 2 ppm | 4 ppm | STEL 5 ppm；IDLH 100 ppm | 可达 | — |
| 三氯化硼 BCl₃ | 2 | 无权威 TLV（按 HCl ceiling 5 ppm）；行业惯例 2 ppm | 1 ppm | 2 ppm | 4 ppm | 参照 HCl ceiling 5 ppm | 可达 | 待确认；强水解为 HCl |
| 二氯硅烷 SiH₂Cl₂ | 2 | 无 TLV（厂商"as HCl"）；行业惯例 2 ppm | 1 ppm | 2 ppm | 4 ppm | 无 | 可达 | 待确认；可燃且水解为 HCl |
| 三氯硅烷 SiHCl₃ | 5 | 无官方 TLV；行业惯例 5 ppm | 2.5 ppm | 5 ppm | 10 ppm | 无 | 可达 | 待确认；采样线需加热防吸附 |
| 三氯氧磷 POCl₃ | 0.1 | ACGIH/NIOSH TWA 0.1 ppm | 50 ppb | 0.1 ppm | 0.2 ppm | STEL 0.5 ppm；IDLH N.D. | 可达 | 水解为 HCl/H₃PO₄ |
| 三氯化磷 PCl₃ | 0.2 | ACGIH/NIOSH TWA 0.2 ppm | 0.1 ppm | 0.2 ppm | 0.4 ppm | STEL 0.5 ppm；IDLH 25 ppm | 可达 | — |
| 四氯化钛 TiCl₄ | 5 | 公开权威 TLV 缺失，参照同族氯化物按 HCl 计 | 2.5 ppm | 5 ppm | 10 ppm | 无 | 可达 | 待确认；遇水剧烈水解 |
| 四氯化硅 SiCl₄ | 5 | 无独立 TLV；厂商表"as HCl 5 ppm" | 2.5 ppm | 5 ppm | 10 ppm | 无 | 可达 | 待确认；水解 HCl |
| 氟甲烷 CH₃F | 3.2 | 按无机氟化物 2.5 mg(F)/m³≈3.2 ppm(as F) | 1.6 ppm | 3.2 ppm | 6.4 ppm | 无 | 可达 | 待确认；低毒、极易燃 |
| 二氟甲烷 CH₂F₂ | 1000 | AIHA WEEL TWA 1000 ppm | 500 ppm | 1000 ppm | 2000 ppm | 无 | 可达 | 待确认；低毒可燃(LEL 12.7%) |
| 三氟甲烷 CHF₃ | 1000 | 行业/WEEL 惯例 1000 ppm | 500 ppm | 1000 ppm | 2000 ppm | 无 | 可达 | 待确认；低毒窒息剂 |
| 氯化氟 ClF | 0.1 | **ClF 无权威 OEL，疑为 ClF₃ 之误**；ClF₃ REL C 0.1 ppm | 50 ppb | 0.1 ppm | 0.2 ppm | (ClF₃) IDLH 12 ppm | 可达 | **请先核对气体品种** |
| 笑气 N₂O | 25（裁定5修正） | NIOSH REL TWA 25 ppm (46 mg/m³)，严于厂商惯例 50 ppm | 12.5 ppm | 25 ppm | 50 ppm | IDLH N.D.；REL适用对象=废弃麻醉气体 | 可达 | 由待确认降级；**适用性限定**：NIOSH 该 REL 明确针对"废弃麻醉气体"，半导体工艺/CVD 用 N₂O 属超范围使用，须 SDS/法规确认；主导危害为麻醉/窒息，须结合 O₂<19.5% 监测与通风联锁，不宜只依赖毒性阈值 |

### 5.1.1 主理人裁决（跨专业冲突处置）

1. **取值口径**：严格按用户"TLV-TWA / MAC 中更严者"执行。纳入 GBZ 的 MAC（最高容许浓度，本就是"任何时间不得超过"的更严约束），**不**把 NIOSH REL ceiling 纳入主数值——否则 AsH₃ 的 0.5×≈0.3 ppb 低于纸带 LAL 1 ppb 与电化学 LDL 5 ppb，预报警在工程上完全不可实现，违背设置 prealarm 的初衷。ceiling/STEL/IDLH 单列于参照列并加警示。
2. **ceiling 类气体的 2× 处理**：BF₃、HCl（以及 GBZ MAC 类的 Cl₂、PH₃、AsH₃）本身即上限值，1× 已是任何时刻不得超过的限值，"TWA×2"概念上不成立。本表仍按用户要求列出 2× 数值，但**HH 撤离点实际整定时应≤ceiling 值**，不得机械乘 2；此为强制整改建议。
3. **临界可达性**：GeH₄（prealarm 100 ppb≈纸带 LAL 且 T50≈245 s）、NF₃（5 ppm 仅略高于热解→HF 的 LDL）、F₂（50 ppb≈LAL）三者的 0.5× 设定须供应商专项确认检出限/信噪比/响应，否则改用 STEL 或把 prealarm 上移。
4. **自燃主导气体**：SiH₄、B₂H₆ 以 LEL 为第一报警判据，毒性 prealarm 仅作辅助；不得因按接触限值设点而弱化可燃/火焰联锁。
5. **剧毒品撤离逻辑**：AsH₃ 按 2×MAC=18.8 ppb 撤离仍比 NIOSH 15 min 上限（≈0.6 ppb）高约 30 倍。建议增设"STEL/IDLH 触发的紧急撤离级"，并设"任一读数异常上升即启动撤离"逻辑；此为原则变更建议，供 HAZOP 裁决，未改动用户设定原则。
6. **最终口径裁定（合规组裁定版）**：作为工程理由，ceiling/STEL 不纳入 0.5×/1×/2× 计算——若 AsH₃ 按 NIOSH ceiling 0.6 ppb 起算，0.5×=0.3 ppb 对纸带(LAL 1 ppb)与电化学(LDL 5 ppb)均不可达，设了也测不到；F₂ 维持 0.1 ppm（NIOSH/OSHA TWA 0.1 与 ACGIH TWA 1 同属 8h TWA 可比，取严）；SiH₄ 维持 5 ppm（北欧/英国 0.5 ppm 属他国 OEL，不在指定口径内）。BF₃、HCl 因无 TWA 值，暂以 ceiling 作基准（唯一数据可得性例外，已在表内标注）。
7. **交叉灵敏度（终版修正）**：Midas 公开交叉表显示氢化物彼此交叉极强。HH 由 20 ppb 下调到 18.8 ppb 后交叉更致命——AsH₃ 卡遇 PH₃ 0.1 ppm 读 120 ppb AsH₃（≈6.4×HH），遇 B₂H₆/SiH₄/GeH₄ 0.1–0.3 ppm 读约 50 ppb（≈2.7×HH）。**裁定：混放气柜中 AsH₃ 电化学不适配承担设点报警，仅可作趋势参考；纸带为主检。** 同柜共存多种氢化物时须索取交叉表并折算等效浓度，确认 prealarm 高于"交叉本底+漂移"。
8. **N₂O 限值修正与适用性限定（裁定5）**：N₂O 由厂商惯例 50 ppm 改为 NIOSH REL TWA 25 ppm（46 mg/m³，npgd0465，同为 8h TWA 可比、取严），三级改为 12.5/25/50 ppm，由"待确认"降级为"已知"，待确认气体由 11 种减为 10 种。**但该 REL 明确标注适用对象为"废弃麻醉气体"**，半导体工艺/CVD 用 N₂O 属超范围使用，25 ppm 仅作取严基线，正式定值须 SDS/当地法规确认；且主导危害为麻醉/窒息，须结合 O₂<19.5% 缺氧监测与通风联锁，不宜只依赖单一毒性阈值。

### 5.1.2 探测器可达性校核（适配组结论）

- **prealarm 主检优先化学纸带（Chemcassette），终版修正**：AsH₃ 按裁定后 prealarm 4.7 ppb，对纸带 LAL 1 ppb 有 4.7× 余量（可达），对 Midas 电化学 LDL 5 ppb 则**已高于设定点**（临界/不可达）；PH₃ prealarm 100 ppb 对纸带 LAL 5 ppb 有 20× 余量，对 Midas LDL 50 ppb 仅 2×。**原先"电化学作 HH 快速切断备检"的建议对 AsH₃ 已撤回**：HH 下调后氢化物交叉等效读数足以造成假 HH，电化学在混放气柜中不承担设点，仅作趋势参考；纸带为唯一主检。对其他气体电化学仍可作快速响应备份，但须逐气核对交叉表。
- **HH 点不是"超量程"，而是余量偏小**：AsH₃ HH 100 ppb 对 Midas 200 ppb 上限仅 2×，必须把"超量程"定义为 HH 锁存；NF₃ 20 ppm 对 40 ppm 上限同样 2×。SPM Flex 样本脚注还指出 ≥2×TLV 高浓度暴露可能在系统内冷凝，HH 触发后须吹扫复位，否则后续读数不可信。
- **采样系统会显著影响 ppb 级 prealarm**：氢化物/H₂S/酸性气在普通不锈钢、橡胶、PVC 上吸附明显，须用电抛光 316L 或 Sulfinert 钝化，ppb 系统禁用硅胶/橡胶；管长越短越好并计入 T90 预算；纸带有明确湿度窗口（AsH₃ 10–70%、GeH₄ 40–50% 等），高湿/过干都会 under-report。误报权重排序：交叉等效读数 > 湿度偏离 > 管壁吸附记忆 > 温漂 > 标气衰减。
- **建议**：prealarm 至少留 3–5× LDL 余量；索取交叉表核算共存气等效浓度；设短时确认延时（不得长到 T90 预算之外）；定期用目标气 bump test。

### 5.1.3 接触限值来源

| 来源 | 关键内容 |
|---|---|
| ACGIH TLV Chemical Substances Introduction | 25 °C/760 torr 换算式 24.45 L/mol；TLV 定义 |
| GBZ 2.1-2019《工作场所有害因素职业接触限值 第1部分：化学有害因素》 | PH₃ MAC 0.3、AsH₃ MAC 0.03、H₂S MAC 10、NH₃ PC-TWA 20/PC-STEL 30、HCl MAC 7.5、Cl₂ MAC 1、SO₂ PC-TWA 5、CO PC-TWA 20（mg/m³） |
| NIOSH Pocket Guide to Chemical Hazards / IDLH Values（2020-124） | 各气体 REL/STEL/IDLH；ClF₃ IDLH 12 ppm |
| 北京大学纳光电子平台《特气供气系统安全教育》 | 半导体气柜报警惯例：SiH₂Cl₂ 2 ppm、BCl₃ 2 ppm、WF₆ 3 ppm、ClF₃ 0.1 ppm |
| Telosense / GESTIS / Draeger 物质库 | WF₆/SiH₂Cl₂/BCl₃ "no TLV"；N₂O 50 ppm；CH₂F₂ WEEL 1000 ppm；POCl₃ TLV 0.1 ppm |
| IJERPH 2021, 18(6):2866 | H₂S OEL 沿革：ACGIH 2010 由 TWA 10/STEL 15 降为 TWA 1/STEL 5 ppm |
| Honeywell SPM Flex 气体表 / Midas S2 样本（AsH₃/GeH₄/PH₃/XHF） | 纸带与电化学检出限、交叉灵敏度、量程上限 |
| AIGA Code of Practice - Nitrogen Trifluoride (2018) | NF₃ TLV 10 ppm 与 IDLH 1000 ppm |
| NIOSH Pocket Guide - Nitrous oxide（npgd0465） | N₂O REL TWA 25 ppm (46 mg/m³)，适用对象=废弃麻醉气体，IDLH N.D. |

### 5.1.4 "待确认"气体的低于检出限预判

下列 10 种气体无权威 OEL，**不得直接用于竣工报警定值**（N₂O 已裁定降级移出）；其 prealarm 与主流探测器检出限（LDL，来自公开厂商样本，仅作量级筛查、不作性能承诺）的关系如下：

| 气体 | 公开 LDL 量级 | 若最终 OEL 取某值时的风险 | 处置 |
|---|---|---|---|
| WF₆ | 0.1 ppm（同类表） | OEL≤0.2 ppm → prealarm≤0.1 ppm 贴 LDL | 临界，须确认 |
| SiH₂Cl₂ | 0.5 ppm（同类表） | OEL≤1 ppm → prealarm≤0.5 ppm 贴 LDL | 临界，须确认 |
| CH₃F | Midas XHF 8 ppm | OEL≤16 ppm → prealarm 贴 LDL | 临界，须确认 |
| CH₂F₂ | Midas XCF 6 ppm | OEL≤12 ppm → prealarm 贴 LDL | 临界，须确认 |
| SiHCl₃ / TiCl₄ / SiCl₄ | 水解 HCl 纸带 LAL 30 ppb | 理论可由 HCl 通道覆盖，但水解效率/等效系数未确认 | 不得直接套用 |
| ClF / CHF₃ | 公开样本未找到可靠 OEL/LDL | — | 必须供应商专项确认 |
| ~~N₂O~~ | 已裁定降级为"已知"，移出本清单 | 同类表 LDL 0.5 ppm，prealarm 12.5 ppm 有 25× 余量 | 非低限风险；但 NIOSH REL 适用范围限于废弃麻醉气体，正式定值须 SDS/法规确认 |

> 来源：Telosense legacy gas list、Honeywell Midas XHF/XCF 样本（prod-edam.honeywell.com）、NIOSH Pocket Guide。B 类气体（GeH₄、NF₃、F₂ 及上表临界项）的 0.5× prealarm 须供应商专项确认检出限/信噪比；若无法确认，应改用 STEL/IDLH 判据或把 prealarm 上移至 1×，并留档说明。


## 6. FTIR与其他方案评估

### 6.1 FTIR适用边界

| 维度 | 评价 |
|---|---|
| 优势 | 一次采样多组分定性/定量；能识别未知组分与谱库比对；无电化学电解液消耗，不易“中毒”；适合尾气、混合工艺气与泄漏溯源 |
| 盲区 | H2、N2、O2、F2、Cl2等同核双原子和He/Ne/Ar/Kr/Xe单原子气体无红外活性 |
| 灵敏度 | 常规FTIR多为ppm级，难以承担PH3（一级常≤0.15 ppm）、AsH3（一级常≤0.025 ppm）的一级报警 |
| 干扰 | 水汽强吸收；多组分谱峰重叠需方法开发与实际基体标气；酸/氟/颗粒污染光学窗口 |
| 工程形态 | 推荐抽取式集中FTIR或开路扫描成像；不宜直接替代气柜/VMB排风口的专用快速报警点 |
| 定位 | **补充筛查与溯源层**，不是一级安全联锁主判据 |

### 6.2 其他值得评估的技术

| 技术 | 适用 | 优势 | 限制 |
|---|---|---|---|
| 光声光谱PAS/QCL | NF3、SF6、CF4、CH4、CO2等 | 选择性好、可较低检出限、无湿电池 | 需确认具体气体检出限与共存组分影响 |
| 化学纸带比色 | AsH3、PH3等剧毒气体 | ppb级、反应选择性、色斑可留证 | 耗材成本、需逐气确认纸带型号 |
| 催化燃烧 | 一般可燃烃/氢 | 便宜、响应快、输出%LEL | 硅、硫、卤素会中毒；不能用于剧毒按毒性设点 |
| NDIR | 可燃烃、CO2、部分含氟气体 | 抗中毒、选择性好、寿命长 | 红外无活性气体不可测；低端分辨率需匹配报警值 |
| 热导TCD | H2、He等异常气体背景 | 对H2/He高灵敏度、结构简单 | 选择性差，背景气变化会漂移；不用于剧毒定量 |
| PID | VOC/AMC、部分有机蒸气 | ppb–ppm、便携 | 不覆盖多数无机特气；灯寿命与湿度影响 |
| TDLAS | 特定气体开放光路或管道在线 | 快速、选择性强 | 逐气定制，不代表广谱；H2测量难度高 |
| 氧电池 | N2/Ar/He等窒息风险 | 直接对应人员安全判据 | 不能识别具体泄漏气体，仅作缺氧保护 |
| GC/MS、拉曼 | 未知组分实验室/专项分析 | 广谱确证；拉曼可覆盖部分红外非活性分子 | 不适合作为秒级安全联锁主探测器 |

## 7. 采购与验收必须索要的资料

1. 逐气传感器型号、量程、检出限、报警设定点与线性/精度；
2. **交叉灵敏度表**（尤其F2/Cl2/HCl/HF、PH3/H2、NH3/胺类、可燃烃之间）；
3. 含实际采样管长、过滤器、除湿装置的总响应时间测试报告；
4. 一级/二级报警继电器、故障继电器、4–20 mA、Modbus/TCP、PoE等I/O清单；
5. 防爆等级、防护等级、CE/SEMI/CCCEx等适用证书；与区域划分匹配；
6. 与实际基体接近的标气验证报告；热裂解方案须提供溶剂与湿度干扰数据；
7. 传感器寿命、耗材、校准周期、备件交期与旧件回收方案；
8. 采样管材质（PTFE/PFA/316L）、吸附/冷凝风险与伴热需求；
9. 与GDS/FGS/PLC的因果矩阵：一级报警、二级报警、风机故障、切断阀反馈、人工确认逻辑；
10. 不相容气体排风隔离、事故排风不得随火灾报警停机的联锁验证记录。

## 8. 资料来源

1. [GB 50646-2020《特种气体系统工程技术标准》（条文参考）](https://www.jianbiaoku.com/webarbs/book/154109/4481863.shtml) — 监控点、报警值、响应时间、布点高度、硅烷专项及联锁要求
2. [汉威 GD-HS10 官方产品页](https://hanwei.cn/safe_detail_1/609.html) — 原理、30 m泵吸、PoE/4–20mA、50余种气体
3. [汉威热裂解方案官方新闻](https://hanwei.cn/news_detail/159.html) — GD-PU10裂解NF3/C5F8/C4F6/CH2F2/CH3F为HF
4. [汉威 GTQ-BS01 官方产品页](https://hanwei.cn/safe_detail_1/594.html) — 区域式可燃/毒气/O2探测器规格
5. [New Cosmos PS-7 官方产品页](https://newcosmos-europe.com/component/content/article/76-ps-7-series-single-channel-gas-detector.html?catid=8&Itemid=101) — 23种气体满量程、采样流量、尺寸、认证
6. [New Cosmos PS-8 安装手册](https://www.newcosmos-europe.com/images/manuals/NC/ENG/GAE-178-00%20PS-8%20Instruction%20Manual%20for%20Installation%20-%20DECEMBER%202024.pdf) — 用于气柜/排风管/工作区、通讯与输出
7. [COSMOS XP-703DIII 中国官网](https://new-cosmos.com.cn/product_1/354.html) — 便携检漏气体与泄漏量
8. [Honeywell Midas 官方产品页](https://automation.honeywell.com/cn/zh/products/gas-and-flame-detection/high-tech-and-semiconductor/midas-gas-detector) — 35+气体、30 m、PoE、Modbus/TCP、热解模块
9. [Honeywell Vertex-C 官方产品页/数据表](https://www.honeywell.com.cn/cn/zh/solutions/browse-by-business/industrial-automation/process-measurement-control/high-tech-and-semiconductor/honeywell-vertex-c-cn) — ppb纸带、96点、2.2 LPM
10. [Honeywell Sensepoint XCD 官方产品页](https://www.honeywell.com.cn/cn/zh/products-services/industrial-automation/process-measurement-control/industrial-fixed/sensepoint-xcd) — 可燃/毒气/O2、IP66、防爆与输出
11. [Honeywell 高科技与半导体产品页](https://www.honeywell.com.cn/products-services/industrial-automation/process-measurement-control/high-tech-and-semiconductor) — Midas/Vertex/ACM 150G2产品线
12. [FTIR限制参考资料](https://zh.kindle-tech.com/faqs/what-are-the-limitations-of-this-ftir-technique) — 同核双原子/单原子红外不可见、水汽干扰、痕量灵敏度限制

## 9. 某厂 GDS RFP 的实务补充（F18P4）

另份《FAB18 PHASE-4 GAS DISTRIBUTION SYSTEMS RFP》（文件号 F-GBU-06-03-920）虽以 **GDS = Gas Distribution System（气体供应系统）** 为名，但对侦测器工程有直接约束，重点如下：

1. **术语边界**：GMS（Gas Monitor System）= 气体监控/侦测系统，GIS（Gas Information System）= 气体信息系统，二者在该厂多属 others scope；供应包只负责 tag name、alarm classification、I/O mapping、协议与联锁响应，**不可把侦测器本体误列为供应包范围**。
2. **火焰侦测**：易燃气体柜依 UFC 装 Dual-IR 或 UVIR；SiH4/Si2H6/100%PH3 的 GIB/VMB/VDB 装光学火焰传感器且须 **FM-3260** 认可；fault 与 fire alarm 必须分离输出；BSGS 硅烷吹扫盘配线须 Class 1 Division 2。
3. **FTIR GD 配气接口**（易漏项）：GMS FT-IR GD 分析仪的 CDA/GN2 配气与 D-Panel 在本包，FAB L20 / LB1 / HPM GMS Room 分别 20+16+4 组 CDA 仪表气与 20+16+4 组 GN2，另有 CDA 维护气 10+8+2 组。
4. **联锁与失效安全**：leak detection 与 GMS 联锁切断特气；断电源/气源或 PLC 故障时阀位安全、停供、报警且需人工复位；至少三级权限密码；近 20 项设备 I/O 中气柜走 Ethernet、VMB/GIB 走 RS-422、BSGS 走 RS-485。
5. **安装环境**：耐震参数 SSD=0.7、S1D=0.35、IP=1.5、近断层系数 1.0、垂直地震力 0.5×水平；仪表线 ≥1.25 mm²、信号与动力分缆分槽、控制接地独立；防爆区依 CNS 3376、户外盘 IP-54。
6. **验收**：测试仪器校正报告须提前两周送审，所有 alarm/interlock 做功能测试且 TSMC 未见证则无效；厂商派 factory-trained engineer 做启动、校正、试车与训练。

完整 15 份文件的逐项提炼、10 条侦测相关条目、8 类关注事项与 6 项待澄清事项见 `docs/gds-rfp-detector-key-concerns.md`；结构化数据见 `data/gds_rfp_detector_concerns.json`。
