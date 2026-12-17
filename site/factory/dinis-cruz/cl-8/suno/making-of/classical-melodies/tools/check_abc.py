import re, sys, mido
src = open(sys.argv[1]).read()
hdr = {}; body = []
for ln in src.splitlines():
    if re.match(r'^[A-Z]:', ln) and not ln.startswith('V:'):
        hdr[ln[0]] = ln[2:].strip()
    elif ln.startswith('V:') or ln.startswith('%') or not ln.strip():
        continue
    else:
        body.append(ln)
L = int(hdr['L'].split('/')[1]); per_bar = L  # 4/4 -> L units per bar
assert hdr['K'] == 'Dm'
music = ' '.join(body)
assert '|]' not in music and ':' not in music
bars = [b for b in music.split('|') if b.strip()]
ALLOWED = {1,2,3,4,6,8,12,16,24,32,48}
KEY = {'B': -1}  # D minor: B flat
base = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
tok = re.compile(r"(\^|_|=)?([A-Ga-gzZ])([,']*)(\d*)(-?)")
events = []; errs = []; t = 0
for i, b in enumerate(bars, 1):
    s = b.replace(' ', '')
    pos = 0; tot = 0
    while pos < len(s):
        m = tok.match(s, pos)
        if not m: errs.append(f'bar {i}: cannot parse at {s[pos:]}'); break
        acc, n, octs, ln, tie = m.groups(); pos = m.end()
        if n == 'Z':
            d = per_bar
        else:
            d = int(ln) if ln else 1
            if d not in ALLOWED: errs.append(f'bar {i}: length {d} not allowed')
        tot += d
        if n in 'zZ':
            events.append((t, d, None, False))
        else:
            p = base[n.upper()] + (60 if n.isupper() else 72)
            p += 12 * octs.count("'") - 12 * octs.count(',')
            if acc == '^': p += 1
            elif acc == '_': p -= 1
            elif acc == '=': pass
            else: p += KEY.get(n.upper(), 0)
            events.append((t, d, p, tie == '-'))
        t += d
    if tot != per_bar: errs.append(f'bar {i}: {tot} units, expected {per_bar}')
print('bars:', len(bars)); print('errors:', errs or 'none')
# merge ties
notes = []
for st, d, p, tie in events:
    if p is None: continue
    if notes and notes[-1][3] and notes[-1][2] == p and notes[-1][0] + notes[-1][1] == st:
        a = notes[-1]; notes[-1] = (a[0], a[1] + d, p, tie)
    else: notes.append((st, d, p, tie))
print('notes:', len(notes), 'range', min(n[2] for n in notes), max(n[2] for n in notes))
# MIDI
tpq = 480; unit = tpq * 4 // L
mf = mido.MidiFile(ticks_per_beat=tpq); tr = mido.MidiTrack(); mf.tracks.append(tr)
bpm = int(hdr['Q'].split('=')[1]); tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(bpm)))
tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4))
tr.append(mido.Message('program_change', program=0))
evs = []
for st, d, p, _ in notes:
    evs.append((st * unit, 1, p)); evs.append(((st + d) * unit, 0, p))
evs.sort(); last = 0
for tk, on, p in evs:
    tr.append(mido.Message('note_on' if on else 'note_off', note=p, velocity=90 if on else 0, time=tk - last)); last = tk
tr.append(mido.MetaMessage('end_of_track', time=t*unit - last if t*unit > last else 0))
mf.save(sys.argv[2])
names = ['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']
if len(sys.argv) > 3:
    # per-bar pitch dump
    bar_notes = {}
    for st, d, p, _ in notes:
        bar_notes.setdefault(st // L + 1, []).append(f'{names[p%12]}{p//12-1}/{d}')
    for k in sorted(bar_notes): print(k, ' '.join(bar_notes[k]))
