# Video 10 illustrated (v1b style): Sajde me turbah kyun?  VO cues are speech-time + 0.15 (adelay)
import math, sys
sys.path.insert(0, '/tmp/ahkam02')
from engine import *
import icons2, icons3
from icons3 import glow, floor_shadow, sunburst, floor_band, _limb
from icons2 import fill_grad, SKIN_HI, SKIN_LO
import vid09
from vid09 import ar_block, end_card, arfont
from vid08s2 import fa, fullbox, scene_bg, lab, footer_el, chip_el
from PIL import ImageFilter

GOLDC = (230, 184, 84); GREEN = (96, 214, 132); RED = (228, 84, 84)
FLOOR = 1470
D = 0.15
# scene boundaries (video time)
B = [0.0, 4.7, 9.75, 12.15, 24.6, 36.3, 46.6, 50.4]
def rel(i, t_speech): return round(t_speech + D - B[i], 2)

AR = 'السُّجُودُ عَلَى طِينِ قَبْرِ الْحُسَيْنِ عَلَيْهِ السَّلَامُ يُنَوِّرُ إِلَى الْأَرْضِ السَّابِعَةِ'

def chip10(t): return elem(chip_el(t), 0.26)

def mask_poly(pts):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(pts, fill=255); return m
def mask_rr(box, r):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle(box, radius=r, fill=255); return m
def mask_el(box):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse(box, fill=255); return m

# ---------------- props ----------------
CLAY_HI, CLAY_LO = (190, 124, 80), (110, 64, 40)
def turbah(L, cx, cy, w=300, h=200, halo=True):
    if halo: glow(L, cx, cy, int(w*0.95), (250, 214, 124), 60)
    d = ImageDraw.Draw(L)
    L.alpha_composite(fill_grad(mask_rr([cx-w/2, cy-h/2, cx+w/2, cy+h/2], h*0.18), CLAY_HI, CLAY_LO))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([cx-w/2+10, cy-h/2+10, cx+w/2-10, cy+h/2-10], radius=h*0.14, outline=(226, 160, 110), width=4)
    r = h*0.26
    d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=(90, 52, 32), width=5)
    d.ellipse([cx-r*0.55, cy-r*0.55, cx+r*0.55, cy+r*0.55], outline=(226, 160, 110), width=4)
    for k in range(8):
        a = k*math.pi/4
        d.ellipse([cx+math.cos(a)*r*1.5-5, cy+math.sin(a)*r*1.5-5, cx+math.cos(a)*r*1.5+5, cy+math.sin(a)*r*1.5+5], fill=(90, 52, 32))
    d.arc([cx-w/2+16, cy-h/2+16, cx+w/2-16, cy-h/2+80], 200, 270, fill=(240, 190, 140), width=5)

def head_side(L, cx, cy, r, beard=False):
    """Side-view head facing left: skin, white cap, closed-eye arc, small nose. Clean, no mouth."""
    d = ImageDraw.Draw(L)
    L.alpha_composite(fill_grad(mask_el([cx-r, cy-r, cx+r, cy+r]), SKIN_HI, SKIN_LO))
    d = ImageDraw.Draw(L)
    d.ellipse([cx-r*0.05, cy-r*0.25, cx+r*0.45, cy+r*0.35], fill=(228, 182, 142))       # ear
    d.pieslice([cx-r, cy-r, cx+r, cy+r], 180, 345, fill=(246, 247, 252))                     # cap
    d.arc([cx-r*0.92, cy-r*0.78, cx+r*0.7, cy-r*0.05], 200, 330, fill=(206, 210, 226), width=max(2, int(r*0.05)))
    d.ellipse([cx-r*1.12, cy+r*0.02, cx-r*0.86, cy+r*0.3], fill=(236, 190, 150))            # nose
    d.arc([cx-r*0.66, cy-r*0.02, cx-r*0.28, cy+r*0.3], 200, 340, fill=(60, 44, 36), width=max(3, int(r*0.07)))  # eye
    if beard:
        bm = mask_el([cx-r*0.95, cy-r*0.3, cx+r*0.7, cy+r*1.05])
        cut = Image.new('L', (W, H), 0); ImageDraw.Draw(cut).rectangle([0, 0, W, cy+r*0.28], fill=255)
        from PIL import ImageChops
        bm = ImageChops.subtract(bm, cut)
        L.alpha_composite(fill_grad(bm, (110, 114, 126), (58, 62, 76)))

