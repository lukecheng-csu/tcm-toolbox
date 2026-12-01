# -*- coding: utf-8 -*-
"""
tcm-toolbox Pinterest 信息图生成器
用法：python3 pinterest/make_pins.py
输出：pinterest/9 张 1000x1500 PNG（Pinterest 最佳 2:3 比例）
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1000, 1500
PAPER  = (246, 241, 230)
CARD   = (255, 253, 247)
INK    = (47, 42, 36)
SOFT   = (111, 102, 90)
CINNABAR = (176, 58, 46)
CINNABAR_DEEP = (142, 46, 36)
GOLD   = (166, 134, 60)
LINE   = (227, 217, 198)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = HERE
FDIR = "/System/Library/Fonts/Supplemental"

def load_font(names, size, index=0):
    for n in names:
        p = os.path.join(FDIR, n)
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size, index=index)
            except Exception:
                continue
    return ImageFont.load_default()

# 字体探测
F_CN_BOLD = None
for idx in range(8):
    try:
        f = ImageFont.truetype(os.path.join(FDIR, "Songti.ttc"), 10, index=idx)
        F_CN_BOLD = ("Songti.ttc", idx)
        break
    except Exception:
        continue

def cn(size):
    return ImageFont.truetype(os.path.join(FDIR, "Songti.ttc"), size, index=F_CN_BOLD[1] if F_CN_BOLD else 0)

F_EN_BOLD  = load_font(["Georgia Bold.ttf", "GeorgiaBold.ttf", "Times New Roman Bold.ttf"], 10)
F_EN_REG   = load_font(["Georgia.ttf", "Times New Roman.ttf"], 10)
F_EN_ITAL  = load_font(["Georgia Italic.ttf", "GeorgiaItalic.ttf", "Times New Roman Italic.ttf"], 10)
F_EN_BOLDI = load_font(["Georgia Bold Italic.ttf", "GeorgiaBoldItalic.ttf"], 10)

def font_en(size, style="bold"):
    m = {"bold": F_EN_BOLD, "reg": F_EN_REG, "ital": F_EN_ITAL, "boldital": F_EN_BOLDI}
    f = m[style]
    return ImageFont.truetype(f.path, size) if hasattr(f, "path") else f

TYPES = [
 {"char":"平","en":"Balanced","cn":"Ping He · 平和质","tag":"the envy of all nine types",
  "signs":["Plenty of energy, rarely tired","Sleeps well through the night","Adapts easily to seasons"]},
 {"char":"阳","en":"Yang Deficiency","cn":"Yang Xu · 阳虚质","tag":"the always-cold type",
  "signs":["Cold hands & feet all year","Wears more layers than others","Loose stools after cold food"]},
 {"char":"阴","en":"Yin Deficiency","cn":"Yin Xu · 阴虚质","tag":"the overheated & dry type",
  "signs":["Hot palms & soles, flushed face","Always thirsty, dry skin","Restless sleep, vivid dreams"]},
 {"char":"气","en":"Qi Deficiency","cn":"Qi Xu · 气虚质","tag":"the low-battery type",
  "signs":["Tires easily, low energy","Sweats & pants after light effort","First to catch every cold"]},
 {"char":"痰","en":"Phlegm-Damp","cn":"Tan Shi · 痰湿质","tag":"the damp & heavy type",
  "signs":["Body feels heavy & sluggish","Soft, plump belly","Oily face, sticky mouth, phlegm"]},
 {"char":"热","en":"Damp-Heat","cn":"Shi Re · 湿热质","tag":"the oily & inflamed type",
  "signs":["Oily, shiny face & nose","Breakouts & pimples","Bitter taste, sticky stools"]},
 {"char":"血","en":"Blood Stasis","cn":"Xue Yu · 血瘀质","tag":"the slow-circulation type",
  "signs":["Bruises from tiny bumps","Dull skin, dark circles","Aches fixed in one spot"]},
 {"char":"郁","en":"Qi Stagnation","cn":"Qi Yu · 气郁质","tag":"the stressed & stuck type",
  "signs":["Frequent low moods","Sighs & chest tightness","Lump-in-throat feeling"]},
 {"char":"敏","en":"Allergic","cn":"Te Bing · 特禀质","tag":"the sensitive type",
  "signs":["Allergic rhinitis or eczema","Reacts to pollen, food, smells","Unexplained sneezing fits"]},
]

def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def make_card(t, fname):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # 双线边框（中式海报感）
    d.rectangle([28, 28, W-28, H-28], outline=CINNABAR, width=3)
    d.rectangle([44, 44, W-44, H-44], outline=LINE, width=1)

    # 中央卡片
    d.rounded_rectangle([70, 70, W-70, H-70], radius=24, fill=CARD, outline=LINE, width=2)

    cx = W // 2

    # 朱砂印章
    s = 190
    d.rounded_rectangle([cx-s//2, 130, cx+s//2, 130+s], radius=20, fill=CINNABAR)
    f_char = cn(130)
    bbox = d.textbbox((0,0), t["char"], font=f_char)
    d.text((cx-(bbox[2]-bbox[0])/2, 130+s/2-(bbox[3]-bbox[1])/2-bbox[1]), t["char"], font=f_char, fill=(255,253,247))

    # 英文名（自动换行）
    y = 400
    f_name = font_en(72, "bold")
    for line in wrap(d, t["en"], f_name, W-220):
        bbox = d.textbbox((0,0), line, font=f_name)
        d.text((cx-(bbox[2]-bbox[0])/2, y), line, font=f_name, fill=CINNABAR_DEEP)
        y += 86

    # 拼音/中文行
    f_cn_line = cn(34)
    bbox = d.textbbox((0,0), t["cn"], font=f_cn_line)
    d.text((cx-(bbox[2]-bbox[0])/2, y+6), t["cn"], font=f_cn_line, fill=GOLD)
    y += 80

    # 分隔虚线
    for x in range(160, W-160, 22):
        d.line([x, y, x+10, y], fill=LINE, width=2)
    y += 26

    # tagline
    f_tag = font_en(38, "ital")
    bbox = d.textbbox((0,0), t["tag"], font=f_tag)
    d.text((cx-(bbox[2]-bbox[0])/2, y), t["tag"], font=f_tag, fill=SOFT)
    y += 80

    # QUICK SIGNS
    f_head = font_en(30, "bold")
    h = "QUICK SIGNS"
    bbox = d.textbbox((0,0), h, font=f_head)
    d.text((cx-(bbox[2]-bbox[0])/2, y), h, font=f_head, fill=INK)
    y += 62

    f_item = font_en(36, "reg")
    for s_ in t["signs"]:
        for j, line in enumerate(wrap(d, s_, f_item, W-260)):
            if j == 0:
                d.ellipse([170, y+16, 182, y+28], fill=CINNABAR)
            d.text((205, y), line, font=f_item, fill=INK)
            y += 50
        y += 14

    # 底部 CTA
    f_url = font_en(40, "bold")
    u = "tizhi.cloudworkflowdone.com"
    bbox = d.textbbox((0,0), u, font=f_url)
    d.text((cx-(bbox[2]-bbox[0])/2, H-190), u, font=f_url, fill=CINNABAR)
    f_cta = font_en(28, "reg")
    cta = "Free 1-minute TCM Body Type Quiz"
    bbox = d.textbbox((0,0), cta, font=f_cta)
    d.text((cx-(bbox[2]-bbox[0])/2, H-135), cta, font=f_cta, fill=SOFT)

    img.save(os.path.join(OUT, fname), "PNG", optimize=True)
    print("OK", fname)

for t in TYPES:
    fname = "pin-" + t["en"].lower().replace(" ", "-") + ".png"
    make_card(t, fname)

print("done ->", OUT)
