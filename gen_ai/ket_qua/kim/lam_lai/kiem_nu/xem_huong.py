from PIL import Image, ImageDraw
import glob, sys
D='gen_ai/don_moi/kim_kiem/'; BO={1:'kn1_nhat_thiem',2:'kn2_mai_hoa',3:'kn3_kiem_khi',4:'kn4_ngu_kiem',5:'kn5_van_kiem'}; h=sys.argv[1]
V=Image.new('RGB',(24*96-12*96,10*112),(64,78,60)); d=ImageDraw.Draw(V)
for n in BO:
    fs=sorted(glob.glob(f'{D}{BO[n]}/sach/{h}/*.png')); b=Image.open(fs[0]).convert('RGBA').getbbox(); print(n,len(fs),Image.open(fs[0]).size,b)
    for i,f in enumerate(fs[:24]):
        a=Image.open(f).convert('RGBA'); cx=(b[0]+b[2])//2; a=a.crop((cx-48,b[3]-96,cx+48,b[3]+16)); x,y=i%12*96,((n-1)*2+i//12)*112; V.paste(a,(x,y),a); d.text((x+2,y+1),f'{n}/{i}',fill='yellow')
V=V.resize((V.width*3//2,V.height*3//2),0); V.save(sys.argv[2])
