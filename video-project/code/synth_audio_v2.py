# Ahkam v2 audio: synthesized nasheed-style music (pad + plucks + soft daf) with
# simple reverb, VO sidechain ducking, SFX from sfx json, limiter. No samples.
import json, math, struct, sys, wave
import numpy as np

SR = 44100
def read_wav(path):
    with wave.open(path, 'rb') as w:
        sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(w.getnframes())
    if sw == 2:
        x = np.frombuffer(raw, dtype='<i2').astype(np.float64) / 32768.0
    elif sw == 4:
        x = np.frombuffer(raw, dtype='<i4').astype(np.float64) / 2147483648.0
    else:
        raise SystemExit('bad sampwidth')
    if ch == 2: x = x.reshape(-1, 2).mean(axis=1)
    if sr != SR:
        xi = np.linspace(0, len(x) - 1, int(len(x) * SR / sr))
        x = np.interp(xi, np.arange(len(x)), x)
    return x

def write_wav(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype('<i2').tobytes())

def place(buf, sig, t0):
    i0 = int(t0 * SR)
    n = min(len(sig), len(buf) - i0)
    if n > 0: buf[i0:i0+n] += sig[:n]

def env_adsr(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na > 0: e[:na] = np.linspace(0, 1, na)
    if nr > 0: e[-nr:] = np.linspace(1, 0, nr)
    return e

# ---------------- music ----------------
def pad_note(freq, dur, amp=0.05):
    n = int(dur * SR); t = np.arange(n) / SR
    v = (0.55*np.sin(2*np.pi*freq*t) + 0.20*np.sin(2*np.pi*freq*2*t)
         + 0.10*np.sin(2*np.pi*freq*2.997*t) + 0.30*np.sin(2*np.pi*freq*0.5*t))
    v *= 1.0 + 0.16*np.sin(2*np.pi*4.4*t)
    return amp * env_adsr(n, min(0.9, dur/3), min(1.4, dur/3)) * v

def pluck(freq, amp=0.10, dur=1.1):
    n = int(dur * SR); t = np.arange(n) / SR
    v = (np.sin(2*np.pi*freq*t) + 0.5*np.sin(2*np.pi*freq*2.003*t)
         + 0.25*np.sin(2*np.pi*freq*3.01*t) + 0.12*np.sin(2*np.pi*freq*4.2*t))
    env = np.exp(-t * 3.2)
    return amp * env * v

def daf_dum(amp=0.16):
    n = int(0.22 * SR); t = np.arange(n) / SR
    f = 95 - 35 * t / 0.22
    v = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t*22)
    rng = np.random.default_rng(3)
    th = rng.standard_normal(n) * np.exp(-t*60) * 0.3
    return amp * (v + th)

def daf_tak(amp=0.07):
    n = int(0.09 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(5)
    v = rng.standard_normal(n)
    # crude highpass
    v = np.diff(v, prepend=0)
    return amp * np.exp(-t*55) * v

def reverb(x, wet=0.16):
    from scipy.signal import lfilter
    out = x.copy()
    for delay, fb in ((0.237, 0.42), (0.311, 0.34)):
        d = int(delay * SR)
        b = np.zeros(d + 1); b[0] = 1.0
        a = np.zeros(d + 1); a[0] = 1.0; a[d] = -fb
        y = lfilter(b, a, x)
        out = out + wet * y / (1 + fb)
    return out

def build_music(DUR, heavy_from=0.0):
    N = int(DUR * SR)
    m = np.zeros(N)
    # D-minor progression ~9.5s per chord
    CH = [146.83, 116.54, 130.81, 146.83, 116.54, 146.83]  # D3 Bb2 C3 roots
    CHORDS = [
        [146.83, 220.00, 293.66], [116.54, 174.61, 233.08],
        [130.81, 196.00, 261.63], [146.83, 220.00, 293.66],
        [116.54, 174.61, 233.08], [146.83, 220.00, 293.66],
    ]
    t0 = 0.0
    for notes in CHORDS:
        for f in notes:
            place(m, pad_note(f, 11.0, 0.045), t0)
        t0 += 9.6
    place(m, pad_note(73.42, DUR, 0.05), 0.0)  # D2 drone
    # gentle pluck arpeggio (D minor pentatonic), sparse
    scale = [293.66, 349.23, 392.00, 440.00, 523.25, 587.33]
    pat = [0, 2, 4, 3, 5, 4, 2, 1]
    t = 2.0; k = 0
    while t < DUR - 1.5:
        place(m, pluck(scale[pat[k % len(pat)]] * 0.5, 0.055), t)
        t += 1.2 if k % 4 != 3 else 2.4
        k += 1
    # soft daf from heavy_from onward, 4/4 at ~84bpm
    beat = 60 / 84
    t = heavy_from
    while t < DUR - 0.3:
        place(m, daf_dum(), t)
        place(m, daf_tak(), t + beat)
        place(m, daf_tak(0.05), t + 2*beat)
        place(m, daf_dum(0.10), t + 2.5*beat)
        place(m, daf_tak(), t + 3*beat)
        t += 4 * beat
    # global fade
    fi = np.clip(np.arange(N) / (1.2 * SR), 0, 1)
    fo = np.clip((N - np.arange(N)) / (2.4 * SR), 0, 1)
    m *= fi * fo
    return reverb(m, 0.18)

# ---------------- SFX ----------------
def s_whoosh(dur=0.5, amp=0.22):
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(7)
    env = np.sin(np.pi * t / dur) ** 2
    v = rng.standard_normal(n)
    k = int(0.012 * SR)
    v = np.convolve(v, np.ones(k)/k, mode='same')
    return amp * env * v

def s_pop(amp=0.30):
    n = int(0.14 * SR); t = np.arange(n) / SR
    f = 320 + 380 * t / 0.14
    return amp * np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t*26)

