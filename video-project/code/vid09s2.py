# Video 09 illustrated (Style 2, approved v1 look): Imam Hasan sakhawat
import math, sys
sys.path.insert(0, '/tmp/ahkam02')
from engine import *
import icons2, icons3
from icons3 import glow, floor_shadow, sunburst, floor_band, person_floor
import vid09
from vid09 import ar_block, AR2, AR3, AR4, end_card
from vid08s2 import fa, fullbox, scene_bg, lab, footer_el, chip_el, drop

GOLDC = (230, 184, 84)
FLOOR = 1470

def place(ic, cx, cy, scale=1.0, src_c=(540, 700)):
    """Move/scale a full-canvas icon layer so its centre (src_c) lands at (cx, cy)."""
    bb = ic.getbbox()
    crop = ic.crop(bb)
    if scale != 1.0:
        crop = crop.resize((int(crop.size[0]*scale), int(crop.size[1]*scale)), Image.LANCZOS)
    out = fullbox()
    out.alpha_composite(crop, (int(cx - crop.size[0]/2), int(cy - crop.size[1]/2)))
    return out

def coin(d, x, y, r=26):
    d.ellipse([x-r, y-r*0.55, x+r, y+r*0.55], fill=(210, 160, 60), outline=(150, 105, 30), width=3)
    d.ellipse([x-r, y-r*0.9, x+r, y+r*0.2], fill=(250, 214, 124), outline=(170, 120, 40), width=3)
    d.ellipse([x-r*0.55, y-r*0.65, x+r*0.55, y-r*0.05], outline=(190, 140, 50), width=3)

def coin_pile(L, cx, floor, n, r=28):
    d = ImageDraw.Draw(L)
    k = 0; row = 0
    while k < n:
        cnt = max(1, 4 - row)
        for j in range(cnt):
            if k >= n: break
            x = cx + (j - (cnt-1)/2) * (r*1.9)
            coin(d, x, floor - r*0.9 - row*r*0.7, r); k += 1
        row += 1

def chip9(t): return elem(chip_el(t), 0.26)

