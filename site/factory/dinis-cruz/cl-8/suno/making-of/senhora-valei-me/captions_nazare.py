#!/usr/bin/env python3
"""Portrait captions for the Senhora, Valei-me (Nazare) film. VARIANT=suno|higgsfield selects the credit line."""
import os
from PIL import Image
OUT = os.environ.get("OUT", "./"); VAR = os.environ.get("VARIANT", "suno")
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"
L = [  # text, start, end, English
("Catorze de setembro,",14.76,17.86,"The fourteenth of September,"),
("Mil cento e oitenta e dois,",19.04,22.01,"eleven hundred and eighty-two,"),
("Nasce o dia em nevoeiro;",23.73,26.53,"the day dawns in fog;"),
("Conta a lenda o que foi depois.",26.59,30.34,"the legend tells what came next."),
("D. Fuas Roupinho caçava",32.07,35.22,"Dom Fuas Roupinho was hunting"),
("Perto da costa, a cavalo;",36.31,39.20,"near the coast, on horseback;"),
("Viu um veado no nevoeiro",40.33,43.47,"he saw a deer in the fog"),
("E correu a persegui-lo.",44.40,47.53,"and rode to chase it."),
("O veado fugia à frente",49.12,52.22,"The deer fled ahead"),
("E o nevoeiro a cegar;",53.20,55.81,"and the fog was blinding;"),
("Quando deu conta, estava",57.72,60.60,"when he realised, he was"),
("Na falésia, sobre o mar.",60.66,63.96,"on the cliff, above the sea."),
("Mais de cem metros de queda",65.86,69.50,"More than a hundred metres' fall"),
("E o vazio à sua frente;",69.60,72.72,"and the void before him;"),
("Chamou a Senhora da gruta,",73.89,76.76,"he called on the Lady of the grotto,"),
("Que estava ali, mesmo rente.",77.25,81.08,"who was there, right beside."),
("«Senhora, valei-me!»",82.04,85.48,"“Lady, help me!”"),
("Gritou à beira do mar;",86.40,89.11,"he cried at the edge of the sea;"),
("No Sítio da Nazaré",90.27,93.13,"at the Sítio of Nazaré"),
("O cavalo soube parar.",93.86,97.09,"the horse knew to stop."),
("O cavalo estacou na rocha,",98.87,101.58,"The horse stopped dead on the rock,"),
("Fincou as patas no penedo;",102.27,105.44,"dug its hooves into the crag;"),
("Por cima do vazio, parado,",106.69,109.93,"still, above the void,"),
("E o homem salvo do medo.",109.98,113.48,"and the man saved from his fear."),
("Desceu à gruta a rezar",114.69,117.69,"He went down to the grotto to pray"),
("Para o milagre agradecer;",118.33,121.29,"to give thanks for the miracle;"),
("Sobre a gruta, uma capela",122.47,125.73,"over the grotto, a chapel"),
("Mandou depois fazer.",126.72,129.45,"he then had built."),
("«Senhora, valei-me!»",130.90,134.22,"“Lady, help me!”"),
("Gritou à beira do mar;",135.15,137.81,"he cried at the edge of the sea;"),
("No Sítio da Nazaré",139.03,141.88,"at the Sítio of Nazaré"),
("O cavalo soube parar.",142.58,145.70,"the horse knew to stop."),
]
GOLD="&H004EC1F2"; CREAM="&H20E8F0F6"; HALO="&H50140C08"; SHADOW="&H80140C08"
head=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: PT,Cormorant Garamond SemiBold,72,{GOLD},{CREAM},{HALO},{SHADOW},0,0,0,0,100,100,0.5,0,1,3,2,2,60,60,0,1
Style: EN,Cormorant Garamond Medium,46,&H10E6EEF2,&H10E6EEF2,{HALO},{SHADOW},0,1,0,0,100,100,0.5,0,1,2.5,1.5,8,90,90,0,1
Style: Title,Cormorant Garamond Medium,120,&H00F2EEE6,&H00F2EEE6,{HALO},{SHADOW},0,0,0,0,100,100,1,0,1,3,3,5,60,60,0,1
Style: Kicker,Inter Medium,30,&H004EC1F2,&H004EC1F2,{HALO},{SHADOW},0,0,0,0,100,100,5,0,1,2,1.5,5,60,60,0,1
Style: Body,Cormorant Garamond Medium,54,&H00F2EEE6,&H00F2EEE6,{HALO},{SHADOW},0,1,0,0,100,100,0.5,0,1,2.5,2,5,90,90,0,1
Style: Small,Inter,32,&H10F2EEE6,&H10F2EEE6,{HALO},{SHADOW},0,0,0,0,100,100,3,0,1,2,1.5,5,60,60,0,1
Style: Box,Inter,10,&H000C0806,&H000C0806,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]
def add(a,b,st,t,layer=1): ev.append(f"Dialogue: {layer},{ts(a)},{ts(b)},{st},,0,0,0,,{t}")
BOX=r"{\p1}m 0 0 l 1080 0 l 1080 1920 l 0 1920{\p0}"
add(0.0,14.3,"Box",r"{\alpha&H50&\fad(900,900)\pos(0,0)}"+BOX,0)
add(0.6,14.0,"Kicker",r"{\fad(900,700)\blur2\pos(540,620)}A LEGEND OF THE\NPORTUGUESE COAST")
add(1.0,14.0,"Title",r"{\fad(1200,700)\blur2\pos(540,780)}Senhora,\NValei-me")
add(1.8,14.0,"Small",r"{\fad(1000,700)\blur2\pos(540,950)\c&H004EC1F2&}Lady, help me  ·  Nazaré, 1182")
add(3.0,8.4,"Body",r"{\fad(900,500)\blur2\pos(540,1180)}In the fog of 1182, the legend tells, a knight chasing a deer rode to the edge of the cliff at Nazaré.")
add(8.7,14.0,"Body",r"{\fad(600,700)\blur2\pos(540,1180)}He called on the Virgin of the grotto, and his horse stopped on the rock above the sea.")
for i,(t,a,b,en) in enumerate(L):
    nxt=L[i+1][1] if i+1<len(L) else None
    show=a-0.45; hide=min(nxt-0.12,b+1.4) if nxt else b+1.6
    ws=t.split(); n=sum(len(w) for w in ws); dur=b-a
    k=[r"{\an2\pos(540,1650)\blur3\fad(250,250)\k%d}"%round((a-show)*100)]
    for w in ws: k.append(r"{\kf%d}%s "%(max(1,round(dur*len(w)/n*100)),w))
    add(show,hide,"PT","".join(k).rstrip())
    add(show,hide,"EN",r"{\an8\pos(540,1672)\blur2\fad(250,250)}"+en)
