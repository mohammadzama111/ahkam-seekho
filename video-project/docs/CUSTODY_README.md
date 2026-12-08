Ahkam Seekho pipeline custody (Dec 4 2026)
- *.py: engine, render, render2, icons2, icons3 (person() has the clean face, no headband), cover.py (make_cover, clean_face, clean_drop; run: python3 cover.py [tag]), vid01s2/vid02s2/vid04a/vid08s2/vid09s2 scene scripts, synth_audio*.py.
- Scene scripts write to /tmp/ahkamNN/ and read stems/VO from there. Put the flac stems (audio zip) back as wav in the matching /tmp/ahkamNN dir (ahkam01s2, ahkam02s2, ahkam04a, ahkam08, ahkam09) and VO from vo zip as /downloads/speech-*.wav.
- Render: python3 vidNN.py (60-240s, run detached/poll), mux: ffmpeg -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest OUT.mp4
- Audio recipe: VO adelay=150, music gain=(VO RMS-18-music RMS) dB, sfx -13 dB, amix normalize=0, alimiter 0.95.
- PNGs: covers 01,02,04A,08,09 (1080x1920).
- BUILD_NOTES.md: per-video notes (last one copied wins; per-video notes are also inside each sources zip).
