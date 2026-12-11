"""Xuat hinh quai va chieu.   python tools/hinh_danh.py  (o thu muc project)"""
import os
import numpy as np
from scipy import ndimage as nd
GOC=os.getcwd()
exec(open('tools/ve_don.py',encoding='utf8').read().split('NGANG=')[0])
def imp(p,normal=False):
    if not os.path.exists(p+'.import'): open(p+'.import','w',newline='\n').write('[remap]\n\nimporter="texture"\ntype="CompressedTexture2D"\n\n[params]\n\ncompress/mode=0\nmipmaps/generate=false\nprocess/fix_alpha_border=true\ncompress/normal_map=%d\ndetect_3d/compress_to=0\n'%(1 if normal else 2))
def luu(im,ten): p=f'{GOC}/chien_dau/{ten}.png'; im.save(p); imp(p)
def khoi(im,ten):      # normal map, cung cach voi tools/tao_khoi.py
    a=np.array(im); m=a[...,3]>127
    h=nd.gaussian_filter(np.sqrt(np.clip(nd.distance_transform_edt(m),0,7)/7)*7,.9)+nd.gaussian_filter(np.where(m,a[...,:3]/255.@np.array([.3,.59,.11]),0),.7)*2
    gy,gx=np.gradient(h); n=np.dstack([-gx*.8,gy*.8,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    p=f'{GOC}/chien_dau/{ten}.png'; Image.fromarray(((n*.5+.5)*255).astype(np.uint8)).save(p); imp(p,True)
# --- quai, chieu (don chem cua nhan vat: tools/ve_combo.py)
def khung(q,f,w,h,ox,oy):
    c=Image.new('RGBA',(w,h))
    for g,x,y in t.frame(q,f):
        X,Y=x+ox,y+oy
        if X>=w or Y>=h or -X>=g.width or -Y>=g.height: continue
        c.alpha_composite(g.crop((max(0,-X),max(0,-Y),g.width,g.height)),(max(0,X),max(0,Y)))
    return c
tai=lambda n:t.load('%x'%t.cell(n,1),'%x'%t.cell(n,0))
W=Image.new('RGBA',(96*12,72*3))            # quai: ma, khi, coc (hinh goc quay phai)
for j,n in enumerate((40,34,36)):
    q=tai(n)
    for i in range(min(12,len(q['fr']))): W.paste(khung(q,i,96,72,48,64),(i*96,j*72))
luu(W,'quai'); khoi(W,'quai_khoi')
luu(khung(tai(8),4,120,40,78,34).crop((0,0,120,40)).transpose(T.ROTATE_90),'kiem_lon')     # mui kiem chi xuong
luu(khung(tai(28),0,16,36,8,32).transpose(T.ROTATE_180),'kiem_nho')
W=Image.new('RGBA',(72*8,72)); q=tai(68)
for i in range(8): W.paste(khung(q,10+i,72,72,36,64),(i*72,0))
luu(W,'no')
luu(reg(o['im'],*o['reg'][87],0),'mat')
# vong phep bat quai, nam tren mat dat
yy,xx=np.mgrid[0:96,0:96]; X,Y=xx-47.5,yy-47.5; rr=np.hypot(X,Y); gg=np.degrees(np.arctan2(Y,X))%360; a=np.zeros((96,96,4),np.uint8)
ve_=lambda m,h:a.__setitem__(m,(int(h[:2],16),int(h[2:4],16),int(h[4:],16),255))
ve_((rr<47)&(rr>=45),'70c8f8'); ve_((rr<43.5)&(rr>=42.5),'3860e8'); ve_((rr<28)&(rr>=26.5),'70c8f8'); ve_((rr<14)&(rr>=13),'9ef8f8')
for k,q in enumerate((0,1,2,4,3,5,6,7)):
    t_=k*45*np.pi/180; u=X*np.cos(t_)+Y*np.sin(t_); w=-X*np.sin(t_)+Y*np.cos(t_)
    for b in range(3): ve_((abs(u-(31.5+b*3.6))<1)&(abs(w)<6)&((abs(w)>1.3) if q>>b&1 else True),'f8f8f8')
for k in range(2):
    d=np.full(rr.shape,-99.)
    d=np.max([X*np.cos(g)+Y*np.sin(g) for g in [(k*60+120*i)*np.pi/180 for i in range(3)]],axis=0); ve_((abs(d-13)<.8)&(rr<27),'3860e8')
luu(Image.fromarray(a),'vong_phep')
