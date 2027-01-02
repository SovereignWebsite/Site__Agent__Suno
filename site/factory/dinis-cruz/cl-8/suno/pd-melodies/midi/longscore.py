import mido,sys
sys.path.insert(0,'/tmp/claude-0/s/652277695249/scratchpad')
def lines(f,mt,bt,b0,b1):
    m=mido.MidiFile(f); tpb=m.ticks_per_beat; out=[]
    for ti,pick in ((mt,max),(bt,min)):
        tick=0; on={}; notes=[]
        for msg in m.tracks[ti]:
            tick+=msg.time; b=tick/tpb
            if msg.type=='note_on' and msg.velocity>0: on.setdefault(msg.note,[]).append(b)
            elif msg.type in('note_off','note_on') and on.get(msg.note):
                s=on[msg.note].pop(0); notes.append((s,b,msg.note))
        by={}
        for s,e,n in notes:
            if b0<=s<b1: by.setdefault(round(s,3),[]).append((n,e))
        mono=[]
        for s in sorted(by):
            n,e=pick(by[s]); mono.append((s-b0,min(e,b1)-b0,n))
        # cut overlaps
        for i in range(len(mono)-1):
            if mono[i][1]>mono[i+1][0]: mono[i]=(mono[i][0],mono[i+1][0],mono[i][2])
        out.append(mono)
    return out
def write(path,tracks,bpm,progs=(24,32)):
    m=mido.MidiFile(ticks_per_beat=480)
    for k,(notes,prog) in enumerate(zip(tracks,progs)):
        t=mido.MidiTrack(); m.tracks.append(t)
        if k==0: t.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)))
        t.append(mido.Message('program_change',program=prog,channel=k,time=0))
        ev=[]
        for s,e,n in notes:
            ev.append((int(s*480),1,n)); ev.append((int(e*480),0,n))
        ev.sort(); last=0
        for tk,kind,n in ev:
            t.append(mido.Message('note_on' if kind else 'note_off',note=n,velocity=90 if kind else 0,channel=k,time=tk-last)); last=tk
    m.save(path)
