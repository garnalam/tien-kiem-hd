"""Dung mo hinh 3D that (nha, cay, do vat) phu pixel goc -> canh/mo_hinh/*.obj + bang_mau.png
   python tools/mo_hinh.py <thu-muc-project>      (can Pillow, numpy)"""
import sys,os,math,random
import numpy as np
from PIL import Image
G=sys.argv[1]; C=G+'/canh/'; OUT=C+'mo_hinh/'; os.makedirs(OUT,exist_ok=True)
rnd=random.Random(3); rng=np.random.default_rng(3); V=lambda *a:np.array(a,float); pi=math.pi
def unit(v): v=np.asarray(v,float); return v/max(1e-9,np.linalg.norm(v))
src=lambda k:Image.open(f'{C}{k}.png').convert('RGBA')
# ---------- bang mau (atlas) ----------
AT=2048; atlas=Image.new('RGBA',(AT,AT)); cur=[0,0,0]; cache={}
def patch(im):
    w,h=im.size
    if cur[0]+w+2>AT: cur[0]=0; cur[1]+=cur[2]+2; cur[2]=0
    x,y=cur[0],cur[1]; assert y+h<AT,'day atlas'
    atlas.paste(im,(x,y)); cur[0]+=w+2; cur[2]=max(cur[2],h); return (x+.04,y+.04,x+w-.04,y+h-.04)
