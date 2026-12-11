"""Dung combo 3 don x 3 huong (ngang, xuong, len) tu manh pixel goc: than/chan la manh goc,
   tay cam dao va dao xoay duoc moi goc, vet chem ve theo duong luoi dao.
   python tools/ve_combo.py   (o thu muc project) -> chien_dau/combo*.png, games-project/hinh/9-*"""
import os,math
import numpy as np
from scipy import ndimage as nd
GOC=os.getcwd()
exec(open('tools/hinh_danh.py',encoding='utf8').read().split('# --- quai')[0].replace("GOC=os.getcwd()",""))
fr=o['fr']; CW=150; OX,OY=75,112
R_=lambda n:reg(o['im'],*o['reg'][n],0)
hexa=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
# ---------- xoay pixel sac net (phong EPX 8 lan, xoay, thu lai theo mau chiem da so)
def epx(a):
    P=np.pad(a,1,mode='edge'); U,D,L,Rr=P[:-2,1:-1],P[2:,1:-1],P[1:-1,:-2],P[1:-1,2:]
    b=np.repeat(np.repeat(a,2,0),2,1)
    for oy,ox,x,y,z,w in((0,0,U,L,D,Rr),(0,1,U,Rr,D,L),(1,0,D,L,U,Rr),(1,1,D,Rr,U,L)):
        m=(x==y)&(x!=z)&(y!=w); v=b[oy::2,ox::2]; v[m]=x[m]
    return b
def ma(im):
    a=np.array(im).astype(np.uint32); a[a[...,3]<128]=0
    return a[...,0]<<16|a[...,1]<<8|a[...,2]|((a[...,3]>127).astype(np.uint32)<<24)
KH={}
def xoay(n,px,py,goc,lat):
    """manh n quay `goc` do (nguoc kim dong ho) quanh chot (px,py); tra ve (anh, chot)"""
    k=(n,round(goc)%360,lat)
    if k in KH: return KH[k]
    im=R_(n)
    if lat: im=im.transpose(T.FLIP_TOP_BOTTOM); py=im.height-1-py
    a=epx(epx(epx(ma(np.pad(np.array(im),((2,2),(2,2),(0,0))))))); S=52; t=math.radians(goc)
    yy,xx=np.mgrid[0:2*S*8,0:2*S*8]; dx=(xx+.5)/8-S-.5; dy=(yy+.5)/8-S-.5
    sx=dx*math.cos(t)-dy*math.sin(t)+px+2.5; sy=dx*math.sin(t)+dy*math.cos(t)+py+2.5
    ix=np.floor(sx*8).astype(int); iy=np.floor(sy*8).astype(int); ok=(ix>=0)&(iy>=0)&(ix<a.shape[1])&(iy<a.shape[0])
    big=np.where(ok,a[np.clip(iy,0,a.shape[0]-1),np.clip(ix,0,a.shape[1]-1)],0)
    bl=big.reshape(2*S,8,2*S,8).transpose(0,2,1,3).reshape(2*S,2*S,64); out=np.zeros((2*S,2*S,4),np.uint8)
    for y,x in zip(*np.nonzero(bl.any(2))):
        u,c=np.unique(bl[y,x],return_counts=True); z=c[u==0].sum()
        if z>34: continue
        c=np.where(u==0,0,c); v=int(u[c.argmax()]); out[y,x]=(v>>16&255,v>>8&255,v&255,255)
    KH[k]=(Image.fromarray(out),S); return KH[k]
def dan(c,im,x,y):
    if x>=c.width or y>=c.height or -x>=im.width or -y>=im.height: return
    c.alpha_composite(im.crop((max(0,-x),max(0,-y),im.width,im.height)),(max(0,x),max(0,y)))
def dao(c,hx,hy,goc,chieu):      # chieu=1: chem nguoc kim dong ho; -1: thuan. Luoi (canh cong) luon di truoc, song dao (canh co mau) theo sau
    im,S=xoay(76,7,5,goc,chieu>0); dan(c,im,round(OX+hx-S),round(OY+hy-S))
XANH=[hexa(x) for x in('1b2f29','2f4933','375642','708c5b')]; DA=[hexa(x) for x in('692625','ea7b76','fdb497','ffddbf')]
BAO=[hexa('26325b'),hexa('3860e8'),hexa('00a6dd'),hexa('9ef8f8')]
def ong(c,A,B,r,mau):
    """doan chi: vien toi, bong, mau, sang; mau(t)->4 sac"""
    ax,ay=A;bx,by=B;L=max(1e-6,math.hypot(bx-ax,by-ay)); ux,uy=(bx-ax)/L,(by-ay)/L; px=c.load(); buf=[]
    for y in range(int(min(ay,by)-6),int(max(ay,by)+7)):
        for x in range(int(min(ax,bx)-6),int(max(ax,bx)+7)):
            q=max(0,min(L,(x-ax)*ux+(y-ay)*uy)); d=math.hypot(x-ax-q*ux,y-ay-q*uy); rr=r(q/L)
            if d<=rr+.95: buf.append((x,y,d,rr,q/L))
    for lop in(0,1):
        for x,y,d,rr,tt in buf:
            X,Y=x+OX,y+OY
            if not(0<=X<CW and 0<=Y<CW): continue
            m=mau(tt)
            if lop==0 and d>rr: px[X,Y]=m[0]
            if lop==1 and d<=rr:
                s=(-(x-ax-tt*L*ux)*.5-(y-ay-tt*L*uy)); px[X,Y]=m[3] if s>1.05 else m[1] if s<-.95 else m[2]
NGOAI=[1]
def tay(c,vai,ban,ngoai=1,ao=XANH,l1=9,l2=10):
    """canh tay 2 khuc: vai -> khuyu -> ban tay; khuyu tu ha xuong va choai ra ngoai (ngoai=+-1)"""
    dx,dy=ban[0]-vai[0],ban[1]-vai[1]; d=math.hypot(dx,dy); k=min(d,l1+l2-.2); d=max(d,.1)
    a=math.acos(max(-1,min(1,(l1*l1+k*k-l2*l2)/(2*l1*max(k,.1))))); g0=math.atan2(dy,dx); g=max((g0+a,g0-a),key=lambda q:math.sin(q)+.75*ngoai*math.cos(q))
    kh=(vai[0]+l1*math.cos(g),vai[1]+l1*math.sin(g)); bt=(vai[0]+dx/d*k,vai[1]+dy/d*k)
    def mc(t):
        if t<.22: return DA
        if t<.36: return [BAO[0],BAO[1],BAO[1],BAO[2]]
        if t<.6: return [BAO[0],BAO[1],BAO[2],BAO[3]]
        if t<.68: return [BAO[0],BAO[1],BAO[1],BAO[2]]
        return DA
    ong(c,vai,kh,lambda t:2.0,lambda t:ao); ong(c,kh,bt,lambda t:1.7 if t<.7 else 2.3,mc)
    return bt
