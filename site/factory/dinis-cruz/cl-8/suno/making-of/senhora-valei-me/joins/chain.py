import subprocess,sys
v=sys.argv[1]; D=0.625
slots=[9]+[9.5]*14+([5.5] if v=="galo" else [9])
ins=[]
for i in range(1,17): ins+=['-i',f'{v}/xf/{i:02d}.mp4']
fc=[];prev='[0:v]';S=0
for k in range(1,16):
    S+=slots[k-1]; fc.append(f'{prev}[{k}:v]xfade=transition=fade:duration={D}:offset={S}[x{k}]'); prev=f'[x{k}]'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map',prev,'-c:v','libx264','-preset','fast','-crf','16','-r','24',f'{v}/xf-raw.mp4'],check=True)
