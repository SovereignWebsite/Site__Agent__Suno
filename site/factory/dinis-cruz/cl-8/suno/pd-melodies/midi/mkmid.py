import mido,sys,json
N={'C':0,'C#':1,'Db':1,'D':2,'D#':3,'Eb':3,'E':4,'F':5,'F#':6,'Gb':6,'G':7,'G#':8,'Ab':8,'A':9,'A#':10,'Bb':10,'B':11}
def p(s):
    if s=='r': return None
    name,o=s[:-1],int(s[-1]); return 12*(o+1)+N[name]
def write(path,notes,bpm,prog=0):
    m=mido.MidiFile(ticks_per_beat=480); t=mido.MidiTrack(); m.tracks.append(t)
    t.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)))
    t.append(mido.Message('program_change',program=prog,time=0))
    rest=0
    for s,b in notes:
        d=int(b*480); n=p(s)
        if n is None: rest+=d; continue
        t.append(mido.Message('note_on',note=n,velocity=90,time=rest)); t.append(mido.Message('note_off',note=n,velocity=0,time=d)); rest=0
    m.save(path)
S=lambda txt:[(x.split(':')[0],float(x.split(':')[1])) for x in txt.split()]
tunes={
'ode':(100,S("F#4:1 F#4:1 G4:1 A4:1 A4:1 G4:1 F#4:1 E4:1 D4:1 D4:1 E4:1 F#4:1 F#4:1.5 E4:0.5 E4:2 F#4:1 F#4:1 G4:1 A4:1 A4:1 G4:1 F#4:1 E4:1 D4:1 D4:1 E4:1 F#4:1 E4:1.5 D4:0.5 D4:2")),
'largo':(54,S("F4:1.5 Ab4:0.5 Ab4:2 F4:1.5 Eb4:0.5 Db4:2 Eb4:1.5 F4:0.5 Ab4:1.5 F4:0.5 Eb4:4 F4:1.5 Ab4:0.5 Ab4:2 F4:1.5 Eb4:0.5 Db4:2 Eb4:1.5 F4:0.5 Eb4:1.5 Db4:0.5 Db4:4")),
'canon':(66,S("F#5:2 E5:2 D5:2 C#5:2 B4:2 A4:2 B4:2 C#5:2 D5:1 C#5:1 B4:1 A4:1 G4:1 F#4:1 G4:1 E4:1")),
'nacht':(120,S("G4:1.5 D4:0.5 G4:1.5 D4:0.5 G4:0.5 D4:0.5 G4:0.5 B4:0.5 D5:2 C5:1.5 A4:0.5 C5:1.5 A4:0.5 C5:0.5 A4:0.5 F#4:0.5 A4:0.5 D4:2")),
}
if __name__=="__main__":
    for k,(bpm,n) in tunes.items(): write(f"{k}.mid",n,bpm,prog=int(sys.argv[1]) if len(sys.argv)>1 else 0)


