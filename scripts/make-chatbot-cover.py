#!/usr/bin/env python3
"""کاور مقالهٔ «بهترین چت‌بات‌های فارسی‌فهم» — 1344x768 با عنوان فارسی (raqm)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1344, 768
FONT = "/home/z/my-project/scripts/fonts/Vazirmatn-Bold.ttf"
OUT = "/home/z/my-project/public/images/covers/best-persian-ai-chatbots.png"

TITLE = "بهترین چت‌بات‌های فارسی‌فهم"
SUB = "مقایسهٔ واقعی برای انتخاب درست"
BRAND = "تک‌راه | takrah.top"

# ── پس‌زمینه: گرادیان مورب تیرهٔ teal → indigo ──
c1 = (13, 71, 90)     # teal تیره
c2 = (49, 46, 110)    # indigo
img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    row = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=row)

# ── حباب‌های چت شیشه‌ای در پس‌زمینه ──
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
bubbles = [
    (950, 120, 300, 110, 60),   # x, y, w, h, alpha
    (1050, 280, 220, 90, 40),
    (820, 470, 340, 130, 34),
    (1100, 600, 180, 80, 28),
    (60, 560, 240, 100, 26),
]
for bx, by, bw, bh, a in bubbles:
    od.rounded_rectangle([bx, by, bx + bw, by + bh], radius=34, fill=(255, 255, 255, a))
# سه نقطهٔ «در حال تایپ» داخل بزرگ‌ترین حباب
for i in range(3):
    cx, cy, r = 1100 + i * 46, 175, 14
    od.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 130))
overlay = overlay.filter(ImageFilter.GaussianBlur(1))
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
d = ImageDraw.Draw(img)

RTL = dict(direction="rtl", language="fa")
title_font = ImageFont.truetype(FONT, 64)
sub_font = ImageFont.truetype(FONT, 34)
brand_font = ImageFont.truetype(FONT, 26)

tb = d.textbbox((0, 0), TITLE, font=title_font, **RTL)
tw, th = tb[2] - tb[0], tb[3] - tb[1]
sb = d.textbbox((0, 0), SUB, font=sub_font, **RTL)
sw, sh = sb[2] - sb[0], sb[3] - sb[1]
bb = d.textbbox((0, 0), BRAND, font=brand_font, **RTL)
bw, bh = bb[2] - bb[0], bb[3] - bb[1]

# قرص شیشه‌ای بالا-راست (سمت شروع متن فارسی)
pad_x, pad_y, gap = 40, 24, 10
pill_w = max(tw, sw) + pad_x * 2
pill_h = th + sh + gap + pad_y * 2
px, py = W - pill_w - 60, 70
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.rounded_rectangle([px, py, px + pill_w, py + pill_h], radius=30, fill=(255, 255, 255, 220),
                     outline=(90, 200, 210, 110), width=2)
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img)

tc = (16, 74, 94, 255)
tx = px + (pill_w - tw) // 2 - tb[0]
ty = py + pad_y - tb[1]
d.text((tx, ty), TITLE, font=title_font, fill=tc, **RTL)
sx = px + (pill_w - sw) // 2 - sb[0]
sy = py + pad_y + th + gap - sb[1]
d.text((sx, sy), SUB, font=sub_font, fill=(70, 120, 140, 255), **RTL)

# برند پایین-چپ
bx, by = 60, H - 90
brand_bg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(brand_bg)
bd.rounded_rectangle([bx - 20, by - 14, bx + bw + 20, by + bh + 14], radius=18,
                     fill=(255, 255, 255, 205))
img = Image.alpha_composite(img.convert("RGBA"), brand_bg).convert("RGB")
d = ImageDraw.Draw(img)
d.text((bx, by), BRAND, font=brand_font, fill=(16, 74, 94, 255), **RTL)

img.save(OUT, "PNG")
print("saved", OUT, img.size)
