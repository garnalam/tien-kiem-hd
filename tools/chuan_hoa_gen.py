"""Bien anh gen AI (hoac anh ve tay) thanh sprite pixel dung chuan game.
   Bo anh vao gen_ai/dau_vao/ roi chay:
       python tools/chuan_hoa_gen.py                 (moi anh trong dau_vao)
       python tools/chuan_hoa_gen.py anh.png --cao 58 --mau 24 --vien
   Ket qua o gen_ai/ket_qua/: <ten>_<k>.png (pixel that, nen trong) va <ten>_xem.png (phong to, dat canh nhan vat hien tai).
   Cac buoc: tach nen -> tach tung dang nguoi (anh co nhieu goc nhin) -> neu anh la pixel art phong to thi thu ve dung luoi,
   khong thi thu nho ve chieu cao --cao -> gom mau con --mau sac (khong cham nhieu) -> bo pixel le -> (tuy chon) ve vien toi."""
import sys,os,glob,argparse
import numpy as np
from PIL import Image
from scipy import ndimage as nd

def tach_nen(im,sai=38):
    a=np.array(im.convert('RGBA')).astype(int)
    if (a[...,3]<250).mean()>.02: return a[...,3]>127
    # nen = vung lien thong voi vien anh, mau gan mau goc anh
    rgb=a[...,:3]; goc=np.median(np.concatenate([rgb[0],rgb[-1],rgb[:,0],rgb[:,-1]]),axis=0)
    gan=np.abs(rgb-goc).sum(2)<sai
    lab,_=nd.label(gan); vien=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    nen=np.isin(lab,list(vien))
    # nen bi kep kin (giua tay va eo, khe toc...): mau rat sat nen va trung tinh;
    # ao trang that thuong lech nen nhieu hon va hoi ngả lam (B > R) nen khong bi xoa
    d=np.abs(rgb-goc).sum(2); kin=0
    for i,sl in enumerate(nd.find_objects(lab),1):
        if sl is None or i in vien: continue
        m=lab[sl]==i
        if m.sum()<max(600,d.size*4e-4): continue      # nho hon thi co the la tong trang mat, dom sang
        px=rgb[sl][m]; lech=d[sl][m].mean(); ngam=abs(px[:,2].mean()-px[:,0].mean())
        # khe nen that duoc bao gan kin bang VIEN TOI; mang ao trang thi giap vien vang / mau ao -> giu
        sl2=tuple(slice(max(0,x.start-3),x.stop+3) for x in sl); mm=lab[sl2]==i
        vong=nd.binary_dilation(mm,iterations=2)&~mm; toi=(rgb[sl2][vong].sum(1)<260).mean()
        if lech<14 and ngam<3 and toi>=.3: nen[sl]|=m; kin+=1
    if kin: print('  xoa %d vung nen bi kep'%kin)
    return ~nen

