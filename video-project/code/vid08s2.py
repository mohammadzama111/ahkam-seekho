# Video 08 illustrated (Style 2): full scenes with character, props, VO-synced movement
import math, sys
sys.path.insert(0, '/tmp/ahkam02')
from engine import *
import icons2, icons3
from icons3 import glow, floor_shadow, sunburst, floor_band, person_floor, big_forearm, sink, tap_running, water_stream, drops, big_x, arrow_line
from vid08 import (ar_block, lat_lines, hawala_line, tag_pill, anim_arrow, drop, ibox,
                   ARB, TARJUMA, HAWALA, CHIP_KAFI, TAG_MUST, TAG_WAJIB, end_card)

GREEN = (96, 214, 132)
FLOOR = 1470
HIJAB = ((116, 176, 186), (58, 108, 122))

def fa(frames, frate, t0, acx, acy):
    e = elem(None, t0)
    e['frames'] = frames; e['frate'] = frate; e['acx'] = acx; e['acy'] = acy
    return e

def fullbox(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))

def lab(label, dots=None):
    L = layer(); add_label(L, label)
    if dots: add_dots(L, 5, dots)
    return L

def chip_el(text):
    L = layer(); add_chip(L, text=text, y=1520)
    return L

def footer_el():
    L = layer(); add_footer(L)
    return L

def scene_bg(cx, cy, r1=1000):
    L = fullbox(); sunburst(L, cx, cy, 60, r1); glow(L, cx, cy-60, 430)
    return L

