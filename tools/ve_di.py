"""Di / chay 8 khung mot vong: 4 dang goc giu nguyen + 4 dang chuyen tiep ghep tu manh hinh goc (khong ve pixel moi).
   python tools/ve_di.py  (o thu muc project) -> nhan_vat/di_chuyen.png, di_chuyen_khoi.png"""
exec(open('tools/ve_combo.py',encoding='utf8').read().split('# ---------- vet chem')[0])
N=8
def lop(*L):
    """chong cac lop: danh sach manh goc, hoac anh da cat"""
    c=Image.new('RGBA',(CW,CW))
    for x in L: c.alpha_composite(x if isinstance(x,Image.Image) else ve([list(p) for p in x]))
    return c
def di_(L,x=0,y=0): return [[p[0],p[1]+x,p[2]+y]+list(p[3:]) for p in L]
def cat(L,x0,x1,dx=0,dy=0,keo=0):
    """cat doc chan goc tu cot x0 den x1 (toa do nhan vat), dich di; keo = keo dai mep tren len cho khoi ho hong"""
    a=ve(L); c=Image.new('RGBA',(CW,CW)); m=a.crop((OX+x0,0,OX+x1,CW)); b=m.getbbox()
    if not b: return c
    dong=m.crop((0,b[1]+1,m.width,b[1]+2))
    for k in range(1,keo+1): c.alpha_composite(dong,(OX+x0+dx,b[1]+dy-k+1))
    z=Image.new('RGBA',(CW,CW)); z.paste(m,(OX+x0,0)); c.alpha_composite(z.transform(z.size,Image.AFFINE,(1,0,-dx,0,1,-dy),0)); return c
g=lambda f:[list(p) for p in fr[f]]
def tren(f,*bo_):     # phan nguoi (khong chan)
    return [p for p in g(f) if p[0] not in CHAN_2 and p[0] not in bo_]
CHAN_2={50,55,68,74,12,11,15,16,17,21,72,102,103,104,111,112,18,13,54,53,51,57,69,70,67,20,23,24,19}
def chan(f): return [p for p in g(f) if p[0] in CHAN_2]
# ---------- chay ngang: 21 cham dat -> 18 day -> 19 bay -> 20 thu chan
def nguoi(d,x,y): return [[31,-11+x,-34+y],[29,-15+x,-33+y],[28,-21+x,-50+y],[35,-9+x,-21+y]]
F13,F53=[[13,-18,-13]],[[53,-13,-14]]
def chay_ngang():
    tay18=lambda x,y,fx,fy:[[44,-2+x,-27+y],[92,-4+x,-29+y],[64,-5+x+fx,-20+y+fy]]
    A=lop([[41,-14,-25,1]],[[57,-2,-14]],di_([[69,-6,-14,2],[70,-7,-15],[67,-5,-16],[19,-6,-3]],0,0),nguoi(0,0,1),tay18(1,1,4,0))
    B=lop([[41,-14,-25,1]],cat(F13,-20,1,5,-1),cat(F13,1,22,-5,-1),nguoi(0,0,1),tay18(0,1,-5,-1))
    C=lop([[69,-6,-14,2],[19,-7,-3]],[[54,-5,-13]],nguoi(0,1,1),[[44,-4,-24],[92,-4,-28],[64,-13,-22]])
    D=lop([[51,1,-13]],cat(F53,-14,3,-1,-3,2),[[91,-14,-22,5]],nguoi(0,1,1),[[44,-1,-26],[92,-3,-28],[64,-4,-20]])
    return [ve(g(21)),A,ve(g(18)),B,ve(g(19)),C,ve(g(20)),D]
