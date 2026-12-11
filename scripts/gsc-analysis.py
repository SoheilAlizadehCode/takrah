# -*- coding: utf-8 -*-
"""تحلیل خروجی GSC takrah.top — آخرین ۳ ماه (۲۰۲۶-۰۹-۲۷ تا ۲۰۲۶-۱۲-۰۹)"""
import csv, os, sys, re

XLSX_SKILL_DIR = "/home/z/my-project/skills/xlsx"
for sub in [XLSX_SKILL_DIR, os.path.join(XLSX_SKILL_DIR, "templates")]:
    if sub not in sys.path:
        sys.path.insert(0, sub)

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import LineChart, Reference
from base import (PRIMARY, PRIMARY_LIGHT, ACCENT_POSITIVE, ACCENT_NEGATIVE,
                  ACCENT_WARNING, NEUTRAL_600, HEADER_TEXT, CHART_COLORS)

SRC = "/home/z/my-project/upload/gsc-export"
OUT = "/home/z/my-project/download/takrah-gsc-analysis-3month.xlsx"

# ---------- helpers ----------
def pct(s):
    s = (s or "").strip()
    if not s.endswith("%"):
        return None
    try:
        return float(s[:-1]) / 100.0
    except ValueError:
        return None

def num(s):
    s = (s or "").strip()
    if s == "":
        return None
    try:
        return float(s)
    except ValueError:
        return None

