# Video 10 v2: Sajde me turbah kyun? Hook-first, captions, richer motion/SFX, account end card.
import json, sys
sys.path.insert(0, '/tmp/ahkam02')
from vcommon import *
from vid10s2 import (turbah, head_side, sajda_figure, mark_tick, mark_cross, ITEMS_OK, ITEMS_NO, mask_rr, STR_COL,
                     ic_zameen, ic_mitti, ic_patthar, ic_lakdi, ic_patte, ic_gehun, ic_jau, ic_kapas, ic_carpet, ic_sona, AR, panel, mud_scene, CLAY_HI, CLAY_LO)
from vid09 import ar_block
from vid10s2 import GOLDC, GREEN, RED
from engine import chrome_s
FLOOR = 1470
TOTAL = 47.5
B = [0.0, 4.3, 8.45, 10.4, 20.75, 30.75, 39.75, 42.9, TOTAL]
OUTRO_T = 42.87    # speech time where outro VO starts (video = +D)
def R(i, s): return round(s + D - B[i], 2)
def chip10(t): return E(chip_el(t), 0.26)

def s_hook():
    sc = fullbox(); floor_band(sc, FLOOR); floor_shadow(sc, 540, FLOOR-6, 230, 26)
    t = fullbox(); turbah(t, 540, 990, 440, 290)
    x = fullbox(); icons3.big_x(x, 540, 990, 190, (228, 84, 84, 235), 34)
    return [E(scene_bg(540, 1000), 0.0), E(lab('SAJDE ME TURBAH KYUN?'), 0.0),
            E(text_layer([('c', 330, 'SHIA TURBAH KA', font(66, 'Black'), WHITE, 0),
                          ('c', 430, 'SAJDA', font(92, 'Black'), GOLD, 0),
                          ('c', 545, 'NAHI KARTE!', font(76, 'Black'), (255, 130, 120), 0)]), 0.0),
            E(sc, 0.0), E(t, 0.0, zoom=True, floaty=True, shine=True),
            E(x, R(0, 1.58), sfx='cross', pulse=True),
            E(text_layer([('c', 1230, 'TO PHIR TURBAH PAR', font(54, 'Black'), WHITE, 0),
                          ('c', 1310, 'SAJDA KYUN?', font(70, 'Black'), GOLD, 0)]), R(0, 2.45), sfx='pop'),
            E(footer_el(), 0.1)]

def s_allah():
    sc = fullbox(); floor_band(sc, FLOOR)
    beam = fullbox(); bd = ImageDraw.Draw(beam)
    bd.polygon([(500, 690), (580, 690), (920, FLOOR-60), (160, FLOOR-60)], fill=(250, 214, 124, 46))
    glow(beam, 540, 1300, 380, (250, 214, 124), 60); glow(beam, 540, 700, 130, (255, 236, 170), 110)
    fig = fullbox(); floor_shadow(fig, 420, FLOOR, 330, 20); sajda_figure(fig, 270, FLOOR-24, 0.95)
    return [E(scene_bg(540, 900), 0.0), E(lab('1 / 4'), 0.0),
            E(text_layer([('c', 330, 'SAJDA SIRF', font(72, 'Black'), WHITE, 0),
                          ('c', 440, 'ALLAH KE LIYE', font(72, 'Black'), GOLD, 0)]), 0.0),
            E(sc, 0.0), E(beam, 0.2, flicker=True),
            E(ar_block('اللَّه', 560, 70, GOLDC), R(1, 5.15), sfx='shimmer'),
            E(fig, 0.0, floaty=True, fper=4.0, famp=3),
            E(text_layer([('c', 800, 'ALLAH KE SIWA KISI KE LIYE', font(42, 'Black'), WHITE, 0),
                          ('c', 870, 'SAJDA HARAM', font(58, 'Black'), (255, 150, 140), 0)]), R(1, 6.5), sfx='cross'),
            chip10('SISTANI  -  MASALA 1076'), E(footer_el(), 0.3)]

def s_intro():
    sc = fullbox(); floor_band(sc, FLOOR)
    t = fullbox(); glow(t, 540, 1180, 300, (250, 214, 124), 60); d = ImageDraw.Draw(t)
    d.rounded_rectangle([140, 1330, 940, 1380], radius=16, fill=(34, 56, 120), outline=GOLDC, width=3)
    turbah(t, 540, 1240, 300, 180, halo=False)
    ok = fullbox(); mark_tick(ok, 540, 1090, 40)
    return [E(scene_bg(540, 1100), 0.0), E(lab('2 / 4'), 0.0),
            E(text_layer([('c', 340, 'TURBAH', font(86, 'Black'), GOLD, 0), ('c', 460, 'SIRF SAJDE KI', font(60, 'Black'), WHITE, 0),
                          ('c', 540, 'JAGAH HAI', font(60, 'Black'), WHITE, 0)]), 0.0),
            E(sc, 0.0), E(t, 0.0, floaty=True, fper=3.5, famp=4, shine=True),
            E(ok, R(2, 9.9), sfx='tick', pulse=True), E(footer_el(), 0.3)]

