"""GIF tổng: 9 nhân vật mới, mỗi ô lần lượt đứng -> đi -> chạy (ngang/trước/sau) -> trúng đòn -> ngã."""
import os
from PIL import Image, ImageDraw, ImageFont
DS=[('kim/nu_giao','Kim nữ giáo'),('kim/nam_kiem','Kim nam kiếm'),('moc/nu_cung','Mộc nữ cung'),
    ('moc/nam_gay','Mộc nam gậy'),('thuy/nu_truong','Thủy nữ trượng'),('thuy/nam_quat','Thủy nam quạt'),
    ('hoa/nu_dai_dao','Hỏa nữ đại đao'),('hoa/nam_tieu4','Hỏa nam phi tiêu'),('tho/nu_riu','Thổ nữ rìu')]
MAU={'hoa/nam_tieu4':('south','north')}   # hướng chạy dùng mẫu chay_mau
PHA=[('Đứng','dung8','south',16),('Đi','di16','west',16),('Đi','di16','south',16),('Chạy','chay16','west',16),
     ('Chạy','chay16','south',16),('Chạy','chay16','north',16),('Trúng đòn','trung_don2','west',9),('Ngã','nga','west',12)]
F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',15)
def khung(t,a,h):
    dl=f'gen_ai/ket_qua/{t}/dl'
    if a=='nga': d=f'{dl}/Idle/animations/nga/{h}'
    else:
        if a=='chay16' and h in MAU.get(t,()): a='chay_mau'
        d=f'{dl}/Ghep/animations/{a}/{h}'
    fs=[Image.open(f'{d}/{f}').convert('RGBA') for f in sorted(os.listdir(d))]
    if a=='trung_don2': fs=[fs[0]]+fs[3:]   # khung 1-2 AI vẽ vệt đỏ: bỏ
    return fs
def o136(im):
    c=Image.new('RGBA',(136,136)); c.alpha_composite(im,((136-im.width)//2,(136-im.height)//2)); return c
Z=2; W=136*Z; H=W+22; anh=[]
nguon={t:[(p,khung(t,a,h),n) for p,a,h,n in PHA] for t,_ in DS}
tong=sum(n for *_,n in PHA)
for i in range(tong):
    g=Image.new('RGBA',(3*W,3*H),(52,60,52,255)); d=ImageDraw.Draw(g)
    for k,(t,ten) in enumerate(DS):
        j=i
        for p,fs,n in nguon[t]:
            if j<n: break
            j-=n
        f=fs[min(j,len(fs)-1)] if p in ('Ngã','Trúng đòn') else fs[j%len(fs)]
        x=(k%3)*W; y=(k//3)*H
        g.alpha_composite(o136(f).resize((W,W),Image.NEAREST),(x,y+22))
        d.text((x+8,y+3),ten,font=F,fill=(255,225,120)); d.text((x+W-8,y+3),p,font=F,fill='white',anchor='ra')
    anh.append(g.convert('RGB'))
anh[0].save('gen_ai/ket_qua/tong_hop/di_chuyen_9_nhan_vat.gif',save_all=True,append_images=anh[1:],duration=75,loop=0)
print(len(anh))
