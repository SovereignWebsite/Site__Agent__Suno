import json,subprocess,sys
v,i,cut=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
D=0.625; Dc=0.5
slots=[9]+[9.5]*14+([5.5] if v=="galo" else [9])
c=[x for x in json.load(open(f'{v}/scan.json')) if x['i']==i][0]
L=slots[i-1]+(D if i<16 else 0)+Dc
F=L/(c['keep']/24); n=round(L*24); cp=round((cut-c['head'])*F)
vf=(f"trim=start_frame={c['head']}:end_frame={c['head']+c['keep']},setpts=PTS-STARTPTS,setpts={F:.5f}*PTS,"
    "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,fps=24,scale=1080:1920:flags=lanczos,setsar=1")
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{v}/hf/{i:02d}.mp4','-an','-vf',vf,'-frames:v',str(n),'-c:v','libx264','-preset','fast','-crf','16',f'{v}/xf/long{i:02d}.mp4'],check=True)
fc=(f"[0:v]split[a][b];[a]trim=end_frame={cp},setpts=PTS-STARTPTS[A];[b]trim=start_frame={cp},setpts=PTS-STARTPTS[B];"
    f"[A][B]xfade=transition=fade:duration={Dc}:offset={cp/24-Dc:.4f}[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{v}/xf/long{i:02d}.mp4','-filter_complex',fc,'-map','[o]','-c:v','libx264','-preset','fast','-crf','16','-r','24',f'{v}/xf/{i:02d}.mp4'],check=True)
print(v,i,'F',round(F,3),'cut at',cp,'frames',subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames','-of','csv=p=0',f'{v}/xf/{i:02d}.mp4'],capture_output=True,text=True).stdout.strip())
