"""かいがらがまの 料理12種（2026-12-08、ピッちゃん作。マゼンタ背景の 2×2 が 3枚）を src/m_<キー>.png に切り分ける。
ゆげは 落とす（アイコンが 小さく なるので）。 python3 split_food.py"""
import numpy as np
from PIL import Image
from scipy import ndimage
LAY = {'food1':['chowder','mushipan','takikomi','honey'], 'food2':['oden','pudding','parfait','taiyaki'], 'food3':['onigiri','pasta','tamago','sando']}
for s, names in LAY.items():
    a = np.array(Image.open(f'src/{s}_src.png').convert('RGB')).astype(int); H, W, _ = a.shape
    G = np.median(np.concatenate([a[:6].reshape(-1,3), a[-6:].reshape(-1,3)]), axis=0)
    fg = np.sqrt(((a-G)**2).sum(-1)) > 70
    lab, k = ndimage.label(ndimage.binary_dilation(fg, iterations=2)); sz = ndimage.sum(fg, lab, range(1,k+1)); cm = ndimage.center_of_mass(fg, lab, range(1,k+1)); objs = ndimage.find_objects(lab)
    for q, n in enumerate(names):
        cand = [i for i in range(k) if (cm[i][1] > W/2) == (q%2==1) and (cm[i][0] > H/2) == (q//2==1)]
        j = max(cand, key=lambda i: sz[i]); sl = objs[j]; m = 14
        y0, y1, x0, x1 = max(0,sl[0].start-m), min(H,sl[0].stop+m), max(0,sl[1].start-m), min(W,sl[1].stop+m)
        out = np.empty((y1-y0, x1-x0, 3), np.uint8); out[:] = G.astype(np.uint8)
        keep = (lab[y0:y1, x0:x1] == j+1); out[keep] = a[y0:y1, x0:x1][keep]
        Image.fromarray(out).save(f'src/m_{n}.png'); print(n, out.shape[1], out.shape[0], 'dropped', len(cand)-1)