def s_tick(amp=0.22):
    n = int(0.06 * SR); t = np.arange(n) / SR
    return amp * np.sin(2*np.pi*1750*t) * np.exp(-t*70)

def s_cross(amp=0.30):
    n = int(0.20 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(11)
    th = np.sin(2*np.pi*(120 - 40*t/0.2)*t) * np.exp(-t*25)
    return amp * (th + 0.25*rng.standard_normal(n)*np.exp(-t*45))

def s_shimmer(amp=0.30):
    out = np.zeros(int(1.4 * SR))
    for dt, f in ((0.0, 880.0), (0.16, 1174.7), (0.32, 1760.0)):
        n = int(0.9 * SR); t = np.arange(n) / SR
        place(out, amp*0.4*np.exp(-t*4.5)*np.sin(2*np.pi*f*t), dt)
    return out

def s_rise(amp=0.24):
    n = int(0.55 * SR); t = np.arange(n) / SR
    f = 300 + 600 * t / 0.55
    return amp * np.sin(2*np.pi*np.cumsum(f)/SR) * np.sin(np.pi*t/0.55)**2

def s_follow(amp=0.34):
    out = np.zeros(int(1.2 * SR))
    for dt, f in ((0.0, 659.3), (0.14, 880.0), (0.30, 1318.5)):
        n = int(0.7 * SR); t = np.arange(n) / SR
        place(out, amp*0.4*np.exp(-t*5)*np.sin(2*np.pi*f*t), dt)
    return out

SFX = {'whoosh': s_whoosh, 'pop': s_pop, 'tick': s_tick, 'cross': s_cross,
       'shimmer': s_shimmer, 'rise': s_rise, 'follow': s_follow}

def build_sfx(events, DUR):
    N = int(DUR * SR); s = np.zeros(N)
    for t, kind in events:
        fn = SFX.get(kind)
        if fn: place(s, fn(), t)
    return s

# ---------------- mix ----------------
def mix(vo_path, vo_delay, outro_path, outro_at, sfx_json, DUR, out_path,
        music_heavy_from=0.0, duck_db=18.0):
    N = int(DUR * SR)
    vo = np.zeros(N)
    place(vo, read_wav(vo_path), vo_delay)
    if outro_path: place(vo, read_wav(outro_path), outro_at)
    music = build_music(DUR, music_heavy_from)
    events = json.load(open(sfx_json))
    sfx = build_sfx(events, DUR)
    # VO RMS + envelope for ducking
    vo_rms = math.sqrt(np.mean(vo**2)) + 1e-9
    env = np.abs(vo)
    k = int(0.02 * SR)
    env = np.convolve(env, np.ones(k)/k, mode='same')
    # smooth release
    rel = int(0.30 * SR)
    env = np.maximum.accumulate(env)
    env = np.convolve(env, np.ones(rel)/rel, mode='same')
    lo = 10 ** (-duck_db / 20)          # music level during speech
    hi = 0.42                           # music level in gaps (~-7.5dB vs VO)
    g = hi - (hi - lo) * np.clip(env / (0.35 * vo_rms), 0, 1)
    # scale music so its full-level RMS ~= VO RMS
    m_rms = math.sqrt(np.mean(music**2)) + 1e-9
    music = music * (vo_rms / m_rms) * g
    out = vo + music + sfx * 0.9
    peak = np.max(np.abs(out))
    if peak > 0.95: out *= 0.95 / peak
    write_wav(out_path, out)
    print('mix done', out_path, 'dur', DUR, 'vo_rms', round(vo_rms, 4),
          'peak', round(float(np.max(np.abs(out))), 3), 'sfx_events', len(events))

if __name__ == '__main__':
    which = sys.argv[1]
    if which == '10':
        mix('/tmp/ahkam10/vo10.wav', 0.05, '/tmp/ahkam10/outro.wav', 42.87,
            '/tmp/ahkam10/sfx10.json', 47.5, '/tmp/ahkam10/mix10v2.wav',
            music_heavy_from=10.4)
    elif which == '11':
        mix('/tmp/ahkam10/vo11.wav', 0.05, '/tmp/ahkam10/outro.wav', 39.47,
            '/tmp/ahkam10/sfx11.json', 43.7, '/tmp/ahkam10/mix11.wav',
            music_heavy_from=4.57)
    elif which == '03':
        mix('/tmp/ahkam10/vo03t.wav', 0.05, '/tmp/ahkam10/outro.wav', 32.6,
            '/tmp/ahkam10/sfx03.json', 37.0, '/tmp/ahkam10/mix03.wav',
            music_heavy_from=9.45)
    elif which == '05b':
        mix('/tmp/ahkam10/vo05bt.wav', 0.05, '/tmp/ahkam10/outro.wav', 35.05,
            '/tmp/ahkam10/sfx05b.json', 39.4, '/tmp/ahkam10/mix05b.wav',
            music_heavy_from=3.9)
    elif which == '06c':
        mix('/tmp/ahkam10/vo06ct.wav', 0.05, '/tmp/ahkam10/outro.wav', 29.55,
            '/tmp/ahkam10/sfx06c.json', 34.0, '/tmp/ahkam10/mix06c.wav',
            music_heavy_from=3.6)
