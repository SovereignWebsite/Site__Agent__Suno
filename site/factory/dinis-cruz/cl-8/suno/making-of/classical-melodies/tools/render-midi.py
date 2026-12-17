# Render a MIDI file to mp3 with plain additive synthesis (no samples, no recordings).
# A rewritten version of the method used on 17 Dec; the one-off code was not kept.
# Usage: python3 render-midi.py in.mid out.mp3   (needs mido, numpy, ffmpeg)
import sys, subprocess, wave, numpy as np, mido
SR = 44100
mid = mido.MidiFile(sys.argv[1])
notes, on, t = [], {}, 0.0
for msg in mid:                      # iterating a MidiFile gives times in seconds
    t += msg.time
    if msg.type == 'note_on' and msg.velocity > 0:
        on[(msg.channel, msg.note)] = (t, msg.velocity)
    elif msg.type in ('note_off', 'note_on') and (msg.channel, msg.note) in on:
        s, v = on.pop((msg.channel, msg.note)); notes.append((s, t, msg.note, v))
out = np.zeros(int((t + 1.5) * SR))
for s, e, n, v in notes:
    f = 440 * 2 ** ((n - 69) / 12); d = max(e - s, 0.05) + 0.3
    x = np.arange(int(d * SR)) / SR
    tone = sum(np.sin(2 * np.pi * f * k * x) / k ** 1.5 for k in range(1, 6))
    env = np.minimum(1, x / 0.01) * np.exp(-3 * x)
    i = int(s * SR); out[i:i + len(x)] += tone * env * v / 127
out = (out / np.abs(out).max() * 0.8 * 32767).astype(np.int16)
w = sys.argv[2] + '.wav'
with wave.open(w, 'wb') as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(out.tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', w, '-codec:a', 'libmp3lame', '-q:a', '2', sys.argv[2]], check=True)