DAU={87,88,96,97,117,116,27,28,126,127,128,134,144,145}
def khung_(than,ban=None,goc=0,chieu=1,lop='truoc',vai=(0,-28),dx=0,dy=0,hai_tay=None,lach=(0,0),guong=False):
    """than: ds manh; ban: vi tri ban tay; lop: truoc | sau | duoi (duoi dau)"""
    c=Image.new('RGBA',(CW,CW)); dau=[p for p in than if p[0] in DAU]; mi=[p for p in than if p[0] not in DAU]
    def ve_(L,ex=0,ey=0):
        for p in L:
            m,x,y=p[:3]; tr=p[3] if len(p)>3 else 0; g=reg(o['im'],*o['reg'][m],tr)
            if guong: g=g.transpose(T.FLIP_LEFT_RIGHT); x=-x-g.width
            dan(c,g,OX+x+dx+ex,OY+y+dy+ey)
    def vk():
        if ban is None: return
        v=(vai[0]+dx,vai[1]+dy); b=(ban[0]+dx,ban[1]+dy)
        k=math.hypot(b[0]-v[0],b[1]-v[1]); g=min(1,18.8/max(k,.1)); b=(v[0]+(b[0]-v[0])*g,v[1]+(b[1]-v[1])*g)
        dao(c,b[0],b[1],goc,chieu)
        if hai_tay: tay(c,(hai_tay[0]+dx,hai_tay[1]+dy),(b[0]+2*math.cos(math.radians(goc+180)),b[1]-2*math.sin(math.radians(goc+180))),1,DA)
        tay(c,v,b,NGOAI[0])
    if lop=='sau': vk()
    ve_(mi)
    if lop=='duoi': vk()
    ve_(dau,*lach)
    if lop=='truoc': vk()
    return c
def bo(f,*m):   # khung goc bo bot manh
    L=[list(p) for p in fr[f]]
    for x in m:
        for i,p in enumerate(L):
            if p[0]==x: del L[i]; break
    return L
# ---------- vet chem: luoi liem tren elip, dau trang day, duoi xanh mong
VM=np.array([hexa(x) for x in('3860e8','70c8f8','9ef8f8','f8f8f8')],np.uint8)
rng=np.random.RandomState(7); ON=rng.rand(64,64); ON1=rng.rand(64)
PHA=[(0,.34,0),(0,.68,0),(.1,1,.04),(.36,1,.38),(.58,1,.66),(.75,1,.95)]
def vet_(cx,cy,rx,ry,ng,a0,a1,day,pha):
    """a0->a1: goc chem (do); day: be day phan tram ban kinh; pha: 0..4"""
    q=max(0,min(len(PHA)-1.001,pha)); i_=int(q); t0,t1,mon=[a+(b-a)*(q-i_) for a,b in zip(PHA[i_],PHA[i_+1])]; yy,xx=np.mgrid[0:CW,0:CW]; X=xx-OX-cx; Y=-(yy-OY-cy); t=math.radians(ng)
    ex=(X*math.cos(t)+Y*math.sin(t))/rx; ey=(-X*math.sin(t)+Y*math.cos(t))/ry; rho=np.hypot(ex,ey)
    sg=1 if a1>a0 else -1; th=np.degrees(np.arctan2(ey,ex)); f=((th-a0)*sg)%360/abs(a1-a0)
    u=(f-t0)/(t1-t0); tr=(u>=0)&(u<=1); u=np.clip(u,0,1)
    w=day*np.power(u,.85)*np.clip((1-u)/.26,0,1)**.62*(1-.35*mon); w=np.maximum(w,.015)
    s=(rho-(1-w))/w; m=tr&(s>=0)&(s<=1)
    vach=ON1[(rho*46).astype(int)%64]; hat=ON[(rho*30).astype(int)%64,(f*22).astype(int)%64]
    m&=~(hat*.6+vach*.4+u*.25<mon*1.05)
    lv=u*1.1+s*.5-.28+(vach-.5)*.22-mon*.45
    i=np.digitize(lv,[.28,.52,.8]); out=np.zeros((CW,CW,4),np.uint8); out[m]=VM[i[m]]
    vien=m&~nd.binary_erosion(m)&(i==3); out[vien]=VM[2]
    return Image.fromarray(out)
# ---------- than nguoi
def dich(L,x,y): return [[p[0],p[1]+x,p[2]+y]+list(p[3:]) for p in L]
def dau(L,m,x=0,y=0): return [[m if p[0] in DAU else p[0],p[1]+(x if p[0] in DAU else 0),p[2]+(y if p[0] in DAU else 0)]+list(p[3:]) for p in L]
CHAN_={50,55,68,71,74,12,11,14,15,16,17,21,22,72,73,101,102,103,104,111,112,18,13,54,53,56,51,57,69,70,67,20,23,24,19,139,75,130,141,142,132,131,129,124,125,140,149,150}
def nhun(L,y,x=0): return [[p[0],p[1]+(0 if p[0] in CHAN_ else x),p[2]+(0 if p[0] in CHAN_ else y)]+list(p[3:]) for p in L]   # ha than, chan giu nguyen
class Khung:
    """thong so mot khung; ve khi can de con chen duoc khung trung gian"""
    def __init__(s,than,ban=None,goc=0,chieu=1,lop='truoc',vai=(0,-28),dx=0,dy=0,hai_tay=None,guong=False,ngoai=None):
        s.__dict__.update(than=than,ban=ban,goc=goc,chieu=chieu,lop=lop,vai=vai,dx=dx,dy=dy,hai_tay=hai_tay,guong=guong,ngoai=NGOAI[0] if ngoai is None else ngoai)
    def ve(s):
        NGOAI[0]=s.ngoai; return khung_(s.than,s.ban,s.goc,s.chieu,s.lop,s.vai,round(s.dx),round(s.dy),s.hai_tay,(0,0),s.guong)
def giua(A,B,u):
    """khung o giua A va B (0..1)"""
    Z=A if u<.5 else B; m=lambda a,b:a+(b-a)*u; than=Z.than
    if [p[0] for p in A.than]==[p[0] for p in B.than]: than=[[a[0],round(m(a[1],b[1])),round(m(a[2],b[2]))]+list(a[3:]) for a,b in zip(A.than,B.than)]
    # ban tay tinh theo vi tri that tren hinh de khong giat khi doi than
    ha=[A.ban[0]+A.dx,A.ban[1]+A.dy]; hb=[B.ban[0]+B.dx,B.ban[1]+B.dy]; dx,dy=m(A.dx,B.dx),m(A.dy,B.dy)
    goc=m(A.goc,B.goc); hx,hy=m(ha[0],hb[0]),m(ha[1],hb[1])
    d=abs(B.goc-A.goc)                  # tay di vong cung, khong cat thang
    if d>30:
        cx,cy=(A.vai[0]+A.dx+B.vai[0]+B.dx)/2,(A.vai[1]+A.dy+B.vai[1]+B.dy)/2; k=math.hypot(hx-cx,hy-cy) or 1; t_=m(math.hypot(ha[0]-cx,ha[1]-cy),math.hypot(hb[0]-cx,hb[1]-cy))
        hx,hy=cx+(hx-cx)/k*t_,cy+(hy-cy)/k*t_
    return Khung(than,(hx-dx,hy-dy),goc,Z.chieu,Z.lop,Z.vai,dx,dy,Z.hai_tay,Z.guong,Z.ngoai)
