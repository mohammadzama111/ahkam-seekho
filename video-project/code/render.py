# Ahkam Seekho video 02 - Style 1 renderer (1080x1920, 30fps)
import math, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FPS = 30
GOLD = (230, 184, 84)
GOLD_DIM = (150, 122, 66)
WHITE = (245, 241, 232)
SKIN = (238, 196, 156)
NAVY_DEEP = (4, 8, 32)
NAVY_GLOW = (24, 44, 104)
FONT_PATH = '/home/sandbox/.fonts/PlayfairDisplay-Bold.ttf'

_fonts = {}
TEXT_SCALE = 1.12  # standing rule: all on-screen text thoda bada (~10-15%)
def font(size, weight='Bold'):
    size = max(8, int(round(size * TEXT_SCALE)))
    key = (size, weight)
    if key not in _fonts:
        f = ImageFont.truetype(FONT_PATH, size)
        f.set_variation_by_name(weight)
        _fonts[key] = f
    return _fonts[key]

def text_w(f, s): return f.getlength(s)

def draw_center(d, cx, y, s, f, fill, tracking=0):
    if tracking:
        tot = sum(text_w(f, ch) for ch in s) + tracking * (len(s) - 1)
        x = cx - tot / 2
        for ch in s:
            d.text((x, y), ch, font=f, fill=fill)
            x += text_w(f, ch) + tracking
    else:
        d.text((cx - text_w(f, s) / 2, y), s, font=f, fill=fill)

def draw_rich(d, cx, y, spans, f):
    tot = sum(text_w(f, s) for s, _ in spans)
    x = cx - tot / 2
    for s, col in spans:
        d.text((x, y), s, font=f, fill=col)
        x += text_w(f, s)

# ---------- background ----------
def build_bg():
    bg = Image.new('RGB', (W, H), NAVY_DEEP)
    glow = Image.new('L', (W, H), 0)
    dg = ImageDraw.Draw(glow)
    cx, cy, R = W // 2, int(H * 0.42), 950
    dg.ellipse([cx - R, cy - R, cx + R, cy + R], fill=72)
    glow = glow.filter(__import__('PIL.ImageFilter', fromlist=['GaussianBlur']).GaussianBlur(260))
    gl = Image.new('RGB', (W, H), NAVY_GLOW)
    bg = Image.composite(gl, bg, glow)
    # subtle vertical darkening at bottom
    grad = Image.new('L', (1, H))
    for y in range(H):
        grad.putpixel((0, y), int(60 * max(0, (y - H * 0.55) / (H * 0.45))))
    bg = Image.composite(Image.new('RGB', (W, H), (2, 4, 20)), bg, grad.resize((W, H)))
    rnd = random.Random(42)
    stars = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(stars)
    for _ in range(210):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.choice([1, 1, 1, 2, 2, 3])
        a = rnd.randint(90, 220)
        ds.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))
    for _ in range(14):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.uniform(2.5, 4.5)
        ds.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rnd.randint(150, 230)))
    out = bg.convert('RGBA')
    out.alpha_composite(stars)
    return out

# ---------- shared chrome ----------
def layer():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))

