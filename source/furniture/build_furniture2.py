import sys, json
import numpy as np
from PIL import Image
from scipy import ndimage
exec(open('../costumes/proc4.py').read().split('names=sys.argv')[0])
RES = 2.0
# series -> items: key: (room width, tank width[, frames, anchor])
SERIES = {
 'base':    {'rug':(170,0),'bed':(150,0),'lamp':(66,0),'cushion':(80,0),'plant':(62,0),'shelf':(105,0),'window':(135,0),'windowday':(135,0),'frame':(72,0),'table':(115,0)},
 'pearl':   {'shellbed':(175,110),'shelltable':(125,82),'shellchair':(105,72),'bottle':(58,42),'crystal2':(90,62),'shellcake':(78,54),'pdresser':(125,84),'pdresser2':(120,82),'pnight':(78,56),'psofa':(185,124),'pbox':(50,36)},
 'autumn':  {'lanternstand':(100,95),'stall':(200,180),'kingyo':(190,160),'mcushion':(115,90),'garland':(300,200),'chochin':(80,80),'omen':(200,180),'acorn':(60,42),'yakiimo':(70,48),'bridge':(230,200)},
 'craft':   {'cbench':(130,128),'cbench_f':(130,128),'ctable':(110,92),'ctable_f':(110,92),'cshelllamp':(70,62),'cshelllamp_f':(70,62),'ccoralpot':(72,60),'ccoralpot_f':(72,60),'cmobile':(80,72),'cmobile_f':(80,72),'bwork':(175,175),'bsign':(112,112),'bkiln':(160,160),'bcoral':(130,130)},
 'forest':  {'frock1':(200,200),'frock2':(170,170),'frock3':(150,150),'frock4':(180,180),'frock5':(160,160),'frock6':(200,200),'fkelp1':(80,80),'fkelp2':(86,86),'m_wood':(64,34),'m_shell':(56,25),'m_coral':(48,20),'m_glass':(48,22),'m_sand':(64,30),'m_pearl':(40,18),'bbasket':(140,70)},
 'farm':    {'fplot':(112,112),'p_lettuce_1':(34,34),'p_lettuce_2':(54,54),'p_lettuce_3':(78,78),'p_berry_1':(48,48),'p_berry_2':(57,57),'p_berry_3':(74,74),'p_mush_1':(24,24),'p_mush_2':(43,43),'p_mush_3':(82,82),'p_moonfruit_1':(27,27),'p_moonfruit_2':(44,44),'p_moonfruit_3':(58,58),'m_lettuce':(60,26),'m_berry':(56,22),'m_mush':(56,24),'m_moonfruit':(56,22),'m_bento':(64,30),'tbox_0':(96,96),'tbox_1':(96,96),'tbox_2':(97,97),'abox_1':(97,97),'abox_2':(101,101),'aosa1':(48,30),'aosa2':(40,24)},
 # 2026-12 クリスマス：かざり6種（マゼンタ背景の1枚を 切り分けた）＋ かいがらがまの おかし9種（緑背景で 1枚ずつ）
 'xmas':    {'xcandle':(63,42),'xgifts':(117,78),'xsnowman':(93,62),'xwreath':(93,62),'xdome':(102,68),'xminitree':(75,50),
             'm_senbei':(64,30),'m_cookie':(64,30),'m_tart':(60,28),'m_pie':(60,28),'m_gratin':(68,32),'m_ginger':(64,30),'m_cocoa':(52,24),'m_buche':(64,30),'m_stollen':(64,30),
             # 水そうの 大きいツリーの部品（2026-12-08、マゼンタ背景の1枚を切り分け）：本体・星・プレゼント3つ・オーナメント9種。水そう幅は drawXTree() の単位
             'xtree':(110,72),'xstar':(40,22),'xgift1':(30,16),'xgift2':(30,15),'xgift3':(30,17),
             'o_shell':(24,9),'o_glass':(24,8),'o_pearl':(24,8),'o_ginger':(26,10),'o_bell':(24,8),'o_ribbon':(24,9),'o_cane':(24,7),'o_snow':(24,9),'o_moonorn':(24,8),
             'xhat':(44,22)},   # 訪問者に かぶせる サンタぼうし（緑背景で1枚）
 # 2026-12 お正月：かざり6種（マゼンタ背景の1枚を 切り分け）＋ かいがらがまの 料理4種（マゼンタ背景の1枚を 切り分け）
 'newyear': {'nkadomatsu':(78,52),'nkagami':(84,56),'nkotatsu':(129,86),'ndaruma':(78,52),'nhagoita':(60,40),'nema':(93,62),
             'm_mochi':(64,30),'m_oshiruko':(60,28),'m_ozoni':(60,28),'m_osechi':(60,28),
             'nfuku0':(90,60),'nfuku1':(90,60)},   # ふくぶくろ（とじた・あけた。マゼンタ背景の1枚を 左右に分けた）
 # 2026-12 かいがらがまの いつもの料理12種（マゼンタ背景の 2×2 が 3枚。split_food.py で 切り分け）
 'food':    {'m_chowder':(64,31),'m_mushipan':(62,29),'m_takikomi':(66,32),'m_honey':(60,28),'m_oden':(66,32),'m_pudding':(62,29),
             'm_parfait':(54,25),'m_taiyaki':(66,32),'m_onigiri':(60,28),'m_pasta':(64,31),'m_tamago':(64,31),'m_sando':(60,28)},
 # 2026-12-08 パーティーの飾り4種・年末の飾り4種・つりの さかな（マゼンタ背景の 2×2。split_quad.py で 切り分け）
 'party':   {'ptballoon':(93,62),'ptmirror':(96,64),'ptsoda':(126,84),'ptcake':(117,78)},
 'yearend': {'yesoba':(150,100),'yeclean':(96,64),'yebell':(144,96),'yebasket':(99,66)},
 'fish':    {'s_koaji':(120,40),'s_mizutama':(120,40),'s_hidamari':(120,40),'s_sangodai':(120,40),'s_hotaru':(120,40),'s_tsukiyo':(120,40),'s_shinju':(120,40),'s_mikazuki':(110,40),
             's_manbo':(100,40),'s_ryugu':(140,50),'s_boot':(90,35),'s_lure':(40,20)},
 'halloween':{'pumpkinstand':(85,80),'hrug':(170,120),'ghostcushion':(85,72),'hframe':(80,0),'candytable':(105,82),'hshelf':(115,100),'jbox':(85,74,4,'b'),'chandelier':(130,0,3,'t')},
}
NOSPILL={'fkelp1','fkelp2','frock1'}  # 緑っぽい 海藻は 緑の にじみ消しを しない
_MAG = set(SERIES['xmas']) | set(SERIES['newyear']) | set(SERIES['food']) | set(SERIES['party']) | set(SERIES['yearend']) | set(SERIES['fish'])   # マゼンタ背景で届いた物
NOSPILL |= _MAG
INNER = set(_MAG)   # 絵の内側で 半透明に なった所（グラタンの 緑の豆、ピンクの リボンなど 背景色に 近い色）を もとの色に 戻す
def restore_inner(a, rgba):
    al=rgba[...,3]; lab,k=ndimage.label(al<250)
    if not k: return rgba
    nz=ndimage.sum(al==0,lab,range(1,k+1)); inner=np.isin(lab,[i+1 for i in range(k) if nz[i]==0])   # ほんとうの背景を ふくまない かたまり＝絵の内側
    rgba[inner,:3]=a[inner].astype(np.uint8); rgba[inner,3]=255; return rgba
