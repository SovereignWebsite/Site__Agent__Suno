import subprocess, sys, numpy as np, os
d=sys.argv[1]
def frames(path):
    out=subprocess.run(['ffmpeg','-v','error','-i',path,'-vf','scale=135:240,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(out,np.uint8).reshape(-1,240,135).astype(np.float32); return a
clips=[frames(f'{d}/{i:02d}.mp4') for i in range(1,17)]
t=0
for i,c in enumerate(clips):
    n=len(c); t+=n/24
    md=np.abs(np.diff(c,axis=0)).mean(axis=(1,2))
    # frozen frames at the end: count trailing frames with motion < 0.3
    tail=0
    for v in md[::-1]:
        if v<0.35: tail+=1
        else: break
    head=0
    for v in md:
        if v<0.35: head+=1
        else: break
    j = np.abs(c[-1]-clips[i+1][0]).mean() if i<15 else 0
    typ=np.median(md)
    print(f'clip {i+1:2d} ends {t:6.2f}s  motion med {typ:4.2f}  frozen head {head:2d}f tail {tail:2d}f  jump to next {j:5.2f}')
