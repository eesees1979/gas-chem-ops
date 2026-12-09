# -*- coding: utf-8 -*-
"""由某厂 F18P4 GDS RFP 提炼气体侦测器主要关注事项，产出结构化矩阵与文档。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

META = {
    "source_file": "GDS RFP_F18P4.zip（15 份文件）",
    "rfp_title": "FAB18 PHASE-4 GAS DISTRIBUTION SYSTEMS (RFP) PURCHASING SPECIFICATION",
    "document_no": "F-GBU-06-03-920",
    "version": "1",
    "issue_date": "2020-01-02（提案截止 2020-01-30，现场安装 2020-07-15）",
    "owner": "TSMC F18 P4（台南）",
    "important_note": "RFP 中 GDS = Gas Distribution System（气体供应系统），不是 Gas Detection System；侦测器/气体监控由 GMS（Gas Monitor System）与 GIS（Gas Information System）承担，且多为 others scope。",
    "decoded_files": [
        ["01-18P4 GDS RFP PART 1-4.docx", "主体采购规范（管道、气柜、VMB、LSC、界面、测试验收）"],
        ["02-18P4 GDS RFP SECTION 15240.docx", "机械噪音与振动控制"],
        ["03-18P4 GDS RFP SECTION 15245.docx", "设施系统耐震控制"],
        ["04-18P4 GDS RFP 電力及管路標示.docx", "电气管路与气体管路标示"],
        ["05-18P4 GDS RFP GENERAL ELECTRICAL.docx", "一般电气规范（防爆、仪表配线、UPS、接地）"],
        ["07-18P4 GDS RFP CAD & 5D.docx", "图说与 5D 模型送审"],
        ["08-18P4 GDS RFP LEED.docx", "LEED 要求"],
        ["09-18P4 GDS RFP COMMON SUPPORT SCOPE(ppt).pdf", "共同管架/GMS 托盘范围"],
        ["10-18P4 GDS RFP 規範Submittal.docx", "送审资料标准规范"],
        ["11-18P4 GDS RFP ESH規定.docx", "施工安全卫生环保规定"],
        ["12-18P4 GDS RFP Quality Requirements.docx", "材料/焊道品质查验比例"],
        ["13-18P4 GDS RFP 臨時電源.docx", "临时电源"],
        ["14-18P4 GDS RFP Construction Site Security Requirements.docx", "施工门禁安全"],
        ["15-18P4 GDS RFP Facility security.docx", "设施保全"],
        ["16-18P4 GDS RFP DRAWING LIST&編碼原則.docx", "图说清单、FTIR GD 配气接口与编码原则"],
    ],
}

MAJOR_ITEMS = [
    ("bulk gas distribution / 大宗气体", "CDA/UCA/HCDA/ICA/XCDA、GN2/UN2、PN2、IO2 等主干与次主干分配，末端压力传感器接 GIS"),
    ("specialty gas supply / 特种气体", "惰性、毒性、腐蚀/可燃分类配管；毒性到 VMB、腐蚀/可燃采双层管（dual contained）"),
    ("gas cabinet equipment / 气柜", "三瓶型/架型、混气柜、BSGS、条码接口、称重、自动切换、急停与告警"),
    ("liquid CO2 tank & XCO2", "液态 CO2 槽与 XCO2 系统，含 CQC 分析仪（本包不含采样管/安装）"),
    ("PCM", "DCS(Tonner type)、HF、WF6、SiCl4 压力控制模块，每 2 路 supply loop 互锁"),
    ("gas mixer", "1%GeH4/H2、1%B2H6/H2、1.2%He/N2、10%H2/N2、4%H2/N2，HPM L20 气体房"),
    ("20% F2/N2 BSGS bundle", "F2 混合气瓶组供应，需独立分组与安全设计"),
    ("HPH2 / HPN2 supply", "高纯氢/氮供应，H2 相关区域需防爆与消防联动"),
]

DETECTOR_ITEMS = [
    {
        "id": "D-01",
        "topic": "易燃气体柜火焰侦测",
        "location": "易燃气体柜（flammable gas cabinets）",
        "requirement": "依 Uniform Fire Code 装 Dual-IR 或 UVIR 火焰侦测器；需 FM 认可； alarm output 必须把 fault 与 fire alarm 分开。",
        "source": "01 §2.6.1、§3（FM approved）",
    },
    {
        "id": "D-02",
        "topic": "自燃气体光学火焰侦测",
        "location": "SiH4 / Si2H6 / 100%PH3 的 GIB、VMB、VDB",
        "requirement": "柜/箱内装光学火焰传感器（optics fire sensor）；fire sensor 须 FM-3260 认可；I/O 中列 uvir 信号。",
        "source": "01 §2.6.2、I/O 表项 2/7/8/17/18",
    },
    {
        "id": "D-03",
        "topic": "BSGS 硅烷/乙硅烷吹扫盘",
        "location": "BSGS SiH4/Si2H6 purging panel",
        "requirement": "火焰侦测器配线须符合 Class 1 Division 2（缆线在箱体密封、连续气密护套）；N2 密封盘须附压力表并确保功能，具 TS 认证。",
        "source": "01 §2.4.22~2.4.24",
    },
    {
        "id": "D-04",
        "topic": "气柜排风监测与关断",
        "location": "Gas cabinet / gas mixer",
        "requirement": "排气流量监测器附现场显示与 alarm，并可触发气柜 shutdown；警报由 facility management system GIS 监控。",
        "source": "01 §2.6.1",
    },
    {
        "id": "D-05",
        "topic": "泄漏侦测与 GIS 联锁",
        "location": "全系统",
        "requirement": "Leak detection interlock with GMS 切断特气供应；所有信号 fail-safe（断气/断电/PLC 故障 → 阀位安全、流量停止、报警、手动复位）。",
        "source": "01 §Electrical and Instrument Requirements",
    },
    {
        "id": "D-06",
        "topic": "FTIR 气体侦测器配气接口",
        "location": "GMS FT-IR GD analyzer，FAB L20 / LB1 / HPM L20 GMS Room",
        "requirement": "本包含 1/4” D-Panel 与 hookup piping：CDA 1/2”→3/8” 共 L20 20 组 + LB1 16 组 + GMS Room 4 组；CDA 1/4” 维护气 10+8+2 组；GN2 1/4” 共 20+16+4 组。接口位置 5~5.5/B~R 与 GMS Room。",
        "source": "16 §5.2.3",
    },
    {
        "id": "D-07",
        "topic": "双层管压力监测点（PT→GIS）",
        "location": "BSGS→Fab/CUP 气体沟、HPM→Fab",
        "requirement": "自燃（SiH4、Si2H6、MMS）、可燃/氧化（PH2、N2O、NF3、IO2）、极易燃/剧毒/遇水反应（PH3、ClF3、TCS）采双层管 + stop spacer + PT 连 GIS。",
        "source": "01 §2.4.20、2.4.21、2.4.25",
    },
    {
        "id": "D-08",
        "topic": "Local scrubber 状态监测",
        "location": "LSC",
        "requirement": "双吸附床（NH3/HCl/SiH2Cl2 为冗余大床）与 volume indicator 提醒；GIS I/O 为 3 DI + 1 AI（pressure alarm、color change alarm）。",
        "source": "01 §2.6.3、I/O 表项 10",
    },
    {
        "id": "D-09",
        "topic": "钢瓶称重与低量报警",
        "location": "液态气体钢瓶 / BSGS",
        "requirement": "电子秤连续显示净重、报警设定可调、防水；源瓶耗尽报警并自动切换备用瓶，备用瓶近耗尽发出第二级报警。",
        "source": "01 §2.6.1",
    },
    {
        "id": "D-10",
        "topic": "侦测/监控讯号 I/O 与协议",
        "location": "Gas cabinet / VMB / GIB / BSGS / LSC",
        "requirement": "须提供 tag name、alarm classification、I/O mapping、通讯协议给 GMS/GIS 厂商；气柜 Ethernet、VMB/GIB RS-422、BSGS RS-485；SiH4/H2 等柜另含 uvir DI。",
        "source": "01 §Electrical and Instrument Requirements、I/O 表项 1~18",
    },
]

CONCERNS = [
    {
        "category": "1. 范围与界面",
        "points": [
            "GIS/GMS 本体属 others scope；本包只做连接、界面与资料提供，签约前须书面确认侦测器本体、采样管线、校正气、软件授权归谁。",
            "FTIR GD 分析仪本体由 GMS 提供，本包只含 1/4” D-Panel 与 hookup piping；GC-FID Analyzer 的 D-panel 由 GDS 提供，需避免重复报价或漏项。",
            "共同管架、GMS/Cable tray 由 common support / 其他包提供；本包须提出位置、尺寸与开孔，并纳入 5D 模型。",
        ],
    },
    {
        "category": "2. 点位与检测原理",
        "points": [
            " flammable 气柜按 UFC 配 Dual-IR/UVIR；自燃气体 GIB/VMB/VDB 配光学火焰侦测（FM-3260）；两者 fault 与 fire 信号分开。",
            "毒性/剧毒固定式侦测器本 RFP 未列明，须依 50 气体矩阵与接触限值 0.5×/1×/2× 另行补点（见 gas-leak-detector-selection.md 第 5.1 节）。",
            "双层管 PT、排气流量、吸附床色变/pressure alarm、钢瓶称重等「类侦测」信号应一并纳入 alarm 清单，避免只监控气体浓度却漏掉设备状态。",
        ],
    },
    {
        "category": "3. 报警与联锁",
        "points": [
            "所有信号 fail-safe；断电源/气源或 PLC 故障时阀位安全、停止供气、发出警报且需人工复位。",
            "具备 local/remote EMO；leak detection 与 GMS 联锁切断特气；GIS 可远程 shutdown 气柜。",
            "至少三级权限密码；一般操作、维护/紧急操作与参数变更分层授权；警报静音与复位需留痕。",
        ],
    },
    {
        "category": "4. 供电与配线",
        "points": [
            "气柜/VMB 采 24 VDC 并联供电，上下端均有 breaker；DC 电压与 fail alarm 须上 FMCS；紧急电源分两路以上 feeder，设备尽量分摊于不同 PDP。",
            "防爆区域电气设备依 CNS 3376 与 Explosion proof Area Define；Class 1 Div 2 配线须密封且连续气密护套；户外盘 IP-54、底部进线。",
            "仪表线 ≥1.25 mm²、对绞/屏蔽与 drain wire；信号线与 AC 动力线不同缆不同 tray，AC/DC 电源亦分开；控制接地与动力接地分离（绿黄线）。",
        ],
    },
    {
        "category": "5. 机械安装与环境",
        "points": [
            "F18 耐震参数优于法规：SSD=0.7、S1D=0.35、IP=1.5、近断层 NA=NV=1.0、Fpv=0.50Fph；侦测器支架/采样管固定须提出耐震计算。",
            "设备运转噪音 1 m 处 ≤85 dB；火焰侦测器须依认可的灵敏度安装且不得被遮挡。",
            "管路与线缆标示依 04 规范（中英并列、每 2.4 m/4.8 m 粘贴、危害分类色标），竣工图与 5D 模型须同步更新。",
        ],
    },
    {
        "category": "6. 校正与验收",
        "points": [
            "测试仪器的 calibration report 须于执行前两周送 TSMC 核准；所有 breaker、alarm、indicating device 与 interlock 均须做机械与电气功能测试。",
            "TSMC 未到场见证的测试无效；不符规格须免费整改重测；厂商须派 factory-trained engineer 执行启动、校正、编程、试车与训练。",
            "工厂测试报告、功能测试表、as-built 图（2 份）与 5D 竣工模型均为验收交付物。",
        ],
    },
    {
        "category": "7. 送审与品质",
        "points": [
            "送审分 8 类（图说/规格型录/计算书/计划程序/进度/QAQC/测试检验/竣工），核准前不得订购、制造或安装；偏离须列 Deviation List 并说明成本/时程影响。",
            "腐蚀性/毒性/可燃特气焊道 GDS 初验 100%；一般特气 70%、大宗气体 30~70%，侦测采样管若属本包应比照办理。",
        ],
    },
    {
        "category": "8. 运维与备品",
        "points": [
            "系统 365 天连续运转、单点故障不得停供；厂商 on-call 工作时数 2 h、非工作时数 4 h 到厂，海外专家 3 日历天。",
            "LSC 采双吸附床 + 容量指示，饱和即换；侦测器亦应建立传感器寿命、校正气、备品与到期更换台账。",
        ],
    },
]

GAPS = [
    "RFP 未给任何侦测器浓度设定值（ppm / %LEL）、STEL/TLV 依据或三级报警定义，须以现有 50 气体接触限值矩阵补充。",
    "未指定固定式侦测器厂牌、型号、量程、精度、T90 响应时间、交叉敏感、传感器寿命与校正周期。",
    "未提供侦测器布点图、区域分类图或覆盖距离准则；仅有柜内火焰侦测与双层管 PT 的点位要求。",
    "FTIR GD 只规范配气接口，分析仪规格与数据界面在 GMS 包，须跨包确认 DRE/侦测下限/通讯点表。",
    "GIS 与 GMS 名称混用，tag name / alarm classification / I/O mapping 的归口单位须单一化。",
    "未规定校正气体、标准气浓度、bump test 频率与失效判定，验收时容易被质疑「功能测试」只做到送电无误。",
]

CROSS_REF = [
    ("docs/gas-leak-detector-selection.md", "50 种气体适用性矩阵、汉威/COSMOS/霍尼韦尔机型比较、28 种毒性气体 0.5×/1×/2× 报警设定"),
    ("docs/gas-cabinet-tailgas-treatment.md", "换瓶尾气 A/B/C/N 分级；LSC 双吸附床与穿透监测可对应本 RFP 的 color change alarm"),
    ("docs/lsc-brand-selection-matrix.md", "某厂 LSC 厂牌/机型五区选型；本 RFP 的 LSC I/O 与吸附床要求可作为采购验收附件"),
    ("data/leak_detection_matrix.json", "结构化侦测器适用性矩阵，可套用本 RFP 的 alarm classification 字段"),
]


def build_json():
    return {
        "meta": META,
        "major_items": [{"name": n, "summary": s} for n, s in MAJOR_ITEMS],
        "detector_items": DETECTOR_ITEMS,
        "concerns": CONCERNS,
        "gaps_to_clarify": GAPS,
        "cross_references": [{"path": p, "use": u} for p, u in CROSS_REF],
    }


def build_md():
    L = []
    a = L.append
    a("# 某厂 GDS RFP 重点与气体侦测器主要关注事项")
    a("")
    a("> 资料来源：`GDS RFP_F18P4.zip`（15 份文件）。本文为工程经验提炼，不能取代原厂 RFP 与现场 SOP。")
    a("")
    a("## 1. 先厘清名称：GDS ≠ 气体侦测系统")
    a("")
    a("RFP 全名为 **FAB18 PHASE-4 GAS DISTRIBUTION SYSTEMS (RFP) PURCHASING SPECIFICATION**（文件号 F-GBU-06-03-920，Rev.1）。其中的 **GDS 指气体供应系统（Gas Distribution System）**，并非 Gas Detection System。")
    a("")
    a("真正的气体监控由两个系统承担：**GMS = Gas Monitor System（气体监控系统，含侦测器）**、**GIS = Gas Information System（气体信息系统）**。两者在本 RFP 多属 **others scope**，本包承包商负责的是界面、配线、信号点表与联锁响应。这是阅读该 RFP 最容易误判的地方。")
    a("")
    a("## 2. RFP 大项（8 项）")
    a("")
    a("| 项次 | 系统 | 重点摘要 |")
    a("|---|---|---|")
    for i, (name, summary) in enumerate(MAJOR_ITEMS, 1):
        a(f"| {i} | {name} | {summary} |")
    a("")
    a("## 3. 与气体侦测相关的具体条目（10 项）")
    a("")
    a("| 编号 | 主题 | 位置 | RFP 要求 | 来源 |")
    a("|---|---|---|---|---|")
    for d in DETECTOR_ITEMS:
        a(f"| {d['id']} | {d['topic']} | {d['location']} | {d['requirement']} | {d['source']} |")
    a("")
    a("### 3.1 FTIR GD 配气接口数量（最容易漏算的点位）")
    a("")
    a("| 气体 | 用途 | 位置 | 管径/接头 | A/B 侧点数 | 合计 |")
    a("|---|---|---|---|---|---|")
    a("| CDA | FTIR GD 仪表气 | FAB L20 | 1/2” → 3/8” | 10 / 10 | 20 组 |")
    a("| CDA | FTIR GD 仪表气 | FAB LB1 | 1/2” → 3/8” | 8 / 8 | 16 组 |")
    a("| CDA | FTIR GD 仪表气 | HPM L20 GMS Room | 1/2” → 3/8” | 2 / 2 | 4 组 |")
    a("| CDA | 维护用气 | FAB L20 | 1/4” → 1/4” | 5 / 5 | 10 组 |")
    a("| CDA | 维护用气 | FAB LB1 | 1/4” → 1/4” | 4 / 4 | 8 组 |")
    a("| CDA | 维护用气 | HPM L20 GMS Room | 1/4” → 1/4” | 1 / 1 | 2 组 |")
    a("| GN2 | FTIR GD 吹扫/仪表气 | FAB L20 | 1/4” → 1/4” | 10 / 10 | 20 组 |")
    a("| GN2 | FTIR GD 吹扫/仪表气 | FAB LB1 | 1/4” → 1/4” | 8 / 8 | 16 组 |")
    a("| GN2 | FTIR GD 吹扫/仪表气 | HPM L20 GMS Room | 1/4” → 1/4” | 2 / 2 | 4 组 |")
    a("")
    a("## 4. 气体侦测器主要关注事项（8 类）")
    a("")
    for c in CONCERNS:
        a(f"### {c['category']}")
        a("")
        for p in c["points"]:
            a(f"- {p}")
        a("")
    a("## 5. RFP 未写明、必须澄清的 6 项")
    a("")
    for i, g in enumerate(GAPS, 1):
        a(f"{i}. {g}")
    a("")
    a("## 6. 与本专案现有成果的对应")
    a("")
    a("| 文件 | 用法 |")
    a("|---|---|")
    for p, u in CROSS_REF:
        a(f"| `{p}` | {u} |")
    a("")
    a("## 7. 阅读范围说明")
    a("")
    a("15 份文件均已逐份解析：01 主体规范、02/03 振动与耐震、04 管路标示、05 一般电气、07 CAD/5D、08 LEED、09 共同管架（PDF 以图为主，文字仅提 GMS tray 与共同支架数量）、10 送审、11 ESH、12 品质、13 临时电源、14/15 保全、16 图说清单与 FTIR GD 配气接口（压缩包无 06 号文件）。其中 08/13/14/15 与侦测器无直接技术条款，未纳入关注事项。")
    a("")
    return "\n".join(L)


if __name__ == "__main__":
    data = build_json()
    (ROOT / "data" / "gds_rfp_detector_concerns.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (ROOT / "docs" / "gds-rfp-detector-key-concerns.md").write_text(
        build_md(), encoding="utf-8"
    )
    print("generated:", len(data["detector_items"]), "detector items,",
          len(data["concerns"]), "concern categories,",
          len(data["gaps_to_clarify"]), "gaps")
