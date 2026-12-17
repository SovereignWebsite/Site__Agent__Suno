import sys, numpy as np
from PIL import Image, ImageDraw
page, yc, tag = sys.argv[1], int(sys.argv[2]), sys.argv[3]
im = np.array(Image.open(page).convert('L')); H, W = im.shape
x0, x1 = 300, W - 120
ya, yb = yc - 90, yc + 90
reg = im[ya:yb, x0:x1] < 140
dark = reg.sum(1)
rows = [i for i, v in enumerate(dark) if v > 0.3 * reg.shape[1]]
g = []
for r in rows:
    if g and r - g[-1][-1] <= 2: g[-1].append(r)
    else: g.append([r])
c = [np.mean(k) + ya for k in g]
staff = None
for i in range(len(c) - 4):
    dd = np.diff(c[i:i + 5])
    if dd.max() - dd.min() <= 3 and 9 < dd.mean() < 20: staff = c[i:i + 5]; break
assert staff, c
sp = (staff[4] - staff[0]) / 4; bot = staff[4]
top = int(staff[0] - 5.5 * sp); btm = int(bot + 2.2 * sp)
names = 'CDEFGAB'
src = Image.open(page).convert('RGB')
Wd = x1 - x0; half = Wd // 2 + 50
for part, (a, b) in enumerate([(x0 - 60, x0 + half), (x1 - half, x1)]):
    img = src.crop((a, top, b, btm)); img = img.resize((img.width * 2, img.height * 2))
    cv = Image.new('RGB', (img.width + 60, img.height), 'white'); cv.paste(img, (60, 0))
    d = ImageDraw.Draw(cv)
    for s in range(-2, 22):          # treble: bottom line = E4 = step 2 above C4
        y = (bot - s * sp / 2 - top) * 2
        if 0 <= y < cv.height:
            st = s + 2; nm = names[st % 7] + str(4 + st // 7)
            col = (255, 0, 0) if s % 2 == 0 else (0, 120, 255)
            for x in range(60, cv.width, 12): d.line((x, y, x + 4, y), fill=col)
            d.text((2, y - 6), nm, fill=col)
    cv.save(f'v-{tag}-{part}.png')
print(tag, [round(v) for v in staff], round(sp, 1))