K=Khung
def min_(F):
    """chen khung: moi doan chia nho de moi buoc ~1/60-1/50 giay va dao quay khong qua 30 do"""
    O=[]
    for i,(k,p,x) in enumerate(F):
        if i==len(F)-1: O.append((k,p,x)); break
        k2,p2,_=F[i+1]; doi=abs(k2.goc-k.goc); n=max(1,min(3,round(x/.0175)))
        if doi<8 and abs(k2.dy-k.dy)<3: n=min(n,2)
        for j in range(n):
            u=j/n; u2=u*u*(3-2*u)*.5+u*.5
            pp=None if p is None else (p+(u if p2 is not None else u))
            O.append((k if j==0 else giua(k,k2,u2),pp,x/n))
    return O
def N45(**k): return lambda b,g,ch=1,lop='sau',**q: K(q.pop('than',bo(45,79,45,83)),b,g,ch,lop,(11,-30),**{**k,**q})
b45=bo(45,79,45,83); b41=bo(41,78,65); b43=bo(43,79,120,49,66); b37=bo(37,79,120,66); b38=bo(38,79); b36=bo(36,79,120,66); b40=bo(40,79,120,66); b47=bo(47,79,66); b46=bo(46,79,66)
h43=dict(vai=(-17,-20),hai_tay=(-9,-19))
# Cu vung that: hong/vai xoay truoc, ban tay keo theo, luoi TRE lai phia sau (gap co tay) roi quat qua tay.
# moi don: [(khung, pha vet hoac None, giay)]
NGOAI[0]=1
NG1=[(K(b41,(13,-31),18,1,'sau',(2,-22),dx=3),None,.05),
     (K(nhun(b41,1),(15,-32),-8,1,'sau',(2,-21),dx=3),None,.06),
     (K(nhun(b41,-1),(11,-39),38,1,'sau',(2,-23),dx=1),None,.03),
     (K(b47,(0,-49),98,1,'sau',(0,-32),dx=-3),0,.03),
     (K(nhun(b46,1),(-30,-36),172,1,'truoc',(-13,-28),dx=-5),1,.04),
     (K(nhun(b43,1),(-34,-13),238,1,'truoc',dx=-6,**h43),2,.04),
     (K(nhun(b43,2),(-14,-5),284,1,'truoc',dx=-7,**h43),3,.05),
     (K(nhun(b43,1),(-14,-5),278,1,'truoc',dx=-6,**h43),4,.08)]
NG2=[(K(nhun(b43,2),(-10,-5),300,-1,'truoc',dx=-6,**h43),None,.05),
     (K(nhun(b43,1),(-18,-5),266,-1,'truoc',dx=-6,**h43),None,.03),
     (K(b43,(-30,-9),216,-1,'truoc',dx=-6,**h43),0,.03),
     (K(nhun(b46,1),(-31,-33),152,-1,'truoc',(-13,-28),dx=-6),1,.04),
     (K(dau(b47,126,1,-2),(-10,-48),92,-1,'sau',(-2,-32),dx=-5),2,.04),
     (K(nhun(b45,-1),(15,-48),38,-1,'sau',(9,-31),dx=-4),3,.05),
     (K(b45,(18,-46),24,-1,'sau',(9,-30),dx=-3),4,.08)]
NG3=[(K(nhun(b36,2),(14,-36),4,1,'sau',(5,-24)),None,.07),
     (K(b37,(14,-46),-14,1,'sau',(3,-34),dx=-2,dy=-6),None,.05),
     (K(b38,(11,-48),-8,1,'sau',(6,-33),dx=-3,dy=-13),None,.05),
     (K(b38,(5,-52),28,1,'sau',(6,-33),dx=-4,dy=-16),None,.05),
     (K(b47,(-6,-50),92,1,'sau',(-4,-32),dx=-6,dy=-11),0,.03),
     (K(b46,(-31,-38),168,1,'truoc',(-13,-28),dx=-6,dy=-5),1,.03),
     (K(nhun(b43,3),(-34,-10),214,1,'truoc',dx=-6,**h43),2,.05),
     (K(nhun(b43,2),(-33,-10),218,1,'truoc',dx=-6,**h43),3,.06),
     (K(nhun(b43,2),(-33,-11),215,1,'truoc',dx=-6,**h43),4,.12)]
# ---- nhin truoc
VT=(-9,-29)
chan=[[55,-10,-17],[71,2,-17],[14,-12,-8],[22,3,-9]]
tt=[[1,-7,-32],[4,-8,-22]]; kh=[[0,-9,-32,2],[84,-3,-32],[33,-11,-31]]
trai=[[86,4,-28],[9,4,-31,2],[85,5,-22]]
trc=trai+chan+tt+kh+[[88,-12,-52]]                         # mat thang, dung rong
tl=[p for p in bo(14,63,9)]+[]                              # xoay 3/4 sang trai
tr_=[p for p in bo(62,63)]                                  # xoay 3/4 sang phai
b8=[p for p in fr[8] if p[0] not in(89,)]; b9=[p for p in fr[9] if p[0] not in(42,82)]; b7=[p for p in fr[7] if p[0] not in(90,89)]
NGOAI[0]=-1
XU1=[(K(tl,(-13,-40),70,1,'sau',(-6,-30),dx=-1),None,.05),
     (K(nhun(tl,1),(-15,-41),48,1,'sau',(-6,-29),dx=-2),None,.06),
     (K(tl,(-22,-37),118,1,'sau',(-7,-30),dx=-1),None,.03),
     (K(nhun(trc,2),(-23,-18),206,1,'truoc',(-9,-28),dx=-1),0,.03),
     (K(nhun(trc,3,1),(-6,-10),276,1,'truoc',(-8,-26)),1,.04),
     (K(nhun(tr_,2),(8,-16),336,1,'truoc',(-6,-27),dx=2),2,.04),
     (K(nhun(tr_,1),(9,-30),390,1,'truoc',(-5,-28),dx=3),3,.05),
     (K(tr_,(9,-29),382,1,'truoc',(-5,-28),dx=2),4,.08)]
XU2=[(K(nhun(tr_,1),(8,-32),408,-1,'truoc',(-5,-28),dx=3),None,.05),
     (K(nhun(tr_,1),(12,-24),372,-1,'truoc',(-5,-28),dx=2),None,.03),
     (K(nhun(tr_,2),(7,-15),318,-1,'truoc',(-6,-27),dx=1),0,.03),
     (K(nhun(trc,3,1),(-10,-9),254,-1,'truoc',(-8,-26)),1,.04),
     (K(nhun(trc,2),(-26,-21),188,-1,'truoc',(-9,-27),dx=-1),2,.04),
     (K(nhun(tl,1),(-23,-38),128,-1,'sau',(-7,-28),dx=-2),3,.05),
     (K(tl,(-23,-37),136,-1,'sau',(-7,-29),dx=-1),4,.08)]
