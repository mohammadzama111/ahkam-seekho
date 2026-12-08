# Video 04A "Niyyat kya hai" — illustrated, locked v1b style
import math, sys
sys.path.insert(0, '/tmp/ahkam02')
from engine import *
import icons2, icons3
from icons3 import glow, floor_shadow, floor_band, person_floor, sunburst, big_x
from vid09 import ar_block, end_card
from vid08s2 import fa, fullbox, scene_bg, lab, footer_el, chip_el

FLOOR = 1470

def place(ic, cx, cy, scale=1.0):
    bb = ic.getbbox()
    crop = ic.crop(bb)
    if scale != 1.0:
        crop = crop.resize((int(crop.size[0]*scale), int(crop.size[1]*scale)), Image.LANCZOS)
    out = fullbox()
    out.alpha_composite(crop, (int(cx - crop.size[0]/2), int(cy - crop.size[1]/2)))
    return out

def clock(L, cx, cy, r, h, m, label):
    d = ImageDraw.Draw(L)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(30, 42, 92), outline=(230, 184, 84), width=8)
    for a in range(0, 360, 30):
        x1 = cx + (r-18)*math.cos(math.radians(a)); y1 = cy + (r-18)*math.sin(math.radians(a))
        d.ellipse([x1-5, y1-5, x1+5, y1+5], fill=(230, 184, 84))
    a_h = math.radians(h/12*360 - 90); a_m = math.radians(m/60*360 - 90)
    d.line([(cx, cy), (cx + r*0.5*math.cos(a_h), cy + r*0.5*math.sin(a_h))], fill=WHITE, width=12)
    d.line([(cx, cy), (cx + r*0.75*math.cos(a_m), cy + r*0.75*math.sin(a_m))], fill=WHITE, width=8)
    d.ellipse([cx-10, cy-10, cx+10, cy+10], fill=(230, 184, 84))
    draw_center(d, cx, cy+r+28, label, font(44, 'Black'), (230, 184, 84), tracking=4)

def s1():
    hrt = place(icons2.d_heart(), 540, 1080, 1.5)
    sc = fullbox(); floor_band(sc, FLOOR); glow(sc, 540, 1080, 420, (250, 120, 160), 95)
    return [elem(scene_bg(540, 1080), 0.0),
            elem(lab('AHKAM SEEKHO'), 0.20),
            elem(text_layer([('c',420,'NIYYAT',font(92,'Black'),(230,184,84),0),
                             ('c',540,'kise kehte hain?',font(76,'Black'),WHITE,0)]), 0.12),
            elem(sc, 0.0),
            elem(hrt, 0.0, pulse=True, shine=True),
            elem(footer_el(), 0.26)]

def s2():
    sc = fullbox(); floor_band(sc, FLOOR); glow(sc, 540, 1120, 400, (250, 214, 124), 85)
    hrt = place(icons2.d_heart(), 540, 1120, 1.15)
    sc.alpha_composite(hrt)
    d = ImageDraw.Draw(sc)
    for i in range(12):  # noor rays from heart
        a = math.radians(i*30 + 15)
        x0 = 540 + 190*math.cos(a); y0 = 1120 + 190*math.sin(a)
        x1 = 540 + 300*math.cos(a); y1 = 1120 + 300*math.sin(a)
        d.line([(x0,y0),(x1,y1)], fill=(250, 226, 150, 160), width=9)
    return [elem(scene_bg(540, 1120), 0.0),
            elem(lab('NIYYAT KA MATLAB'), 0.20),
            elem(text_layer([('c',420,'Ibadat sirf Allah ki',font(60,'Black'),WHITE,0),
                             ('c',522,'ita\'at ke liye karne ka irada',font(56,'Black'),(230,184,84),0)]), 0.12),
            elem(sc, 0.0, zoom=True),
            elem(chip_el('SISTANI  -  MASALA 929'), 0.24),
            elem(footer_el(), 0.26)]

def s3():
    sc = fullbox(); floor_band(sc, FLOOR); glow(sc, 540, 1050, 380, (110, 130, 220), 75)
    floor_shadow(sc, 540, FLOOR, 210)
    rk = place(icons2.d_ruku(), 540, 1130, 1.35)
    sc.alpha_composite(rk)
    return [elem(scene_bg(540, 1050), 0.0),
            elem(lab('QURBAT KYA HAI'), 0.20),
            elem(text_layer([('c',420,'Allah ke saamne',font(62,'Black'),WHITE,0),
                             ('c',522,'aajizi aur bandagi',font(62,'Black'),(230,184,84),0)]), 0.12),
            elem(sc, 0.0),
            elem(chip_el('SISTANI  -  MASALA 929'), 0.24),
            elem(footer_el(), 0.26)]

