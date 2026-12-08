# Style 2: full illustrated scenes - characters, environments, props (navy+gold identity)
import math
from PIL import Image, ImageDraw
from render import *
from icons2 import fill_grad, vgrad, soft_glow, GOLD_HI, GOLD_LO, SKIN_HI, SKIN_LO, BLUE, RED, WHITE_HI, WHITE_LO, EDGE

CX = W // 2

def sunburst(L, cx, cy, r0, r1, col=(30, 42, 88), n=18, width_deg=9):
    d = ImageDraw.Draw(L)
    for i in range(n):
        a = i * (360 / n)
        a1, a2 = math.radians(a - width_deg/2), math.radians(a + width_deg/2)
        p = [(cx + r0*math.cos(math.radians(a)), cy + r0*math.sin(math.radians(a))),
             (cx + r1*math.cos(a1), cy + r1*math.sin(a1)),
             (cx + r1*math.cos(a2), cy + r1*math.sin(a2))]
        d.polygon(p, fill=col)

def floor_band(L, y=1420, col=(16, 24, 56), line=GOLD_LO):
    d = ImageDraw.Draw(L)
    for yy in range(y, H):
        k = (yy - y) / max(1, H - y)
        c = tuple(int(col[i] * (1.0 + 0.55 * (1 - k)) ) for i in range(3))
        d.line([(0, yy), (W, yy)], fill=tuple(min(255, v) for v in c) + (255,))
    # perspective tile lines
    for i in range(-6, 8):
        d.line([(W/2 + i*60, y), (W/2 + i*230, y + 90)], fill=(40, 56, 104, 120), width=2)
    d.line([(0, y + 46), (W, y + 46)], fill=(40, 56, 104, 110), width=2)
    d.line([(0, y), (W, y)], fill=line, width=4)

def floor_shadow(L, cx, y, rx=170, ry=22, a=120):
    from PIL import ImageFilter
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([cx-rx, y-ry+10, cx+rx, y+ry+10], fill=(0, 0, 10, a))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    L.alpha_composite(sh)

def glow(L, cx, cy, r=420, col=(110, 130, 220), a=70):
    from PIL import ImageFilter
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([cx-r, cy-r, cx+r, cy+r], fill=col + (a,))
    g = g.filter(ImageFilter.GaussianBlur(r*0.45))
    L.alpha_composite(g)

def _limb(L, x0, y0, x1, y1, w, col_hi, col_lo):
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.line([(x0, y0), (x1, y1)], fill=255, width=int(w))
    dm.ellipse([x1-w/2, y1-w/2, x1+w/2, y1+w/2], fill=255)
    L.alpha_composite(fill_grad(m, col_hi, col_lo))