trh=[[9,4,-31,2]]+chan+tt+kh+[[88,-12,-52]]               # bo tay trai de nam dao hai tay
XU3=[(K(nhun(tl,3),(-21,-34),112,1,'sau',(-7,-27)),None,.07),
     (K(b9,(-17,-43),78,1,'sau',(-9,-28),dy=-7),None,.05),
     (K(b9,(-11,-47),44,1,'sau',(-8,-29),dy=-14),None,.05),
     (K(b7,(-9,-47),30,1,'sau',(-8,-29),dy=-16),None,.05),
     (K(b7,(-12,-47),98,1,'sau',(-8,-29),dy=-10),0,.03),
     (K(nhun(trh,1),(-16,-22),214,1,'truoc',(-8,-26),dy=-2,hai_tay=(6,-26)),1,.03),
     (K(nhun(trh,5),(-3,-9),266,1,'truoc',(-8,-24),hai_tay=(6,-24)),2,.05),
     (K(nhun(trh,4),(-3,-9),270,1,'truoc',(-8,-25),hai_tay=(6,-25)),3,.06),
     (K(nhun(trh,4),(-3,-10),268,1,'truoc',(-8,-25),hai_tay=(6,-25)),4,.12)]
# ---- nhin sau
def sau_(n,m=()): return [p for p in fr[n] if p[0] not in m]
VS=(8,-29)
s25=[p for p in fr[25] if not(p[0]==100 and p[1]>0) and not(p[0]==83)]
s27=[p for p in fr[27] if not(p[0]==100 and p[1]>0) and not(p[0]==83)]
s26=sau_(26,(106,108)); s28=sau_(28,(109,))+[]; s29=sau_(29,(115,118)); s30=sau_(30,(113,119)); s31=sau_(31,(119,)); s32=sau_(32,())
lg=[p for p in bo(41,78,65) if p[0]!=128]+[[97,-18,-46]]        # lung xoay 3/4, chan xoac (khung goc 41)
lg2=[p if p[0]!=97 else [96,-17,-46] for p in lg]
QP=dict(vai=(8,-22),dx=0); G=lambda L,x:dich(L,x,0)
NGOAI[0]=1; M=dict(guong=True)
LE1=[(K(G(lg,5),(19,-28),-42,1,'truoc',(9,-23),dx=1,**M),None,.05),
     (K(nhun(G(lg,5),1),(19,-31),-66,1,'truoc',(9,-22),dx=2,**M),None,.06),
     (K(nhun(s26,1,1),(24,-31),-8,1,'truoc',VS,dx=1),None,.03),
     (K(nhun(s26,0,1),(20,-42),52,1,'sau',VS),0,.03),
     (K(nhun(s30,-1),(3,-47),114,1,'sau',(6,-29)),1,.04),
     (K(G(lg2,5),(-12,-34),166,1,'sau',(3,-24),dx=-2),2,.04),
     (K(nhun(G(lg,5),1),(-14,-25),214,1,'sau',(1,-22),dx=-3),3,.05),
     (K(G(lg2,5),(-14,-26),207,1,'sau',(1,-23),dx=-3),4,.08)]
LE2=[(K(nhun(G(lg,5),2),(-14,-23),226,-1,'sau',(1,-21),dx=-3),None,.05),
     (K(nhun(G(lg2,5),1),(-14,-30),190,-1,'sau',(1,-22),dx=-3),None,.03),
     (K(nhun(s30,0,-1),(-8,-42),138,-1,'sau',(6,-29),dx=-1),0,.03),
     (K(nhun(s27,-1),(8,-47),76,-1,'sau',VS),1,.04),
     (K(nhun(s27,0,1),(25,-36),16,-1,'sau',VS,dx=1),2,.04),
     (K(nhun(G(lg2,5),1),(26,-18),-34,-1,'truoc',(9,-22),dx=2,**M),3,.05),
     (K(G(lg,5),(25,-19),-26,-1,'truoc',(9,-23),dx=2,**M),4,.08)]
LE3=[(K(nhun(G(lg,5),2),(21,-22),-48,1,'truoc',(9,-21),**M),None,.07),
     (K(s29,(18,-40),-40,1,'truoc',VS,dy=-7),None,.05),
     (K(s29,(13,-46),-70,1,'truoc',VS,dy=-14),None,.05),
     (K(s31,(14,-46),-58,1,'truoc',VS,dy=-16),None,.05),
     (K(s31,(17,-44),20,1,'sau',VS,dy=-12),0,.03),
     (K(s30,(8,-46),74,1,'sau',VS,dy=-5),1,.03),
     (K(nhun(G(lg,6),2),(4,-38),98,1,'sau',(7,-24)),2,.05),
     (K(nhun(G(lg,6),1),(4,-37),99,1,'sau',(7,-24)),3,.06),
     (K(G(lg,6),(4,-38),96,1,'sau',(7,-24)),4,.12)]
DON=[('Ngang 1',NG1,(-6,-28,54,44,-8,35,252,.5),1),('Ngang 2',NG2,(-8,-30,54,46,-8,292,58,.48),0),('Ngang 3',NG3,(-14,-36,54,54,0,48,228,.52),1),
     ('Xuong 1',XU1,(0,-22,54,46,0,128,372,.46),1),('Xuong 2',XU2,(0,-22,54,45,0,388,160,.46),1),('Xuong 3',XU3,(-2,-30,30,58,0,60,285,.6),1),
     ('Len 1',LE1,(0,-32,54,42,0,-18,200,.5),0),('Len 2',LE2,(0,-32,54,42,0,212,-24,.5),0),('Len 3',LE3,(4,-38,30,50,0,-25,112,.6),0)]
# don mo dau: lay da nhanh cho nhay tay
for _d in(0,3,6): DON[_d][1][:]=[(c,p,round(x*.75,3) if p is None else x) for c,p,x in DON[_d][1]]
# ---------- song dat khi bo xuong: vong bui + da vang
SG=Image.new('RGBA',(128*6,96)); rg=np.random.RandomState(5); DA_=[(rg.uniform(0,6.28),rg.uniform(.5,1),rg.uniform(20,46),rg.randint(1,3)) for _ in range(16)]
for k in range(6):
    yy,xx=np.mgrid[0:96,0:128]; X=xx-64; Y=(yy-64)/.5; rho=np.hypot(X,Y); R0=[14,28,40,49,55,58][k]; w=[12,13,10,7,4.5,2.5][k]
    g=np.arctan2(Y,X); rang=R0+3*np.sin(g*9+k)+2*np.sin(g*17-k); d=rho-rang; m=(d<=0)&(d>-w)
    hat=ON[yy%64,(xx+yy*3)%64]; m&=hat>[0,.05,.2,.4,.6,.78][k]
    a=np.zeros((96,128,4),np.uint8); lv=np.digitize(-d/w,[.22,.5,.78]); a[m]=VM[::-1][lv[m]]
    for q,v,cao,co in DA_:
        t_=(k+.6)/6; x=64+math.cos(q)*v*58*t_; y=64+math.sin(q)*v*26*t_-cao*4*t_*(1-t_)
        if k<5: a[int(y):int(y)+co+1,int(x):int(x)+co+1]=hexa('919191'); a[int(y):int(y)+1,int(x):int(x)+co+1]=hexa('ddd6c8')
    SG.paste(Image.fromarray(a),(k*128,0))
