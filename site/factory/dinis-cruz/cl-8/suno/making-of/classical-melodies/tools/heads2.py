# notehead pitch finder for a treble staff near yc; prints x, pitch, float step, filled/hollow
import sys, numpy as np
from PIL import Image
from scipy import ndimage
page, yc = sys.argv[1], int(sys.argv[2])
im = np.array(Image.open(page).convert('L')); H, W = im.shape
x0, x1 = 300, W - 60
ya, yb = yc - 110, yc + 90
reg = im[ya:yb, x0:x1] < 140
dark = reg.sum(1)
rows = [i for i, v in enumerate(dark) if v > 0.3 * reg.shape[1]]
g = []
for r in rows:
    if g and r - g[-1][-1] <= 2: g[-1].append(r)
    else: g.append([r])
c = [np.mean(k) for k in g]
st = None
for i in range(len(c) - 4):
    dd = np.diff(c[i:i + 5])
    if dd.max() - dd.min() <= 3 and 9 < dd.mean() < 20: st = c[i:i + 5]; break
sp = (st[4] - st[0]) / 4; bot = st[4]
clean = reg.copy()
for k in g:
    for r in k: clean[r, :] = False
# fill hollow heads
filled = ndimage.binary_fill_holes(clean)
op = ndimage.binary_opening(filled, structure=np.ones((max(2, int(sp * .5)), max(2, int(sp * .6)))))
lab, n = ndimage.label(op)
names = 'CDEFGAB'; out = []
for i, sl in enumerate(ndimage.find_objects(lab), 1):
    h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
    if not (0.6 * sp <= h <= 1.5 * sp and 0.8 * sp <= w <= 2.0 * sp): continue
    cy = (sl[0].start + sl[0].stop) / 2; cx = (sl[1].start + sl[1].stop) / 2
    s = (bot - cy) / (sp / 2) + 2   # steps above C4
    k = round(s); nm = names[k % 7] + str(4 + k // 7)
    hol = clean[sl].mean() < 0.6
    out.append((cx + x0, f'{nm}({s:.1f}){"o" if hol else ""}'))
out.sort()
print(' '.join(f'{int(x)}:{p}' for x, p in out))
