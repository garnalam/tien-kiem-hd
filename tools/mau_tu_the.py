"""Bang tu the mau cho AI: hinh nhan xam (khong trang phuc) theo dung chuyen dong, so khung, luoi o, dong dat.
AI ve nhan vat moi vao dung tung o -> moi dong tac cung co, cung ti le; chuyen doi lai bang dung luoi nay.
Nguon tu the: nhan vat goc (nhan_vat/di_chuyen.png). Dong tac moi (chieu tung phai) se dung khung xuong rieng sau.
Chay: python tools/mau_tu_the.py -> gen_ai/tu_the/<ten>.png + luoi.json"""
import json, numpy as np
from PIL import Image
from scipy import ndimage as nd
O=72; Z=4; COT=4; HANG=2; LE=24
ANH=Image.open('nhan_vat/di_chuyen.png').convert('RGBA')
BO={'dung_len':(0,0),'dung_xuong':(1,0),'dung_ngang':(2,1),'di_len':(3,0),'di_xuong':(4,0),'di_ngang':(5,1),
    'chay_len':(6,0),'chay_xuong':(7,0),'chay_ngang':(8,1)}
MAU=np.array([[40,42,52],[128,132,146],[200,204,214]],np.uint8)   # 3 tong: net toi / phia xa / phia gan

def hinh_nhan(f):
    """hinh nhan gon: chi giu net toi + 2 mang (xa sam, gan sang), loc mode 3x3 bo hoa van -> AI de doc tay chan"""
    a=np.array(f); m=a[...,3]>0; l=a[...,:3].astype(float)@[.3,.55,.15]
    t=np.where(l<60,0,np.where(l<120,1,2)); t[~m]=-1; p=np.pad(t,1,constant_values=-1); o=t.copy()
    for y,x in zip(*np.nonzero(t>=1)):
        w=p[y:y+3,x:x+3].ravel(); w=w[w>=1]; o[y,x]=np.bincount(w).argmax()
    out=np.zeros_like(a); out[m,:3]=MAU[o[m]]; out[m,3]=255
    out[m&~nd.binary_erosion(m),:3]=(30,30,40)
    return out

def anh_mau():
    """Anh 1 cho AI: sprite kim1_nam da got (dau da khoa) - sau / truoc / ngang - phong dung co o bang tu the"""
    n=Image.open('gen_ai/ket_qua/kim1_nam/di_chuyen.png').convert('RGBA'); Z2=Z+2
    chon=[(0,0,False),(1,0,False),(5,1,True)]        # dung_len, dung_xuong, di_ngang khung 2 (gan dung), quay phai
    out=Image.new('RGB',(3*O*Z2+4*LE,O*Z2+2*LE),(255,255,255))
    for i,(r,k,lat) in enumerate(chon):
        f=n.crop((k*O,r*O,(k+1)*O,(r+1)*O)); f=f.transpose(Image.FLIP_LEFT_RIGHT) if lat else f
        g=f.resize((O*Z2,O*Z2),Image.NEAREST); out.paste(g,(LE+i*(O*Z2+LE),LE),g)
    out.save('gen_ai/tu_the/kim1_nam_mau.png')

def main():
    W=COT*O*Z+(COT+1)*LE; H=HANG*O*Z+(HANG+1)*LE; info=dict(o=O*Z,le=LE,cot=COT,hang=HANG,ti_le_goc=Z,cao_nguoi_goc=58)
    for ten,(r,lat) in BO.items():
        out=Image.new('RGB',(W,H),(255,255,255))
        for i in range(8):
            f=ANH.crop((i*O,r*O,(i+1)*O,(r+1)*O))
            if lat: f=f.transpose(Image.FLIP_LEFT_RIGHT)
            g=Image.fromarray(hinh_nhan(f)).resize((O*Z,O*Z),Image.NEAREST)
            x=LE+(i%COT)*(O*Z+LE); y=LE+(i//COT)*(O*Z+LE); out.paste(g,(x,y),g)
        out.save(f'gen_ai/tu_the/{ten}.png')
    anh_mau()
    json.dump(info,open('gen_ai/tu_the/luoi.json','w'),indent=1); print('xong',W,H)
main()
