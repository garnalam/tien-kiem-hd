"""Khoa chi tiet giua cac khung (chong 'soi hinh'): AI ve lai tung khung nen toc/mat doi lien tuc.
Moi huong (len/xuong/ngang) chon 1 DAU CHUAN (khung giong cac khung khac nhat, lay tu chinh anh AI),
dan dau do vao moi khung theo vi tri bang do vang. Chi dung pixel AI ve, khong ve them.
Vao: gen_ai/ket_qua/kim1_nam/di_chuyen_tho.png  Ra: di_chuyen.png"""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
K='gen_ai/ket_qua/kim1_nam/'; O=72
H=['dung_len','dung_xuong','dung_ngang','di_len','di_xuong','di_ngang','chay_len','chay_xuong','chay_ngang']
def bang_do(c):
    r,g,b=[c[...,i].astype(int) for i in range(3)]; v=(c[...,3]>0)&(r>200)&(g>165)&(b<140)
    ys=np.nonzero(c[...,3].any(1))[0]; top=ys[0]; lim=top+int((ys[-1]-top)*.45)
    cnt=v[:lim].sum(1); y=int(cnt.argmax()); xs=np.nonzero(v[max(0,y-1):y+2].any(0))[0]
    return y,int(round((xs.min()+xs.max())/2))
def co(c,y): # chieu rong hinh tai hang y
    xs=np.nonzero(c[y,:,3])[0]; return 0 if len(xs)==0 else xs[-1]-xs[0]+1
def cat_co(c,by):
    """hang co (giua cam va vai): hang hep nhat tu bang do +8 den +18"""
    rs=range(by+8,min(O,by+19)); return min(rs,key=lambda y:(co(c,y),y))
