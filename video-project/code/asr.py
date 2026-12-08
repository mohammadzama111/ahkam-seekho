import sys, json
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[2] if len(sys.argv)>2 else 'small', device='cpu', compute_type='int8')
segs, info = m.transcribe(sys.argv[1], language='ur', word_timestamps=True, vad_filter=False, beam_size=5)
out=[]
for s in segs:
    for w in s.words: out.append((round(w.start,2), round(w.end,2), w.word))
print(json.dumps(out, ensure_ascii=False))
