"""Chuyen cac bang AI ve theo bang tu the (gen_ai/dau_vao/tt/kim1_nam_tt_<dong tac>.webp)
-> bang di chuyen kim1_nam cung bo cuc nhan_vat/di_chuyen.png (9 hang x 8 khung, o 72x72).
- Moi bang quy ve CUNG MOT CO NGUOI: so tung khung voi khung tuong ung cua bang tu the mau (nhan vat goc) x C.
- Moi khung: luong tu hoa ve BANG MAU CHUNG, roi lay mau theo o (moi o 1 mau chiem da so, trong so o giua),
  do lech luoi chon tu dong cho net nhat (AI ve luoi pixel khong deu).
- Dat vao o: chan cham dung cho chan nhan vat goc, dau cung vi tri ngang -> giu nguyen nhun, buoc cua chuyen dong goc.
Chay: python tools/lam_bo_tt.py  -> gen_ai/ket_qua/kim1_nam/di_chuyen.png, bang_mau.png, bao_cao.txt"""
import sys, os, json, numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
sys.argv=sys.argv[:1]; exec(open('tools/chuan_hoa_gen.py',encoding='utf8').read().split("if __name__")[0])
DV='gen_ai/dau_vao/tt/kim1_nam_tt_%s.webp'; RA='gen_ai/ket_qua/kim1_nam/'
HANG=['dung_len','dung_xuong','dung_ngang','di_len','di_xuong','di_ngang','chay_len','chay_xuong','chay_ngang']
NGANG={'dung_ngang','di_ngang','chay_ngang'}      # bang AI quay phai; nhan vat goc quay trai -> lat khi ghep
O=72; C=1.0; SO_MAU=36   # C: ti le chieu cao so voi khung nhan vat goc cung vi tri
GOC=Image.open('nhan_vat/di_chuyen.png').convert('RGBA')
KC=np.array([.9,1.2,.7])

def khung_goc(h,k):
    f=GOC.crop((k*O,h*O,(k+1)*O,(h+1)*O))
    return f.transpose(Image.FLIP_LEFT_RIGHT) if HANG[h] in NGANG else f

