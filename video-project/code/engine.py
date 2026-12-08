# Shared animated engine (extends render2 with pre-baked frame-cycling elements)
import math, subprocess, sys
sys.path.insert(0, '/tmp/ahkam02')
from render import *
from render2 import elem, chrome_s, text_layer, ease, bake_stars, prep_element, paste_elem, FADE_IN, FADE_OUT, ease_back, POP_T
from PIL import Image

BLUE = (120, 170, 230)
RED = (214, 90, 80)

FPS = 30

def paste_x(frame, e, t_scene, t_abs):
    if 'frames' not in e:
        paste_elem(frame, e, t_scene, t_abs)
        return
    lt = t_scene - e['t0']
    if lt < 0: return
    if e.get('t1') is not None and t_scene >= e['t1']: return
    alpha = ease(min(1.0, lt / FADE_IN))
    dy = int(20 * (1 - ease(min(1.0, lt / FADE_IN))))
    fr = e['frames']
    if 'fstart' in e:
        img = fr[min(len(fr)-1, max(0, int((t_abs - e['fstart']) * e.get('frate', 12))))]
    else:
        img = fr[int(t_abs * e.get('frate', 12)) % len(fr)]
    if alpha < 0.999:
        img = img.copy()
        r_, g_, b_, al = img.split()
        img.putalpha(al.point(lambda v: int(v * alpha)))
    frame.alpha_composite(img, (e['cx'] - img.size[0] // 2, e['cy'] - img.size[1] // 2 + dy))

def prep_x(e):
    if 'frames' in e and e['frames']:
        img = e['frames'][0]
        e['crop'] = img
        e['cx'] = e.get('acx', W // 2)
        e['cy'] = e.get('acy', 700)
    else:
        prep_element(e)

def run(scenes, total, out, f0=0, f1=None):
    bg = build_bg()
    bg_base = bg.copy()
    fields = bake_stars()
    for _, _, els in scenes:
        for e in els:
            prep_x(e)
            if e.get('img') is not None: e['img'] = None
    nframes = int(total * FPS)
    cmd = ['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24',
           '-s',f'{W}x{H}','-r',str(FPS),'-i','-',
           '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p', out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(f0, nframes if f1 is None else min(f1, nframes)):
        t = n / FPS
        frame = bg_base.copy()
        ph = 0.5 + 0.5 * math.sin(2*math.pi*t/2.3)
        frame.alpha_composite(fields[0][min(3, int(ph*4))])
        frame.alpha_composite(fields[1][min(3, int((1-ph)*4))])
        for a, b, els in scenes:
            if t < a - FADE_OUT or t > b + FADE_IN: continue
            out_alpha = ease(min(1.0, max(0.0,(b - t)) / FADE_OUT)) if t > b - FADE_OUT else 1.0
            for e in els:
                if out_alpha < 0.999:
                    if 'frames' in e:
                        saved = e['frames']
                        e['frames'] = [f.copy() for f in saved[:1]] * 1  # cheap fade: skip, keep simple
                        paste_x(frame, e, t - a, t)
                        e['frames'] = saved
                    else:
                        saved = e['crop']
                        c = saved.copy()
                        r_,g_,b_,al = c.split()
                        c.putalpha(al.point(lambda v: int(v*out_alpha)))
                        e['crop'] = c
                        paste_x(frame, e, t - a, t)
                        e['crop'] = saved
                else:
                    paste_x(frame, e, t - a, t)
        proc.stdin.write(frame.convert('RGB').tobytes())
        if n % 300 == 0: print(f'frame {n}/{nframes}', flush=True)
    proc.stdin.close(); proc.wait()
    print('render done:', out)
