import sys; sys.path.insert(0,'tools')
from don_kiem_nu_huong import *
L=[('south','k1',k) for k in (3,6,7,10,11,13,15,16,17)]+[('north','k1',k) for k in (10,11,12,13,14,15)]+list(TIMD)+list(VAD)
V=Image.new('RGB',(10*180,-(-len(L)//10)*190),(64,78,60))
for i,(h,c,k) in enumerate(L):
    y0=60 if h=='south' else 84; a=Image.open(f'{G}{c}/sach_{h}/{k:02d}.png').crop((63,y0,193,y0+140)).resize((176,190),0); V.paste(a,(i%10*180,i//10*190),a); ImageDraw.Draw(V).text((i%10*180+4,i//10*190+4),f'{h[0]} {c}/{k}',fill='yellow')
V.save('gen_ai/ket_qua/kim/lam_lai/kiem_nu/b1.png')
