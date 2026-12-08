# Video 02 "Namaz ke 5 Arkan" — illustrated, locked v1b style
import math, sys
sys.path.insert(0, '/tmp/ahkam02')
from engine import *
import icons2, icons3
from icons3 import glow, floor_shadow, floor_band, person_floor
from vid09 import end_card
from vid08s2 import fa, fullbox, scene_bg, lab, footer_el, chip_el

FLOOR = 1470
GOLDC = (230, 184, 84)
REDC = (228, 84, 84)

def place(ic, cx, cy, scale=1.0):
    bb = ic.getbbox()
    crop = ic.crop(bb)
    if scale != 1.0:
        crop = crop.resize((int(crop.size[0]*scale), int(crop.size[1]*scale)), Image.LANCZOS)
    out = fullbox()
    out.alpha_composite(crop, (int(cx - crop.size[0]/2), int(cy - crop.size[1]/2)))
    return out

def icon_scene(icon_fn, cx=540, cy=1130, scale=1.25, glow_col=(250, 214, 124)):
    sc = fullbox(); floor_band(sc, FLOOR)
    glow(sc, cx, cy, 400, glow_col, 80)
    floor_shadow(sc, cx, FLOOR, 220)
    sc.alpha_composite(place(icon_fn(), cx, cy, scale))
    return sc

def s_hook():
    sc = fullbox(); floor_band(sc, FLOOR)
    glow(sc, 540, 1120, 420, (250, 214, 124), 85)
    floor_shadow(sc, 540, FLOOR, 240)
    sc.alpha_composite(place(icons2.d_musalla(), 540, 1120, 1.3))
    return [elem(scene_bg(540, 1120), 0.0),
            elem(lab('NAMAZ KE ARKAN'), 0.20),
            elem(text_layer([('c',420,'Namaz ke wajib hisse',font(62,'Black'),WHITE,0),
                             ('c',530,'kitne hain?',font(72,'Black'),GOLDC,0)]), 0.12),
            elem(sc, 0.0),
            elem(footer_el(), 0.26)]

def s_11():
    sc = icon_scene(icons2.d_musalla, scale=0.85, glow_col=(250, 120, 160))
    d = ImageDraw.Draw(sc)
    big = layer(); db = ImageDraw.Draw(big)
    draw_center(db, 175, 1010, '11', font(150, 'Black'), GOLDC)
    draw_center(db, 905, 1010, '5', font(150, 'Black'), REDC)
    sc.alpha_composite(big)
    return [elem(scene_bg(540, 1120), 0.0),
            elem(lab('KITNE WAJIB?'), 0.20),
            elem(text_layer([('c',420,'Sirf 11 wajib hisse',font(58,'Black'),WHITE,0)]), 0.12),
            elem(text_layer([('r',522,[('5 me ek bhi chhoota — ',WHITE),('BATIL',REDC)],font(54,'Black'))]), 3.6),
            elem(sc, 0.0),
            elem(chip_el('SISTANI  -  MASALA 928'), 0.24),
            elem(footer_el(), 0.26)]

def s_sutoon():
    sc = icon_scene(icons2.d_pillars, scale=1.3)
    return [elem(scene_bg(540, 1120), 0.0),
            elem(lab('ARKAN KYA HAI'), 0.20),
            elem(text_layer([('c',420,'Arkan =',font(66,'Black'),WHITE,0),
                             ('c',530,'namaz ke sutoon',font(66,'Black'),GOLDC,0)]), 0.12),
            elem(sc, 0.0, zoom=True),
            elem(chip_el('SISTANI  -  MASALA 928'), 0.24),
            elem(footer_el(), 0.26)]

def rukn(n, name, sub, icon_fn, scale=1.3, glow_col=(250, 214, 124)):
    sc = icon_scene(icon_fn, scale=scale, glow_col=glow_col)
    txt = [('c',420,name,font(70,'Black'),GOLDC,0)]
    if sub: txt.append(('c',530,sub,font(44,'SemiBold'),WHITE,0))
    return [elem(scene_bg(540, 1120), 0.0),
            elem(lab(f'RUKN 0{n}/05', n), 0.22),
            elem(text_layer(txt), 0.12),
            elem(sc, 0.0),
            elem(chip_el('SISTANI  -  MASALA 928'), 0.24),
            elem(footer_el(), 0.26)]

def s_baaki():
    sc = fullbox(); floor_band(sc, FLOOR)
    glow(sc, 540, 1100, 380, (110, 130, 220), 70)
    d = ImageDraw.Draw(sc)
    names = ["QIRA'AT", 'ZIKR', 'TASHAHHUD', 'SALAAM', 'TARTIB', 'MUWALAT']
    for i, nm in enumerate(names):
        x = 300 + (i % 2) * 480; y = 880 + (i // 2) * 180
        d.rounded_rectangle([x-190, y-62, x+190, y+62], radius=30, outline=GOLDC, width=4, fill=(26, 36, 80))
        draw_center(d, x, y-24, nm, font(44, 'Bold'), WHITE, tracking=2)
    return [elem(scene_bg(540, 1100), 0.0),
            elem(lab('BAAKI 6 WAJIB HISSE'), 0.20),
            elem(text_layer([('c',420,'Bhool se chhoot jayein —',font(54,'Black'),WHITE,0)]), 0.12),
            elem(text_layer([('c',522,'namaz batil nahi hoti',font(54,'Black'),GOLDC,0)]), 10.4),
            elem(sc, 0.0),
            elem(chip_el('SISTANI  -  MASALA 928'), 0.24),
            elem(footer_el(), 0.26)]

def scenes():
    return [(0.0, 2.35, s_hook()),
            (2.35, 6.7, s_11()),
            (6.7, 9.75, s_sutoon()),
            (9.75, 11.4, rukn(1, 'NIYYAT', None, icons2.d_heart)),
            (11.4, 14.35, rukn(2, 'TAKBIRATUL EHRAM', '(khade hokar)', icons2.d_takbir)),
            (14.35, 18.6, rukn(3, 'QIYAM', '(ruku se pehle wala)', icons2.d_qiyam)),
            (18.6, 20.6, rukn(4, 'RUKU', None, icons2.d_ruku)),
            (20.6, 22.9, rukn(5, 'DO SAJDE', '(ek rakat me)', icons2.d_sajda)),
            (22.9, 35.3, s_baaki()),
            (35.3, 40.5, end_card('Ye 5 arkan yaad the?', 'Comment karo'))]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'stills':
        import os
        os.makedirs('/tmp/ahkam02s2/stills', exist_ok=True)
        for idx, (a, b, els) in enumerate(scenes()):
            bg = build_bg()
            for e in els:
                prep_x(e)
                if 'frames' in e and e['frames']:
                    img = e['frames'][0]; bg.alpha_composite(img, (e['cx']-img.size[0]//2, e['cy']-img.size[1]//2))
                elif e.get('crop') is not None:
                    c = e['crop']; bg.alpha_composite(c, (e['cx']-c.size[0]//2, e['cy']-c.size[1]//2))
            bg.convert('RGB').save(f'/tmp/ahkam02s2/stills/s{idx:02d}.png'); print('still', idx)
    else:
        run(scenes(), 40.5, '/tmp/ahkam02/video_s2.mp4')