def sajda_figure(L, x0, floor, s=1.0, with_turbah=True):
    """Side-view prostrate figure facing left. x0 = head x. Forehead rests on turbah."""
    K = (250, 252, 255), (182, 190, 214)
    # musalla strip
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([x0-190*s, floor-8*s, x0+760*s, floor+34*s], radius=14, fill=(34, 56, 120), outline=GOLDC, width=3)
    for i in range(10):
        xx = x0-150*s + i*92*s
        d.line([(xx, floor+4*s), (xx+40*s, floor+4*s)], fill=(230, 184, 84, 140), width=3)
    if with_turbah:
        d.rounded_rectangle([x0-100*s, floor-36*s, x0+14*s, floor-6*s], radius=9, fill=CLAY_LO)
        d.rounded_rectangle([x0-100*s, floor-36*s, x0+14*s, floor-22*s], radius=7, fill=CLAY_HI)
    # legs: shin + foot
    _limb(L, x0+520*s, floor-40*s, x0+640*s, floor-36*s, 44*s, SKIN_HI, SKIN_LO)
    # thigh + back (kurta)
    _limb(L, x0+420*s, floor-70*s, x0+520*s, floor-44*s, 112*s, *K)
    _limb(L, x0+150*s, floor-125*s, x0+400*s, floor-205*s, 128*s, *K)
    _limb(L, x0+400*s, floor-205*s, x0+470*s, floor-130*s, 128*s, *K)
    # head
    head_side(L, x0+30*s, floor-90*s, 54*s)
    # arm: upper arm (kurta) to elbow, forearm + hand on floor
    _limb(L, x0+175*s, floor-120*s, x0+215*s, floor-52*s, 56*s, *K)
    _limb(L, x0+215*s, floor-44*s, x0+70*s, floor-34*s, 40*s, SKIN_HI, SKIN_LO)
    d = ImageDraw.Draw(L)
    d.line([(x0+170*s, floor-150*s), (x0+330*s, floor-205*s)], fill=(206, 210, 226), width=3)

def mark_tick(L, cx, cy, r=34, col=GREEN):
    d = ImageDraw.Draw(L); d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=col)
    d.line([(cx-r*0.45, cy), (cx-r*0.1, cy+r*0.38), (cx+r*0.5, cy-r*0.36)], fill=(16, 28, 40), width=int(r*0.26), joint='curve')
def mark_cross(L, cx, cy, r=34, col=RED):
    d = ImageDraw.Draw(L); d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=col)
    q = r*0.42
    d.line([(cx-q, cy-q), (cx+q, cy+q)], fill=(255, 245, 245), width=int(r*0.26)); d.line([(cx-q, cy+q), (cx+q, cy-q)], fill=(255, 245, 245), width=int(r*0.26))

# ---- item icons (centre cx, cy, ~100px) ----
def ic_zameen(L, x, y):
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([x-52, y+8, x+52, y+44], radius=10, fill=(122, 82, 52)); d.rectangle([x-52, y+8, x+52, y+20], fill=(84, 160, 84))
    for k in (-34, -10, 16, 38):
        d.polygon([(x+k-6, y+10), (x+k, y-18), (x+k+6, y+10)], fill=(104, 188, 100))