def s4():
    sc = fullbox(); floor_band(sc, FLOOR); glow(sc, 430, 1120, 330, (250, 120, 160), 85)
    hrt = place(icons2.d_heart(), 430, 1120, 1.1)
    sc.alpha_composite(hrt)
    d = ImageDraw.Draw(sc)
    # speech bubble with cross (zubaan par cross)
    bx, by = 760, 1090
    d.rounded_rectangle([bx-120, by-90, bx+120, by+70], radius=36, fill=(214, 222, 244))
    d.polygon([(bx-60, by+64), (bx-10, by+64), (bx-70, by+140)], fill=(214, 222, 244))
    d.text((bx-58, by-64), '...', font=font(72, 'Black'), fill=(40, 48, 88))
    big_x(sc, bx, by+150, 74, (228, 84, 84, 255), 18)
    return [elem(scene_bg(540, 1120), 0.0),
            elem(lab('DIL KA KAAM'), 0.20),
            elem(text_layer([('c',420,'Niyyat dil ka kaam hai,',font(58,'Black'),WHITE,0),
                             ('c',522,'zubaan ka nahi',font(58,'Black'),(230,184,84),0)]), 0.12),
            elem(sc, 0.0),
            elem(chip_el('SISTANI  -  FIQH Q&A'), 0.24),
            elem(footer_el(), 0.26)]

def s5():
    sc = fullbox(); floor_band(sc, FLOOR)
    floor_shadow(sc, 540, FLOOR, 200)
    qy = place(icons2.d_qiyam(), 540, 1140, 1.3)
    sc.alpha_composite(qy)
    d = ImageDraw.Draw(sc)
    # watching eyes
    for ex in (250, 830):
        d.ellipse([ex-84, 660, ex+84, 740], fill=(226, 232, 248))
        d.ellipse([ex-30, 672, ex+30, 728], fill=(40, 56, 110))
        d.ellipse([ex-14, 684, ex+14, 714], fill=(12, 16, 36))
        d.ellipse([ex+6, 680, ex+18, 692], fill=WHITE)
    big_x(sc, 540, 1140, 150, (228, 84, 84, 235), 26)
    return [elem(scene_bg(540, 1140), 0.0),
            elem(lab('DIKHAWE WALI NAMAZ'), 0.20),
            elem(text_layer([('c',420,'Namaz sirf Allah ke liye ho',font(54,'Black'),WHITE,0)]), 0.12),
            elem(text_layer([('c',522,'Dikhawe ke liye padhi, to batil!',font(54,'Black'),(228,84,84),0)]), 2.0),
            elem(sc, 0.0),
            elem(chip_el('SISTANI  -  MASALA 932'), 0.24),
            elem(footer_el(), 0.26)]

def s6():
    sc = fullbox(); floor_band(sc, FLOOR); glow(sc, 540, 1120, 400, (110, 130, 220), 70)
    clock(sc, 330, 1140, 130, 12, 0, 'ZUHR')
    clock(sc, 750, 1140, 130, 3, 0, 'ASR')
    d = ImageDraw.Draw(sc)
    draw_center(d, 540, 1075, '?', font(90, 'Black'), WHITE)
    return [elem(scene_bg(540, 1120), 0.0),
            elem(lab('KAUN SI NAMAZ?'), 0.20),
            elem(text_layer([('c',420,'Zuhr ya Asr —',font(62,'Black'),WHITE,0),
                             ('c',522,'pehle tay karo',font(62,'Black'),(230,184,84),0)]), 0.12),
            elem(sc, 0.0),
            elem(chip_el('SISTANI  -  MASALA 930'), 0.24),
            elem(footer_el(), 0.26)]

def scenes():
    return [(0.0, 3.85, s1()), (3.85, 9.05, s2()), (9.05, 13.75, s3()), (13.75, 18.4, s4()),
            (18.4, 23.85, s5()), (23.85, 28.5, s6()),
            (28.5, 34.3, end_card('Aapki niyyat kis liye thi?', 'Comment karo'))]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'stills':
        import os
        os.makedirs('/tmp/ahkam04a/stills', exist_ok=True)
        for idx, (a, b, els) in enumerate(scenes()):
            bg = build_bg()
            for e in els:
                prep_x(e)
                if 'frames' in e and e['frames']:
                    img = e['frames'][0]; bg.alpha_composite(img, (e['cx']-img.size[0]//2, e['cy']-img.size[1]//2))
                elif e.get('crop') is not None:
                    c = e['crop']; bg.alpha_composite(c, (e['cx']-c.size[0]//2, e['cy']-c.size[1]//2))
            bg.convert('RGB').save(f'/tmp/ahkam04a/stills/s{idx:02d}.png'); print('still', idx)
    else:
        run(scenes(), 34.3, '/tmp/ahkam04a/video.mp4')
