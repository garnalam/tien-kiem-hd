"""Dua mot bo than co san trong kho (game cu, ve tay) vao game thanh nhan vat choi duoc.
   Chi dung nguyen khung goc, khong ghep, khong ve them.
   python tools/nhan_vat_kho.py bach_y   (o thu muc project)
   -> nhan_vat/<ten>_di_chuyen.png (+_khoi), chien_dau/<ten>_combo.png (+_khoi), chien_dau/<ten>_combo.gd
   Them nhan vat: them 1 muc vao BO ben duoi, roi them 1 dong vao BO_HINH trong nhan_vat/nhan_vat.gd."""
import os,sys,json
import numpy as np
from scipy import ndimage as nd
from PIL import Image
GOC=os.getcwd()

# Moi khung la (hang, khung) trong anh kho. Don danh: (cac khung, gio tung khung, khung trung dich).
# Nhan vat chi_ngang: don danh chi co goc nghieng ngang, khi danh luon quay ngang ve phia dich.
BO={
 'bach_y':dict(
    kho='tkvt_00_003', chi_ngang=True,
    # hang kho cua dung / di / chay, moi loai: len, xuong, trai
    di=[[0,1,2],[4,5,6],[8,9,10]],
    j1=([(16,1),(13,0),(22,0),(22,1),(22,2),(22,3)],[.07,.05,.06,.06,.06,.08],2),          # dam thang, vet sang
    j2=([(22,4),(22,5),(22,6),(22,7),(22,8),(22,9)],[.05,.05,.05,.06,.07,.08],2),          # hat kiem len, vong trang khuyet
    j3=([(25,0),(25,1),(25,2),(25,3),(25,4),(25,5),(23,6),(23,7),(23,8)],[.06,.05,.05,.05,.05,.05,.09,.07,.1],6),  # kiem tran no tung
    chieu=([(24,k) for k in range(10)],[.08,.08,.07,.07,.06,.06,.06,.06,.07,.1],3),       # phong kiem, chi tay dieu khien
    hat=([(16,0),(16,0),(13,0),(16,1),(19,0),(12,0)],[.06,.05,.04,.05,.08,.1],2),
    dam=([(14,0),(14,0),(14,0),(22,2)],[.05,.09,.09,.12],2),
    nga=[(18,0),(15,0),(20,0),(21,0)],                                                       # trung don, trung don, quy, nam
    luot=[[(14,0),(14,0),(10,2),(10,4)],[(9,0),(9,2),(9,4),(9,6)],[(8,0),(8,2),(8,4),(8,6)]],  # ngang, xuong, len
 ),
 # Nu ao trang do: di/dung lay hinh goc 024; don danh gen tren PixelLab (nhan vat f1dfb264...), goc cheo truoc-trai.
 # Khung ('ten hoat canh', k) = khung thu k cua hoat canh PixelLab do.
 'nu_024':dict(
    kho='tkvt_00_024', chi_ngang=True,
    lat_ngang=True,   # hinh di ngang goc quay nguoc chieu voi nhan vat khac (nguoi dung bao 'di trai phai bi nguoc')
    # Doan PixelLab ve tu hinh ngang goc (v3) cung quay nguoc -> lat; doan ve theo khung xuong (D, trung don, nga) da dung chieu.
    lat_pl={'A_phat_tay_ao','B_day_chuong','C_ha_phep'},
    pixellab='gen_ai/ket_qua/nu_024/pixellab/Idle', huong_pl='south-west',
    di=[[0,1,2],[4,5,6],[4,5,6]],
    # Bam J lien tuc thi don sau cat don truoc tu khung (so khung - 3): hieu ung phai nam truoc cho do, bo khung dung cho o dau.
    j1=([('A_phat_tay_ao',k) for k in (1,2,3,4,5,6,7,8)],[.05,.05,.05,.06,.06,.06,.06,.08],3),          # phat tay ao, vong trang khuyet do
    j2=([('D_thi_phap_khung_xuong',k) for k in (2,3,4,5,5,6,7)],[.05,.05,.06,.07,.07,.06,.08],2),       # day chuong, cau xanh
    j3=([('B_day_chuong',k) for k in (3,5,6,7,7,8,8,8)],[.05,.05,.05,.07,.07,.08,.08,.1],3),             # buoc len day chuong, no hong tim
    chieu=([('C_ha_phep',k) for k in (1,2,3,4,5,6,7,8)],[.07,.07,.07,.09,.06,.07,.08,.14],5),           # tu cau do roi dap xuong, phap tran
    hat=([('A_phat_tay_ao',k) for k in (1,3,4,5,6,8)],[.05,.05,.06,.06,.07,.1],2),
    dam=([('B_day_chuong',k) for k in (6,7,8,8)],[.05,.09,.09,.12],2),
    nga='nga_pl',
    luot=[[(6,0),(6,2),(6,4),(6,6)],[(5,0),(5,2),(5,4),(5,6)],[(4,0),(4,2),(4,4),(4,6)]],
 ),
}
O=72; OX,OY=36,68          # o di/dung/chay, cho dat chan
CW=150; CX,CY=75,112       # o danh (cung cho chan voi nhan vat goc)