# ---------- mua chieu: quay dao mot vong, gio cao, quat xuong
NGOAI[0]=1
CH_N=[(K(nhun(b36,1),(12,-22),-40,1,'sau',(5,-24)),None,.05),(K(nhun(b40,0),(-10,-38),120,1,'truoc',(0,-28)),0.,.05),(K(b47,(-16,-36),250,1,'truoc',(-13,-30)),1.,.06),
      (K(nhun(b47,-1),(-12,-42),380,1,'truoc',(-12,-31)),2.,.06),(K(nhun(b47,-2),(-4,-50),450,1,'sau',(-2,-33)),3.,.07),(K(nhun(b47,-2),(-4,-51),452,1,'sau',(-2,-33)),4.,.1),
      (K(b46,(-30,-36),530,1,'truoc',(-13,-28),dx=-2),None,.05),(K(nhun(b43,2),(-34,-12),574,1,'truoc',dx=-4,**h43),None,.1),(K(nhun(b43,1),(-33,-13),571,1,'truoc',dx=-4,**h43),None,.12)]
NGOAI[0]=-1
CH_X=[(K(nhun(tl,2),(-20,-24),180,1,'sau',(-7,-28)),None,.05),(K(trc,(-20,-28),280,1,'truoc',(-9,-29)),0.,.05),(K(trc,(-16,-34),400,1,'truoc',(-9,-29)),1.,.06),
      (K(trc,(-14,-42),510,1,'sau',(-9,-30)),2.,.06),(K(nhun(trc,-1),(-8,-48),452,1,'sau',(-9,-31)),3.,.07),(K(nhun(trc,-2),(-8,-49),450,1,'sau',(-9,-31)),4.,.1),
      (K(nhun(trh,1),(-18,-34),540,1,'truoc',(-8,-27)),None,.05),(K(nhun(trh,5),(-3,-9),626,1,'truoc',(-8,-24),hai_tay=(6,-24)),None,.1),(K(nhun(trh,4),(-3,-10),628,1,'truoc',(-8,-25),hai_tay=(6,-25)),None,.12)]
NGOAI[0]=1
CH_L=[(K(nhun(G(lg,5),2),(21,-20),-50,1,'truoc',(9,-22),**M),None,.05),(K(s26,(22,-30),40,1,'sau',VS),0.,.05),(K(s26,(18,-38),180,1,'sau',VS),1.,.06),
      (K(s26,(16,-42),300,1,'sau',VS),2.,.06),(K(nhun(s27,-1),(8,-48),446,1,'sau',VS),3.,.07),(K(nhun(s27,-2),(8,-49),450,1,'sau',VS),4.,.1),
      (K(s30,(10,-46),420,1,'sau',VS),None,.05),(K(nhun(G(lg,6),2),(4,-38),458,1,'sau',(7,-24)),None,.1),(K(nhun(G(lg,6),1),(4,-38),456,1,'sau',(7,-24)),None,.12)]
CHIEU=[('Chieu ngang',CH_N,(-12,-40,44,40,0,60,400,.4),0),('Chieu xuong',CH_X,(-12,-36,44,40,0,200,540,.4),0),('Chieu len',CH_L,(12,-40,44,38,0,0,340,.4),0)]
# ---------- hat tung (J-J-K): ha thap roi vung dao tu duoi len, bat theo
NGOAI[0]=1
HT_N=[(K(nhun(b36,2),(13,-17),304,-1,'sau',(5,-23),dx=2),None,.06),(K(nhun(b43,2),(-14,-5),284,-1,'truoc',dx=-4,**h43),None,.035),
      (K(b43,(-31,-10),222,-1,'truoc',dx=-6,**h43),0,.03),(K(b46,(-31,-37),150,-1,'truoc',(-13,-28),dx=-6,dy=-5),1,.035),(K(b47,(-9,-50),98,-1,'sau',(-2,-32),dx=-6,dy=-11),2,.045),
      (K(b38,(4,-52),76,-1,'sau',(6,-33),dx=-6,dy=-15),3,.06),(K(b38,(3,-52),80,-1,'sau',(6,-33),dx=-6,dy=-9),4,.06),(K(nhun(b36,1),(0,-40),84,-1,'sau',(3,-25),dx=-4),None,.07)]
NGOAI[0]=-1
HT_X=[(K(nhun(trh,5),(-3,-9),282,-1,'truoc',(-8,-24),hai_tay=(6,-24)),None,.06),(K(nhun(trh,3),(-10,-10),250,-1,'truoc',(-8,-25)),0,.035),
      (K(nhun(trc,1),(-24,-22),192,-1,'truoc',(-9,-27),dy=-4),1,.035),(K(b9,(-21,-42),128,-1,'sau',(-9,-28),dy=-10),2,.045),
      (K(b7,(-12,-47),94,-1,'sau',(-8,-29),dy=-15),3,.06),(K(b7,(-12,-47),92,-1,'sau',(-8,-29),dy=-9),4,.06),(K(nhun(trc,1),(-14,-43),96,-1,'sau',(-9,-29)),None,.07)]
NGOAI[0]=1
HT_L=[(K(nhun(G(lg,5),2),(21,-19),-64,1,'truoc',(9,-21),**M),None,.06),(K(nhun(s26,1,1),(25,-28),-14,1,'truoc',VS,dx=1),0,.035),
      (K(s26,(23,-40),40,1,'sau',VS,dy=-5),1,.035),(K(s29,(14,-47),74,1,'sau',VS,dy=-11),2,.045),
      (K(s31,(10,-48),92,1,'sau',VS,dy=-15),3,.06),(K(s29,(10,-48),92,1,'sau',VS,dy=-9),4,.06),(K(nhun(s30,1),(8,-45),88,1,'sau',(6,-28)),None,.07)]
