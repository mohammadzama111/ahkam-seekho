# Engine v2: camera push, flash, gold motes, vignette, word captions, per-element expiry (t1)
import math, random, subprocess, sys
sys.path.insert(0, '/tmp/ahkam02')
from engine import *
from PIL import Image, ImageDraw, ImageFilter

def _sprite(r, col, a):
    S = int(r*6); im = Image.new('RGBA', (S, S), (0,0,0,0)); d = ImageDraw.Draw(im)
    for k in range(6, 0, -1):
        rr = r*k/2.2; d.ellipse([S/2-rr, S/2-rr, S/2+rr, S/2+rr], fill=col + (int(a*(0.18 if k>2 else 1.0)),))
    return im.filter(ImageFilter.GaussianBlur(r*0.35))

class Motes:
    def __init__(self, n=34, seed=5):
        rnd = random.Random(seed); self.m = []
        spr = [_sprite(3, (250, 214, 124), 200), _sprite(4, (255, 236, 170), 150), _sprite(2, (255, 250, 220), 220)]
        for i in range(n):
            self.m.append((rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(18, 55), rnd.uniform(0, 6.28), rnd.uniform(0.6, 1.6), spr[i % 3], rnd.uniform(8, 28)))
    def paint(self, frame, t):
        for x, y, v, ph, fr, sp, sw in self.m:
            yy = (y - v*t) % (H+120) - 60
            xx = x + math.sin(t*fr + ph)*sw
            a = 0.45 + 0.55*abs(math.sin(t*fr*1.3 + ph))
            if a < 0.999:
                s2 = sp.copy(); al = s2.split()[3].point(lambda p: int(p*a)); s2.putalpha(al)
            else: s2 = sp
            frame.alpha_composite(s2, (int(xx - s2.size[0]/2), int(yy - s2.size[1]/2)))

def make_vignette():
    v = Image.new('L', (W//8, H//8), 0); px = v.load()
    for y in range(v.size[1]):
        for x in range(v.size[0]):
            dx = (x/(v.size[0]-1) - 0.5)*2; dy = (y/(v.size[1]-1) - 0.5)*2
            r = math.sqrt(dx*dx*0.9 + dy*dy*0.6)
            px[x, y] = int(max(0, min(1, (r-0.55)/0.7))**1.6 * 150)
    v = v.resize((W, H), Image.BILINEAR)
    o = Image.new('RGBA', (W, H), (2, 4, 18, 0)); o.putalpha(v); return o

def make_flash():
    S = 270; im = Image.new('RGBA', (S, int(S*H/W)), (0,0,0,0)); d = ImageDraw.Draw(im)
    cx, cy = S/2, im.size[1]*0.45
    for k in range(40, 0, -1):
        r = k/40*S*0.9; d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(255, 226, 150, int(150*(1-k/40)**1.6)))
    return im.resize((W, H), Image.BILINEAR)

class Captions:
    """chunks: list of (t_start, t_end, [(word, w_start, w_end), ...]); y = text top."""
    def __init__(self, chunks, y=1618, size=40):
        self.ch = chunks; self.y = y; self.f = font(size, 'Black'); self.cache = {}
    def img(self, ci, cur):
        k = (ci, cur)
        if k in self.cache: return self.cache[k]
        words = [w[0] for w in self.ch[ci][2]]
        f = self.f; sp = 14
        ws = [text_w(f, w) for w in words]; tw = sum(ws) + sp*(len(words)-1)
        pw, ph = tw + 56, 70
        im = Image.new('RGBA', (int(pw), ph), (0,0,0,0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, pw-1, ph-1], radius=ph//2, fill=(8, 14, 40, 205), outline=(230, 184, 84, 200), width=2)
        x = 28
        for i, (w, wd) in enumerate(zip(words, ws)):
            col = GOLD if i == cur else (245, 246, 252)
            d.text((x, 10), w, font=f, fill=col); x += wd + sp
        self.cache[k] = im; return im
    def paint(self, frame, t):
        for ci, (a, b, wl) in enumerate(self.ch):
            if a <= t < b:
                cur = 0
                for i, (w, ws_, we_) in enumerate(wl):
                    if t >= ws_: cur = i
                im = self.img(ci, cur)
                k = min(1.0, (t - a)/0.12)
                if k < 1: im = im.copy(); im.putalpha(im.split()[3].point(lambda p: int(p*k)))
                frame.alpha_composite(im, (W//2 - im.size[0]//2, self.y)); return

def run2(scenes, total, out, f0=0, f1=None, captions=None, push=0.032, flash_scenes=None):
    bg = build_bg(); bg_base = bg.copy(); fields = bake_stars()
    for _, _, els in scenes:
        for e in els:
            prep_x(e)
            if e.get('img') is not None: e['img'] = None
    motes = Motes(); vig = make_vignette(); fl = make_flash()
    nframes = int(total * FPS)
    cmd = ['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
           '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p', out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(f0, nframes if f1 is None else min(f1, nframes)):
        t = n / FPS
        frame = bg_base.copy()
        ph = 0.5 + 0.5 * math.sin(2*math.pi*t/2.3)
        frame.alpha_composite(fields[0][min(3, int(ph*4))]); frame.alpha_composite(fields[1][min(3, int((1-ph)*4))])
        motes.paint(frame, t)
        cur = None
        for si, (a, b, els) in enumerate(scenes):
            if t < a - FADE_OUT or t > b + FADE_IN: continue
            if a <= t < b: cur = (a, b)
            out_alpha = ease(min(1.0, max(0.0,(b - t)) / FADE_OUT)) if t > b - FADE_OUT else 1.0
            for e in els:
                if out_alpha < 0.999:
                    if 'frames' in e:
                        saved = e['frames']; e['frames'] = [f.copy() for f in saved[:1]]
                        paste_x(frame, e, t - a, t); e['frames'] = saved
                    else:
                        saved = e['crop']; c = saved.copy(); al = c.split()[3]
                        c.putalpha(al.point(lambda v: int(v*out_alpha))); e['crop'] = c
                        paste_x(frame, e, t - a, t); e['crop'] = saved
                else:
                    paste_x(frame, e, t - a, t)
        if cur:
            a, b = cur
            # camera push-in (eased) over the scene
            p = min(1.0, (t - a)/max(0.5, b - a)); z = 1.0 + push*(1-(1-p)**2)
            if z > 1.0005:
                cw, ch = W/z, H/z; x0, y0 = (W-cw)/2, (H-ch)*0.45
                frame = frame.resize((W, H), Image.BILINEAR, box=(x0, y0, x0+cw, y0+ch))
            lt = t - a
            if lt < 0.32 and (flash_scenes is None or a in flash_scenes) and a > 0.1:
                k = 1 - lt/0.32; o = fl.copy(); o.putalpha(o.split()[3].point(lambda v: int(v*k))); frame.alpha_composite(o)
        frame.alpha_composite(vig)
        if captions: captions.paint(frame, t)
        proc.stdin.write(frame.convert('RGB').tobytes())
        if n % 300 == 0: print(f'frame {n}/{nframes}', flush=True)
    proc.stdin.close(); proc.wait()
    print('render done:', out)
