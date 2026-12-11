"""Chuyen anh AI 'pixel gia' -> sprite sach, dong bo giua cac dong tac.
1. Lay mau dung luoi that cua tung anh (sac net, khong pha mau).
2. Dua ve cung co voi anh 'di ngang' (co lai nhe bang nearest, khong pha mau).
3. Bang mau CHUNG cho moi dong tac; don pixel le; vien toi lien.
Chay: python tools/lam_sach_sprite.py   -> gen_ai/ket_qua/sach/<ten>_<k>.png"""
import os, sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
sys.argv=sys.argv[:1]; exec(open('tools/chuan_hoa_gen.py',encoding='utf8').read().split("if __name__")[0])
DV='gen_ai/dau_vao/'; RA='gen_ai/ket_qua/sach/'
CHUAN='kim1_nam_di_ngang'        # anh lam chuan co nhan vat
DS=['kim1_nam_di_ngang','kim1_nam_chem1_ngang','kim1_nam_dam_thu','kim1_nam_nghieng','kim1_nam']
SO_MAU=28

def nap(ten):
    im=Image.open(DV+ten+'.webp'); a=np.array(im.convert('RGBA')); m=tach_nen(im)
    m=nd.binary_opening(m,iterations=1)|(m&nd.binary_erosion(m))
    lb,n=nd.label(nd.binary_closing(m,iterations=3)); sz=nd.sum(m,lb,range(1,n+1))
    cao=max(sl[0].stop-sl[0].start for i,sl in enumerate(nd.find_objects(lb)) if sz[i]>sz.max()*.25)
    g=luoi_le(a); na,nm=lay_mau_luoi(a,m,g); na[~nm]=0
    return dict(a=na,m=nm,o=g[0],cao_goc=cao,W=a.shape[1],H=a.shape[0])

def tach(a,m):
    lb,n=nd.label(nd.binary_dilation(m,iterations=2)); sz=nd.sum(m,lb,range(1,n+1)); ds=[]
    for i,sl in enumerate(nd.find_objects(lb),1):
        if sz[i-1]<sz.max()*.25: continue
        mm=(lb[sl]==i)&m[sl]; ys,xs=np.nonzero(mm); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        aa=a[sl][y0:y1,x0:x1].copy(); aa[~mm[y0:y1,x0:x1]]=0; ds.append((sl[1].start,aa))
    return [x for _,x in sorted(ds,key=lambda t:t[0])]

def co_lai(a,f):
    if abs(f-1)<.02: return a
    H,W=a.shape[:2]; h,w=max(1,round(H*f)),max(1,round(W*f))
    ys=np.minimum(((np.arange(h)+.5)/f).astype(int),H-1); xs=np.minimum(((np.arange(w)+.5)/f).astype(int),W-1)
    return a[ys][:,xs]

def kc(c): c=np.asarray(c,float); return c*np.array([.9,1.2,.7])
def ve_bang(a,bang):
    m=a[...,3]>0; px=a[m][:,:3]; i=np.argmin(((kc(px)[:,None]-kc(bang)[None])**2).sum(-1),1)
    idx=-np.ones(m.shape,int); idx[m]=i; return idx

def don(idx):
    n=idx.copy(); H,W=idx.shape
    for y in range(1,H-1):
        for x in range(1,W-1):
            v=idx[y,x]
            if v<0: continue
            nb=np.delete(idx[y-1:y+2,x-1:x+2].ravel(),4)
            if not (nb==v).any():
                c=nb[nb>=0]
                if len(c)>=6: n[y,x]=np.bincount(c).argmax()
                elif len(c)<=2: n[y,x]=-1                  # gai le loi ngoai vien
    return n

def vien(idx,bang):
    m=idx>=0; ngoai=m&~nd.binary_erosion(m,structure=[[0,1,0],[1,1,1],[0,1,0]])
    sang=bang.astype(int).sum(1); toi=sang<sang.min()+110
    idx=idx.copy(); bad=ngoai&~toi[np.where(m,idx,0)]; idx[bad]=0; return idx

def png(idx,bang):
    out=np.zeros(idx.shape+(4,),np.uint8); m=idx>=0; out[m,:3]=bang[idx[m]]; out[m,3]=255; return Image.fromarray(out)

def main():
    os.makedirs(RA,exist_ok=True); D={t:nap(t) for t in DS}
    c=D[CHUAN]; px_chuan=c['cao_goc']/max(h.shape[0] for h in tach(c['a'],c['m']))   # px anh goc / pixel sprite
    # cung khung anh voi anh chuan -> cung ti le nguoi; khac khung -> theo chieu cao hinh dung
    for t,d in D.items():
        if (d['W'],d['H'])==(c['W'],c['H']): d['f']=d['o']/px_chuan
        else: d['f']=d['o']/(d['cao_goc']/max(h.shape[0] for h in tach(c['a'],c['m'])))
    allpx=np.concatenate([D[t]['a'][D[t]['m']][:,:3] for t in DS if t!='kim1_nam']).astype(float)
    rng=np.random.default_rng(1); s=allpx[rng.choice(len(allpx),min(len(allpx),40000),replace=False)]
    cen,lb=kmeans2(kc(s),SO_MAU,minit='++',seed=1,iter=40)
    bang=np.array([np.median(s[lb==i],0) for i in range(SO_MAU) if (lb==i).sum()>15]).round().astype(np.uint8)
    bang=bang[np.argsort(bang.astype(int).sum(1))]
    png(np.arange(len(bang))[None],bang).resize((len(bang)*12,12),Image.NEAREST).save(RA+'bang_mau.png')
    print('bang mau chung:',len(bang))
    for t,d in D.items():
        hs=tach(d['a'],d['m']); kq=[]
        for k,h in enumerate(hs):
            h=co_lai(h,d['f']); idx=vien(don(ve_bang(h,bang)),bang); png(idx,bang).save(f'{RA}{t}_{k}.png'); kq.append(idx.shape[::-1])
        print(t,'luoi %.2f'%d['o'],'co %.2f'%d['f'],kq)
main()