def co_luoi(a,m):
    """anh pixel art phong to? tra ve kich thuoc 1 o pixel (>=2) hoac 1"""
    ys,xs=np.nonzero(m); sub=a[ys.min():ys.max()+1,xs.min():xs.max()+1,:3].astype(int)
    def chay(v):                         # do dai cac doan mau lien nhau theo hang
        d=np.any(np.abs(np.diff(v,axis=1))>6,axis=2); L=[]
        for row in d[::max(1,len(d)//60)]:
            idx=np.flatnonzero(row); L+=list(np.diff(idx))
        return np.array([x for x in L if x>0])
    L=np.concatenate([chay(sub),chay(sub.transpose(1,0,2))])
    if len(L)<50: return 1
    best=1
    for s in range(16,1,-1):
        if np.mean(L%s==0)>.8: best=s; break
    return best

def thu_luoi(a,m,s):
    ys,xs=np.nonzero(m); y0,x0=ys.min()%s,xs.min()%s
    a=a[y0:,x0:]; m=m[y0:,x0:]; H,W=a.shape[0]//s,a.shape[1]//s
    a=a[:H*s,:W*s].reshape(H,s,W,s,4); m=m[:H*s,:W*s].reshape(H,s,W,s)
    c=a[:,s//2,:,s//2]; mm=m.mean((1,3))>.5
    return c,mm


def luoi_le(a,chu_ky=None):
    """anh 'pixel gia' cua AI: o pixel vuong nhung khong tron (vd 11.7 px).
    Tim 1 chu ky chung cho 2 truc (o vuong) + pha tung truc. None neu khong ro."""
    rgb=a[...,:3].astype(float); prof=[]; ac=0
    for ax in (1,0):
        pr=np.abs(np.diff(rgb,axis=ax)).sum(2).sum(1-ax); prof.append(pr); q=pr-pr.mean()
        c=np.correlate(q,q,'full')[len(q)-1:]; ac=ac+c[:60]/c[0]
    ac=ac/2
    if chu_ky: t0=chu_ky
    else:
        t0=max(range(4,48),key=lambda t:ac[t])
        if ac[t0]<.4: return None
        # neu boi so nho hon cung manh thi lay chu ky nho (tranh nham 2 o thanh 1)
        for k in (3,2):
            if t0/k>=4 and ac[int(round(t0/k))]>ac[t0]*.85: t0=t0/k; break
    def tot(pr,T):
        b=(-1,0)
        for ph in np.arange(0,T,.25):
            idx=np.round(ph+np.arange(0,len(pr)/T)*T).astype(int); idx=idx[idx<len(pr)]
            sc=pr[idx].mean()/pr.mean()
            if sc>b[0]: b=(sc,ph)
        return b
    best=(-1,)
    for T in (np.arange(t0-.06,t0+.07,.02) if chu_ky else np.arange(t0-.7,t0+.7,.02)):
        (sx,px),(sy,py)=tot(prof[0],T),tot(prof[1],T)
        if sx+sy>best[0]: best=(sx+sy,T,px,py)
    _,T,px,py=best
    return T,px+1,T,py+1          # +1: duong bien nam giua 2 pixel cua diff

def lay_mau_luoi(a,m,g):
    tx,px,ty,py=g; H,W=a.shape[:2]
    xs=np.arange(px-tx,W,tx); ys=np.arange(py-ty,H,ty)
    out=np.zeros((len(ys)-1,len(xs)-1,4),np.uint8); mm=np.zeros(out.shape[:2],bool)
    for j in range(len(ys)-1):
        y0,y1=int(max(0,ys[j]+ty*.25)),int(min(H,ys[j+1]-ty*.25)+1)
        for i in range(len(xs)-1):
            x0,x1=int(max(0,xs[i]+tx*.25)),int(min(W,xs[i+1]-tx*.25)+1)
            if y1<=y0 or x1<=x0: continue
            blk=a[y0:y1,x0:x1,:3].reshape(-1,3); mk=m[y0:y1,x0:x1]
            if mk.mean()<.5: continue
            out[j,i,:3]=np.median(blk[mk.reshape(-1)],axis=0); out[j,i,3]=255; mm[j,i]=True
    return out,mm

def thu_nho(a,m,cao):
    ys,xs=np.nonzero(m); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
    k=cao/a.shape[0]; W=max(1,round(a.shape[1]*k))
    rgb=a[...,:3].astype(float)*m[...,None]
    im=Image.fromarray(rgb.astype(np.uint8)).resize((W,cao),Image.BOX); mi=Image.fromarray((m*255).astype(np.uint8)).resize((W,cao),Image.BOX)
    w=np.array(mi).astype(float)/255; c=np.array(im).astype(float)/np.maximum(w[...,None],1e-3)
    c=np.clip(c,0,255).astype(np.uint8); out=np.dstack([c,np.full(w.shape,255,np.uint8)])
    return out,w>.5

def gom_mau(c,mm,n):
    px=c[mm][:,:3]
    if len(px)==0: return c
    q=Image.fromarray(px.reshape(-1,1,3)).quantize(colors=n,method=Image.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
    out=c.copy(); out[mm,:3]=np.array(q).reshape(-1,3); out[...,3]=np.where(mm,255,0); return out

def bo_le(c):
    """pixel khong co hang xom cung mau va khac han xung quanh -> lay mau da so xung quanh"""
    a=c.copy(); H,W=a.shape[:2]
    for y in range(1,H-1):
        for x in range(1,W-1):
            if a[y,x,3]==0: continue
            nb=[tuple(c[y+dy,x+dx]) for dy,dx in((0,1),(1,0),(0,-1),(-1,0))]
            if tuple(c[y,x]) in nb: continue
            op=[v for v in nb if v[3]]
            if len(op)>=3:
                v=max(set(op),key=op.count)
                if op.count(v)>=3: a[y,x]=v
    m=a[...,3]>0; lab,n=nd.label(m)                         # bo dom le loi ra ngoai
    if n>1:
        sz=nd.sum(m,lab,range(1,n+1)); keep=np.isin(lab,1+np.flatnonzero(sz>=max(4,sz.max()*.01))); a[~keep]=0
    return a

def vien(c):
    m=c[...,3]>0; ngoai=nd.binary_dilation(m)&~m
    op=c[m][:,:3].astype(int); toi=op[op.sum(1).argmin()]
    c=c.copy(); c[ngoai]=list((toi*.7).astype(np.uint8))+[255]; return c

def lam(p,cao=58,mau=24,ve_vien=False,dich='gen_ai/ket_qua',luoi_tron=False,chu_ky=None):
    im=Image.open(p); a=np.array(im.convert('RGBA')); m=tach_nen(im)
    m=nd.binary_opening(m,iterations=1)|(m&nd.binary_erosion(m))
    g=None if luoi_tron else luoi_le(a,chu_ky)
    if g and (g[0]>3.5 or g[2]>3.5):
        print('  luoi pixel gia: %.2f x %.2f px'%(g[0],g[2])); a,m=lay_mau_luoi(a,m,g); a[~m]=0; da_luoi=True
    else: da_luoi=False
    lab,n=nd.label(nd.binary_closing(m,iterations=1 if da_luoi else 3)); sz=nd.sum(m,lab,range(1,n+1))
    ids=[i+1 for i in np.flatnonzero(sz>sz.max()*.25)]
    sl=sorted(nd.find_objects(lab),key=lambda s:s[1].start) if n else []
    hinh=[]
    for i in sorted(ids,key=lambda i:nd.find_objects(lab)[i-1][1].start):
        s=nd.find_objects(lab)[i-1]; aa=a[s]; mm=m[s]&(lab[s]==i)
        luoi=1 if da_luoi else co_luoi(aa,mm)
        if da_luoi: c,cm=aa.copy(),mm
        elif luoi>1: c,cm=thu_luoi(aa,mm,luoi)
        else: c,cm=thu_nho(aa,mm,cao)
        c=gom_mau(c,cm,mau); c=bo_le(c)
        if ve_vien: c=vien(c)
        ys,xs=np.nonzero(c[...,3]); c=c[ys.min():ys.max()+1,xs.min():xs.max()+1]
        hinh.append((Image.fromarray(c),luoi))
    os.makedirs(dich,exist_ok=True); ten=os.path.splitext(os.path.basename(p))[0]
    for k,(h,_) in enumerate(hinh): h.save(f'{dich}/{ten}_{k}.png')
    # anh xem: phong to 4 lan, dat canh nhan vat hien tai cho de so co
    goc=Image.open('nhan_vat/di_chuyen.png').crop((0,72,72,144)); goc=goc.crop(goc.getbbox())
    ds=[goc]+[h for h,_ in hinh]; Z=4
    W=sum(d.width*Z+24 for d in ds)+24; H=max(d.height for d in ds)*Z+48
    xem=Image.new('RGB',(W,H),(122,126,112)); x=24
    for d in ds:
        g=d.resize((d.width*Z,d.height*Z),Image.NEAREST); xem.paste(g,(x,H-24-g.height),g); x+=g.width+24
    xem.save(f'{dich}/{ten}_xem.png')
    print(f'{ten}: {len(hinh)} hinh', [(h.size,'luoi gia' if da_luoi else ('luoi %d'%l if l>1 else 'thu nho')) for h,l in hinh])
    return hinh

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('anh',nargs='*'); ap.add_argument('--cao',type=int,default=58)
    ap.add_argument('--mau',type=int,default=24); ap.add_argument('--vien',action='store_true'); ap.add_argument('--dich',default='gen_ai/ket_qua'); ap.add_argument('--thu_nho',action='store_true',help='bo qua do luoi, luon thu nho ve --cao'); ap.add_argument('--chu_ky',type=float,help='co dinh co o pixel gia (px), vd 7.4')
    g=ap.parse_args(); L=g.anh or sorted(glob.glob('gen_ai/dau_vao/*.png')+glob.glob('gen_ai/dau_vao/*.jpg')+glob.glob('gen_ai/dau_vao/*.webp'))
    if not L: print('Chua co anh trong gen_ai/dau_vao/'); sys.exit()
    for p in L: lam(p,g.cao,g.mau,g.vien,g.dich,g.thu_nho,g.chu_ky)