def ic_mitti(L, x, y):
    d = ImageDraw.Draw(L)
    d.polygon([(x-54, y+40), (x-26, y-8), (x+8, y-30), (x+40, y-4), (x+58, y+40)], fill=(150, 96, 60))
    d.polygon([(x-26, y-8), (x+8, y-30), (x+14, y+40), (x-30, y+40)], fill=(172, 114, 74))
    for px, py in ((-20, 24), (18, 14), (34, 30), (-4, 4)): d.ellipse([x+px-4, y+py-4, x+px+4, y+py+4], fill=(110, 68, 42))
def ic_patthar(L, x, y):
    d = ImageDraw.Draw(L)
    d.polygon([(x-56, y+40), (x-40, y-6), (x-6, y-26), (x+20, y+4), (x+16, y+40)], fill=(138, 144, 160))
    d.polygon([(x-6, y-26), (x+20, y+4), (x+16, y+40), (x-8, y+10)], fill=(166, 172, 188))
    d.polygon([(x+14, y+40), (x+26, y+2), (x+54, y+14), (x+58, y+40)], fill=(112, 118, 134))
def ic_lakdi(L, x, y):
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([x-56, y-16, x+40, y+34], radius=14, fill=(142, 92, 52))
    for k in (-30, 0): d.line([(x+k, y-10), (x+k+10, y+28)], fill=(110, 68, 36), width=3)
    d.ellipse([x+14, y-18, x+62, y+36], fill=(206, 154, 96), outline=(120, 76, 40), width=3)
    d.ellipse([x+26, y-6, x+50, y+24], outline=(150, 100, 56), width=3); d.ellipse([x+34, y+4, x+42, y+14], fill=(150, 100, 56))
def ic_patte(L, x, y):
    d = ImageDraw.Draw(L)
    d.line([(x-10, y+44), (x-6, y-4)], fill=(70, 130, 70), width=5)
    for sx, ang in ((-1, 0), (1, 0)):
        d.polygon([(x-6, y), (x+sx*52, y-36), (x+sx*60, y+2), (x+sx*30, y+22)], fill=(86, 176, 98))
        d.line([(x-6, y), (x+sx*54, y-8)], fill=(56, 120, 66), width=3)
    d.polygon([(x-6, y-6), (x-34, y-44), (x-4, y-52), (x+22, y-32)], fill=(112, 204, 118))
def ic_gehun(L, x, y):
    d = ImageDraw.Draw(L)
    for dx, tilt in ((-22, -8), (0, 0), (22, 8)):
        d.line([(x+dx-tilt, y+46), (x+dx+tilt, y-34)], fill=(196, 160, 70), width=4)
        for k in range(5):
            yy = y-34+k*13
            d.ellipse([x+dx+tilt-13, yy-2, x+dx+tilt-1, yy+14], fill=(238, 196, 84)); d.ellipse([x+dx+tilt+1, yy-2, x+dx+tilt+13, yy+14], fill=(220, 176, 66))
        d.ellipse([x+dx+tilt-7, y-52, x+dx+tilt+7, y-30], fill=(238, 196, 84))
def ic_jau(L, x, y):
    d = ImageDraw.Draw(L)
    for dx, tilt in ((-18, -6), (14, 6)):
        d.line([(x+dx-tilt, y+46), (x+dx+tilt, y-24)], fill=(180, 168, 96), width=4)
        for k in range(6):
            yy = y-24+k*11
            d.ellipse([x+dx+tilt-9, yy-4, x+dx+tilt+9, yy+10], fill=(214, 200, 126))
            d.line([(x+dx+tilt-6, yy), (x+dx+tilt-26, yy-22)], fill=(190, 176, 104), width=2); d.line([(x+dx+tilt+6, yy), (x+dx+tilt+26, yy-22)], fill=(190, 176, 104), width=2)