def read_table(fn):
    rows = []
    with open(os.path.join(SRC, fn), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows

def agg(rows, key):
    """key(row) -> cluster name; returns {cluster: {clicks, impr, wpos}}"""
    out = {}
    for r in rows:
        c = key(r)
        d = out.setdefault(c, {"clicks": 0, "impr": 0, "wpos": 0.0})
        d["clicks"] += int(num(r.get("Clicks") or 0) or 0)
        d["impr"] += int(num(r.get("Impressions") or 0) or 0)
        p = num(r.get("Position"))
        if p is not None:
            d["wpos"] += p * (num(r.get("Impressions")) or 0)
    for d in out.values():
        d["ctr"] = d["clicks"] / d["impr"] if d["impr"] else 0
        d["avg_pos"] = d["wpos"] / d["impr"] if d["impr"] else None
    return out

# ---------- load ----------
chart = read_table("Chart.csv")
queries = read_table("Queries.csv")
pages = read_table("Pages.csv")
countries = read_table("Countries.csv")
devices = read_table("Devices.csv")

total_clicks = sum(int(num(r["Clicks"]) or 0) for r in chart)
total_impr = sum(int(num(r["Impressions"]) or 0) for r in chart)
total_pos = sum((num(r["Position"]) or 0) * (num(r["Impressions"]) or 0) for r in chart)
avg_pos = total_pos / total_impr if total_impr else None
days_total = len(chart)
days_zero_click = sum(1 for r in chart if num(r["Clicks"]) == 0)

# monthly
def month_of(d): return d[:7]
monthly = {}
for r in chart:
    m = month_of(r["Date"])
    d = monthly.setdefault(m, {"clicks": 0, "impr": 0, "wpos": 0.0})
    d["clicks"] += int(num(r["Clicks"]) or 0)
    d["impr"] += int(num(r["Impressions"]) or 0)
    p = num(r["Position"])
    if p is not None:
        d["wpos"] += p * (num(r["Impressions"]) or 0)
for m, d in monthly.items():
    d["ctr"] = d["clicks"] / d["impr"] if d["impr"] else 0
    d["avg_pos"] = d["wpos"] / d["impr"] if d["impr"] else None

# last 30 days vs prior 30
last30_c = sum(int(num(r["Clicks"]) or 0) for r in chart[-30:])
last30_i = sum(int(num(r["Impressions"]) or 0) for r in chart[-30:])
prev30_c = sum(int(num(r["Clicks"]) or 0) for r in chart[-60:-30])
prev30_i = sum(int(num(r["Impressions"]) or 0) for r in chart[-60:-30])

# ---------- clusters ----------
STUDENT_Q = ["شبکه", "دوازدهم", "پودمان", "تجارت الکترونیک", "کتاب نصب", "وردپرس"]
CRYPTO_Q = ["bitcoin", "crypto", "exchange", "wallet"]
TOOL_Q = ["productivity", "online tool", "market phone", "guide phone", "battery"]
AI_Q = ["هوش مصنوعی", "ایجنت", "پایتون", "فیشینگ", "chatgpt", "ai", "agent", "prompt", "digital"]

def q_cluster(q):
    ql = q.lower()
    if any(k in q for k in STUDENT_Q):
        return "دانش‌آموزی/هنرستان (فارسی)"
    if any(k in ql for k in CRYPTO_Q):
        return "رمزارز (انگلیسی)"
    if any(k in ql for k in TOOL_Q):
        return "ابزار/محصولات (انگلیسی)"
    if any(k in ql for k in AI_Q):
        return "هوش مصنوعی (فارسی/انگلیسی)"
    return "سایر"

def p_cluster(url):
    path = url.replace("https://takrah.top", "")
    slug = path.lower()
    if slug.startswith("/en"):
        return "نسخهٔ انگلیسی /en"
    if (path.startswith("/student") or "-12" in slug or "network" in slug
            or "dhcp-dns" in slug or "ecommerce-security" in slug
            or "wireless" in slug or "build-website-with-wordpress" in slug):
        return "دانش‌آموزی/هنرستان"
    if "crypto" in slug:
        return "رمزارز (فارسی)"
    if path.startswith("/category/") or path in ("/", "/about", "/contact", "/privacy", "/packages"):
        return "صفحات اصلی سایت"
    if path.startswith("/article/"):
        return "مقالات AI/درآمد (فارسی)"
    return "سایر"

qc = agg(queries, lambda r: q_cluster(r["Top queries"]))
pc = agg(pages, lambda r: p_cluster(r["Top pages"]))

# sitemap coverage
import urllib.request
sitemap = urllib.request.urlopen("https://takrah.top/sitemap.xml", timeout=30).read().decode()
sitemap_urls = re.findall(r"<loc>(.*?)</loc>", sitemap)
gsc_urls = set(r["Top pages"].strip() for r in pages)
norm = lambda u: u.rstrip("/")
missing = [u for u in sitemap_urls if norm(u) not in {norm(x) for x in gsc_urls}]

# ---------- print summary ----------
print("=" * 60)
print(f"کل ۳ ماه: کلیک={total_clicks}  ایمپرشن={total_impr}  CTR={total_clicks/total_impr*100:.2f}%  میانگین رتبه={avg_pos:.1f}")
print(f"روزهای بدون کلیک: {days_zero_click}/{days_total}  | میانگین کلیک روزانه={total_clicks/days_total:.2f}")
print(f"۳۰ روز اخیر: {last30_c} کلیک / {last30_i} ایمپرشن  | ۳۰ روز قبل: {prev30_c} کلیک / {prev30_i} ایمپرشن")
print("-" * 60)
for m, d in sorted(monthly.items()):
    print(f"{m}: کلیک={d['clicks']}  ایمپرشن={d['impr']}  رتبه={d['avg_pos'] and round(d['avg_pos'],1)}")
print("-" * 60)
print("خوشهٔ کوئری‌ها:")
for c, d in sorted(qc.items(), key=lambda x: -x[1]["impr"]):
    pos = f"{d['avg_pos']:.1f}" if d["avg_pos"] else "-"
    print(f"  {c}: کلیک={d['clicks']}  ایمپرشن={d['impr']}  CTR={d['ctr']*100:.1f}%  رتبه={pos}")
print("-" * 60)
print("خوشهٔ صفحات:")
for c, d in sorted(pc.items(), key=lambda x: -x[1]["impr"]):
    pos = f"{d['avg_pos']:.1f}" if d["avg_pos"] else "-"
    print(f"  {c}: کلیک={d['clicks']}  ایمپرشن={d['impr']}  CTR={d['ctr']*100:.1f}%  رتبه={pos}")
print("-" * 60)
student_pages_impr = pc.get("دانش‌آموزی/هنرستان", {}).get("impr", 0)
print(f"سهم ایمپرشن صفحات دانش‌آموزی از کل: {student_pages_impr/total_impr*100:.0f}%")
print(f"URLهای سایت‌مپ: {len(sitemap_urls)} | دیده‌شده در GSC: {len(sitemap_urls)-len(missing)} | بدون هیچ نمایش: {len(missing)}")
print("=" * 60)

# ---------- build xlsx ----------
FA_FONT = "Tahoma"
thin = Side(style="thin", color="D9D9D9")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)

