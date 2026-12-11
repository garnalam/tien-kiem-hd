import sys,os
"""Ghep khung chem len / chem xuong tu manh pixel goc -> games-project/hinh/8-*
   python tools/ve_don.py   (chay o thu muc project)"""
sys.argv=['x','.']; os.chdir('games-project')
exec(open('tools/xem_hinh.py',encoding='utf8').read().split("if __name__")[0])
from PIL import ImageDraw
t=TK();o=t.load('%x'%t.cell(0,1),'%x'%t.cell(0,0))
if os.path.exists('../nhan_vat/tao_hinh_atlas.png') and not os.environ.get('TAO_HINH_GOC'):   # tao hinh moi (tools/tao_hinh.py)
    o['im']=Image.open('../nhan_vat/tao_hinh_atlas.png').convert('RGBA')
def ve(parts,W=150,H=150,ox=75,oy=112):
    c=Image.new('RGBA',(W,H))
    for p in parts:
        m,x,y=p[:3]; tr=p[3] if len(p)>3 else 0; g=reg(o['im'],*o['reg'][m],tr); X,Y=ox+x,oy+y
        b=g.crop((max(0,-X),max(0,-Y),g.width,g.height)); c.alpha_composite(b,(max(0,X),max(0,Y)))
    return c
sh=lambda L,dx,dy:[[p[0],p[1]+dx,p[2]+dy]+list(p[3:]) for p in L]
# Nhan vat cam dao TAY PHAI (tay ao xanh): nhin truoc o ben trai hinh, nhin sau o ben phai hinh.
# Canh co mau nhon cua dao luon di truoc theo chieu chem, nhu khung goc 40-43.
# ---- nhin truoc (chem xuong): tu tren-trai vong qua phai xuong duoi
CT=[[55,-10,-17],[71,2,-17],[14,-12,-8],[22,3,-9]]
TT=[[1,-7,-33],[4,-8,-23]]; KH=[[0,-9,-33,2],[84,-3,-33]]; D=[[88,-12,-54]]
TRAI=[[86,4,-29],[9,4,-32,2],[85,5,-23]]                 # tay trai buong
D1=[[79,-30,-70,0],[83,-12,-37,1],[120,-16,-41,7]]+sh(TRAI,0,1)+CT+sh(TT,0,1)+[[33,-11,-32]]+sh(KH,0,1)+sh(D,0,1)
D2=sh(TRAI,1,3)+CT+sh(TT,1,3)+sh(KH,1,3)+sh(D,2,5)+[[66,-9,-28],[33,-11,-29],[78,6,-18,3],[120,-1,-20]]
D3=sh(TRAI,1,3)+CT+sh(TT,0,4)+sh(KH,0,4)+sh(D,1,6)+[[66,-11,-27],[33,-11,-28],[79,-2,-14,3],[120,-4,-20,5]]
# ---- nhin sau (chem len): tu duoi-phai vong len tren-trai
CS=[[101,-10,-16],[73,2,-15]]; CS2=[[103,1,-16],[72,-9,-17]]
TS=[[98,-8,-33],[2,-9,-35],[32,-8,-22],[94,-3,-32],[94,-3,-32,2]]; DS=[[97,-12,-54]]
TRS=[[99,-11,-28],[10,-12,-32,2],[100,-13,-22]]            # tay trai buong
U1=[[78,17,-17,7]]+CS+[[66,4,-30],[120,12,-21]]+sh(TS,0,1)+[[9,4,-32,2]]+sh(TRS,0,1)+sh(DS,0,2)
U2=[[79,9,-70,2],[83,6,-37,3],[120,7,-41,6]]+CS2+sh(TS,0,-1)+[[9,4,-34,2]]+sh(TRS,0,-1)+sh(DS,0,-2)
U3=[[78,-16,-65,4],[83,5,-37,3],[120,5,-43,6]]+CS2+sh(TS,-1,0)+[[9,3,-33,2]]+sh(TRS,-1,0)+sh(DS,-2,-1)
def slash(c,m,x,y,tr,sau): 
    s=ve([[m,x,y,tr]]); 
    if sau: s.alpha_composite(c); return s
    c=c.copy(); c.alpha_composite(s); return c
F=lambda n:ve(o['fr'][n])
NGANG=[F(40),F(41),F(42),F(43)]; XUONG=[ve(D1),slash(ve(D2),80,-46,-66,2,False),ve(D2),ve(D3)]; LEN=[ve(U1),slash(ve(U2),80,-40,-104,3,True),ve(U2),ve(U3)]
from PIL import ImageFont
try: ft=ImageFont.truetype('arial.ttf',22)
except OSError: ft=None
BO=[('Gốc: chém ngang',NGANG),('Mới: chém xuống',XUONG),('Mới: chém lên',LEN)]
S=3;A=150*S;W=Image.new('RGB',(A*4,A*3),(150,150,140));Dr=ImageDraw.Draw(W)
for j,(n,r) in enumerate(BO):
    for i,c in enumerate(r): b=c.resize((A,A),0);W.paste(b,(i*A,j*A),b)
    Dr.text((10,j*A+8),n,fill='black',font=ft)
W.save('hinh/8-don-danh-khung.png')
DUNG=[F(33),ve(o['fr'][0]),ve(o['fr'][22])]; fs=[];tg=[]
for k,ms in ((-1,450),(0,150),(1,90),(2,90),(3,200),(-1,350)):
    f=Image.new('RGB',(A*3,A),(150,150,140)); d=ImageDraw.Draw(f)
    for j,(n,r) in enumerate(BO):
        q=r[k] if k>=0 else DUNG[j]
        if j==0 and k>=0: q=r[k]
        b=q.resize((A,A),0); f.paste(b,(j*A,0),b); d.text((j*A+10,8),n,fill='black',font=ft)
    fs.append(f); tg.append(ms)
fs[0].save('hinh/8-don-danh.gif',save_all=True,append_images=fs[1:],duration=tg,loop=0)
