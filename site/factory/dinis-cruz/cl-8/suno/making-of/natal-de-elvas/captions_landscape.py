#!/usr/bin/env python3
import os
"""Build captions (ASS) and the lower gradient for the Natal de Elvas film."""
from PIL import Image

OUT = os.environ.get("OUT", "./")

# Word start times from Suno's lyric alignment (413bf3e7); last number per line = line end.
REFRAIN_EN = ["I looked at the sky, it was full of stars",
              "I saw the Child God lying in straw",
              "lying in straw, stretched out in straw",
              "son of a rose, born of a carnation"]
LINES = [
 ("Eu hei-de dar ao Menino", [17.379,17.737,18.068,18.532,18.773], 19.639, "I shall give the Child"),
 ("Uma fitinha pró chapéu", [21.372,21.669,22.454,22.769], 23.612, "a little ribbon for his hat"),
 ("E ele também me há de dar", [25.022,25.153,25.724,26.186,26.378,26.545,26.659], 27.512, "and he too will give me"),
 ("Um lugarzinho no céu", [28.906,29.181,30.247,30.508], 31.216, "a little place in heaven"),
]
def refrain(t):
    return [
     ("Olhei para o céu, estava estrelado", t[0], t[1], REFRAIN_EN[0]),
     ("Vi o Deus Menino em palhas deitado", t[2], t[3], REFRAIN_EN[1]),
     ("Em palhas deitado, em palhas estendido", t[4], t[5], REFRAIN_EN[2]),
     ("Filho duma rosa, dum cravo nascido", t[6], t[7], REFRAIN_EN[3]),
    ]
R1 = [[33.141,33.933,34.154,34.357,35.249,35.864],36.661,[37.232,37.473,37.569,38.004,38.826,38.85,39.72],40.527,
      [40.905,41.14,41.707,42.553,42.801,43.405],44.448,[44.889,45.383,45.759,46.474,46.805,47.466],48.504]
R2 = [[67.768,68.603,68.722,68.97,69.898,70.363],71.268,[71.854,72.097,72.22,72.623,73.439,73.713,74.354],75.143,
      [75.531,75.777,76.285,77.19,77.391,78.042],79.043,[79.466,79.974,80.319,81.128,81.457,82.104],83.171]
R3 = [[116.01,116.788,116.96,117.144,118.077,118.664],119.525,[120.079,120.363,120.465,120.862,121.698,121.955,122.6],123.344,
      [123.728,123.961,124.536,125.443,125.637,126.212],127.312,[127.94,128.604,129.043,132.047,132.436,133.548],135.323]
V2 = [
 ("Estas palavras disse a Virgem", [52.096,52.463,53.15,53.265,53.561], 54.499, "These words the Virgin spoke"),
 ("Ai quando nasceu o Menino", [55.462,56.034,56.442,57.204,57.258], 58.052, "ah, when the Child was born"),
 ("Ai vinde cá meu anjo loiro", [59.641,59.933,60.243,60.57,60.865,61.234], 62.142, "ah, come here, my golden-haired angel"),
 ("Meu sacramento divino", [62.995,63.678,64.807], 65.733, "my divine sacrament"),
]
ALL = LINES + refrain(R1) + V2 + refrain(R2) + refrain(R3)
for text, starts, end, en in ALL:
    assert len(text.split()) == len(starts), text