def f(size=10, bold=False, color=None, name=FA_FONT):
    return Font(name=name, size=size, bold=bold, color=color)

wb = Workbook()
wb.properties.creator = "Z.ai"

def rtl(ws):
    ws.sheet_view.rightToLeft = True

def head_cell(ws, row, col, text):
    c = ws.cell(row=row, column=col, value=text)
    c.font = f(10, True, HEADER_TEXT)
    c.fill = PatternFill("solid", fgColor=PRIMARY)
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c.border = BORDER

def data_cell(ws, row, col, val, ridx=0, numfmt=None, bold=False, color=None):
    c = ws.cell(row=row, column=col, value=val)
    c.font = f(10, bold, color)
    c.alignment = Alignment(horizontal="right", vertical="center", wrap_text=isinstance(val, str))
    c.border = BORDER
    if numfmt:
        c.number_format = numfmt
    if ridx % 2 == 1:
        c.fill = PatternFill("solid", fgColor="F7F9FB")
    return c

# ===== Sheet 1: خلاصه و تشخیص =====
ws = wb.active
ws.title = "خلاصه و تشخیص"
rtl(ws)
ws.cell(row=1, column=1, value="تحلیل گوگل سرچ کنسول — takrah.top — سه‌ماههٔ اخیر (۱۴۰۵/۰۷/۰۵ تا ۱۴۰۵/۰۹/۱۸)").font = f(13, True, PRIMARY)
ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=8)

kpis = [
    ("کلیک از گوگل (۳ ماه)", total_clicks, "0"),
    ("نمایش در نتایج (۳ ماه)", total_impr, "0"),
    ("میانگین CTR", total_clicks / total_impr, "0.0%"),
    ("میانگین رتبه", avg_pos, "0.0"),
    ("میانگین کلیک روزانه", total_clicks / days_total, "0.00"),
    ("روزهای بدون حتی ۱ کلیک", f"{days_zero_click} از {days_total}", "@"),
]
r = 3
for i, (label, val, fmt) in enumerate(kpis):
    col = 1 + i
    lc = ws.cell(row=r, column=col, value=label)
    lc.font = f(9, False, NEUTRAL_600)
    lc.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    vc = ws.cell(row=r + 1, column=col, value=val)
    vc.font = f(16, True, PRIMARY)
    vc.alignment = Alignment(horizontal="center", vertical="center")
    vc.number_format = fmt
    vc.fill = PatternFill("solid", fgColor=PRIMARY_LIGHT)
    vc.border = BORDER
ws.row_dimensions[3].height = 30
ws.row_dimensions[4].height = 26

