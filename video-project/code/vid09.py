import math, sys
sys.path.insert(0, '/tmp/ahkam02')
from engine import *
from render import _head, icon_mosque, icon_heart
from vid08 import drop
import icons2

def end_card(q1, q2):
    ic = icons2.d_mosque()
    glow = layer(); dg = ImageDraw.Draw(glow)
    dg.pieslice([CX-34, CY+84, CX+34, CY+150], 180, 360, fill=(255, 226, 150, 130))
    dg.rectangle([CX-34, CY+116, CX+34, CY+200], fill=(255, 226, 150, 130))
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

CX, CY = W//2, 700
AR = '/usr/share/fonts/truetype/noto/NotoNaskhArabic-Bold.ttf'
def arfont(size):
    return ImageFont.truetype(AR, max(8, int(round(size * 1.12))), layout_engine=ImageFont.Layout.RAQM)

def wrap_ar(text, f, maxw):
    words = text.split()
    lines, cur = [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t, direction='rtl') <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def ar_block(text, y, size=46, col=WHITE, maxw=940):
    L = layer(); d = ImageDraw.Draw(L)
    f = arfont(size)
    for i, ln in enumerate(wrap_ar(text, f, maxw)):
        w = f.getlength(ln, direction='rtl')
        d.text((CX - w/2, y + i*(size+22)), ln, font=f, fill=col, direction='rtl', language='ar')
    return L

def ibox(): return Image.new('RGBA', (560, 560), (0,0,0,0))

def anim_feet(K=10):
    fr = []
    for k in range(K):
        im = ibox(); d = ImageDraw.Draw(im)
        ph = (k % 4)
        y1 = 300 - (28 if ph < 2 else 0); y2 = 300 - (0 if ph < 2 else 28)
        d.rounded_rectangle([150, y1, 230, y1+150], radius=28, fill=SKIN)
        d.rounded_rectangle([330, y2, 410, y2+150], radius=28, fill=SKIN)
        for i in range(3):
            d.line([(120+i*40, 500), (140+i*40, 500)], fill=GOLD, width=8)
        fr.append(im)
    return fr

def anim_coin_drop(K=14):
    fr = []
    for k in range(K):
        im = ibox(); d = ImageDraw.Draw(im)
        y = 60 + (230 * k / (K-1))
        d.ellipse([265, y, 315, y+50], fill=GOLD)
        d.ellipse([275, y+8, 305, y+42], outline=(150,122,66), width=4)
        fr.append(im)
    return fr

def base_crescent():
    L = layer(); add_circle(L)
    d = ImageDraw.Draw(L)
    d.ellipse([CX-130, CY-130, CX+130, CY+130], fill=GOLD)
    d.ellipse([CX-80, CY-160, CX+140, CY+80], fill=(12, 19, 50))
    d.ellipse([CX+55, CY-155, CX+85, CY-125], fill=GOLD)
    return L

def base_sandal():
    L = layer(); add_circle(L)
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([CX-70, CY-180, CX+70, CY+170], radius=66, fill=GOLD)
    d.rounded_rectangle([CX-70, CY+40, CX+70, CY+170], radius=60, fill=(200,155,66))
    d.arc([CX-78, CY-90, CX+78, CY+60], 180, 360, fill=(150,122,66), width=16)
    return L

def base_palm_noor():
    L = layer(); add_circle(L)
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([CX-110, CY+10, CX+110, CY+150], radius=55, fill=SKIN)
    for i in range(4):
        d.rounded_rectangle([CX-100+i*54, CY-100, CX-58+i*54, CY+30], radius=24, fill=SKIN)
    return L

def base_rays():
    L = layer(); d = ImageDraw.Draw(L)
    for ang in range(-60, 61, 30):
        a = math.radians(ang - 90)
        x0, y0 = CX + 60*math.cos(a), CY-150 + 60*math.sin(a)
        x1, y1 = CX + 120*math.cos(a), CY-150 + 120*math.sin(a)
        d.line([(x0,y0),(x1,y1)], fill=GOLD, width=10)
    return L

import re as _re
_MD = '/downloads/ahkam-script-09-imam-hasan-sakhawat-6b1b55b2.md'
def _ar_for(marker):
    txt = open(_MD, encoding='utf-8').read()
    i = txt.index(marker)
    seg = txt[i:i+1200]
    m = _re.search(r'Arabic[^:\n]*:\s*(.+)', seg)
    return m.group(1).strip()
AR2=AR3=AR4=''
try:
    AR2 = _ar_for('S2 (')
    AR3 = _ar_for('S3 (')
    AR4 = _ar_for('S4 (')
except Exception: pass

