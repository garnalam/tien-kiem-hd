import sys
from PIL import Image, ImageDraw
A='gen_ai/ban_do/kim/pho_ren_kiem/ai/'; ten=sys.argv[2:]; o=Image.new('RGBA',(1500,1100),(70,74,90,255)); d=ImageDraw.Draw(o); x=y=0; hm=0
for t in ten:
    im=Image.open(A+t+'.png').convert('RGBA'); b=im.getbbox(); im=im.crop(b)
    if x+im.width+10>1500: x=0; y+=hm+24; hm=0
    o.alpha_composite(im,(x,y+14)); d.text((x,y),f'{t} {im.width}x{im.height}',fill=(255,255,0)); x+=max(im.width,90)+12; hm=max(hm,im.height)
o.crop((0,0,1500,min(1100,y+hm+20))).save(sys.argv[1])