OKT = [12.35, 13.45, 14.15, 14.85, 15.45]
NOT = [17.45, 18.1, 18.55, 19.25, 19.9]
def row_items(i, ok):
    els = []; col = GREEN if ok else RED; cx = 150 if ok else 630
    items = ITEMS_OK if ok else ITEMS_NO; ts = OKT if ok else NOT
    for k, ((name, fn, _), t) in enumerate(zip(items, ts)):
        L = fullbox(); y = 730 + k*140; d = ImageDraw.Draw(L)
        d.rounded_rectangle([cx-70, y-62, cx+385, y+62], radius=30, fill=(18, 30, 70, 210), outline=col, width=3)
        fn(L, cx+36, y)
        d.text((cx+128, y-24), name, font=font(36 if len(name) < 6 else (31 if len(name) < 8 else 26), 'Black'), fill=WHITE)
        (mark_tick if ok else mark_cross)(L, cx+338, y, 22)
        els.append(E(L, R(i, t), sfx='tick' if ok else 'cross'))
    return els

def s_list():
    els = [E(scene_bg(540, 950), 0.0), E(lab('3 / 4'), 0.0),
           E(text_layer([('c', 330, 'SAJDA KIS PAR', font(64, 'Black'), WHITE, 0), ('c', 420, 'DURUST HAI?', font(64, 'Black'), GOLD, 0)]), 0.0)]
    l1 = fullbox(); mark_tick(l1, 230, 590, 34); t1 = layer(); ImageDraw.Draw(t1).text((290, 562), 'DURUST', font=font(40, 'Black'), fill=(150, 236, 176))
    r1 = fullbox(); mark_cross(r1, 690, 590, 34); t2 = layer(); ImageDraw.Draw(t2).text((750, 562), 'NAHI', font=font(40, 'Black'), fill=(255, 150, 140))
    els += [E(l1, 0.1), E(t1, 0.1), E(r1, R(3, 17.0), sfx='pop'), E(t2, R(3, 17.0))]
    els += row_items(3, True) + row_items(3, False)
    els.append(E(text_layer([('c', 1395, 'ZAMEEN SE UGTI HO, KHAI YA PEHNI NA JATI HO', font(26, 'Bold'), (190, 196, 216), 0)]), R(3, 15.9)))
    tz = fullbox(); d = ImageDraw.Draw(tz); d.rounded_rectangle([110, 1432, 970, 1512], radius=40, fill=GOLDC)
    draw_center(d, 540, 1450, 'AGLA: SABSE BEHTAR TURBAH KONSI?', font(32, 'Black'), (20, 22, 40), tracking=1)
    els.append(E(tz, R(3, 16.3), sfx='pop'))
    els += [chip10('SISTANI  -  MASALA 1062'), E(footer_el(), 0.3)]
    return els

