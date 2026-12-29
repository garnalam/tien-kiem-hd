# dò bàn tay xa thân nhất trên từng khung lan30 kn4_kim_tieu (màu da, bỏ mặt và chân) -> gen_ai/don_moi/hoa_tieu4/kn4_kim_tieu/tay_do.json; ảnh soát ở thư mục tạm
import sys, glob, json; from PIL import Image, ImageDraw; import numpy as np
G='gen_ai/don_moi/hoa_tieu4/kn4_kim_tieu/lan30/'; CH=(88,131); R={}
for h in ('east','south','north'):
    fs=sorted(glob.glob(G+h+'/*.png')); L=[]; V=Image.new('RGB',(len(fs)*96*3//2+10, 130*3//2*1),(90,100,110)); 
    V=Image.new('RGB',(12*144, ((len(fs)+11)//12)*160),(90,100,110)); d=ImageDraw.Draw(V)
    for i,f in enumerate(fs):
        a=np.array(Image.open(f).convert('RGBA')).astype(int); al=a[...,3]>0; ys,xs=np.nonzero(al); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
        r,g,b=a[...,0],a[...,1],a[...,2]; da=al&(r>185)&(g>115)&(b>95)&(r-b>45)&(r-b<120)
        cx=(x0+x1)/2; ty=y0+24
        yy,xx=np.nonzero(da); m=~((yy<y0+22)&(abs(xx-cx)<9))      # bỏ mặt
        m&=yy<y1-19; yy,xx=yy[m],xx[m]
        if len(xx): k=np.argmax((xx-cx)**2+((yy-ty)*.8)**2); p=(int(xx[k]),int(yy[k]))
        else: p=None
        L.append(None if p is None else (p[0]-CH[0],p[1]-CH[1]))
        im=Image.open(f).convert('RGBA').crop((40,60,136,150)); im=im.resize((144,135),0); x=(i%12)*144; y=(i//12)*160; V.paste(im,(x,y),im); d.text((x+2,y+140),str(i),fill='white')
        if p: px=x+(p[0]-40)*1.5; py=y+(p[1]-60)*1.5; d.ellipse((px-4,py-4,px+4,py+4),outline=(0,255,0),width=2)
    R[h]=L; V.save(f'C:/Users/itadori-tran/AppData/Local/Temp/claude/s/828877237978/scratchpad/tay_{h}.png')
json.dump(R,open(G+'../tay_do.json','w'))