def person(L, cx, cy, s=1.0, pose='stand', kurta_hi=WHITE_HI, kurta_lo=WHITE_LO, daadi=True, hijab=None):
    """Full character. cy = head center. Returns dict of key points for props/anim."""
    r = 56*s
    # legs (simple, below kurta)
    d = ImageDraw.Draw(L)
    body_top = cy + r + 8*s
    body_bot = body_top + 300*s
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.polygon([(cx-95*s, body_top), (cx+95*s, body_top), (cx+118*s, body_bot), (cx-118*s, body_bot)], fill=255)
    dm.rounded_rectangle([cx-118*s, body_bot-30*s, cx+118*s, body_bot+8*s], radius=16*s, fill=255)
    L.alpha_composite(fill_grad(m, kurta_hi, kurta_lo))
    d.line([(cx, body_top+30*s), (cx, body_bot-20*s)], fill=EDGE, width=max(2, int(4*s)))
    # feet
    for sgn in (-1, 1):
        fx = cx + sgn*55*s
        fm = Image.new('L', (W, H), 0)
        dfm = ImageDraw.Draw(fm)
        dfm.rounded_rectangle([fx-38*s, body_bot+4*s, fx+38*s, body_bot+34*s], radius=14*s, fill=255)
        L.alpha_composite(fill_grad(fm, SKIN_HI, SKIN_LO))
    # head
    hm = Image.new('L', (W, H), 0)
    dh = ImageDraw.Draw(hm)
    dh.ellipse([cx-r, cy-r, cx+r, cy+r], fill=255)
    L.alpha_composite(fill_grad(hm, SKIN_HI, SKIN_LO))
    if hijab:
        hh = Image.new('L', (W, H), 0)
        dhh = ImageDraw.Draw(hh)
        dhh.pieslice([cx-r*1.18, cy-r*1.18, cx+r*1.18, cy+r*1.18], 150, 30, fill=255)
        dhh.pieslice([cx-r*1.18, cy-r*1.3, cx+r*1.18, cy+r*0.9], 180, 360, fill=255)
        dhh.rounded_rectangle([cx-r*1.18, cy+r*0.35, cx-r*0.6, cy+r*1.7], radius=20*s, fill=255)
        dhh.rounded_rectangle([cx+r*0.6, cy+r*0.35, cx+r*1.18, cy+r*1.7], radius=20*s, fill=255)
        L.alpha_composite(fill_grad(hh, hijab[0], hijab[1]))
        d = ImageDraw.Draw(L)
        d.arc([cx-r*1.18, cy-r*1.3, cx+r*1.18, cy+r*0.9], 180, 360, fill=GOLD_LO, width=max(2,int(4*s)))
    else:
        # topi with gold band
        d.pieslice([cx-r, cy-r, cx+r, cy+r], 180, 360, fill=WHITE)
        d.arc([cx-r*0.96, cy-r*0.80, cx+r*0.96, cy-r*0.10], 200, 340, fill=(206, 210, 226), width=max(2, int(3*s)))  # clean_face: soft cap fold, no gold band
    # eyes, smile
    for sgn in (-1, 1):
        ex = cx + sgn*r*0.38
        d.ellipse([ex-7*s, cy-4*s, ex+7*s, cy+10*s], fill=(60, 44, 36))
    d.arc([cx-18*s, cy+r*0.28, cx+18*s, cy+r*0.60], 20, 160, fill=(120, 80, 55), width=max(2, int(5*s)))
    if daadi:
        dm2 = Image.new('L', (W, H), 0)
        dd = ImageDraw.Draw(dm2)
        dd.pieslice([cx-r*0.78, cy-r*0.05, cx+r*0.78, cy+r*1.05], 20, 160, fill=255)
        beard = fill_grad(dm2, (96, 100, 112), (52, 56, 70))
        L.alpha_composite(beard)
        d.arc([cx-14*s, cy+r*0.34, cx+14*s, cy+r*0.58], 20, 160, fill=(120, 80, 55), width=max(2, int(4*s)))
    # arms by pose
    shL, shR = (cx-88*s, body_top+26*s), (cx+88*s, body_top+26*s)
    aw = 34*s
    if pose == 'wash_face':
        _limb(L, *shL, cx-34*s, cy+r*0.72, aw, kurta_hi, kurta_lo)
        _limb(L, *shR, cx+34*s, cy+r*0.72, aw, kurta_hi, kurta_lo)
        hm2 = Image.new('L', (W, H), 0)
        dh2 = ImageDraw.Draw(hm2)
        dh2.ellipse([cx-52*s, cy+r*0.42, cx-6*s, cy+r*1.02], fill=255)
        dh2.ellipse([cx+6*s, cy+r*0.42, cx+52*s, cy+r*1.02], fill=255)
        L.alpha_composite(fill_grad(hm2, SKIN_HI, SKIN_LO))
        dd2 = ImageDraw.Draw(L)
        dd2.line([(cx-29*s, cy+r*0.72), (cx-8*s, cy+r*0.72)], fill=(170,120,84), width=max(2,int(3*s)))
        dd2.line([(cx+8*s, cy+r*0.72), (cx+29*s, cy+r*0.72)], fill=(170,120,84), width=max(2,int(3*s)))
    elif pose == 'pour_right':
        _limb(L, *shL, cx-70*s, body_top+200*s, aw, kurta_hi, kurta_lo)
        _limb(L, *shR, cx+150*s, body_top+120*s, aw, kurta_hi, kurta_lo)
        hm2 = Image.new('L', (W, H), 0)
        dh2 = ImageDraw.Draw(hm2)
        dh2.ellipse([cx+130*s, body_top+100*s, cx+186*s, body_top+156*s], fill=255)
        L.alpha_composite(fill_grad(hm2, SKIN_HI, SKIN_LO))
    elif pose == 'arm_out':
        _limb(L, *shL, cx-70*s, body_top+200*s, aw, kurta_hi, kurta_lo)
        _limb(L, *shR, cx+215*s, body_top+18*s, aw, kurta_hi, kurta_lo)
        hm2 = Image.new('L', (W, H), 0)
        dh2 = ImageDraw.Draw(hm2)
        dh2.ellipse([cx+195*s, body_top-8*s, cx+251*s, body_top+48*s], fill=255)
        L.alpha_composite(fill_grad(hm2, SKIN_HI, SKIN_LO))
    else:  # stand: arms down
        _limb(L, *shL, cx-105*s, body_top+230*s, aw, kurta_hi, kurta_lo)
        _limb(L, *shR, cx+105*s, body_top+230*s, aw, kurta_hi, kurta_lo)
    return {'head': (cx, cy, r), 'body': (body_top, body_bot)}

