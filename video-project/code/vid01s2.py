# Video 01 "Wuzu me 4 wajib" illustrated, locked v1b style
import math, sys
sys.path.insert(0, '/tmp/ahkam02')
from engine import *
import icons2, icons3
from icons3 import glow, floor_shadow, floor_band, person_floor, big_forearm, arrow_line
from vid09 import end_card
from vid08s2 import fa, fullbox, scene_bg, lab, footer_el, chip_el, anim_drops_box, anim_arrow_box
from vid08 import tag_pill
from cover import clean_face

FLOOR = 1470
GOLDC = (230, 184, 84)
GREEN = (96, 214, 132)
BLUEC = (120, 170, 230)

def place(ic, cx, cy, scale=1.0):
    bb = ic.getbbox(); crop = ic.crop(bb)
    if scale != 1.0:
        crop = crop.resize((int(crop.size[0]*scale), int(crop.size[1]*scale)), Image.LANCZOS)
    out = fullbox()
    out.alpha_composite(crop, (int(cx - crop.size[0]/2), int(cy - crop.size[1]/2)))
    return out

def s_hook():
    sc = fullbox(); floor_band(sc, FLOOR); glow(sc, 540, 1100, 420, (250, 214, 124), 80)
    d = ImageDraw.Draw(sc)
    big = layer(); db = ImageDraw.Draw(big)
    draw_center(db, 540, 760, '4', font(420, 'Black'), GOLDC)
    sc.alpha_composite(big)
    return [elem(scene_bg(540, 1100), 0.0),
            elem(lab('WUZU KE WAJIB'), 0.20),
            elem(text_layer([('c',400,'Wuzu me sirf 4 cheezein',font(60,'Black'),WHITE,0),
                             ('c',510,'wajib: pata hai kaun si?',font(56,'Black'),GOLDC,0)]), 0.12),
            elem(sc, 0.0, zoom=True),
            elem(footer_el(), 0.26)]

def s_face():
    sc = fullbox(); floor_band(sc, FLOOR); glow(sc, 540, 1100, 400, (110, 130, 220), 80)
    floor_shadow(sc, 540, FLOOR, 200)
    sc.alpha_composite(place(clean_face(), 540, 1110, 1.5))
    arrow = fa(anim_arrow_box(880, 860, 880, 1340, BLUEC)[0], 12, 2.6, 880, 1100)
    return [elem(scene_bg(540, 1100), 0.0),
            elem(lab('WAJIB 01/04', 1), 0.22),
            elem(text_layer([('c',420,'Poora chehra dhona',font(62,'Black'),WHITE,0),
                             ('c',522,'upar se neeche',font(52,'SemiBold'),GOLDC,0)]), 0.12),
            elem(sc, 0.0),
            fa(anim_drops_box(300, 400, [(60,20,10),(150,80,8),(230,40,9),(100,170,9),(200,230,8)], span=330), 12, 2.4, 540, 880),
            elem(chip_el('SISTANI  -  MASALA 236, 242'), 0.24),
            elem(footer_el(), 0.26)]

def s_arms():
    sc = fullbox(); floor_band(sc, FLOOR)
    geo = big_forearm(sc, 560, 820, 210, elbow_dot=True, tip_dot=True)
    ar = fa(anim_arrow_box(430, 860, 430, 1380, GREEN)[0], 12, 1.5, 430, 1120)
    return [elem(scene_bg(560, 1150), 0.0),
            elem(lab('WAJIB 02/04', 2), 0.22),
            elem(text_layer([('c',420,'Kohni se ungliyon tak',font(58,'Black'),WHITE,0),
                             ('c',522,'pehle seedha, phir ulta',font(50,'SemiBold'),GOLDC,0)]), 0.12),
            elem(sc, 0.0), ar,
            fa(anim_drops_box(220, 620, [(60,30,9),(150,90,7),(100,170,8),(170,260,9),(50,350,7)], span=500), 12, 1.0, 560, 1130),
            elem(chip_el('SISTANI  -  MASALA 244, 246'), 0.24),
            elem(footer_el(), 0.26)]

