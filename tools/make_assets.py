#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#34d399"; ACCENT2 = "#2dd4bf"; LAYOUT = "folder"
def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (10, 15, 20)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(10+int(8*y/H), 15+int(12*y/H), 20+int(14*y/H)))
    d.ellipse([-180, -220, 420, 320], fill=hx(ACCENT)+(52,))
    d.ellipse([820, 420, 1360, 900], fill=hx(ACCENT2)+(42,))
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255,255,255,18), outline=(255,255,255,45))
    d.text((72, 50), "ARA 1818 · Travel Insurance Notebook", font=font(25, True), fill=(240,248,245))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i*72
        d.rounded_rectangle([x, 36, x+60, 92], 28, fill=hx(ACCENT) if i == 0 else (255,255,255,20))
        d.text((x+15, 52), lab, font=font(20, True), fill=(8,17,13) if i == 0 else (225,240,235))
    d.text((52, 118), "Policy shield folder · coverage compared", font=font(29, True), fill=(242,247,245))
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255,255,255,15), outline=(255,255,255,50), width=2)
    if LAYOUT == "folder":
        d.rounded_rectangle([110, 280, 470, 610], 22, fill=(255,255,255,14), outline=hx(ACCENT), width=4)
        d.rounded_rectangle([110, 280, 470, 340], 22, fill=hx(ACCENT))
        cx, cy = 290, 470
        d.polygon([(cx-80,cy-90),(cx+80,cy-90),(cx+80,cy+10),(cx,cy+105),(cx-80,cy+10)], outline=(255,255,255), width=6)
        d.line([(cx-38,cy),(cx-8,cy+34),(cx+46,cy-44)], fill=hx(ACCENT), width=13, joint="curve")
        for i, wd in enumerate([150, 115, 135]):
            d.rounded_rectangle([500, 300+i*78, 500+wd*(0.8+0.2*t), 338+i*78], 19, fill=hx(ACCENT if i==0 else ACCENT2)+(220,))
    elif LAYOUT == "facade":
        d.rounded_rectangle([230, 225, 530, 660], 14, fill=(255,255,255,12), outline=hx(ACCENT), width=4)
        d.rounded_rectangle([210, 200, 550, 238], 19, fill=hx(ACCENT))
        lit = int(6 + 12*t)
        for r in range(4):
            for c in range(4):
                x, y = 262+c*66, 262+r*82
                on = (r*4+c) < lit
                d.rounded_rectangle([x, y, x+46, y+58], 8, fill=hx(ACCENT)+(235,) if on else (255,255,255,36))
        d.rounded_rectangle([348, 592, 412, 660], 30, fill=hx(ACCENT2))
    elif LAYOUT == "bunk":
        for x in (130, 610):
            d.line([(x, 240), (x, 640)], fill=hx(ACCENT), width=12)
        for i, y in enumerate((370, 570)):
            d.line([(130, y), (610, y)], fill=hx(ACCENT), width=10)
            d.rounded_rectangle([150, y-34, 590, y-4], 15, fill=hx(ACCENT if i==0 else ACCENT2)+(230,))
            d.rounded_rectangle([165, y-66, 275, y-36], 15, fill=(255,255,255,235))
            for cx in (360, 470):
                d.ellipse([cx-20, y-72, cx+20, y-32], fill=(255,255,255,210))
        d.rounded_rectangle([150, 428, 590, 452], 12, fill=(255,255,255,36))
        d.rounded_rectangle([150, 428, 150+440*(0.55+0.4*t), 452], 12, fill=hx(ACCENT))
        d.ellipse([560, 215, 632, 287], fill=hx(ACCENT2))
        d.ellipse([538, 205, 606, 277], fill=(14,22,28,255))
    else:
        for i in range(46):
            x = 80 + (i*137) % 590; y = 215 + (i*53) % 190
            r = 2 + (i % 3)
            d.ellipse([x-r, y-r, x+r, y+r], fill=(255,255,255,190))
        d.ellipse([560, 225, 632, 297], fill=(254,249,195,255))
        d.polygon([(110,640),(375,330),(640,640)], fill=hx(ACCENT)+(235,))
        d.polygon([(375,330),(640,640),(480,640),(375,430)], fill=(0,0,0,60))
        d.polygon([(305,640),(375,500),(445,640)], fill=(10,20,16,255))
        d.polygon([(342,640),(375,565),(408,640)], fill=hx(ACCENT2)+(255,))
        pts = [(70+i*8, 662+10*math.sin(i/5+t*6)) for i in range(80)]
        d.line(pts, fill=hx(ACCENT2), width=6)
    cards = [('BEST PICK', 'Aurora Shield Plus'), ('TOP SCORE', '100.0'), ('AVERAGE', '57.6')]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i*132
        d.rounded_rectangle([732, y, 1152, y+112], 28, fill=(255,255,255,18), outline=(255,255,255,45))
        d.text((762, y+16), lab, font=font(18, True), fill=hx(ACCENT))
        d.text((762, y+46), val, font=font(34 if len(val) < 14 else 25, True), fill=(255,255,255))
    y = 576
    d.rounded_rectangle([732, y, 1152, y+114], 28, fill=(255,255,255,14), outline=(255,255,255,40))
    for i, wd in enumerate([330, 260, 195]):
        yy = y+24+i*30
        d.rounded_rectangle([762, yy, 762+wd*(0.75+0.25*t), yy+16], 8, fill=hx(ACCENT if i==0 else ACCENT2)+(220,))
    return img
def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.45).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i/11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True, append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
if __name__ == "__main__":
    main()
