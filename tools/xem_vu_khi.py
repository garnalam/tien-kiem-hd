"""Xem thu lop vu khi rieng: cam tay khi chem; doi kiem bac/do. Chay sau tools/lam_sach_sprite.py va tools/tach_vu_khi.py"""
import json, numpy as np, colorsys
from PIL import Image, ImageDraw, ImageFont
L='gen_ai/ket_qua/sach/'; K='gen_ai/ket_qua/kim1_nam/'; info=json.load(open(K+'diem_cam.json'))
vk0=np.array(Image.open('gen_ai/ket_qua/vu_khi/kiem_mau.png').convert('RGBA')); CAM=np.array(info['_vu_khi']['cam'],float)
def nhuom(vk,ram):
    o=vk.copy()
    for y in range(vk.shape[0]):
        for x in range(vk.shape[1]):
            r,g,b,al=vk[y,x]
            if not al: continue
            h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255)
            if s<.3 and l>.3 and x>8:
                i=min(len(ram)-1,int(l*len(ram)*.999)); o[y,x,:3]=[int(ram[i][j:j+2],16) for j in (0,2,4)]
    return o
DO=nhuom(vk0,['5a1020','8a1a22','c2301e','e8602a','f8a040','fde0a0'])
VO=nhuom(vk0,['2a1a1a','3c2422','52302a','6a3e32','6a3e32','8a5a40'])   # vo kiem
def xoay(vk,goc):
    t=np.radians(goc); c,s=np.cos(t),np.sin(t); H,W=vk.shape[:2]; R=int(np.hypot(H,W))+2
    out=np.zeros((2*R+1,2*R+1,4),np.uint8)
    yy,xx=np.mgrid[-R:R+1,-R:R+1].astype(float)
    sx=c*xx+s*yy+CAM[0]; sy=-s*xx+c*yy+CAM[1]
    ix=np.floor(sx+.5).astype(int); iy=np.floor(sy+.5).astype(int); ok=(ix>=0)&(ix<W)&(iy>=0)&(iy<H)
    out[ok]=vk[iy[ok],ix[ok]]; return out,R
def dan(nen,vk,goc,p,truoc=True):
    r,R=xoay(vk,goc); C=Image.new('RGBA',nen.size,(0,0,0,0)); C.paste(Image.fromarray(r),(int(p[0])-R,int(p[1])-R))
    if not truoc: return Image.alpha_composite(C,nen)
    o=Image.alpha_composite(nen,C); A=np.array(o); N=np.array(nen)
    # nam tay de len chuoi kiem: pixel da gan diem cam giu tren cung
    yy,xx=np.mgrid[:A.shape[0],:A.shape[1]]; gan=np.hypot(xx-p[0],yy-p[1])<=3.2
    r,g,b,al=[N[...,i].astype(int) for i in range(4)]; da=(al>0)&(r>170)&(r>g+15)&(g>b)
    A[gan&da]=N[gan&da]; return Image.fromarray(A)
CW,CH,OX=130,108,30
def dau_x(im): a=np.array(im)[...,3]>0; return np.nonzero(a[:a.shape[0]//3])[1].mean()
def dat(im):
    c=Image.new('RGBA',(CW,CH),(0,0,0,0)); dx=int(round(65-dau_x(im))); dy=CH-2-im.height; c.paste(im,(dx,dy),im); return c,dx,dy
def lung(im):   # diem deo sau lung: mep trai than o tam vai
    a=np.array(im)[...,3]>0; y=int(im.height*.45); xs=np.nonzero(a[y])[0]; return xs.min()+8,int(im.height*.34)
khung=[]
for vk,ten in ((vk0,'bac'),(DO,'do')):
    for k in range(6):
        im=Image.open(f'{L}kim1_nam_di_ngang_{k}.png').convert('RGBA'); c,dx,dy=dat(im); bx,by=lung(im)
        khung.append((c,110))
    for k,t in zip(range(4),(200,90,90,260)):
        im=Image.open(f'{K}chem1_ngang_{k}.png').convert('RGBA'); c,dx,dy=dat(im); d=info['chem1_ngang'][k]
        khung.append((dan(c,vk,d['goc'],(d['tay'][0]+dx,d['tay'][1]+dy)),t))
Z=3; out=[]
for im,t in khung:
    b=Image.new('RGBA',(CW*Z,CH*Z),(118,128,104,255)); b.alpha_composite(im.resize((CW*Z,CH*Z),Image.NEAREST)); out.append((b.convert('RGB'),t))
out[0][0].save('gen_ai/ket_qua/kim1_nam_thu_vu_khi.gif',save_all=True,append_images=[o for o,_ in out[1:]],duration=[t for _,t in out],loop=0)
# bang: goc AI | da tach | ghep bac | ghep do
F=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',20)
rows=[]
for nhan,f in (('Ảnh AI (cầm kiếm)',lambda k:Image.open(f'{L}kim1_nam_chem1_ngang_{k}.png').convert('RGBA')),
               ('Đã tách kiếm (tay không)',lambda k:Image.open(f'{K}chem1_ngang_{k}.png').convert('RGBA')),
               ('Game ghép kiếm bạc',lambda k:None),('Game ghép kiếm đỏ',lambda k:None)):
    rows.append(nhan)
W=CW*Z*4+60; H=(CH*Z+40)*4+20; S=Image.new('RGB',(W,H),(118,128,104)); d=ImageDraw.Draw(S)
for r,nhan in enumerate(rows):
    y=10+r*(CH*Z+40); d.text((20,y),nhan,fill=(20,20,28),font=F)
    for k in range(4):
        if r==0: c,_,_=dat(Image.open(f'{L}kim1_nam_chem1_ngang_{k}.png').convert('RGBA'))
        else:
            im=Image.open(f'{K}chem1_ngang_{k}.png').convert('RGBA'); c,dx,dy=dat(im); dd=info['chem1_ngang'][k]
            if r>1: c=dan(c,vk0 if r==2 else DO,dd['goc'],(dd['tay'][0]+dx,dd['tay'][1]+dy))
        g=c.resize((CW*Z,CH*Z),Image.NEAREST); S.paste(g,(20+k*CW*Z,y+30),g)
S.save('gen_ai/ket_qua/kim1_nam_tach_kiem.png'); print(S.size)
