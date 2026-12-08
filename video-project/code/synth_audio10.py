# Synthesized audio: nasheed-style pad + SFX (all generated, no samples)
import math, struct, wave, random

SR = 44100
DUR = 50.6
N = int(SR * DUR)

def adsr_env(i, total, a, r):
    t = i / SR
    if t < a: return t / a
    if i > total - int(r * SR): return max(0.0, (total - i) / (r * SR))
    return 1.0

def add_note(buf, freq, t0, t1, amp, kind='pad'):
    i0, i1 = int(t0 * SR), min(N, int(t1 * SR))
    n = i1 - i0
    if n <= 0: return
    for i in range(n):
        t = i / SR
        if kind == 'pad':
            v = (math.sin(2*math.pi*freq*t) * 0.55
                 + math.sin(2*math.pi*freq*2.0*t) * 0.20
                 + math.sin(2*math.pi*freq*2.997*t) * 0.10
                 + math.sin(2*math.pi*freq*0.5*t) * 0.30)
            # slow vibrato for vocal-ish pad
            v *= 1.0 + 0.18 * math.sin(2*math.pi*4.6*t)
            env = adsr_env(i, n, min(0.9, n/SR/3), min(1.2, n/SR/3))
        buf[i0+i] += amp * env * v

music = [0.0] * N
# D-minor-ish progression, 4 bars of ~9.6s: Dm - Bb - F - A(sus)
CHORDS = [
    (0.0,  [146.83, 220.00, 293.66]),
    (9.75, [116.54, 174.61, 233.08]),
    (20.0, [130.81, 196.00, 261.63]),
    (28.0, [146.83, 220.00, 293.66]),
    (36.3, [116.54, 174.61, 233.08]),
    (44.0, [146.83, 220.00, 293.66]),
]
for t0, notes in CHORDS:
    for f in notes:
        add_note(music, f, t0, t0 + 11.0, 0.045)
# low root drone
add_note(music, 73.42, 0.0, 50.6, 0.05)   # D2
# fade in/out
for i in range(N):
    t = i / SR
    fi = min(1.0, t / 1.2)
    fo = min(1.0, (DUR - t) / 2.6)
    music[i] *= fi * fo

def write_wav(path, buf):
    mx = max(1e-6, max(abs(x) for x in buf))
    with wave.open(path, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b''.join(struct.pack('<h', int(max(-1, min(1, x/mx*0.89)) * 32767)) for x in buf))

write_wav('/tmp/ahkam10/music.wav', music)

# ---- SFX ----
sfx = [0.0] * N
def ding(t0, f0=740.0, f1=520.0, dur=0.35, amp=0.35):
    i0 = int(t0 * SR)
    for i in range(int(dur * SR)):
        t = i / SR
        f = f0 + (f1 - f0) * (t / dur)
        env = math.exp(-t * 9.0)
        v = math.sin(2*math.pi*f*t) + 0.4*math.sin(2*math.pi*f*2.0*t)
        if i0+i < N: sfx[i0+i] += amp * env * v

def whoosh(t0, dur=0.55, amp=0.30):
    rnd = random.Random(7)
    i0 = int(t0 * SR)
    for i in range(int(dur * SR)):
        t = i / SR
        p = t / dur
        env = math.sin(math.pi * p) ** 2
        v = (rnd.uniform(-1, 1)) * env
        if i0+i < N: sfx[i0+i] += amp * v

def chime(t0, amp=0.4):
    for k, (dt, f) in enumerate([(0.0, 880.0), (0.18, 1174.7), (0.36, 1760.0)]):
        i0 = int((t0+dt) * SR)
        for i in range(int(0.9 * SR)):
            t = i / SR
            env = math.exp(-t * 4.5)
            if i0+i < N: sfx[i0+i] += amp * 0.33 * env * math.sin(2*math.pi*f*t)

whoosh(0.05)
for t in (2.5, 4.75, 9.8, 13.7, 15.1, 16.0, 16.9, 17.6, 21.1, 21.7, 22.45, 23.1, 23.75, 24.65, 29.1, 36.35, 42.3, 44.9):
    ding(t, amp=0.28)
whoosh(24.6, 0.5, 0.22); whoosh(36.3, 0.5, 0.22); whoosh(9.75, 0.5, 0.22)
for i in range(7): ding(33.75 + i*0.3, 500 + i*70, 560 + i*70, 0.3, 0.2)
chime(46.65)
write_wav('/tmp/ahkam10/sfx.wav', sfx)
print('audio synth done')
