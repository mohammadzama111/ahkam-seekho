# Video 06C V2: Niyyat zubaan se? Hook-first, v2 standard.
import json, sys
sys.path.insert(0, '/tmp/ahkam02')
from vcommon import *
from vid10s2 import mask_rr, mark_tick, mark_cross, GOLDC, GREEN, RED
from icons3 import (ic_heart_sm, ic_tongue_cross, ic_musalla, ic_glass, ic_lota,
                    ic_moon_sm, ic_kaaba, ic_hands, GOLD_LO)

FLOOR = 1470
TOTAL = 34.0
B = [0.0, 3.65, 10.25, 17.05, 19.75, 26.95, 29.55, TOTAL]
OUTRO_T = 29.55
def R(i, s): return round(s + D - B[i], 2)
def chip6(t): return E(chip_el(t), 0.26)

def honor_block(y=165):
    return text_layer([('c', y, 'AYATULLAH AL-UZMA SAYYID ALI SISTANI (D.Z.)', font(30, 'Black'), GOLDC, 1)])

def s_hook():
    h = fullbox(); ic_heart_sm(h, 540, 1010, 10.0)
    t = fullbox(); ic_tongue_cross(t, 700, 1140, 1.3)
    return [E(scene_bg(540, 1000), 0.0), E(lab('HUKM 06'), 0.0),
            E(text_layer([('c', 300, 'NIYYAT ZUBAAN SE', font(62, 'Black'), WHITE, 0),
                          ('c', 395, 'BOLNA ZAROORI HAI?', font(56, 'Black'), WHITE, 0)]), 0.0),
            E(h, 0.0, zoom=True, floaty=True, shine=True), E(t, R(0, 0.9), sfx='cross'),
            E(text_layer([('c', 1330, 'NAHI!', font(100, 'Black'), (150, 236, 176), 0)]), R(0, 3.2), sfx='pop', pulse=True),
            E(footer_el(), 0.1)]

def s_dil():
    h = fullbox(); glow(h, 540, 950, 300, (250, 214, 124), 70); ic_heart_sm(h, 540, 950, 10.5)
    return [E(scene_bg(540, 950), 0.0), E(lab('NIYYAT KYA HAI?'), 0.0),
            E(text_layer([('c', 340, 'NIYYAT =', font(80, 'Black'), WHITE, 0),
                          ('c', 460, 'DIL KA IRADA', font(80, 'Black'), GOLD, 0)]), 0.0),
            E(h, R(1, 8.0), sfx='shimmer', floaty=True),
            E(text_layer([('c', 1310, '(ZUBAAN KA NAHI)', font(44, 'Black'), (255, 130, 120), 0)]), R(1, 9.4)),
            E(honor_block(1400), R(1, 3.7)),
            chip6('MASALA 929'), E(footer_el(), 0.3)]

def s_paanch():
    items = [('NAMAZ', '929', ic_musalla, 10.2), ('WUZU', '281', ic_glass, 10.9),
             ('GHUSL', 'Q&A', ic_lota, 11.5), ('ROZA', '1529', None, 12.3),
             ('HAJJ IHRAM', 'RULE 177', 'kaaba', 13.3)]
    els = [E(scene_bg(540, 900), 0.0), E(lab('BOLNA ZAROORI NAHI'), 0.0),
           E(text_layer([('c', 320, 'KISI ME BHI NIYYAT', font(52, 'Black'), WHITE, 0),
                         ('c', 405, 'BOLNA ZAROORI NAHI', font(52, 'Black'), GOLD, 0)]), 0.0)]
    pos = [(280, 640), (800, 640), (280, 940), (800, 940), (540, 1240)]
    for k, ((name, mas, fn, t), (cx, y)) in enumerate(zip(items, pos)):
        L = fullbox(); d = ImageDraw.Draw(L)
        d.rounded_rectangle([cx-205, y-105, cx+205, y+105], radius=28, fill=(18, 30, 70, 210), outline=GOLD_LO, width=3)
        if fn == 'kaaba': ic_kaaba(L, cx, y-26)
        elif fn: fn(L, cx, y-26)
        else: ic_moon_sm(L, cx, y-26, 38)
        draw_center(d, cx, y+36, name, font(34, 'Black'), WHITE, tracking=2)
        draw_center(d, cx, y+74, mas, font(24, 'Bold'), GOLDC, tracking=1)
        els.append(E(L, R(2, t), sfx='tick'))
    els.append(E(text_layer([('c', 1425, 'SAB DIL SE', font(44, 'Black'), (150, 236, 176), 0)]), R(2, 15.4), sfx='pop'))
    els += [chip6('AYATULLAH SISTANI D.Z.'), E(footer_el(), 0.3)]
    return els

def s_alfazq():
    q = fullbox(); draw_center(ImageDraw.Draw(q), 540, 640, '?', font(200, 'Black'), GOLDC)
    return [E(scene_bg(540, 800), 0.0), E(lab('SAWAL'), 0.0),
            E(text_layer([('c', 350, 'PHIR KUCH JAGAH', font(58, 'Black'), WHITE, 0),
                          ('c', 445, 'ALFAZ KYUN', font(58, 'Black'), WHITE, 0),
                          ('c', 540, 'BOLTE HAIN?', font(66, 'Black'), GOLD, 0)]), 0.0),
            E(q, R(3, 17.3), sfx='pop', pulse=True),
            E(footer_el(), 0.3)]