def crop(k,*b): 
    if (k,b) not in cache: cache[k,b]=patch(src(k).crop(b))
    return cache[k,b]
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
def ve(kieu,w,h):          # mang pixel tu ve, 20 px = 1 don vi
    W,H=max(2,round(w*20)),max(2,round(h*20)); key=(kieu,W,H)
    if key in cache: return cache[key]
    a=np.zeros((H,W,4),np.uint8); a[...,3]=255; yy,xx=np.mgrid[:H,:W]
    def pal(i,cols): a[...,:3]=np.array([hx(c) for c in cols])[np.clip(i,0,len(cols)-1)]
    n=rng.random((H,W))
    if kieu in NGOI:
        c=NGOI[kieu]; prof=np.array([0,1,2,3,4,3,2,1,0,0]); i=prof[xx%10]; i=np.where((yy%8==7)&(i>1),i-2,i); i=np.where((yy%8==0)&(i>2),i+1,i); i=np.where(yy>=H-3,np.where(xx%10<8,1,0),i); pal(i,c)
    elif kieu in GACH:
        c=GACH[kieu]; r=yy//6; off=(r%2)*6; bd=(yy%6==5)|((xx+off)%12==11); t=((xx+off)//12*7+r*13)%5; i=np.where(bd,0,1+(t>1)+(t>3)+(n>.85)); pal(i,c)
    elif kieu in GO:
        c=GO[kieu]; p=xx%6; i=np.where(p==0,0,1+((xx//6*5)%3==0)+(n>.8)); pal(i,c)
    elif kieu in TRON:
        c=TRON[kieu]; pal((n*len(c)*.999).astype(int),c)
    im=Image.fromarray(a); cache[key]=patch(im); return cache[key]
NGOI=dict(ngoi=['0c1626','1b2c40','31455a','56626e','8a8f94','a8acae'],ngoi_xanh=['0e2038','17395e','235a86','3577a6','5a9cc4','86bcd8'],ngoi_la=['16402c','1f5c3c','2f7c4c','4a9c5c','74b86a','a0d084'])
GACH=dict(da=['5e6664','98a09a','a8b0a8','bcc2b8','ccd0c4'],vua=['a8a48e','d8d4c0','e2dfcc','ecead8','f2f0e2'],da_toi=['1c2834','34465a','425870','54708c','6a88a4'])
GO=dict(go=['3a2014','6a4020','7e4e28','946034'],go_do=['5a1014','8e1c20','a62a28','c03a30'],go_toi=['1e120e','3a2218','4a2c1e','5a3826'])
TRON=dict(kem=['b8a880','c8bc98','d8d0b0','e4dcc0'],do=['8e1c20','a62a28','b83430'],cam=['b05a24','c86c2c','dc8038'],xam_la=['8ca48c','a4b8a0','bccab4','d0dccc'],ngoc=['1f8a80','2aa898','40c4b0'],vang=['e8b040','f4c860','ffe08c'],giay=['ffd880','ffe49c','fff0b8'],vo=['3a2418','50301e','684026','7c5030'],vo_sang=['5a3c2c','805638','a07448','b88c5c'],xam=['707874','868e88','9ca49c'],thung=['5a3416','784a20','94602c'],trang=['d8d4cc','eceae4','fffdf8'],dat=['7a5c38','8a6a42','9c7c50'],lam_nhat=['8ea4b8','a4b8c8','c0d0dc'])
# ---------- luoi ----------
CAM=V(0,.545,.839)
class M:
    def __init__(s): s.v=[];s.t=[];s.n=[];s.c=[];s.thong=False;s.vai=None          # 3 dinh lien tiep = 1 tam giac
    la=False
    def tri(s,p,t,n):
        f=np.cross(np.asarray(p[1],float)-p[0],np.asarray(p[2],float)-p[0]); huong=CAM if s.la else np.asarray(n[0],float)+n[1]+n[2]
        if np.dot(f,huong)<0: p,t,n=[[q[0],q[2],q[1]] for q in(p,t,n)]      # chieu mat khop phap tuyen, khong thi bi toi
        s.v+=p;s.t+=t;s.n+=n
        s.c+=[(1 if s.la or s.thong else 0,0 if s.vai is None else round(min(1,max(0,(s.vai-q[1])/1.9)),2)) for q in p]      # r: la dua, g: vai bay
    def quad(s,bl,br,tr,tl,r,n=None,uv=None):
        p=[np.asarray(q,float) for q in(bl,br,tr,tl)]; x0,y0,x1,y1=r
        t=uv or [(x0,y1),(x1,y1),(x1,y0),(x0,y0)]
        if n is None:
            f=np.cross(p[1]-p[0],p[3]-p[0]); 
            if np.linalg.norm(f)<1e-9: f=np.cross(p[2]-p[1],p[3]-p[1])
            n=[unit(f)]*4
        elif not isinstance(n,list): n=[unit(n)]*4
        s.tri([p[0],p[1],p[2]],[t[0],t[1],t[2]],[n[0],n[1],n[2]]); s.tri([p[0],p[2],p[3]],[t[0],t[2],t[3]],[n[0],n[2],n[3]])
    def box(s,c,size,kieu,truoc=None,tren=None):
        """c = tam day"""
        x,y,z=c; w,h,d=size; a,b=x-w/2,x+w/2; e,f=z+d/2,z-d/2; Y=y+h
        S=lambda W,H:ve(kieu,W,H)
        s.quad((a,y,e),(b,y,e),(b,Y,e),(a,Y,e),truoc or S(w,h)); s.quad((b,y,f),(a,y,f),(a,Y,f),(b,Y,f),S(w,h))
        s.quad((b,y,e),(b,y,f),(b,Y,f),(b,Y,e),S(d,h)); s.quad((a,y,f),(a,y,e),(a,Y,e),(a,Y,f),S(d,h))
        s.quad((a,Y,e),(b,Y,e),(b,Y,f),(a,Y,f),tren or S(w,d))
    def tru(s,c,r0,r1,h,kieu,n=8,nap=None,xoay=0,lech=(0,0)):
        """lang tru / thung / than cay"""
        x,y,z=c; A=[2*pi*i/n+xoay for i in range(n+1)]
        P=lambda a,r,yy,dx=0,dz=0:V(x+math.cos(a)*r+dx,yy,z-math.sin(a)*r+dz)
        for a,b in zip(A,A[1:]):
            nn=[V(math.cos(q),.15,-math.sin(q)) for q in(a,b,b,a)] if n>6 else None
            s.quad(P(a,r0,y),P(b,r0,y),P(b,r1,y+h,*lech),P(a,r1,y+h,*lech),ve(kieu,max(.2,2*pi*r0/n),h),nn)
            if r1>.02:
                R=ve(nap or kieu,max(.2,r1),max(.2,r1)); s.quad(P(a,r1,y+h,*lech),P(b,r1,y+h,*lech),V(x+lech[0],y+h,z+lech[1]),V(x+lech[0],y+h,z+lech[1]),R,V(0,1,0))
    def thanh(s,pts,r,kieu):
        """thanh vuong theo duong gap khuc"""
        for p,q in zip(pts,pts[1:]):
            p,q=np.asarray(p,float),np.asarray(q,float); d=unit(q-p); sd=unit(np.cross(d,V(0,1,0)) if abs(d[1])<.95 else V(1,0,0)); up=np.cross(sd,d); L=np.linalg.norm(q-p); c=[sd*r+up*r,-sd*r+up*r,-sd*r-up*r,sd*r-up*r]; R=ve(kieu,max(.15,2*r),L)
            for i in range(4):
                u,w=c[i],c[(i+1)%4]; n=unit(u+w); s.quad(p+u,p+w,q+w,q+u,R,n)
            s.quad(q+c[0],q+c[1],q+c[2],q+c[3],ve(kieu,max(.15,2*r),max(.15,2*r)),d); s.quad(p+c[0],p+c[3],p+c[2],p+c[1],ve(kieu,max(.15,2*r),max(.15,2*r)),-d)
    def mai(s,cx,cz,y,w,d,tw,td,h,kieu,up=.35,song='lam_nhat',bo=.11):
        """mai cong 4 phia: vien w x d -> dinh tw x td"""
        N,T=10,5
        def P(side,u,t):
            hw,hd=w/2+(tw/2-w/2)*t,d/2+(td/2-d/2)*t; yy=y+h*(.5*t+.5*t*t)+up*abs(u)**5*(1-t)**3
            x,z={'F':(u*hw,hd),'B':(-u*hw,-hd),'R':(hw,-u*hd),'L':(-hw,u*hd)}[side]; return V(cx+x,yy,cz+z)
        for sd in 'FBRL':
            W=w if sd in'FB' else d; run=(d-td)/2 if sd in'FB' else (w-tw)/2; x0,y0,x1,y1=ve(kieu,W,math.hypot(run,h)); tW=tw if sd in'FB' else td
            for i in range(N):
                for j in range(T):
                    u0,u1=-1+2*i/N,-1+2*(i+1)/N; t0,t1=j/T,(j+1)/T
                    X=lambda u,t:x0+(x1-x0)*(.5+u*.5*((W+(tW-W)*t)/W)); Y=lambda t:y1+(y0-y1)*t
                    q=[(u0,t0),(u1,t0),(u1,t1),(u0,t1)]; s.quad(*[P(sd,*k) for k in q],None or (x0,y0,x1,y1),None,[(X(*k),Y(k[1])) for k in q])
                q=P(sd,u0,0),P(sd,u1,0); dn=V(0,-.16,0); s.quad(q[0]+dn,q[1]+dn,q[1],q[0],ve('go_toi',.5,.16))
                s.quad(q[1]+dn,q[0]+dn,V(cx,y-.1,cz)*.4+q[0]*.6+dn*0,V(cx,y-.1,cz)*.4+q[0]*.6,ve('go_toi',.5,.5),V(0,-1,0))
        if song:
            for sd,u in(('F',1),('F',-1),('B',1),('B',-1)): s.thanh([P(sd,u,t/T)+V(0,.06,0) for t in range(T+1)],bo,song)
            if tw>.2 and td<.2: s.thanh([V(cx-tw/2-.1,y+h+.08,cz),V(cx+tw/2+.1,y+h+.08,cz)],bo*1.5,song)
    def mai_n(s,cx,cz,y,r,h,kieu,n=6,up=.4,song='kem',bo=.1,xoay=0):
        T,N=5,6
        def P(k,u,t):
            a0,a1=2*pi*k/n+xoay,2*pi*(k+1)/n+xoay; f=(1-t)*r; a=V(math.cos(a0)*f,0,-math.sin(a0)*f); b=V(math.cos(a1)*f,0,-math.sin(a1)*f); w=(u+1)/2
            return V(cx,y+h*(.45*t+.55*t*t)+up*abs(u)**4*(1-t)**3,cz)+a*(1-w)+b*w
        x0,y0,x1,y1=ve(kieu,2*r*math.sin(pi/n),math.hypot(r,h))
        for k in range(n):
            for i in range(N):
                for j in range(T):
                    u0,u1=-1+2*i/N,-1+2*(i+1)/N; t0,t1=j/T,(j+1)/T; q=[(u0,t0),(u1,t0),(u1,t1),(u0,t1)]
                    s.quad(*[P(k,*z) for z in q],(x0,y0,x1,y1),None,[(x0+(x1-x0)*(.5+z[0]*.5*(1-z[1])),y1+(y0-y1)*z[1]) for z in q])
                q=P(k,-1+2*i/N,0),P(k,-1+2*(i+1)/N,0); dn=V(0,-.13,0); s.quad(q[0]+dn,q[1]+dn,q[1],q[0],ve('go_toi',.5,.16))
            if song: s.thanh([P(k,-1,t/T)+V(0,.05,0) for t in range(T+1)],bo,song)
    def save(s,k):
        with open(f'{OUT}{k}.obj','w',newline='\n') as o:
            for p,c in zip(s.v,s.c):o.write('v %.3f %.3f %.3f %.2f %.2f 0\n'%(*p,*c))
            for t in s.t:o.write('vt %.6f %.6f\n'%(t[0]/AT,1-t[1]/AT))
            for n in s.n:o.write('vn %.3f %.3f %.3f\n'%tuple(n))
            for i in range(1,len(s.v)+1,3):o.write('f '+' '.join(f'{j}/{j}/{j}' for j in(i,i+1,i+2))+'\n')
MH={}
# ---------- nha ----------
def f():
    m=M(); w,h,d=6.4,3.0,4
    m.box((0,0,-d/2),(w+.3,.25,d+.3),'da'); m.box((0,0,-d/2),(w,h,d),'vua',truoc=crop('nha',14,57,122,98))
    m.box((0,.0,.35),(1.7,.16,.5),'da')
    m.mai(0,-d/2,h-.05,w+1.3,d+1.3,w-.6,.0,2.1,'ngoi',.4)
    for x in(-1,1):
        m.tru((x*(w/2+.35),h-.75,.45),.13,.19,.2,'do'); m.tru((x*(w/2+.35),h-.55,.45),.19,.11,.2,'do',nap='vang'); m.thanh([(x*(w/2+.35),h-.35,.45),(x*(w/2+.35),h+.1,.45)],.02,'go_toi')
    return m
MH['nha']=f()
def f():
    m=M(); w,h,d=4.2,3.1,4; m.box((0,0,-d/2),(w,h,d),'vua',truoc=crop('nha_nho',9,92,73,134)); m.box((0,0,-d/2),(w+.25,.3,d+.25),'da')
    H=2.4; hw=w/2+.55; T=6; z0,z1=.5,-d-.5; y0=h-.35
    g=lambda t:(hw*(1-t),y0+H*(.6*t+.4*t*t)+.3*(1-t)**4)
    x0,q0,x1,q1=ve('ngoi_xanh',z0-z1,math.hypot(hw,H))
    for sg in(1,-1):
        for j in range(T):
            (a,ya),(b,yb)=g(j/T),g((j+1)/T); v0,v1=q1+(q0-q1)*j/T,q1+(q0-q1)*(j+1)/T
            P=[(a*sg,ya,z0),(a*sg,ya,z1),(b*sg,yb,z1),(b*sg,yb,z0)]; U=[(x0,v0),(x1,v0),(x1,v1),(x0,v1)]
            if sg<0: P=[P[1],P[0],P[3],P[2]]; U=[U[1],U[0],U[3],U[2]]
            m.quad(*P,(x0,q0,x1,q1),None,U)
            for z,n in((.02,1),(-d-.02,-1)):
                ia,ib=min(a,w/2),min(b,w/2); L=[(0,ya-.12,z),(ia*sg,ya-.12,z),(ib*sg,yb-.12,z),(0,yb-.12,z)]; m.quad(*(L if sg*n>0 else [L[1],L[0],L[3],L[2]]),ve('go_toi',max(.3,ia),.4),V(0,0,n))
        for z in(z0,z1): m.thanh([(g(t/T)[0]*sg,g(t/T)[1]+.05,z) for t in range(T+1)],.12,'cam'); m.box((g(0)[0]*sg,g(0)[1]-.1,z),(.36,.36,.3),'ngoc')
    top=g(1)[1]; m.thanh([(0,top+.1,z0+.1),(0,top+.1,z1-.1)],.17,'cam'); m.box((0,top,z0+.1),(.36,.5,.3),'ngoc')
    m.thanh([(0,h,.06),(0,top-.1,.06)],.1,'cam'); m.thanh([(-w/2,h,.08),(w/2,h,.08)],.1,'cam')
    return m
MH['nha_nho']=f()
def f():
    m=M(); lau=src('lau')
    m.box((0,0,-3.2),(12.6,.55,7.4),'da')
    for i in range(3): m.box((0,0,.75+i*.33),(3.6,.55*(3-i)/3.3,.33),'da'); m.box((0,.005,.752+i*.33),(1.5,.55*(3-i)/3.3+.01,.335),'do')
    W=Image.new('RGBA',(162,36)); W.paste(lau.crop((22,150,184,186)))
    m.box((0,.55,-3.2),(11,2.7,5.6),'go_do',truoc=patch(W))
    for x in(-5.4,-3.3,3.3,5.4): m.tru((x,.55,-.15),.16,.16,2.7,'do')
    m.mai(0,-3.2,3.15,13.4,8,8.6,4.2,1.3,'ngoi',.55,'ngoc')
    u=lau.crop((24,105,64,130)); X=Image.new('RGBA',(160,25))
    for i in range(4): X.paste(u if i%2==0 else u.transpose(Image.Transpose.FLIP_LEFT_RIGHT),(i*40,0))
    m.box((0,4.2,-3.2),(8.4,1.9,4),'go_do',truoc=patch(X))
    m.mai(0,-3.2,6,10.6,6.2,6.4,0,2.5,'ngoi',.7,'xam_la',.16)
    for x in(-1,1): m.box((x*3.3,8.4,-3.2),(.5,.7,.4),'ngoc')
    m.tru((0,8.6,-3.2),.35,.2,.4,'cam'); m.tru((0,9,-3.2),.28,.02,.8,'ngoc')
    for x in(-1.9,1.9): m.tru((x,.55,.35),.17,.17,2.3,'do'); m.tru((x,.55,.35),.27,.22,.2,'da')
    m.mai(0,-.1,2.8,5,2.6,2.6,0,1.35,'ngoi',.4,'ngoc')
    m.box((0,2.45,.5),(2.4,.45,.12),'go_do'); m.box((0,2.52,.57),(1.4,.3,.02),'vang')
    return m
MH['lau']=f()
def f():
    m=M(); z=-2.3; m.tru((0,0,z),2.6,2.5,.25,'da',6); m.tru((0,.25,z),2.25,2.2,.22,'da',6)
    for a in range(6):
        t=a*pi/3; x,y=math.cos(t)*1.85,-math.sin(t)*1.85; m.tru((x,.47,z+y),.15,.13,2.3,'kem'); m.tru((x,.47,z+y),.24,.2,.18,'da')
        t2=t+pi/3; x2,y2=math.cos(t2)*1.85,-math.sin(t2)*1.85; m.thanh([(x,2.6,z+y),(x2,2.6,z+y2)],.12,'cam')
        if a!=4:
            m.thanh([(x,1.1,z+y),(x2,1.1,z+y2)],.07,'kem'); m.thanh([(x,.75,z+y),(x2,.75,z+y2)],.05,'kem')
    m.tru((0,.47,z),.5,.55,.55,'da',8)
    m.box((0,0,.15),(1.4,.15,.5),'da'); m.mai_n(0,z,2.75,2.85,2.0,'ngoi_xanh',6,.55,'kem',.13)
    m.tru((0,4.65,z),.3,.2,.25,'kem'); m.tru((0,4.9,z),.22,.02,.5,'vang'); return m
MH['dinh']=f()
def f():
    m=M(); m.box((0,0,0),(.85,.16,.85),'da_toi'); m.box((0,.16,0),(.6,.24,.6),'da_toi'); m.tru((0,.4,0),.22,.18,.5,'da_toi',6); m.box((0,.9,0),(.8,.14,.8),'da_toi')
    m.box((0,1.04,0),(.52,.5,.52),'giay')
    for x in(-.26,.26):
        for z in(-.26,.26): m.box((x,1.04,z),(.11,.5,.11),'da_toi')
    m.mai(0,0,1.5,1.35,1.35,.12,.12,.6,'ngoi_la',.22,'xam_la',.05); m.tru((0,2.08,0),.1,.02,.28,'trang',6); return m
MH['den_da']=f()
def f():        # su tu: khoi vuong nho nhu mo hinh dat nan
    m=M(); a=np.array(src('su_tu')); u=1/21; top=46; w=a.shape[1]; m.box((0,0,0),(28*u,.55,24*u),'da')
    Z=np.zeros((top+2,w+2),int)
    for r in range(top):
        xs=np.flatnonzero(a[r,:,3]>127)
        if len(xs):
            c,hw=(xs[0]+xs[-1])/2,(xs[-1]-xs[0])/2+.6
            for x in xs: Z[r+1,x+1]=1+round(min(hw,11)*max(0,1-((x-c)/hw)**2)**.5)
    for r in range(top):
        for x in range(w):
            d=Z[r+1,x+1]
            if not d: continue
            X0,X1=(x-w/2)*u,(x+1-w/2)*u; Y0=.55+(top-1-r)*u; Y1=Y0+u; z=d*u; k=crop('su_tu',x,r,x+1,r+1)
            m.quad((X0,Y0,z),(X1,Y0,z),(X1,Y1,z),(X0,Y1,z),k); m.quad((X1,Y0,-z),(X0,Y0,-z),(X0,Y1,-z),(X1,Y1,-z),k)
            for e,(pp,nn) in (((r+1,x),'L'),((r+1,x+2),'R'),((r,x+1),'T')) and [(Z[r+1,x],('L',0)),(Z[r+1,x+2],('R',0)),(Z[r,x+1],('T',0))]:
                if e>=d: continue
                for z0,z1 in((z,e*u),(-e*u,-z)):
                    if pp=='L': m.quad((X0,Y0,z1),(X0,Y0,z0),(X0,Y1,z0),(X0,Y1,z1),k,V(-1,0,0))
                    if pp=='R': m.quad((X1,Y0,z0),(X1,Y0,z1),(X1,Y1,z1),(X1,Y1,z0),k,V(1,0,0))
                    if pp=='T': m.quad((X0,Y1,z0),(X1,Y1,z0),(X1,Y1,z1),(X0,Y1,z1),k,V(0,1,0))
    return m
MH['su_tu']=f()
def f():
    m=M(); m.box((0,.25,-.6),(2.6,.75,1.2),'go',truoc=crop('sap_hang',21,80,70,92),tren=crop('sap_hang',28,74,64,80))
    for x in(-1.15,1.15):
        for z in(-.1,-1.1): m.box((x,0,z),(.2,.3,.2),'go')
    for x,z in((-.8,-.35),(0,-.3),(.8,-.35),(-.45,-.85),(.45,-.85)): m.tru((x,1,z),.28,.36,.36,'thung',8); m.tru((x,1.32,z),.31,.12,.16,'trang',8)
    for x in(-1.6,1.6):
        for z,h in((.15,2.75),(-1.45,3.25)): m.thanh([(x,0,z),(x,h,z)],.07,'go')
    x0,y0,x1,y1=crop('sap_hang',9,8,66,52); N=8
    def P(u,v): return V((u-.5)*3.6,3.2-.5*v-.55*math.sin(pi*u)*.5-.2*math.sin(pi*v)+.25*abs(2*u-1)**3,-1.6+1.95*v)
    for i in range(N):
        for j in range(N):
            q=[(i/N,(j+1)/N),((i+1)/N,(j+1)/N),((i+1)/N,j/N),(i/N,j/N)]; m.quad(*[P(*k) for k in q],(x0,y0,x1,y1),None,[(x0+(x1-x0)*k[0],y0+(y1-y0)*k[1]) for k in q])
    return m
MH['sap_hang']=f()
def f():
    m=M()
    for x in(-1.4,1.4):
        for z in(0,-1.2): m.thanh([(x,0,z),(x,2.9,z)],.08,'go'); m.tru((x,0,z),.22,.16,.14,'xam',6)
        m.thanh([(x,2.6,.25),(x,2.6,-1.45)],.06,'go')
    for z in(0,-1.2): m.thanh([(-1.7,2.7,z),(1.7,2.7,z)],.06,'go')
    im=src('hang_vai'); kk=[]
    for b in((27,28,34,66),(14,22,21,48)):
        t=im.crop(b); bg=Image.new('RGBA',t.size,t.getpixel((3,10))); bg.alpha_composite(t); L=Image.new('RGBA',(t.width*2,t.height)); L.paste(bg); L.paste(bg.transpose(Image.Transpose.FLIP_LEFT_RIGHT),(t.width,0)); kk.append(patch(L))
    m.vai=2.75
    for x,z,k,h in((-.85,0,0,1.9),(0,0,1,1.5),(.85,0,0,1.75),(-.4,-1.2,1,1.8),(.5,-1.2,0,1.6)):
        N=6
        for i in range(N):
            P=lambda t:(x-.33+.66*t,z+.09*math.sin(t*9)); (a,za),(b,zb)=P(i/N),P((i+1)/N); r=kk[k]; u0,u1=r[0]+(r[2]-r[0])*i/N,r[0]+(r[2]-r[0])*(i+1)/N
            m.quad((a,2.75-h,za),(b,2.75-h,zb),(b,2.75,zb),(a,2.75,za),r,None,[(u0,r[3]),(u1,r[3]),(u1,r[1]),(u0,r[1])])
    return m
MH['hang_vai']=f()
# ---------- cay: than that + nhieu cum la quay nhieu huong ----------
def cum(k,b,sang=1.):     # cum la: cat tu hinh goc, vien rang cua
    key=('cum',k,b,sang)
    if key in cache: return cache[key]
    a=np.array(src(k).crop(b)).astype(float); H,W=a.shape[:2]; yy,xx=np.mgrid[:H,:W]; an=np.arctan2(yy-H/2,xx-W/2); r=np.hypot((yy-H/2+.5)/(H/2),(xx-W/2+.5)/(W/2))
    ph=rng.random(4)*6; e=.86+.1*np.sin(an*5+ph[0])+.07*np.sin(an*11+ph[1])+.06*np.sin(an*17+ph[2]); op=a[...,3]>127
    if op.any():
        med=np.median(a[op][:,:3],axis=0); a[~op,:3]=med*.7
    a[...,3]=np.where(r<e,255,0); sh=np.where(yy>H*.72,.8,1.)*sang; a[...,:3]=np.clip(a[...,:3]*sh[...,None],0,255)
    cache[key]=patch(Image.fromarray(a.astype(np.uint8))); return cache[key]
def tan(m,c,R,n,k,boxes,co,day=.45):
    """tan la hinh cau dep: n cum phu be mat + ruot toi"""
    c=V(*c); R=V(*R)
    for i in range(n):
        yv=1-2*(i+.5)/n
        if yv<-.75: continue
        a=i*2.39996+rnd.random()*.5; rr=(1-yv*yv)**.5; d=V(math.cos(a)*rr,yv,math.sin(a)*rr); p=c+d*R*rnd.uniform(.72,.95)
        nor=unit(d/R+V(0,.25,0)); f=unit(CAM*1.1+d*.9+V(rnd.uniform(-.3,.3),rnd.uniform(-.2,.2),0)); rt=unit(np.cross(V(0,1,0),f)); up=np.cross(f,rt); g=rnd.uniform(-.5,.5); rt,up=rt*math.cos(g)+up*math.sin(g),up*math.cos(g)-rt*math.sin(g)
        sang=.72 if yv<-.2 else .88 if yv<.25 else 1.06; s=co*rnd.uniform(.85,1.15); b=rnd.choice(boxes); r=cum(k,b,sang); h=s*(b[3]-b[1])/(b[2]-b[0])
        q=[p-rt*s/2-up*h/2,p+rt*s/2-up*h/2,p+rt*s/2+up*h/2,p-rt*s/2+up*h/2]; m.la=True; m.quad(*q,r,[unit(nor+unit(x-c)*.5) for x in q]); m.la=False
def than(m,pts,kieu='vo'):
    for (p,r),(q,r2) in zip(pts,pts[1:]):
        n=7; p,q=V(*p),V(*q); d=unit(q-p); sd=unit(np.cross(d,V(0,0,1))); fw=np.cross(sd,d)
        for i in range(n):
            a,b=2*pi*i/n,2*pi*(i+1)/n; A,B=[sd*math.cos(t)-fw*math.sin(t) for t in(a,b)]; m.quad(p+A*r,p+B*r,q+B*r2,q+A*r2,ve(kieu,.3,max(.2,np.linalg.norm(q-p))),[A,B,B,A])
def re(m,r,kieu='vo',n=6):
    for i in range(n):
        a=2*pi*i/n+.3; than(m,[((0,.45*r*2,0),r*.6),((math.cos(a)*r*2.1,-.05,math.sin(a)*r*2.1),r*.2)],kieu)
def f():
    m=M(); than(m,[((0,0,0),.32),((.08,1,0),.22),((0,2.2,0),.18)]); re(m,.26)
    for x,z in((1,.2),(-1,.1),(.2,-.8)): than(m,[((.05,1.2,0),.14),((x,2.4,z),.08)])
    B=[(38,12,66,38),(48,30,78,56),(56,42,84,68),(30,28,58,54),(20,56,48,80)]
    tan(m,(0,3.1,0),(1.9,1.35,1.6),46,'phong',B,1.35); tan(m,(.1,4.2,-.1),(1.2,.95,1.1),22,'phong',B,1.2); tan(m,(-1.2,2.6,.5),(.9,.7,.8),14,'phong',B,1.1); tan(m,(1.25,2.6,.4),(.9,.7,.8),14,'phong',B,1.1); return m
MH['phong']=f()
def f():
    m=M(); than(m,[((.3,0,0),.4),((-.1,1,0),.28),((.25,2,0),.2),((0,2.8,0),.14)],'vo_sang'); re(m,.28,'vo_sang')
    B=[(30,4,56,26),(44,20,70,42),(28,20,54,42),(66,34,92,52),(68,58,94,72)]
    for c,R,n in(((0,3.6,-.1),(1.3,.75,1.1),26),((-1.4,2.8,.2),(1,.55,.8),16),((1.5,2.6,.1),(1.1,.55,.8),18),((.5,2.3,.9),(.8,.45,.6),11)):
        than(m,[((.1,1.5,0),.12),(tuple(c),.06)],'vo_sang'); tan(m,c,R,n,'cay_hoa',B,1.15)
    return m
MH['cay_hoa']=f()
def f():
    m=M(); than(m,[((0,0,0),.62),((.1,1.2,0),.45),((-.1,2.6,0),.36),((0,4,0),.25)],'vo_sang'); re(m,.5,'vo_sang',8)
    B=[(30,36,56,52),(50,62,76,80),(22,62,48,80),(26,6,50,20),(56,6,78,20)]
    for c,R,n in(((0,5,0),(1.4,.75,1.2),26),((-1.3,3.9,.3),(1.1,.6,.9),18),((1.4,3.6,.1),(1.2,.65,1),20),((-1.5,2.4,.6),(1.2,.55,.9),18),((1.1,2.2,.9),(1,.5,.8),14),((0,3.6,-1.1),(1.1,.7,.8),12)):
        than(m,[((0,c[1]-1,0),.2),(tuple(c),.08)],'vo_sang'); tan(m,c,R,n,'cay_co',B,1.3)
    return m
MH['cay_co']=f()
def f():
    m=M(); than(m,[((0,0,0),.6),((.2,1.4,0),.42),((0,3,0),.35),((0,4,0),.25)]); re(m,.5)
    for x,z in((1.7,.4),(-1.8,.3),(.3,-1.4)): than(m,[((.1,1.8,0),.26),((x,3.6,z),.12)])
    B=[(92,38,122,64),(112,14,142,40),(100,60,130,86),(128,44,156,70)]
    tan(m,(0,4.2,0),(2.8,1.8,2.3),70,'cay_to',B,1.6); tan(m,(.2,5.6,-.2),(1.7,1.1,1.5),28,'cay_to',B,1.5); tan(m,(-2.2,3.4,.6),(1.1,.8,1),16,'cay_to',B,1.4); return m
MH['cay_to']=f()
def f():        # thong: nhieu tang canh ru xuong
    m=M(); than(m,[((0,0,0),.34),((0,2,0),.22),((0,5.4,0),.05)]); re(m,.26)
    def canh(b,sang):
        key=('canh',b,sang)
        if key in cache: return cache[key]
        a=np.array(src('thong').crop(b).resize((34,26),0)).astype(float); H,W=a.shape[:2]; yy,xx=np.mgrid[:H,:W]; op=(a[...,3]>127)&(a[...,1]>a[...,0]*1.15); a[~op,:3]=np.median(a[op][:,:3],axis=0)
        t=xx/W; hw=(1-t**1.6)*.5*(.8+.2*((xx//2)%3==0)); tooth=((xx+abs(yy-H//2))%5)/5*.16; a[...,3]=np.where(abs(yy/H-.5)<hw-tooth*(t>.1),255,0); a[...,:3]=np.clip(a[...,:3]*(sang*(.72+.45*t))[...,None] if np.ndim(sang) else a[...,:3]*(sang*(.72+.45*t))[...,None],0,255)
        cache[key]=patch(Image.fromarray(a.astype(np.uint8))); return cache[key]
    BB=[(38,24,66,42),(44,54,70,72),(22,56,46,72),(30,26,54,44)]; T=9
    for k in range(T):
        t=k/(T-1); y=1.0+4.1*t; r=1.95*(1-t)**.85+.35; n=max(5,round(12-6*t))
        for i in range(n):
            a=2*pi*(i+.5*(k%2))/n+rnd.uniform(-.12,.12); d=V(math.cos(a),0,math.sin(a)); sd=V(-d[2],0,d[0]); w=r*.46+.12; L=r*rnd.uniform(.9,1.1); p0=V(0,y+.38*r*.6+.2,0); p1=d*L+V(0,y-.12*r,0); m.thong=True; R=canh(rnd.choice(BB),1.0 if i%2 else .88)
            md=(p0+p1)/2+V(0,.1,0); N=unit(d*.7+V(0,1,0)); x0,y0,x1,y1=R; xm=(x0+x1)/2
            m.quad(p0-sd*w,md-sd*w,md+sd*w,p0+sd*w,R,N,[(x0,y0),(xm,y0),(xm,y1),(x0,y1)]); m.quad(md-sd*w,p1-sd*w,p1+sd*w,md+sd*w,R,N,[(xm,y0),(x1,y0),(x1,y1),(xm,y1)])
    R=cum('thong',(38,0,56,18),1.05)
    for d in(V(1,0,0),V(.5,0,.86),V(-.5,0,.86)): m.quad(-d*.3+V(0,5,0),d*.3+V(0,5,0),d*.3+V(0,5.8,0),-d*.3+V(0,5.8,0),R,V(0,1,.5))
    return m
MH['thong']=f()
def f(): m=M(); tan(m,(0,.45,0),(.7,.65,.6),30,'bui',[(8,4,28,22),(4,12,24,30),(12,10,32,28)],.75); return m
MH['bui']=f()
def f(): m=M(); tan(m,(0,.45,0),(.95,.6,.6),34,'hoa_do',[(6,12,26,32),(14,22,34,42),(26,20,44,38)],.72); return m
MH['hoa_do']=f()
for k,m in MH.items(): m.save(k)
H=cur[1]+cur[2]; atlas.save(OUT+'bang_mau.png'); print('atlas dung',H,'|',{k:len(m.v)//3 for k,m in MH.items()})
if not os.path.exists(OUT+'bang_mau.png.import'): open(OUT+'bang_mau.png.import','w',newline='\n').write('[remap]\n\nimporter="texture"\ntype="CompressedTexture2D"\n\n[params]\n\ncompress/mode=0\nmipmaps/generate=false\nprocess/fix_alpha_border=true\ndetect_3d/compress_to=0\n')
# ---------- xem truoc bang CPU (khong dung card do hoa) ----------
if len(sys.argv)>2:
    tex=np.array(atlas).astype(float)/255; Lg=V(-.384,.743,.548); S=34
    def render(m,W=440,Hh=400):
        img=np.full((Hh,W,3),(.45,.6,.35)); zb=np.full((Hh,W),-1e9); c,s=math.cos(math.radians(33)),math.sin(math.radians(33))
        v=np.array(m.v); t=np.array(m.t); n=np.array(m.n); sc=min(S,(W-30)/(np.ptp(v[:,0])+.1),(Hh-30)/(v[:,1].max()*c+np.ptp(v[:,2])*s+.5))
        sx=v[:,0]*sc+W/2; h=v[:,1]*c-v[:,2]*s; sy=Hh-18-(h-h.min())*sc; dz=v[:,1]*s+v[:,2]*c
        for i in range(0,len(v),3):
            x,y,d,T,N=sx[i:i+3],sy[i:i+3],dz[i:i+3],t[i:i+3],n[i:i+3]; x0,x1,y0,y1=max(0,int(x.min())),min(W-1,int(x.max())+1),max(0,int(y.min())),min(Hh-1,int(y.max())+1); D=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
            if abs(D)<1e-6 or x1<x0 or y1<y0: continue
            gy,gx=np.mgrid[y0:y1+1,x0:x1+1]; a=((y[1]-y[2])*(gx-x[2])+(x[2]-x[1])*(gy-y[2]))/D; b=((y[2]-y[0])*(gx-x[2])+(x[0]-x[2])*(gy-y[2]))/D; g=1-a-b; ins=(a>=0)&(b>=0)&(g>=0); zz=a*d[0]+b*d[1]+g*d[2]; sub=zb[y0:y1+1,x0:x1+1]; ins&=zz>sub
            if not ins.any(): continue
            uu=np.clip((a*T[0,0]+b*T[1,0]+g*T[2,0]).astype(int),0,AT-1); vv=np.clip((a*T[0,1]+b*T[1,1]+g*T[2,1]).astype(int),0,AT-1); col=tex[vv,uu]; ins&=col[...,3]>.5
            nn=a[...,None]*N[0]+b[...,None]*N[1]+g[...,None]*N[2]; nd=nn@Lg; fc=np.cross(v[i+1]-v[i],v[i+2]-v[i]); 
            lit=col[...,:3]*(np.array([.28,.30,.38])+np.array([1,.92,.78])*.8*np.clip(nd,0,1)[...,None]); sub[ins]=zz[ins]; img[y0:y1+1,x0:x1+1][ins]=lit[ins]
        return img
    R=[render(m) for m in MH.values()]
    while len(R)%4: R.append(np.zeros_like(R[0]))
    Image.fromarray((np.clip(np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)])**.85,0,1)*255).astype(np.uint8)).save(sys.argv[2])
