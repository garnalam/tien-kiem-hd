"""Xuat bo dong tac thanh file .ase (mo bang LibreSprite / Aseprite): 1 lop, moi dong tac 1 the (tag), dung gio tung khung.
Moi khung dat chung 1 khung anh: chan cham day, dau o giua -> xem chay thu khong bi nhay.
Chay: python tools/xuat_ase.py  -> xem_dong_tac/nhan_vat_goc.ase, xem_dong_tac/kim1_nam.ase"""
import struct, zlib, numpy as np
from PIL import Image

def chuoi(s): b=s.encode('utf8'); return struct.pack('<H',len(b))+b
def khoi(loai,data): return struct.pack('<IH',6+len(data),loai)+data

def ghi_ase(duong,W,H,khung,the):
    """khung: [(anh RGBA WxH, ms)]; the: [(ten, tu, den)]"""
    fr=[]
    for i,(im,ms) in enumerate(khung):
        ck=[]
        if i==0:
            ck.append(khoi(0x2019,struct.pack('<III',2,0,1)+b'\0'*8+struct.pack('<H4B',0,0,0,0,0)+struct.pack('<H4B',0,255,255,255,255)))
            ck.append(khoi(0x2004,struct.pack('<HHHHHHB3s',3,0,0,0,0,0,255,b'\0'*3)+chuoi('nhan vat')))
            t=struct.pack('<H8s',len(the),b'\0'*8)
            for ten,a,b in the: t+=struct.pack('<HHBH6s3sB',a,b,0,0,b'\0'*6,b'\0\0\0',0)+chuoi(ten)
            ck.append(khoi(0x2018,t))
        a=np.ascontiguousarray(np.array(im.convert('RGBA'),np.uint8))
        ck.append(khoi(0x2005,struct.pack('<HhhBHh5s',0,0,0,255,2,0,b'\0'*5)+struct.pack('<HH',W,H)+zlib.compress(a.tobytes())))
        body=b''.join(ck)
        fr.append(struct.pack('<IHHHH',16+len(body),0xF1FA,len(ck),ms,0)+struct.pack('<I',len(ck))+body)
    data=b''.join(fr)
    hd=struct.pack('<IHHHHHIHIIB3sHBBhhHH84s',128+len(data),0xA5E0,len(khung),W,H,32,1,100,0,0,0,b'\0'*3,0,1,1,0,0,16,16,b'\0'*84)
    open(duong,'wb').write(hd+data)

def dau_x(im):
    a=np.array(im)[...,3]>0; ys=np.nonzero(a.any(1))[0]; top=a[ys[0]:ys[0]+max(1,(ys[-1]-ys[0])//3)]
    return np.nonzero(top)[1].mean()

def gom(bo,W,H,can=True):
    """bo: [(ten, [anh], ms)] -> khung, the; can=True: dat chan cham day, dau giua"""
    khung=[]; the=[]
    for ten,ds,ms in bo:
        a=len(khung)
        for im in ds:
            if can:
                c=Image.new('RGBA',(W,H),(0,0,0,0)); bb=im.getbbox(); im=im.crop(bb)
                c.alpha_composite(im,(int(round(W/2-dau_x(im))),H-2-im.height)); im=c
            khung.append((im,ms))
        the.append((ten,a,len(khung)-1))
    return khung,the

def main():
    import os, glob; os.makedirs('xem_dong_tac',exist_ok=True)
    # nhan vat goc: 9 hang x 8 khung cua di_chuyen.png (giu nguyen o 72x72)
    g=Image.open('nhan_vat/di_chuyen.png').convert('RGBA'); O=72
    ten=['dung_len','dung_xuong','dung_ngang','di_len','di_xuong','di_ngang','chay_len','chay_xuong','chay_ngang']
    ms=[140,140,140,110,110,110,80,80,80]
    bo=[(t,[g.crop((i*O,r*O,(i+1)*O,(r+1)*O)) for i in range(8)],ms[r]) for r,t in enumerate(ten)]
    k,t=gom(bo,O,O,can=False); ghi_ase('xem_dong_tac/nhan_vat_goc.ase',O,O,k,t)
    # kim1_nam: bang di chuyen cung bo cuc nhan vat goc (tools/lam_bo_tt.py) + ban so sanh goc | moi
    n=Image.open('gen_ai/ket_qua/kim1_nam/di_chuyen.png').convert('RGBA')
    bo=[(t,[n.crop((i*O,r*O,(i+1)*O,(r+1)*O)) for i in range(8)],ms[r]) for r,t in enumerate(ten)]
    bo=[x for x in bo if x[1][0].getbbox()]
    k,t=gom(bo,O,O,can=False); ghi_ase('xem_dong_tac/kim1_nam.ase',O,O,k,t)
    ss=[]
    for x in bo:
        r=ten.index(x[0]); fs=[]
        for i in range(8):
            c=Image.new('RGBA',(O*2,O)); c.alpha_composite(g.crop((i*O,r*O,(i+1)*O,(r+1)*O)),(0,0)); c.alpha_composite(x[1][i],(O,0)); fs.append(c)
        ss.append((x[0],fs,x[2]))
    k,t=gom(ss,O*2,O,can=False); ghi_ase('xem_dong_tac/so_sanh_goc_kim1_nam.ase',O*2,O,k,t)
    print('xong',[x[0] for x in t])
main()