def ts(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

GOLD = "&H004EC1F2"; CREAM = "&H30DCEEF5"; SHADOW = "&H90140C08"
head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: PT,Cormorant Garamond SemiBold,76,{GOLD},{CREAM},&H00000000,{SHADOW},0,0,0,0,100,100,0.5,0,1,0,2,2,120,120,112,1
Style: EN,Cormorant Garamond Medium,42,&H40E6EEF2,&H40E6EEF2,&H00000000,{SHADOW},0,1,0,0,100,100,0.5,0,1,0,1.5,2,120,120,62,1
Style: Title,Cormorant Garamond Medium,160,&H00F2EEE6,&H00F2EEE6,&H00000000,{SHADOW},0,0,0,0,100,100,2,0,1,0,3,5,100,100,0,1
Style: Kicker,Inter Medium,30,&H004EC1F2,&H004EC1F2,&H00000000,{SHADOW},0,0,0,0,100,100,7,0,1,0,1.5,5,100,100,0,1
Style: Body,Cormorant Garamond Medium,52,&H10F2EEE6,&H10F2EEE6,&H00000000,{SHADOW},0,1,0,0,100,100,0.5,0,1,0,2,5,330,330,0,1
Style: Small,Inter,30,&H20F2EEE6,&H20F2EEE6,&H00000000,{SHADOW},0,0,0,0,100,100,3,0,1,0,1.5,5,100,100,0,1
Style: Box,Inter,10,&H000C0806,&H000C0806,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
def add(start, end, style, text, layer=1):
    ev.append(f"Dialogue: {layer},{ts(start)},{ts(end)},{style},,0,0,0,,{text}")

BOX = r"{\p1}m 0 0 l 1920 0 l 1920 1080 l 0 1080{\p0}"
# Opening card over the guitar intro (0 to 17.3 s)
add(0.0, 16.9, "Box", r"{\alpha&H60&\fad(900,900)\pos(0,0)}" + BOX, 0)
add(0.8, 16.6, "Kicker", r"{\fad(900,700)\pos(960,300)}A TRADITIONAL PORTUGUESE CHRISTMAS CAROL")
add(1.2, 16.6, "Title", r"{\fad(1200,700)\pos(960,410)}Natal de Elvas")
add(2.0, 16.6, "Small", r"{\fad(1000,700)\pos(960,520)\c&H004EC1F2&}Christmas in Elvas")
add(3.6, 9.6, "Body", r"{\fad(900,600)\pos(960,700)}A carol from Elvas, the walled frontier town of the Alentejo,\Nsung here as a fado and led by the twelve-string Portuguese guitar.")
add(10.0, 16.6, "Body", r"{\fad(700,700)\pos(960,700)}The singer offers the Christ Child a ribbon for his hat,\Nand asks in return for a little place in heaven.")

# Lyrics with word-by-word fill, English beneath
for i, (text, starts, end, en) in enumerate(ALL):
    nxt = ALL[i + 1][1][0] if i + 1 < len(ALL) else None
    show = starts[0] - 0.45
    hide = min(nxt - 0.12, end + 1.6) if nxt else end + 1.6
    words = text.split()
    k = [r"{\fad(250,250)\k%d}" % round((starts[0] - show) * 100)]
    for j, w in enumerate(words):
        nxt_t = starts[j + 1] if j + 1 < len(words) else end
        k.append(r"{\kf%d}%s " % (max(1, round((nxt_t - starts[j]) * 100)), w))
    add(show, hide, "PT", r"{\an2\pos(960,968)}" + "".join(k).rstrip())
    add(show, hide, "EN", r"{\an2\pos(960,1030)\fad(250,250)}" + en)

# Guitar solo marker
add(85.0, 92.0, "Small", r"{\fad(900,900)\pos(960,968)\c&H004EC1F2&}guitarra portuguesa  ·  solo")

# Closing credits (song ends 142.36 s; picture held to 148.5 s)
add(136.2, 148.5, "Box", r"{\alpha&H50&\fad(1200,0)\pos(0,0)}" + BOX, 0)
add(136.6, 148.5, "Title", r"{\fad(1200,0)\pos(960,330)\fs110}Natal de Elvas")
add(137.2, 148.5, "Kicker", r"{\fad(1000,0)\pos(960,430)}TRADITIONAL  ·  ELVAS, ALENTEJO")
add(138.2, 148.5, "Body", r"{\fad(900,0)\pos(960,560)\i0}Song, images and animation made with Suno")
add(138.8, 148.5, "Body", r"{\fad(900,0)\pos(960,625)\i0}Storyboard, prompts and edit by Claude")
add(139.4, 148.5, "Body", r"{\fad(900,0)\pos(960,690)\i0}Produced by Dinis Cruz")
add(140.2, 148.5, "Small", r"{\fad(900,0)\pos(960,800)}AI-GENERATED  ·  FRESH FROM THE BLOCKS  ·  2026")

open(OUT + "natal.ass", "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")

# Lower gradient behind the lyrics: transparent to deep indigo
W, H = 1920, 420
g = Image.new("RGBA", (W, H))
px = g.load()
for y in range(H):
    a = int(235 * (y / (H - 1)) ** 1.3)
    for x in range(W):
        px[x, y] = (10, 14, 38, a)
g.save(OUT + "gradient.png")
print(len(ev), "events")