def neo(a):
    """(day chan y, tam dau x, cao) cua 1 khung RGBA"""
    m=a[...,3]>0; ys=np.nonzero(m.any(1))[0]; y0,y1=ys[0],ys[-1]
    top=m[y0:y0+max(2,(y1-y0)//3)]; return y1,np.nonzero(top)[1].mean(),y1-y0+1

VT={}   # vi tri (y,x) goc moi hinh trong anh nguon
def tach_bang(p):
    im=Image.open(p); a=np.array(im.convert('RGB')); m=tach_nen(im)
    m=nd.binary_opening(m,iterations=1)|(m&nd.binary_erosion(m))
    lb,n=nd.label(nd.binary_closing(m,iterations=4)); sz=nd.sum(m,lb,range(1,n+1))
    ds=[(s,i+1) for i,s in enumerate(nd.find_objects(lb)) if sz[i]>sz.max()*.25]
    H=a.shape[0]; ds.sort(key=lambda t:(int((t[0][0].start+t[0][0].stop)/2>H/2),t[0][1].start))
    out=[]
    for s,i in ds:
        mm=(lb[s]==i)&m[s]; out.append((a[s],mm)); VT.setdefault(p,[]).append((s[0].start,s[1].start))
    return out

CAO_CHUAN=58          # = chieu cao nhan vat goc khi dung
DO={}
def do_bang(ds):
    """(be ngang dau = hang rong nhat trong 24% tren cung, chieu cao) - trung vi 8 khung, don vi px anh nguon"""
    w=[];hh=[]
    for a,m in ds:
        ys=np.nonzero(m.any(1))[0]; h=ys[-1]-ys[0]+1; xs=np.nonzero(m[ys[0]:ys[0]+int(h*.24)].any(0))[0]
        w.append(xs[-1]-xs[0]+1); hh.append(h)
    return float(np.median(w)),float(np.median(hh))

def tinh_co(bang_cac):
    """Co o anh (px nguon / 1 px sprite) cho tung bang.
    Trong 1 nhom huong (truoc/sau/ngang): dung - di - chay giu CUNG CO DAU (mat khong phinh/co khi doi dong tac).
    Nhom truoc/sau: tu the dung cao dung CAO_CHUAN.
    Nhom ngang (chua co bang dung_ngang): AI ve than dai hon -> lay trung binh nhan giua 'dau bang mat truoc' va 'di ngang cao CAO_CHUAN'."""
    for t,ds in bang_cac.items(): DO[t]=list(do_bang(ds))
    co={}; dau_t={}
    for nhom,dung in (('len','dung_len'),('xuong','dung_xuong')):
        ref=dung if dung in DO else next((x for x in DO if x.endswith(nhom)),None)
        if ref is None: continue
        P0=DO[ref][1]/CAO_CHUAN; dau_t[nhom]=DO[ref][0]/P0
    tr=np.mean(list(dau_t.values()))
    if 'dung_ngang' in DO: dau_t['ngang']=DO['dung_ngang'][0]/(DO['dung_ngang'][1]/CAO_CHUAN)
    elif 'di_ngang' in DO: dau_t['ngang']=np.sqrt(tr*DO['di_ngang'][0]/(DO['di_ngang'][1]/CAO_CHUAN))
    for t in DO:
        nhom=t.split('_')[1]; co[t]=DO[t][0]/dau_t[nhom]; DO[t].append(co[t]); DO[t].append(DO[t][1]/co[t])
    return co

def bang_do(f):
    """(hang, tam x) cua bang do vang: hang nhieu pixel vang sang nhat trong 45% tren cung"""
    r,g,b=[f[...,i].astype(int) for i in range(3)]; v=(f[...,3]>0)&(r>200)&(g>165)&(b<140)
    lim=int(f.shape[0]*.45); cnt=v[:lim].sum(1); y=int(cnt.argmax())
    xs=np.nonzero(v[max(0,y-1):y+2].any(0))[0]
    return y,(xs.min()+xs.max())/2

def lam_bang_mau(ds):
    px=np.concatenate([a[m] for a,m in ds]).astype(float)
    rng=np.random.default_rng(3); s=px[rng.choice(len(px),min(len(px),80000),replace=False)]
    cen,lb=kmeans2(s*KC,SO_MAU,minit='++',seed=3,iter=50)
    bang=np.array([np.median(s[lb==i],0) for i in range(SO_MAU) if (lb==i).sum()>40]).round().astype(np.uint8)
    return bang[np.argsort(bang.astype(int)@[3,6,1])]

def luong_tu(a,bang):
    f=a.reshape(-1,3).astype(float)*KC; b=bang.astype(float)*KC
    d=(f*f).sum(1)[:,None]-2*f@b.T+(b*b).sum(1)[None]; return d.argmin(1).reshape(a.shape[:2])

def lay_mau(q,m,P,nb):
    """q chi so mau, m mat na -> anh chi so (-1 trong), chon do lech luoi net nhat"""
    H,W=q.shape; yy,xx=np.mgrid[:H,:W]; best=None
    for oy in np.linspace(0,P,6,endpoint=False):
        for ox in np.linspace(0,P,6,endpoint=False):
            bx=np.floor((xx+ox)/P).astype(int); by=np.floor((yy+oy)/P).astype(int); w_=bx.max()+1; h_=by.max()+1
            cx=(bx+.5)*P-ox; cy=(by+.5)*P-oy; wt=np.clip(1.6-np.maximum(abs(xx+.5-cx),abs(yy+.5-cy))/(P/2),.25,None)
            bid=(by*w_+bx).ravel()
            cov=np.bincount(bid,weights=(m*wt).ravel(),minlength=h_*w_); tot=np.bincount(bid,weights=wt.ravel(),minlength=h_*w_)
            hist=np.bincount(bid[m.ravel()]*nb+q.ravel()[m.ravel()],weights=wt.ravel()[m.ravel()],minlength=h_*w_*nb).reshape(-1,nb)
            mode=hist.argmax(1); purity=hist.max(1).sum()/max(1e-9,hist.sum())
            if best is None or purity>best[0]:
                idx=np.where(cov/np.maximum(tot,1e-9)>=.5,mode,-1).reshape(h_,w_); best=(purity,idx)
    return best[1]

def tam_median(a,m,P,r=.22):
    """moi o PxP lay trung vi vung giua (bo vien o, noi AI ve nhoe) -> (h,w,4)"""
    H,W=m.shape; h=int(H/P)+1; w=int(W/P)+1; o=np.zeros((h,w,4),np.uint8)
    for j in range(h):
        cy=(j+.5)*P; y0,y1=max(0,int(cy-r*P)),int(np.ceil(cy+r*P))
        for i in range(w):
            cx=(i+.5)*P; x0,x1=max(0,int(cx-r*P)),int(np.ceil(cx+r*P))
            mm=m[y0:y1,x0:x1]
            if mm.size and mm.mean()>=.5: o[j,i,:3]=np.median(a[y0:y1,x0:x1][mm],0); o[j,i,3]=255
    # lap lo kim (<=2px bi bao kin) bang trung vi mau 8 o quanh; lo lon hon la khe that (giua chan, quanh dai bang do)
    al=o[...,3]>0; lb,n=nd.label(nd.binary_fill_holes(al)&~al)
    for i in range(1,n+1):
        ys,xs=np.nonzero(lb==i)
        if len(ys)>2: continue
        for y,x in zip(ys,xs):
            q=o[max(0,y-1):y+2,max(0,x-1):x+2].reshape(-1,4); q=q[q[:,3]>0]
            o[y,x,:3]=np.median(q[:,:3],0); o[y,x,3]=255
    return o

def don(idx,lan=2):
    for _ in range(lan):
        n=idx.copy(); H,W=idx.shape
        p=np.pad(idx,1,constant_values=-1)
        for y in range(H):
            for x in range(W):
                v=idx[y,x]
                if v<0: continue
                nb=np.delete(p[y:y+3,x:x+3].ravel(),4)
                if not (nb==v).any():
                    c=nb[nb>=0]
                    if len(c)>=5: n[y,x]=np.bincount(c).argmax()
                    elif len(c)<=1: n[y,x]=-1
        idx=n
    return idx

def vien(idx,bang):
    m=idx>=0; ngoai=m&~nd.binary_erosion(m,structure=[[0,1,0],[1,1,1],[0,1,0]],border_value=0)
    sang=bang.astype(int)@[3,6,1]; toi=sang<=sang[0]+(sang[-1]-sang[0])*.22
    out=idx.copy(); out[ngoai&~toi[np.where(m,idx,0)]]=0; return out

def ve(idx,bang):
    o=np.zeros(idx.shape+(4,),np.uint8); m=idx>=0; o[m,:3]=bang[idx[m]]; o[m,3]=255; return o

def main():
    os.makedirs(RA,exist_ok=True); bang_cac={}; bc=[]
    for t in HANG:
        if os.path.exists(DV%t): bang_cac[t]=tach_bang(DV%t)
    bang=lam_bang_mau([f for ds in bang_cac.values() for f in ds])
    Image.fromarray(ve(np.arange(len(bang))[None],bang)).resize((len(bang)*16,16),Image.NEAREST).save(RA+'bang_mau.png')
    co_o=tinh_co(bang_cac); bc.append('co dau nguon / cao nguon -> o anh: '+json.dumps({t:[round(x,2) for x in v] for t,v in DO.items()}))
    tam=Image.new('RGBA',(O*8,O*9),(0,0,0,0)); dl={}
    for h,t in enumerate(HANG):
        if t not in bang_cac: bc.append(f'{t}: CHUA CO anh'); continue
        ds=bang_cac[t]
        if len(ds)!=8: bc.append(f'{t}: tim thay {len(ds)} hinh, can 8'); continue
        goc=[np.array(khung_goc(h,k)) for k in range(8)]
        P=co_o[t]
        cao=[];dau=[];khung=[];goc_xy=[]
        def lam(k,Pk):
            a,m=ds[k]; n=tam_median(a,m,Pk); idx=np.where(n[...,3]>0,luong_tu(n[...,:3],bang),-1); idx=vien(idx,bang)   # khong dung don(): mat, bang do chi rong 1px
            ys,xs=np.nonzero(idx>=0); return ve(idx[ys.min():ys.max()+1,xs.min():xs.max()+1],bang),ys.min(),xs.min()
        Pk=[P]*8
        if t.startswith('dung'):
            # dung tho: 8 khung gan nhu cung tu the -> chuan hoa co TUNG KHUNG theo khoang bang do -> day chan,
            # nhip tho (co/gian) lay dung theo nhan vat goc
            L=[];
            for k in range(8): f,_,_=lam(k,P); L.append(f.shape[0]-1-bang_do(f)[0])
            hl=[neo(g)[2] for g in goc]; Lt=[np.median(L)*hl[k]/np.median(hl) for k in range(8)]
            Pk=[P*L[k]/Lt[k] for k in range(8)]
        for k,g in enumerate(goc):
            f,ty,tx=lam(k,Pk[k]); khung.append(f); cao.append(f.shape[0])
            sy,sx=VT[DV%t][k]; goc_xy.append((sy/Pk[k]+ty, sx/Pk[k]+tx))      # goc khung, don vi px sprite, toa do bang nguon
            mm=f[...,3]>0; dau.append(int(mm[:int(f.shape[0]*.35)].sum(1).max()))
        # CAN KHUNG theo dung vi tri AI ve trong o cua no (AI tu ve nhun / bay nguoi khop voi dang chan):
        #  doc: so voi duong dat cua hang (trung vi day chan 4 hinh); dong tac dung -> chan luon cham dat
        #  ngang: tam bang do so voi trung vi cot. Ca dong tac dat sao cho trung vi chan/dau trung nhan vat goc.
        bd=[bang_do(f) for f in khung]; ng=[neo(g) for g in goc]
        day=[goc_xy[k][0]+khung[k].shape[0] for k in range(8)]; nen_h=[np.median(day[r*4:r*4+4]) for r in (0,1)]
        bx=[goc_xy[k][1]+bd[k][1] for k in range(8)]; cot=[np.median([bx[c],bx[c+4]]) for c in range(4)]
        Yg=np.median([x[0] for x in ng])+1; Xh=np.median([x[1] for x in ng]); cxh=np.median([neo(f)[1]-bd[k][1] for k,f in enumerate(khung)])
        dys=[];dxs=[]
        for k,f in enumerate(khung):
            ry=goc_xy[k][0]-nen_h[k//4]
            dys.append(int(round(Yg+ry))); dxs.append(int(round(ng[k][1]-cxh-bd[k][1])))   # ngang: bang do bam dau nhan vat goc (khong lac)
        if t.startswith('dung'): dys=[int(Yg-khung[k].shape[0]) for k in range(8)]     # dung: chan luon cham dat
        for k,f in enumerate(khung):
            c_=np.zeros((O,O,4),np.uint8); dx,dy=dxs[k],dys[k]
            H_,W_=f.shape[:2]; y0,x0=max(0,dy),max(0,dx); y1,x1=min(O,dy+H_),min(O,dx+W_)
            sub=f[y0-dy:y1-dy,x0-dx:x1-dx]; mk=sub[...,3]>0; c_[y0:y1,x0:x1][mk]=sub[mk]
            if t in NGANG: c_=c_[:,::-1]
            tam.alpha_composite(Image.fromarray(c_),(k*O,h*O))
            if dy<0 or dx<0 or dx+W_>O or dy+H_>O: bc.append(f'{t} khung {k}: TRAN O ({dx},{dy},{W_}x{H_})')
        bc.append(f'{t}: bang do y {[int(dys[k]+bd[k][0]) for k in range(8)]} x {[round(dxs[k]+bd[k][1],1) for k in range(8)]}  day chan {[int(dys[k]+khung[k].shape[0]-1) for k in range(8)]}')
        dl[t]=dict(P=round(float(P),2),cao=cao,dau=dau)
        bc.append(f'{t}: o anh {[round(x,2) for x in Pk]}px  cao {[int(c) for c in cao]}  dau {dau}')
    tam.save(RA+'di_chuyen_tho.png'); import importlib.util as iu; sp=iu.spec_from_file_location('k','tools/khoa_chi_tiet.py'); km=iu.module_from_spec(sp); sp.loader.exec_module(km); km.main(); open(RA+'bao_cao.txt','w',encoding='utf8').write('\n'.join(bc)); print('\n'.join(bc))
main()
