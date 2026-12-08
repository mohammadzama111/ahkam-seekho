# Video 03 V2: Bhool kar khane se roza. Hook-first, v2 standard.
import json, sys
sys.path.insert(0, '/tmp/ahkam02')
from vcommon import *
from vid10s2 import mask_rr, mark_tick, mark_cross, head_side, GOLDC, GREEN, RED
from icons3 import ic_glass, ic_clock, ic_sunrise, GOLD_LO

FLOOR = 1470
TOTAL = 37.0
B = [0.0, 3.25, 9.45, 16.05, 22.45, 28.95, 32.5, TOTAL]
OUTRO_T = 32.6
def R(i, s): return round(s + D - B[i], 2)
def chip3(t): return E(chip_el(t), 0.26)

def honor_block(y=165):
    """Full Sistani honorific, two lines, gold."""
    return text_layer([('c', y, 'AYATULLAH AL-UZMA SAYYID ALI SISTANI (D.Z.)', font(30, 'Black'), GOLDC, 1)])

def ic_plate(L, x, y):
    d = ImageDraw.Draw(L)
    d.ellipse([x-52, y-16, x+52, y+26], fill=(220, 224, 240), outline=(150, 156, 180), width=3)
    d.pieslice([x-34, y-30, x+34, y+18], 180, 360, fill=(238, 226, 196))
    for dx, dy in ((-12, -12), (4, -18), (14, -8)):
        d.ellipse([x+dx-4, y+dy-4, x+dx+4, y+dy+4], fill=(206, 188, 150))

def s_hook():
    sc = fullbox(); floor_band(sc, FLOOR); floor_shadow(sc, 540, FLOOR-6, 230, 26)
    g = fullbox(); ic_glass(g, 540, 1010)
    q = fullbox(); d = ImageDraw.Draw(q)
    draw_center(d, 540, 900, '?', font(120, 'Black'), (255, 130, 120))
    return [E(scene_bg(540, 1000), 0.0), E(lab('HUKM 03'), 0.0),
            E(text_layer([('c', 320, 'BHOOL KAR PAANI', font(64, 'Black'), WHITE, 0),
                          ('c', 415, 'PI LIYA?', font(80, 'Black'), GOLD, 0),
                          ('c', 530, 'ROZA TOOT GAYA?', font(62, 'Black'), (255, 130, 120), 0)]), 0.0),
            E(sc, 0.0), E(g, 0.0, zoom=True, floaty=True, shine=True),
            E(q, R(0, 1.75), sfx='pop', pulse=True),
            E(footer_el(), 0.1)]

def s_jawab():
    sc = fullbox(); floor_band(sc, FLOOR)
    g = fullbox(); glow(g, 540, 1050, 280, (150, 236, 176), 60); ic_glass(g, 540, 1050)
    tk = fullbox(); mark_tick(tk, 540, 870, 90)
    return [E(scene_bg(540, 1000), 0.0), E(lab('JAWAB'), 0.0),
            E(text_layer([('c', 350, 'NAHI!', font(110, 'Black'), (150, 236, 176), 0)]), 0.0),
            E(sc, 0.0), E(g, 0.1, floaty=True),
            E(tk, R(1, 3.6), sfx='tick', pulse=True),
            E(text_layer([('c', 1290, 'ROZA NAHI TOOTTA', font(64, 'Black'), GOLD, 0)]), R(1, 7.8), sfx='pop'),
            E(honor_block(1400), R(1, 4.3)),
            chip3('MASALA 1623'), E(footer_el(), 0.3)]

def s_hukm1():
    sc = fullbox(); floor_band(sc, FLOOR)
    pr = fullbox(); head_side(pr, 420, 1000, 120)
    q = fullbox(); draw_center(ImageDraw.Draw(q), 420, 830, '?', font(90, 'Black'), (190, 196, 216))
    g = fullbox(); ic_glass(g, 720, 1060)
    tk = fullbox(); mark_tick(tk, 540, 1330, 70)
    return [E(scene_bg(540, 1000), 0.0), E(lab('HUKM 1 / 3'), 0.0),
            E(text_layer([('c', 330, 'YAAD HI NAHI THA', font(64, 'Black'), WHITE, 0),
                          ('c', 430, 'AUR BHOOL KAR KHAYA', font(52, 'Black'), WHITE, 0)]), 0.0),
            E(sc, 0.0), E(pr, 0.1, floaty=True, fper=4.0, famp=3), E(q, 0.4),
            E(g, R(2, 13.4), sfx='pop'),
            E(tk, R(2, 14.9), sfx='tick', pulse=True),
            E(text_layer([('c', 1450, 'ROZA SAHI HAI', font(56, 'Black'), (150, 236, 176), 0)]), R(2, 15.0)),
            chip3('AYATULLAH SISTANI D.Z.  -  MASALA 1623'), E(footer_el(), 0.3)]

def s_hukm2():
    sc = fullbox(); floor_band(sc, FLOOR)
    ck = fullbox(); ic_clock(ck, 360, 990, 90)
    pl = fullbox(); ic_plate(pl, 720, 1020)
    x = fullbox(); icons3.big_x(x, 540, 1000, 150, (228, 84, 84, 235), 28)
    return [E(scene_bg(540, 1000), 0.0), E(lab('HUKM 2 / 3'), 0.0),
            E(text_layer([('c', 330, 'PATA HO +', font(60, 'Black'), WHITE, 0),
                          ('c', 425, 'JAAN BOOJH KAR', font(60, 'Black'), WHITE, 0)]), 0.0),
            E(sc, 0.0), E(ck, R(3, 17.7), sfx='pop'), E(pl, R(3, 20.0), sfx='pop'),
            E(x, R(3, 20.8), sfx='cross', pulse=True),
            E(text_layer([('c', 1300, 'ROZA TOOTTA HAI', font(60, 'Black'), (255, 130, 120), 0)]), R(3, 21.0)),
            chip3('AYATULLAH SISTANI D.Z.  -  MASALA 1552'), E(footer_el(), 0.3)]

