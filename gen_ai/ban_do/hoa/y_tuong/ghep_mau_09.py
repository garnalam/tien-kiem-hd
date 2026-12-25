# Anh mau Hoang Sa: bo duong phia bac, thay lieu do giong san ho, bo xuong lac da co buou, bo thanh ngang tren coc
from PIL import Image, ImageDraw, ImageFilter
Y='D:/tien-kiem-hd/gen_ai/ban_do/hoa/y_tuong/'; g=Image.open(Y+'goc/09_chatgpt.png').convert('RGB'); o=g.copy()
def va(s,p,m=10):
    c=g.crop(s); w,h=c.size; k=Image.new('L',(w,h),0); ImageDraw.Draw(k).rectangle((m,m,w-m,h-m),fill=255); o.paste(c,p,k.filter(ImageFilter.GaussianBlur(m*.6)))
va((1040,480,1230,600),(610,190),14); va((1040,480,1230,600),(680,150),14); va((1040,480,1230,600),(560,250),14); va((1040,480,1230,600),(690,250),14)
va((440,55,690,165),(660,70),16); va((1040,480,1230,600),(800,130),14)
for p in ((110,215),(60,440),(60,660),(1200,655)): va((1040,480,1230,600) if p[0]!=1200 else (1040,480,1230,600),p,10)
va((1040,480,1230,600),(165,690),10); va((1040,480,1230,600),(235,690),10)
for x,y in ((91,259),(227,345),(478,276),(627,212),(900,210),(716,722),(823,775),(1235,371),(1364,316)):
    for a in (-20,5): o.paste(g.crop((x+a,y-26,x+a+15,y-12)),(x+a,y-8))
t=Image.open('D:/tien-kiem-hd/gen_ai/ban_do/hoa/cho_sa_mac/toan_canh_3d.png').convert('RGB').crop((355,634,412,664))
for x,y,w in ((130,215,120),(80,450,130),(80,670,120),(1215,665,140)):
    h=round(w*.55); c=t.resize((w,h),1); q=c.load(); k=Image.new('L',(w,h),0); kk=k.load()
    for i in range(w):
        for j in range(h):
            r,gg,b=q[i,j]; kk[i,j]=255 if ((i-w*.5)/(w*.46))**2+((j-h*.55)/(h*.5))**2<1 and (r-gg>38 and b>gg-22 or r+gg+b<330) else 0
    o.paste(c,(x,y),k.filter(ImageFilter.MaxFilter(3)))
o.paste(g.crop((165,512,345,612)),(165,512)); o.save(Y+'mau_09.png')
