# Video 11: Bibi Fatima s.a. aur ghar ka kaam (qissa). Hook-first, captions, account end card.
import json, sys
sys.path.insert(0, '/tmp/ahkam02')
from vcommon import *
from vid10s2 import mask_rr, mark_tick, mark_cross, panel, GOLDC, GREEN, RED
from vid09 import ar_block
from icons2 import fill_grad, GOLD_LO
from icons3 import STONE_HI, STONE_LO, WOOD_HI, WOOD_LO

FLOOR = 1470
TOTAL = 43.7
B = [0.0, 4.57, 15.52, 27.44, 32.41, 36.37, 39.32, TOTAL]
OUTRO_T = 39.47
def R(i, s): return round(s + D - B[i], 2)
def chip11(t): return E(chip_el(t), 0.26)

# ---------- icons ----------
def ic_lakdi(L, x, y):
    d = ImageDraw.Draw(L)
    for dx, dy, ln in ((-44, 12, 88), (-36, -12, 88), (-20, -36, 88)):
        d.rounded_rectangle([x+dx, y+dy, x+dx+ln, y+dy+22], radius=11, fill=WOOD_HI, outline=WOOD_LO, width=3)
        d.ellipse([x+dx+ln-22, y+dy+3, x+dx+ln-4, y+dy+19], fill=(228, 190, 140), outline=WOOD_LO, width=2)
        d.ellipse([x+dx+ln-17, y+dy+7, x+dx+ln-9, y+dy+15], outline=WOOD_LO, width=2)

def ic_paani(L, x, y):
    d = ImageDraw.Draw(L)
    d.ellipse([x-46, y-30, x+46, y+44], fill=(172, 118, 74), outline=(110, 68, 42), width=3)
    d.ellipse([x-24, y-46, x+24, y-18], fill=(140, 92, 56), outline=(110, 68, 42), width=3)
    d.arc([x-38, y-24, x+38, y+20], 20, 160, fill=(120, 170, 230), width=7)
    d.ellipse([x-8, y-6, x+8, y+10], fill=(120, 170, 230))

def ic_jhadu(L, x, y):
    d = ImageDraw.Draw(L)
    d.line([x-38, y-44, x+20, y+14], fill=WOOD_HI, width=10)
    d.polygon([(x+8, y+6), (x+58, y+18), (x+48, y+48), (x+2, y+34)], fill=(216, 182, 110))
    for k in range(4):
        d.line([x+12+k*12, y+12+k*2, x+8+k*12, y+40], fill=(170, 136, 72), width=3)

def ic_aata(L, x, y):
    d = ImageDraw.Draw(L)
    d.pieslice([x-52, y-10, x+52, y+44], 0, 180, fill=(120, 130, 160), outline=(70, 76, 100), width=3)
    d.ellipse([x-52, y-18, x+52, y+10], fill=(150, 160, 190))
    d.ellipse([x-34, y-34, x+34, y+4], fill=(238, 226, 196), outline=(206, 188, 150), width=3)

def ic_roti(L, x, y):
    d = ImageDraw.Draw(L)
    d.ellipse([x-48, y-30, x+48, y+30], fill=(228, 190, 130), outline=(180, 138, 84), width=4)
    for px, py, r in ((-18, -8, 7), (10, 6, 8), (24, -12, 6), (-2, 16, 5)):
        d.ellipse([x+px-r, y+py-r, x+px+r, y+py+r], fill=(196, 150, 92))

def ic_chakki_sm(L, x, y):
    icons3.chakki(L, x, y+26, 0.30)

ITEMS_ALI = [('LAKDI', ic_lakdi), ('PAANI', ic_paani), ('JHADU', ic_jhadu)]
ITEMS_FATIMA = [('CHAKKI', ic_chakki_sm), ('AATA', ic_aata), ('ROTI', ic_roti)]

