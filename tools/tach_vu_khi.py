"""Tach vu khi khoi khung dong tac do AI gen (nhan vat cam kiem) -> khung tay khong + diem cam/goc.
Moi khung danh dau tay: diem nam tay, mui kiem, ban kinh vung chuoi (canh chan), vong2 (False khi luoi de len toc).
Quy tac: trong vung kiem (tu nam tay ve phia mui) xoa het, TRU mau da (giu nguyen nam tay); roi ve lai vien quanh nam tay.
Chay: python tools/tach_vu_khi.py   -> gen_ai/ket_qua/kim1_nam/*.png + diem_cam.json, gen_ai/ket_qua/vu_khi/kiem_mau.png"""
import json, os, numpy as np
from PIL import Image
from scipy import ndimage as nd
NGUON='gen_ai/ket_qua/sach/'; DICH='gen_ai/ket_qua/kim1_nam/'
# (tam nam tay = diem cam, mui kiem, ban kinh canh chan, nam tay dai bao nhieu px ve phia mui, vong2)
DANH_DAU={'chem1_ngang':[((18,33),(1,13),5,3.5,False),((45,49),(77,64),7,3,True),((57,51),(95,51),8,3.5,True),((26,59),(0,76),7,3.5,True)]}
# sua tay tung pixel sau khi tach: (dong tac, khung) -> {y: (x bat dau, chuoi)}; # vien, s da sang, d da toi, . trong
SUA_TAY={('chem1_ngang',3):{58:(20,'..#ssssssssd'),59:(20,'..#dssssssdd'),60:(20,'...#dddddd##'),61:(20,'....#######.'),62:(20,'............'),63:(27,'..'),64:(27,'..')}}
KY={'#':(0x15,0x14,0x26,255),'s':(0xfc,0xda,0xba,255),'d':(0xe2,0x9d,0x75,255),'.':(0,0,0,0)}
R=4.8; DAI_CHUOI=9            # luoi: ban kinh R; doan DAI_CHUOI px dau tien (canh chan) dung ban kinh rieng
DA={(0xfc,0xda,0xba),(0xe2,0x9d,0x75),(0xf6,0xc8,0x95)}      # mau da trong bang mau chung
VIEN=(0x15,0x14,0x26)
VANG={(0xf3,0xbb,0x69),(0xc7,0x80,0x4f),(0x9a,0x60,0x37),(0x76,0x43,0x30)}   # mau canh chan / chuoi

def dai(sh,a,b,r,t0=0.,t1=None):
    """vung cach doan a->b <= r, chi lay phan chieu t trong [t0,t1] (px tinh tu a) -> dau phang o phia a"""
    yy,xx=np.mgrid[:sh[0],:sh[1]]; p=np.stack([xx,yy],-1).astype(float); a=np.array(a,float); d=np.array(b,float)-a
    L=np.linalg.norm(d); u=d/L; t=(p-a)@u; t1=L if t1 is None else t1
    q=a+np.clip(t,0,L)[...,None]*u
    return (np.linalg.norm(p-q,axis=-1)<=r)&(t>=t0)&(t<=t1+r)

