"""Dat nhan vat AI (kim1_nam) canh nhan vat chinh hien tai tren nen san game, chay cac dong tac di chuyen.
Dung tho / chay: tu dung tu khung co san (tam thoi, cho den khi gen anh that).
Chay: python tools/thu_trong_canh.py -> gen_ai/ket_qua/kim1_nam_trong_canh.gif + .png"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
S='gen_ai/ket_qua/sach/'; HERO=Image.open('nhan_vat/di_chuyen.png').convert('RGBA'); O=72
NEN=Image.open('docs/so_sanh_nhan_vat.png').convert('RGB').crop((0,0,1680,330))
Z_CU=3; Z_MOI=2; DAT=322          # phong to nhan vat cu x3 (nhu trong game), moi x2; dong dat chan
F=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',19)

def nap(t): return Image.open(S+t+'.png').convert('RGBA')
def cat(im): return im.crop(im.getbbox())

def tho(im,n=4,cat_y=.56):
    """dung tho: phan tren eo nhun xuong 1px"""
    a=np.array(im); y0=int(a.shape[0]*cat_y); out=[]
    for d in (0,0,1,1)[:n]:
        b=np.zeros((a.shape[0]+1,a.shape[1],4),np.uint8); b[1:]=a
        if d:
            tren=a[:y0]; m=tren[...,3]>0; vung=b[1+d:1+d+y0]; vung[m]=tren[m]
            b[1:1+d]=np.where(b[1:1+d,...,3:4]>0,b[1:1+d],0)
            b[1:1+d][:]=0
        out.append(Image.fromarray(b))
    return out

def chay(ds):
    """chay tam: nghieng nguoi ve truoc + nhun len xuong tu khung di"""
    out=[]
    for k,im in enumerate(ds):
        a=np.array(im); H,W=a.shape[:2]; lean=4; b=np.zeros((H+3,W+lean,4),np.uint8)
        bob=(0,2,1,0,2,1)[k%6]
        for y in range(H):
            dx=int(round(lean*(1-y/H))); b[y+3-bob,dx:dx+W]=np.where(a[y,:,3:4]>0,a[y],b[y+3-bob,dx:dx+W])
        out.append(Image.fromarray(b))
    return out

def hero(hang,lat):
    fs=[HERO.crop((i*O,hang*O,(i+1)*O,(hang+1)*O)) for i in range(8)]
    return [f.transpose(Image.FLIP_LEFT_RIGHT) if lat else f for f in fs]

di=[nap(f'kim1_nam_di_ngang_{k}') for k in range(6)]
COT=[('Đứng (mặt trước)', hero(1,False), 140, tho(cat(nap('kim1_nam_0'))), 220),
     ('Đứng (nghiêng)',   hero(2,True),  140, tho(cat(nap('kim1_nam_nghieng_0'))), 220),
     ('Đi (nghiêng)',     hero(5,True),  110, di, 120),
     ('Chạy (nghiêng)',   hero(8,True),  80,  chay(di), 75),
     ('Đi (mặt trước)',   hero(4,False), 110, None, 0)]
CW=NEN.width//len(COT)
def dau_x(im): a=np.array(im)[...,3]>0; return np.nonzero(a[:max(1,a.shape[0]//3)])[1].mean()

T=0; MS=40; TONG=2400; khung=[]
while T<TONG:
    c=Image.new('RGBA',(NEN.width,NEN.height+40),(16,16,26,255)); c.paste(NEN,(0,0)); d=ImageDraw.Draw(c)
    for i,(ten,hf,hms,mf,mms) in enumerate(COT):
        x0=i*CW
        h=hf[(T//hms)%len(hf)]; g=h.resize((O*Z_CU,O*Z_CU),Image.NEAREST)
        c.alpha_composite(g,(x0+CW//2-70-g.width//2, DAT-g.height+6*Z_CU))
        if mf:
            m=mf[(T//mms)%len(mf)]; g=m.resize((m.width*Z_MOI,m.height*Z_MOI),Image.NEAREST)
            cx=x0+CW//2+60; c.alpha_composite(g,(int(cx-dau_x(m)*Z_MOI), DAT-g.height))
        else:
            d.text((x0+CW//2+20,DAT-120),'chưa có\n(cần gen)',fill=(255,255,255),font=F,stroke_width=3,stroke_fill=(20,20,28))
        d.text((x0+14,NEN.height+8),ten,fill=(240,240,240),font=F)
    khung.append(c.convert('RGB')); T+=MS
khung[0].save('gen_ai/ket_qua/kim1_nam_trong_canh.gif',save_all=True,append_images=khung[1:],duration=MS,loop=0)
khung[3].save('gen_ai/ket_qua/kim1_nam_trong_canh.png'); print(len(khung),khung[0].size)
