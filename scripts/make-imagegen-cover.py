#!/usr/bin/env python3
"""کاور مقالهٔ «ساخت عکس با هوش مصنوعی رایگان» — 1344x768."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1344, 768
FONT = "/home/z/my-project/scripts/fonts/Vazirmatn-Bold.ttf"
OUT = "/home/z/my-project/public/images/covers/ai-image-generation-free.png"

TITLE = "ساخت عکس با هوش مصنوعی رایگان"
SUB = "۷ ابزار بدون نیاز به کارت بانکی"
BRAND = "تک‌راه | takrah.top"

# پس‌زمینه: بنفش → سرخابی تیره
c1 = (46, 16, 92)
c2 = (120, 24, 96)
img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    row = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=row)

# قاب‌های عکس شیشه‌ای پراکنده
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
frames = [
    (900, 110, 320, 240, 55),
    (1080, 380, 200, 150, 40),
    (830, 460, 260, 190, 34),
    (70, 540, 230, 170, 26),
    (180, 100, 160, 120, 22),
]
for fx, fy, fw, fh, a in frames:
    od.rounded_rectangle([fx, fy, fx + fw, fy + fh], radius=26, fill=(255, 255, 255, a))
    od.ellipse([fx + fw // 2 - 16, fy + 34, fx + fw // 2 + 16, fy + 66], fill=(255, 255, 255, 70))
    od.ellipse([fx + 20, fy + fh - 58, fx + fw - 20, fy + fh - 20], fill=(255, 255, 255, 45))
overlay = overlay.filter(ImageFilter.GaussianBlur(1))
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
d = ImageDraw.Draw(img)

RTL = dict(direction="rtl", language="fa")
title_font = ImageFont.truetype(FONT, 60)
sub_font = ImageFont.truetype(FONT, 34)
brand_font = ImageFont.truetype(FONT, 26)

tb = d.textbbox((0, 0), TITLE, font=title_font, **RTL)
tw, th = tb[2] - tb[0], tb[3] - tb[1]
sb = d.textbbox((0, 0), SUB, font=sub_font, **RTL)
sw, sh = sb[2] - sb[0], sb[3] - sb[1]
bb = d.textbbox((0, 0), BRAND, font=brand_font, **RTL)
bw, bh = bb[2] - bb[0], bb[3] - bb[1]

pad_x, pad_y, gap = 40, 24, 10
pill_w = max(tw, sw) + pad_x * 2
pill_h = th + sh + gap + pad_y * 2
px, py = W - pill_w - 60, 80
pill = Image.new("RGBA", (W, H), (0, 0, 0, 0))
pd = ImageDraw.Draw(pill)
pd.rounded_rectangle([px, py, px + pill_w, py + pill_h], radius=30, fill=(255, 255, 255, 220),
                     outline=(230, 120, 200, 120), width=2)
img = Image.alpha_composite(img.convert("RGBA"), pill).convert("RGB")
d = ImageDraw.Draw(img)

tx = px + (pill_w - tw) // 2 - tb[0]
ty = py + pad_y - tb[1]
d.text((tx, ty), TITLE, font=title_font, fill=(60, 14, 92, 255), **RTL)
sx = px + (pill_w - sw) // 2 - sb[0]
sy = py + pad_y + th + gap - sb[1]
d.text((sx, sy), SUB, font=sub_font, fill=(140, 60, 130, 255), **RTL)

bx, by = 60, H - 90
brand_bg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(brand_bg)
bd.rounded_rectangle([bx - 20, by - 14, bx + bw + 20, by + bh + 14], radius=18,
                     fill=(255, 255, 255, 205))
img = Image.alpha_composite(img.convert("RGBA"), brand_bg).convert("RGB")
d = ImageDraw.Draw(img)
d.text((bx, by), BRAND, font=brand_font, fill=(60, 14, 92, 255), **RTL)

img.save(OUT, "PNG")
print("saved", OUT, img.size)
