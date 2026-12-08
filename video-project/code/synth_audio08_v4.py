# Synthesized audio: nasheed-style pad + SFX (all generated, no samples)
import math, struct, wave, random

SR = 44100
DUR = 66.1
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
    (0.0,  [146.83, 220.00, 293.66]),   # D3 A3 D4
    (10.0, [116.54, 174.61, 233.08]),   # Bb2 F3 Bb3
    (20.2, [130.81, 196.00, 261.63]),   # C3 G3 C4  (passing)
    (29.8, [146.83, 220.00, 293.66]),
    (39.6, [116.54, 174.61, 233.08]),
    (49.0, [146.83, 220.00, 293.66]),
    (58.6, [116.54, 174.61, 233.08]),
]
for t0, notes in CHORDS:
    for f in notes:
        add_note(music, f, t0, t0 + 11.0, 0.045)
# low root drone
add_note(music, 73.42, 0.0, 66.1, 0.05)   # D2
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

write_wav('/tmp/ahkam08/music_v4.wav', music)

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
for t in (3.1, 8.15, 12.25, 18.40, 25.90, 31.08, 35.68, 42.40, 47.28, 56.58, 61.08):
    ding(t)
chime(61.13)
write_wav('/tmp/ahkam08/sfx_v4.wav', sfx)
print('audio synth done')