def ic_kapas(L, x, y):
    d = ImageDraw.Draw(L)
    d.line([(x-40, y+46), (x+10, y+8)], fill=(98, 120, 70), width=5)
    for cx_, cy_, r in ((x-14, y-6, 26), (x+22, y-18, 24), (x+30, y+16, 22), (x-34, y+22, 20)):
        d.ellipse([cx_-r, cy_-r, cx_+r, cy_+r], fill=(250, 250, 255), outline=(206, 212, 230), width=3)
    d.polygon([(x-6, y+30), (x+8, y+44), (x+30, y+38), (x+22, y+30)], fill=(120, 90, 60))
def ic_carpet(L, x, y):
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([x-56, y-30, x+56, y+30], radius=8, fill=(168, 52, 60), outline=(230, 184, 84), width=4)
    d.rectangle([x-42, y-18, x+42, y+18], outline=(240, 200, 120), width=3)
    d.polygon([(x, y-14), (x+22, y), (x, y+14), (x-22, y)], fill=(230, 184, 84))
    for k in range(-5, 6): d.line([(x+k*10, y+30), (x+k*10, y+44)], fill=(230, 184, 84), width=3); d.line([(x+k*10, y-30), (x+k*10, y-44)], fill=(230, 184, 84), width=3)
def ic_sona(L, x, y):
    d = ImageDraw.Draw(L)
    for cx_, cy_, c1, c2 in ((x-18, y+16, (250, 214, 124), (190, 140, 50)), (x+22, y-6, (222, 228, 240), (150, 158, 180))):
        r = 34
        d.ellipse([cx_-r, cy_-r*0.5+8, cx_+r, cy_+r*0.5+8], fill=c2)
        d.ellipse([cx_-r, cy_-r*0.5, cx_+r, cy_+r*0.5], fill=c1, outline=c2, width=3)
        d.ellipse([cx_-r*0.55, cy_-r*0.26, cx_+r*0.55, cy_+r*0.26], outline=c2, width=3)

ITEMS_OK = [('ZAMEEN', ic_zameen, 13.55), ('MITTI', ic_mitti, 15.0), ('PATTHAR', ic_patthar, 15.9), ('LAKDI', ic_lakdi, 16.8), ('PATTE', ic_patte, 17.5)]
ITEMS_NO = [('GEHUN', ic_gehun, 20.95), ('JAU', ic_jau, 21.55), ('KAPAS', ic_kapas, 22.3), ('CARPET', ic_carpet, 22.95), ('SONA-CHANDI', ic_sona, 23.6)]
COLX = {'ok': 160, 'no': 640}
def item_layer(name, fn, col, ok):
    L = layer(); x = COLX['ok' if ok else 'no']
    fn(L, x, 0+0) if False else None
    return L

# ---------------- scenes ----------------
def s_hook():
    sc = fullbox(); floor_band(sc, FLOOR)
    floor_shadow(sc, 540, FLOOR-6, 230, 26)
    t = fullbox(); turbah(t, 540, 960, 440, 290)
    q1 = fullbox(); d = ImageDraw.Draw(q1)
    q2 = fullbox()
    mk1 = fullbox(); mark_cross(mk1, 880, 1280, 44)
    mk2 = fullbox(); mark_tick(mk2, 880, 1385, 44)
    return [elem(scene_bg(540, 1000), 0.0),
            elem(lab('SAJDE ME TURBAH KYUN?'), 0.20),
            elem(text_layer([('c', 330, 'Kya Shia turbah ka', font(66, 'Black'), WHITE, 0),
                             ('c', 430, 'SAJDA', font(86, 'Black'), GOLD, 0),
                             ('c', 540, 'karte hain?', font(66, 'Black'), WHITE, 0)]), 0.12),
            elem(sc, 0.0),
            elem(t, 0.0, zoom=True, floaty=True, shine=True),
            elem(text_layer([('c', 1250, 'Turbah KA sajda?', font(54, 'Black'), (255, 170, 160), 0)]), rel(0, 0.4)),
            elem(mk1, rel(0, 1.9), pulse=True),
            elem(text_layer([('c', 1355, 'Turbah PAR sajda', font(54, 'Black'), (150, 236, 176), 0)]), rel(0, 2.6)),
            elem(mk2, rel(0, 3.4), pulse=True),
            elem(footer_el(), 0.26)]

