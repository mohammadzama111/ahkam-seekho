# Detailed/realistic Style 1 icons (standing rule: no flat blobs)
import math, sys
sys.path.insert(0, '/tmp/ahkam02')
from render import *
from PIL import Image, ImageDraw, ImageFilter

BLUE = (120, 170, 230)
RED = (214, 90, 80)
GOLD_HI = (248, 214, 130)
GOLD_LO = (178, 132, 52)
SKIN_HI = (246, 208, 170)
SKIN_LO = (202, 152, 110)
CX, CY = W // 2, 700

def vgrad(w, h, c1, c2):
    img = Image.new('RGB', (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        img.putpixel((0, y), tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return img.resize((w, h))

def fill_grad(mask, c1, c2):
    bbox = mask.getbbox() or (0, 0, 1, 1)
    g = vgrad(bbox[2]-bbox[0], bbox[3]-bbox[1], c1, c2)
    out = Image.new('RGBA', mask.size, (0, 0, 0, 0))
    layer_img = Image.new('RGBA', mask.size, (0, 0, 0, 0))
    layer_img.paste(g.convert('RGBA'), bbox[:2])
    out.paste(layer_img, (0, 0), mask)
    return out

def soft_glow(size, color, alpha=90):
    g = Image.new('RGBA', size, (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    w, h = size
    d.ellipse([w*0.12, h*0.12, w*0.88, h*0.88], fill=(*color, alpha))
    return g.filter(ImageFilter.GaussianBlur(min(w, h) // 7))

def d_crescent():
    L = layer(); add_circle(L)
    box = (CX-150, CY-150, CX+150, CY+150)
    glow = soft_glow((400, 400), GOLD, 70)
    L.alpha_composite(glow, (CX-200, CY-200))
    m = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(m)
    d.ellipse(box, fill=255)
    d.ellipse([box[0]+95, box[1]-32, box[2]+95, box[3]-32], fill=0)
    body = fill_grad(m, GOLD_HI, GOLD_LO)
    L.alpha_composite(body)
    d = ImageDraw.Draw(L)
    # craters
    for cx_, cy_, r in [(CX-60, CY-70, 14), (CX-95, CY+5, 10), (CX-45, CY+55, 12), (CX-15, CY-15, 8)]:
        d.ellipse([cx_-r, cy_-r, cx_+r, cy_+r], fill=(198, 152, 66))
        d.ellipse([cx_-r+3, cy_-r+3, cx_+r-3, cy_+r-4], fill=(188, 142, 60))
    # inner concave shadow
    d.arc([box[0]+95, box[1]-32, box[2]+95, box[3]-32], 300, 240, fill=(150, 110, 44), width=9)
    # sparkle star
    sx, sy = CX+108, CY-138
    d.polygon([(sx, sy-22), (sx+6, sy-6), (sx+22, sy), (sx+6, sy+6), (sx, sy+22), (sx-6, sy+6), (sx-22, sy), (sx-6, sy-6)], fill=GOLD_HI)
    return L

def foot_side(d, x, y, s=1.0, angle=0, flip=False):
    # side-profile foot with sandal, heel at left, toes at right
    w, h = int(270*s), int(190*s)
    f = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    df = ImageDraw.Draw(f)
    # leg stub
    df.rounded_rectangle([70*s, 4*s, 122*s, 96*s], radius=int(18*s), fill=SKIN)
    # foot body: heel -> sole -> toes -> instep
    df.polygon([(58*s, 70*s), (52*s, 118*s), (60*s, 128*s), (218*s, 128*s),
                (238*s, 118*s), (242*s, 104*s), (226*s, 96*s), (150*s, 82*s),
                (122*s, 84*s), (110*s, 70*s)], fill=SKIN)
    df.ellipse([44*s, 78*s, 84*s, 130*s], fill=SKIN)  # heel round
    # toes bumps
    for i in range(3):
        tr = (11 - i*2) * s
        tx = (216 + i*12) * s
        ty = (104 + i*7) * s
        df.ellipse([tx, ty-tr, tx+2*tr, ty+tr], fill=SKIN)
    # shading under
    sh = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon([(52*s,110*s),(240*s,110*s),(240*s,128*s),(58*s,128*s)], fill=(150,100,60,70))
    f = Image.alpha_composite(f, sh)
    df = ImageDraw.Draw(f)
    # sandal sole
    df.rounded_rectangle([40*s, 126*s, 258*s, 148*s], radius=int(11*s), fill=(120, 84, 40))
    df.rounded_rectangle([40*s, 126*s, 258*s, 134*s], radius=int(7*s), fill=(146, 104, 52))
    # sandal straps: instep + ankle
    df.line([(150*s, 84*s), (168*s, 128*s)], fill=(120, 84, 40), width=int(12*s))
    df.line([(186*s, 92*s), (200*s, 128*s)], fill=(120, 84, 40), width=int(10*s))
    df.line([(74*s, 78*s), (120*s, 82*s)], fill=(120, 84, 40), width=int(9*s))
    # toenail
    df.ellipse([228*s, 100*s, 240*s, 110*s], fill=(238, 204, 170))
    if angle: f = f.rotate(angle, expand=True, resample=Image.BICUBIC)
    if flip: f = f.transpose(Image.FLIP_LEFT_RIGHT)
    d._image.alpha_composite(f, (int(x), int(y)))

def d_palm():
    L = layer(); add_circle(L)
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([CX-105, CY-30, CX+105, CY+170], radius=60, fill=255)
    fl = [86, 108, 116, 98]
    for i, ln in enumerate(fl):
        x0 = CX - 96 + i * 54
        dm.rounded_rectangle([x0, CY - 30 - ln, x0 + 46, CY + 10], radius=23, fill=255)
    dm.rounded_rectangle([CX-165, CY+10, CX-80, CY+95], radius=35, fill=255)  # thumb
    L.alpha_composite(fill_grad(m, SKIN_HI, SKIN_LO))
    d = ImageDraw.Draw(L)
    # finger separations + nails + palm lines
    for i in range(1, 4):
        x0 = CX - 96 + i * 54 - 4
        d.line([(x0, CY-28-fl[i]+30), (x0, CY-15)], fill=(170, 120, 84), width=5)
    for i, ln in enumerate(fl):
        x0 = CX - 96 + i * 54
        d.arc([x0+9, CY-30-ln+8, x0+37, CY-30-ln+34], 180, 360, fill=(222, 178, 140), width=4)
    d.arc([CX-70, CY+50, CX+50, CY+130], 20, 160, fill=(170, 120, 84), width=5)
    d.arc([CX-45, CY+30, CX+80, CY+110], 20, 150, fill=(170, 120, 84), width=4)
    return L

def d_heart():
    L = layer(); add_circle(L)
    glow = soft_glow((420, 420), GOLD, 80)
    L.alpha_composite(glow, (CX-210, CY-210))
    pts = []
    for i in range(121):
        t = 2 * math.pi * i / 120
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
        pts.append((CX + x * 10.5, CY - y * 10.5 + 10))
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    L.alpha_composite(fill_grad(m, GOLD_HI, GOLD_LO))
    d = ImageDraw.Draw(L)
    d.ellipse([CX-95, CY-105, CX-15, CY-45], fill=(255, 232, 160, 110))
    return L

def d_mosque():
    L = layer(); add_circle(L)
    d = ImageDraw.Draw(L)
    # base building with gradient
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.rectangle([CX-170, CY-40, CX+170, CY+200], fill=255)
    L.alpha_composite(fill_grad(m, GOLD_HI, GOLD_LO))
    # dome (onion)
    m2 = Image.new('L', (W, H), 0)
    dm2 = ImageDraw.Draw(m2)
    dm2.pieslice([CX-120, CY-210, CX+120, CY+30], 180, 360, fill=255)
    dm2.polygon([(CX-122, CY-78), (CX+122, CY-78), (CX+100, CY-40), (CX-100, CY-40)], fill=255)
    dm2.polygon([(CX-60, CY-200), (CX+60, CY-200), (CX, CY-268)], fill=255)
    L.alpha_composite(fill_grad(m2, GOLD_HI, GOLD_LO))
    # finial + mini crescent
    d.line([(CX, CY-268), (CX, CY-300)], fill=GOLD_HI, width=8)
    d.ellipse([CX-16, CY-330, CX+16, CY-298], fill=GOLD_HI)
    d.ellipse([CX-8, CY-334, CX+18, CY-306], fill=(12, 19, 50))
    # dome ribs
    for rx in (-70, -35, 0, 35, 70):
        d.arc([CX-120+rx//3, CY-210, CX+120-rx//3, CY+30], 200, 340, fill=(190, 145, 62), width=4)
    # door with glow
    d.pieslice([CX-52, CY+60, CX+52, CY+170], 180, 360, fill=(20, 28, 60))
    d.rectangle([CX-52, CY+115, CX+52, CY+200], fill=(20, 28, 60))
    d.pieslice([CX-34, CY+84, CX+34, CY+150], 180, 360, fill=(255, 214, 130))
    d.rectangle([CX-34, CY+116, CX+34, CY+200], fill=(255, 214, 130))
    # windows
    for sgn in (-1, 1):
        wx = CX + sgn*105
        d.pieslice([wx-24, CY+40, wx+24, CY+90], 180, 360, fill=(20, 28, 60))
        d.rectangle([wx-24, CY+65, wx+24, CY+110], fill=(20, 28, 60))
        d.pieslice([wx-14, CY+56, wx+14, CY+86], 180, 360, fill=(255, 214, 130, 200))
        d.rectangle([wx-14, CY+71, wx+14, CY+110], fill=(255, 214, 130, 200))
    # minarets with balconies
    for sgn in (-1, 1):
        mx = CX + sgn*225
        mm = Image.new('L', (W, H), 0)
        dmm = ImageDraw.Draw(mm)
        dmm.polygon([(mx-30, CY+200), (mx+30, CY+200), (mx+18, CY-190), (mx-18, CY-190)], fill=255)
        L.alpha_composite(fill_grad(mm, GOLD_HI, GOLD_LO))
        for by in (CY-60, CY-140):
            d.rounded_rectangle([mx-40, by, mx+40, by+22], radius=10, fill=GOLD_LO)
            d.rounded_rectangle([mx-40, by, mx+40, by+8], radius=6, fill=GOLD_HI)
        d.pieslice([mx-26, CY-240, mx+26, CY-188], 180, 360, fill=GOLD_HI)
        d.line([(mx, CY-238), (mx, CY-262)], fill=GOLD_HI, width=6)
        d.ellipse([mx-7, CY-276, mx+7, CY-262], fill=GOLD_HI)
    # steps
    d.rectangle([CX-190, CY+200, CX+190, CY+216], fill=GOLD_LO)
    d.rectangle([CX-210, CY+216, CX+210, CY+230], fill=(150, 110, 44))
    return L

def d_sandal():
    L = layer(); add_circle(L)
    d = ImageDraw.Draw(L)
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([CX-75, CY-190, CX+75, CY+170], radius=70, fill=255)
    L.alpha_composite(fill_grad(m, (196, 150, 84), (130, 92, 44)))
    # sole edge + straps + texture
    d.rounded_rectangle([CX-75, CY+120, CX+75, CY+170], radius=45, fill=(102, 70, 34))
    d.arc([CX-85, CY-100, CX+85, CY+60], 180, 360, fill=(96, 66, 30), width=22)
    d.arc([CX-85, CY-96, CX+85, CY+64], 180, 360, fill=(160, 116, 60), width=8)
    d.arc([CX-85, CY-30, CX+85, CY+110], 180, 360, fill=(96, 66, 30), width=18)
    for yy in range(CY-150, CY+100, 26):
        d.line([(CX-60, yy), (CX+60, yy+8)], fill=(146, 108, 56, 90), width=4)
    d.ellipse([CX-18, CY-196, CX+18, CY-160], fill=GOLD_HI)
    return L

def anim_feet2(K=10):
    fr = []
    for k in range(K):
        im = Image.new('RGBA', (560, 560), (0, 0, 0, 0))
        dd = ImageDraw.Draw(im)
        class W: pass
        w = W(); w._image = im
        ph = k % 4
        if ph < 2:
            foot_side(dd, 90, 220, 1.05, angle=0)
            foot_side(dd, 300, 260, 1.05, angle=-22)
        else:
            foot_side(dd, 90, 260, 1.05, angle=-22)
            foot_side(dd, 300, 220, 1.05, angle=0)
        for i in range(3):
            dd.line([(110+i*60, 480), (140+i*60, 480)], fill=GOLD, width=8)
        fr.append(im)
    return fr

def d_waterdrop():
    L = layer(); add_circle(L)
    glow = soft_glow((380, 380), BLUE, 60)
    L.alpha_composite(glow, (CX-190, CY-190))
    # outer gold drop
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.pieslice([CX-120, CY-80, CX+120, CY+160], 0, 180, fill=255)
    dm.polygon([(CX-118, CY+38), (CX+118, CY+38), (CX, CY-170)], fill=255)
    L.alpha_composite(fill_grad(m, GOLD_HI, GOLD_LO))
    # inner water drop
    m2 = Image.new('L', (W, H), 0)
    dm2 = ImageDraw.Draw(m2)
    dm2.pieslice([CX-92, CY-52, CX+92, CY+132], 0, 180, fill=255)
    dm2.polygon([(CX-90, CY+38), (CX+90, CY+38), (CX, CY-130)], fill=255)
    L.alpha_composite(fill_grad(m2, (150, 195, 245), (70, 110, 180)))
    d = ImageDraw.Draw(L)
    # highlight + surface line + ripple
    d.arc([CX-70, CY-40, CX+10, CY+60], 110, 200, fill=(235, 246, 255), width=10)
    return L

def d_face():
    L = layer(); add_circle(L)
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.ellipse([CX-125, CY-125, CX+125, CY+125], fill=255)
    dm.ellipse([CX-155, CY-30, CX-115, CY+40], fill=255)
    dm.ellipse([CX+115, CY-30, CX+155, CY+40], fill=255)
    L.alpha_composite(fill_grad(m, SKIN_HI, SKIN_LO))
    d = ImageDraw.Draw(L)
    # cap with gold band
    d.pieslice([CX-125, CY-128, CX+125, CY+122], 180, 360, fill=WHITE)
    d.rectangle([CX-125, CY-78, CX+125, CY-52], fill=GOLD)
    d.line([(CX-125, CY-52), (CX+125, CY-52)], fill=GOLD_LO, width=4)
    # closed eyes (lashes), thin raised brows, nose, smile - no blush (read as extra eyes)
    for sgn in (-1, 1):
        ex = CX + sgn*52
        d.arc([ex-24, CY-16, ex+24, CY+16], 200, 340, fill=(90, 60, 40), width=8)
        for lx in (-14, 0, 14):
            d.line([(ex+lx, CY+2), (ex+lx+6, CY+10)], fill=(90, 60, 40), width=3)
        d.arc([ex-26, CY-56, ex+26, CY-34], 190, 350, fill=(150, 104, 70), width=4)
    d.arc([CX-12, CY+8, CX+12, CY+42], 300, 60, fill=(150, 104, 70), width=5)
    d.arc([CX-40, CY+40, CX+40, CY+86], 20, 160, fill=(120, 80, 55), width=8)
    return L

def d_forearm():
    L = layer(); add_circle(L)
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([CX-72, CY-200, CX+72, CY+60], radius=58, fill=255)
    dm.rounded_rectangle([CX-66, CY+20, CX+66, CY+120], radius=30, fill=255)
    fl = [64, 76, 80, 68]
    for i, ln in enumerate(fl):
        x0 = CX - 62 + i * 34
        dm.rounded_rectangle([x0, CY+96, x0+30, CY+96+ln], radius=15, fill=255)
    L.alpha_composite(fill_grad(m, SKIN_HI, SKIN_LO))
    d = ImageDraw.Draw(L)
    for i in range(1, 4):
        x0 = CX - 62 + i*34 - 2
        d.line([(x0, CY+100), (x0, CY+150)], fill=(170, 120, 84), width=4)
    d.arc([CX-72, CY-40, CX+72, CY+60], 20, 160, fill=(170, 120, 84, 120), width=4)
    d.ellipse([CX-92, CY-216, CX-56, CY-180], fill=GOLD_HI)  # elbow marker dot
    return L

def d_polish():
    L = layer(); add_circle(L)
    # fingers with glossy nails
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    fl = [120, 150, 158, 134]
    for i, ln in enumerate(fl):
        x0 = CX - 190 + i*72
        dm.rounded_rectangle([x0, CY+40-ln, x0+56, CY+120], radius=26, fill=255)
    L.alpha_composite(fill_grad(m, SKIN_HI, SKIN_LO))
    d = ImageDraw.Draw(L)
    for i, ln in enumerate(fl):
        x0 = CX - 190 + i*72
        d.ellipse([x0+6, CY+40-ln+4, x0+50, CY+40-ln+44], fill=(232, 120, 140))
        d.ellipse([x0+14, CY+40-ln+10, x0+28, CY+40-ln+24], fill=(248, 180, 195))
    # bottle with cap and brush
    bm = Image.new('L', (W, H), 0)
    db = ImageDraw.Draw(bm)
    db.rounded_rectangle([CX+120, CY+10, CX+195, CY+150], radius=18, fill=255)
    L.alpha_composite(fill_grad(bm, (240, 140, 160), (190, 80, 105)))
    d.rectangle([CX+136, CY-52, CX+179, CY+14], fill=GOLD)
    d.rectangle([CX+136, CY-52, CX+179, CY-38], fill=GOLD_HI)
    d.line([(CX+150, CY+30), (CX+150, CY+130)], fill=(248, 190, 205), width=8)
    return L

WHITE_HI = (255, 255, 255)
WHITE_LO = (210, 216, 232)
EDGE = (148, 158, 190)

def _wg(m):
    return fill_grad(m, WHITE_HI, WHITE_LO)

def _head2(L, cx, cy, r):
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.ellipse([cx-r, cy-r, cx+r, cy+r], fill=255)
    L.alpha_composite(fill_grad(m, SKIN_HI, SKIN_LO))
    d = ImageDraw.Draw(L)
    d.pieslice([cx-r, cy-r, cx+r, cy+r], 180, 360, fill=WHITE)
    d.rectangle([cx-r, cy-int(r*0.55), cx+r, cy-int(r*0.28)], fill=GOLD)
    for sgn in (-1, 1):
        ex = cx + sgn*int(r*0.4)
        d.arc([ex-12, cy-4, ex+12, cy+10], 200, 340, fill=(120, 80, 55), width=4)
    d.arc([cx-16, cy+int(r*0.3), cx+16, cy+int(r*0.62)], 20, 160, fill=(120, 80, 55), width=4)

def d_qiyam():
    L = layer(); add_circle(L)
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.polygon([(CX-95, 655), (CX+95, 655), (CX+120, 905), (CX-120, 905)], fill=255)
    dm.rounded_rectangle([CX-122, 885, CX+122, 925], radius=20, fill=255)
    L.alpha_composite(_wg(m))
    d = ImageDraw.Draw(L)
    d.line([(CX, 690), (CX, 895)], fill=EDGE, width=5)
    for x in (CX-40, CX+40):
        d.line([(x, 720), (x, 885)], fill=(EDGE[0],EDGE[1],EDGE[2],140), width=3)
    d.rounded_rectangle([CX-80, 690, CX+80, 748], radius=24, outline=EDGE, width=5)  # folded arms
    d.ellipse([CX-92, 706, CX-56, 744], fill=SKIN)
    d.ellipse([CX+56, 706, CX+92, 744], fill=SKIN)
    _head2(L, CX, 558, 58)
    return L

def d_takbir():
    L = layer(); add_circle(L)
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([CX-95, 725, CX+95, 915], radius=30, fill=255)
    L.alpha_composite(_wg(m))
    d = ImageDraw.Draw(L)
    for sgn in (-1, 1):
        hx = CX + sgn*150
        d.rounded_rectangle([hx-56, 725, hx+56, 805], radius=22, fill=(232, 236, 246), outline=EDGE, width=4)
        pm = Image.new('L', (W, H), 0)
        dp = ImageDraw.Draw(pm)
        dp.rounded_rectangle([hx-48, 545, hx+48, 735], radius=44, fill=255)
        for i in range(4):
            fx = hx - 38 + i*26
            dp.rounded_rectangle([fx, 470, fx+22, 565], radius=11, fill=255)
        L.alpha_composite(fill_grad(pm, SKIN_HI, SKIN_LO))
        for i in range(1, 4):
            fx = hx - 38 + i*26 - 2
            d.line([(fx, 480), (fx, 555)], fill=(170, 120, 84), width=3)
    _head2(L, CX, 640, 60)
    return L

def d_ruku():
    L = layer(); add_circle(L)
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([CX-190, 655, CX+60, 740], radius=38, fill=255)
    dm.rounded_rectangle([CX+20, 700, CX+110, 905], radius=30, fill=255)
    dm.rounded_rectangle([CX-40, 885, CX+130, 925], radius=18, fill=255)
    dm.rounded_rectangle([CX-190, 725, CX-40, 790], radius=28, fill=255)
    L.alpha_composite(_wg(m))
    d = ImageDraw.Draw(L)
    d.line([(CX-150, 700), (CX+20, 700)], fill=EDGE, width=4)
    for y in (760, 800, 840):
        d.line([(CX+40, y), (CX+95, y)], fill=(EDGE[0],EDGE[1],EDGE[2],140), width=3)
    _head2(L, CX-232, 697, 54)
    return L

def d_sajda():
    L = layer(); add_circle(L)
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([CX-60, 752, CX+170, 845], radius=40, fill=255)
    dm.rounded_rectangle([CX+90, 695, CX+185, 795], radius=35, fill=255)
    dm.rounded_rectangle([CX-130, 815, CX+160, 867], radius=24, fill=255)
    L.alpha_composite(_wg(m))
    d = ImageDraw.Draw(L)
    d.arc([CX-60, 730, CX+80, 850], 270, 90, fill=EDGE, width=4)
    d.line([(CX+100, 735), (CX+175, 735)], fill=EDGE, width=4)
    _head2(L, CX-145, 800, 52)
    # turbah stone under forehead
    d.rounded_rectangle([CX-170, 850, CX-120, 868], radius=8, fill=(160, 120, 84))
    return L

def d_musalla():
    L = layer(); add_circle(L)
    mw, mh = 300, 380
    x0, y0 = CX-mw//2, CY-mh//2
    m = Image.new('L', (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([x0, y0, x0+mw, y0+mh], radius=28, fill=255)
    L.alpha_composite(fill_grad(m, GOLD_HI, GOLD_LO))
    d = ImageDraw.Draw(L)
    # fringe tassels
    for i in range(7):
        fx = x0 + 14 + i*(mw-28)/6
        ln = 30 if i % 2 else 38
        d.line([(fx, y0+mh+4), (fx, y0+mh+ln)], fill=GOLD_LO, width=7)
        d.ellipse([fx-5, y0+mh+ln-4, fx+5, y0+mh+ln+6], fill=GOLD_LO)
    # inner panel with mihrab arch
    aw = 170
    d.rounded_rectangle([CX-aw//2, y0+70, CX+aw//2, y0+mh-40], radius=20, fill=NAVY_DEEP)
    d.pieslice([CX-aw//2, y0+10, CX+aw//2, y0+10+aw], 180, 360, fill=NAVY_DEEP)
    d.arc([CX-aw//2, y0+10, CX+aw//2, y0+10+aw], 180, 360, fill=(250, 226, 150), width=5)
    d.rounded_rectangle([CX-aw//2, y0+70, CX+aw//2, y0+mh-40], radius=20, outline=(250, 226, 150), width=5)
    d.line([(CX-aw//2, y0+95), (CX+aw//2, y0+95)], fill=(250, 226, 150), width=4)
    # border pattern row
    for i in range(6):
        px = x0 + 26 + i*42
        d.arc([px-12, y0+18, px+12, y0+42], 180, 360, fill=NAVY_DEEP, width=4)
    # hanging lamp
    d.line([(CX, y0+30), (CX, y0+52)], fill=GOLD_HI, width=3)
    d.pieslice([CX-18, y0+44, CX+18, y0+84], 180, 360, fill=GOLD_HI)
    d.ellipse([CX-8, y0+70, CX+8, y0+88], fill=(255, 230, 160))
    return L

def d_pillars():
    L = layer(); add_circle(L)
    base = 860
    cw, gap = 62, 46
    tot = 5*cw + 4*gap
    x = CX - tot/2
    d = ImageDraw.Draw(L)
    # shared platform + top beam
    d.rounded_rectangle([CX-tot/2-30, base+4, CX+tot/2+30, base+26], radius=8, fill=GOLD_LO)
    d.rounded_rectangle([CX-tot/2-30, base-336, CX+tot/2+30, base-316], radius=8, fill=GOLD_LO)
    for i in range(5):
        x0 = x + i*(cw+gap)
        m = Image.new('L', (W, H), 0)
        dm = ImageDraw.Draw(m)
        dm.rectangle([x0, base-310, x0+cw, base], fill=255)
        L.alpha_composite(fill_grad(m, GOLD_HI, GOLD_LO))
        d.rectangle([x0-7, base-12, x0+cw+7, base], fill=GOLD_LO)          # plinth
        d.polygon([(x0-7, base-316), (x0+cw+7, base-316), (x0+cw/2, base-352)], fill=GOLD_HI)  # pediment
        for k in (1, 2):
            fx = x0 + k*cw/3
            d.line([(fx, base-300), (fx, base-14)], fill=GOLD_LO, width=4)
    return L
