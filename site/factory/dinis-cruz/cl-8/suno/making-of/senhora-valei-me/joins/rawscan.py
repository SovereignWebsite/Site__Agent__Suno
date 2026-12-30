import subprocess, sys, numpy as np, json
d=sys.argv[1]; slots=json.loads(sys.argv[2])
res=[]
for i in range(1,17):
    p=f'{d}/{i:02d}.mp4'
    out=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf','scale=90:160,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(out,np.uint8).reshape(-1,160,90).astype(np.float32)
    md=np.abs(np.diff(a,axis=0)).mean(axis=(1,2)); n=len(a)
    thr=0.3
    h=0
    while h<len(md) and md[h]<thr: h+=1
    t=0
    while t<len(md) and md[-1-t]<thr: t+=1
    keep=n-h-t
    res.append(dict(i=i,n=n,head=h,tail=t,keep=keep))
    print(i,n,'head',h,'tail',t,'keep',keep,'need',slots[i-1])
json.dump(res,open(f'{d}/../scan.json','w'))