def s_allah():
    sc = fullbox(); floor_band(sc, FLOOR)
    beam = fullbox(); bd = ImageDraw.Draw(beam)
    bd.polygon([(500, 690), (580, 690), (920, FLOOR-60), (160, FLOOR-60)], fill=(250, 214, 124, 46))
    glow(beam, 540, 1300, 380, (250, 214, 124), 60)
    glow(beam, 540, 700, 130, (255, 236, 170), 110)
    fig = fullbox(); floor_shadow(fig, 420, FLOOR, 330, 20)
    sajda_figure(fig, 270, FLOOR-24, 0.95)
    bad = fullbox(); mark_cross(bad, 540, 1060, 54)
    return [elem(scene_bg(540, 900), 0.0),
            elem(lab('CARD 01'), 0.20),
            elem(text_layer([('c', 330, 'SAJDA SIRF', font(72, 'Black'), WHITE, 0),
                             ('c', 440, 'ALLAH KE LIYE', font(72, 'Black'), GOLD, 0)]), 0.12),
            elem(sc, 0.0),
            elem(beam, 0.3, flicker=True),
            elem(ar_block('اللَّه', 560, 70, GOLDC), 1.3),
            elem(fig, 0.0, floaty=True, fper=4.0, famp=3),
            elem(text_layer([('c', 800, 'ALLAH KE SIWA KISI KE LIYE', font(42, 'Black'), WHITE, 0),
                             ('c', 870, 'SAJDA HARAM', font(58, 'Black'), (255, 150, 140), 0)]), rel(1, 6.8)),
            elem(chip_el('SISTANI  -  MASALA 1076'), 0.26),
            elem(footer_el(), 0.30)]

def row_items(items, ok, y0=730, dy=140):
    els = []
    col = GREEN if ok else RED
    cx = 150 if ok else 630
    for i, (name, fn, t) in enumerate(items):
        L = fullbox(); y = y0 + i*dy
        d = ImageDraw.Draw(L)
        d.rounded_rectangle([cx-70, y-62, cx+385, y+62], radius=30, fill=(18, 30, 70, 210), outline=col, width=3)
        fn(L, cx+8+28, y)
        f = font(36 if len(name) < 6 else (31 if len(name) < 8 else 26), 'Black')
        d.text((cx+128, y-24), name, font=f, fill=WHITE)
        if ok: mark_tick(L, cx+358-20, y, 22)
        else:
            mark_cross(L, cx+358-20, y, 22)
            # strike line across icon
        els.append(elem(L, rel(3, t) - 0.0 if False else t + D - B[3]))
    return els

def s_intro():
    sc = fullbox(); floor_band(sc, FLOOR)
    t = fullbox(); glow(t, 540, 1180, 300, (250, 214, 124), 60)
    d = ImageDraw.Draw(t)
    d.rounded_rectangle([140, 1330, 940, 1380], radius=16, fill=(34, 56, 120), outline=GOLDC, width=3)
    turbah(t, 540, 1240, 300, 180, halo=False)
    ok = fullbox(); mark_tick(ok, 540, 1090, 40)
    return [elem(scene_bg(540, 1100), 0.0),
            elem(lab('CARD 02'), 0.20),
            elem(text_layer([('c', 340, 'TURBAH', font(86, 'Black'), GOLD, 0),
                             ('c', 460, 'SIRF SAJDE KI', font(60, 'Black'), WHITE, 0),
                             ('c', 540, 'JAGAH HAI', font(60, 'Black'), WHITE, 0)]), 0.12),
            elem(sc, 0.0), elem(t, 0.0, floaty=True, fper=3.5, famp=4, shine=True),
            elem(ok, 1.2, pulse=True), elem(footer_el(), 0.30)]

