#!/usr/bin/env python3
"""ویدیو ریلز تک‌راه — اسلایدهای عمودی 1080x1920 با متن فارسی + مونتاژ ffmpeg.
موضوع: ساخت عکس با هوش مصنوعی رایگان (مقالهٔ روز دوم اسپرینت)."""
import os
import subprocess

from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1280
FONT_BOLD = "/home/z/my-project/scripts/fonts/Vazirmatn-Bold.ttf"
FONT_REG = "/home/z/my-project/scripts/fonts/Vazirmatn-Regular.ttf"
WORK = "/home/z/my-project/scripts/video-work"
OUT = "/home/z/my-project/download/takrah-reel-ai-image-tools.mp4"
FPS = 30
SEC = 4.0  # ثانیه برای هر اسلاید

RTL = dict(direction="rtl", language="fa")
os.makedirs(WORK, exist_ok=True)

# پالت‌های متناوب (بالا، پایین)
PALETTES = [
    ((15, 76, 96), (28, 44, 104)),    # teal → indigo
    ((60, 16, 96), (128, 26, 96)),    # purple → magenta
    ((10, 62, 78), (16, 84, 92)),     # deep teal
    ((46, 16, 92), (120, 24, 96)),
    ((15, 76, 96), (28, 44, 104)),
    ((60, 16, 96), (128, 26, 96)),
    ((12, 58, 84), (8, 40, 70)),      # برند پایانی
]

SLIDES = [
    {
        "tag": "تک‌راه | آموزش هوش مصنوعی",
        "title": "با یک جمله فارسی، عکس حرفه‌ای بساز!",
        "body": "بدون پول، بدون کارت بانکی، بدون دانش طراحی",
        "accent": "۷ ابزار رایگان + ترفند طلایی",
    },
    {
        "tag": "۷ ابزار رایگان تولید تصویر",
        "title": "کدام ابزار برای کدام کار؟",
        "body": "Bing Image Creator — ساده‌ترین شروع\nGemini — پرامپت فارسی\nIdeogram — متن انگلیسی داخل عکس\nLeonardo — سبک‌های هنری\nFirefly — خروجی تمیز تجاری\nCanva + ChatGPT — در دسترس",
        "accent": "",
    },
    {
        "tag": "ترفند طلایی",
        "title": "ایده را فارسی بگو،\nپرامپت انگلیسی بگیر",
        "body": "ایده‌ات را برای ChatGPT بنویس و ازش بخواه یک پرامپت حرفه‌ای انگلیسی برای تولید تصویر بسازد — کیفیت عکس‌ها محسوس بالا می‌رود.",
        "accent": "",
    },
    {
        "tag": "دام اصلی تازه‌کارها",
        "title": "متن فارسی را\nنگذار داخل ابزار!",
        "body": "ابزارهای تصویر در حروف فارسی ضعیف‌اند. عکس را بدون متن بساز، جای نوشته بگذار، بعد در Canva یا ویرایشگر گوشی متن فارسی را اضافه کن.",
        "accent": "",
    },
    {
        "tag": "کجا استفاده کنی؟",
        "title": "ایده‌های واقعی",
        "body": "پست و استوری اینستاگرام بدون کپی‌رایت\nکاور مقاله و وبلاگ\nاسلاید ارائه و جزوهٔ درسی\nپیش‌نمایش محصول فروش آنلاین",
        "accent": "",
    },
    {
        "tag": "خط قرمز",
        "title": "فریب نده، جعل نکن",
        "body": "از این ابزارها برای تصویر آدم‌های واقعی، برندها یا هر چیزی که قابل سوءاستفاده باشد استفاده نکن. تولید تصویر ابزار خلاقیت است، نه جعل.",
        "accent": "",
    },
    {
        "tag": "تک‌راه | takrah.top",
        "title": "مقالهٔ کامل + جزئیات هر ابزار",
        "body": "لینک در کپشن همین ویدیو\nهر روز یک آموزش جدید در کانال تک‌راه",
        "accent": "t.me/takrahTop",
    },
]

f_tag = ImageFont.truetype(FONT_REG, 30)
f_title = ImageFont.truetype(FONT_BOLD, 62)
f_body = ImageFont.truetype(FONT_REG, 37)
f_small = ImageFont.truetype(FONT_REG, 30)
f_accent = ImageFont.truetype(FONT_BOLD, 42)
f_num = ImageFont.truetype(FONT_BOLD, 26)


