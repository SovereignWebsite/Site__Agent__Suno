#!/usr/bin/env python3
"""Portrait captions for the O Galo de Barcelos film. VARIANT=suno|higgsfield selects the credit line."""
import os
from PIL import Image
OUT = os.environ.get("OUT", "./"); VAR = os.environ.get("VARIANT", "suno")
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"
L = [  # text, start, end, English
("Conta a lenda de Barcelos",16.34,19.14,"The legend of Barcelos tells"),
("Que houve um crime por lá,",20.63,22.54,"that a crime was done there,"),
("E ninguém sabia quem",24.81,26.97,"and no one knew who"),
("O tinha feito, até já.",27.73,30.25,"had done it, till then."),
("Passava um galego a pé,",32.38,34.39,"A Galician was passing on foot,"),
("A caminho de Santiago,",35.66,38.47,"on the way to Santiago,"),
("Por promessa que fizera;",39.59,41.92,"for a promise he had made;"),
("E foi dele o mau bocado.",43.29,45.80,"and the bad turn fell on him."),
("Jurou que estava inocente,",48.05,50.08,"He swore he was innocent,"),
("Mas condenaram-no à forca;",51.81,53.99,"but they sentenced him to hang;"),
("Pediu para ver o juiz,",55.71,58.04,"he asked to see the judge,"),
("Que a verdade não se torça.",58.72,61.55,"so the truth would not be twisted."),
("O juiz estava à mesa,",63.46,65.56,"The judge was at table,"),
("A jantar com os amigos;",66.93,69.20,"dining with his friends;"),
("Havia um galo assado",70.87,73.09,"there was a roast rooster"),
("Entre os pratos e os vinhos.",74.11,76.61,"among the dishes and the wines."),
("Canta, galo de Barcelos,",78.03,80.80,"Crow, rooster of Barcelos,"),
("Canta quando for a hora;",82.04,84.72,"crow when the hour comes;"),
("Tão certo como estar inocente,",85.89,89.07,"as sure as being innocent,"),
("O galo canta agora.",90.25,92.75,"the rooster crows now."),
("Disse o galego, apontando:",96.83,98.81,"The Galician said, pointing:"),
("«Tão certo eu estar inocente",99.87,102.58,"“As sure as I am innocent"),
("Como este galo cantar",104.47,106.62,"is this rooster crowing"),
("Quando eu for à forca, à frente.»",107.04,110.31,"when I go to the gallows.”"),
("O juiz afastou o prato,",111.94,114.23,"The judge pushed his plate away,"),
("Não comeu, mas não ligou;",115.45,118.01,"did not eat, but paid no heed;"),
("E quando o iam enforcar",119.21,121.90,"and as they were hanging him"),
("O galo assado se levantou.",122.56,125.47,"the roast rooster stood up."),
("Canta, galo de Barcelos,",127.21,130.09,"Crow, rooster of Barcelos,"),
("Canta quando for a hora;",131.16,133.81,"crow when the hour comes;"),
("Tão certo como estar inocente,",135.00,138.24,"as sure as being innocent,"),
("O galo canta agora.",139.38,141.92,"the rooster crows now."),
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
add(0.6,14.0,"Kicker",r"{\fad(900,700)\blur2\pos(540,620)}A LEGEND OF\NNORTHERN PORTUGAL")
add(1.0,14.0,"Title",r"{\fad(1200,700)\blur2\pos(540,780)}O Galo\Nde Barcelos")
add(1.8,14.0,"Small",r"{\fad(1000,700)\blur2\pos(540,950)\c&H004EC1F2&}The Rooster of Barcelos  ·  Minho")
add(3.0,8.4,"Body",r"{\fad(900,500)\blur2\pos(540,1180)}A pilgrim on his way to Santiago is accused of a crime in Barcelos and condemned to hang.")
add(8.7,14.0,"Body",r"{\fad(600,700)\blur2\pos(540,1180)}He swears his innocence by the roast rooster on the judge's table.")
for i,(t,a,b,en) in enumerate(L):
    nxt=L[i+1][1] if i+1<len(L) else None
    show=a-0.45; hide=min(nxt-0.12,b+1.4) if nxt else b+1.6
    ws=t.split(); n=sum(len(w) for w in ws); dur=b-a
    k=[r"{\an2\pos(540,1650)\blur3\fad(250,250)\k%d}"%round((a-show)*100)]
    for w in ws: k.append(r"{\kf%d}%s "%(max(1,round(dur*len(w)/n*100)),w))
    add(show,hide,"PT","".join(k).rstrip())
    add(show,hide,"EN",r"{\an8\pos(540,1672)\blur2\fad(250,250)}"+en)
E=153.5
credit = "Song, images and animation\\Nmade with Suno" if VAR=="suno" else "Song and images made with Suno\\NAnimation made with Higgsfield"
add(145.2,E,"Box",r"{\alpha&H40&\fad(1200,0)\pos(0,0)}"+BOX,0)
add(145.6,E,"Title",r"{\fad(1200,0)\blur2\pos(540,640)\fs104}O Galo\Nde Barcelos")
add(146.1,E,"Kicker",r"{\fad(1000,0)\blur2\pos(540,830)}THE LEGEND OF BARCELOS  ·  PORTUGAL")
add(146.9,E,"Body",r"{\fad(900,0)\blur2\pos(540,1000)\i0}"+credit)
add(147.5,E,"Body",r"{\fad(900,0)\blur2\pos(540,1150)\i0}Lyric, storyboard and edit\Nby Claude")
add(148.1,E,"Body",r"{\fad(900,0)\blur2\pos(540,1290)\i0}Produced by Dinis Cruz")
add(148.7,E,"Small",r"{\fad(900,0)\blur2\pos(540,1440)}AI-GENERATED  ·  2026\NPORTUGAL BY REGION")
open(OUT+f"galo-{VAR}.ass","w",encoding="utf-8").write(head+"\n".join(ev)+"\n")
W,H=1080,720; g=Image.new("RGBA",(W,H)); px=g.load()
for y in range(H):
    al=int(225*min(1,(y/(H-1))*1.25)**1.4)
    for x in range(W): px[x,y]=(10,14,38,al)
g.save(OUT+"gradient-portrait.png"); print(len(ev),"events")