def s_sajda_par():
    sc = fullbox(); floor_band(sc, FLOOR)
    hdr = fullbox(); pass
    els = [elem(scene_bg(540, 950), 0.0),
           elem(lab('CARD 02'), 0.20),
           elem(text_layer([('c', 330, 'SAJDA KIS PAR', font(64, 'Black'), WHITE, 0),
                            ('c', 420, 'DURUST HAI?', font(64, 'Black'), GOLD, 0)]), 0.12),
           elem(text_layer([('c', 505, 'DURUST', font(36, 'Black'), (150, 236, 176), 0)]), 0.3)]
    # headers (left tick / right cross)
    h1 = fullbox(); mark_tick(h1, 230, 540, 34)
    els.append(elem(text_layer([('c', 0, '', font(10), WHITE, 0)]), 0.0))
    t1 = layer(); d = ImageDraw.Draw(t1); d.text((290, 562), 'DURUST', font=font(40, 'Black'), fill=(150, 236, 176))
    l1 = fullbox(); mark_tick(l1, 230, 590, 34)
    r1 = fullbox(); mark_cross(r1, 690, 590, 34)
    t2 = layer(); d = ImageDraw.Draw(t2); d.text((750, 562), 'NAHI', font=font(40, 'Black'), fill=(255, 150, 140))
    els = els[:3]
    els += [elem(l1, rel(3, 12.15)), elem(t1, rel(3, 12.15)), elem(r1, rel(3, 19.9)), elem(t2, rel(3, 19.9))]
    els += row_items(ITEMS_OK, True) + row_items(ITEMS_NO, False)
    tg = fullbox(); d = ImageDraw.Draw(tg)
    els.append(elem(text_layer([('c', 1448, 'ZAMEEN SE UGTI HO, MAGAR KHAI YA PEHNI NA JATI HO', font(26, 'Bold'), (190, 196, 216), 0)]), rel(3, 17.6)))
    els.append(chip10('SISTANI  -  MASALA 1062'))
    els.append(elem(footer_el(), 0.30))
    return els

def strata_layer(n_lit):
    L = fullbox(); d = ImageDraw.Draw(L)
    return L