def s_hukm3():
    sc = fullbox(); floor_band(sc, FLOOR)
    sr = fullbox(); ic_sunrise(sr, 540, 1000, 130)
    return [E(scene_bg(540, 1000), 0.0), E(lab('HUKM 3 / 3'), 0.0),
            E(text_layer([('c', 320, 'JANABAT ME SUBAH KI', font(52, 'Black'), WHITE, 0),
                          ('c', 410, 'AZAAN TAK GHUSL NA KARNA', font(46, 'Black'), WHITE, 0)]), 0.0),
            E(sc, 0.0), E(sr, R(4, 24.5), sfx='shimmer', floaty=True),
            E(text_layer([('c', 1250, 'ALAG HUKM HAI', font(62, 'Black'), GOLD, 0),
                          ('c', 1340, '(KHANE PEENE KA HUKM NAHI)', font(30, 'Bold'), (190, 196, 216), 0)]), R(4, 27.4), sfx='pop'),
            chip3('AYATULLAH SISTANI D.Z.  -  MASALA 1623'), E(footer_el(), 0.3)]

def s_question():
    g = fullbox(); ic_glass(g, 540, 830)
    bk = fullbox(); d = ImageDraw.Draw(bk)
    d.rounded_rectangle([90, 1300, 990, 1460], radius=40, fill=GOLDC)
    draw_center(d, 540, 1322, 'COMMENT MEIN BATAO', font(46, 'Black'), (20, 22, 40), tracking=4)
    return [E(chrome_s('AHKAM SEEKHO'), 0.0), E(g, 0.0, zoom=True, floaty=True, shine=True),
            E(text_layer([('c', 1060, 'AAPNE KABHI BHOOL KAR', font(54, 'Black'), WHITE, 0),
                          ('c', 1150, 'ROZE ME KUCH KHAYA?', font(52, 'Black'), GOLD, 0)]), R(5, 29.2), sfx='pop'),
            E(bk, R(5, 31.3), sfx='tick', pulse=True)]

def s_account():
    return account_card(B[6], 2.2, 2.8)

def scenes():
    return [(B[0], B[1], s_hook()), (B[1], B[2], s_jawab()), (B[2], B[3], s_hukm1()),
            (B[3], B[4], s_hukm2()), (B[4], B[5], s_hukm3()), (B[5], B[6], s_question()),
            (B[6], B[7], s_account())]

SENT = [("Bhool kar paani pi liya. Kya roza toot gaya?", 0, 3.2),
        ("Nahi! Ayatullah al-Uzma Sayyid Ali Sistani (d.z.) ke mutabiq, roza nahi tootta.", 3.2, 9.4),
        ("Pehla hukm: roze ka yaad hi nahi tha, aur bhool kar khaya ya piya, to roza sahi hai.", 9.4, 16.0),
        ("Doosra hukm: roze ka pata ho aur jaan boojh kar khao ya piyo, to roza tootta hai.", 16.0, 22.4),
        ("Teesra hukm: ye khane peene ka hukm hai. Janabat me subah ki azaan tak ghusl na karna, alag hukm hai.", 22.4, 28.9),
        ("Aapne kabhi bhool kar roze me kuch khaya? Comment mein batao!", 28.9, 32.45)]

def captions():
    w = json.load(open('/tmp/ahkam10/w03.json'))
    w = w['words'] if isinstance(w, dict) else w
    ow = json.load(open('/tmp/ahkam10/asr_outro.json'))
    words = [(s, e, x) for s, e, x in w] + [(OUTRO_T + s, OUTRO_T + e, x) for s, e, x in ow]
    sent = SENT + [("Isi tarah aur ahkam seekhne ke liye Ahkam Seekho ko follow kijiye.", OUTRO_T - 0.01, OUTRO_T + 4.2)]
    return Captions(build_captions(sent, words))

if __name__ == '__main__':
    sc = scenes()
    if len(sys.argv) > 1 and sys.argv[1] == 'sfx':
        json.dump(collect_sfx(sc), open('/tmp/ahkam10/sfx03.json', 'w')); print(collect_sfx(sc))
    elif len(sys.argv) > 1 and sys.argv[1] == 'stills':
        import os; os.makedirs('/tmp/ahkam10/st03', exist_ok=True)
        cap = captions()
        for tt in [float(x) for x in sys.argv[2:]]:
            for a, b, els in sc:
                if a <= tt < b: break
            for e in els: prep_x(e)
            bg = build_bg().convert('RGBA')
            for e in els: paste_x(bg, e, tt - a, tt)
            bg.alpha_composite(make_vignette()); cap.paint(bg, tt)
            bg.convert('RGB').save(f'/tmp/ahkam10/st03/t{tt:05.2f}.png'); print('still', tt)
    else:
        f0, f1, k = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
        run2(sc, TOTAL, f'/tmp/ahkam10/v3c{k}.mp4', f0, f1, captions=captions())