def imp(p,normal=False):
    if not os.path.exists(p+'.import'): open(p+'.import','w',newline='\n').write('[remap]\n\nimporter="texture"\ntype="CompressedTexture2D"\n\n[params]\n\ncompress/mode=0\nmipmaps/generate=false\nprocess/fix_alpha_border=true\ncompress/normal_map=%d\ndetect_3d/compress_to=0\n'%(1 if normal else 2))
def luu(im,p): im.save(p); imp(p)
def khoi(im,p):      # normal map, cung cach voi tools/hinh_danh.py
    a=np.array(im); m=a[...,3]>127
    h=nd.gaussian_filter(np.sqrt(np.clip(nd.distance_transform_edt(m),0,7)/7)*7,.9)+nd.gaussian_filter(np.where(m,a[...,:3]/255.@np.array([.3,.59,.11]),0),.7)*2
    gy,gx=np.gradient(h); n=np.dstack([-gx*.8,gy*.8,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    Image.fromarray(((n*.5+.5)*255).astype(np.uint8)).save(p); imp(p,True)

def lam(ten):
    B=BO[ten]; M={m['ten']:m for m in json.load(open('kho/hinh.json',encoding='utf8'))}[B['kho']]
    im=Image.open('kho/'+M['anh']).convert('RGBA'); w,h=M['o']; gx,gy=M['goc']
    PL=B.get('pixellab'); NEO={}
    def neo_pl(ten):    # cho dat chan trong khung PixelLab: khop khung dau voi hinh xoay (o 72, chan o (36,69))
        if ten not in NEO:
            mau=np.array(Image.open(f"{PL}/rotations/{B['huong_pl']}.png").convert('RGBA'))[...,3]>127
            f0=np.array(Image.open(f"{PL}/animations/{ten}/{B['huong_pl']}/frame_000.png").convert('RGBA'))[...,3]>127
            tot=None
            for oy in range(0,f0.shape[0]-71):
                for ox in range(0,f0.shape[1]-71):
                    d=(f0[oy:oy+72,ox:ox+72]!=mau).sum()
                    if tot is None or d<tot[0]: tot=(d,ox,oy)
            NEO[ten]=(36+tot[1],69+tot[2])
            if tot[0]>200: NEO[ten]=((f0.shape[1]-72)//2+36,(f0.shape[0]-72)//2+69)   # khung dau khac dang dung: lay giua o
            print('  neo',ten,NEO[ten],'lech',tot[0])
        return NEO[ten]
    def cel(r,k):       # -> (anh, cho dat chan)
        if isinstance(r,str):
            c=Image.open(f"{PL}/animations/{r}/{B['huong_pl']}/frame_{k:03d}.png").convert('RGBA'),neo_pl(r)
            return lat(c) if r in B.get('lat_pl',()) else c
        return im.crop((k*w,r*h,(k+1)*w,(r+1)*h)),(gx,gy)
    def lat(c):          # lat ngang quanh cho dat chan
        c,(ax,ay)=c; return c.transpose(Image.FLIP_LEFT_RIGHT),(c.width-1-ax,ay)
    def dat(dst,c,x,y,cx,cy):      # dat khung vao o, cat phan tran ra ngoai o
        c,(ax,ay)=c; o=O if cx==OX else CW; t=Image.new('RGBA',(o,o)); t.paste(c,(cx-ax,cy-ay)); dst.alpha_composite(t,(x,y))
    # --- di / dung / chay: 9 hang x 8 khung
    D=Image.new('RGBA',(O*8,O*9))
    for k in range(3):
        for hh in range(3):
            r=B['di'][k][hh]; n=M['anim'][r]['khung']
            for i in range(8):
                c=cel(r,i%n); dat(D,lat(c) if hh==2 and B.get('lat_ngang') else c,i*O,(k*3+hh)*O,OX,OY)
    luu(D,f'{GOC}/nhan_vat/{ten}_di_chuyen.png'); khoi(D,f'{GOC}/nhan_vat/{ten}_di_chuyen_khoi.png')
    # --- don danh: cung thu tu hang voi chien_dau/combo.gd. Chi co goc ngang thi 3 huong dung chung.
    HANG=[B['j1'],B['j2'],B['j3']]*3+[B['chieu']]*3+[B['hat']]*3+[B['dam']]*3
    COT=max(max(len(f) for f,_,_ in HANG),12)
    C=Image.new('RGBA',(COT*CW,(len(HANG)+2)*CW))
    for j,(f,_,_) in enumerate(HANG):
        for i,(r,k) in enumerate(f): dat(C,cel(r,k),i*CW,j*CW,CX,CY)
    if B['nga']=='nga_pl':     # trung don 2 khung + nga 2 khung, lay tu PixelLab
        tr=sorted(os.listdir(f"{PL}/animations/trung_don/{B['huong_pl']}")); ng=sorted(os.listdir(f"{PL}/animations/nga/{B['huong_pl']}"))
        B['nga']=[('trung_don',len(tr)//3),('trung_don',len(tr)*2//3),('nga',len(ng)//2),('nga',len(ng)-1)]
    for i,(r,k) in enumerate(B['nga']): dat(C,cel(r,k),i*CW,len(HANG)*CW,CX,CY)
    for hh,L in enumerate(B['luot']):
        for i,(r,k) in enumerate(L):
            c=cel(r,k); dat(C,lat(c) if hh==0 and B.get('lat_ngang') and not isinstance(r,str) else c,(hh*4+i)*CW,(len(HANG)+1)*CW,CX,CY)
    luu(C,f'{GOC}/chien_dau/{ten}_combo.png'); khoi(C,f'{GOC}/chien_dau/{ten}_combo_khoi.png')
    NL='\n'; TB='\t'
    g=['extends RefCounted',f'## Do tools/nhan_vat_kho.py tu tao cho "{ten}" (khung goc {B["kho"]}). Cung thu tu hang voi combo.gd.','',
       f'const COT := {COT}',f'const HANG := {len(HANG)+2}',f'const HANG_VET := {len(HANG)}',f'const HANG_NGA := {len(HANG)}',f'const HANG_LUOT := {len(HANG)+1}',
       f'const CHI_NGANG := {str(B["chi_ngang"]).lower()}','','const DON := [']
    for f,gio,tr in HANG:
        assert len(f)==len(gio) and tr<len(f)
        g.append(TB+'{gio = %s, vet = %s, truoc = true, trung = %d, gong = [0, 1], vao_gong = %d, vao_phan = 0},'%(gio,str([False]*len(f)).lower(),tr,min(1,tr-1)))
    open(f'{GOC}/chien_dau/{ten}_combo.gd','w',newline=NL).write(NL.join(g+[']','']))
    print(ten,'di',D.size,'combo',C.size,'COT',COT)

if __name__=='__main__':
    for t in sys.argv[1:] or BO: lam(t)
