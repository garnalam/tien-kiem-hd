import sys
from PIL import Image, ImageDraw
G='gen_ai/don_moi/kim_kiem_nam/moi/'; I=[q.split('/') for q in sys.argv[2].split(',')]; V=Image.new('RGB',(5*380,-(-len(I)//5)*380),(64,78,60)); d=ImageDraw.Draw(V)
for i,(h,c,k) in enumerate(I):
    a=Image.open(f"{G}{c}/sach_{'south' if h=='s' else 'north'}/{int(k):02d}.png"); b=a.getbbox(); m=((b[0]+b[2])//2,(b[1]+b[3])//2); a=a.crop((m[0]-63,m[1]-63,m[0]+64,m[1]+64)).resize((381,381),0); V.paste(a,(i%5*380,i//5*380),a); d.text((i%5*380+3,i//5*380+3),f'{h}{c}/{k}',fill='yellow')
V.save(sys.argv[1])
