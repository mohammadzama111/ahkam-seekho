# Video 05B V2: Niyyat kahan wajib. Hook-first, v2 standard.
import json, sys
sys.path.insert(0, '/tmp/ahkam02')
from vcommon import *
from vid10s2 import mask_rr, mark_tick, mark_cross, GOLDC, GREEN, RED
from icons3 import (ic_heart_sm, ic_tongue_cross, ic_clock, ic_calendar, ic_moon_sm,
                    ic_musalla, ic_lota, ic_glass, GOLD_LO)

FLOOR = 1470
TOTAL = 39.4
B = [0.0, 3.95, 14.65, 20.15, 24.35, 32.55, 34.95, TOTAL]
OUTRO_T = 35.05
def R(i, s): return round(s + D - B[i], 2)
def chip5(t): return E(chip_el(t), 0.26)

def honor_block(y=165):
    return text_layer([('c', y, 'AYATULLAH AL-UZMA SAYYID ALI SISTANI (D.Z.)', font(30, 'Black'), GOLDC, 1)])

def s_hook():
    h = fullbox(); ic_heart_sm(h, 540, 1000, 10.0)
    t = fullbox(); ic_tongue_cross(t, 700, 1130, 1.3)
    return [E(scene_bg(540, 1000), 0.0), E(lab('HUKM 05'), 0.0),
            E(text_layer([('c', 300, 'EK NAMAZ KI NIYYAT', font(58, 'Black'), WHITE, 0),
                          ('c', 390, 'ZUBAAN SE BOLNA', font(58, 'Black'), WHITE, 0),
                          ('c', 480, 'MANA HAI', font(72, 'Black'), (255, 130, 120), 0)]), 0.0),
            E(h, 0.0, zoom=True, floaty=True, shine=True), E(t, R(0, 1.5), sfx='cross'),
            E(text_layer([('c', 1330, 'KAUN SI?', font(88, 'Black'), GOLD, 0)]), R(0, 3.75), sfx='pop', pulse=True),
            E(footer_el(), 0.1)]

def s_jawab():
    h = fullbox(); glow(h, 540, 700, 240, (250, 214, 124), 70); ic_heart_sm(h, 540, 700, 7.0)
    t = fullbox(); ic_tongue_cross(t, 540, 1060, 1.5)
    tk = fullbox(); mark_tick(tk, 300, 700, 44)
    return [E(scene_bg(540, 900), 0.0), E(lab('JAWAB'), 0.0),
            E(text_layer([('c', 300, 'NAMAZ-E-EHTIYAT', font(72, 'Black'), GOLD, 0)]), 0.0),
            E(h, R(1, 3.95), floaty=True), E(tk, R(1, 10.0), sfx='tick', pulse=True),
            E(text_layer([('c', 830, 'SALAAM KE FAURAN BAAD', font(48, 'Black'), WHITE, 0),
                          ('c', 900, 'NIYYAT WAJIB', font(48, 'Black'), (150, 236, 176), 0)]), R(1, 10.0)),
            E(t, R(1, 12.9), sfx='cross', pulse=True),
            E(text_layer([('c', 1170, 'ZUBAAN SE NAHI BOLNI', font(48, 'Black'), (255, 130, 120), 0)]), R(1, 13.0)),
            E(honor_block(1290), R(1, 5.7)),
            chip5('MASALA 1201, 1202'), E(footer_el(), 0.3)]