def s_head():
    sc = fullbox(); floor_band(sc, FLOOR)
    floor_shadow(sc, 540, FLOOR, 200)
    person_floor(sc, 540, 1.3, 'stand')
    band = layer(); bd = ImageDraw.Draw(band)
    bd.rounded_rectangle([430, 860, 650, 905], radius=22, fill=(252, 216, 120, 200), outline=(250,214,124), width=3)
    return [elem(scene_bg(540, 1000), 0.0),
            elem(lab('WAJIB 03/04', 3), 0.22),
            elem(text_layer([('c',420,'Sar ke aage ka masah',font(58,'Black'),WHITE,0),
                             ('c',522,'wuzu ke geele haath se',font(48,'SemiBold'),GOLDC,0)]), 0.12),
            elem(sc, 0.0), elem(band, 2.6),
            elem(tag_pill('NAYA PAANI NAHI', GREEN, y=620), 5.0),
            elem(chip_el('SISTANI  -  MASALA 248, 249, 256'), 0.24),
            elem(footer_el(), 0.26)]

def s_feet():
    sc = fullbox(); floor_band(sc, FLOOR); glow(sc, 540, 1150, 400, (110, 130, 220), 70)
    floor_shadow(sc, 540, FLOOR, 220)
    d = ImageDraw.Draw(sc)
    # side-view foot: leg -> ankle -> foot toward right with toes
    d.rounded_rectangle([330, 780, 450, 1250], radius=50, fill=(244, 205, 165))
    d.rounded_rectangle([330, 1190, 800, 1440], radius=110, fill=(244, 205, 165))
    for i, tx in enumerate((700, 740, 776, 806)):
        d.ellipse([tx-26, 1330+i*10, tx+26, 1390+i*10], fill=(236, 190, 150), outline=(190,140,100), width=2)
    d.ellipse([360, 1200, 448, 1288], outline=(190,140,100), width=4)   # ankle bone
    ar = fa(anim_arrow_box(780, 1170, 400, 1170, GREEN)[0], 12, 2.0, 590, 1170)
    return [elem(scene_bg(560, 1150), 0.0),
            elem(lab('WAJIB 04/04', 4), 0.22),
            elem(text_layer([('c',420,'Dono pairon ka masah',font(58,'Black'),WHITE,0),
                             ('c',522,'ungliyon se takhne tak',font(50,'SemiBold'),GOLDC,0)]), 0.12),
            elem(sc, 0.0), ar,
            elem(chip_el('SISTANI  -  MASALA 251'), 0.24),
            elem(footer_el(), 0.26)]

def s_tarteeb():
    sc = fullbox(); floor_band(sc, FLOOR); glow(sc, 540, 1100, 400, (250, 214, 124), 80)
    d = ImageDraw.Draw(sc)
    names = ['CHEHRA', 'SEEDHA BAZU', 'ULTA BAZU', 'SAR', 'PAIR']
    for i, nm in enumerate(names):
        y = 800 + i*120
        d.ellipse([260, y-38, 336, y+38], fill=GOLDC)
        draw_center(d, 298, y-36, str(i+1), font(48, 'Black'), (30, 26, 50))
        draw_center(d, 640, y-34, nm, font(50, 'Bold'), WHITE, tracking=2)
    return [elem(scene_bg(540, 1100), 0.0),
            elem(lab('TARTEEB WAJIB HAI'), 0.20),
            elem(text_layer([('c',420,'Ye sab isi tarteeb se',font(58,'Black'),WHITE,0),
                             ('c',522,'ek ke baad ek',font(52,'SemiBold'),GOLDC,0)]), 0.12),
            elem(sc, 0.0),
            elem(chip_el('SISTANI  -  WUZU KI 7VIN SHART'), 0.24),
            elem(footer_el(), 0.26)]

def scenes():
    return [(0.0, 4.55, s_hook()), (4.55, 9.6, s_face()), (9.6, 17.65, s_arms()),
            (17.65, 23.7, s_head()), (23.7, 29.0, s_feet()), (29.0, 31.55, s_tarteeb()),
            (31.55, 36.4, end_card('Kaun si cheez nayi thi?', 'Comment karo'))]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'stills':
        import os
        os.makedirs('/tmp/ahkam01s2/stills', exist_ok=True)
        for idx, (a, b, els) in enumerate(scenes()):
            bg = build_bg()
            for e in els:
                prep_x(e)
                if 'frames' in e and e['frames']:
                    img = e['frames'][0]; bg.alpha_composite(img, (e['cx']-img.size[0]//2, e['cy']-img.size[1]//2))
                elif e.get('crop') is not None:
                    c = e['crop']; bg.alpha_composite(c, (e['cx']-c.size[0]//2, e['cy']-c.size[1]//2))
            bg.convert('RGB').save(f'/tmp/ahkam01s2/stills/s{idx:02d}.png'); print('still', idx)
    else:
        run(scenes(), 36.4, '/tmp/ahkam01s2/video.mp4')