r = 7
ws.cell(row=r, column=1, value="تشخیص داده‌محور (چرا بازدید نداریم؟)").font = f(11, True)
r += 1
diagnosis = [
    ("۱", "کل بازدید گوگل سایت در ۹۰ روز فقط ۴۱ کلیک از ۶۸۶ نمایش است — یعنی روزی نصف کلیک. سایت گوگل را دوست ندارد چون هنوز اعتبار (Authority) ندارد؛ دامنه .top تازه و بدون بک‌لینک است و در دورهٔ سندباکس است.", ""),
    ("۲", "تنها بخشی که واقعاً رنک می‌کند مقالات کتاب‌درسی هنرستان است: «نصب و نگهداری تجهیزات شبکه دوازدهم» رتبهٔ ۳ تا ۱۶ با ۲۴۸ نمایش — ۳۶٪ کل نمایش سایت. این همان «نصف بازدید دانش‌آموزی» است؛ چون فقط این محتوا رقیب ندارد.", ""),
    ("۳", "مقالات AI و درآمد فارسی رتبه‌های ۲۰ تا ۹۰ می‌گیرند؛ در کل ۳ ماه روی همهٔ کوئری‌های هوش مصنوعی فقط ~۱۵ نمایش — عملاً در هیچ صفحهٔ نتایجی دیده نمی‌شوند.", ""),
    ("۴", "نسخهٔ انگلیسی /en بیشتر از کل فارسی کلیک می‌گیرد: ۲۰ کلیک از آمریکا برای کوئری‌های رمزارز (۱۲۸ نمایش). یعنی محتوای انگلیسی و کوئری‌های «ایرانی» انگلیسی‌زبان، موتور ترافیک فعلی است.", ""),
    ("۵", "تکنیکال سایت سالم است: robots.txt باز، سایت‌مپ ۱۳۳ آدرس، عنوان/توضیحات/canonical درست، index,follow. پس مشکل «جریمه» یا «بلوک» نیست؛ مشکل اعتبار دامنه و رقابت سنگین است.", ""),
    ("۶", f"{len(missing)} آدرس از ۱۳۳ آدرس سایت‌مپ در ۳ ماه حتی یک نمایش هم نگرفته‌اند — گوگل یا ایندکس‌شان نکرده یا رتبه‌ای ندارند.", ""),
]
for num_, txt, _ in diagnosis:
    c1 = ws.cell(row=r, column=1, value=num_)
    c1.font = f(10, True, ACCENT_NEGATIVE)
    c1.alignment = Alignment(horizontal="center", vertical="center")
    c2 = ws.cell(row=r, column=2, value=txt)
    c2.font = f(10)
    c2.alignment = Alignment(horizontal="right", vertical="center", wrap_text=True)
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=8)
    ws.row_dimensions[r].height = 42
    r += 1

r += 1
ws.cell(row=r, column=1, value="نقشهٔ عمل (به ترتیب اولویت)").font = f(11, True)
r += 1
actions = [
    ("اولویت ۱", "محتوای هنرستان را چند برابر کن — تنها موتور رنک اثبات‌شدهٔ سایت: پودمان‌های شبکهٔ پایهٔ دهم و یازدهم، نمونه سؤال، خلاصهٔ کتاب، نکات امتحانی. کلمه‌های کلیدی که هیچ سایتی جدی رویشان کار نکرده.", ACCENT_POSITIVE),
    ("اولویت ۲", "لینک‌سازی داخلی: در هر مقالهٔ هنرستان ۲-۳ لینک به مقالات AI/درآمد بگذار («قدم بعدی بعد از دیپلم»...). تنها ترافیکی که داری از این صفحات می‌آید و الان هدر می‌رود.", ACCENT_POSITIVE),
    ("اولویت ۳", "مقالات AI فارسی را روی کلمات دم‌بلند کم‌رقابت بزن نه کلمات گرم: «ساخت عکس با AI برای فروشگاه اینستاگرامی» به‌جای «ساخت عکس با هوش مصنوعی».", ACCENT_POSITIVE),
    ("اولویت ۴", "نسخهٔ انگلیسی را کم‌پد نکن — همین الان بیشترین کلیک را می‌گیرد؛ برای کوئری‌های ایرانی انگلیسی‌زبان (crypto، productivity) ماهی ۲ مقاله اضافه کن.", ACCENT_POSITIVE),
    ("اولویت ۵", "hreflang بین فارسی و انگلیسی + بک‌لینک‌سازی اولیه (دایرکتوری‌های ایرانی، معرفی در فروم‌ها و گیت‌هاب).", ACCENT_POSITIVE),
    ("اولویت ۶", "در همان صفحهٔ Performance سرچ کنسول، تب Pages → export بگیر و بفرست تا وضعیت ایندکس تک‌تک صفحات را دقیق ببینیم (این فایل فقط ترافیک را نشان می‌دهد نه ایندکس را).", ACCENT_WARNING),
]
for label, txt, clr in actions:
    c1 = ws.cell(row=r, column=1, value=label)
    c1.font = f(10, True, clr)
    c1.alignment = Alignment(horizontal="center", vertical="center")
    c2 = ws.cell(row=r, column=2, value=txt)
    c2.font = f(10)
    c2.alignment = Alignment(horizontal="right", vertical="center", wrap_text=True)
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=8)
    ws.row_dimensions[r].height = 42
    r += 1