STR_Y0, STR_H = 1040, 60
STR_COL = [(120, 80, 52), (108, 72, 48), (96, 64, 46), (86, 58, 46), (76, 52, 46), (66, 46, 46), (58, 42, 48)]
def s_husain():
    base = fullbox(); d = ImageDraw.Draw(base)
    for i in range(7):
        y = STR_Y0 + i*STR_H
        d.rectangle([60, y, 1020, y+STR_H], fill=STR_COL[i]+(255,), outline=(30, 20, 30), width=2)
        for k in range(14):
            d.ellipse([90 + (k*71 + i*37) % 880, y+14 + (k*13) % 40, 100 + (k*71 + i*37) % 880, y+22 + (k*13) % 40], fill=(STR_COL[i][0]+18, STR_COL[i][1]+14, STR_COL[i][2]+10))
        d.text((80, y+6), str(i+1), font=font(30, 'Black'), fill=(230, 184, 84))
    d.rectangle([60, STR_Y0-14, 1020, STR_Y0], fill=(84, 150, 84))
    d.rounded_rectangle([60, STR_Y0-14, 1020, STR_Y0+7*STR_H], radius=4, outline=GOLDC, width=3)
    tb = fullbox(); turbah(tb, 540, STR_Y0-90, 240, 156)
    els = [elem(scene_bg(540, 900), 0.0),
           elem(lab('CARD 03'), 0.20),
           elem(text_layer([('c', 300, 'SAB SE BEHTAR:', font(48, 'Black'), WHITE, 0),
                            ('c', 368, 'TURBAH-E-HUSAINI', font(60, 'Black'), GOLD, 0)]), 0.12),
           elem(base, 0.5),
           elem(tb, 0.9, floaty=True, fper=3.5, famp=4, shine=True),
           elem(ar_block(AR, 478, 31, WHITE, 960), rel(4, 28.9)),
           elem(text_layer([('c', 610, 'IMAM SADIQ A.S.  -  MAN LA YAHDURUH AL-FAQIH,', font(21, 'SemiBold'), (190, 196, 216), 0),
                            ('c', 642, "J1, BAB 41, HADEES 2 (THAQALAYN NUMBERING)", font(21, 'SemiBold'), (190, 196, 216), 0),
                            ('c', 674, "WASA'IL AL-SHIA, BAB 16 (SECTION 5)", font(21, 'SemiBold'), (190, 196, 216), 0)]), rel(4, 29.8)),
           elem(text_layer([('c', 730, 'Husain a.s. ki qabr ki mitti par sajda', font(32, 'Bold'), WHITE, 0),
                            ('c', 778, 'saat zameenon tak noor pahunchata hai.', font(32, 'Bold'), GOLD, 0)]), rel(4, 30.2))]
    # light descends through 7 layers, one per ~0.27s while VO says "saat zameenon tak noor pahunchata hai"
    for i in range(7):
        L = fullbox(); y = STR_Y0 + i*STR_H
        ld = ImageDraw.Draw(L)
        ld.rectangle([360, y, 720, y+STR_H], fill=(250, 214, 124, 120))
        ld.rectangle([470, y, 610, y+STR_H], fill=(255, 238, 180, 150))
        glow(L, 540, y+STR_H//2, 90, (255, 230, 150), 70)
        els.append(elem(L, rel(4, 33.55 + i*0.3)))
    els.append(chip10('SISTANI  -  MASALA 1069'))
    els.append(elem(footer_el(), 0.30))
    return els

def panel(y0, y1, col):
    L = fullbox(); d = ImageDraw.Draw(L)
    d.rounded_rectangle([60, y0, 1020, y1], radius=36, fill=(14, 24, 60, 215), outline=col, width=3)
    return L

def mud_scene(cy):
    L = fullbox(); d = ImageDraw.Draw(L)
    # soft wet mud
    L.alpha_composite(fill_grad(mask_rr([200, cy+80, 880, cy+190], 50), (130, 90, 64), (84, 56, 40)))
    d = ImageDraw.Draw(L)
    d.ellipse([240, cy+70, 840, cy+120], fill=(150, 108, 76), outline=(110, 74, 50), width=3)
    for k in range(5): d.ellipse([300+k*120, cy+82, 340+k*120, cy+100], outline=(190, 150, 120), width=3)
    # head sinking, forehead into mud
    head_side(L, 520, cy+10, 80)
    d.ellipse([430, cy+60, 560, cy+130], fill=(120, 82, 58))   # mud swallowing forehead
    for dx, dy in ((-120, 40), (160, 36), (210, 60)): d.ellipse([520+dx, cy+dy, 520+dx+16, cy+dy+22], fill=(120, 170, 230))
    return L

def stuck_frames(cy, K=30):
    """Animated: turbah stuck on forehead -> peeled away."""
    fr = []
    for k in range(K):
        p = min(1.0, max(0.0, (k-14)) / 10.0)
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        d.rounded_rectangle([200, cy+80, 880, cy+130], radius=20, fill=(60, 86, 150))   # musalla edge
        head_side(L, 560, cy+10, 80)
        off = int(120 * p)
        t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); turbah(t, 440-off, cy-16-int(off*0.4), 100, 100, halo=False)
        L.alpha_composite(t)
        if p > 0.05:
            icons3.arrow_line(L, 400, cy-90, 330-int(off*0.5), cy-140, GREEN, 9, 28)
        fr.append(L.crop((0, cy-260, W, cy+200)))
    return fr

