import json, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
v=sys.argv[1]                     # galo | nazare
D=0.625                           # dissolve length, 15 frames
slots=[9]+[9.5]*14+([5.5] if v=="galo" else [9])
scan=json.load(open(f'{v}/scan.json'))
os.makedirs(f'{v}/xf',exist_ok=True)
def job(c):
    i=c['i']; L=slots[i-1]+(D if i<16 else 0)
    k=c['keep']; F=L/(k/24)
    vf=f"trim=start_frame={c['head']}:end_frame={c['head']+k},setpts=PTS-STARTPTS,setpts={F:.5f}*PTS"
    if F>1.04: vf+=",minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
    vf+=",fps=24,scale=1080:1920:flags=lanczos,setsar=1"
    n=round(L*24)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{v}/hf/{i:02d}.mp4','-an','-vf',vf,'-frames:v',str(n),'-c:v','libx264','-preset','fast','-crf','16',f'{v}/xf/{i:02d}.mp4'],check=True)
    return i,F,n
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(job,scan): print(v,'clip',r,flush=True)
# dissolve chain, joins kept at the same times as before
ins=[]; 
for i in range(1,17): ins+=['-i',f'{v}/xf/{i:02d}.mp4']
fc=[]; prev='[0:v]'; S=0
for k in range(1,16):
    S+=slots[k-1]
    out=f'[x{k}]'
    fc.append(f'{prev}[{k}:v]xfade=transition=fade:duration={D}:offset={S}{out}')
    prev=out
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map',prev,'-c:v','libx264','-preset','fast','-crf','16','-r','24',f'{v}/xf-raw.mp4'],check=True)
print(v,'raw done',flush=True)