def tap(L, x, y, s=1.0):
    d = ImageDraw.Draw(L)
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([x-14*s, y-90*s, x+14*s, y], radius=10*s, fill=255)
    dm.rounded_rectangle([x-14*s, y-90*s, x+70*s, y-62*s], radius=12*s, fill=255)
    L.alpha_composite(fill_grad(m, (200, 208, 228), (120, 130, 160)))
    d.rounded_rectangle([x-8*s, y-112*s, x+8*s, y-88*s], radius=4*s, fill=(170, 178, 204))
    d.rounded_rectangle([x-34*s, y-130*s, x+34*s, y-110*s], radius=10*s, fill=GOLD)
    d.line([(x-26*s, y-126*s), (x+22*s, y-126*s)], fill=(250, 226, 150), width=max(2, int(3*s)))
    return (x+70*s, y-62*s)  # spout tip

def sink(L, cx, y, s=1.0):
    d = ImageDraw.Draw(L)
    # cabinet down to floor
    top = y + 66*s
    cab = Image.new('L', (W, H), 0)
    ImageDraw.Draw(cab).rectangle([cx-170*s, top, cx+170*s, 1470], fill=255)
    L.alpha_composite(fill_grad(cab, (58, 74, 128), (30, 40, 84)))
    d.rectangle([cx-150*s, top+16*s, cx-6*s, 1450], outline=(120, 140, 200), width=3)
    d.rectangle([cx+6*s, top+16*s, cx+150*s, 1450], outline=(120, 140, 200), width=3)
    d.ellipse([cx-24*s, top+26*s, cx-12*s, top+38*s], fill=GOLD)
    d.ellipse([cx+12*s, top+26*s, cx+24*s, top+38*s], fill=GOLD)
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([cx-190*s, y, cx+190*s, y+70*s], radius=30*s, fill=255)
    L.alpha_composite(fill_grad(m, (230, 236, 250), (150, 158, 186)))
    d.line([(cx-170*s, y+6*s), (cx+170*s, y+6*s)], fill=(255, 255, 255, 200), width=3)
    d.ellipse([cx-60*s, y+16*s, cx+60*s, y+48*s], fill=(24, 34, 68))
    d.ellipse([cx-60*s, y+16*s, cx+60*s, y+48*s], outline=(120, 130, 170), width=3)

def water_stream(L, x, y0, y1, w=10):
    d = ImageDraw.Draw(L)
    d.line([(x, y0), (x, y1)], fill=(150, 195, 245), width=int(w))
    d.line([(x-w*0.9, y0), (x-w*0.9, y1)], fill=(110, 160, 220), width=int(w*0.4))

def notes_float(L, cx, cy, col=GOLD):
    d = ImageDraw.Draw(L)
    for dx, dy, s in ((-160, -40, 1.0), (-60, -110, 0.8), (80, -70, 1.1), (170, -130, 0.9)):
        x, y = cx+dx, cy+dy
        d.ellipse([x-12*s, y-9*s, x+12*s, y+9*s], fill=col)
        d.line([(x+11*s, y), (x+11*s, y-52*s)], fill=col, width=max(2, int(5*s)))
        d.arc([x+11*s-28*s, y-66*s, x+11*s+8*s, y-38*s], 270, 60, fill=col, width=max(2, int(5*s)))