def s_chaar():
    items = [('NAMAZ', ic_musalla, 15.2, '929'), ('WUZU', ic_glass, 16.2, '281'),
             ('GHUSL', ic_lota, 16.8, '357'), ('ROZA', None, 17.7, '1529')]
    els = [E(scene_bg(540, 900), 0.0), E(lab('NIYYAT ZAROORI'), 0.0),
           E(text_layer([('c', 320, 'IN SAB ME NIYYAT', font(56, 'Black'), WHITE, 0),
                         ('c', 410, 'ZAROORI HAI', font(56, 'Black'), GOLD, 0)]), 0.0)]
    for k, (name, fn, t, mas) in enumerate(items):
        cx = 280 if k % 2 == 0 else 800
        y = 640 + (k // 2) * 300
        L = fullbox(); d = ImageDraw.Draw(L)
        d.rounded_rectangle([cx-200, y-110, cx+200, y+110], radius=30, fill=(18, 30, 70, 210), outline=GOLD_LO, width=3)
        if fn: fn(L, cx, y-30)
        else: ic_moon_sm(L, cx, y-30, 40)
        draw_center(d, cx, y+42, name, font(38, 'Black'), WHITE, tracking=3)
        draw_center(d, cx, y+84, mas if name != 'WUZU' else '281 (6TH SHART)', font(24, 'Bold'), GOLDC, tracking=1)
        els.append(E(L, R(2, t), sfx='tick'))
    els.append(E(text_layer([('c', 1310, 'SAB ME NIYYAT ZAROORI', font(52, 'Black'), (150, 236, 176), 0)]), R(2, 19.2), sfx='pop'))
    els += [chip5('AYATULLAH SISTANI D.Z.'), E(footer_el(), 0.3)]
    return els

def s_zuhr():
    c1 = fullbox(); ic_clock(c1, 340, 950, 110, 12, 0)
    c2 = fullbox(); ic_clock(c2, 740, 950, 110, 3, 30)
    return [E(scene_bg(540, 950), 0.0), E(lab('TAY KARO'), 0.0),
            E(text_layer([('c', 330, 'ZUHR YA ASR?', font(68, 'Black'), GOLD, 0)]), 0.0),
            E(c1, R(3, 20.1), sfx='pop'), E(c2, R(3, 21.2), sfx='pop'),
            E(text_layer([('c', 1210, 'KAUN SI NAMAZ,', font(52, 'Black'), WHITE, 0),
                          ('c', 1290, 'TAY KARNA ZAROORI', font(52, 'Black'), (150, 236, 176), 0)]), R(3, 21.8), sfx='tick'),
            chip5('AYATULLAH SISTANI D.Z.  -  MASALA 930'), E(footer_el(), 0.3)]

def s_roza():
    cal = fullbox(); ic_calendar(cal, 300, 760, )
    mn = fullbox(); ic_moon_sm(mn, 780, 760, 90)
    tk = fullbox(); mark_tick(tk, 300, 950, 40)
    x = fullbox(); icons3.big_x(x, 780, 960, 90, (228, 84, 84, 235), 20)
    return [E(scene_bg(540, 900), 0.0), E(lab('ROZE KI NIYYAT'), 0.0),
            E(text_layer([('c', 320, 'QAZA / KAFFARAH ROZA:', font(46, 'Black'), WHITE, 0),
                          ('c', 400, 'TAY KARNA ZAROORI', font(46, 'Black'), (150, 236, 176), 0)]), 0.0),
            E(cal, R(4, 24.3), sfx='pop'), E(tk, R(4, 28.0), sfx='tick'),
            E(text_layer([('c', 1070, 'RAMZAN KE ROZE ME', font(46, 'Black'), WHITE, 0),
                          ('c', 1150, '"RAMZAN HAI" KEHNA', font(46, 'Black'), WHITE, 0),
                          ('c', 1230, 'ZAROORI NAHI', font(52, 'Black'), (255, 130, 120), 0)]), R(4, 28.2)),
            E(mn, R(4, 28.7), sfx='shimmer'), E(x, R(4, 31.6), sfx='cross', pulse=True),
            chip5('AYATULLAH SISTANI D.Z.  -  MASALA 1529, 1534'), E(footer_el(), 0.3)]

def s_question():
    h = fullbox(); ic_heart_sm(h, 540, 830, 9.0)
    bk = fullbox(); d = ImageDraw.Draw(bk)
    d.rounded_rectangle([90, 1300, 990, 1460], radius=40, fill=GOLDC)
    draw_center(d, 540, 1322, 'COMMENT MEIN BATAO', font(46, 'Black'), (20, 22, 40), tracking=4)
    return [E(chrome_s('AHKAM SEEKHO'), 0.0), E(h, 0.0, zoom=True, floaty=True, shine=True),
            E(text_layer([('c', 1120, 'AAPKO YE FARQ', font(60, 'Black'), WHITE, 0),
                          ('c', 1210, 'PATA THA?', font(60, 'Black'), GOLD, 0)]), R(5, 32.9), sfx='pop'),
            E(bk, R(5, 33.9), sfx='tick', pulse=True)]

def s_account():
    return account_card(B[6], 2.2, 2.8)

def scenes():
    return [(B[0], B[1], s_hook()), (B[1], B[2], s_jawab()), (B[2], B[3], s_chaar()),
            (B[3], B[4], s_zuhr()), (B[4], B[5], s_roza()), (B[5], B[6], s_question()),
            (B[6], B[7], s_account())]

SENT = [("Ek namaz ki niyyat zubaan se bolna mana hai. Kaun si?", 0, 3.9),
        ("Namaz-e-Ehtiyat. Ayatullah al-Uzma Sayyid Ali Sistani (d.z.) ke mutabiq,", 3.9, 10.0),
        ("salaam ke fauran baad uski niyyat wajib hai, lekin zubaan se nahi bolni.", 10.0, 14.6),
        ("Ab baaki: namaz, wuzu, ghusl aur roza, in sab me niyyat zaroori hai.", 14.6, 20.1),
        ("Zuhr aur Asr me ye tay karna zaroori hai ke kaun si namaz hai.", 20.1, 24.3),
        ("Qaza ya kaffarah ka roza ho, to niyyat me tay karna zaroori hai.", 24.3, 28.2),
        ("Lekin Ramzan ke roze me ye Ramzan ka roza hai kehna zaroori nahi.", 28.2, 32.5),
        ("Aapko ye farq pata tha? Comment mein batao!", 32.5, 34.9)]

def captions():
    w = json.load(open('/tmp/ahkam10/w05b.json'))
    w = w['words'] if isinstance(w, dict) else w
    ow = json.load(open('/tmp/ahkam10/asr_outro.json'))
    words = [(s, e, x) for s, e, x in w] + [(OUTRO_T + s, OUTRO_T + e, x) for s, e, x in ow]
    sent = SENT + [("Isi tarah aur ahkam seekhne ke liye Ahkam Seekho ko follow kijiye.", OUTRO_T - 0.01, OUTRO_T + 4.2)]
    return Captions(build_captions(sent, words))

if __name__ == '__main__':
    sc = scenes()
    if len(sys.argv) > 1 and sys.argv[1] == 'sfx':
        json.dump(collect_sfx(sc), open('/tmp/ahkam10/sfx05b.json', 'w')); print(collect_sfx(sc))
    elif len(sys.argv) > 1 and sys.argv[1] == 'stills':
        import os; os.makedirs('/tmp/ahkam10/st05b', exist_ok=True)
        cap = captions()
        for tt in [float(x) for x in sys.argv[2:]]:
            for a, b, els in sc:
                if a <= tt < b: break
            for e in els: prep_x(e)
            bg = build_bg().convert('RGBA')
            for e in els: paste_x(bg, e, tt - a, tt)
            bg.alpha_composite(make_vignette()); cap.paint(bg, tt)
            bg.convert('RGB').save(f'/tmp/ahkam10/st05b/t{tt:05.2f}.png'); print('still', tt)
    else:
        f0, f1, k = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
        run2(sc, TOTAL, f'/tmp/ahkam10/v5c{k}.mp4', f0, f1, captions=captions())
