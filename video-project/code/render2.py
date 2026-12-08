# Animated Style 1 renderer: per-element motion (zoom, float, stagger, twinkle)
import math, subprocess, sys
sys.path.insert(0, '/tmp/ahkam02')
from render import *   # fonts, colors, helpers, icons, build_bg
import icons2

def _wrap(f):
    return lambda L: L.alpha_composite(f())
CARDS = [(l, n, g, _wrap(f)) for (l, n, g, _), f in zip(CARDS,
         [icons2.d_heart, icons2.d_takbir, icons2.d_qiyam, icons2.d_ruku, icons2.d_sajda])]
from PIL import Image

FPS = 30
TOTAL = 40.5
FADE_IN, FADE_OUT = 0.2, 0.25
POP_T = 0.42
def ease_back(x, k=1.9):
    x = min(1.0, max(0.0, x)); return 1 + (k+1)*(x-1)**3 + k*(x-1)**2

def elem(img, t0=0.0, zoom=False, floaty=False, pulse=False, shine=False, flicker=False, fper=3.2, famp=7):
    return {'img': img, 't0': t0, 'zoom': zoom, 'floaty': floaty, 'pulse': pulse,
            'shine': shine, 'flicker': flicker, 'fper': fper, 'famp': famp}

def chrome_s(label=None, chip=False, dots=None, footer=True):
    L = layer()
    if label: add_label(L, label)
    if dots: add_dots(L, 5, dots)
    if chip: add_divider(L, 1435); add_chip(L, y=1495)
    if footer: add_footer(L)
    return L