def chip_el(text, y=1560, size=28):
    chp = layer(); d = ImageDraw.Draw(chp)
    while size > 18 and tracked_w(font(size), text, 2) + 64 > 1000:
        size -= 1
    f = font(size)
    tw = tracked_w(font(size), text, 2)
    pw, ph = tw + 64, 62
    x0 = CX - pw/2
    d.rounded_rectangle([x0, y, x0+pw, y+ph], radius=ph//2, outline=GOLD, width=3)
    draw_center(d, CX, y+12, text, f, GOLD, tracking=2)
    return chp

def scenes():
    S = []
    S.append((0.0, 3.7, [
        elem(chrome_s('AHLEBAIT KE QISSE'), 0.20),
        elem(icons2.d_crescent(), 0.0, zoom=True, floaty=True, shine=True),
        elem(text_layer([('c',1120,'Imam Hasan (a.s.) ko',font(66,'Black'),WHITE,0),
                         ('c',1225,'KARIM-E-AHLEBAIT',font(72,'Black'),GOLD,0),
                         ('c',1335,'kyun kehte hain?',font(66,'Black'),WHITE,0)]), 0.12)]))
    # S2: 25 Hajj paidal + aadha maal
    ic = layer(); add_circle(ic)
    feet = elem(None, 0.15); feet['frames'] = icons2.anim_feet2(); feet['frate'] = 8; feet['acx'] = CX; feet['acy'] = CY
    S.append((3.7, 12.4, [
        elem(chrome_s('SAKHAWAT KA QISSA'), 0.22),
        elem(ic, 0.0, floaty=True),
        feet,
        elem(ar_block(AR2, 1000, 44), 0.14),
        elem(text_layer([('r',1180,[('25 Hajj paidal,',WHITE)],font(56,'Bold')),
                         ('r',1260,[('do baar ',WHITE),('aadha maal',GOLD),(' Allah ke saath.',WHITE)],font(56,'Bold'))]), 0.20),
        elem(chip_el('IMAM SADIQ A.S. - MANAQIB AAL ABI TALIB, J4, HADEES 2501'), 0.26),
        elem(chrome_s(None, footer=True), 0.28)]))
    # S3: ek juti
    S.append((12.4, 16.5, [
        elem(chrome_s('SAKHAWAT KA QISSA'), 0.22),
        elem(icons2.d_sandal(), 0.0, floaty=True, shine=True),
        elem(ar_block(AR3, 1020, 44), 0.14),
        elem(text_layer([('r',1190,[("Yahan tak ke ",WHITE),('ek juti',GOLD),(' bhi sadqa kar di.',WHITE)],font(54,'Bold'))]), 0.20),
        elem(chip_el('MANAQIB AAL ABI TALIB, JILD 4, HADEES 2503'), 0.26),
        elem(chrome_s(None, footer=True), 0.28)]))
    # S4: saayil ka sawal, Imam ka jawab
    palm = icons2.d_palm()
    rays = base_rays()
    coin = elem(None, 0.5); coin['frames'] = anim_coin_drop(); coin['frate'] = 9; coin['acx'] = CX; coin['acy'] = CY
    S.append((16.5, 29.8, [
        elem(chrome_s('IMAM A.S. KA JAWAB'), 0.22),
        elem(palm, 0.0, floaty=True, fper=2.4, famp=5),
        elem(rays, 0.15, flicker=True),
        coin,
        elem(ar_block(AR4, 975, 42), 0.14),
        elem(text_layer([('r',1150,[('"Main Allah se maangne wala hoon.',WHITE)],font(41,'SemiBold')),
                         ('r',1218,[('Mujhe sharm aati hai ke khud maangne wala hoon',WHITE)],font(41,'SemiBold')),
                         ('r',1286,[('aur kisi maangne wale ko lauta doon."',WHITE)],font(41,'SemiBold'))]), 0.20),
        elem(chip_el("IMAM HASAN A.S. - AL-ISLAM.ORG, HIS GENEROSITY"), 0.26),
        elem(chrome_s(None, footer=True), 0.28)]))
    # S5: dene se ghareeb nahi hote
    hrt = icons2.d_heart()
    S.append((29.8, 34.2, [
        elem(chrome_s('SAKHAWAT KI SEEKH'), 0.22),
        elem(hrt, 0.0, pulse=True, shine=True),
        elem(text_layer([('r',1150,[('Dene se hum',WHITE)],font(72,'Black')),
                         ('r',1265,[('ghareeb nahi hote.',GOLD)],font(72,'Black'))]), 0.14)]))
    S.append((34.2, 40.6, end_card('Aap kisko sabse zyada', 'dena pasand karte hain?')))
    return S

if __name__ == '__main__':
    run(scenes(), 40.6, '/tmp/ahkam09/video.mp4')