STR_Y0, STR_H = 1040, 60
def s_husain():
    base = fullbox(); d = ImageDraw.Draw(base)
    for i in range(7):
        y = STR_Y0 + i*STR_H
        d.rectangle([60, y, 1020, y+STR_H], fill=STR_COL[i]+(255,), outline=(30, 20, 30), width=2)
        for k in range(14):
            xx = 90 + (k*71 + i*37) % 880
            d.ellipse([xx, y+14 + (k*13) % 40, xx+10, y+22 + (k*13) % 40], fill=(STR_COL[i][0]+18, STR_COL[i][1]+14, STR_COL[i][2]+10))
        d.text((80, y+6), str(i+1), font=font(30, 'Black'), fill=(230, 184, 84))
    d.rectangle([60, STR_Y0-14, 1020, STR_Y0], fill=(84, 150, 84)); d.rounded_rectangle([60, STR_Y0-14, 1020, STR_Y0+7*STR_H], radius=4, outline=GOLDC, width=3)
    tb = fullbox(); turbah(tb, 540, STR_Y0-90, 240, 156)
    els = [E(scene_bg(540, 900), 0.0), E(lab('4 / 4'), 0.0),
           E(text_layer([('c', 300, 'SAB SE BEHTAR:', font(48, 'Black'), WHITE, 0), ('c', 368, 'TURBAH-E-HUSAINI', font(60, 'Black'), GOLD, 0)]), 0.0),
           E(base, 0.3), E(tb, 0.6, floaty=True, fper=3.5, famp=4, shine=True, sfx='pop'),
           E(ar_block(AR, 478, 31, WHITE, 960), R(4, 23.9)),
           E(text_layer([('c', 610, 'IMAM SADIQ A.S.  -  MAN LA YAHDURUH AL-FAQIH,', font(21, 'SemiBold'), (190, 196, 216), 0),
                         ('c', 642, 'J1, BAB 41, HADEES 2 (THAQALAYN NUMBERING)', font(21, 'SemiBold'), (190, 196, 216), 0),
                         ('c', 674, "WASA'IL AL-SHIA, BAB 16 (SECTION 5)", font(21, 'SemiBold'), (190, 196, 216), 0)]), R(4, 24.9)),
           E(text_layer([('c', 730, 'Husain a.s. ki qabr ki mitti par sajda', font(32, 'Bold'), WHITE, 0),
                         ('c', 778, 'saat zameenon tak noor pahunchata hai.', font(32, 'Bold'), GOLD, 0)]), R(4, 25.7))]
    for i in range(7):
        L = fullbox(); y = STR_Y0 + i*STR_H; ld = ImageDraw.Draw(L)
        ld.rectangle([360, y, 720, y+STR_H], fill=(250, 214, 124, 120)); ld.rectangle([470, y, 610, y+STR_H], fill=(255, 238, 180, 150))
        glow(L, 540, y+STR_H//2, 90, (255, 230, 150), 70)
        els.append(E(L, R(4, 28.65 + i*0.29), sfx='rise' if i == 0 else None))
    els += [chip10('SISTANI  -  MASALA 1069'), E(footer_el(), 0.3)]
    return els

def stuck_frames(cy, hold, K=40):
    fr = []
    for k in range(K):
        p = min(1.0, max(0.0, (k-hold)) / 9.0)
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        d.rounded_rectangle([200, cy+80, 880, cy+130], radius=20, fill=(60, 86, 150))
        head_side(L, 560, cy+10, 80)
        off = int(130*p); t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); turbah(t, 440-off, cy-16-int(off*0.45), 100, 100, halo=False); L.alpha_composite(t)
        if p > 0.05: icons3.arrow_line(L, 400, cy-90, 330-int(off*0.5), cy-150, GREEN, 9, 28)
        fr.append(L.crop((0, cy-260, W, cy+200)))
    return fr

def s_baatein():
    A0, A1, B0, B1 = 470, 950, 985, 1470; cyA, cyB = 690, 1260
    t_p2 = R(5, 35.6)
    hold = int((38.85 - 35.6) * 6)
    st = elem(None, t_p2); st['frames'] = stuck_frames(cyB, hold); st['frate'] = 6; st['fstart'] = B[5] + t_p2
    st['acx'] = W//2; st['acy'] = cyB-30
    mkA = fullbox(); mark_cross(mkA, 960, 540, 32); mkB = fullbox(); mark_tick(mkB, 975, 1068, 30)
    nb1 = fullbox(); d = ImageDraw.Draw(nb1); d.ellipse([86, 486, 146, 546], fill=GOLDC); d.text((104, 492), '1', font=font(40, 'Black'), fill=(20, 22, 40))
    nb2 = fullbox(); d = ImageDraw.Draw(nb2); d.ellipse([86, 1016, 146, 1076], fill=GOLDC); d.text((104, 1022), '2', font=font(40, 'Black'), fill=(20, 22, 40))
    return [E(scene_bg(540, 900), 0.0), E(lab('BONUS'), 0.0),
            E(text_layer([('c', 320, 'DO ZARURI BAATEIN', font(62, 'Black'), WHITE, 0)]), 0.0),
            E(panel(A0, A1, RED), R(5, 31.2), sfx='pop'), E(nb1, R(5, 31.2)),
            E(text_layer([('c', 520, 'NARM, NAM MITTI JIS PAR', font(36, 'Black'), WHITE, 0), ('c', 568, 'PESHANI NA TIKE', font(36, 'Black'), GOLD, 0)]), R(5, 31.5)),
            E(mud_scene(cyA), R(5, 32.6)),
            E(mkA, R(5, 34.3), sfx='cross', pulse=True),
            E(text_layer([('c', 895, 'SAJDA BATIL  (MASALA 1071)', font(30, 'Black'), (255, 150, 140), 0)]), R(5, 34.4)),
            E(panel(B0, B1, GREEN), t_p2, sfx='pop'), E(nb2, t_p2),
            E(text_layer([('c', 1050, 'TURBAH PESHANI SE CHIPAK JAYE', font(30, 'Black'), WHITE, 0)]), t_p2 + 0.1),
            st, E(mkB, R(5, 39.1), sfx='tick', pulse=True),
            E(text_layer([('c', 1425, 'DOOSRE SAJDE SE PEHLE HATAO (MASALA 1072)', font(26, 'Black'), (150, 236, 176), 0)]), R(5, 38.7)),
            E(footer_el(), 0.3)]

