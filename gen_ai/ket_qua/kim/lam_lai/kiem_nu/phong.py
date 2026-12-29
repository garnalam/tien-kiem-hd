# phóng to các khung kèm lưới để gõ tay chắn kiếm: phong.py hướng đoạn/khung,.. ảnh
import sys
from PIL import Image, ImageDraw
h=sys.argv[1]; L=sys.argv[2].split(','); n=len(L); c=7; Z=3; V=Image.new('RGB',(c*130*2+0,-(-n//c)*140*2),(64,78,60)); d=ImageDraw.Draw(V)
y0=60 if h=='south' else 84
for i,s in enumerate(L):
    t,k=s.split('/'); a=Image.open(f'gen_ai/don_moi/kim_kiem/moi/{t}/{h}_1/{int(k):02d}.png').convert('RGBA').crop((63,y0,193,y0+140)).resize((260,280),0); X,Y=i%c*260,i//c*280; V.paste(a,(X,Y),a)
    for g in range(70,193,10): d.line((X+(g-63)*2,Y,X+(g-63)*2,Y+(280 if g%50==0 else 4)),fill=(255,80,80) if g%50==0 else 'white')
    for g in range(y0+(-y0)%10,y0+140,10): d.line((X,Y+(g-y0)*2,X+(260 if g%50==0 else 4),Y+(g-y0)*2),fill=(255,80,80) if g%50==0 else 'white')
    d.text((X+8,Y+6),s,fill='yellow')
V.save(sys.argv[3])