E=157.0
credit = "Song, images and animation\\Nmade with Suno" if VAR=="suno" else "Song and images made with Suno\\NAnimation made with Higgsfield"
add(148.6,E,"Box",r"{\alpha&H40&\fad(1200,0)\pos(0,0)}"+BOX,0)
add(149.0,E,"Title",r"{\fad(1200,0)\blur2\pos(540,640)\fs104}Senhora,\NValei-me")
add(149.5,E,"Kicker",r"{\fad(1000,0)\blur2\pos(540,830)}THE LEGEND OF NAZARÉ  ·  PORTUGAL")
add(150.3,E,"Body",r"{\fad(900,0)\blur2\pos(540,1000)\i0}"+credit)
add(150.9,E,"Body",r"{\fad(900,0)\blur2\pos(540,1150)\i0}Lyric, storyboard and edit\Nby Claude")
add(151.5,E,"Body",r"{\fad(900,0)\blur2\pos(540,1290)\i0}Produced by Dinis Cruz")
add(152.1,E,"Small",r"{\fad(900,0)\blur2\pos(540,1440)}AI-GENERATED  ·  2026\NPORTUGAL BY REGION")
open(OUT+f"nazare-{VAR}.ass","w",encoding="utf-8").write(head+"\n".join(ev)+"\n")
W,H=1080,720; g=Image.new("RGBA",(W,H)); px=g.load()
for y in range(H):
    al=int(225*min(1,(y/(H-1))*1.25)**1.4)
    for x in range(W): px[x,y]=(10,14,38,al)
g.save(OUT+"gradient-portrait.png"); print(len(ev),"events")