HAT=[('Hat ngang',HT_N,(-12,-40,48,58,0,272,72,.56),1),('Hat xuong',HT_X,(-6,-38,38,56,0,268,84,.58),1),('Hat len',HT_L,(6,-40,40,52,0,-66,96,.56),0)]
# ---------- dam (luot roi J): rut dao ve, dam thang, giu mui dao
DM_N=[(K(nhun(b36,1),(8,-24),178,1,'truoc',(5,-26)),None,.05),(K(nhun(b43,3),(-35,-19),181,1,'truoc',dx=-6,**h43),None,.09),(K(nhun(b43,3),(-35,-18),180,1,'truoc',dx=-7,**h43),None,.09),(K(nhun(b43,1),(-33,-14),206,1,'truoc',dx=-6,**h43),None,.12)]
NGOAI[0]=-1
DM_X=[(K(nhun(trh,2),(-7,-25),276,1,'truoc',(-8,-27),hai_tay=(6,-27)),None,.05),(K(nhun(trh,5),(-3,-8),270,1,'truoc',(-8,-24),hai_tay=(6,-24)),None,.09),(K(nhun(trh,6),(-3,-7),270,1,'truoc',(-8,-23),hai_tay=(6,-23)),None,.09),(K(nhun(trh,4),(-5,-10),262,1,'truoc',(-8,-25),hai_tay=(6,-25)),None,.12)]
NGOAI[0]=1
DM_L=[(K(nhun(G(lg,6),2),(9,-28),94,1,'sau',(7,-22)),None,.05),(K(nhun(s30,0),(5,-47),91,1,'sau',(6,-29)),None,.09),(K(nhun(s30,1),(5,-47),90,1,'sau',(6,-28)),None,.09),(K(nhun(G(lg,6),1),(5,-38),84,1,'sau',(7,-24)),None,.12)]
DAM=[('Dam ngang',DM_N,(0,0,9,9,0,0,9,.1),1),('Dam xuong',DM_X,(0,0,9,9,0,0,9,.1),1),('Dam len',DM_L,(0,0,9,9,0,0,9,.1),0)]
# ================= BAN MOI (09/12/2026): khung VE TAY + nhip SLYNYRD Pixelblog 56 =================
# Ban cu (tren) dung tay ong tron + dao xoay bang may -> khop tay, dao trong gia. Giu lai de doi chieu, khong dung nua.
# Moi don chi dung khung ve tay cua nhan vat goc (fr 33-50) va cac khung ghep tu manh tay/dao ve tay (D1-D3, U1-U3
# trong tools/ve_don.py). Khong chen khung trung gian, khong xoay dao.
# Nhip: lay da (giu) -> vung (vet chem keo duong dao, khung nhanh) -> chem toi (giu cho co luc) -> thu ve.
# Nhay: chi dich ca khung len xuong (dy), khong ve lai tu the.
class KT:
    """khung ve tay: chi ghep manh dung thu tu goc; bo manh vet chem ve san (80, 81) - vet do vet_ ve"""
    def __init__(s,than,dy=0,dx=0): s.than=[p for p in than if p[0] not in(80,81)]; s.dx=dx; s.dy=dy; s.ban=None
    def ve(s): return ve(dich(s.than,s.dx,s.dy))
    def dao(s):
        """chi manh dao (78/79) -> de do mui dao"""
        return ve(dich([p for p in s.than if p[0] in(78,79)],s.dx,s.dy))
