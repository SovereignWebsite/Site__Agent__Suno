import sys, mido
m = mido.MidiFile(sys.argv[1]); tpb = m.ticks_per_beat; q = tpb // 4  # 1/16 note
ons = {}; act = {}; t = 0
for msg in m.tracks[1]:
    t += msg.time
    if msg.type == 'note_on' and msg.velocity > 0: act[msg.note] = t
    elif msg.type in ('note_off', 'note_on') and msg.note in act:
        s = act.pop(msg.note); d = t - s
        if d < q * 0.75: continue            # drop grace notes
        k = round(s / q); L = max(1, round(d / q))
        if k not in ons or msg.note > ons[k][0]: ons[k] = (msg.note, L)
ons = {k + 4: v for k, v in ons.items()}
ks = sorted(ons); seq = []
for i, k in enumerate(ks):
    n, L = ons[k]; nxt = ks[i+1] if i+1 < len(ks) else k + L
    seq.append((k, n, min(L, nxt - k)))
names = ['C','^C','D','^D','E','F','^F','G','^G','A','^A','B']
def p(n):
    o = n // 12 - 1; s = names[n % 12]; b = s[-1]; acc = s[:-1]
    if o >= 5: return acc + b.lower() + "'" * (o - 5)
    return acc + b + ',' * (4 - o)
BAR = 8; end = max(k + L for k, _, L in seq); nb = -(-end // BAR)
bars = [[] for _ in range(nb)]; cur = 0
ev = []  # (start, len, pitch or None)
for k, n, L in seq:
    if k > cur: ev.append((cur, k - cur, None))
    ev.append((k, L, n)); cur = k + L
if cur < nb * BAR: ev.append((cur, nb * BAR - cur, None))
for s, L, n in ev:                      # split across barlines with ties
    while L > 0:
        b = s // BAR; room = (b + 1) * BAR - s; l = min(L, room)
        bars[b].append((l, n, L > l)); s += l; L -= l
def tok(l, n, tie):
    if n is None: return 'z' + (str(l) if l > 1 else '')
    return p(n) + (str(l) if l > 1 else '') + ('-' if tie else '')
txt = ['|'.join(''.join(tok(*e) for e in b) for b in bars[i:i+1]) for i in range(nb)]
print(nb, 'bars', file=sys.stderr)
secs = ['intro','verse','chorus','verse','chorus','bridge','verse','chorus','outro']
size = -(-nb // len(secs)); out = ['X:1','T:Rondo alla Turca','M:2/4','L:1/16','Q:1/4=%s' % sys.argv[2],
 'V: Ins clef=treble name="Ins Melody" snm="Inst."','K:Am']
for i, name in enumerate(secs):
    chunk = txt[i*size:(i+1)*size]
    if not chunk: break
    out += ['%% %s' % name, 'V: Ins', '|'.join(chunk) + '|']
print('\n'.join(out))