def noor_figure(L, cx, floor, s=1.0, robe=(58, 96, 74), veil=(238, 240, 248), turban=False):
    """Faceless robed figure, glowing featureless head, veil or turban. For Ahlulbayt: no face."""
    glow(L, cx, floor - int(300*s), int(150*s), (255, 236, 170), 80)
    d = ImageDraw.Draw(L)
    w0, w1 = int(60*s), int(150*s)
    top = floor - int(340*s)
    L.alpha_composite(fill_grad(mask_rr([cx-w1, top+int(60*s), cx+w1, floor], int(60*s)),
                                tuple(min(255, c+34) for c in robe), robe))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([cx-w1, top+int(60*s), cx+w1, floor], radius=int(60*s), outline=GOLD_LO, width=3)
    hy = top + int(30*s)
    d.ellipse([cx-int(52*s), hy-int(52*s), cx+int(52*s), hy+int(52*s)], fill=(255, 240, 200))
    glow(L, cx, hy, int(80*s), (255, 236, 170), 120)
    d = ImageDraw.Draw(L)
    if turban:
        d.pieslice([cx-int(58*s), hy-int(60*s), cx+int(58*s), hy+int(30*s)], 180, 360, fill=(246, 247, 252))
        d.ellipse([cx-int(20*s), hy-int(66*s), cx+int(20*s), hy-int(30*s)], fill=(246, 247, 252))
    else:
        d.pieslice([cx-int(62*s), hy-int(64*s), cx+int(62*s), hy+int(64*s)], 160, 380, fill=veil)
        d.polygon([(cx-int(62*s), hy), (cx-int(88*s), top+int(150*s)), (cx-int(60*s), top+int(170*s)), (cx-int(40*s), hy+int(40*s))], fill=veil)
        d.polygon([(cx+int(62*s), hy), (cx+int(88*s), top+int(150*s)), (cx+int(60*s), top+int(170*s)), (cx+int(40*s), hy+int(40*s))], fill=veil)

