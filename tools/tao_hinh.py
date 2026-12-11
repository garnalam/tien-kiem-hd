"""Tao hinh (trang phuc/toc/mau) cho anh hung, giu nguyen dang nguoi va dong tac.
   Sua thang tren atlas manh goc (TK object 0) -> nhan_vat/tao_hinh_atlas.png.
   tools/ve_don.py tu dung atlas nay neu co, nen chay lai ve_combo.py / ve_di.py la moi dong tac doi theo.
   python tools/tao_hinh.py <ten_bo>     (ten_bo trong BO ben duoi; 'goc' = xoa atlas, ve lai nhu cu)"""
import os,sys
import numpy as np
from PIL import Image
H=lambda h:tuple(int(h[i:i+2],16) for i in (0,2,4))
TOC={27,28,87,88,96,97,116,117,126,127,128,134,144,145}
KHAN={0,2,29,30,94,95}
KIEM={76,77,78,79,80,81}
CHAN=set(range(13,27))|set(range(50,58))|set(range(72,76))|set(range(101,105))|{111,112,130,131,132,133,137,138,139,140,148,149,150,151}   # quan + giay
# vai tro mau (bang mau goc 20 sac)
XANH=['1b2f29','2f4933','375642','708c5b']        # ao + quan (toi -> sang)
DO=['692625','ac1b47']                           # vat/dai do (bong, mau)
TIM=['4d3354','704374','915c94']                 # toc / ao lot co chu V
VIEN='26325b'
BANG=['3860e8','00a6dd','70c8f8','9ef8f8']        # dai co tay, vien ao
BO={
 'thanh_van':dict(ten='Thanh Vân đệ tử',xanh=['2a3a63','6684b5','aac4e3','eef5fc'],do=['1c2559','34509e'],tim_ao=['c9d6e8','e9f0f8','ffffff'],
                  toc=['161a2e','2b3456','4a5a88'],bang=['8a97b8','d8e0ee','ffffff','ffffff'],vien='1c2240',khan=False),
 'bach_y':dict(ten='Bạch y hồng đai',xanh=['4a4f68','a3a9bf','dadde8','fbfbfd'],do=['6e1424','c4243e'],tim_ao=['c4243e','e0475a','f07a86'],
               toc=['121320','25283d','424866'],bang=['a8741e','e3ad3c','f8d873','fff4c2'],vien='22243a',khan=False),
 'huyen_y':dict(ten='Huyền y kiếm khách',xanh=['12131f','24273d','3c4263','6b7399'],do=['5c0f1f','a8193a'],tim_ao=['8a1530','b42444','d84a62'],
                toc=['17162a','2e2a4e','4f4680'],bang=['9c6a18','d9a032','f5d06a','fff0b8'],vien='0b0c16',khan=False),
 'kim1_nam':dict(ten='Thiên Cương Môn (nam) - theo mẫu AI',xanh=['4b4a60','8f90aa','c0c2dd','f4f4f5'],quan=['1c1c28','262636','37384e','545468'],
                 do=['772d31','b53d46'],tim_ao=['37384e','4b4a60','656681'],toc=['1c1c28','2a2b3d','4b4a60'],
                 bang=['a8742a','d6a240','f0c869','fbe7b0'],vien='1c1c28',khan=False,
                 toc_xanh=['141420','1c1c28','2a2b3d'],an=['a8742a','d6a240','f0c869','fbe7b0']),
 'bich_lam':dict(ten='Bích lam (giữ tóc tím)',xanh=['1d3d4a','3f7f8c','86c2c4','e2f4f0'],do=['3d2457','6a3f96'],tim_ao=['e2f4f0','ffffff','ffffff'],
                 toc=None,bang=['b5862a','e6b84a','f8dc80','fff4c8'],vien='1e2a44',khan=False),
}
def lam(atlas,regs,bo):
    a=np.array(atlas.convert('RGBA')); out=a.copy()
    def doi(sl,ma,chi_ke=None):
        s=out[sl]; g=a[sl]
        for src,dst in ma.items():
            m=(g[...,3]>0)&np.all(g[...,:3]==H(src),axis=2)
            if chi_ke is not None: m&=chi_ke
            s[m,:3]=H(dst)
    for i,(x,y,w,h) in enumerate(regs):
        sl=(slice(y,y+h),slice(x,x+w))
        if i in KIEM: continue
        if i in KHAN and not bo['khan']: out[sl]=0; continue
        if i in TOC:
            if bo['toc']:
                ma=dict(zip(TIM,bo['toc']))
                if bo.get('toc_xanh'): ma.update(zip(XANH[:3],bo['toc_xanh']))   # bong toc dang mau xanh reu
                if bo.get('an'): ma.update(zip(BANG,bo['an']))                  # an tren tran / day buoc toc
                doi(sl,ma)
            continue
        g=a[sl]; do=np.all(g[...,:3]==H(DO[1]),axis=2)&(g[...,3]>0)
        ke=np.zeros_like(do); ke[1:]|=do[:-1]; ke[:-1]|=do[1:]; ke[:,1:]|=do[:,:-1]; ke[:,:-1]|=do[:,1:]
        doi(sl,{DO[0]:bo['do'][0]},ke)                 # bong cua dai do (chi cho canh dai do)
        ma=dict(zip(XANH,bo['quan'] if i in CHAN and bo.get('quan') else bo['xanh'])); ma.update(zip(TIM,bo['tim_ao'])); ma.update(zip(BANG,bo['bang'])); ma[DO[1]]=bo['do'][1]; ma[VIEN]=bo['vien']
        doi(sl,ma)
    return Image.fromarray(out)
if __name__=='__main__':
    ten=sys.argv[1] if len(sys.argv)>1 else 'thanh_van'
    p='nhan_vat/tao_hinh_atlas.png'
    if ten=='goc':
        if os.path.exists(p): os.remove(p)
        print('da ve ve tao hinh goc'); sys.exit()
    os.environ['TAO_HINH_GOC']='1'; GOC=os.getcwd(); exec(open('tools/ve_don.py',encoding='utf8').read().split('NGANG=')[0]); os.chdir(GOC)
    lam(o['im'],o['reg'],BO[ten]).save(p); open('nhan_vat/tao_hinh.txt','w').write(ten); print('ok',ten)
