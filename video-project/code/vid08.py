import math, sys
sys.path.insert(0, '/tmp/ahkam02')
from engine import *
from icons2 import GOLD_HI, GOLD_LO
from render import _head
import icons2

CX, CY = W//2, 700
def drop(d, cx, cy, s, col):
    d.pieslice([cx-s, cy-s, cx+s, cy+s], 0, 180, fill=col)
    d.polygon([(cx-s+2, cy), (cx+s-2, cy), (cx, cy-s*1.9)], fill=col)

def ibox(): return Image.new('RGBA', (560, 560), (0,0,0,0))

def anim_falling_drops(K=18):
    fr = []
    for k in range(K):
        im = ibox(); d = ImageDraw.Draw(im)
        for i in range(3):
            y = (k*(560//K) + i*190) % 560
            drop(d, 280 + (i-1)*70, y, 16, BLUE)
        p = k / K
        rw = 40 + 130*p
        d.ellipse([280-rw, 470-rw//5, 280+rw, 470+rw//5], outline=(*BLUE, int(200*(1-p))), width=5)
        fr.append(im)
    return fr

def anim_rising_water(K=16):
    fr = []
    mask = Image.new('L', (560,560), 0)
    ImageDraw.Draw(mask).ellipse([280-120, 280-120, 280+120, 280+120], fill=255)
    for k in range(K):
        im = ibox()
        lvl = 400 - 300 * ((k % K) / (K-1))
        fill = Image.new('RGBA', (560,560), (0,0,0,0))
        ImageDraw.Draw(fill).rectangle([0, lvl, 560, 560], fill=(*BLUE, 170))
        fill.putalpha(Image.composite(fill.split()[3], Image.new('L',(560,560),0), mask))
        im.alpha_composite(fill)
        fr.append(im)
    return fr

def anim_arrow_down(K=14):
    fr = []
    for k in range(K):
        im = ibox(); d = ImageDraw.Draw(im)
        y = 90 + (380 * k / (K-1))
        d.line([(430, y-46), (430, y)], fill=GOLD, width=10)
        d.polygon([(430-24, y-6), (430+24, y-6), (430, y+34)], fill=GOLD)
        fr.append(im)
    return fr

def anim_wrist_x(K=12):
    fr = []
    for k in range(K):
        im = ibox(); d = ImageDraw.Draw(im)
        a = int(120 + 135 * abs(math.sin(math.pi * k / (K-1))))
        for sgn in (-1, 1):
            d.line([(280-40*sgn, 300-40), (280+40*sgn, 300+40)], fill=(*RED, a), width=16)
        fr.append(im)
    return fr

def anim_wash_seq(K=9):
    fr = []
    for k in range(K):
        im = ibox(); d = ImageDraw.Draw(im)
        stage = (k // 3) % 3 + 1
        for i in range(3):
            col = GOLD if i < stage else (70, 74, 104)
            if stage == 3 and i == 2 and k >= 6: col = RED
            drop(d, 170 + i*110, 120, 26, col)
        fr.append(im)
    return fr

def anim_polish_drip(K=16):
    fr = []
    for k in range(K):
        im = ibox(); d = ImageDraw.Draw(im)
        y = 150 + (260 * k / (K-1))
        drop(d, 380, y, 14, (232, 120, 140))
        fr.append(im)
    return fr

def base_water(): return icons2.d_waterdrop()
def base_face(): return icons2.d_face()
def base_arm(): return icons2.d_forearm()
def base_palm(): return icons2.d_palm()
def base_polish(): return icons2.d_polish()

def end_card(q1, q2):
    ic = icons2.d_mosque()
    glow = layer(); dg = ImageDraw.Draw(glow)
    dg.pieslice([CX-46, 780, CX+46, 900], 180, 360, fill=(255,226,150,255))
    dg.rectangle([CX-46, 840, CX+46, 900], fill=(255,226,150,255))
    btn = layer(); db = ImageDraw.Draw(btn)
    bw, bh = 460, 110; bx, by = CX-bw//2, 1425
    db.rounded_rectangle([bx, by, bx+bw, by+bh], radius=bh//2, fill=GOLD)
    draw_center(db, CX, by+22, '+  FOLLOW', font(52,'Bold'), (20,22,40), tracking=4)
    return [elem(chrome_s('AHKAM SEEKHO'), 0.22),
            elem(ic, 0.0, zoom=True, floaty=True, shine=True),
            elem(glow, 0.30, flicker=True),
            elem(text_layer([('c',1120,q1,font(64,'Black'),WHITE,0),
                             ('c',1220,q2,font(64,'Black'),GOLD,0)]), 0.12),
            elem(btn, 0.35, pulse=True)]

def card(label, name, gloss, chip, basef, animf, frate=10, gloss_size=52):
    els = [elem(chrome_s(label, chip=False, dots=int(label.split(' ')[1].split('/')[0])), 0.22)]
    L = basef()
    els.append(elem(L, 0.0, floaty=True, fper=2.6, famp=5))
    e = elem(None, 0.15)
    e['frames'] = animf()
    e['frate'] = frate; e['acx'] = CX; e['acy'] = CY
    els.append(e)
    items = [('c', 1150, name, font(66 if len(name) <= 18 else 56,'Black'), WHITE, 0),
             ('c', 1150+96, gloss, font(gloss_size,'SemiBold'), GOLD, 0)]
    ch = chrome_s(None, chip=False, footer=True)
    dd = ImageDraw.Draw(ch)
    dd.line([(CX-70, 1415), (CX+70, 1415)], fill=(120,124,150), width=3)
    els.append(elem(text_layer(items), 0.14))
    chp = layer(); add_chip(chp, text=chip, y=1480)
    els.append(elem(chp, 0.24))
    els.append(elem(ch, 0.26))
    return els

GREEN = (96, 214, 132)
AR = '/usr/share/fonts/truetype/noto/NotoNaskhArabic-Bold.ttf'
def arfont(size):
    return ImageFont.truetype(AR, max(8, int(round(size * 1.12))), layout_engine=ImageFont.Layout.RAQM)

def wrap_words(text, f, maxw, rtl=False):
    words = text.split()
    lines, cur = [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        ln = f.getlength(t, direction='rtl') if rtl else text_w(f, t)
        if ln <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def ar_block(text, y, size=34, col=WHITE, maxw=940):
    L = layer(); d = ImageDraw.Draw(L)
    f = arfont(size)
    for i, ln in enumerate(wrap_words(text, f, maxw, rtl=True)):
        w_ = f.getlength(ln, direction='rtl')
        d.text((CX - w_/2, y + i*int((size+22)*1.12)), ln, font=f, fill=col, direction='rtl', language='ar')
    return L

def lat_lines(text, y, size=26, col=(190, 196, 216), maxw=940, weight='SemiBold'):
    L = layer(); d = ImageDraw.Draw(L)
    f = font(size, weight)
    for i, ln in enumerate(wrap_words(text, f, maxw)):
        draw_center(d, CX, y + i*int((size+12)*1.12), ln, f, col)
    return L

def hawala_line(text, y=1082, size=23):
    while size > 15 and text_w(font(size), text) > 985:
        size -= 1
    return text_layer([('c', y, text, font(size), (170, 176, 200), 0)])

def tag_pill(text, fill, y=1362, size=28, tcol=(20, 22, 40)):
    L = layer(); d = ImageDraw.Draw(L)
    while size > 18 and tracked_w(font(size), text, 1) + 56 > 1000:
        size -= 1
    f = font(size)
    tw = tracked_w(font(size), text, 1)
    pw, ph = tw + 56, 58
    x0 = CX - pw/2
    d.rounded_rectangle([x0, y, x0+pw, y+ph], radius=ph//2, fill=fill)
    draw_center(d, CX, y+12, text, f, tcol, tracking=1)
    return L

def anim_arrow(color, up=False, K=14):
    fr = []
    for k in range(K):
        im = ibox(); d = ImageDraw.Draw(im)
        y = 90 + (380 * k / (K-1))
        if up: y = 470 - (380 * k / (K-1))
        d.line([(430, y+46 if up else y-46), (430, y)], fill=color, width=10)
        if up: d.polygon([(430-24, y+6), (430+24, y+6), (430, y-34)], fill=color)
        else: d.polygon([(430-24, y-6), (430+24, y-6), (430, y+34)], fill=color)
        fr.append(im)
    return fr

def side_half(side):
    L = layer(); d = ImageDraw.Draw(L)
    x0, x1 = (CX, CX+74) if side == 'R' else (CX-74, CX)
    d.rounded_rectangle([x0, CY-198, x1, CY+185], radius=28, fill=(250, 212, 124, 95))
    return L

def anim_pour(side, K=12):
    fr = []
    for k in range(K):
        im = ibox(); d = ImageDraw.Draw(im)
        xc = 280+42 if side == 'R' else 280-42
        for i in range(3):
            y = (k*(520//K) + i*170) % 520
            drop(d, xc+(i-1)*24, y, 12, BLUE)
        fr.append(im)
    return fr

def tip_marker():
    L = layer(); d = ImageDraw.Draw(L)
    d.ellipse([CX-16, CY+192, CX+16, CY+224], fill=GOLD_HI)
    d.ellipse([CX-100, CY-226, CX-42, CY-168], outline=GOLD_HI, width=4)
    return L

ARB = '\u0641\u064e\u0631\u064e\u0636\u064e \u0627\u0644\u0644\u0651\u064e\u0647\u064f \u0639\u064e\u0644\u064e\u0649 \u0627\u0644\u0646\u0651\u0650\u0633\u064e\u0627\u0621\u0650 \u0641\u0650\u064a \u0627\u0644\u0652\u0648\u064f\u0636\u064f\u0648\u0621\u0650 \u0644\u0650\u0644\u0635\u0651\u064e\u0644\u0627\u0629\u0650 \u0623\u064e\u0646\u0652 \u064a\u064e\u0628\u0652\u062a\u064e\u062f\u0650\u0626\u0652\u0646\u064e \u0628\u0650\u0628\u064e\u0627\u0637\u0650\u0646\u0650 \u0623\u064e\u0630\u0652\u0631\u064f\u0639\u0650\u0647\u0650\u0646\u0651\u064e \u0648\u064e\u0641\u0650\u064a \u0627\u0644\u0631\u0651\u0650\u062c\u064e\u0627\u0644\u0650 \u0628\u0650\u0638\u064e\u0627\u0647\u0650\u0631\u0650 \u0627\u0644\u0630\u0651\u0650\u0631\u064e\u0627\u0639\u0650'
TARJUMA = 'Allah ne wuzu me aurton ke liye muqarrar kiya ke wo bazuon ke andar ki taraf se shuru karein aur mardon ke liye bazu ke bahar ki taraf se.'
HAWALA = "HAWALA: AL-KAFI JILD 3, HADEES 6 (REWAYAAT #132) - WASA'IL AL-SHIA, SECTION 8, BAB 40"
CHIP_KAFI = "IMAM REZA A.S. - AL-KAFI HADEES 6 + WASA'IL BAB 40"
TAG_MUST = 'MUSTAHAB: MARD/AURAT KA TAREEQA (WAJIB NAHI)'
TAG_WAJIB = 'WAJIB: KOHNI SE UNGLIYON KE SIRE TAK'

def frame_anim(frames, frate, t0):
    e = elem(None, t0)
    e['frames'] = frames; e['frate'] = frate; e['acx'] = CX; e['acy'] = CY
    return e

def tareeqa_scene(a, b, side, spans):
    els = [elem(chrome_s('GHALTI 02/05', chip=False, dots=2), 0.22),
           elem(icons2.d_forearm(), 0.0, floaty=True, fper=2.6, famp=5),
           elem(side_half(side), 0.15, flicker=True),
           frame_anim(anim_pour(side), 9, 0.30),
           elem(ar_block(ARB, 962, 34), 0.20),
           elem(hawala_line(HAWALA), 0.24),
           elem(lat_lines(TARJUMA, 1122, 26), 0.26),
           elem(text_layer([('r', 1256, spans, font(38, 'Bold'))]), 0.30),
           elem(tag_pill(TAG_MUST, GOLD), 0.34)]
    chp = layer(); add_chip(chp, text=CHIP_KAFI, y=1480)
    els.append(elem(chp, 0.38))
    els.append(elem(chrome_s(None, chip=False, footer=True), 0.42))
    return (a, b, els)

def scenes():
    S = []
    S.append((0.0, 3.1, [
        elem(chrome_s('WUZU KI 5 GHALTIYAN'), 0.20),
        elem(base_water(), 0.0, zoom=True, floaty=True),
        frame_anim(anim_falling_drops(), 12, 0.15),
        elem(text_layer([('c',1130,'Kya aap bhi ye',font(78,'Black'),WHITE,0),
                         ('c',1235,'5 ghaltiyan',font(78,'Black'),GOLD,0),
                         ('c',1340,'karte hain?',font(78,'Black'),WHITE,0)]), 0.12),
        elem(chrome_s(None, chip=False, footer=True), 0.26)]))
    S.append((3.1, 8.15, card('GHALTI 01/05', 'Chehra sukha reh jaye', 'Wuzu batil hai!', 'SISTANI  -  MASALA 236', base_face, anim_rising_water, 8)))
    # G02 sub A: bazu neeche se upar = batil
    els = [elem(chrome_s('GHALTI 02/05', chip=False, dots=2), 0.22),
           elem(icons2.d_forearm(), 0.0, floaty=True, fper=2.6, famp=5),
           frame_anim(anim_arrow(RED, up=True), 8, 0.15),
           frame_anim(anim_wrist_x(), 7, 0.40),
           elem(text_layer([('c', 1150, 'Bazu neeche se upar dhona', font(56, 'Black'), WHITE, 0),
                            ('c', 1150+98, 'Wuzu batil hai!', font(52, 'SemiBold'), GOLD, 0)]), 0.14)]
    chp = layer(); add_chip(chp, text='SISTANI  -  MASALA 242', y=1480)
    els.append(elem(chp, 0.24))
    els.append(elem(chrome_s(None, chip=False, footer=True), 0.26))
    S.append((8.15, 12.25, els))
    # G02 sub B: kohni se sire tak WAJIB
    els = [elem(chrome_s('GHALTI 02/05', chip=False, dots=2), 0.22),
           elem(icons2.d_forearm(), 0.0, floaty=True, fper=2.6, famp=5),
           elem(tip_marker(), 0.18),
           frame_anim(anim_arrow(GREEN), 8, 0.30),
           elem(text_layer([('c', 1150, 'Kohni se ungliyon ke sire tak dhono', font(44, 'Black'), WHITE, 0)]), 0.14),
           elem(tag_pill(TAG_WAJIB, GREEN), 0.24)]
    chp = layer(); add_chip(chp, text='SISTANI  -  MASALA 244 AUR 246', y=1480)
    els.append(elem(chp, 0.28))
    els.append(elem(chrome_s(None, chip=False, footer=True), 0.30))
    S.append((12.25, 18.40, els))
    # G02 sub C/D: mard/aurat tareeqa (mustahab)
    S.append(tareeqa_scene(18.40, 23.49, 'R', [('MARD: ', GOLD), ('PEHLI BAAR - BAHAR KI TARAF (ZAHIR)', WHITE)]))
    S.append(tareeqa_scene(23.49, 25.90, 'L', [('MARD: ', GOLD), ('DOOSRI BAAR - ANDAR KI TARAF (BATIN)', WHITE)]))
    S.append(tareeqa_scene(25.90, 29.27, 'L', [('AURAT: ', GOLD), ('PEHLI BAAR - ANDAR KI TARAF (BATIN)', WHITE)]))
    S.append(tareeqa_scene(29.27, 31.08, 'R', [('AURAT: ', GOLD), ('DOOSRI BAAR - BAHAR KI TARAF (ZAHIR)', WHITE)]))
    S.append((31.08, 35.68, card('GHALTI 03/05', 'Sirf kalaiyon tak dhona', 'Wuzu batil hai!', 'SISTANI  -  MASALA 246', base_arm, anim_wrist_x, 7)))
    S.append((35.68, 44.98, card('GHALTI 04/05', 'Teen baar dhona', '1 wajib, 2 mustahab, 3+ haram', 'SISTANI  -  MASALA 247', base_palm, anim_wash_seq, 6, gloss_size=46)))
    S.append((44.98, 49.48, card('GHALTI 05/05', 'Nail polish lagi ho', 'Haath ke liye pehle hatao', 'SISTANI  -  Q&A  NAIL POLISH', base_polish, anim_polish_drip, 9, gloss_size=48)))
    S.append((49.48, 54.48, end_card('Kaun si ghalti karte the?', 'Comment karo')))
    return S

if __name__ == '__main__':
    run(scenes(), 54.48, '/tmp/ahkam08/video.mp4')