def s_qsave():
    ic = icons2.d_mosque()
    bk = fullbox(); d = ImageDraw.Draw(bk)
    d.rounded_rectangle([90, 1300, 990, 1470], radius=40, fill=(230, 184, 84)); 
    draw_center(d, 540, 1318, 'SAVE KARO', font(48, 'Black'), (20, 22, 40), tracking=6)
    draw_center(d, 540, 1385, 'SAJDA SIRF ALLAH KE LIYE, TURBAH = PAAK JAGAH', font(24, 'Black'), (20, 22, 40), tracking=1)
    return [E(chrome_s('AHKAM SEEKHO'), 0.0), E(ic, 0.0, zoom=True, floaty=True, shine=True),
            E(text_layer([('c', 1090, 'AAP TURBAH KAHAN', font(64, 'Black'), WHITE, 0), ('c', 1190, 'RAKHTE HAIN?', font(64, 'Black'), GOLD, 0)]), R(6, 39.8), sfx='pop'),
            E(bk, R(6, 41.65), sfx='tick', pulse=True)]

def s_account():
    return account_card(B[7], 2.2, 2.8)

def scenes():
    return [(B[0], B[1], s_hook()), (B[1], B[2], s_allah()), (B[2], B[3], s_intro()), (B[3], B[4], s_list()),
            (B[4], B[5], s_husain()), (B[5], B[6], s_baatein()), (B[6], B[7], s_qsave()), (B[7], B[8], s_account())]

SENT = [("Shia turbah ka sajda nahi karte! Tu phir turbah par sajda kyun?", 0, 4.2),
        ("Sajda sirf Allah ke liye hai, aur Allah ke siwa kisi ke liye sajda haram hai.", 4.2, 8.4),
        ("Turbah sirf sajde ki jagah hai.", 8.4, 10.3),
        ("Sistani ke mutabiq sajda zameen par, ya us cheez par jo zameen se ugti ho magar khai ya pehni na jati ho.", 10.3, 17.4),
        ("Gehun, jau, kapas ya carpet par sajda durust nahi.", 17.4, 20.7),
        ("Sab se behtar, Imam Husain a.s. ki turbah.", 20.7, 23.7),
        ("Imam Sadiq a.s. ne farmaya:", 23.7, 25.6),
        ("Husain a.s. ki qabr ki mitti par sajda saat zameenon tak noor pahunchata hai.", 25.6, 30.75),
        ("Do baatein:", 30.75, 31.5),
        ("Nami wali narm mitti jis par peshani na tike, sajda batil hai.", 31.5, 35.6),
        ("Aur turbah peshani se chipak jaye, to doosre sajde se pehle hata dein.", 35.6, 39.7),
        ("Aap turbah kahan rakhte hain?", 39.7, 41.0),
        ("Comment mein batao, aur save karo!", 41.0, 43.0)]
def captions():
    w = json.load(open('/tmp/ahkam10/w10.json'))['words']
    ow = json.load(open('/tmp/ahkam10/asr_outro.json'))
    words = [(s, e, x) for s, e, x in w] + [(OUTRO_T + s, OUTRO_T + e, x) for s, e, x in ow]
    sent = SENT + [("Isi tarah aur ahkam seekhne ke liye Ahkam Seekho ko follow kijiye.", OUTRO_T - 0.01, OUTRO_T + 4.2)]
    return Captions(build_captions(sent, words))

if __name__ == '__main__':
    sc = scenes()
    if len(sys.argv) > 1 and sys.argv[1] == 'sfx':
        json.dump(collect_sfx(sc), open('/tmp/ahkam10/sfx10.json', 'w')); print(collect_sfx(sc))
    elif len(sys.argv) > 1 and sys.argv[1] == 'stills':
        import os; os.makedirs('/tmp/ahkam10/st2', exist_ok=True)
        cap = captions()
        for tt in [float(x) for x in sys.argv[2:]]:
            for a, b, els in sc:
                if a <= tt < b: break
            for e in els: prep_x(e)
            bg = build_bg().convert('RGBA')
            for e in els: paste_x(bg, e, tt - a, tt)
            bg.alpha_composite(make_vignette()); cap.paint(bg, tt)
            bg.convert('RGB').save(f'/tmp/ahkam10/st2/t{tt:05.2f}.png'); print('still', tt)
    else:
        f0, f1, k = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
        run2(sc, TOTAL, f'/tmp/ahkam10/v2c{k}.mp4', f0, f1, captions=captions())
