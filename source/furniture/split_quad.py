"""マゼンタ背景の 2×2 の絵（2026-12-08：パーティーの飾り・年末の飾り・つりの さかな3枚）を src/<キー>.png に切り分ける。
python3 split_quad.py"""
import numpy as np
from PIL import Image
from scipy import ndimage
LAY = {'party':['ptballoon','ptmirror','ptsoda','ptcake'], 'yearend':['yesoba','yeclean','yebell','yebasket'],
       'fish1':['s_koaji','s_mizutama','s_hidamari','s_sangodai'], 'fish2':['s_hotaru','s_tsukiyo','s_shinju','s_mikazuki'], 'fish3':['s_manbo','s_ryugu','s_boot','s_lure']}
for s, names in LAY.items():
    a = np.array(Image.open(f'src/{s}_src.png').convert('RGB')).astype(int); H, W, _ = a.shape
    G = np.median(np.concatenate([a[:6].reshape(-1,3), a[-6:].reshape(-1,3)]), axis=0)
    fg = np.sqrt(((a-G)**2).sum(-1)) > 70
    lab, k = ndimage.label(ndimage.binary_dilation(fg, iterations=3)); sz = ndimage.sum(fg, lab, range(1,k+1)); cm = ndimage.center_of_mass(fg, lab, range(1,k+1)); objs = ndimage.find_objects(lab)
    for q, n in enumerate(names):
        cand = [i for i in range(k) if (cm[i][1] > W/2) == (q%2==1) and (cm[i][0] > H/2) == (q//2==1)]
        big = max(sz[i] for i in cand); keep = [i for i in cand if sz[i] >= big*.015]; m = 14
        y0 = max(0, min(objs[i][0].start for i in keep)-m); y1 = min(H, max(objs[i][0].stop for i in keep)+m); x0 = max(0, min(objs[i][1].start for i in keep)-m); x1 = min(W, max(objs[i][1].stop for i in keep)+m)
        out = np.empty((y1-y0, x1-x0, 3), np.uint8); out[:] = G.astype(np.uint8)
        kp = np.isin(lab[y0:y1, x0:x1], [i+1 for i in keep]); out[kp] = a[y0:y1, x0:x1][kp]
        Image.fromarray(out).save(f'src/{n}.png'); print(n, out.shape[1], out.shape[0], 'parts', len(keep), 'dropped', len(cand)-len(keep))