def kurta_detail(L, cx, body_top, body_bot, s=1.0):
    d = ImageDraw.Draw(L)
    # collar + buttons
    d.polygon([(cx-26*s, body_top+2), (cx+26*s, body_top+2), (cx, body_top+44*s)], outline=EDGE, width=max(2, int(4*s)))
    for i in range(3):
        by = body_top + (60 + i*46)*s
        d.ellipse([cx-6*s, by-6*s, cx+6*s, by+6*s], fill=GOLD_LO)

def tap_running(L, x, y, s=1.0, stream_to=None):
    spout = tap(L, x, y, s)
    if stream_to:
        water_stream(L, spout[0], spout[1], stream_to, w=max(6, int(9*s)))
    return spout

def drops(L, pts, col=BLUE, s=1.0):
    d = ImageDraw.Draw(L)
    for (x, y, r) in pts:
        d.pieslice([x-r*s, y-r*s, x+r*s, y+r*s], 0, 180, fill=col)
        d.polygon([(x-r*s+2, y), (x+r*s-2, y), (x, y-r*s*1.8)], fill=col)

def big_x(L, cx, cy, r=90, col=RED, w=22):
    d = ImageDraw.Draw(L)
    for sgn in (-1, 1):
        d.line([(cx-r*sgn, cy-r), (cx+r*sgn, cy+r)], fill=col, width=w)
    d.ellipse([cx-r-26, cy-r-26, cx+r+26, cy+r+26], outline=col, width=max(3, w//2))

def arrow_line(L, x0, y0, x1, y1, col, w=12, head=34):
    d = ImageDraw.Draw(L)
    d.line([(x0, y0), (x1, y1)], fill=col, width=w)
    ang = math.atan2(y1-y0, x1-x0)
    for da in (2.6, -2.6):
        d.line([(x1, y1), (x1 - head*math.cos(ang+da), y1 - head*math.sin(ang+da))], fill=col, width=w)


def person_floor(L, cx, s, pose, floor=1470, **kw):
    return person(L, cx, floor - 398*s, s, pose, **kw)

def big_forearm(L, cx=560, top=800, w=210, elbow_dot=False, tip_dot=False):
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([cx-w/2, top, cx+w/2, top+430], radius=88, fill=255)
    dm.rounded_rectangle([cx-w/2+10, top+400, cx+w/2-10, top+520], radius=42, fill=255)
    fl = [88, 104, 108, 92]
    fw = (w-20) / 4
    for i, ln in enumerate(fl):
        x0 = cx - w/2 + 12 + i*fw
        dm.rounded_rectangle([x0, top+500, x0+fw-8, top+500+ln], radius=(fw-8)/2, fill=255)
    L.alpha_composite(fill_grad(m, SKIN_HI, SKIN_LO))
    d = ImageDraw.Draw(L)
    for i in range(1, 4):
        x0 = cx - w/2 + 12 + i*fw - 4
        d.line([(x0, top+508), (x0, top+580)], fill=(170, 120, 84), width=5)
    # nails, wrist crease, edge highlight
    for i in range(4):
        x0 = cx - w/2 + 12 + i*fw
        yt = top + 500 + fl[i]
        d.rounded_rectangle([x0+6, yt-24, x0+fw-14, yt-6], radius=8, fill=(244, 214, 196))
    d.arc([cx-w/2+16, top+404, cx+w/2-16, top+456], 20, 160, fill=(176, 126, 90), width=4)
    d.line([(cx-w/2+16, top+110), (cx-w/2+16, top+380)], fill=(252, 226, 198), width=6)
    d.rounded_rectangle([cx+w/2-18, top+430, cx+w/2+34, top+520], radius=24, fill=SKIN_LO)
    if elbow_dot: d.ellipse([cx-w/2-34, top-18, cx-w/2+22, top+38], fill=GOLD_HI)
    if tip_dot: d.ellipse([cx-19, top+596, cx+19, top+634], fill=GOLD_HI)
    return {'elbow': (cx-w/2-6, top+10), 'wrist': top+430, 'tips': top+600}

# ---- Ref-2 style: mood backgrounds, flat cartoon characters, gold badges ----
MOODS = {
    'night':  ((30, 22, 66, 228), (12, 9, 38, 232), (48, 56, 116, 90)),
    'warn':   ((72, 20, 40, 225), (28, 9, 24, 232), (104, 44, 62, 80)),
    'calm':   ((10, 56, 64, 222), (6, 18, 44, 232), (26, 90, 98, 80)),
    'purple': ((50, 28, 80, 225), (18, 11, 44, 232), (72, 50, 116, 85),
             ),
}

def mood_bg(L, mood, cx=540, cy=980, r1=1150):
    top, bot, ray = MOODS[mood]
    grad = Image.new('RGBA', (1, H))
    for y in range(H):
        t = y / H
        grad.putpixel((0, y), tuple(int(top[i] + (bot[i]-top[i])*t) for i in range(4)))
    grad = grad.resize((W, H))
    L.alpha_composite(grad)
    sunburst(L, cx, cy, 60, r1, col=ray)

def badge(L, n, cx=540, y=300, r=44):
    d = ImageDraw.Draw(L)
    d.ellipse([cx-r, y-r, cx+r, y+r], fill=GOLD_HI, outline=(140, 100, 40), width=3)
    from render import font as _f
    f = _f(46, 'Black')
    bb = d.textbbox((0, 0), str(n), font=f)
    d.text((cx-(bb[2]-bb[0])/2-bb[0], y-(bb[3]-bb[1])/2-bb[1]), str(n), font=f, fill=(30, 26, 50))

SKIN2 = (244, 205, 165)
KURTA_M = (62, 104, 186)
DRESS_W = (236, 158, 166)
HIJAB_W = (222, 128, 138)

def person2(L, cx, floor, s=1.0, variant='mard', pose='stand'):
    """Flat ref-2 style character. floor = feet y. Height ~ 500*s."""
    d = ImageDraw.Draw(L)
    hr = 62*s                      # head radius
    head_cy = floor - 428*s
    body_top = head_cy + hr*0.55
    body_bot = floor - (86*s if variant == 'mard' else 8*s)
    bw = 168*s
    x0, x1 = cx - bw/2, cx + bw/2
    if variant == 'mard':
        # legs
        d.rounded_rectangle([cx-52*s, body_bot-6, cx-8*s, floor], radius=10*s, fill=(36, 40, 66))
        d.rounded_rectangle([cx+8*s, body_bot-6, cx+52*s, floor], radius=10*s, fill=(36, 40, 66))
        body_col = KURTA_M
    else:
        body_col = DRESS_W
    # arms behind body for arm_out
    if pose == 'arm_out':
        ax = x1 - 10*s
        d.rounded_rectangle([ax, body_top+40*s, ax+150*s, body_top+78*s], radius=19*s, fill=body_col)
        d.ellipse([ax+140*s, body_top+36*s, ax+186*s, body_top+82*s], fill=SKIN2)
    # body (flared for dress)
    if variant == 'mard':
        d.rounded_rectangle([x0, body_top, x1, body_bot+30*s], radius=34*s, fill=body_col)
        d.line([(cx, body_top+22*s), (cx, body_bot+8*s)], fill=(40, 70, 132), width=int(5*s))
    else:
        d.polygon([(cx-bw/2, body_bot), (cx-bw*0.34, body_top), (cx+bw*0.34, body_top), (cx+bw/2, body_bot)], fill=body_col)
        d.ellipse([cx-bw/2, body_bot-24*s, cx+bw/2, body_bot+8*s], fill=body_col)
    if pose != 'arm_out':
        d.rounded_rectangle([x0-16*s, body_top+34*s, x0+18*s, body_top+150*s], radius=16*s, fill=body_col)
        d.rounded_rectangle([x1-18*s, body_top+34*s, x1+16*s, body_top+150*s], radius=16*s, fill=body_col)
    # head
    if variant == 'mard':
        d.ellipse([cx-hr, head_cy-hr, cx+hr, head_cy+hr], fill=SKIN2)
        d.pieslice([cx-hr, head_cy-hr, cx+hr, head_cy+hr], 185, 355, fill=(44, 34, 30)); d.rectangle([cx-hr*0.8, head_cy-hr*0.1, cx+hr*0.8, head_cy+hr*0.2], fill=SKIN2)
    else:
        hr2 = hr*1.22
        d.ellipse([cx-hr2, head_cy-hr2, cx+hr2, head_cy+hr2], fill=HIJAB_W)
        d.rounded_rectangle([cx-hr2, head_cy, cx+hr2, head_cy+hr2*1.25], radius=20*s, fill=HIJAB_W)
        d.ellipse([cx-hr*0.82, head_cy-hr*0.82, cx+hr*0.82, head_cy+hr*0.82], fill=SKIN2)
    # face: 2 dot eyes + smile
    ey = head_cy + 8*s
    d.ellipse([cx-24*s-6*s, ey-8*s, cx-24*s+6*s, ey+8*s], fill=(40, 32, 30))
    d.ellipse([cx+24*s-6*s, ey-8*s, cx+24*s+6*s, ey+8*s], fill=(40, 32, 30))
    d.arc([cx-20*s, head_cy+20*s, cx+20*s, head_cy+44*s], 15, 165, fill=(150, 90, 70), width=int(5*s))

STONE_HI, STONE_LO = (156, 164, 186), (88, 94, 116)
WOOD_HI, WOOD_LO = (196, 138, 84), (128, 82, 46)

def _cyl(L, cx, ty, rx, rh, hi, lo, rim=None):
    """Cylinder with top face ellipse centered (cx,ty), body height rh."""
    d = ImageDraw.Draw(L)
    from vid10s2 import mask_el
    # body
    bd = Image.new('L', (W, H), 0); db = ImageDraw.Draw(bd)
    db.rectangle([cx-rx, ty, cx+rx, ty+rh], fill=255)
    db.pieslice([cx-rx, ty+rh-rx*0.35, cx+rx, ty+rh+rx*0.35], 0, 180, fill=255)
    L.alpha_composite(fill_grad(bd, lo, tuple(int(c*0.72) for c in lo)))
    # top face
    L.alpha_composite(fill_grad(mask_el([cx-rx, ty-rx*0.35, cx+rx, ty+rx*0.35]), hi, lo))
    d = ImageDraw.Draw(L)
    d.ellipse([cx-rx, ty-rx*0.35, cx+rx, ty+rx*0.35], outline=rim or GOLD_LO, width=max(2, int(rx*0.03)))
    d.arc([cx-rx, ty+rh-rx*0.35, cx+rx, ty+rh+rx*0.35], 0, 180, fill=rim or GOLD_LO, width=max(2, int(rx*0.03)))

def chakki(L, cx, cy, s=1.0, handle_deg=-30, motion=False):
    """Hand mill (chakki): two stone discs, wooden handle, flour dust. cy = base center."""
    d = ImageDraw.Draw(L)
    floor_shadow(L, cx, cy + 64*s, 200*s, 24*s, 100)
    # bottom stone
    _cyl(L, cx, cy - 10*s, 175*s, 52*s, STONE_HI, STONE_LO)
    # top stone (slightly smaller, sitting on top)
    _cyl(L, cx, cy - 78*s, 132*s, 46*s, tuple(min(255, c+12) for c in STONE_HI), STONE_LO)
    # center hole
    d.ellipse([cx-16*s, cy-78*s-10*s, cx+16*s, cy-78*s+10*s], fill=(40, 44, 62))
    # handle peg
    a = math.radians(handle_deg)
    hx0, hy0 = cx + 6*s, cy - 92*s
    hx1, hy1 = hx0 + 95*s*math.cos(a), hy0 + 95*s*math.sin(a)
    d.line([hx0, hy0, hx1, hy1], fill=WOOD_LO, width=int(17*s))
    d.line([hx0, hy0-3*s, hx1, hy1-3*s], fill=WOOD_HI, width=int(8*s))
    d.ellipse([hx1-14*s, hy1-14*s, hx1+14*s, hy1+14*s], fill=WOOD_HI, outline=WOOD_LO, width=max(2, int(3*s)))
    # ground flour mound at base
    d.ellipse([cx+66*s, cy+34*s, cx+196*s, cy+72*s], fill=(238, 226, 196))
    d.ellipse([cx+96*s, cy+22*s, cx+166*s, cy+50*s], fill=(238, 226, 196))
    for dx, dy, r in ((205, 62, 6), (222, 70, 4), (56, 66, 5), (180, 78, 4)):
        d.ellipse([cx+dx*s-r*s, cy+dy*s-r*s, cx+dx*s+r*s, cy+dy*s+r*s], fill=(238, 226, 196))
    if motion:
        for r0, a0 in ((150, 205), (175, 335)):
            d.arc([cx-r0*s, cy-100*s-r0*s*0.5, cx+r0*s, cy-100*s+r0*s*0.5],
                  a0, a0+70, fill=(250, 214, 124), width=max(2, int(5*s)))

# ---- small scene icons for videos 03/05B/06C ----
def heart_pts(cx, cy, s):
    pts = []
    for i in range(121):
        t = 2 * math.pi * i / 120
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
        pts.append((cx + x * s, cy - y * s + s))
    return pts

def ic_heart_sm(L, x, y, s=3.2, c1=(250, 214, 124), c2=(212, 160, 60)):
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).polygon(heart_pts(x, y, s), fill=255)
    L.alpha_composite(fill_grad(m, c1, c2))

def ic_glass(L, x, y, ripple=True):
    d = ImageDraw.Draw(L)
    d.polygon([(x-42, y-52), (x+42, y-52), (x+32, y+52), (x-32, y+52)], outline=(210, 220, 240), width=5)
    d.polygon([(x-37, y-20), (x+37, y-20), (x+31, y+48), (x-31, y+48)], fill=(120, 170, 230))
    d.polygon([(x-37, y-20), (x+6, y-20), (x+2, y+48), (x-31, y+48)], fill=(150, 196, 244))
    d.line([x-37, y-20, x+37, y-20], fill=(210, 230, 250), width=3)
    if ripple:
        d.arc([x-30, y-34, x+30, y-14], 180, 360, fill=(210, 230, 250), width=3)

def ic_tongue_cross(L, x, y, s=1.0):
    d = ImageDraw.Draw(L)
    d.arc([x-46*s, y-40*s, x+46*s, y+40*s], 0, 180, fill=(190, 90, 90), width=int(9*s))
    d.pieslice([x-24*s, y-6*s, x+24*s, y+56*s], 0, 180, fill=(226, 120, 120))
    d.line([x, y+8*s, x, y+44*s], fill=(190, 80, 80), width=max(2, int(4*s)))
    mark = int(22*s)
    cxx, cyy = x+int(38*s), y-int(16*s)
    d.line([cxx-mark, cyy-mark, cxx+mark, cyy+mark], fill=(228, 84, 84), width=int(10*s))
    d.line([cxx-mark, cyy+mark, cxx+mark, cyy-mark], fill=(228, 84, 84), width=int(10*s))

def ic_clock(L, x, y, r=44, hh=10, mm=10):
    d = ImageDraw.Draw(L)
    d.ellipse([x-r, y-r, x+r, y+r], fill=(20, 32, 74), outline=GOLD_LO, width=5)
    for a in range(0, 360, 30):
        ax, ay = x + (r-8)*math.cos(math.radians(a)), y + (r-8)*math.sin(math.radians(a))
        d.ellipse([ax-3, ay-3, ax+3, ay+3], fill=(190, 196, 216))
    ha = math.radians(hh*30 - 90); ma = math.radians(mm*6 - 90)
    d.line([x, y, x + r*0.5*math.cos(ha), y + r*0.5*math.sin(ha)], fill=WHITE, width=6)
    d.line([x, y, x + r*0.75*math.cos(ma), y + r*0.75*math.sin(ma)], fill=(250, 214, 124), width=4)
    d.ellipse([x-6, y-6, x+6, y+6], fill=(250, 214, 124))

def ic_sunrise(L, x, y, r=42):
    d = ImageDraw.Draw(L)
    d.pieslice([x-r, y-r, x+r, y+r], 180, 360, fill=(250, 200, 90))
    for a in range(200, 341, 28):
        ar = math.radians(a)
        d.line([x + (r+8)*math.cos(ar), y + (r+8)*math.sin(ar), x + (r+24)*math.cos(ar), y + (r+24)*math.sin(ar)], fill=(250, 214, 124), width=5)
    d.line([x-r-30, y, x+r+30, y], fill=(120, 170, 230), width=6)

def ic_calendar(L, x, y):
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([x-46, y-38, x+46, y+48], radius=10, fill=(24, 40, 92), outline=GOLD_LO, width=4)
    d.rectangle([x-46, y-38, x+46, y-14], fill=(196, 60, 60))
    for rx in (-24, 24):
        d.rounded_rectangle([x+rx-5, y-52, x+rx+5, y-28], radius=5, fill=(220, 224, 240))
    for r_ in range(2):
        for c_ in range(3):
            d.ellipse([x-30+c_*26-5, y+2+r_*22-5, x-30+c_*26+5, y+2+r_*22+5], fill=(190, 196, 216))

def ic_moon_sm(L, x, y, r=44):
    d = ImageDraw.Draw(L)
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).ellipse([x-r, y-r, x+r, y+r], fill=255)
    ImageDraw.Draw(m).ellipse([x-r+int(r*0.62), y-r-int(r*0.2), x+r+int(r*0.62), y+r-int(r*0.2)], fill=0)
    L.alpha_composite(fill_grad(m, (250, 224, 140), (214, 170, 70)))
    d = ImageDraw.Draw(L)
    d.ellipse([x+int(r*0.55)-7, y-int(r*0.5)-7, x+int(r*0.55)+7, y-int(r*0.5)+7], fill=(255, 238, 180))