widths = [10, 22, 14, 14, 12, 14, 14, 14]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w

# ===== Sheet 2: روند ماهانه و روزانه =====
ws2 = wb.create_sheet("روند ماهانه")
rtl(ws2)
ws2.cell(row=1, column=1, value="روند ماهانهٔ کلیک و نمایش").font = f(12, True, PRIMARY)
r = 3
for i, h in enumerate(["ماه", "کلیک", "نمایش", "CTR", "میانگین رتبه"], 1):
    head_cell(ws2, r, i, h)
for ridx, (m, d) in enumerate(sorted(monthly.items())):
    r += 1
    data_cell(ws2, r, 1, m, ridx)
    data_cell(ws2, r, 2, d["clicks"], ridx, "0")
    data_cell(ws2, r, 3, d["impr"], ridx, "0")
    data_cell(ws2, r, 4, d["ctr"], ridx, "0.0%")
    data_cell(ws2, r, 5, d["avg_pos"], ridx, "0.0")
r += 1
tot_row = r
data_cell(ws2, r, 1, "جمع کل", ridx + 1, bold=True)
data_cell(ws2, r, 2, total_clicks, ridx + 1, "0", bold=True)
data_cell(ws2, r, 3, total_impr, ridx + 1, "0", bold=True)
data_cell(ws2, r, 4, total_clicks / total_impr, ridx + 1, "0.0%", bold=True)
data_cell(ws2, r, 5, avg_pos, ridx + 1, "0.0", bold=True)

ch = LineChart()
ch.style = 10
ch.title = "نمایش در گوگل به تفکیک ماه"
data = Reference(ws2, min_col=3, min_row=3, max_row=3 + len(monthly))
cats = Reference(ws2, min_col=1, min_row=4, max_row=3 + len(monthly))
ch.add_data(data, titles_from_data=True)
ch.set_categories(cats)
from openpyxl.chart import Series
s = ch.series[0]
s.graphicalProperties.line.solidFill = CHART_COLORS[0]
s.graphicalProperties.line.width = 28000
ch.height = 8
ch.width = 16
ch.legend = None
ws2.add_chart(ch, "G3")

for i, w in enumerate([14, 10, 10, 10, 13], 1):
    ws2.column_dimensions[get_column_letter(i)].width = w

# ===== Sheet 3: کوئری‌ها =====
ws3 = wb.create_sheet("کوئری‌ها")
rtl(ws3)
ws3.cell(row=1, column=1, value="همهٔ کوئری‌ها با خوشه‌بندی موضوعی").font = f(12, True, PRIMARY)
r = 3
for i, h in enumerate(["کوئری", "خوشه", "کلیک", "نمایش", "CTR", "رتبه"], 1):
    head_cell(ws3, r, i, h)
for ridx, row in enumerate(queries):
    r += 1
    q = row["Top queries"]
    cl = q_cluster(q)
    data_cell(ws3, r, 1, q, ridx)
    data_cell(ws3, r, 2, cl, ridx)
    data_cell(ws3, r, 3, int(num(row["Clicks"]) or 0), ridx, "0")
    data_cell(ws3, r, 4, int(num(row["Impressions"]) or 0), ridx, "0")
    data_cell(ws3, r, 5, pct(row["CTR"]), ridx, "0.0%")
    data_cell(ws3, r, 6, num(row["Position"]), ridx, "0.0")
for i, w in enumerate([46, 22, 8, 9, 8, 8], 1):
    ws3.column_dimensions[get_column_letter(i)].width = w
ws3.freeze_panes = "A4"

# ===== Sheet 4: صفحات =====
ws4 = wb.create_sheet("صفحات")
rtl(ws4)
ws4.cell(row=1, column=1, value="همهٔ صفحات با خوشه‌بندی").font = f(12, True, PRIMARY)
r = 3
for i, h in enumerate(["صفحه", "خوشه", "کلیک", "نمایش", "CTR", "رتبه"], 1):
    head_cell(ws4, r, i, h)
