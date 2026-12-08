# Shared v2 helpers: caption alignment, SFX tagging, account end card (follow card), timing
import json, sys
sys.path.insert(0, '/tmp/ahkam02')
from engine2 import *
import icons2, icons3
from icons3 import glow, floor_band, floor_shadow, sunburst
from vid08s2 import fa, fullbox, scene_bg, lab, footer_el, chip_el
import vid10s2 as v
import vid09s2
D = 0.05   # VO start delay (s)

def E(img, t0=0.0, sfx=None, t1=None, **kw):
    e = elem(img, t0, **kw)
    if sfx: e['sfx'] = sfx
    if t1 is not None: e['t1'] = t1
    return e

def collect_sfx(scenes):
    ev = []
    for a, b, els in scenes:
        if a > 0.1: ev.append((round(a, 2), 'whoosh'))
        for e in els:
            if e.get('sfx'): ev.append((round(a + e['t0'], 2), e['sfx']))
    return sorted(ev)

def build_captions(sentences, words, y=1618, size=40, shift=D, maxw=960):
    """sentences: [(roman_text, t_from, t_to)] in speech time; words: asr words [(s,e,w)] (speech time)."""
    f = font(size, 'Black'); chunks = []
    for text, tf, tt in sentences:
        aw = [(s, e) for s, e, w in words if tf <= s < tt]
        rw = text.split()
        if not rw or not aw: continue
        n, m = len(rw), len(aw); wt = []
        for j in range(n):
            idx = round(j*(m-1)/(n-1)) if n > 1 else 0
            wt.append(aw[idx][0])
        for j in range(1, n):
            if wt[j] <= wt[j-1]: wt[j] = wt[j-1] + 0.05
        # chunking
        cur = []; groups = []
        for j, w in enumerate(rw):
            cur.append(j)
            wd = sum(text_w(f, rw[k]) for k in cur) + 14*(len(cur)-1) + 56
            brk = w[-1] in ',.?!:' or len(cur) >= 4 or wd > maxw
            if brk: groups.append(cur); cur = []
        if cur: groups.append(cur)
        send = max(aw[-1][1], wt[-1] + 0.3)
        for gi, g in enumerate(groups):
            ws = [(rw[j].upper() if False else rw[j], wt[j] + shift, (wt[j+1] if j+1 < n else send) + shift) for j in g]
            a = ws[0][1] - 0.04
            nxt = (wt[groups[gi+1][0]] + shift - 0.04) if gi+1 < len(groups) else send + shift + 0.12
            chunks.append((a, nxt, ws))
    return chunks

def account_card(a, t_name, t_follow):
    """End card: logo, name, handle, tagline, FOLLOW button with press animation."""
    logo = fullbox(); glow(logo, 540, 640, 330, (250, 214, 124), 70)
    d = ImageDraw.Draw(logo)
    d.ellipse([540-190, 640-190, 540+190, 640+190], fill=(14, 22, 58), outline=GOLD, width=8)
    d.ellipse([540-168, 640-168, 540+168, 640+168], outline=(150, 122, 66), width=3)
    cres = vid09s2.place(icons2.d_crescent(), 540, 640, 0.62)
    if cres is not None: logo.alpha_composite(cres)
    name = text_layer([('c', 930, 'AHKAM SEEKHO', font(80, 'Black'), GOLD, 4)])
    handle = text_layer([('c', 1040, '@ahkamseekho', font(52, 'Bold'), WHITE, 0)])
    tag = text_layer([('c', 1120, '1 MINUTE ME 1 HUKM', font(36, 'Bold'), (190, 196, 216), 6)])
    def btn(scale=1.0, press=0.0):
        L = fullbox(); dd = ImageDraw.Draw(L)
        bw, bh = int(520*scale), int(120*scale); bx, by = 540-bw//2, 1290+int((120-bh)/2)
        col = GOLD if press < 0.5 else (255, 232, 160)
        dd.rounded_rectangle([bx, by, bx+bw, by+bh], radius=bh//2, fill=col)
        draw_center(dd, 540, by+int(bh*0.18), '+  FOLLOW', font(int(56*scale), 'Black'), (20, 22, 40), tracking=4)
        return L
    frames = []
    for k in range(30):
        sc = 1.0 + 0.03*math.sin(k/30*2*math.pi*2)
        if 16 <= k < 20: sc = 0.92
        elif 20 <= k < 23: sc = 1.06
        L = btn(sc, 1.0 if 16 <= k < 21 else 0.0)
        if 17 <= k < 30:
            r = 20 + (k-17)*16; dd = ImageDraw.Draw(L)
            dd.ellipse([540-r*3, 1350-r, 540+r*3, 1350+r], outline=(255, 232, 160, max(0, 230 - (k-17)*17)), width=4)
        frames.append(L.crop((0, 1220, W, 1500)))
    fb = elem(None, t_follow); fb['frames'] = frames; fb['frate'] = 16; fb['fstart'] = a + t_follow
    fb['acx'] = W//2; fb['acy'] = 1360; fb['sfx'] = 'pop'
    # expanding rings burst from the logo
    rings = []
    for k in range(14):
        L = Image.new('RGBA', (W, 900), (0,0,0,0)); dd = ImageDraw.Draw(L)
        for q in range(3):
            p = k/13 - q*0.18
            if p <= 0: continue
            r = 190 + p*330; al = int(200*(1-p)**1.5)
            dd.ellipse([540-r, 640-r, 540+r, 640+r], outline=(250, 214, 124, max(0, al)), width=5)
        rings.append(L)
    rg = elem(None, 0.1); rg['frames'] = rings; rg['frate'] = 16; rg['fstart'] = a + 0.1; rg['acx'] = W//2; rg['acy'] = 450; rg['sfx'] = 'shimmer'
    press_t = t_follow + 16/16
    return [E(scene_bg(540, 640), 0.0), rg, E(logo, 0.12, floaty=True, fper=3.2, famp=5, sfx='pop'),
            E(handle, 1.0), E(tag, 1.5), E(name, t_name, sfx='pop'), fb, E(fullbox(), press_t, sfx='follow'),
            E(footer_el(), 0.3)]

