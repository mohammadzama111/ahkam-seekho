import sys, json, subprocess, re, wave, struct
# usage: votrim.py in.wav asr.json out.wav out_words.json tempo gap minsil
inp, asrj, outw, outj, tempo, gap, minsil = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])
r = subprocess.run(['ffmpeg','-v','info','-i',inp,'-af',f'silencedetect=noise=-38dB:d={minsil}','-f','null','-'],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', r)]
en = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', r)]
dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',inp],capture_output=True,text=True).stdout)
sil = [(s, e) for s, e in zip(st, en) if s > 0.3]
keep = gap/2
pieces = []; pos = 0.0
for s, e in sil:
    pieces.append((pos, s + keep)); pos = e - keep
pieces.append((pos, dur))
# build with ffmpeg: atrim pieces, concat, then atempo
fc = ''.join(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[p{i}];' for i, (a, b) in enumerate(pieces))
fc += ''.join(f'[p{i}]' for i in range(len(pieces))) + f'concat=n={len(pieces)}:v=0:a=1,atempo={tempo}[o]'
subprocess.run(['ffmpeg','-y','-v','error','-i',inp,'-filter_complex',fc,'-map','[o]',outw],check=True)
# mapping
offs = []; t = 0.0
for a, b in pieces:
    offs.append((a, b, t)); t += (b - a)
def m(x):
    for a, b, o in offs:
        if a <= x <= b: return (o + x - a) / tempo
    # in cut region: snap to next piece start
    for a, b, o in offs:
        if x < a: return o / tempo
    return t / tempo
words = json.load(open(asrj))
out = [(round(m(s),2), round(m(e),2), w.strip()) for s, e, w in words]
json.dump({'words': out, 'dur': t / tempo}, open(outj, 'w'), ensure_ascii=False)
print('new dur', t / tempo, 'old', dur, 'pieces', len(pieces))