def ic_kaaba(L, x, y, s=1.0):
    d = ImageDraw.Draw(L)
    w, h = int(84*s), int(76*s)
    d.polygon([(x-w//2, y-h//2+10), (x, y-h//2-8), (x+w//2, y-h//2+10), (x+w//2, y+h//2), (x, y+h//2+18), (x-w//2, y+h//2)], fill=(28, 28, 34))
    d.polygon([(x-w//2, y-h//2+10), (x, y-h//2-8), (x, y+h//2+18), (x-w//2, y+h//2)], fill=(44, 44, 52))
    d.polygon([(x-w//2, y-h//2+22), (x, y-h//2+4), (x+w//2, y-h//2+22), (x+w//2, y-h//2+34), (x, y-h//2+16), (x-w//2, y-h//2+34)], fill=(230, 184, 84))

def ic_hands(L, x, y, s=1.0):
    d = ImageDraw.Draw(L)
    for sgn in (-1, 1):
        px = x + sgn*int(40*s)
        d.polygon([(px-int(20*s), y+int(46*s)), (px-int(26*s), y-int(6*s)), (px-int(6*s), y-int(26*s)),
                   (px+int(14*s), y-int(6*s)), (px+int(20*s), y+int(46*s))], fill=(240, 200, 158), outline=(200, 156, 112))
        for f_ in range(3):
            d.line([px-int(14*s)+f_*int(10*s), y-int(2*s), px-int(14*s)+f_*int(10*s), y-int(20*s)], fill=(200, 156, 112), width=max(2, int(3*s)))

def ic_musalla(L, x, y, s=1.0):
    d = ImageDraw.Draw(L)
    w, h = int(100*s), int(64*s)
    d.rounded_rectangle([x-w//2, y-h//2, x+w//2, y+h//2], radius=int(8*s), fill=(120, 44, 52), outline=GOLD_LO, width=3)
    d.rounded_rectangle([x-w//2+int(10*s), y-h//2+int(10*s), x+w//2-int(10*s), y+h//2-int(10*s)], radius=int(6*s), outline=(230, 184, 84), width=2)
    d.pieslice([x-int(20*s), y-int(16*s), x+int(20*s), y+int(24*s)], 180, 360, outline=(230, 184, 84), width=3)
    for fx in range(-w//2+6, w//2-2, 12):
        d.line([x+fx, y+h//2, x+fx, y+h//2+int(8*s)], fill=GOLD_LO, width=2)

def ic_lota(L, x, y, s=1.0):
    d = ImageDraw.Draw(L)
    d.ellipse([x-int(40*s), y-int(20*s), x+int(40*s), y+int(48*s)], fill=(170, 120, 70), outline=(110, 68, 42), width=3)
    d.polygon([(x+int(4*s), y-int(20*s)), (x+int(44*s), y-int(44*s)), (x+int(54*s), y-int(34*s)), (x+int(20*s), y-int(10*s))], fill=(190, 138, 84), outline=(110, 68, 42))
    d.ellipse([x-int(16*s), y-int(32*s), x+int(16*s), y-int(12*s)], fill=(140, 92, 56), outline=(110, 68, 42), width=3)
    d.line([x-int(20*s), y+int(4*s), x+int(20*s), y+int(4*s)], fill=(120, 170, 230), width=max(2, int(5*s)))
    d.ellipse([x+int(40*s), y-int(24*s), x+int(52*s), y-int(12*s)], fill=(120, 170, 230))