def wrap(draw, text, font, max_w):
    """شکستن متن فارسی به خطوط با عرض مشخص."""
    lines = []
    for raw in text.split("\n"):
        words, cur = raw.split(), ""
        for w_ in words:
            cand = (cur + " " + w_).strip()
            if draw.textlength(cand, font=font, **RTL) <= max_w:
                cur = cand
            else:
                if cur:
                    lines.append(cur)
                cur = w_
        if cur:
            lines.append(cur)
    return lines


def draw_centered(draw, text, font, cy, fill, max_w=600, gap=13):
    lines = wrap(draw, text, font, max_w)
    heights = [draw.textbbox((0, 0), ln, font=font, **RTL)[3] - draw.textbbox((0, 0), ln, font=font, **RTL)[1] for ln in lines]
    total = sum(heights) + gap * (len(lines) - 1)
    y = cy - total / 2
    for ln, h_ in zip(lines, heights):
        bb = draw.textbbox((0, 0), ln, font=font, **RTL)
        w_ = bb[2] - bb[0]
        x = (W - w_) / 2 - bb[0]
        draw.text((x, y - bb[1]), ln, font=font, fill=fill, **RTL)
        y += h_ + gap
    return total


def render(idx, s):
    c1, c2 = PALETTES[idx % len(PALETTES)]
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))

    # هالهٔ نور ملایم بالا
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W // 2 - 420, -260, W // 2 + 420, 220], fill=(255, 255, 255, 26))
    img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
    d = ImageDraw.Draw(img)

    # قرص برند بالا
    bb = d.textbbox((0, 0), s["tag"], font=f_tag, **RTL)
    tw = bb[2] - bb[0]
    th = bb[3] - bb[1]
    px, py = (W - tw - 56) / 2, 92
    d.rounded_rectangle([px, py, px + tw + 56, py + th + 34], radius=22, fill=(255, 255, 255, 235),
                        outline=(255, 255, 255, 120), width=2)
    d.text(((W - tw) / 2 - bb[0], py + 17 - bb[1]), s["tag"], font=f_tag, fill=c2, **RTL)

    # نوار اکسنت
    d.rounded_rectangle([W / 2 - 44, 286, W / 2 + 44, 300], radius=7, fill=(255, 255, 255, 210))

    # عنوان
    draw_centered(d, s["title"], f_title, 480, (255, 255, 255, 255), max_w=620)

    # بدنه — کارت شیشه‌ای (لنگر پایین، بالای نقطه‌ها)
    body_lines = wrap(d, s["body"], f_body, 600)
    line_h = 58 if len(body_lines) > 4 else 62
    bh = len(body_lines) * line_h + 56
    card_top = 1140 - bh
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([58, card_top, W - 58, card_top + bh], radius=28, fill=(255, 255, 255, 52),
                         outline=(255, 255, 255, 90), width=2)
    img = Image.alpha_composite(img.convert("RGBA"), card).convert("RGB")
    d = ImageDraw.Draw(img)
    cy = card_top + bh / 2 + 3
    draw_centered(d, s["body"], f_body, cy, (238, 246, 252, 255), max_w=590, gap=10)

    # اکسنت (اختیاری) — بالای کارت
    if s["accent"]:
        draw_centered(d, s["accent"], f_accent, card_top - 80, (255, 214, 120, 255), max_w=620)

    # شمارهٔ اسلاید + نقطه‌ها پایین
    for i in range(len(SLIDES)):
        cx = W / 2 + (len(SLIDES) - 1) * 24 / 2 - i * 48
        r = 9
        color = (255, 255, 255, 240) if i == idx else (255, 255, 255, 90)
        d.ellipse([cx - r, 1180 - r, cx + r, 1180 + r], fill=color)

    path = f"{WORK}/slide{idx + 1}.png"
    img.save(path)
    return path


paths = [render(i, s) for i, s in enumerate(SLIDES)]
print("slides:", len(paths))

# ── مونتاژ ffmpeg: زوم آرام روی هر اسلاید + کنکت ──
frames = int(SEC * FPS)
parts = []
for i, p in enumerate(paths):
    part = f"{WORK}/part{i + 1}.mp4"
    zoom = "min(1.001+0.00055*on,1.09)"
    vf = (
        f"zoompan=z='{zoom}':d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=720x1280:fps={FPS},"
        f"format=yuv420p"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-loop", "1", "-i", p, "-vf", vf, "-frames:v", str(frames),
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-an", part],
        check=True, capture_output=True,
    )
    parts.append(part)

lst = f"{WORK}/list.txt"
with open(lst, "w") as f:
    for p in parts:
        f.write(f"file '{p}'\n")

subprocess.run(
    ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
     "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-movflags", "+faststart",
     "-an", OUT],
    check=True, capture_output=True,
)

size = os.path.getsize(OUT)
print("saved", OUT, f"{size/1024/1024:.1f} MB")