KH_=lambda n,dy=0,y=0:KT(nhun(fr[n],y) if y else fr[n],dy)
KHD_=lambda L,dy=0,y=0:KT(nhun(L,y) if y else L,dy)
U2_=U2
U3_=[[78,-13,-68,0]]+U3[1:]   # giu dao nhin sau: lat luoi theo chieu dai (78/4 -> 78/0), nguoi dung che 'bi nguoc'
# Giu dao nhin truoc theo anh nguoi dung gui (09/12/2026): nam tay nang ngang dinh dau ben trai hinh,
# luoi dao (79 goc, nam dep) vat qua tren toc sang phai. Tay ao 83 / nam tay 120 cua D1 nang them 6 pixel.
D1_=[[83,-12,-43,1],[120,-16,-47,7]]+D1[3:]+[[79,-19,-62,5]]
# D2, D3, U1 cu bi bo: canh tay nhin NGANG dan len than nhin THANG -> thanh tay thua (nguoi dung che 09/12/2026).
# Cung bo: dao dat vao tay buong thong / dao ru thang duoi nam tay -> "cam dao nguoc" (che 09/12/2026).
# Khung chem xong: tay BUONG XUOI (dang dung ve tay goc fr0 / fr22), dao 78 goc chia CHEO RA NGOAI,
# chan tay sat duoi nam tay, chuoi giau trong nam tay (nguoi dung chot 09/12/2026). Da bi che: tay thua (ghep tay ngang),
# dao ru thang duoi nam tay, nam tay gap ve giua bung cho dao cheo vao trong -> deu "cam nguoc".
def _chen_truoc(L,id_,them): i=[p[0] for p in L].index(id_); return L[:i]+them+L[i:]
# Theo anh nguoi dung gui: dau chuoi lo tren nam tay, luoi dao (78 goc) chech xuong ra ngoai ~45 do.
# Nhin truoc: dao lat theo chieu dai luoi (78/6) cho mui cong xuong (nguoi dung che "van bi nguoc"). Nhin sau giu 78/3 (nguoi dung chot ban cu dung).
DX_=_chen_truoc(fr[0],82,[[78,-39,-24,6]])   # nhin truoc: dao cheo ra ben trai hinh (tay phai nhan vat)
UX_=_chen_truoc(fr[22],85,[[78,5,-25,3]])    # nhin sau: dao cheo ra ben phai hinh, nam tay de len chuoi
# ---- nhin ngang (khung goc nhin TRAI; game tu lat khi nhin phai). 40 dao gio sau dau, 41 vung, 42/43 bo xuong truoc mat,
#      44 quet nguoc ra sau, 45/48/49 dao duoi ra sau, 50 thu dao thap truoc mat, 38/39 bat nhay, 36/37 dam lao, 33 the thu
NG1=[(KH_(40),None,.06),(KH_(40,y=1),None,.05),(KH_(41),0,.05),(KH_(42),1,.05),(KH_(43),2,.05),(KH_(43),3,.09),(KH_(43),4,.06),(KH_(33),None,.06)]
NG2=[(KH_(50),None,.06),(KH_(50,y=1),None,.04),(KH_(44),0,.05),(KH_(44),1,.05),(KH_(45),2,.05),(KH_(48),3,.09),(KH_(49),4,.06),(KH_(33),None,.06)]
NG3=[(KH_(40,y=2),None,.07),(KH_(38,-7),None,.05),(KH_(39,-14),None,.05),(KH_(39,-16),None,.05),(KH_(41,-10),0,.03),(KH_(42,-4),1,.03),(KH_(43),2,.05),(KH_(43),3,.06),(KH_(43),4,.12)]
# ---- nhin truoc: D1 dao gio tren trai -> DX chem xuong, tay buong, dao cheo ra ngoai
XU1=[(KHD_(D1_),None,.06),(KHD_(D1_,y=1),None,.05),(KHD_(DX_),0,.04),(KHD_(DX_),1,.04),(KHD_(DX_),2,.05),(KHD_(DX_),3,.09),(KHD_(DX_),4,.06),(KHD_(DX_),None,.06)]
XU2=[(KHD_(DX_),None,.06),(KHD_(DX_,y=1),None,.04),(KHD_(D1_),0,.04),(KHD_(D1_),1,.04),(KHD_(D1_),2,.05),(KHD_(D1_),3,.09),(KHD_(D1_),4,.06),(KHD_(DX_),None,.06)]
XU3=[(KHD_(D1_,y=2),None,.07),(KHD_(D1_,-7),None,.05),(KHD_(D1_,-14),None,.05),(KHD_(D1_,-16),None,.05),(KHD_(D1_,-10),0,.03),(KHD_(DX_,-4),1,.03),(KHD_(DX_),2,.05),(KHD_(DX_),3,.06),(KHD_(DX_),4,.12)]
# ---- nhin sau: U3 dao qua vai trai -> U2 dao dung tren dau -> UX chem xuong, tay buong, dao cheo ra ngoai
LE1=[(KHD_(U3_),None,.06),(KHD_(U3_,y=1),None,.05),(KHD_(U2_),0,.04),(KHD_(UX_),1,.04),(KHD_(UX_),2,.05),(KHD_(UX_),3,.09),(KHD_(UX_),4,.06),(KHD_(UX_),None,.06)]
LE2=[(KHD_(UX_),None,.06),(KHD_(UX_,y=1),None,.04),(KHD_(U2_),0,.04),(KHD_(U3_),1,.04),(KHD_(U3_),2,.05),(KHD_(U3_),3,.09),(KHD_(U3_),4,.06),(KHD_(UX_),None,.06)]
LE3=[(KHD_(U3_,y=2),None,.07),(KHD_(U3_,-7),None,.05),(KHD_(U3_,-14),None,.05),(KHD_(U3_,-16),None,.05),(KHD_(U2_,-10),0,.03),(KHD_(UX_,-4),1,.03),(KHD_(UX_),2,.05),(KHD_(UX_),3,.06),(KHD_(UX_),4,.12)]
# ---- chieu (K): giu dao gom khi (vong phep do game ve) roi bo xuong
CH_N=[(KH_(40),None,.08),(KH_(40,y=1),None,.08),(KH_(40),None,.08),(KH_(40,y=1),None,.08),(KH_(41),0,.05),(KH_(42),1,.05),(KH_(43),2,.06),(KH_(43),3,.1),(KH_(43),4,.12)]
CH_X=[(KHD_(D1_),None,.08),(KHD_(D1_,y=1),None,.08),(KHD_(D1_),None,.08),(KHD_(D1_,y=1),None,.08),(KHD_(DX_),0,.05),(KHD_(DX_),1,.05),(KHD_(DX_),2,.06),(KHD_(DX_),3,.1),(KHD_(DX_),4,.12)]
CH_L=[(KHD_(U3_),None,.08),(KHD_(U3_,y=1),None,.08),(KHD_(U3_),None,.08),(KHD_(U3_,y=1),None,.08),(KHD_(U2_),0,.05),(KHD_(UX_),1,.05),(KHD_(UX_),2,.06),(KHD_(UX_),3,.1),(KHD_(UX_),4,.12)]
# ---- hat tung (J-J-K): dao thap vay nguoc len, nhon nhay
HT_N=[(KH_(43),None,.06),(KH_(43,y=1),None,.035),(KH_(41,-3),0,.035),(KH_(40,-8),1,.035),(KH_(38,-12),2,.045),(KH_(38,-15),3,.06),(KH_(39,-9),4,.06),(KH_(33),None,.07)]
HT_X=[(KHD_(DX_),None,.06),(KHD_(DX_,y=1),None,.035),(KHD_(D1_,-3),0,.035),(KHD_(D1_,-8),1,.035),(KHD_(D1_,-12),2,.045),(KHD_(D1_,-15),3,.06),(KHD_(D1_,-9),4,.06),(KHD_(D1_),None,.07)]
HT_L=[(KHD_(UX_),None,.06),(KHD_(UX_,y=1),None,.035),(KHD_(U2_,-3),0,.035),(KHD_(U3_,-8),1,.035),(KHD_(U3_,-12),2,.045),(KHD_(U3_,-15),3,.06),(KHD_(U3_,-9),4,.06),(KHD_(U3_),None,.07)]
# ---- dam (luot roi J): thu dao thap, lao dam, tiep dat
DM_N=[(KH_(50),None,.05),(KH_(37),None,.09),(KH_(37),None,.09),(KH_(36),None,.12)]
DM_X=[(KHD_(DX_),None,.05),(KHD_(DX_),None,.09),(KHD_(DX_),None,.09),(KHD_(DX_),None,.12)]
DM_L=[(KHD_(UX_),None,.05),(KHD_(UX_),None,.09),(KHD_(UX_),None,.09),(KHD_(UX_),None,.12)]
def khop_vet(F,cx,cy,chieu,day=.5):
    """vet chem bam theo mui dao THAT cua khung ve tay: goc dau = mui dao luc lay da (khung ngay truoc vet),
       goc cuoi = mui dao o khung vet cuoi; chieu: +1 nguoc kim dong ho, -1 thuan (ghi tay theo tu the ve tay,
       vi hai dau cach nhau gan nua vong thi khong doan duoc). Ban kinh = mui dao xa nhat; elip det 0.85 (goc nhin 3/4)"""
    def mui(k):
        a=np.array(k.dao())[...,3]>0
        if not a.any(): return None
        ys,xs=np.nonzero(a); X=xs-OX-cx; Y=-(ys-OY-cy); d=np.hypot(X,Y); i=d.argmax()
        return math.degrees(math.atan2(Y[i],X[i])),d[i]
    co=[(k,p) for k,p,_ in F]; dau=next(i for i,(k,p) in enumerate(co) if p is not None); cuoi=max(i for i,(k,p) in enumerate(co) if p is not None)
    mm=[mui(k) for k,_ in co]; g0=(mm[dau-1] or mm[dau])[0]; g1=mm[cuoi][0]
    quay=((g1-g0)*chieu)%360*chieu
    R=max(m[1] for m in mm if m)*.92
    return (cx,cy,R,R*.85,0,g0,g0+quay,day)
# chieu vung (nhin trai / truoc / sau): ngang 1, 3, chieu: tu sau-tren qua dinh bo xuong truoc (+); ngang 2: quet nguoc
# qua truoc nguoi ra sau (+); xuong 1, 3: tren-trai cheo xuong phai (+), xuong 2: nguoc lai (-);
# len 1, len 3, chieu len: tu vai trai qua dinh bo xuong ben phai (-); len 2: nguoc lai (+); hat: vay tu thap len (ngang -, xuong -, len +)
DON=[('Ngang 1',NG1,khop_vet(NG1,-2,-30,1),1),('Ngang 2',NG2,khop_vet(NG2,-2,-30,1),0),('Ngang 3',NG3,khop_vet(NG3,-2,-36,1),1),
     ('Xuong 1',XU1,khop_vet(XU1,-4,-30,1),1),('Xuong 2',XU2,khop_vet(XU2,-4,-30,-1),1),('Xuong 3',XU3,khop_vet(XU3,-4,-34,1),1),
     ('Len 1',LE1,khop_vet(LE1,4,-32,-1),0),('Len 2',LE2,khop_vet(LE2,4,-32,1),0),('Len 3',LE3,khop_vet(LE3,4,-36,-1),0)]
