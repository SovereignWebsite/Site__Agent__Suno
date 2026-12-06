"""Render licence.json as a phone-width PNG card. Usage: python3 render.py licence.json out.png"""
import json, sys
from PIL import Image, ImageDraw, ImageFont
d = json.load(open(sys.argv[1])); out = sys.argv[2]
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans"
f = lambda s, b=False: ImageFont.truetype(F + ("-Bold" if b else "") + ".ttf", s)
W, PAD = 1080, 56
GREEN, AMBER, GREY, INK, MUTED, BG, CARD = "#1f9d55", "#d97706", "#9ca3af", "#111827", "#6b7280", "#f3f0ff", "#ffffff"
col = {"pass": GREEN, "conditions met": AMBER, "ok": GREEN, "named": AMBER}
img = Image.new("RGB", (W, 2000), BG); g = ImageDraw.Draw(img)
y = PAD
g.rounded_rectangle((PAD - 16, y - 16, W - PAD + 16, y + 190), 28, fill="#6d28d9")
g.text((PAD + 8, y + 8), "LICENCE TO OPERATE", font=f(34, True), fill="#ede9fe")
g.text((PAD + 8, y + 58), d["agent"] + f"  gen {d['generation']}", font=f(52, True), fill="white")
g.text((PAD + 8, y + 130), f"{d['status']}  ·  {d['signed_by']}", font=f(26), fill="#ddd6fe")
y += 230
def section(title, rows):
    global y
    h = 70 + 78 * len(rows)
    g.rounded_rectangle((PAD - 16, y, W - PAD + 16, y + h), 24, fill=CARD)
    g.text((PAD + 8, y + 20), title, font=f(30, True), fill=MUTED); yy = y + 76
    for dot, left, right in rows:
        g.ellipse((PAD + 10, yy + 8, PAD + 38, yy + 36), fill=dot)
        g.text((PAD + 60, yy), left, font=f(34, True), fill=INK)
        g.text((PAD + 60, yy + 40), right, font=f(26), fill=MUTED)
        yy += 78
    y += h + 28
section("REVIEWS", [(col.get(r["result"], GREY), r["name"] + "  " + r["result"], (r.get("note") or "") + ("  ·  " if r.get("note") else "") + r["ref"]) for r in d["reviews"]])
section("CONDITIONS", [("#6d28d9", c["key"], c["text"]) for c in d["conditions"]])
section("REPOSITORIES", [(col.get(r["state"], GREY), f"{r['n']}  {r['name']}", f"{r['role']}  ·  {r['state']}") for r in d["repositories"]])
img.crop((0, 0, W, y + PAD - 28)).save(out)
print(out)
