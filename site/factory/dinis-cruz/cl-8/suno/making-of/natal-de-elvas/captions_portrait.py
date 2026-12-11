#!/usr/bin/env python3
import os
"""Portrait (1080x1920) captions and gradients for the Natal de Elvas film."""
import importlib.util, sys
from PIL import Image

OUT = os.environ.get("OUT", "./")
spec = importlib.util.spec_from_file_location("land", os.path.join(os.path.dirname(os.path.abspath(__file__)), "captions_landscape.py"))
land = importlib.util.module_from_spec(spec); spec.loader.exec_module(land)  # reuses ALL (lyric lines with word timings)
ALL, ts = land.ALL, land.ts

GOLD = "&H004EC1F2"; CREAM = "&H20E8F0F6"; HALO = "&H50140C08"; SHADOW = "&H80140C08"
head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: PT,Cormorant Garamond SemiBold,76,{GOLD},{CREAM},{HALO},{SHADOW},0,0,0,0,100,100,0.5,0,1,3,2,2,70,70,0,1
Style: EN,Cormorant Garamond Medium,46,&H10E6EEF2,&H10E6EEF2,{HALO},{SHADOW},0,1,0,0,100,100,0.5,0,1,2.5,1.5,8,90,90,0,1
Style: Title,Cormorant Garamond Medium,132,&H00F2EEE6,&H00F2EEE6,{HALO},{SHADOW},0,0,0,0,100,100,1,0,1,3,3,5,60,60,0,1
Style: Kicker,Inter Medium,30,&H004EC1F2,&H004EC1F2,{HALO},{SHADOW},0,0,0,0,100,100,5,0,1,2,1.5,5,60,60,0,1
Style: Body,Cormorant Garamond Medium,56,&H00F2EEE6,&H00F2EEE6,{HALO},{SHADOW},0,1,0,0,100,100,0.5,0,1,2.5,2,5,90,90,0,1
Style: Small,Inter,32,&H10F2EEE6,&H10F2EEE6,{HALO},{SHADOW},0,0,0,0,100,100,3,0,1,2,1.5,5,60,60,0,1
Style: Box,Inter,10,&H000C0806,&H000C0806,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
def add(start, end, style, text, layer=1):
    ev.append(f"Dialogue: {layer},{ts(start)},{ts(end)},{style},,0,0,0,,{text}")

BOX = r"{\p1}m 0 0 l 1080 0 l 1080 1920 l 0 1920{\p0}"
# Opening card (0 to 17.3 s): darker veil so the text reads on any frame
add(0.0, 16.9, "Box", r"{\alpha&H48&\fad(900,900)\pos(0,0)}" + BOX, 0)
add(0.8, 16.6, "Kicker", r"{\fad(900,700)\blur2\pos(540,640)}A TRADITIONAL PORTUGUESE\NCHRISTMAS CAROL")
add(1.2, 16.6, "Title", r"{\fad(1200,700)\blur2\pos(540,790)}Natal\Nde Elvas")
add(2.0, 16.6, "Small", r"{\fad(1000,700)\blur2\pos(540,960)\c&H004EC1F2&}Christmas in Elvas")
add(3.6, 9.6, "Body", r"{\fad(900,600)\blur2\pos(540,1180)}A carol from Elvas, the walled frontier town of the Alentejo, sung here as a fado and led by the twelve-string Portuguese guitar.")
add(10.0, 16.6, "Body", r"{\fad(700,700)\blur2\pos(540,1180)}The singer offers the Christ Child a ribbon for his hat, and asks in return for a little place in heaven.")

# Lyrics: Portuguese grows upward from y=1650, English hangs below from y=1672
for i, (text, starts, end, en) in enumerate(ALL):
    nxt = ALL[i + 1][1][0] if i + 1 < len(ALL) else None
    show = starts[0] - 0.45
    hide = min(nxt - 0.12, end + 1.6) if nxt else end + 1.6
    words = text.split()
    k = [r"{\an2\pos(540,1650)\blur3\fad(250,250)\k%d}" % round((starts[0] - show) * 100)]
    for j, w in enumerate(words):
        nxt_t = starts[j + 1] if j + 1 < len(words) else end
        k.append(r"{\kf%d}%s " % (max(1, round((nxt_t - starts[j]) * 100)), w))
    add(show, hide, "PT", "".join(k).rstrip())
    add(show, hide, "EN", r"{\an8\pos(540,1672)\blur2\fad(250,250)}" + en)

add(85.0, 92.0, "Small", r"{\fad(900,900)\blur2\pos(540,1700)\c&H004EC1F2&}guitarra portuguesa  ·  solo")

# Closing credits (song ends 142.36 s; picture held to 148.5 s)
add(136.2, 148.5, "Box", r"{\alpha&H40&\fad(1200,0)\pos(0,0)}" + BOX, 0)
add(136.6, 148.5, "Title", r"{\fad(1200,0)\blur2\pos(540,640)\fs112}Natal\Nde Elvas")
add(137.2, 148.5, "Kicker", r"{\fad(1000,0)\blur2\pos(540,830)}TRADITIONAL  ·  ELVAS, ALENTEJO")
add(138.2, 148.5, "Body", r"{\fad(900,0)\blur2\pos(540,1000)\i0}Song, images and animation\Nmade with Suno")
add(138.8, 148.5, "Body", r"{\fad(900,0)\blur2\pos(540,1150)\i0}Storyboard, prompts and edit\Nby Claude")
add(139.4, 148.5, "Body", r"{\fad(900,0)\blur2\pos(540,1290)\i0}Produced by Dinis Cruz")
add(140.2, 148.5, "Small", r"{\fad(900,0)\blur2\pos(540,1440)}AI-GENERATED  ·  2026\NFRESH FROM THE BLOCKS")

open(OUT + "natal-portrait.ass", "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")

# Lower gradient (bottom 720 px), deeper than the landscape one for readability
W, H = 1080, 720
g = Image.new("RGBA", (W, H)); px = g.load()
for y in range(H):
    a = int(225 * min(1, (y / (H - 1)) * 1.25) ** 1.4)
    for x in range(W):
        px[x, y] = (10, 14, 38, a)
g.save(OUT + "gradient-portrait.png")
print(len(ev), "events")