def xoa_kiem(a,dd):
    tay,mui,rc,f,vong2=dd; m=a[...,3]>0; rgb=a[...,:3]
    da=np.zeros(m.shape,bool)
    for c in DA: da|=(rgb==c).all(-1)
    da&=m; da&=dai(m.shape,tay,mui,9,-8,f)&~dai(m.shape,tay,mui,9,f+.01,99)   # chi giu da cua nam tay
    b=(dai(m.shape,tay,mui,R,f)|dai(m.shape,tay,mui,rc,f,f+DAI_CHUOI))&m
    if vong2:                                          # mep luoi rong: chi xoa mau xam/trang/toi
        sat=rgb.astype(int).max(-1)-rgb.astype(int).min(-1)
        b|=dai(m.shape,tay,mui,R+3,f+DAI_CHUOI)&m&(sat<45)
    # canh chan vang: lan theo mau vang noi lien voi luoi (trong vung truoc nam tay)
    vang=np.zeros(m.shape,bool)
    for c in VANG: vang|=(rgb==c).all(-1)
    vung=dai(m.shape,tay,mui,rc+4,-1.5,f+DAI_CHUOI+2)&m
    for _ in range(6): b|=nd.binary_dilation(b,structure=np.ones((3,3)))&vang&vung
    b&=~da
    # vien toi con sot lai trong vung (khong con dinh vao gi ngoai vien) -> xoa
    vi=(rgb==VIEN).all(-1)&m&~b&vung
    for _ in range(3):
        con_=m&~b&~vi; ke=nd.binary_dilation(con_,structure=np.ones((3,3)))
        b|=vi&~ke; vi&=ke
    con=m&~b
    # cho luoi de len nguoi (bi than bao quanh) -> to bang mau gan nhat; ngoai nguoi -> trong suot
    trong=nd.binary_closing(con,structure=np.ones((3,3)),iterations=2)&b&~dai(m.shape,tay,mui,rc+1,-1.5,f+DAI_CHUOI)
    out=a.copy(); out[b]=0
    if trong.any():
        _,(iy,ix)=nd.distance_transform_edt(~con,return_indices=True); out[trong]=a[iy[trong],ix[trong]]
    # got gai le quanh cho kiem cu (pixel chi dinh 1-2 hang xom), roi vien lai quanh nam tay
    sua=nd.binary_dilation(b,iterations=2)
    for _ in range(3):
        mo=out[...,3]>0; nb=nd.convolve(mo.astype(int),np.ones((3,3),int),mode='constant')-mo
        gai=mo&sua&(nb<=2); out[gai]=0
    for _ in range(2):
        mo=out[...,3]>0; ke=nd.binary_dilation(da&mo,structure=[[0,1,0],[1,1,1],[0,1,0]])&~mo
        out[ke,:3]=VIEN; out[ke,3]=255
        # vien thua: vien trong vung sua khong ke da/than nao ngoai vien
        mo=out[...,3]>0; vi=(out[...,:3]==VIEN).all(-1)&mo&sua
        khac=nd.binary_dilation(mo&~vi,structure=[[0,1,0],[1,1,1],[0,1,0]])
        out[vi&~khac]=0
    lab,n=nd.label(out[...,3]>0,structure=np.ones((3,3))); sz=nd.sum(np.ones(lab.shape),lab,range(1,n+1))
    for i,z in enumerate(sz,1):
        if z<12: out[lab==i]=0
    return out,b

def main():
    os.makedirs(DICH,exist_ok=True); os.makedirs('gen_ai/ket_qua/vu_khi',exist_ok=True); info={}
    for ten,ds in DANH_DAU.items():
        info[ten]=[]
        for k,dd in enumerate(ds):
            a=np.array(Image.open(f'{NGUON}kim1_nam_{ten}_{k}.png').convert('RGBA'))
            out,b=xoa_kiem(a,dd)
            for y,(x0,hang) in SUA_TAY.get((ten,k),{}).items():
                for i,ch in enumerate(hang): out[y,x0+i]=KY[ch]
            Image.fromarray(out).save(f'{DICH}{ten}_{k}.png')
            tay,mui=dd[0],dd[1]
            info[ten].append(dict(tay=tay,goc=round(float(np.degrees(np.arctan2(mui[1]-tay[1],mui[0]-tay[0]))),1),truoc=True))
            if ten=='chem1_ngang' and k==2:              # khung kiem nam ngang -> mau vu khi
                y0=tay[1]-8; src=a[y0:y0+16,tay[0]:mui[0]+2]; bb=b[y0:y0+16,tay[0]:mui[0]+2]
                vk=np.zeros((16,src.shape[1]+6,4),np.uint8); vk[:,6:][bb]=src[bb]
                for x in range(1,9):                   # chuoi kiem (bi nam tay che): ve tay
                    if not vk[8,x,3]: vk[7:9,x]=(52,40,46,255); vk[6,x]=vk[9,x]=VIEN+(255,)
                vk[6:10,1:3]=(243,187,105,255); vk[7:9,1]=(252,218,186,255)
                ys,xs=np.nonzero(vk[...,3]); vk=vk[ys.min():ys.max()+1]
                Image.fromarray(vk).save('gen_ai/ket_qua/vu_khi/kiem_mau.png')
                info['_vu_khi']=dict(file='kiem_mau.png',cam=(6,int(8-ys.min())))
    json.dump(info,open(DICH+'diem_cam.json','w'),indent=1); print(json.dumps(info))
main()