def dau(c,by,cut): m=np.zeros(c.shape[:2],bool); m[:cut]=c[:cut,:,3]>0; return m
def main():
    a=np.array(Image.open(K+'di_chuyen_tho.png').convert('RGBA')); out=a.copy()
    for huong in ('len','xuong','ngang'):
        cells=[(h,k) for h,t in enumerate(H) if t.endswith(huong) for k in range(8) if a[h*O:h*O+O,k*O:k*O+O,3].any()]
        C={hk:a[hk[0]*O:hk[0]*O+O,hk[1]*O:hk[1]*O+O] for hk in cells}; B={hk:bang_do(C[hk]) for hk in cells}
        CUT={hk:cat_co(C[hk],B[hk][0]) for hk in cells}
        # chuan hoa dau ve goc bang do de so: mat na dau dich ve (by,bx) -> (20,36)
        def dm(hk):
            c=C[hk]; by,bx=B[hk]; m=dau(c,by,CUT[hk]); return np.roll(np.roll(m,20-by,0),36-bx,1)
        M={hk:dm(hk) for hk in cells}
        tot=lambda hk: sum((M[hk]^M[o]).sum() for o in cells)
        ref=min(cells,key=tot); rc=C[ref]; rby,rbx=B[ref]; rcut=CUT[ref]
        print(huong,'dau chuan lay tu',H[ref[0]],'khung',ref[1]+1,' cat co o bang do+%d'%(rcut-rby))
        src=rc[:rcut]; sy,sx=np.nonzero(src[...,3]>0); scol=src[sy,sx,:3].astype(int)
        DX={}
        for hk in cells:
            c=C[hk].copy()
            # tim vi tri dau cu: so khop MAU tung pixel cua dau chuan voi khung (+-15px), khong dua vao bang do
            best=None; ca=c[...,:3].astype(int); al=c[...,3]>0
            for dy in range(-15,16):
                for dx in range(-15,16):
                    ty,tx=sy+dy,sx+dx; ok=(ty>=0)&(ty<O)&(tx>=0)&(tx<O)
                    if ok.mean()<.95: continue
                    t_y,t_x=ty[ok],tx[ok]; on=al[t_y,t_x]
                    hop=(np.abs(ca[t_y,t_x]-scol[ok]).sum(1)<90)&on
                    sc=hop.sum()-(~on).sum()
                    if best is None or sc>best[0]: best=(sc,dy,dx)
            _,dy,dx=best; cut=rcut+dy; DX[hk]=(dy,dx)
            # xoa dau cu (tren duong cat), dan dau chuan
            c[:max(0,cut)]=0
            src=rc[:rcut]; ys,xs=np.nonzero(src[...,3]>0); ty,tx=ys+dy,xs+dx; ok=(ty>=0)&(ty<O)&(tx>=0)&(tx<O)&(ty<cut)
            c[ty[ok],tx[ok]]=src[ys[ok],xs[ok]]
            # bo manh roi (mau dai bang do cu sot lai)
            lb,n=nd.label(c[...,3]>0,structure=np.ones((3,3)))
            if n>1:
                sz=nd.sum(np.ones(lb.shape),lb,range(1,n+1)); keep=[i+1 for i,v in enumerate(sz) if v>=max(8,sz.max()*.02)]
                c[~np.isin(lb,keep)]=0
            out[hk[0]*O:hk[0]*O+O,hk[1]*O:hk[1]*O+O]=c
        # can ngang: dau (da khoa, biet chinh xac vi tri) di dung theo dau nhan vat goc tung khung
        g=np.array(Image.open('nhan_vat/di_chuyen.png').convert('RGBA'))
        for h in sorted({hk[0] for hk in cells}):
            ks=[k for (hh,k) in cells if hh==h]
            hx=[]
            for k in ks:
                m=g[h*O:h*O+O,k*O:k*O+O,3]>0; ys=np.nonzero(m.any(1))[0]; hx.append(np.nonzero(m[ys[0]:ys[0]+(ys[-1]-ys[0])//3])[1].mean())
            dxs=[DX[(h,k)][1] for k in ks]; md=np.median(dxs); mh=np.median(hx)
            for k,x0,hxk in zip(ks,dxs,hx):
                sh=int(round(md+hxk-mh))-x0
                if sh:
                    cel=out[h*O:h*O+O,k*O:k*O+O].copy(); n=np.zeros_like(cel)
                    if sh>0: n[:,sh:]=cel[:,:-sh]
                    else: n[:,:sh]=cel[:,-sh:]
                    out[h*O:h*O+O,k*O:k*O+O]=n
            print(' ',H[h],'dau x',[int(round(md+hxk-mh)) for hxk in hx],' doi',[int(round(md+hxk-mh))-x0 for x0,hxk in zip(dxs,hx)])
    nhun(out)
    tho(out)
    got(out)
    Image.fromarray(out).save(K+'di_chuyen.png')

def vi_tri_dau(a,h,cao):
    """do nhun dau tung khung so voi khung 0 (khop mau dau khung 0, +-6px)"""
    o=lambda k:a[h*O:h*O+O,k*O:k*O+O].astype(int)
    c0=o(0); ys=np.nonzero(c0[...,3].any(1))[0]; t0=ys[0]; R=c0[t0:t0+cao]; out=[]
    for k in range(8):
        c=o(k); best=None
        for dy in range(-6,7):
            for dx in range(-6,7):
                if t0+dy<0 or t0+dy+cao>O: continue
                S=np.roll(c,-dx,1)[t0+dy:t0+dy+cao]; m=(S[...,3]>0)|(R[...,3]>0)
                sc=((np.abs(S-R).sum(2)>40)&m).sum()/m.sum()
                if best is None or sc<best[0]: best=(sc,dy)
        out.append(best[1])
    return out

def nhun(out):
    """Di/chay: than tren (dau, vai, tay, that lung) nhun DUNG NHIP dau nhan vat goc; chan giu cho AI ve.
    Than tren dich xuong thi de len hang tren cung cua chan (chan khuyu lai); dich len thi keo dai hang hong o hong."""
    g=np.array(Image.open('nhan_vat/di_chuyen.png').convert('RGBA'))
    for h,t in enumerate(H):
        if t.startswith('dung') or not out[h*O:h*O+O,0:O,3].any(): continue
        dg=vi_tri_dau(g,h,20); dm=vi_tri_dau(out,h,24)
        lech=[a-b for a,b in zip(dg,dm)]; c=int(np.round(np.median(lech))); sua=[x-c for x in lech]
        for k in range(8):
            d=sua[k]
            if d==0: continue
            cel=out[h*O:h*O+O,k*O:k*O+O].copy(); by,_=bang_do(cel)
            red=[((cel[y,:,0]>150)&(cel[y,:,1]<90)&(cel[y,:,3]>0)).sum() for y in range(O)]
            lo=by+12; hi=min(O-6,by+30)
            hong=max(range(lo,hi),key=lambda y:red[y])+1 if max(red[lo:hi])>3 else (lo+hi)//2   # duoi that lung
            n=cel.copy()
            if d>0:   # than tren xuong d px: de len d hang dau cua chan
                n[:hong+d]=0; n[d:hong+d][cel[:hong,:,3]>0]=cel[:hong][cel[:hong,:,3]>0]
                lo_=n[d:hong+d]; m=cel[:hong,:,3]>0
                lo_[~m]=np.where((n[d:hong+d,:,3]>0)[...,None],lo_,0)[~m]
                # phan chan bi than tren che: giu lai pixel chan neu than tren trong suot o do
                for y in range(hong,hong+d):
                    keep=(n[y,:,3]==0)&(cel[y,:,3]>0); n[y][keep]=cel[y][keep]
            else:     # than tren len |d| px: keo dai hang hong
                d=-d; n[:hong-d]=cel[d:hong]; n[hong-d:hong]=cel[hong-1]; n[:max(0,0)]=0
            out[h*O:h*O+O,k*O:k*O+O]=n
        print(' ',t,'nhun goc',dg,' truoc',dm,' sua than tren',sua)

def tho(out):
    """Dung (tho): 8 khung AI ve lai tung lan -> ao, hoa van nhap nhay. Lay 1 khung AI deu nhat (giong cac khung
    khac nhat) lam hinh duy nhat; dau + vai nhun theo dung nhip dinh dau cua nhan vat goc, chan dung yen."""
    g=np.array(Image.open('nhan_vat/di_chuyen.png').convert('RGBA'))
    for h,t in enumerate(H):
        if not t.startswith('dung'): continue
        C=[out[h*O:h*O+O,k*O:k*O+O].copy() for k in range(8)]
        if not C[0][...,3].any(): continue
        M=[]
        for c in C:
            by,bx=bang_do(c); M.append(np.roll(c[...,3]>0,36-bx,1))      # chan da cham dat cung hang
        ref=min(range(8),key=lambda i:sum((M[i]^M[j]).sum() for j in range(8)))
        top=[np.nonzero(g[h*O:h*O+O,k*O:k*O+O,3].any(1))[0][0] for k in range(8)]; b=[x-min(top) for x in top]
        c0=C[ref]; by,_=bang_do(c0); cut=cat_co(c0,by)
        red=[((c0[y,:,0]>150)&(c0[y,:,1]<90)&(c0[y,:,3]>0)).sum() for y in range(O)]
        sash=max(range(cut,O),key=lambda y:red[y]) if max(red[cut:])>3 else cut+(O-cut)//2
        for k in range(8):
            n=np.zeros_like(c0)
            for y in range(O):            # ve tu duoi len: chan giu nguyen, than nhun b/2, dau nhun b
                d=0 if y>=sash else (b[k]+1)//2 if y>=cut else b[k]
                if 0<=y+d<O:
                    m=c0[y,:,3]>0; n[y+d][m]=c0[y][m]
            out[h*O:h*O+O,k*O:k*O+O]=n
        print(t,'hinh goc: khung',ref+1,' nhip tho',b,' co',cut,' that lung',sash)

# ---------------- got: gom mau + don dom le (chay sau cung) ----------------
from scipy.cluster.vq import kmeans2
SO_MAU_GOT=20      # nhan vat goc dung 20 mau
KC=np.array([.9,1.2,.7])
def gom_mau(a,n=SO_MAU_GOT):
    """gom ve n mau; moi nhom lay MAU GOC dung nhieu nhat (khong pha mau moi)"""
    m=a[...,3]>0; cols,cnt=np.unique(a[m][:,:3],axis=0,return_counts=True)
    if len(cols)<=n: return a
    w=np.repeat(cols,np.maximum(1,cnt//20),axis=0).astype(float)
    c,_=kmeans2(w*KC,n,minit='++',seed=5,iter=60)
    lb=(((cols[:,None,:]-c[None]/KC)*KC)**2).sum(2).argmin(1)
    tam={i:cols[np.nonzero(lb==i)[0][np.argmax(cnt[lb==i])]] for i in set(lb)}
    bang={tuple(cols[j]):tam[lb[j]] for j in range(len(cols))}
    o=a.copy(); ys,xs=np.nonzero(m)
    o[ys,xs,:3]=np.array([bang[tuple(v)] for v in a[ys,xs,:3]]); return o
def don_dom(c,toi_da=2):
    """cum cung mau <= toi_da px nam han ben trong hinh, khong sat pixel toi (vien, mat) -> doi sang mau da so xung quanh"""
    q=c[...,:3].astype(int); al=c[...,3]>0; lum=q@np.array([.3,.59,.11]); toi=al&(lum<60)
    sat_toi=nd.binary_dilation(toi,np.ones((3,3)))
    trong=nd.binary_erosion(al,np.ones((3,3)),border_value=0)
    key=q[...,0]*65536+q[...,1]*256+q[...,2]; o=c.copy()
    for v in np.unique(key[al&~toi]):
        lb,n=nd.label((key==v)&al)
        for i in range(1,n+1):
            m=lb==i
            if m.sum()>toi_da or not trong[m].all() or sat_toi[m].any(): continue
            vien=nd.binary_dilation(m,np.ones((3,3)))&~m&al
            ks,dem=np.unique(key[vien],return_counts=True); k=ks[dem.argmax()]
            if dem.max()>=3: o[m,0],o[m,1],o[m,2]=k//65536,(k//256)%256,k%256
    return o
def got(out):
    out[...]=gom_mau(out)
    for h in range(9):
        for k in range(8):
            c=out[h*O:h*O+O,k*O:k*O+O]
            if c[...,3].any(): out[h*O:h*O+O,k*O:k*O+O]=don_dom(c)

if __name__=='__main__': main()