def s_hook():
    sc = fullbox(); floor_band(sc, FLOOR)
    # distant skyline: mosque dome + two minarets on the horizon
    d = ImageDraw.Draw(sc)
    for (x, w, h) in [(250, 70, 300), (830, 70, 340)]:
        d.rounded_rectangle([x-w//2, FLOOR-h, x+w//2, FLOOR], radius=10, fill=(24, 34, 78))
        d.polygon([(x-w//2-8, FLOOR-h), (x+w//2+8, FLOOR-h), (x, FLOOR-h-70)], fill=(30, 42, 92))
        d.ellipse([x-14, FLOOR-h-60, x+14, FLOOR-h-34], fill=(250, 214, 124))
    d.pieslice([340, FLOOR-250, 740, FLOOR+150], 180, 360, fill=(26, 38, 84))
    d.rectangle([340, FLOOR-50, 740, FLOOR], fill=(26, 38, 84))
    cres = place(icons2.d_crescent(), 540, 1090, 0.82)
    return [elem(scene_bg(540, 960), 0.0),
            elem(lab('AHLEBAIT KE QISSE'), 0.20),
            elem(text_layer([('c',400,'Imam Hasan (a.s.) ko',font(64,'Black'),WHITE,0),
                             ('c',510,'KARIM-E-AHLEBAIT',font(70,'Black'),GOLD,0),
                             ('c',620,'kyun kehte hain?',font(64,'Black'),WHITE,0)]), 0.12),
            elem(sc, 0.0),
            elem(cres, 0.0, zoom=True, floaty=True, shine=True),
            elem(footer_el(), 0.26)]

def s_hajj():
    sc = fullbox(); floor_band(sc, FLOOR)
    d = ImageDraw.Draw(sc)
    # long road to the horizon with footprints
    d.polygon([(560, 1000), (740, 1000), (1060, FLOOR), (260, FLOOR)], fill=(52, 60, 100))
    d.line([(650, 1010), (660, FLOOR)], fill=(150, 160, 200), width=5)
    for i, y in enumerate(range(1090, 1450, 62)):
        x = 655 + (-34 if i % 2 else 34) * (0.5 + (y-1000)/700)
        s = 0.5 + (y-1000)/500
        d.ellipse([x-14*s, y-22*s, x+14*s, y+22*s], fill=(230, 184, 84))
    floor_shadow(sc, 200, FLOOR, 170)
    person_floor(sc, 200, 1.1, 'stand')
    coin_pile(sc, 600, FLOOR-6, 4)       # aadha maal: two piles (maal / Allah ke saath)
    coin_pile(sc, 930, FLOOR-6, 4)
    dd = ImageDraw.Draw(sc)
    
    return [elem(scene_bg(540, 1080), 0.0),
            elem(lab('SAKHAWAT KA QISSA'), 0.22),
            elem(ar_block(AR2, 330, 36), 0.14),
            elem(text_layer([('c',560,'25 Hajj paidal',font(54,'Black'),WHITE,0)]), 2.4),
            elem(text_layer([('c',650,'do baar aadha maal Allah ke saath',font(40,'SemiBold'),GOLD,0)]), 5.73),
            elem(sc, 0.0),
            chip9('IMAM SADIQ A.S. - MANAQIB AAL ABI TALIB, J4, HADEES 2501'),
            elem(footer_el(), 0.28)]

def s_juti():
    sc = fullbox(); floor_band(sc, FLOOR)
    glow(sc, 540, 1180, 330, (250, 214, 124), 90)
    floor_shadow(sc, 540, FLOOR-10, 210, 26)
    sd = place(icons2.d_sandal(), 540, 1180, 1.0)
    sc.alpha_composite(sd)
    d = ImageDraw.Draw(sc)
    d.ellipse([740, FLOOR-60, 940, FLOOR-14], outline=(120, 140, 200), width=4)   # empty spot, other sandal gone
    d.line([(752, FLOOR-52), (928, FLOOR-22)], fill=(120, 140, 200), width=4)
    return [elem(scene_bg(540, 1180), 0.0),
            elem(lab('SAKHAWAT KA QISSA'), 0.22),
            elem(ar_block(AR3, 330, 36), 0.14),
            elem(text_layer([('c',560,'Yahan tak ke ek juti',font(54,'Black'),GOLD,0)]), 0.2),
            elem(text_layer([('c',650,'bhi sadqa kar di',font(46,'SemiBold'),WHITE,0)]), 1.9),
            elem(sc, 0.0, zoom=True),
            chip9('MANAQIB AAL ABI TALIB, JILD 4, HADEES 2503'),
            elem(footer_el(), 0.28)]

def s_jawab():
    sc = fullbox(); floor_band(sc, FLOOR)
    glow(sc, 540, 1100, 380, (250, 214, 124), 80)
    palm = place(icons2.d_palm(), 540, 1130, 1.25)
    sc.alpha_composite(palm)
    cf = fa(vid09.anim_coin_drop(), 9, 5.2, 540, 1000)
    return [elem(scene_bg(540, 1100), 0.0),
            elem(lab('IMAM A.S. KA JAWAB'), 0.22),
            elem(ar_block(AR4, 330, 34), 0.14),
            elem(text_layer([('c',520,'"Main Allah se maangne wala hoon.',font(38,'SemiBold'),WHITE,0)]), 4.96),
            elem(text_layer([('c',590,'Mujhe sharm aati hai ke khud maangne wala hoon',font(38,'SemiBold'),WHITE,0)]), 8.75),
            elem(text_layer([('c',660,'aur kisi maangne wale ko lauta doon."',font(38,'SemiBold'),GOLD,0)]), 11.25),
            elem(sc, 0.0, floaty=True, fper=2.4, famp=5),
            cf,
            chip9('IMAM HASAN A.S. - AL-ISLAM.ORG, HIS GENEROSITY'),
            elem(footer_el(), 0.28)]

def s_seekh():
    sc = fullbox(); floor_band(sc, FLOOR)
    glow(sc, 540, 1060, 400, (250, 120, 160), 80)
    hrt = place(icons2.d_heart(), 540, 1060, 1.3)
    return [elem(scene_bg(540, 1060), 0.0),
            elem(lab('SAKHAWAT KI SEEKH'), 0.22),
            elem(text_layer([('c',440,'Dene se hum',font(72,'Black'),WHITE,0)]), 0.14),
            elem(text_layer([('c',560,'ghareeb nahi hote.',font(72,'Black'),GOLDC,0)]), 1.4),
            elem(sc, 0.0),
            elem(hrt, 0.0, pulse=True, shine=True),
            elem(footer_el(), 0.28)]

def scenes():
    return [(0.0, 3.7, s_hook()), (3.7, 12.4, s_hajj()), (12.4, 16.5, s_juti()),
            (16.5, 29.8, s_jawab()), (29.8, 34.2, s_seekh()),
            (34.2, 40.6, end_card('Aap kisko sabse zyada', 'dena pasand karte hain?'))]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'stills':
        import os
        os.makedirs('/tmp/ahkam09s2/stills', exist_ok=True)
        for idx, (a, b, els) in enumerate(scenes()):
            bg = build_bg()
            for e in els:
                prep_x(e)
                if 'frames' in e and e['frames']:
                    img = e['frames'][0]; bg.alpha_composite(img, (e['cx']-img.size[0]//2, e['cy']-img.size[1]//2))
                elif e.get('crop') is not None:
                    c = e['crop']; bg.alpha_composite(c, (e['cx']-c.size[0]//2, e['cy']-c.size[1]//2))
            bg.convert('RGB').save(f'/tmp/ahkam09s2/stills/s{idx:02d}.png'); print('still', idx)
    else:
        run(scenes(), 40.6, '/tmp/ahkam09/video_s2.mp4')
