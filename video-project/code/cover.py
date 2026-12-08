# Reusable reel cover template: python3 cover.py  (builds all covers)
import sys
sys.path.insert(0, '/tmp/ahkam02')
from engine import *
import icons2, icons3
from icons3 import glow
from render import tracked_w

GOLDC = (230, 184, 84)
CXC = 500
ACCENT = {'gold': (230, 184, 84), 'red': (228, 84, 84), 'green': (96, 214, 132)}

def place(ic, cx, cy, scale=1.0):
    bb = ic.getbbox(); crop = ic.crop(bb)
    crop = crop.resize((int(crop.size[0]*scale), int(crop.size[1]*scale)), Image.LANCZOS)
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    out.alpha_composite(crop, (int(cx - crop.size[0]/2), int(cy - crop.size[1]/2)))
    return out

def make_cover(path, num, lines, icon_fn, source, accent='gold', icon_scale=0.8, size=96):
    bg = build_bg().convert('RGBA')
    # glow behind icon
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); glow(g, CXC, 1215, 300, (250, 214, 124), 38)
    bg.alpha_composite(g)
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # gold border frame around safe zone
    d.rounded_rectangle([40, 300, 960, 1620], radius=40, outline=GOLDC, width=4)
    # top handle + crescent mark
    draw_center(d, CXC, 340, '@AHKAMSEEKHO', font(38, 'Bold'), GOLDC, tracking=6)
    # chip
    t = f'HUKM {num:02d}'
    f = font(54, 'Black'); tw = tracked_w(f, t, 4); pw = tw + 90
    d.rounded_rectangle([CXC-pw/2, 450, CXC+pw/2, 450+92], radius=46, fill=GOLDC)
    draw_center(d, CXC, 450+14, t, f, (20, 22, 40), tracking=4)
    # accent dot
    d.ellipse([CXC-12, 566, CXC+12, 590], fill=ACCENT[accent])
    # topic text (max 2 lines, auto-fit width 900)
    y = 640
    for ln in lines:
        s = size
        while s > 50 and tracked_w(font(s, 'Black'), ln, 2) > 840: s -= 2
        draw_center(d, CXC, y, ln, font(s, 'Black'), GOLDC, tracking=2)
        y += int(s*1.25)
    bg.alpha_composite(L)
    bg.alpha_composite(place(icon_fn(), CXC, 1190, icon_scale))
    L2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(L2)
    draw_center(d2, CXC, 1475, '1 MINUTE ME 1 HUKM', font(40, 'Bold'), WHITE, tracking=5)
    f = font(28, 'Bold'); tw = tracked_w(f, source, 2); pw = tw + 64
    d2.rounded_rectangle([CXC-pw/2, 1535, CXC+pw/2, 1535+62], radius=31, outline=GOLDC, width=3)
    draw_center(d2, CXC, 1535+13, source, f, GOLDC, tracking=2)
    bg.alpha_composite(L2)
    bg.convert('RGB').save(path)