CHIEU=[('Chieu ngang',CH_N,khop_vet(CH_N,-2,-30,1),1),('Chieu xuong',CH_X,khop_vet(CH_X,-4,-30,1),1),('Chieu len',CH_L,khop_vet(CH_L,4,-32,-1),0)]
HAT=[('Hat ngang',HT_N,khop_vet(HT_N,-2,-34,-1),1),('Hat xuong',HT_X,khop_vet(HT_X,-4,-34,-1),1),('Hat len',HT_L,khop_vet(HT_L,4,-34,1),0)]
DAM=[('Dam ngang',DM_N,(0,0,9,9,0,0,9,.1),1),('Dam xuong',DM_X,(0,0,9,9,0,0,9,.1),1),('Dam len',DM_L,(0,0,9,9,0,0,9,.1),0)]
# khung game tro toi: gong = 2 khung lay da luan phien; vao_gong = khung bat dau khi nha gong; vao_phan = khung bat dau phan cong
MOC={'gong':[0,1],'vao_gong':1,'vao_phan':0}
# ---------- luong kiem khi bay (luoi liem huong sang phai) va vet dam
def ve_khi():
    yy,xx=np.mgrid[0:64,0:64]; X=xx-31.5; Y=yy-31.5
    ng=29.5-np.hypot(X+2,Y); m=(ng>=0)&(np.hypot(X+20,Y)>33.5)
    lv=np.digitize(ng+ON[yy%64,(yy*5)%64]*2.5,[4.5,8,12.5]); a=np.zeros((64,64,4),np.uint8); a[m]=VM[::-1][lv[m]]
    for y in range(6,58,3):       # duoi khi keo ve sau
        c=ON1[y%64]; q=np.nonzero(m[y])[0]
        if len(q)==0 or c<.35: continue
        k=int(4+c*14); x0=max(0,q[0]-k); a[y,x0:q[0]]=VM[0]; a[y,max(0,q[0]-k//2):q[0]]=VM[1]
    luu(Image.fromarray(a),'kiem_khi')
    yy,xx=np.mgrid[0:24,0:96]; t=xx/95; w=11*np.power(t,.6)*np.clip((1-t)/.08,0,1)**.5; s=np.abs(yy-11.5)/np.maximum(w,.6); m=(s<=1)&(ON[yy,(xx//3)%64]*.9<t*1.5)
    lv=np.digitize(t*1.2-s*.7,[.1,.4,.7]); a=np.zeros((24,96,4),np.uint8); a[m]=VM[lv[m]]; luu(Image.fromarray(a),'vet_dam')
# ---------- luot: nguoi rap thap, lao di
def luot():
    tr57=fr[57]; tr58=fr[58]
    doc_t=[p for p in fr[8]]; doc_s=[p for p in fr[30]]
    return [ve(dich(tr57,2,14)),ve(dich(tr58,4,10)),ve(dich(tr58,4,11)),ve(fr[19]),
            ve(nhun(doc_t,3)),ve(nhun(doc_t,4)),ve(nhun([p for p in fr[10]],3)),ve(fr[9]),
            ve(nhun(doc_s,3)),ve(nhun(doc_s,4)),ve(nhun([p for p in fr[32]],3)),ve(fr[31])]
COT=18
def xuat():
    luu(SG,'song'); ve_khi(); TAT=[(n,F if isinstance(F[0][0],KT) else min_(F),v,tr) for n,F,v,tr in DON+CHIEU+HAT+DAM]
    cot=max(max(len(F) for _,F,_,_ in TAT),12); hang=len(TAT)+2
    W=Image.new('RGBA',(cot*CW,hang*CW)); V=Image.new('RGBA',(cot*CW,len(TAT)*CW))
    for j,(n,F,v,tr) in enumerate(TAT):
        for i,(c,p,_) in enumerate(F):
            W.paste(c.ve(),(i*CW,j*CW))
            if p is not None: V.paste(vet_(*v,p),(i*CW,j*CW))
    for i,c in enumerate([ve(fr[53]),ve(fr[54]),ve(fr[55]),ve(fr[56])]): W.paste(c,(i*CW,len(TAT)*CW))
    for i,c in enumerate(luot()): W.paste(c,(i*CW,(len(TAT)+1)*CW))
    luu(W,'combo'); khoi(W,'combo_khoi'); luu(V,'combo_vet'); NL=chr(10); TB=chr(9)
    g=['extends RefCounted','## Do tools/ve_combo.py tu tao: gio tung khung cua 9 don chem va 3 the mua chieu.','## Thu tu: ngang 1-2-3, xuong 1-2-3, len 1-2-3, roi chieu, hat tung, dam (moi loai ngang/xuong/len).','## vet = khung co vet chem; trung = khung trung dich (chieu: luc quat xuong).','## Ban ve tay (09/12/2026): gong = 2 khung khi gong; vao_gong / vao_phan = khung bat dau khi nha gong / phan cong.','',
       'const COT := %d'%cot,'const HANG := %d'%hang,'const HANG_VET := %d'%len(TAT),'const HANG_NGA := %d  # trung don, trung don, quy, nam'%len(TAT),'const HANG_LUOT := %d  # 4 khung moi huong: ngang, xuong, len'%(len(TAT)+1),'','const DON := [']
    for j,(n,F,v,tr) in enumerate(TAT):
        ph=[p for _,p,_ in F]
        if j>=15: trung=2
        elif j<9 or j>=12: trung=next(i for i,p in enumerate(ph) if p is not None and p>=.99)
        else: trung=next(i for i,p in enumerate(ph) if p is not None and p>=.99)   # chieu: luc dao bo xuong
        g.append(TB+'{gio = %s, vet = %s, truoc = %s, trung = %d, gong = %s, vao_gong = %d, vao_phan = %d},'%([round(x,4) for *_,x in F],str([p is not None for p in ph]).lower(),str(bool(tr)).lower(),trung,MOC['gong'],MOC['vao_gong'],MOC['vao_phan']))
        print(n,len(F),'khung',round(sum(x for *_,x in F),2),'giay, trung',trung)
    open(GOC+'/chien_dau/combo.gd','w',newline=NL).write(NL.join(g+[']','']))
    S=3; A=CW*S; D0=[fr[33],fr[0],fr[22]]; fs=[];tg=[]
    def anh(lst):
        f=Image.new('RGB',(A*3,A),(150,150,140))
        for k,c in enumerate(lst): b=c.resize((A,A),0); f.paste(b,(k*A,0),b)
        return f
    for b in range(6):
        L=[TAT[h*3+b] if b<3 else TAT[b*3+h] for h in range(3)]; n=max(len(x[1]) for x in L)
        for i in range(n):
            o_=[]
            for _,F,v,tr in L:
                c,p,_=F[min(i,len(F)-1)]; q=Image.new('RGBA',(CW,CW)); a=vet_(*v,p) if p is not None and i<len(F) else Image.new('RGBA',(CW,CW))
                for z in ((c.ve(),a) if tr else (a,c.ve())): q.alpha_composite(z)
                o_.append(q)
            fs.append(anh(o_)); tg.append(max(20,int(max(F[min(i,len(F)-1)][2] for _,F,_,_ in L)*1000)))
    tg[-1]=500; fs[0].save(GOC+'/games-project/hinh/9-combo.gif',save_all=True,append_images=fs[1:],duration=tg,loop=0)
if __name__=='__main__': xuat()
