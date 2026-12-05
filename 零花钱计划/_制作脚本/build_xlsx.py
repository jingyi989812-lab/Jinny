"""生成两个 Excel 文件：
1. 商品附带的《活动策划与复盘工作表.xlsx》（给买家用）
2. 你自己用的《销售记录表.xlsx》（记录订单、估算费用和净收入）
运行：python3 build_xlsx.py
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
PRODUCT_DIR = ROOT / "02_要卖的商品" / "_成品"
OPS_DIR = ROOT / "04_运营"

FONT = "Microsoft YaHei"
HEAD_FILL = PatternFill("solid", fgColor="1F5F5B")
HEAD_FONT = Font(name=FONT, bold=True, color="FFFFFF", size=11)
BODY_FONT = Font(name=FONT, size=10)
NOTE_FONT = Font(name=FONT, size=10, color="666666")
TITLE_FONT = Font(name=FONT, bold=True, size=14, color="1F5F5B")
INPUT_FILL = PatternFill("solid", fgColor="FFF8E1")
CALC_FILL = PatternFill("solid", fgColor="EEF5F4")
EXAMPLE_FONT = Font(name=FONT, size=10, color="8A8A8A", italic=True)
thin = Side(style="thin", color="D0D7D6")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")


def header(ws, row, titles, widths=None):
    for i, t in enumerate(titles, start=1):
        c = ws.cell(row=row, column=i, value=t)
        c.font = HEAD_FONT
        c.fill = HEAD_FILL
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        c.border = BORDER
    ws.row_dimensions[row].height = 34
    if widths:
        for i, w in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(i)].width = w


def body_cells(ws, first_row, last_row, ncols, fill=None):
    for r in range(first_row, last_row + 1):
        for c in range(1, ncols + 1):
            cell = ws.cell(row=r, column=c)
            cell.font = BODY_FONT
            cell.border = BORDER
            cell.alignment = WRAP
            if fill:
                cell.fill = fill


def title(ws, text, note=None):
    ws["A1"] = text
    ws["A1"].font = TITLE_FONT
    if note:
        ws["A2"] = note
        ws["A2"].font = NOTE_FONT


# ---------------------------------------------------------------- 买家工作表
def build_product_workbook():
    wb = Workbook()

    # 使用说明
    ws = wb.active
    ws.title = "使用说明"
    ws.column_dimensions["A"].width = 100
    lines = [
        ("活动策划与复盘工作表（小店促销文案填空包 附带）", TITLE_FONT),
        ("", BODY_FONT),
        ("这个文件有 4 个分页：", BODY_FONT),
        ("1. 活动策划表：活动开始前填，想清楚目的、优惠、预算和用哪条文案。", BODY_FONT),
        ("2. 四周内容日历：提前排好 4 个星期要发什么，到时间复制发出就好。", BODY_FONT),
        ("3. 活动复盘表：活动结束后填，白色格子手动填，浅绿色格子自动计算。", BODY_FONT),
        ("4. 模板编号速查：对照文案包里的 20 个场景编号。", BODY_FONT),
        ("", BODY_FONT),
        ("小提示：", BODY_FONT),
        ("· 灰色斜体的第一行是示例，可以直接改写或删除。", BODY_FONT),
        ("· 金额单位都是 RM，也可以改成你使用的货币。", BODY_FONT),
        ("· 「估算毛利」只扣了你填的优惠成本和其他成本，不包括房租、人工等，仅供参考。", BODY_FONT),
        ("· 可以用 Excel、WPS 或 Google 表格打开（上传到 Google Drive 后用 Google 表格打开即可）。", BODY_FONT),
    ]
    for i, (t, f) in enumerate(lines, start=1):
        ws.cell(row=i, column=1, value=t).font = f

    # 活动策划表
    ws = wb.create_sheet("活动策划表")
    title(ws, "活动策划表", "活动开始前填。一次活动一行。")
    cols = ["活动名称", "活动目的\n（拉新/回购/清库存/冲销量）", "开始日期", "结束日期", "优惠方式",
            "优惠成本上限 (RM)", "用哪条文案\n（模板编号）", "发布渠道", "发布时间", "需要准备的东西", "备注"]
    header(ws, 4, cols, [18, 18, 12, 12, 22, 14, 14, 18, 16, 22, 18])
    example = ["开店3周年限时8折", "回购", "2027-03-01", "2027-03-07", "全店8折，不能和会员价叠加",
               300, "02、20", "FB、WhatsApp 群", "3月1日 早上10点", "店里贴价格牌、更新菜单", ""]
    for i, v in enumerate(example, start=1):
        ws.cell(row=5, column=i, value=v)
    body_cells(ws, 5, 30, len(cols))
    for c in range(1, len(cols) + 1):
        ws.cell(row=5, column=c).font = EXAMPLE_FONT
    dv = DataValidation(type="list", formula1='"拉新,回购,清库存,冲销量,其他"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add("B5:B30")
    ws.freeze_panes = "A5"

    # 四周内容日历
    ws = wb.create_sheet("四周内容日历")
    title(ws, "四周内容日历", "每格写：渠道 + 模板编号 + 一句话内容。不用每天都发，一个星期 2–4 条就够。")
    days = ["", "星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
    header(ws, 4, days, [12] + [20] * 7)
    for w in range(4):
        r = 5 + w
        ws.cell(row=r, column=1, value=f"第 {w + 1} 周")
        ws.row_dimensions[r].height = 70
    body_cells(ws, 5, 8, 8)
    for w in range(4):
        ws.cell(row=5 + w, column=1).font = Font(name=FONT, bold=True, size=10)
    ws.cell(row=5, column=2, value="FB｜19 幕后日常｜早上备料").font = EXAMPLE_FONT
    ws.cell(row=5, column=5, value="WhatsApp｜05 会员日提醒").font = EXAMPLE_FONT
    ws.cell(row=5, column=7, value="小红书｜07 第一次来怎么点").font = EXAMPLE_FONT

    # 活动复盘表
    ws = wb.create_sheet("活动复盘表")
    title(ws, "活动复盘表", "白色格子手动填；浅绿色格子会自动计算。")
    cols = ["活动名称", "看到的人数\n（浏览/曝光，可不填）", "来问的人数", "成交单数", "营业额 (RM)",
            "优惠成本 (RM)", "其他成本 (RM)", "估算毛利 (RM)\n自动", "成交率\n自动",
            "平均每单 (RM)\n自动", "做得好的", "下次改进"]
    header(ws, 4, cols, [18, 14, 11, 11, 12, 12, 12, 14, 10, 13, 24, 24])
    for r in range(5, 31):
        ws.cell(row=r, column=8, value=f'=IF(E{r}="","",E{r}-F{r}-G{r})')
        ws.cell(row=r, column=9, value=f'=IF(OR(C{r}="",C{r}=0,D{r}=""),"",D{r}/C{r})')
        ws.cell(row=r, column=10, value=f'=IF(OR(D{r}="",D{r}=0,E{r}=""),"",E{r}/D{r})')
    body_cells(ws, 5, 30, len(cols))
    for r in range(5, 31):
        for c in (8, 9, 10):
            ws.cell(row=r, column=c).fill = CALC_FILL
        ws.cell(row=r, column=9).number_format = "0%"
        for c in (5, 6, 7, 8, 10):
            ws.cell(row=r, column=c).number_format = "#,##0.00"
    example = ["开店3周年限时8折", 1200, 46, 31, 1580, 260, 40]
    for i, v in enumerate(example, start=1):
        ws.cell(row=5, column=i, value=v).font = EXAMPLE_FONT
    ws.cell(row=5, column=11, value="WhatsApp 群接龙反应快").font = EXAMPLE_FONT
    ws.cell(row=5, column=12, value="小红书提早 3 天发").font = EXAMPLE_FONT
    ws.freeze_panes = "A5"

    # 模板编号速查
    ws = wb.create_sheet("模板编号速查")
    title(ws, "模板编号速查")
    header(ws, 3, ["编号", "场景", "适合什么时候用"], [8, 22, 60])
    rows = [
        ("01", "新品上市", "新品、新口味、新款到货"),
        ("02", "限时折扣", "周年、换季、库存偏多"),
        ("03", "满减 / 满送", "想提高每单金额"),
        ("04", "第二件半价 / 套餐", "推双人或家庭分量"),
        ("05", "会员日", "让熟客固定回来"),
        ("06", "老顾客回访", "熟客一段时间没来"),
        ("07", "新顾客首单", "吸引第一次来的人"),
        ("08", "顾客照片征集", "收集真实照片做宣传素材"),
        ("09", "拼单 / 团购", "适合集中生产的商品"),
        ("10", "预购 / 预订", "节日礼盒、现做、小批量"),
        ("11", "补货 / 到货通知", "热门款补货"),
        ("12", "清货 / 换季", "换季、旧款、少量瑕疵品"),
        ("13", "节日活动（通用）", "各种节日"),
        ("14", "开业 / 周年庆", "新店、开店周年"),
        ("15", "休息 / 营业时间调整", "节日休息、临时调整"),
        ("16", "价格调整说明", "成本上涨需要调价"),
        ("17", "招募体验 / 试吃试用", "新品推出前收集意见"),
        ("18", "打卡 / 照片评选", "增加互动，不需消费即可参加"),
        ("19", "幕后日常", "没有活动的日子保持热度"),
        ("20", "活动结束倒计时", "活动最后 1–2 天"),
    ]
    for i, row in enumerate(rows, start=4):
        for j, v in enumerate(row, start=1):
            ws.cell(row=i, column=j, value=v)
    body_cells(ws, 4, 3 + len(rows), 3)

    PRODUCT_DIR.mkdir(parents=True, exist_ok=True)
    out = PRODUCT_DIR / "活动策划与复盘工作表.xlsx"
    wb.save(out)
    return out


# ---------------------------------------------------------------- 你的销售记录表
PLATFORMS = [
    # 名称, 平台费率, 平台固定费(USD→RM 公式或 RM 数字), 处理费率, 处理固定费, 说明
    ("Gumroad", 0.10, "=0.5*$B$3", 0.029, "=0.3*$B$3",
     "10% + US$0.50，另加卡处理费 2.9% + US$0.30。来源：gumroad.com/help/article/66-gumroads-fees（2026-12-05 搜索摘要，未逐字打开核对）。请以后台显示为准。"),
    ("Payhip免费版+PayPal", 0.05, 0, 0.039, 2.00,
     "Payhip 免费版 5%；PayPal 马来西亚国内商业收款 3.9% + RM2.00 未能在 /my/ 官方页确认，请登录 PayPal 核实。"),
    ("Payhip免费版+Stripe", 0.05, 0, 0.03, 1.00,
     "Stripe 马来西亚本地卡 3% + RM1.00；国际卡再 +1%，需换汇再 +2%。Stripe 只接受企业（含独资经营者），可能需要 SSM 注册。"),
    ("自定义", 0, 0, 0, 0, "其他平台：把实际费率填在这一行。"),
]


def build_sales_workbook():
    wb = Workbook()

    # 设置
    ws = wb.active
    ws.title = "费率设置"
    title(ws, "费率设置（黄色格子可以改）")
    ws["A3"] = "汇率：1 USD = RM"
    ws["A3"].font = Font(name=FONT, bold=True, size=10)
    ws["B3"] = 4.20
    ws["B3"].fill = INPUT_FILL
    ws["B3"].border = BORDER
    ws["C3"] = "← 只是演算用的假设，请改成当天汇率。Gumroad 的固定费以美元计，会按这个汇率换算。"
    ws["C3"].font = NOTE_FONT
    header(ws, 5, ["平台名称", "平台费率", "平台固定费 (RM)", "支付处理费率", "支付处理固定费 (RM)", "来源与核实状态"],
           [24, 12, 16, 14, 18, 90])
    for i, (name, pr, pf, cr, cf, note) in enumerate(PLATFORMS, start=6):
        vals = [name, pr, pf, cr, cf, note]
        for j, v in enumerate(vals, start=1):
            ws.cell(row=i, column=j, value=v)
    body_cells(ws, 6, 5 + len(PLATFORMS), 6)
    for i in range(6, 6 + len(PLATFORMS)):
        for j in (2, 4):
            ws.cell(row=i, column=j).number_format = "0.0%"
            ws.cell(row=i, column=j).fill = INPUT_FILL
        for j in (3, 5):
            ws.cell(row=i, column=j).number_format = "#,##0.00"
            ws.cell(row=i, column=j).fill = INPUT_FILL
    ws["A12"] = "重要：所有费率都是 2026-12-05 查到的公开资料，可能变化。开店后以平台后台的实际扣费为准，并改上面的数字。"
    ws["A12"].font = Font(name=FONT, bold=True, size=10, color="B23B3B")
    ws["A13"] = "「估算净收入」是税前数字，没有扣马来西亚个人所得税，也没有扣银行或 PayPal 提现费。税务请自行向 LHDN 核实。"
    ws["A13"].font = NOTE_FONT
    last_platform_row = 5 + len(PLATFORMS)
    plat_range = f"费率设置!$A$6:$E${last_platform_row}"

    # 销售记录
    ws = wb.create_sheet("销售记录")
    title(ws, "销售记录", "每笔订单一行。黄色格子手动填，浅绿色格子自动算。平台从下拉菜单选。")
    cols = ["日期", "平台", "订单号", "商品", "售价 (RM)", "折扣 (RM)", "实收 (RM)\n自动",
            "平台费率\n自动", "平台固定费 (RM)\n自动", "平台费 (RM)\n自动",
            "支付处理费率\n自动", "支付固定费 (RM)\n自动", "支付处理费 (RM)\n自动",
            "退款金额 (RM)", "退款时退回的费用 (RM)\n按平台实际填", "估算净收入 (RM)\n自动", "备注"]
    header(ws, 4, cols, [12, 22, 14, 18, 11, 10, 11, 10, 13, 11, 11, 13, 13, 12, 16, 14, 22])
    first, last = 5, 204
    for r in range(first, last + 1):
        ws.cell(row=r, column=7, value=f'=IF(E{r}="","",E{r}-N(F{r}))')
        ws.cell(row=r, column=8, value=f'=IF(OR(B{r}="",E{r}=""),"",VLOOKUP(B{r},{plat_range},2,FALSE))')
        ws.cell(row=r, column=9, value=f'=IF(OR(B{r}="",E{r}=""),"",VLOOKUP(B{r},{plat_range},3,FALSE))')
        ws.cell(row=r, column=10, value=f'=IF(G{r}="","",ROUND(G{r}*H{r}+I{r},2))')
        ws.cell(row=r, column=11, value=f'=IF(OR(B{r}="",E{r}=""),"",VLOOKUP(B{r},{plat_range},4,FALSE))')
        ws.cell(row=r, column=12, value=f'=IF(OR(B{r}="",E{r}=""),"",VLOOKUP(B{r},{plat_range},5,FALSE))')
        ws.cell(row=r, column=13, value=f'=IF(G{r}="","",ROUND(G{r}*K{r}+L{r},2))')
        ws.cell(row=r, column=16, value=f'=IF(G{r}="","",ROUND(G{r}-J{r}-M{r}-N(N{r})+N(O{r}),2))')
    body_cells(ws, first, last, len(cols))
    for r in range(first, last + 1):
        for c in (1, 2, 3, 4, 5, 6, 14, 15, 17):
            ws.cell(row=r, column=c).fill = INPUT_FILL
        for c in (7, 8, 9, 10, 11, 12, 13, 16):
            ws.cell(row=r, column=c).fill = CALC_FILL
        for c in (5, 6, 7, 9, 10, 12, 13, 14, 15, 16):
            ws.cell(row=r, column=c).number_format = "#,##0.00"
        for c in (8, 11):
            ws.cell(row=r, column=c).number_format = "0.0%"
        ws.cell(row=r, column=1).number_format = "yyyy-mm-dd"
    dv = DataValidation(type="list", formula1=f"=费率设置!$A$6:$A${last_platform_row}", allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"B{first}:B{last}")
    ws.freeze_panes = "C5"

    # 月度汇总
    ws = wb.create_sheet("月度汇总")
    title(ws, "月度汇总（自动）", "第一列填每个月的 1 号，其余自动算。")
    cols = ["月份（填该月1号）", "订单数", "实收 (RM)", "平台费 (RM)", "支付处理费 (RM)", "退款 (RM)",
            "退回费用 (RM)", "估算净收入 (RM)", "备注"]
    header(ws, 4, cols, [18, 10, 13, 13, 15, 12, 13, 15, 30])
    import datetime as dt
    months = [dt.date(2026, 12, 1)] + [dt.date(2027, m, 1) for m in range(1, 13)]
    S = "销售记录!"
    for i, m in enumerate(months, start=5):
        ws.cell(row=i, column=1, value=m).number_format = "yyyy-mm"
        rng = f'{S}$A$5:$A$204,">="&A{i},{S}$A$5:$A$204,"<="&EOMONTH(A{i},0)'
        ws.cell(row=i, column=2, value=f'=COUNTIFS({rng})')
        ws.cell(row=i, column=3, value=f'=SUMIFS({S}$G$5:$G$204,{rng})')
        ws.cell(row=i, column=4, value=f'=SUMIFS({S}$J$5:$J$204,{rng})')
        ws.cell(row=i, column=5, value=f'=SUMIFS({S}$M$5:$M$204,{rng})')
        ws.cell(row=i, column=6, value=f'=SUMIFS({S}$N$5:$N$204,{rng})')
        ws.cell(row=i, column=7, value=f'=SUMIFS({S}$O$5:$O$204,{rng})')
        ws.cell(row=i, column=8, value=f'=SUMIFS({S}$P$5:$P$204,{rng})')
    end = 4 + len(months)
    ws.cell(row=end + 1, column=1, value="合计")
    for c in range(2, 9):
        L = get_column_letter(c)
        ws.cell(row=end + 1, column=c, value=f"=SUM({L}5:{L}{end})")
    body_cells(ws, 5, end + 1, len(cols))
    for r in range(5, end + 2):
        for c in range(3, 9):
            ws.cell(row=r, column=c).number_format = "#,##0.00"
            ws.cell(row=r, column=c).fill = CALC_FILL
    for c in range(1, 10):
        ws.cell(row=end + 1, column=c).font = Font(name=FONT, bold=True, size=10)
    ws.cell(row=end + 3, column=1,
            value="估算净收入是税前、未扣提现费的数字；Gumroad 的余额满 RM133 才会打款到马来西亚银行（据官方页面搜索摘要，请核实）。").font = NOTE_FONT

    # 情景计算
    ws = wb.create_sheet("情景计算")
    title(ws, "情景计算（不是预测，也不是保证）",
          "只是用来看「如果卖出 N 份，大概能剩多少」。卖 0 份是完全可能的。黄色格子可以改。")
    ws["A4"] = "售价 (RM)"
    ws["A5"] = "每月卖出份数"
    ws["A4"].font = ws["A5"].font = Font(name=FONT, bold=True, size=10)
    prices = [15, 19, 29]
    counts = [0, 3, 10]
    for j, p in enumerate(prices, start=2):
        ws.cell(row=4, column=j, value=p).fill = INPUT_FILL
    for j, n in enumerate(counts, start=2):
        ws.cell(row=5, column=j, value=n).fill = INPUT_FILL
    ws["E4"] = "← 三种售价"
    ws["E5"] = "← 三种月销量"
    ws["E4"].font = ws["E5"].font = NOTE_FONT

    header(ws, 7, ["平台", "售价 (RM)", "每单费用合计 (RM)", "每单估算净收入 (RM)", "净收入占比",
                   "月销量 = 第1种", "月销量 = 第2种", "月销量 = 第3种"],
           [24, 11, 16, 18, 11, 15, 15, 15])
    row = 8
    for pi in range(len(PLATFORMS) - 1):  # 不含"自定义"
        prow = 6 + pi
        for j, _ in enumerate(prices):
            price_ref = f"{get_column_letter(2 + j)}$4"
            ws.cell(row=row, column=1, value=f"=费率设置!$A${prow}")
            ws.cell(row=row, column=2, value=f"={price_ref}")
            ws.cell(row=row, column=3,
                    value=f"=ROUND(B{row}*费率设置!$B${prow}+费率设置!$C${prow}+B{row}*费率设置!$D${prow}+费率设置!$E${prow},2)")
            ws.cell(row=row, column=4, value=f"=B{row}-C{row}")
            ws.cell(row=row, column=5, value=f"=IF(B{row}=0,\"\",D{row}/B{row})")
            for k in range(3):
                cnt_ref = f"${get_column_letter(2 + k)}$5"
                ws.cell(row=row, column=6 + k, value=f"=ROUND(D{row}*{cnt_ref},2)")
            row += 1
    body_cells(ws, 8, row - 1, 8)
    for r in range(8, row):
        for c in (2, 3, 4, 6, 7, 8):
            ws.cell(row=r, column=c).number_format = "#,##0.00"
        ws.cell(row=r, column=5).number_format = "0%"
        for c in range(1, 9):
            ws.cell(row=r, column=c).fill = CALC_FILL
    ws.cell(row=row + 1, column=1,
            value="说明：费用按「费率设置」分页计算，未含退款、提现费、汇率差和税。Gumroad 的 MYR 显示价与实际结算可能有差异。").font = NOTE_FONT

    OPS_DIR.mkdir(parents=True, exist_ok=True)
    out = OPS_DIR / "销售记录表.xlsx"
    wb.save(out)
    return out


if __name__ == "__main__":
    print(build_product_workbook())
    print(build_sales_workbook())