def clean_face():
    """Clean face icon, no headband: gold ring, skin gradient, white cap, brows, eyes, nose, smile."""
    S = 4
    im = Image.new('RGBA', (531*S, 531*S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = 265*S
    d.ellipse([6*S, 6*S, 525*S, 525*S], outline=GOLDC, width=4*S)
    skin, shade = (244, 205, 165), (226, 180, 140)
    d.ellipse([c-196*S+2*S, c-86*S, c-146*S+2*S, c+24*S], fill=shade)      # ears
    d.ellipse([c+146*S-2*S, c-86*S, c+196*S-2*S, c+24*S], fill=shade)
    d.ellipse([c-152*S, c-170*S, c+152*S, c+172*S], fill=skin)             # face
    d.pieslice([c-158*S, c-182*S, c+158*S, c+60*S], 180, 360, fill=(246, 247, 252))  # cap
    d.chord([c-158*S, c-182*S, c+158*S, c+60*S], 0, 180, fill=skin) if False else None
    d.rectangle([c-152*S, c-60*S, c+152*S, c-30*S], fill=skin)             # cut cap lower edge to a clean curve
    d.arc([c-150*S, c-110*S, c+150*S, c+10*S], 200, 340, fill=(206, 210, 226), width=4*S)
    for sx in (-1, 1):
        ex = c + sx*58*S
        d.ellipse([ex-17*S, c+6*S, ex+17*S, c+34*S], fill=(36, 30, 32))     # eyes
        d.ellipse([ex-6*S, c+10*S, ex+2*S, c+18*S], fill=(255, 255, 255))
        d.arc([ex-30*S, c-30*S, ex+30*S, c+0*S], 200, 340, fill=(60, 44, 36), width=7*S)  # brows
    d.arc([c-18*S, c+40*S, c+18*S, c+84*S], 20, 160, fill=(200, 140, 108), width=5*S)       # nose
    d.arc([c-52*S, c+70*S, c+52*S, c+128*S], 20, 160, fill=(170, 96, 80), width=8*S)        # smile
    return im.resize((531, 531), Image.LANCZOS)

def clean_drop():
    """Water drop icon, no white ripple: gold ring, gold-rimmed blue gradient drop."""
    S = 4
    N = 531*S
    im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = 265*S
    d.ellipse([6*S, 6*S, 525*S, 525*S], outline=GOLDC, width=4*S)
    def drop_mask(r, cy_circle, top):
        m = Image.new('L', (N, N), 0); md = ImageDraw.Draw(m)
        md.ellipse([c-r, cy_circle-r, c+r, cy_circle+r], fill=255)
        import math
        a = math.asin(r/(cy_circle-top))
        tx = r*math.cos(a)
        ty = cy_circle - r*math.sin(a)*0 - (r*r)/(cy_circle-top)
        md.polygon([(c, top), (c-r*math.cos(a), cy_circle-r*math.sin(a)), (c+r*math.cos(a), cy_circle-r*math.sin(a))], fill=255)
        return m
    outer = drop_mask(96*S, 330*S, 110*S)
    inner = drop_mask(78*S, 334*S, 150*S)
    gold = Image.new('RGBA', (N, N), (0, 0, 0, 0))
    grad = Image.new('RGBA', (1, N))
    for y in range(N):
        t = min(1, max(0, (y-110*S)/(430*S-110*S)))
        grad.putpixel((0, y), (int(246-60*t), int(214-70*t), int(124-70*t), 255))
    im.paste(grad.resize((N, N)), (0, 0), outer)
    bl = Image.new('RGBA', (1, N))
    for y in range(N):
        t = min(1, max(0, (y-150*S)/(410*S-150*S)))
        bl.putpixel((0, y), (int(150-80*t), int(196-70*t), int(246-50*t), 255))
    im.paste(bl.resize((N, N)), (0, 0), inner)
    return im.resize((531, 531), Image.LANCZOS)

def d_turbah():
    import vid10s2
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse([540-265, 700-265, 540+265, 700+265], outline=GOLDC, width=4)
    vid10s2.turbah(L, 540, 700, 360, 240, halo=False)
    return L

def d_chakki_c():
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse([540-265, 700-265, 540+265, 700+265], outline=GOLDC, width=4)
    import icons3
    icons3.chakki(L, 540, 800, 1.15, motion=True)
    return L

def d_glass():
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse([540-265, 700-265, 540+265, 700+265], outline=GOLDC, width=4)
    import icons3
    icons3.ic_glass(L, 540, 690, ripple=True)
    icons3.mark = None
    from vid10s2 import mark_tick
    mark_tick(L, 660, 800, 40)
    return L

def d_heart_noor():
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse([540-265, 700-265, 540+265, 700+265], outline=GOLDC, width=4)
    import icons3
    icons3.glow(L, 540, 700, 200, (250, 214, 124), 90)
    icons3.ic_heart_sm(L, 540, 700, 8.0)
    return L

def d_heart_tongue():
    L = d_heart_noor()
    import icons3
    icons3.ic_tongue_cross(L, 660, 830, 1.2)
    return L

COVERS = [
    ('03', 3, ['BHOOL KAR', 'KHAYA?'], d_glass, 'AYATULLAH SISTANI D.Z.', 'gold'),
    ('05B', 5, ['NIYYAT KAHAN', 'WAJIB?'], d_heart_noor, 'AYATULLAH SISTANI D.Z.', 'gold'),
    ('06C', 6, ['NIYYAT', 'ZUBAAN SE?'], d_heart_tongue, 'AYATULLAH SISTANI D.Z.', 'gold'),
    ('10v2', 10, ['SHIA TURBAH KO', 'SAJDA NAHI KARTE'], d_turbah, 'SISTANI', 'red'),
    ('11', 11, ['BIBI FATIMA S.A.', 'KHUD CHAKKI PEESTI'], d_chakki_c, 'AL-KAFI', 'red'),
    ('10', 10, ['SAJDE ME', 'TURBAH KYUN?'], d_turbah, 'SISTANI', 'gold'),
    ('08', 8, ['WUZU KI', '5 GHALTIYAN'], clean_drop, 'SISTANI', 'red'),
    ('01', 1, ['WUZU ME SIRF', '4 WAJIB'], clean_face, 'SISTANI', 'gold'),
    ('02', 2, ['NAMAZ KE', '5 ARKAN'], icons2.d_musalla, 'SISTANI', 'gold'),
    ('09', 9, ['KARIM-E', 'AHLEBAIT'], icons2.d_crescent, 'AHLEBAIT QISSA', 'green'),
    ('04A', 4, ['NIYYAT', 'KYA HAI?'], icons2.d_heart, 'SISTANI', 'gold'),
]
if __name__ == '__main__':
    import os; os.makedirs('/tmp/covers', exist_ok=True)
    only = sys.argv[1:] 
    for tag, n, lines, ic, src, acc in COVERS:
        if only and tag not in only: continue
        make_cover(f'/tmp/covers/cover-{tag}.png', n, lines, ic, src, acc)
        print('cover', tag)