def s_baatein():
    A0, A1, B0, B1 = 470, 950, 985, 1470
    cyA, cyB = 690, 1260
    stuck = stuck_frames(cyB)
    st = elem(None, rel(5, 42.1)); st['frames'] = stuck; st['frate'] = 6; st['fstart'] = B[5] + rel(5, 42.1); st['acx'] = W//2; st['acy'] = cyB-260+230
    mkA = fullbox(); mark_cross(mkA, 960, 540, 32)
    mkB = fullbox(); mark_tick(mkB, 975, 1068, 30)
    nb1 = fullbox(); d = ImageDraw.Draw(nb1); d.ellipse([86, 486, 146, 546], fill=GOLDC); d.text((116-12, 492), '1', font=font(40, 'Black'), fill=(20, 22, 40))
    nb2 = fullbox(); d = ImageDraw.Draw(nb2); d.ellipse([86, 1016, 146, 1076], fill=GOLDC); d.text((116-12, 1022), '2', font=font(40, 'Black'), fill=(20, 22, 40))
    return [elem(scene_bg(540, 900), 0.0),
            elem(lab('CARD 04'), 0.20),
            elem(text_layer([('c', 320, 'DO ZARURI BAATEIN', font(62, 'Black'), WHITE, 0)]), 0.12),
            elem(panel(A0, A1, RED), rel(5, 37.7)), elem(nb1, rel(5, 37.7)),
            elem(text_layer([('c', 520, 'NARM, NAM MITTI JIS PAR', font(36, 'Black'), WHITE, 0),
                             ('c', 568, 'PESHANI NA TIKE', font(36, 'Black'), GOLD, 0)]), rel(5, 38.0)),
            elem(mud_scene(cyA), rel(5, 38.6)),
            elem(mkA, rel(5, 40.7), pulse=True),
            elem(text_layer([('c', 895, 'SAJDA BATIL  (MASALA 1071)', font(30, 'Black'), (255, 150, 140), 0)]), rel(5, 40.8)),
            elem(panel(B0, B1, GREEN), rel(5, 42.1)), elem(nb2, rel(5, 42.1)),
            elem(text_layer([('c', 1050, 'TURBAH PESHANI SE CHIPAK JAYE', font(30, 'Black'), WHITE, 0)]), rel(5, 42.2)),
            st,
            elem(mkB, rel(5, 44.8), pulse=True),
            elem(text_layer([('c', 1425, 'DOOSRE SAJDE SE PEHLE HATAO (MASALA 1072)', font(26, 'Black'), (150, 236, 176), 0)]), rel(5, 44.5)),
            elem(footer_el(), 0.30)]

def s_end():
    els = end_card('AAP TURBAH KAHAN', 'RAKHTE HAIN?')
    els.append(elem(text_layer([('c', 1590, 'COMMENT KARO   |   @ahkamseekho', font(34, 'Bold'), GOLD, 0)]), 0.9))
    return els

def scenes():
    return [(B[0], B[1], s_hook()), (B[1], B[2], s_allah()), (B[2], B[3], s_intro()), (B[3], B[4], s_sajda_par()),
            (B[4], B[5], s_husain()), (B[5], B[6], s_baatein()), (B[6], B[7], s_end())]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'stills':
        import os
        os.makedirs('/tmp/ahkam10/stills', exist_ok=True)
        sc = scenes()
        for idx, (a, b, els) in enumerate(sc):
            for tt in (0.9*(b-a),):
                bg = build_bg().convert("RGBA")
                for e in els: prep_x(e)
                paste_t = tt
                fields = bake_stars()
                for e in els:
                    paste_x(bg, e, paste_t, a+paste_t)
                bg.convert('RGB').save(f'/tmp/ahkam10/stills/s{idx:02d}.png'); print('still', idx)
    else:
        if len(sys.argv) > 2:
            f0, f1, k = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
            run(scenes(), B[-1], f'/tmp/ahkam10/chunk{k}.mp4', f0, f1)
        else:
            run(scenes(), B[-1], '/tmp/ahkam10/video_s2.mp4')
