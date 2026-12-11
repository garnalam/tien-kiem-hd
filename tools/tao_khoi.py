"""Tu hinh pixel goc tao ban do khoi (normal map) va mesh .obj; hinh pixel giu nguyen.
   python tools/tao_khoi.py <thu-muc-project>   (can Pillow, numpy, scipy)"""
import sys,os,numpy as np
from PIL import Image
from scipy import ndimage as nd
G=sys.argv[1]; U=1/24; DOC=1.19      # 24 px = 1 don vi; DOC bu do lun do camera nhin cheo 33 do
def imp(p,normal=False):
    open(p+'.import','w',newline='\n').write('[remap]\n\nimporter="texture"\ntype="CompressedTexture2D"\n\n[params]\n\ncompress/mode=0\nmipmaps/generate=false\nprocess/fix_alpha_border=true\ncompress/normal_map=%d\ndetect_3d/compress_to=0\n'%(1 if normal else 2)) if not os.path.exists(p+'.import') else None
def phap_tuyen(h,p,k):
    gy,gx=np.gradient(h); n=np.dstack([-gx*k,gy*k,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    Image.fromarray(((n*.5+.5)*255).astype(np.uint8)).save(p); imp(p,True)
def doc(p):
    a=np.array(Image.open(p).convert('RGBA')); a[a[...,3]<128]=0; a[...,3]=np.where(a[...,3]>0,255,0); return a
lum=lambda c:c@np.array([.3,.59,.11])
class Obj:
    def __init__(s): s.v=[];s.t=[];s.n=[];s.f=[]
    def quad(s,P,T,N):   # nguoc chieu kim dong ho nhin tu phia truoc
        b=len(s.v); s.v+=P; s.t+=T; s.n+=N; s.f+=[(b,b+1,b+2),(b,b+2,b+3)]
    def save(s,p):
        with open(p,'w',newline='\n') as o:
            for x in s.v:o.write('v %.4f %.4f %.4f\n'%tuple(x))
            for x in s.t:o.write('vt %.5f %.5f\n'%tuple(x))
            for x in s.n:o.write('vn %.4f %.4f %.4f\n'%tuple(x))
            for f in s.f:o.write('f '+' '.join('%d/%d/%d'%(i+1,i+1,i+1) for i in f)+'\n')
def nm(x,y,z): l=(x*x+y*y+z*z)**.5; return (x/l,y/l,z/l)
# --- phong tron: cay, tuong, den...   R = do phong toi da (px), st = buoc luoi
def phong(a,R,st):
    H,W=a.shape[:2]; m=np.pad(a[...,3]>0,st*2); d=np.minimum(nd.distance_transform_edt(m),R)
    z=np.sqrt(np.clip(1-(1-d/R)**2,0,1))*R*.85
    if R>=16: L=np.pad(lum(a[...,:3]/255.),st*2); z+=nd.gaussian_filter(np.where(m,L,0),3)*R*.35
    z*=np.clip((H+st*2-np.arange(z.shape[0]))/(.3*H)-.2,0,1)[:,None]   # chan ap sat mat dat
    z=nd.gaussian_filter(z,1.5); o=Obj(); gy,gx=np.gradient(nd.gaussian_filter(z,2)); s=st*2
    ys=list(range(0,H,st))+[H]; xs=list(range(0,W,st))+[W]
    def P(x,y): return ((x-W/2)*U,(H-y)*U*DOC,z[y+s,x+s]*U)
    def N(x,y): return nm(-gx[y+s,x+s],gy[y+s,x+s]+.15,1)
    for y0,y1 in zip(ys,ys[1:]):
        for x0,x1 in zip(xs,xs[1:]):
            if not a[max(0,y0-1):y1+1,max(0,x0-1):x1+1,3].any(): continue
            q=[(x0,y1),(x1,y1),(x1,y0),(x0,y0)]; o.quad([P(*c) for c in q],[(c[0]/W,1-c[1]/H) for c in q],[N(*c) for c in q])
    return o
# --- nha: doan = [(hang tren, hang duoi, loai)] tu duoi len; w tuong, r mai nga sau, s bac them
def nha(a,doan,tron=0,day=2.0):
    H,W=a.shape[:2]; o=Obj(); bac=[e for e in doan if e[2]=='s']; z=sum((b-t)*1.07*U for t,b,_ in bac); y=0.; truoc=None
    cong=lambda x:(1-(min(1,abs(x-W/2)/(W/2)))**2)**.5*tron-tron if tron else 0.
    cols=list(np.linspace(0,W,17)) if tron else [0,W]
    for t,b,k in doan:
        if k=='r' and truoc in('w','s'): z+=.35
        dy,dz={'w':(DOC,0),'r':(.7,-.75),'s':(.5,-1.07)}[k]; n=nm(0,-dz,dy)
        Y=lambda r:y+(b-r)*dy*U
        Zr=lambda r:z+(b-r)*dz*U
        for x0,x1 in zip(cols,cols[1:]):
            c=[(x0,b),(x1,b),(x1,t),(x0,t)]
            def N(x): q=(x-W/2)/(W/2); return nm(n[0]+(q*.9 if tron else 0),n[1],n[2])
            o.quad([((x-W/2)*U,Y(r),Zr(r)+cong(x)) for x,r in c],[(x/W,1-r/H) for x,r in c],[N(x) for x,_ in c])
        # mat ben
        for r in range(t,b):
            xs=np.flatnonzero(a[r,:,3])
            if not len(xs): continue
            dep=day if k=='w' else .35
            for x,sg,tx in((xs[0],-1,xs[0]+1.5),(xs[-1]+1,1,xs[-1]-.5)):
                zz=lambda q:Zr(q)+cong(x)
                f=((x-W/2)*U-sg*.01); A,B=(f,Y(r+1),zz(r+1)),(f,Y(r),zz(r)); A2,B2=(f,A[1],A[2]-dep),(f,B[1],B[2]-dep); T=[(tx/W,1-(r+.5)/H)]*4
                o.quad([A,A2,B2,B] if sg>0 else [A2,A,B,B2],T,[(sg,0,0)]*4)
        y+=(b-t)*dy*U; z+=(b-t)*dz*U; truoc=k
    return o
C=G+'/canh/'
def vat(k,mk):
    a=doc(C+k+'.png'); phap_tuyen(nd.gaussian_filter(lum(a[...,:3]/255.),.6)*2.5,f'{C}khoi/{k}_n.png',1.)
    o=mk(a); o.save(f'{C}khoi/{k}.obj'); print(k,len(o.f),'tam giac cao %.1f'%max(p[1] for p in o.v),'z %.1f..%.1f'%(min(p[2] for p in o.v),max(p[2] for p in o.v)))
for k in('thong','phong','cay_to','cay_co','cay_hoa'): vat(k,lambda a:phong(a,24,4))
for k,R in(('bui',13),('hoa_do',13),('den_da',4),('su_tu',4),('hang_vai',4),('sap_hang',6)): vat(k,lambda a:phong(a,R,2))
vat('lau',lambda a:nha(a,[(190,203,'s'),(150,190,'w'),(130,150,'r'),(105,130,'w'),(0,105,'r')]))
vat('nha',lambda a:nha(a,[(55,100,'w'),(8,55,'r'),(0,8,'w')]))
vat('nha_nho',lambda a:nha(a,[(92,134,'w'),(0,92,'r')]))
vat('dinh',lambda a:nha(a,[(100,119,'s'),(55,100,'w'),(0,55,'r')],tron=1.4,day=.3))
# --- nhan vat
a=doc(G+'/nhan_vat/nhan_vat_chinh.png'); m=a[...,3]>0
h=nd.gaussian_filter(np.sqrt(np.clip(nd.distance_transform_edt(m),0,7)/7)*7,.9)+nd.gaussian_filter(np.where(m,lum(a[...,:3]/255.),0),.7)*2
phap_tuyen(h,G+'/nhan_vat/nhan_vat_khoi.png',.8)
