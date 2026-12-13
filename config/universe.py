from dataclasses import dataclass, field


@dataclass(frozen=True)
class Holding:
    ticker: str
    name: str
    sector: str
    tags: tuple = field(default_factory=tuple)
    note: str = ""


ETF = "ETF"
BANK = "Banks"
FIN = "Insurance & Brokers"
ENERGY = "Energy & Utilities"
INFRA = "Infrastructure & Materials"
CONSUMER = "Consumer & Staples"
TECH = "Technology & Industrials"

HUJIN = "huijin"
CSF = "csf"
ADIA = "adia"
QFII = "qfii"

NDX100 = [
    Holding("588000.SS", "华夏上证科创板50ETF", ETF),
    Holding("159915.SZ", "创业板ETF", ETF),
    Holding("510050.SS", "上证50ETF", ETF),
    Holding("510500.SS", "中证500ETF", ETF),
    Holding("510300.SS", "沪深300ETF", ETF),
    Holding("512890.SS", "多元化ETF", ETF),
    Holding("601939.SS", "建设银行", BANK, (HUJIN,)),
    Holding("601988.SS", "中国银行", BANK, (HUJIN,)),
    Holding("601288.SS", "农业银行", BANK, (HUJIN,)),
    Holding("601398.SS", "工商银行", BANK, (HUJIN,)),
    Holding("601328.SS", "交通银行", BANK, (HUJIN,)),
    Holding("601998.SS", "中信银行", BANK, (HUJIN,)),
    Holding("600036.SS", "招商银行", BANK, (HUJIN,)),
    Holding("601166.SS", "兴业银行", BANK, (HUJIN,)),
    Holding("600000.SS", "浦发银行", BANK, (HUJIN,)),
    Holding("000001.SZ", "平安银行", BANK, (HUJIN,)),
    Holding("600015.SS", "华夏银行", BANK, (HUJIN,)),
    Holding("002142.SZ", "宁波银行", BANK, (HUJIN,)),
    Holding("601336.SS", "新华保险", FIN, (HUJIN,)),
    Holding("601318.SS", "中国平安", FIN, (HUJIN,)),
    Holding("601319.SS", "中国人保", FIN, (HUJIN,)),
    Holding("601628.SS", "中国人寿", FIN, (HUJIN,)),
    Holding("601995.SS", "中金公司", FIN, (HUJIN,)),
    Holding("601066.SS", "中信建投", FIN, (HUJIN,)),
    Holding("000166.SZ", "申万宏源", FIN, (HUJIN,)),
    Holding("600030.SS", "中信证券", FIN, (HUJIN,)),
    Holding("600958.SS", "东方证券", FIN, (HUJIN,)),
    Holding("601901.SS", "方正证券", FIN, (HUJIN,)),
    Holding("601088.SS", "中国神华", ENERGY, (HUJIN, CSF)),
    Holding("601857.SS", "中国石油", ENERGY, (HUJIN, CSF)),
    Holding("600028.SS", "中国石化", ENERGY, (HUJIN, CSF)),
    Holding("600938.SS", "中国海油", ENERGY, (HUJIN, CSF)),
    Holding("600900.SS", "长江电力", ENERGY, (HUJIN, CSF)),
    Holding("601985.SS", "中国核电", ENERGY, (HUJIN, CSF)),
    Holding("601868.SS", "中国能建", ENERGY, (HUJIN,)),
    Holding("600011.SS", "华能国际", ENERGY, (HUJIN,)),
    Holding("600863.SS", "华能蒙电", ENERGY, (HUJIN,)),
    Holding("600795.SS", "国电电力", ENERGY, (HUJIN,)),
    Holding("601668.SS", "中国建筑", INFRA, (HUJIN, CSF)),
    Holding("601390.SS", "中国中铁", INFRA, (HUJIN, CSF)),
    Holding("601186.SS", "中国铁建", INFRA, (HUJIN, CSF)),
    Holding("601766.SS", "中国中车", INFRA, (HUJIN, CSF)),
    Holding("601800.SS", "中国交建", INFRA, (HUJIN, CSF)),
    Holding("600585.SS", "海螺水泥", INFRA, (CSF,)),
    Holding("600519.SS", "贵州茅台", CONSUMER),
    Holding("000858.SZ", "五粮液", CONSUMER),
    Holding("000333.SZ", "美的集团", CONSUMER),
    Holding("000651.SZ", "格力电器", CONSUMER),
    Holding("600690.SS", "海尔智家", CONSUMER),
    Holding("000895.SZ", "双汇发展", CONSUMER),
    Holding("601888.SS", "中国中免", CONSUMER),
    Holding("600031.SS", "三一重工", TECH),
    Holding("002475.SZ", "立讯精密", TECH),
    Holding("002371.SZ", "北方华创", TECH),
    Holding("600406.SS", "国电南瑞", TECH),
    Holding("300760.SZ", "迈瑞医疗", TECH),
    Holding("002594.SZ", "比亚迪", TECH),
    Holding("600176.SS", "中国巨石", INFRA),
    Holding("600050.SS", "中国联通", TECH),
    Holding("600941.SS", "中国移动", TECH),
    Holding("601012.SS", "隆基绿能", TECH),
    Holding("300750.SZ", "宁德时代", TECH),
    Holding("000063.SZ", "中兴通讯", TECH),
    Holding("600522.SS", "中天科技", TECH),
    Holding("600104.SS", "上汽集团", TECH),
    Holding("600026.SS", "中远海能", ENERGY),
    Holding("601899.SS", "紫金矿业", INFRA, (ADIA,)),
    Holding("300033.SZ", "同花顺", TECH, (ADIA,)),
    Holding("002311.SZ", "海大集团", CONSUMER, (ADIA,)),
    Holding("600885.SS", "宏发股份", TECH, (ADIA,)),
    Holding("601100.SS", "恒立液压", TECH, (ADIA, QFII)),
    Holding("002270.SZ", "华明装备", TECH, (QFII,)),
    Holding("688188.SS", "柏楚电子", TECH, (QFII,)),
    Holding("603605.SS", "珀莱雅", CONSUMER, (QFII,)),
    Holding("002028.SZ", "思源电气", TECH, (QFII,)),
    Holding("600309.SS", "万华化学", INFRA),
    Holding("002602.SZ", "世纪华通", TECH),
    Holding("600233.SS", "圆通速递", TECH),
    Holding("002056.SZ", "横店东磁", TECH),
    Holding("600809.SS", "山西汾酒", CONSUMER),
    Holding("688469.SS", "芯联集成", TECH),
    Holding("002156.SZ", "通富微电", TECH),
    Holding("688825.SS", "长鑫科技", TECH),
    Holding("002126.SZ", "银轮股份", TECH),
    Holding("300751.SZ", "迈为股份", TECH),
    Holding("300893.SZ", "松原安全", TECH),
    Holding("300910.SZ", "瑞丰新材", INFRA),
    Holding("000534.SZ", "万泽股份", INFRA),
    Holding("603606.SS", "东方电缆", TECH),
    Holding("603379.SS", "三美股份", INFRA),
    Holding("002597.SZ", "金禾实业", INFRA),
    Holding("600361.SS", "创新新材", INFRA),
    Holding(
        "601816.SS",
        "紫金矿业(待核验)",
        INFRA,
        note="ticker conflicts with 601899.SS name; verify before use",
    ),
]


def tickers() -> list[str]:
    return [h.ticker for h in NDX100]


def by_ticker(ticker: str) -> Holding | None:
    for h in NDX100:
        if h.ticker == ticker:
            return h
    return None
