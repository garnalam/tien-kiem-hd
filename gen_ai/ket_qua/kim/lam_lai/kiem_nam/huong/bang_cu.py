import sys, os
from PIL import Image, ImageDraw
G='gen_ai/don_moi/kim_kiem_nam/'
h=sys.argv[1]; R=['kn1_nhat_thiem','kn2_mai_hoa','kn3_kiem_khi','kn4_ngu_kiem','kn5_van_kiem','j1','j2','j3','k']
o=[]
for r in R:
    d=f'{G}{r}/sach/{h}/'; F=sorted(f for f in os.listdir(d) if f.endswith('.png')); o.append((r,[Image.open(d+f).convert('RGBA') for f in F])); print(r,len(F),o[-1][1][0].size)
C=17; w=150; H=150
rows=sum(-(-len(f)//C) for _,f in o); V=Image.new('RGB',(C*w,rows*H),(64,78,60)); d=ImageDraw.Draw(V); y=0
for r,f in o:
    bb=[a.getbbox() for a in f]; cx=sum(b[0]+b[2] for b in bb)//(2*len(bb)); by=max(b[3] for b in bb)
    for i,a in enumerate(f):
        X,Y=i%C*w,(y+i//C)*H; c=a.crop((cx-75,by-148,cx+75,by+2)); V.paste(c,(X,Y),c); d.text((X+3,Y+2),f'{r[:3]}/{i}',fill='yellow')
    y+=-(-len(f)//C)
V.save(sys.argv[2])
