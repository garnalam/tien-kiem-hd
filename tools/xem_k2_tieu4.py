import math,sys
from PIL import Image
G='gen_ai/ket_qua/hoa/nu_tieu4/dl/Ghep/animations'; V='gen_ai/ket_qua/hoa/vfx/t4_cua_lua'
T=Image.open('gen_ai/ket_qua/hoa/nu_tieu4/moi_J/tieu.png').convert('RGBA')
def cat(p,n,c,w):
    im=Image.open(p).convert('RGBA'); return [im.crop(((i%c)*w,(i//c)*w,(i%c+1)*w,(i//c+1)*w)) for i in range(n)]
BANH=cat(f'{V}/banh.png',16,4,144); DAT=cat(f'{V}/dat.png',16,4,48); BUNG=cat(f'{V}/bung.png',9,3,96)
TRAN=[T.rotate(-22.5*i,resample=Image.NEAREST,expand=True) for i in range(16)]
for i in range(16):
    r=T.rotate(-22.5*i,resample=Image.NEAREST,expand=True); BANH[i].alpha_composite(r,(72-r.width//2,72-r.height//2))
# huong: (thu muc, tha, giu, bat, tay tha, tay bat, huong bay)
DON={'ngang':('K2_t4m_ngang/west',8,12,13,(37,76),(37,74),(-1,0)),
     'xuong':('K2_t4m_xuong/south',8,13,14,(77,95),(40,79),(0,1)),
     'len':  ('K2_t4m_len/north',7,11,12,(45,62),(45,62),(0,-1))}
DI,QUAY,VE,XA,DAT_Y,CHAN=10,16,10,120,24,95
NO,TAT=3,3
def ease_out(u): return 1-(1-u)**2
def ease_in(u): return u*u
def lam(ten):
    d,tha,giu,bat,R,C,(hx,hy)=DON[ten]
    fr=[Image.open(f'{G}/{d}/frame_{k:03d}.png').convert('RGBA') for k in range(16 if ten=='len' else 17)]
    ray=CHAN-DAT_Y
    # duong lan: tu tay xuong ray dat roi lan theo huong
    if hx: T0=(R[0],ray); TT=(R[0]+hx*XA,ray)
    else: T0=R; TT=(R[0],R[1]+hy*XA)
    tl=[]  # moi tick: (khung than, vi tri banh hoac None, so khung banh)
    for k in range(tha): tl.append((k,None))
    t_tha=len(tl)
    for i in range(DI):
        u=ease_out((i)/(DI-1)); p=(R[0]+(TT[0]-R[0])*u, (T0[1] if hx else R[1])+(TT[1]-(T0[1] if hx else R[1]))*u)
        if i==0: p=R
        elif hx: p=(p[0], R[1]+(ray-R[1])*min(1,i/3))
        tl.append((min(tha+i,giu),p))
    t_toi=len(tl)
    for i in range(QUAY): tl.append((giu,TT))
    for i in range(1,VE+1):
        u=ease_in(i/VE); tl.append((giu,(TT[0]+(C[0]-TT[0])*u,TT[1]+(C[1]-TT[1])*u)))
    for k in range(bat,len(fr)): tl.append((k,None))
    for k in range(4): tl.append((len(fr)-1,None))
    W=H=640; O=(256,256); anh=[]
    vet=[]  # (t bat dau, x, y)
    for t,(k,p) in enumerate(tl[:t_toi]):
        if p and t>t_tha+NO: vet.append((t,p[0],p[1]+DAT_Y))
    for a in range(4):
        vet.append((t_toi+2*a,TT[0]+18*math.cos(a*1.57+0.6),TT[1]+DAT_Y+8*math.sin(a*1.57+0.6)))
    for t,(k,p) in enumerate(tl):
        c=Image.new('RGBA',(W,H))
        sau,truoc=[],[]
        for (t0,x,y) in vet:
            j=t-t0
            if 0<=j<16: (sau if y<CHAN else truoc).append((DAT[j],x,y-15))  # goc lua o (24,39)
        if p:
            tran = t<t_tha+NO or t>len(tl)-len(fr)+bat-1-TAT-1 and t<len(tl)
            tran = t<t_tha+NO or (t_toi+QUAY+VE-TAT<=t<t_toi+QUAY+VE)
            (sau if p[1]+DAT_Y<CHAN-2 else truoc).append(((TRAN if tran else BANH)[t%16],p[0],p[1]))
        pb=tl[t_tha+NO][1]
        if 0<=t-(t_tha+NO)<9: truoc.append((BUNG[t-(t_tha+NO)],pb[0],pb[1]))
        for im,x,y in sau: c.alpha_composite(im,(int(O[0]+x-im.width//2),int(O[1]+y-im.height//2)))
        c.alpha_composite(fr[k],O)
        for im,x,y in truoc: c.alpha_composite(im,(int(O[0]+x-im.width//2),int(O[1]+y-im.height//2)))
        anh.append(c)
    bb=[a.getbbox() for a in anh]; bb=(min(b[0] for b in bb)-6,min(b[1] for b in bb)-6,max(b[2] for b in bb)+6,max(b[3] for b in bb)+6)
    return [a.crop(bb) for a in anh]
cot=[lam(t) for t in ('ngang','xuong','len')]
n=max(len(c) for c in cot); Wt=sum(c[0].width for c in cot)+16; Ht=max(c[0].height for c in cot)
out=[]
for i in range(n):
    b=Image.new('RGBA',(Wt,Ht),(64,78,60,255)); x=0
    for c in cot:
        b.alpha_composite(c[min(i,len(c)-1)],(x,(Ht-c[0].height)//2)); x+=c[0].width+8
    out.append(b.resize((Wt*2,Ht*2),Image.NEAREST))
pal=[o.convert('P',palette=Image.ADAPTIVE,colors=255) for o in out]
pal[0].save(sys.argv[1],save_all=True,append_images=pal[1:],duration=50,loop=0,disposal=2)
# bang khung tinh
sel=list(range(0,n,3))[:16]; s=Image.new('RGBA',(Wt*4,Ht*((len(sel)+3)//4)),(64,78,60,255))
for j,i in enumerate(sel): s.alpha_composite(out[i].resize((Wt,Ht),Image.NEAREST),((j%4)*Wt,(j//4)*Ht))
s.save(sys.argv[2]); print(n,Wt,Ht)