def s_alag():
    hd = fullbox(); ic_hands(hd, 320, 800, 1.2)
    kb = fullbox(); ic_kaaba(kb, 760, 810, 1.3)
    return [E(scene_bg(540, 900), 0.0), E(lab('ALAG HUKM'), 0.0),
            E(text_layer([('c', 300, 'YE NIYYAT NAHI,', font(56, 'Black'), WHITE, 0),
                          ('c', 385, 'ALAG HUKM HAIN', font(56, 'Black'), GOLD, 0)]), 0.0),
            E(hd, R(4, 21.9), sfx='pop'),
            E(text_layer([('c', 990, 'NAZR KE ALFAZ', font(48, 'Black'), WHITE, 0)], ), R(4, 22.0)),
            E(kb, R(4, 23.4), sfx='pop'),
            E(text_layer([('c', 1080, 'TALBIYAH:', font(44, 'Black'), WHITE, 0),
                          ('c', 1150, 'LABBAIK ALLAHUMMA LABBAIK', font(46, 'Black'), GOLD, 0)]), R(4, 24.9), sfx='shimmer'),
            chip6('MASALA 2658  |  HAJJ RULE 177'), E(footer_el(), 0.3)]

def s_question():
    h = fullbox(); ic_heart_sm(h, 540, 830, 9.0)
    bk = fullbox(); d = ImageDraw.Draw(bk)
    d.rounded_rectangle([90, 1300, 990, 1460], radius=40, fill=GOLDC)
    draw_center(d, 540, 1322, 'COMMENT MEIN BATAO', font(46, 'Black'), (20, 22, 40), tracking=4)
    return [E(chrome_s('AHKAM SEEKHO'), 0.0), E(h, 0.0, zoom=True, floaty=True, shine=True),
            E(text_layer([('c', 1120, 'AAPKO YE FARQ', font(60, 'Black'), WHITE, 0),
                          ('c', 1210, 'PATA THA?', font(60, 'Black'), GOLD, 0)]), R(5, 27.2), sfx='pop'),
            E(bk, R(5, 28.3), sfx='tick', pulse=True)]

def s_account():
    return account_card(B[6], 2.2, 2.8)

def scenes():
    return [(B[0], B[1], s_hook()), (B[1], B[2], s_dil()), (B[2], B[3], s_paanch()),
            (B[3], B[4], s_alfazq()), (B[4], B[5], s_alag()), (B[5], B[6], s_question()),
            (B[6], B[7], s_account())]

SENT = [("Niyyat zubaan se bolna zaroori hai? Nahi!", 0, 3.6),
        ("Ayatullah al-Uzma Sayyid Ali Sistani (d.z.) ke mutabiq, niyyat dil ka irada hai.", 3.6, 10.2),
        ("Namaz, wuzu, ghusl, roza aur Hajj ka ihram,", 10.2, 14.2),
        ("kisi me bhi niyyat bolna zaroori nahi.", 14.2, 17.0),
        ("Phir kuch jagah alfaz kyun bolte hain?", 17.0, 19.7),
        ("Wo niyyat nahi, alag hukm hain:", 19.7, 21.9),
        ("nazr ke alfaz, aur ihram me Talbiyah, Labbaik Allahumma Labbaik.", 21.9, 26.9),
        ("Aapko ye farq pata tha? Comment mein batao!", 26.9, 29.5)]

def captions():
    w = json.load(open('/tmp/ahkam10/w06c.json'))
    w = w['words'] if isinstance(w, dict) else w
    ow = json.load(open('/tmp/ahkam10/asr_outro.json'))
    words = [(s, e, x) for s, e, x in w] + [(OUTRO_T + s, OUTRO_T + e, x) for s, e, x in ow]
    sent = SENT + [("Isi tarah aur ahkam seekhne ke liye Ahkam Seekho ko follow kijiye.", OUTRO_T - 0.01, OUTRO_T + 4.2)]
    return Captions(build_captions(sent, words))

if __name__ == '__main__':
    sc = scenes()
    if len(sys.argv) > 1 and sys.argv[1] == 'sfx':
        json.dump(collect_sfx(sc), open('/tmp/ahkam10/sfx06c.json', 'w')); print(collect_sfx(sc))
    elif len(sys.argv) > 1 and sys.argv[1] == 'stills':
        import os; os.makedirs('/tmp/ahkam10/st06c', exist_ok=True)
        cap = captions()
        for tt in [float(x) for x in sys.argv[2:]]:
            for a, b, els in sc:
                if a <= tt < b: break
            for e in els: prep_x(e)
            bg = build_bg().convert('RGBA')
            for e in els: paste_x(bg, e, tt - a, tt)
            bg.alpha_composite(make_vignette()); cap.paint(bg, tt)
            bg.convert('RGB').save(f'/tmp/ahkam10/st06c/t{tt:05.2f}.png'); print('still', tt)
    else:
        f0, f1, k = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
        run2(sc, TOTAL, f'/tmp/ahkam10/v6c{k}.mp4', f0, f1, captions=captions())