for ridx, row in enumerate(pages):
    r += 1
    url = row["Top pages"]
    path = url.replace("https://takrah.top", "") or "/"
    cl = p_cluster(url)
    data_cell(ws4, r, 1, path, ridx)
    data_cell(ws4, r, 2, cl, ridx)
    data_cell(ws4, r, 3, int(num(row["Clicks"]) or 0), ridx, "0")
    data_cell(ws4, r, 4, int(num(row["Impressions"]) or 0), ridx, "0")
    data_cell(ws4, r, 5, pct(row["CTR"]), ridx, "0.0%")
    data_cell(ws4, r, 6, num(row["Position"]), ridx, "0.0")
for i, w in enumerate([46, 22, 8, 9, 8, 8], 1):
    ws4.column_dimensions[get_column_letter(i)].width = w
ws4.freeze_panes = "A4"

# ===== Sheet 5: خوشه‌ها =====
ws5 = wb.create_sheet("خوشه‌ها (جمع‌بندی)")
rtl(ws5)
ws5.cell(row=1, column=1, value="ترافیک به تفکیک موضوع — از روی صفحات").font = f(12, True, PRIMARY)
r = 3
for i, h in enumerate(["خوشه", "کلیک", "نمایش", "CTR", "میانگین رتبه", "سهم از نمایش"], 1):
    head_cell(ws5, r, i, h)
ridx = -1
for c, d in sorted(pc.items(), key=lambda x: -x[1]["impr"]):
    ridx += 1
    r += 1
    data_cell(ws5, r, 1, c, ridx)
    data_cell(ws5, r, 2, d["clicks"], ridx, "0")
    data_cell(ws5, r, 3, d["impr"], ridx, "0")
    data_cell(ws5, r, 4, d["ctr"], ridx, "0.0%")
    data_cell(ws5, r, 5, d["avg_pos"], ridx, "0.0")
    data_cell(ws5, r, 6, d["impr"] / total_impr, ridx, "0%")

r += 2
ws5.cell(row=r, column=1, value="ترافیک به تفکیک موضوع — از روی کوئری‌ها").font = f(12, True, PRIMARY)
r += 1
for i, h in enumerate(["خوشه", "کلیک", "نمایش", "CTR", "میانگین رتبه", "سهم از نمایش"], 1):
    head_cell(ws5, r, i, h)
for c, d in sorted(qc.items(), key=lambda x: -x[1]["impr"]):
    ridx += 1
    r += 1
    data_cell(ws5, r, 1, c, ridx)
    data_cell(ws5, r, 2, d["clicks"], ridx, "0")
    data_cell(ws5, r, 3, d["impr"], ridx, "0")
    data_cell(ws5, r, 4, d["ctr"], ridx, "0.0%")
    data_cell(ws5, r, 5, d["avg_pos"], ridx, "0.0")
    data_cell(ws5, r, 6, d["impr"] / total_impr, ridx, "0%")

r += 2
ws5.cell(row=r, column=1, value="کشورهای اصلی").font = f(12, True, PRIMARY)
r += 1
for i, h in enumerate(["کشور", "کلیک", "نمایش", "CTR", "میانگین رتبه"], 1):
    head_cell(ws5, r, i, h)
for c_row in countries[:8]:
    ridx += 1
    r += 1
    data_cell(ws5, r, 1, c_row["Country"], ridx)
    data_cell(ws5, r, 2, int(num(c_row["Clicks"]) or 0), ridx, "0")
    data_cell(ws5, r, 3, int(num(c_row["Impressions"]) or 0), ridx, "0")
    data_cell(ws5, r, 4, pct(c_row["CTR"]), ridx, "0.0%")
    data_cell(ws5, r, 5, num(c_row["Position"]), ridx, "0.0")
for i, w in enumerate([26, 9, 9, 9, 13, 13], 1):
    ws5.column_dimensions[get_column_letter(i)].width = w

wb.save(OUT)
print("SAVED:", OUT)