def keyed(a,spill=True):
    G=bgcolor(a); rgba,dist=key(a,G)
    if spill and G[1]>G[0]+80:
        g=a; spill=(g[...,1]>g[...,0]+30)&(g[...,1]>g[...,2]+30)&(g.mean(-1)>90); rgba[...,3]=np.where(spill,0,rgba[...,3])
    m=rgba[...,3]>20
    lab,k=ndimage.label(m)
    if k:
        sz=ndimage.sum(m,lab,range(1,k+1)); keep=np.isin(lab,[i+1 for i in range(k) if sz[i]>sz.max()*.02])
        rgba[...,3]=np.where(ndimage.binary_dilation(keep,iterations=2),rgba[...,3],0)
    return rgba
ONLY=sys.argv[1:]  # 例: python3 build_furniture2.py craft （指定したシリーズだけ作り直す）
meta=json.load(open('furniture_meta.json')) if ONLY else {}
for sname,items in SERIES.items():
    if ONLY and sname not in ONLY: continue
    cells=[]
    for n,spec in items.items():
        rw,tw=spec[0],spec[1]; nf=spec[2] if len(spec)>2 else 1
        a=np.array(Image.open(f'src/{n}.png').convert('RGB')).astype(float)
        H,W,_=a.shape; cw=W//nf
        frames=[keyed(a[:, i*cw:(i+1)*cw].copy(), n not in NOSPILL) for i in range(nf)]
        if n in INNER: frames=[restore_inner(a[:, i*cw:(i+1)*cw], f) for i,f in enumerate(frames)]
        # union bbox so all frames stay aligned
        ys=[];xs=[]
        for f in frames:
            yy,xx=np.where(f[...,3]>20); ys+= [yy.min(),yy.max()]; xs+=[xx.min(),xx.max()]
        y0,y1,x0,x1=min(ys),max(ys)+1,min(xs),max(xs)+1
        for i,f in enumerate(frames):
            im=Image.fromarray(f[y0:y1,x0:x1],'RGBA'); Wd=round(rw*RES); Hd=round(im.height*Wd/im.width); im=im.resize((Wd,Hd),Image.LANCZOS)
            cells.append((n if nf==1 else f'{n}_{i}', im, rw, tw))
    # pack into columns of max height ~2000 px
    cols=[]; col=[]; h=0
    for c in cells:
        if h+c[1].height>2000 and col: cols.append(col); col=[]; h=0
        col.append(c); h+=c[1].height+2
    if col: cols.append(col)
    SW=sum(max(c[1].width for c in co)+2 for co in cols); SH=max(sum(c[1].height+2 for c in co) for co in cols)
    sheet=Image.new('RGBA',(SW,SH),(0,0,0,0)); x=0
    for co in cols:
        y=0
        for n,im,rw,tw in co:
            sheet.paste(im,(x,y)); rh=round(im.height/RES)
            meta[n]={'s':sname,'x':x,'y':y,'w':im.width,'h':im.height,'rw':rw,'rh':rh,'tw':tw,'th':round(rh*tw/rw) if tw else 0}
            y+=im.height+2
        x+=max(c[1].width for c in co)+2
    sheet.quantize(colors=255,method=Image.FASTOCTREE,dither=Image.NONE).save(f'../../f_{sname}.png',optimize=True)
    print(sname, sheet.size)
json.dump(meta,open('furniture_meta.json','w'),separators=(',',':'))