def text_layer(items):
    L = layer()
    d = ImageDraw.Draw(L)
    for it in items:
        kind = it[0]
        if kind == 'c':  _, y, s, f, col, tr = it; draw_center(d, W//2, y, s, f, col, tracking=tr)
        else:           _, y, spans, f = it;      draw_rich(d, W//2, y, spans, f)
    return L

def build_scenes():
    S = []
    # S1 hook
    ic = layer(); icon_glyph(ic, '?')
    S.append((0.00, 2.36, [
        elem(chrome_s('NAMAZ KE ARKAN'), 0.20),
        elem(ic, 0.0, zoom=True, floaty=True, shine=True),
        elem(text_layer([('c',1130,'NAMAZ KE KITNE',font(86,'Black'),GOLD,2),
                         ('c',1250,'HISSE WAJIB?',font(86,'Black'),GOLD,2)]), 0.12)]))
    # S2
    ic = icons2.d_musalla()
    S.append((2.36, 8.90, [
        elem(chrome_s('NAMAZ KE ARKAN', chip=True), 0.22),
        elem(ic, 0.0, zoom=True, floaty=True, shine=True),
        elem(text_layer([('r',1150,[('11',GOLD),(' WAJIB.',WHITE)],font(88,'Black')),
                         ('r',1270,[('5',GOLD),(' ARKAN.',WHITE)],font(88,'Black'))]), 0.12)]))
    # S3
    ic = icons2.d_pillars()
    S.append((8.90, 13.30, [
        elem(chrome_s('NAMAZ KE ARKAN', chip=True), 0.22),
        elem(ic, 0.0, zoom=True, floaty=True, shine=True),
        elem(text_layer([('r',1180,[('Arkan',GOLD),(' = namaz ke',WHITE)],font(76,'Black')),
                         ('r',1295,[('sutoon',GOLD),('.',WHITE)],font(76,'Black'))]), 0.12)]))
    # cards S4-S8
    card_times = [(13.30,15.00),(15.00,17.10),(17.10,21.00),(21.00,22.60),(22.60,25.60)]
    for i,(label,name,gloss,iconf) in enumerate(CARDS):
        ic = layer(); iconf(ic)
        items = [('c',1170,name,font(84 if len(name)<=14 else 68,'Black'),WHITE,0)]
        if gloss: items.append(('c',1170+(84 if len(name)<=14 else 68)+42,gloss,font(52,'SemiBold'),GOLD,0))
        a,b = card_times[i]
        if i == 0:
            ic_el = elem(ic, 0.0, pulse=True, shine=True)
        elif i == 1:
            ic_el = elem(ic, 0.0, floaty=True, fper=2.4, famp=6, shine=True)
        else:
            ic_el = elem(ic, 0.0, floaty=True, fper=2.2, famp=4, shine=True)
        S.append((a, b, [
            elem(chrome_s(label, chip=True, dots=i+1), 0.22),
            ic_el,
            elem(text_layer(items), 0.12)]))
    # S9 list - "bhool" line delayed to 31.8s absolute
    ic = layer(); icon_glyph(ic, '6')
    S.append((25.60, 36.00, [
        elem(chrome_s('BAAKI 6 WAJIB HISSE', chip=True), 0.22),
        elem(ic, 0.0, zoom=True, floaty=True, shine=True),
        elem(text_layer([('r',1130,[("Qira'at, Zikr, Tashahhud,",WHITE)],font(60,'Bold')),
                         ('r',1220,[('Salaam, Tartib, Muwalat',WHITE)],font(60,'Bold'))]), 0.12),
        elem(text_layer([('r',1345,[('Bhool se chhoote to namaz ',WHITE),('batil nahi',GOLD),('.',WHITE)],font(52,'SemiBold'))]), 31.80-25.60)]))
    # S10 end card - FOLLOW button pulses
    ic = icons2.d_mosque()
    btn = layer()
    d = ImageDraw.Draw(btn)
    bw, bh = 460, 110
    bx, by = W//2 - bw//2, 1425
    d.rounded_rectangle([bx, by, bx+bw, by+bh], radius=bh//2, fill=GOLD)
    draw_center(d, W//2, by+22, '+  FOLLOW', font(52,'Bold'), (20,22,40), tracking=4)
    glow = layer()
    dg = ImageDraw.Draw(glow)
    cxm = W//2
    dg.pieslice([cxm-46, 780, cxm+46, 900], 180, 360, fill=(255, 226, 150, 255))
    dg.rectangle([cxm-46, 840, cxm+46, 900], fill=(255, 226, 150, 255))
    dg.ellipse([cxm-70, 800, cxm+70, 940], fill=(255, 210, 120, 90))
    S.append((36.00, 40.50, [
        elem(chrome_s('AHKAM SEEKHO'), 0.22),
        elem(ic, 0.0, zoom=True, floaty=True, shine=True),
        elem(glow, 0.30, flicker=True),
        elem(text_layer([('r',1105,[('Ye ',WHITE),('5 Arkan',GOLD),(' yaad rakho.',WHITE)],font(66,'Black')),
                         ('c',1205,'Roz ek naya hukm',font(60,'Black'),WHITE,0),
                         ('c',1295,'Follow karo',font(60,'Black'),GOLD,0)]), 0.12),
        elem(btn, 0.35, pulse=True)]))
    return S

# ---------- animated frame loop ----------
def ease(x): return 1 - (1 - x) ** 3

def bake_stars():
    import random
    fields = []
    for seed in (11, 22):
        rnd = random.Random(seed)
        f = Image.new('RGBA', (W, H), (0,0,0,0))
        d = ImageDraw.Draw(f)
        for _ in range(70):
            x, y = rnd.uniform(0,W), rnd.uniform(0,H)
            r = rnd.choice([1,1,2,2,3])
            d.ellipse([x-r,y-r,x+r,y+r], fill=(255,255,255,rnd.randint(140,235)))
        levels = []
        for a in (0.25, 0.5, 0.75, 1.0):
            g = f.copy()
            r_,g_,b_,al = g.split()
            g.putalpha(al.point(lambda v: int(v*a)))
            levels.append(g)
        fields.append(levels)
    return fields

def prep_element(e):
    img = e['img']
    bbox = img.getbbox() or (0,0,1,1)
    e['bbox'] = bbox
    e['crop'] = img.crop(bbox)
    e['cx'] = (bbox[0]+bbox[2])//2
    e['cy'] = (bbox[1]+bbox[3])//2
    if e['shine']:
        cw, ch = e['crop'].size
        alpha = e['crop'].split()[3]
        e['shine_frames'] = []
        K = 26
        span = cw + 320
        for k in range(K):
            pos = -160 + span * k / (K - 1)
            band = Image.new('L', (cw, ch), 0)
            db = ImageDraw.Draw(band)
            for x in range(cw):
                dist = abs(x - pos)
                v = max(0.0, 1.0 - dist / 110.0)
                if v > 0:
                    db.line([(x, 0), (x, ch)], fill=int(46 * v * v))
            band = Image.composite(band, Image.new('L', (cw, ch), 0), alpha)
            ov = Image.new('RGBA', (cw, ch), (255, 246, 220, 0))
            ov.putalpha(band)
            e['shine_frames'].append(ov)
    if e['flicker']:
        e['flick_levels'] = []
        for a in (0.45, 0.7, 0.9, 1.0):
            c = e['crop'].copy()
            r_,g_,b_,al = c.split()
            c.putalpha(al.point(lambda v: int(v*a)))
            e['flick_levels'].append(c)

def paste_elem(frame, e, t_scene, t_abs):
    lt = t_scene - e['t0']
    if lt < 0: return
    if e.get('t1') is not None and t_scene >= e['t1']: return
    alpha = ease(min(1.0, lt / FADE_IN))
    dy = int(20 * (1 - ease(min(1.0, lt / FADE_IN))))
    crop = e['crop']
    cw, ch = crop.size
    if e['zoom']:
        s = 1.0 + 0.045 * min(1.0, lt / 4.0)
    elif e['pulse']:
        s = 1.0 + 0.035 * math.sin(2 * math.pi * lt / 1.1)
    else:
        s = 1.0
    if e['t0'] > 0.05 and lt < POP_T and not e.get('nopop'):
        s *= 0.86 + 0.14 * ease_back(lt / POP_T)
    if e['floaty']:
        dy += int(e['famp'] * math.sin(2 * math.pi * t_abs / e['fper']))
    if s != 1.0:
        nw, nh = max(1,int(cw*s)), max(1,int(ch*s))
        crop = crop.resize((nw, nh), Image.BILINEAR)
    else:
        nw, nh = cw, ch
    if alpha < 0.999:
        crop = crop.copy()
        r_,g_,b_,al = crop.split()
        crop.putalpha(al.point(lambda v: int(v*alpha)))
    frame.alpha_composite(crop, (e['cx'] - nw//2, e['cy'] - nh//2 + dy))
    if e.get('shine') and alpha > 0.6:
        fr = e['shine_frames']
        idx = int((t_abs * 14) % len(fr))
        ov = fr[idx]
        if s != 1.0:
            ov = ov.resize((nw, nh), Image.BILINEAR)
        frame.alpha_composite(ov, (e['cx'] - nw//2, e['cy'] - nh//2 + dy))
    if e.get('flicker'):
        lv = e['flick_levels']
        fidx = int(abs(math.sin(t_abs*11.3)*math.sin(t_abs*5.7)) * 3.999)
        base = e['crop']
        e['crop'] = lv[fidx]
        frame.alpha_composite(e['crop'], (e['cx'] - nw//2, e['cy'] - nh//2 + dy))
        e['crop'] = base

def main():
    bg = build_bg()
    bg_base = bg.copy()
    fields = bake_stars()
    scenes = build_scenes()
    for _,_,els in scenes:
        for e in els: prep_element(e)
    nframes = int(TOTAL * FPS)
    cmd = ['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24',
           '-s',f'{W}x{H}','-r',str(FPS),'-i','-',
           '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',
           '/tmp/ahkam02/video_anim.mp4']
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(nframes):
        t = n / FPS
        frame = bg_base.copy()
        ph = 0.5 + 0.5 * math.sin(2*math.pi*t/2.3)
        li = min(3, int(ph*4)); lj = min(3, int((1-ph)*4))
        frame.alpha_composite(fields[0][li])
        frame.alpha_composite(fields[1][lj])
        for a, b, els in scenes:
            if t < a - FADE_OUT or t > b + FADE_IN: continue
            out_alpha = ease(min(1.0, max(0.0,(b - t)) / FADE_OUT)) if t > b - FADE_OUT else 1.0
            for e in els:
                # wrap element in scene-level fade out by temporary alpha scale
                if out_alpha < 0.999:
                    saved = e['crop']
                    c = saved.copy()
                    r_,g_,b_,al = c.split()
                    c.putalpha(al.point(lambda v: int(v*out_alpha)))
                    e['crop'] = c
                    paste_elem(frame, e, t - a, t)
                    e['crop'] = saved
                else:
                    paste_elem(frame, e, t - a, t)
        proc.stdin.write(frame.convert('RGB').tobytes())
        if n % 200 == 0: print(f'frame {n}/{nframes}', flush=True)
    proc.stdin.close(); proc.wait()
    print('anim render done')

if __name__ == '__main__':
    main()