def anim_drops_box(bw, bh, pts, K=14, span=130):
    fr = []
    for k in range(K):
        im = Image.new('RGBA', (bw, bh), (0,0,0,0)); d = ImageDraw.Draw(im)
        for i, (x, y, r) in enumerate(pts):
            yy = y + (k * (span // K) + i*43) % span
            drop(d, x, yy, r, BLUE)
        fr.append(im)
    return fr

def anim_x_pulse(r=70, K=12):
    fr = []
    for k in range(K):
        im = Image.new('RGBA', (2*r+120, 2*r+120), (0,0,0,0))
        a = int(140 + 115 * abs(math.sin(math.pi * k / (K-1))))
        big_x(im, r+60, r+60, r, (RED[0], RED[1], RED[2], a), 20)
        fr.append(im)
    return fr

def anim_arrow_box(x0, y0, x1, y1, col, K=12):
    bw = int(abs(x1-x0)) + 140; bh = int(abs(y1-y0)) + 140
    ox, oy = min(x0, x1) - 70, min(y0, y1) - 70
    fr = []
    for k in range(K):
        im = Image.new('RGBA', (bw, bh), (0,0,0,0))
        p = k / (K-1)
        x = x0 + (x1-x0)*p; y = y0 + (y1-y0)*p
        arrow_line(im, x0-ox + (x1-x0)*max(0, p-0.25), y0-oy + (y1-y0)*max(0, p-0.25), x-ox, y-oy, col, 13)
        fr.append(im)
    return fr, ((x0+x1)//2, (y0+y1)//2)

# ---------- scenes ----------
def sc_hook():
    els = [elem(scene_bg(690, 940), 0.0),
           elem(lab('WUZU KI 5 GHALTIYAN'), 0.20),
           elem(text_layer([('c',400,'Kya aap bhi ye',font(76,'Black'),WHITE,0),
                            ('c',510,'5 ghaltiyan',font(76,'Black'),GOLD,0),
                            ('c',620,'karte hain?',font(76,'Black'),WHITE,0)]), 0.12)]
    sc = fullbox()
    floor_band(sc, FLOOR)
    sink(sc, 280, 1350, 0.95)
    tap_running(sc, 130, 1350, 0.95, stream_to=1385)
    floor_shadow(sc, 690, FLOOR, 190)
    person_floor(sc, 690, 1.25, 'stand')
    els.append(elem(sc, 0.0, zoom=True))
    els.append(fa(anim_drops_box(200, 260, [(110, 30, 12), (150, 70, 9), (70, 90, 10)]), 10, 0.3, 400, 1010))
    els.append(elem(footer_el(), 0.26))
    return els

def sc_g01():
    els = [elem(scene_bg(560, 960), 0.0),
           elem(lab('GHALTI 01/05', 1), 0.22),
           elem(text_layer([('c',420,'Chehra sukha reh jaye',font(62,'Black'),WHITE,0),
                            ('c',522,'Wuzu batil hai!',font(50,'SemiBold'),GOLD,0)]), 0.12)]
    sc = fullbox()
    floor_band(sc, FLOOR)
    sink(sc, 250, 1350, 0.9)
    tap_running(sc, 115, 1350, 0.9, stream_to=1380)
    floor_shadow(sc, 560, FLOOR, 190)
    person_floor(sc, 560, 1.3, 'wash_face')
    els.append(elem(sc, 0.0))
    els.append(fa(anim_drops_box(220, 260, [(65, 20, 9), (105, 60, 7), (180, 30, 8), (160, 90, 6)]), 10, 0.4, 560, 1150))
    els.append(fa(anim_x_pulse(62), 8, 1.2, 450, 915))
    els.append(elem(chip_el('SISTANI  -  MASALA 236'), 0.24))
    els.append(elem(footer_el(), 0.26))
    return els

def forearm_scene_base():
    sc = fullbox()
    floor_band(sc, FLOOR)
    geo = big_forearm(sc, 560, 820, 210)
    return sc, geo

def sc_g02a():
    els = [elem(scene_bg(560, 1150), 0.0),
           elem(lab('GHALTI 02/05', 2), 0.22),
           elem(text_layer([('c',420,'Bazu neeche se upar dhona',font(56,'Black'),WHITE,0),
                            ('c',522,'Wuzu batil hai!',font(50,'SemiBold'),GOLD,0)]), 0.12)]
    sc, geo = forearm_scene_base()
    els.append(elem(sc, 0.0))
    arf, ac = anim_arrow_box(560, 1380, 560, 900, RED)
    els.append(fa(arf, 9, 0.2, *ac))
    els.append(fa(anim_x_pulse(78), 8, 0.6, 760, 1140))
    els.append(elem(chip_el('SISTANI  -  MASALA 242'), 0.24))
    els.append(elem(footer_el(), 0.26))
    return els

def sc_g02b():
    els = [elem(scene_bg(560, 1150), 0.0),
           elem(lab('GHALTI 02/05', 2), 0.22),
           elem(text_layer([('c',420,'Kohni se ungliyon ke sire tak dhono',font(44,'Black'),WHITE,0)]), 0.12),
           elem(tag_pill(TAG_WAJIB, GREEN, y=560), 0.20)]
    sc = fullbox()
    floor_band(sc, FLOOR)
    big_forearm(sc, 560, 820, 210, elbow_dot=True, tip_dot=True)
    els.append(elem(sc, 0.0))
    arf, ac = anim_arrow_box(560, 900, 560, 1380, GREEN)
    els.append(fa(arf, 9, 0.25, *ac))
    els.append(fa(anim_drops_box(240, 520, [(60, 20, 10), (120, 70, 9), (180, 40, 10)], span=420), 12, 0.35, 560, 1140))
    els.append(elem(chip_el('SISTANI  -  MASALA 244 AUR 246'), 0.24))
    els.append(elem(footer_el(), 0.26))
    return els

def tareeqa_still(hijab, side):
    sc = fullbox()
    floor_band(sc, FLOOR)
    floor_shadow(sc, 300, FLOOR, 170)
    if hijab:
        person_floor(sc, 300, 1.1, 'arm_out', hijab=HIJAB, daadi=False, kurta_hi=(226, 230, 240), kurta_lo=(150, 158, 180))
    else:
        person_floor(sc, 300, 1.1, 'arm_out')
    # arm runs (397,1131) -> (536,1122); zahir strip hugs top edge, batin hugs bottom edge
    d = ImageDraw.Draw(sc)
    if side == 'R':
        d.rounded_rectangle([400, 1086, 542, 1118], radius=13, fill=(250, 212, 124, 115))
    else:
        d.rounded_rectangle([400, 1134, 542, 1166], radius=13, fill=(250, 212, 124, 115))
    tap_running(sc, 480, 1060, 0.85, stream_to=1092)
    return sc

def sc_tareeqa(hijab, side, spans):
    els = [elem(scene_bg(430, 1130), 0.0),
           elem(lab('GHALTI 02/05', 2), 0.22),
           elem(ar_block(ARB, 330, 32), 0.18),
           elem(hawala_line(HAWALA, y=472), 0.22),
           elem(lat_lines(TARJUMA, 512, 22), 0.24),
           elem(text_layer([('r', 612, spans, font(34, 'Bold'))]), 0.28),
           elem(tag_pill(TAG_MUST, GOLD, y=700, size=24), 0.32)]
    els.append(elem(tareeqa_still(hijab, side), 0.0))
    els.append(fa(anim_drops_box(160, 300, [(70, 15, 9), (40, 50, 7), (100, 40, 8)], span=220), 12, 0.4, 540, 1220))
    els.append(elem(chip_el(CHIP_KAFI), 0.34))
    els.append(elem(footer_el(), 0.38))
    return els

def sc_g03():
    els = [elem(scene_bg(560, 1150), 0.0),
           elem(lab('GHALTI 03/05', 3), 0.22),
           elem(text_layer([('c',420,'Sirf kalaiyon tak dhona',font(56,'Black'),WHITE,0),
                            ('c',522,'Wuzu batil hai!',font(50,'SemiBold'),GOLD,0)]), 0.12)]
    sc, geo = forearm_scene_base()
    d = ImageDraw.Draw(sc)
    d.rounded_rectangle([560-105+10, geo['wrist'], 560+105-10, 1430], radius=40, fill=(120, 170, 230, 110))
    els.append(elem(sc, 0.0))
    els.append(fa(anim_x_pulse(80), 8, 0.5, 560, geo['wrist']+10))
    els.append(elem(chip_el('SISTANI  -  MASALA 246'), 0.24))
    els.append(elem(footer_el(), 0.26))
    return els

def sc_g03b():
    els = [elem(scene_bg(560, 1150), 0.0),
           elem(lab('GHALTI 03/05', 3), 0.22),
           elem(text_layer([('c',420,'Kohni ka poora dhulna yaqeeni banayein',font(44,'Black'),WHITE,0)]), 0.12),
           elem(text_layer([('c',522,'Paani bahna zaroori nahi, har hissa tar ho',font(44,'SemiBold'),GOLD,0)]), 6.72)]
    sc = fullbox()
    floor_band(sc, FLOOR)
    geo = big_forearm(sc, 560, 820, 210)
    els.append(elem(sc, 0.0))
    # "paani bahna zaroori nahi, magar har hissa tar ho" (speech 6.72+): wet sheen over whole arm
    sheen = layer()
    sd = ImageDraw.Draw(sheen)
    sd.rounded_rectangle([452, 816, 668, 1258], radius=70, fill=(120, 170, 230, 85))
    sd.rounded_rectangle([460, 1250, 660, 1430], radius=40, fill=(120, 170, 230, 70))
    els.append(elem(sheen, 6.72))
    # "kohni se thoda upar tak dhoyein" (speech 4.27-6.01): gold band just above elbow
    band = layer()
    bd = ImageDraw.Draw(band)
    bd.rounded_rectangle([446, 752, 674, 812], radius=26, fill=(252, 216, 120, 190), outline=(250, 214, 124), width=4)
    els.append(elem(band, 4.27))
    els.append(elem(tag_pill('WAJIB: KOHNI SE THODA UPAR', GREEN, y=600), 4.45))
    els.append(fa(anim_drops_box(220, 620, [(60, 30, 9), (150, 90, 7), (100, 170, 8), (170, 260, 9), (50, 350, 7), (120, 440, 8)], span=560), 12, 6.85, 560, 1130))
    els.append(elem(tag_pill('WAJIB: RUKAWAT NA HO', GREEN, y=684), 9.76))
    els.append(elem(chip_el('SISTANI  -  MASALA 245, 243, 289-290'), 0.24))
    els.append(elem(footer_el(), 0.26))
    return els

def counter(n, col, y=700):
    L = layer(); d = ImageDraw.Draw(L)
    xs = {1: 350, 2: 540, 3: 730}
    x = xs[n]
    d.ellipse([x-52, y-52, x+52, y+52], fill=col)
    f = font(56, 'Black')
    bb = d.textbbox((0,0), str(n), font=f)
    d.text((x-(bb[2]-bb[0])/2-bb[0], y-(bb[3]-bb[1])/2-bb[1]), str(n), font=f, fill=(20,22,40))
    return L

def sc_g04():
    els = [elem(scene_bg(560, 1100), 0.0),
           elem(lab('GHALTI 04/05', 4), 0.22),
           elem(text_layer([('c',420,'Teen baar dhona',font(62,'Black'),WHITE,0),
                            ('c',522,'1 wajib, 2 mustahab, 3+ haram',font(46,'SemiBold'),GOLD,0)]), 0.12)]
    sc = fullbox()
    floor_band(sc, FLOOR)
    icons2_palm = icons2.d_palm()
    sc.alpha_composite(icons2_palm, (20, 420))
    tap_running(sc, 880, 1180, 0.9, stream_to=1300)
    els.append(elem(sc, 0.0))
    els.append(elem(counter(1, GOLD), 2.0))
    els.append(elem(counter(2, GOLD), 4.5))
    els.append(elem(counter(3, RED), 7.0))
    els.append(elem(chip_el('SISTANI  -  MASALA 247'), 0.24))
    els.append(elem(footer_el(), 0.26))
    return els

def sc_g05():
    els = [elem(scene_bg(520, 1130), 0.0),
           elem(lab('GHALTI 05/05', 5), 0.22),
           elem(text_layer([('c',420,'Nail polish lagi ho',font(62,'Black'),WHITE,0),
                            ('c',522,'Haath ke liye pehle hatao',font(46,'SemiBold'),GOLD,0)]), 0.12)]
    pol = icons2.d_polish()
    sc = fullbox()
    sc.alpha_composite(pol, (0, 380))
    floor_band(sc, FLOOR)
    els.append(elem(sc, 0.0))
    els.append(fa(anim_x_pulse(66), 8, 1.0, 700, 1310))
    els.append(elem(chip_el('SISTANI  -  Q&A  NAIL POLISH'), 0.24))
    els.append(elem(footer_el(), 0.26))
    return els

def scenes():
    S = []
    S.append((0.0, 3.1, sc_hook()))
    S.append((3.1, 8.15, sc_g01()))
    S.append((8.15, 12.25, sc_g02a()))
    S.append((12.25, 18.40, sc_g02b()))
    S.append((18.40, 23.49, sc_tareeqa(False, 'R', [('MARD: ', GOLD), ('PEHLI BAAR - BAHAR KI TARAF (ZAHIR)', WHITE)])))
    S.append((23.49, 25.90, sc_tareeqa(False, 'L', [('MARD: ', GOLD), ('DOOSRI BAAR - ANDAR KI TARAF (BATIN)', WHITE)])))
    S.append((25.90, 29.27, sc_tareeqa(True, 'L', [('AURAT: ', GOLD), ('PEHLI BAAR - ANDAR KI TARAF (BATIN)', WHITE)])))
    S.append((29.27, 31.08, sc_tareeqa(True, 'R', [('AURAT: ', GOLD), ('DOOSRI BAAR - BAHAR KI TARAF (ZAHIR)', WHITE)])))
    S.append((31.08, 35.68, sc_g03()))
    S.append((35.68, 47.28, sc_g03b()))
    S.append((47.28, 56.58, sc_g04()))
    S.append((56.58, 61.08, sc_g05()))
    S.append((61.08, 66.08, end_card('Kaun si ghalti karte the?', 'Comment karo')))
    return S

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'stills':
        import os
        os.makedirs('/tmp/ahkam08s2/stills', exist_ok=True)
        for idx, (a, b, els) in enumerate(scenes()):
            bg = build_bg()
            for e in els:
                prep_x(e)
                if 'frames' in e and e['frames']:
                    img = e['frames'][0]
                    bg.alpha_composite(img, (e['cx'] - img.size[0]//2, e['cy'] - img.size[1]//2))
                elif e.get('crop') is not None:
                    c = e['crop']
                    bg.alpha_composite(c, (e['cx'] - c.size[0]//2, e['cy'] - c.size[1]//2))
            bg.convert('RGB').save(f'/tmp/ahkam08s2/stills/s{idx:02d}.png')
            print('still', idx)
    else:
        run(scenes(), 66.08, '/tmp/ahkam08/video_s2.mp4')