# ---------- di ngang: 14 -> 15 -> 16 -> 17
def di_ngang():
    ng=lambda y:[[9,-9,-30+y],[3,-8,-34+y],[29,-8,-34+y],[84,-4,-32+y],[5,-9,-22+y],[28,-13,-52+y]]
    tay_=lambda x,y:[[92,-1,-29+y],[60,1+x,-25+y],[82,-1+2*x,-20+y,2]]
    A=lop([[69,-8,-15],[11,-3,-15],[20,0,-9],[23,-10,-5]],ng(1),tay_(-1,0))
    B=lop([[51,-6,-14],[11,-8,-15,2],[24,-12,-5]],ng(1),tay_(1,0))
    C=lop([[51,-5,-14],[11,-7,-15,2],[24,-11,-4]],ng(1),tay_(1,1))
    D=lop([[69,-7,-15],[11,-4,-15],[20,-1,-8],[23,-11,-6]],ng(1),tay_(-1,1))
    return [ve(g(14)),A,ve(g(15)),B,ve(g(16)),C,ve(g(17)),D]
# ---------- nhin truoc
def chay_xuong():
    A=lop(di_([[21,2,-14,2],[55,0,-18,2],[55,-8,-16]],0,0),di_(tren(9),0,1),[[16,-8,-7]])
    B=lop([[21,-10,-13,2],[68,-8,-19,2],[55,0,-17,2]],di_(tren(10),0,-1),[[16,0,-8]])
    C=lop([[21,-9,-14],[55,-8,-18],[55,0,-16,2]],di_(tren(7),0,1),[[16,0,-7]])
    D=lop([[21,3,-13],[68,0,-19],[55,-8,-17]],di_(tren(8),0,-1),[[16,-8,-8]])
    return [ve(g(8)),A,ve(g(9)),B,ve(g(10)),C,ve(g(7)),D]
def di_xuong():
    A=lop([[74,0,-17],[12,-8,-20]],tren(4),[[16,-7,-8]])
    B=lop([[68,-8,-18,2],[74,-1,-17]],tren(5),[[16,-8,-8]])
    C=lop([[74,-7,-17,2],[12,-1,-20,2]],tren(6),[[16,-1,-8,2]])
    D=lop([[68,0,-18],[74,-7,-17,2]],tren(3),[[16,0,-8]])
    return [ve(g(3)),A,ve(g(4)),B,ve(g(5)),C,ve(g(6)),D]
# ---------- nhin sau
def chay_len():
    def giua_(a,b,t,d1,d2,y): return lop(cat(chan(a),-12,-1 if t else 0,0,d1,6),cat(chan(a),-1 if t else 0,12,0,d2,6),di_(tren(b),0,y))
    A=giua_(29,29,0,-3,2,1); B=giua_(30,31,0,2,-3,1); C=giua_(31,31,0,2,-3,1); D=giua_(32,29,0,-3,2,1)
    return [ve(g(29)),A,ve(g(30)),B,ve(g(31)),C,ve(g(32)),D]
def di_len():
    A=lop([[103,0,-16],[102,-8,-18]],di_(tren(26),0,-1)); B=lop([[104,-9,-16,2],[72,0,-18,2]],di_(tren(27),0,1))
    C=lop([[103,-8,-16,2],[102,0,-18,2]],di_(tren(28),0,-1)); D=lop([[104,-1,-16],[72,-8,-18]],di_(tren(25),0,1))
    return [ve(g(25)),A,ve(g(26)),B,ve(g(27)),C,ve(g(28)),D]
HANG=[di_len,di_xuong,di_ngang,chay_len,chay_xuong,chay_ngang]
def xuat_di():
    cu=Image.open(GOC+'/nhan_vat/nhan_vat_chinh.png').convert('RGBA'); W=Image.new('RGBA',(72*N,72*9)); W.paste(cu.crop((0,0,576,216)),(0,0))
    for j,h in enumerate(HANG):
        for k,c in enumerate(h()): W.paste(c.crop((39,46,111,118)),(k*72,(3+j)*72))
    W.save(GOC+'/nhan_vat/di_chuyen.png'); imp(GOC+'/nhan_vat/di_chuyen.png'); khoi(W,'../nhan_vat/di_chuyen_khoi')
if __name__=='__main__': xuat_di()