def _arch_mask(x0, y0, w, h, xa=None, xb=None):
    m = Image.new('L', (W, H), 0); dm = ImageDraw.Draw(m)
    dm.pieslice([x0, y0, x0+w, y0+w], 180, 360, fill=255)
    dm.rectangle([x0, y0+w//2, x0+w, y0+h], fill=255)
    if xa is not None:
        hm = Image.new('L', (W, H), 0); ImageDraw.Draw(hm).rectangle([xa, 0, xb, H], fill=255)
        from PIL import ImageChops
        m = ImageChops.multiply(m, hm)
    return m

def door_icon(L, cx, cy, s=1.0):
    """Arched doorway, split: warm ANDAR (left), night BAHAR (right)."""
    w, h = int(360*s), int(500*s)
    x0, y0 = cx - w//2, cy - h//2
    # interiors
    L.alpha_composite(fill_grad(_arch_mask(x0, y0, w, h, x0, cx), (96, 66, 40), (58, 40, 26)))
    L.alpha_composite(fill_grad(_arch_mask(x0, y0, w, h, cx, x0+w), (30, 44, 92), (16, 24, 56)))
    d = ImageDraw.Draw(L)
    # gold frame: arch outline + sides + divider
    d.arc([x0-14, y0-14, x0+w+14, y0+w+14], 180, 360, fill=GOLDC, width=7)
    d.line([x0-14, y0+w//2, x0-14, y0+h+10], fill=GOLDC, width=7)
    d.line([x0+w+14, y0+w//2, x0+w+14, y0+h+10], fill=GOLDC, width=7)
    d.line([x0-20, y0+h+10, x0+w+20, y0+h+10], fill=GOLDC, width=7)
    d.line([cx, y0+8, cx, y0+h+10], fill=GOLD_LO, width=5)
    # warm lamp inside
    lx, ly = x0+int(95*s), y0+int(150*s)
    glow(L, lx, ly, int(80*s), (255, 220, 140), 100)
    d = ImageDraw.Draw(L)
    d.ellipse([lx-int(28*s), ly-int(28*s), lx+int(28*s), ly+int(28*s)], fill=(255, 220, 140))
    d.polygon([(lx-int(36*s), ly+int(20*s)), (lx+int(36*s), ly+int(20*s)), (lx, ly+int(66*s))], fill=(200, 150, 80))
    # stars outside
    for sx, sy in ((cx+int(80*s), y0+int(100*s)), (cx+int(135*s), y0+int(170*s)), (cx+int(60*s), y0+int(220*s))):
        d.ellipse([sx-5, sy-5, sx+5, sy+5], fill=(240, 240, 250))

# ---------- scenes ----------
def spin_frames(cx, cy, K=12):
    fr = []
    for k in range(K):
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        icons3.chakki(L, cx, cy, 1.25, handle_deg=-30 - k*30, motion=True)
        fr.append(L.crop((140, 640, 940, 1300)))
    return fr

def s_hook():
    sp = elem(None, 0.0); sp['frames'] = spin_frames(540, 1010); sp['frate'] = 10
    sp['acx'] = W//2; sp['acy'] = 970
    return [E(scene_bg(540, 1000), 0.0), E(lab('QISSA'), 0.0),
            E(text_layer([('c', 300, 'RASOOLULLAH S.A.W.W. KI BETI', font(46, 'Black'), WHITE, 0),
                          ('c', 390, 'KHUD CHAKKI', font(78, 'Black'), GOLD, 0),
                          ('c', 495, 'PEESTI THIN', font(78, 'Black'), GOLD, 0)]), 0.0),
            sp,
            E(text_layer([('c', 1330, 'KYUN?', font(96, 'Black'), (255, 130, 120), 0)]), R(0, 3.85), sfx='pop', pulse=True),
            E(footer_el(), 0.1)]

def col_pill(cx, y, name, fn, t0, sfx='tick'):
    L = fullbox(); d = ImageDraw.Draw(L)
    d.rounded_rectangle([cx-190, y-56, cx+190, y+56], radius=28, fill=(18, 30, 70, 210), outline=GOLD_LO, width=3)
    fn(L, cx-120, y)
    draw_center(d, cx+45, y-20, name, font(34, 'Black'), WHITE, tracking=2)
    return E(L, t0, sfx=sfx)

def s_split():
    els = [E(scene_bg(540, 900), 0.0), E(lab('1 / 3'), 0.0),
           E(ar_block('كَانَ أَمِيرُ الْمُؤْمِنِينَ عَلَيْهِ السَّلَامُ يَحْتَطِبُ وَيَسْتَقِي وَيَكْنُسُ', 300, 30, WHITE, 960), R(1, 5.0)),
           E(text_layer([('c', 368, 'IMAM SADIQ A.S.  -  AL-KAFI, JILD 5, HADEES 1', font(24, 'SemiBold'), (190, 196, 216), 0)]), R(1, 5.6))]
    dv = fullbox(); ImageDraw.Draw(dv).line([540, 430, 540, 1380], fill=(80, 96, 140), width=3)
    els.append(E(dv, 0.2))
    fa = fullbox(); noor_figure(fa, 280, 780, 0.62, robe=(58, 96, 74), turban=True)
    ff = fullbox(); noor_figure(ff, 800, 780, 0.62, robe=(84, 60, 96))
    ha = fullbox(); draw_center(ImageDraw.Draw(ha), 280, 815, 'IMAM ALI A.S.', font(34, 'Black'), GOLD, tracking=2)
    hf = fullbox(); draw_center(ImageDraw.Draw(hf), 800, 815, 'BIBI FATIMA S.A.', font(34, 'Black'), GOLD, tracking=2)
    els += [E(fa, R(1, 6.6), sfx='pop'), E(ff, R(1, 10.5), sfx='pop'),
            E(ha, R(1, 6.7)), E(hf, R(1, 10.6))]
    for k, ((name, fn), t) in enumerate(zip(ITEMS_ALI, [7.78, 8.68, 9.58])):
        els.append(col_pill(280, 950 + k*140, name, fn, R(1, t)))
    for k, ((name, fn), t) in enumerate(zip(ITEMS_FATIMA, [12.30, 13.28, 14.40])):
        els.append(col_pill(800, 950 + k*140, name, fn, R(1, t)))
    els += [chip11('AL-KAFI  -  JILD 5, HADEES 1  (SHIA LIBRARY)'), E(footer_el(), 0.3)]
    return els

def s_door():
    di = fullbox(); door_icon(di, 540, 870, 1.15)
    a_in = fullbox(); icons3.arrow_line(a_in, 300, 700, 400, 780, GREEN, 10, 30)
    a_out = fullbox(); icons3.arrow_line(a_out, 780, 700, 680, 780, (228, 160, 90), 10, 30)
    return [E(scene_bg(540, 900), 0.0), E(lab('2 / 3'), 0.0),
            E(text_layer([('c', 310, 'KAAM KI TAQSEEM', font(64, 'Black'), GOLD, 0),
                          ('c', 400, 'RASOOLULLAH S.A.W.W. NE', font(40, 'Black'), WHITE, 0)]), 0.0),
            E(di, R(2, 16.0), sfx='pop'),
            E(a_in, R(2, 21.9)), E(a_out, R(2, 24.9)),
            E(text_layer([('c', 1200, 'ANDAR KA KAAM', font(40, 'Black'), WHITE, 0),
                          ('c', 1266, 'BIBI FATIMA S.A.', font(44, 'Black'), (150, 236, 176), 0)]), R(2, 22.0), sfx='tick'),
            E(text_layer([('c', 1350, 'BAHAR KA KAAM', font(40, 'Black'), WHITE, 0),
                          ('c', 1416, 'IMAM ALI A.S.', font(44, 'Black'), (255, 200, 140), 0)]), R(2, 25.0), sfx='tick'),
            chip11("MUSTADRAK AL-WASA'IL  -  J13, BAB 17, H1 (14705)"), E(footer_el(), 0.3)]

def s_quote():
    q = fullbox(); glow(q, 540, 760, 380, (250, 214, 124), 55)
    return [E(scene_bg(540, 800), 0.0), E(lab('FARMAN'), 0.0),
            E(text_layer([('c', 310, 'BIBI FATIMA S.A. NE FARMAYA:', font(38, 'Black'), (190, 196, 216), 0)]), 0.0),
            E(q, 0.0, flicker=True),
            E(text_layer([('c', 830, '"', font(120, 'Black'), GOLDC, 0)]), R(3, 28.6)),
            E(text_layer([('c', 950, 'ALLAH KE SIWA', font(60, 'Black'), WHITE, 0),
                          ('c', 1040, 'KOI NAHI JAANTA', font(60, 'Black'), WHITE, 0),
                          ('c', 1150, 'KE MUJHE KITNI', font(56, 'Black'), GOLD, 0),
                          ('c', 1250, 'KHUSHI HUI"', font(56, 'Black'), GOLD, 0)]), R(3, 29.1), sfx='shimmer'),
            chip11("MUSTADRAK AL-WASA'IL  -  H1 (14705), QURB AL-ISNAD"), E(footer_el(), 0.3)]

def s_seekh():
    h1 = icons2.d_heart()
    return [E(scene_bg(540, 900), 0.0), E(lab('3 / 3'), 0.0),
            E(text_layer([('c', 330, 'SEEKH', font(80, 'Black'), GOLD, 0)]), 0.0),
            E(h1, 0.2, zoom=True, floaty=True, shine=True),
            E(text_layer([('c', 1080, 'KAAM KI TAQSEEM', font(62, 'Black'), WHITE, 0),
                          ('c', 1170, 'PYAAR SE,', font(62, 'Black'), GOLD, 0),
                          ('c', 1280, 'AUR GHAR ME SAATH', font(62, 'Black'), GOLD, 0)]), R(4, 33.3), sfx='pop'),
            E(footer_el(), 0.3)]

def s_question():
    ic = icons2.d_mosque()
    bk = fullbox(); d = ImageDraw.Draw(bk)
    d.rounded_rectangle([90, 1300, 990, 1460], radius=40, fill=GOLDC)
    draw_center(d, 540, 1322, 'COMMENT MEIN BATAO', font(46, 'Black'), (20, 22, 40), tracking=4)
    return [E(chrome_s('AHKAM SEEKHO'), 0.0), E(ic, 0.0, zoom=True, floaty=True, shine=True),
            E(text_layer([('c', 1050, 'AAPKE GHAR ME KAAM', font(58, 'Black'), WHITE, 0),
                          ('c', 1140, 'KAISE BAANTA JATA HAI?', font(52, 'Black'), GOLD, 0)]), R(5, 36.5), sfx='pop'),
            E(bk, R(5, 38.2), sfx='tick', pulse=True)]

def s_account():
    return account_card(B[6], 2.2, 2.8)

def scenes():
    return [(B[0], B[1], s_hook()), (B[1], B[2], s_split()), (B[2], B[3], s_door()),
            (B[3], B[4], s_quote()), (B[4], B[5], s_seekh()), (B[5], B[6], s_question()),
            (B[6], B[7], s_account())]

SENT = [("Rasoolullah s.a.w.w. ki beti khud chakki peesti thin. Kyun?", 0, 4.52),
        ("Imam Sadiq a.s. farmate hain:", 4.52, 6.62),
        ("Imam Ali a.s. lakdiyan laate, paani bharte aur jhadu dete the.", 6.62, 10.46),
        ("Aur Bibi Fatima s.a. chakki peesti, aata goondhti aur roti pakati thin.", 10.46, 15.34),
        ("Ek riwayat me hai: dono ne Rasoolullah s.a.w.w. se ghar ke kaam ki baat ki.", 15.47, 19.99),
        ("Aap s.a.w.w. ne andar ka kaam Bibi Fatima s.a. ko,", 19.99, 24.57),
        ("aur bahar ka kaam Imam Ali a.s. ko diya.", 24.57, 27.39),
        ("Bibi Fatima s.a. ne farmaya: Allah ke siwa koi nahi jaanta ke mujhe kitni khushi hui.", 27.39, 32.36),
        ("Seekh: kaam ki taqseem pyaar se, aur ghar me saath.", 32.36, 36.32),
        ("Aapke ghar me kaam kaise baanta jata hai? Comment mein batao!", 36.32, 39.0)]

def captions():
    w = json.load(open('/tmp/ahkam10/w11.json'))['words']
    ow = json.load(open('/tmp/ahkam10/asr_outro.json'))
    words = [(s, e, x) for s, e, x in w] + [(OUTRO_T + s, OUTRO_T + e, x) for s, e, x in ow]
    sent = SENT + [("Isi tarah aur ahkam seekhne ke liye Ahkam Seekho ko follow kijiye.", OUTRO_T - 0.01, OUTRO_T + 4.2)]
    return Captions(build_captions(sent, words))

if __name__ == '__main__':
    sc = scenes()
    if len(sys.argv) > 1 and sys.argv[1] == 'sfx':
        json.dump(collect_sfx(sc), open('/tmp/ahkam10/sfx11.json', 'w')); print(collect_sfx(sc))
    elif len(sys.argv) > 1 and sys.argv[1] == 'stills':
        import os; os.makedirs('/tmp/ahkam10/st11', exist_ok=True)
        cap = captions()
        for tt in [float(x) for x in sys.argv[2:]]:
            for a, b, els in sc:
                if a <= tt < b: break
            for e in els: prep_x(e)
            bg = build_bg().convert('RGBA')
            for e in els: paste_x(bg, e, tt - a, tt)
            bg.alpha_composite(make_vignette()); cap.paint(bg, tt)
            bg.convert('RGB').save(f'/tmp/ahkam10/st11/t{tt:05.2f}.png'); print('still', tt)
    else:
        f0, f1, k = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
        run2(sc, TOTAL, f'/tmp/ahkam10/w2c{k}.mp4', f0, f1, captions=captions())