def add_label(L, text, y=235, color=GOLD, size=46):
    d = ImageDraw.Draw(L)
    draw_center(d, W // 2, y, text, font(size), color, tracking=10)
    w = text_w(font(size), text) + 10 * (len(text) - 1)
    d.line([(W // 2 - w / 2, y + size + 22), (W // 2 + w / 2, y + size + 22)], fill=color, width=3)

def add_dots(L, total, filled, y=350):
    d = ImageDraw.Draw(L)
    r, gap = 10, 46
    x0 = W // 2 - (total - 1) * gap / 2
    for i in range(total):
        col = GOLD if i < filled else (70, 74, 104)
        d.ellipse([x0 + i * gap - r, y - r, x0 + i * gap + r, y + r], fill=col)

def add_footer(L):
    d = ImageDraw.Draw(L)
    draw_center(d, W // 2, 1715, 'AHKAM SEEKHO', font(40), GOLD, tracking=14)
    for sx, sy in [(250, 1728), (830, 1720), (205, 1760), (875, 1755)]:
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=GOLD)

def tracked_w(f, s, tr):
    return sum(text_w(f, ch) for ch in s) + tr * (len(s) - 1)

def add_chip(L, text='SISTANI  -  MASALA 928', y=1560):
    d = ImageDraw.Draw(L)
    csz = 34
    while csz > 18 and tracked_w(font(csz), text, 3) + 76 > 1000:
        csz -= 1
    f = font(csz)
    tw = tracked_w(f, text, 3)
    pw, ph = tw + 76, 74
    x0, y0 = W // 2 - pw / 2, y
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], radius=ph // 2, outline=GOLD, width=3)
    draw_center(d, W // 2, y0 + 15, text, f, GOLD, tracking=3)

def add_circle(L, cy=700, r=265):
    d = ImageDraw.Draw(L)
    d.ellipse([W // 2 - r, cy - r, W // 2 + r, cy + r], outline=GOLD, width=5)

def add_divider(L, y=1400):
    d = ImageDraw.Draw(L)
    d.line([(W // 2 - 70, y), (W // 2 + 70, y)], fill=(120, 124, 150), width=3)

# ---------- icons (drawn in a 560x560 box centered at (540,700)) ----------
IB = 280  # half-size of icon box
def ic_layer():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))

def icon_glyph(L, ch):
    add_circle(L)
    d = ImageDraw.Draw(L)
    f = font(430, 'Black')
    bb = d.textbbox((0, 0), ch, font=f)
    d.text((W//2 - (bb[2]-bb[0])/2 - bb[0], 700 - (bb[3]-bb[1])/2 - bb[1]), ch, font=f, fill=GOLD)

def icon_musalla(L):
    add_circle(L)
    d = ImageDraw.Draw(L)
    cx, cy = W//2, 700
    mw, mh = 300, 380
    x0, y0 = cx-mw//2, cy-mh//2
    d.rounded_rectangle([x0, y0, x0+mw, y0+mh], radius=28, fill=GOLD)
    for i in range(7):
        fx = x0 + 14 + i*(mw-28)/6
        d.line([(fx, y0+mh+6), (fx, y0+mh+34)], fill=GOLD, width=8)
    aw = 170
    d.rounded_rectangle([cx-aw//2, y0+70, cx+aw//2, y0+mh-40], radius=20, fill=NAVY_DEEP)
    d.pieslice([cx-aw//2, y0+10, cx+aw//2, y0+10+aw], 180, 360, fill=NAVY_DEEP)
    d.ellipse([cx-16, y0+34, cx+16, y0+66], fill=GOLD)

def icon_pillars(L):
    add_circle(L)
    d = ImageDraw.Draw(L)
    cx, base = W//2, 860
    cw, gap, hts = 62, 46, [330, 330, 330, 330, 330]
    tot = 5*cw + 4*gap
    x = cx - tot/2
    for i, h in enumerate(hts):
        x0 = x + i*(cw+gap)
        d.rectangle([x0, base-h, x0+cw, base], fill=GOLD)
        d.polygon([(x0, base-h), (x0+cw, base-h), (x0+cw/2, base-h-30)], fill=GOLD)
    d.rectangle([cx-tot/2-24, base+6, cx+tot/2+24, base+22], fill=GOLD)

def icon_heart(L):
    add_circle(L)
    d = ImageDraw.Draw(L)
    cx, cy, s = W//2, 690, 150
    d.ellipse([cx-s, cy-s, cx, cy], fill=GOLD)
    d.ellipse([cx, cy-s, cx+s, cy], fill=GOLD)
    d.polygon([(cx-s+8, cy-s//4), (cx+s-8, cy-s//4), (cx, cy+s)], fill=GOLD)

def _head(d, cx, cy, r=62):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN)
    d.pieslice([cx-r, cy-r, cx+r, cy+r], 180, 360, fill=WHITE)
    d.rectangle([cx-r, cy-r*0.55, cx+r, cy-r*0.28], fill=GOLD)

def icon_hands(L):
    add_circle(L)
    d = ImageDraw.Draw(L)
    cx = W//2
    _head(d, cx, 640, 66)
    d.rounded_rectangle([cx-95, 730, cx+95, 920], radius=30, fill=WHITE)
    for sgn in (-1, 1):
        hx = cx + sgn*150
        d.rounded_rectangle([hx-48, 520, hx+48, 760], radius=46, fill=SKIN)
        d.rounded_rectangle([hx-52, 730, hx+52, 810], radius=22, fill=WHITE)
        for i in range(4):
            fx = hx - 36 + i*24
            d.line([(fx, 528), (fx, 578)], fill=(206,162,122), width=5)

def icon_stand(L):
    add_circle(L)
    d = ImageDraw.Draw(L)
    cx = W//2
    _head(d, cx, 560)
    d.polygon([(cx-95, 660), (cx+95, 660), (cx+120, 920), (cx-120, 920)], fill=WHITE)
    d.rounded_rectangle([cx-120, 890, cx+120, 930], radius=20, fill=WHITE)

def icon_ruku(L):
    add_circle(L)
    d = ImageDraw.Draw(L)
    cx = W//2
    d.rounded_rectangle([cx-190, 660, cx+60, 740], radius=38, fill=WHITE)   # back (horizontal)
    d.rounded_rectangle([cx+20, 700, cx+110, 920], radius=30, fill=WHITE)   # legs
    d.rounded_rectangle([cx-40, 890, cx+130, 930], radius=18, fill=WHITE)   # base
    _head(d, cx-230, 700, 58)                                               # head forward-down
    d.rounded_rectangle([cx-190, 730, cx-40, 790], radius=28, fill=WHITE)   # arms down

def icon_sajda(L):
    add_circle(L)
    d = ImageDraw.Draw(L)
    cx = W//2
    d.rounded_rectangle([cx-60, 760, cx+170, 850], radius=40, fill=WHITE)   # body low
    d.rounded_rectangle([cx+90, 700, cx+185, 800], radius=35, fill=WHITE)   # folded legs
    d.rounded_rectangle([cx-130, 820, cx+160, 872], radius=24, fill=WHITE)  # base/arms
    _head(d, cx-140, 800, 58)                                               # head to ground

def icon_mosque(L):
    add_circle(L)
    d = ImageDraw.Draw(L)
    cx = W//2
    gold = GOLD
    d.rectangle([cx-160, 700, cx+160, 900], fill=gold)                      # base
    d.pieslice([cx-120, 520, cx+120, 780], 180, 360, fill=gold)             # dome
    d.polygon([(cx-8, 505), (cx+8, 505), (cx, 462)], fill=gold)             # finial
    d.pieslice([cx-46, 780, cx+46, 900], 180, 360, fill=NAVY_DEEP)          # door arch
    d.rectangle([cx-46, 840, cx+46, 900], fill=NAVY_DEEP)
    for sgn in (-1, 1):                                                     # minarets
        mx = cx + sgn*205
        d.rectangle([mx-26, 580, mx+26, 900], fill=gold)
        d.polygon([(mx-30, 580), (mx+30, 580), (mx, 505)], fill=gold)
        d.ellipse([mx-10, 468, mx+10, 488], fill=gold)

# ---------- scenes ----------
def scene_s1():
    L = layer(); add_label(L, 'NAMAZ KE ARKAN'); icon_glyph(L, '?')
    d = ImageDraw.Draw(L)
    draw_center(d, W//2, 1130, 'NAMAZ KE KITNE', font(86, 'Black'), GOLD, tracking=2)
    draw_center(d, W//2, 1250, 'HISSE WAJIB?', font(86, 'Black'), GOLD, tracking=2)
    add_footer(L)
    return L

def scene_s2():
    L = layer(); add_label(L, 'NAMAZ KE ARKAN'); icon_musalla(L)
    d = ImageDraw.Draw(L)
    draw_rich(d, W//2, 1150, [('11', GOLD), (' WAJIB.', WHITE)], font(88, 'Black'))
    draw_rich(d, W//2, 1270, [('5', GOLD), (' ARKAN.', WHITE)], font(88, 'Black'))
    add_divider(L, 1420); add_chip(L, y=1480); add_footer(L)
    return L

def scene_s3():
    L = layer(); add_label(L, 'NAMAZ KE ARKAN'); icon_pillars(L)
    d = ImageDraw.Draw(L)
    draw_rich(d, W//2, 1180, [('Arkan', GOLD), (' = namaz ke', WHITE)], font(76, 'Black'))
    draw_rich(d, W//2, 1295, [('sutoon', GOLD), ('.', WHITE)], font(76, 'Black'))
    add_divider(L, 1435); add_chip(L, y=1495); add_footer(L)
    return L

CARDS = [
    ('RUKN 01/05', 'Niyyat', None, icon_heart),
    ('RUKN 02/05', 'Takbiratul Ehram', 'khade hokar', icon_hands),
    ('RUKN 03/05', 'Qiyam', 'ruku se pehle wala', icon_stand),
    ('RUKN 04/05', 'Ruku', None, icon_ruku),
    ('RUKN 05/05', 'Do Sajde', 'ek rakat me', icon_sajda),
]
def scene_card(i):
    label, name, gloss, iconf = CARDS[i]
    L = layer(); add_label(L, label); add_dots(L, 5, i + 1); iconf(L)
    d = ImageDraw.Draw(L)
    name_size = 84 if len(name) <= 14 else 68
    draw_center(d, W//2, 1170, name, font(name_size, 'Black'), WHITE)
    if gloss:
        draw_center(d, W//2, 1170 + name_size + 42, gloss, font(52, 'SemiBold'), GOLD)
    add_divider(L, 1435); add_chip(L, y=1495); add_footer(L)
    return L

def scene_s9():
    L = layer(); add_label(L, 'BAAKI 6 WAJIB HISSE'); icon_glyph(L, '6')
    d = ImageDraw.Draw(L)
    draw_rich(d, W//2, 1130, [("Qira'at, Zikr, Tashahhud,", WHITE)], font(60, 'Bold'))
    draw_rich(d, W//2, 1220, [('Salaam, Tartib, Muwalat', WHITE)], font(60, 'Bold'))
    draw_rich(d, W//2, 1345, [('Bhool se chhoote to namaz ', WHITE), ('batil nahi', GOLD), ('.', WHITE)], font(52, 'SemiBold'))
    add_divider(L, 1455); add_chip(L, y=1515); add_footer(L)
    return L

def scene_s10():
    L = layer(); add_label(L, 'AHKAM SEEKHO'); icon_mosque(L)
    d = ImageDraw.Draw(L)
    draw_rich(d, W//2, 1105, [('Ye ', WHITE), ('5 Arkan', GOLD), (' yaad rakho.', WHITE)], font(66, 'Black'))
    draw_center(d, W//2, 1205, 'Roz ek naya hukm', font(60, 'Black'), WHITE)
    draw_center(d, W//2, 1295, 'Follow karo', font(60, 'Black'), GOLD)
    bw, bh = 460, 110
    bx, by = W//2 - bw//2, 1425
    d.rounded_rectangle([bx, by, bx+bw, by+bh], radius=bh//2, fill=GOLD)
    draw_center(d, W//2, by + 22, '+  FOLLOW', font(52, 'Bold'), (20, 22, 40), tracking=4)
    add_footer(L)
    return L

# timeline: (builder, t_start, t_end)
SCENES = [
    (scene_s1,      0.00,  2.36),
    (scene_s2,      2.36,  8.90),
    (scene_s3,      8.90, 13.30),
    (lambda: scene_card(0), 13.30, 15.00),
    (lambda: scene_card(1), 15.00, 17.10),
    (lambda: scene_card(2), 17.10, 21.00),
    (lambda: scene_card(3), 21.00, 22.60),
    (lambda: scene_card(4), 22.60, 25.60),
    (scene_s9,     25.60, 36.00),
    (scene_s10,    36.00, 40.50),
]
TOTAL = 40.5
FADE_IN, FADE_OUT = 0.35, 0.30
RISE = 26

def ease(x):
    return 1 - (1 - x) ** 3

def main():
    bg = build_bg()
    stills = [(fn(), a, b) for fn, a, b in SCENES]
    nframes = int(TOTAL * FPS)
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
           '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
           '/tmp/ahkam02/video_raw.mp4']
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(nframes):
        t = n / FPS
        frame = bg.copy()
        for still, a, b in stills:
            if t < a - FADE_OUT or t > b + FADE_IN:
                continue
            # fade in after scene start, fade out at scene end
            alpha = 1.0
            dy = 0
            if t < a + FADE_IN:
                p = ease((t - a) / FADE_IN)
                alpha = min(alpha, p)
                dy = int(RISE * (1 - p))
            if t > b - FADE_OUT:
                p = ease((b - t) / FADE_OUT)
                alpha = min(alpha, p)
            if alpha <= 0:
                continue
            sl = still
            if alpha < 0.999:
                sl = still.copy()
                r, g, bch, al = sl.split()
                al = al.point(lambda v: int(v * alpha))
                sl.putalpha(al)
            frame.alpha_composite(sl, (0, dy))
        proc.stdin.write(frame.convert('RGB').tobytes())
        if n % 150 == 0:
            print(f'frame {n}/{nframes}', flush=True)
    proc.stdin.close(); proc.wait()
    print('render done')

if __name__ == '__main__':
    main()
