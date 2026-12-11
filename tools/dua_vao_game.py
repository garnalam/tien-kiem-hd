"""Dua bo di chuyen nhan vat moi vao game: chep sprite + tao ban do khoi (normal map, cung cong thuc tools/tao_khoi.py).
   python tools/dua_vao_game.py [ten=kim1_nam]  -> nhan_vat/<ten>_di_chuyen.png, <ten>_di_chuyen_khoi.png"""
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage as nd
ten=sys.argv[1] if len(sys.argv)>1 else 'kim1_nam'
def imp(p,normal=False):
    if not os.path.exists(p+'.import'):
        open(p+'.import','w',newline='\n').write('[remap]\n\nimporter="texture"\ntype="CompressedTexture2D"\n\n[params]\n\ncompress/mode=0\nmipmaps/generate=false\nprocess/fix_alpha_border=true\ncompress/normal_map=%d\ndetect_3d/compress_to=0\n'%(1 if normal else 2))
im=Image.open(f'gen_ai/ket_qua/{ten}/di_chuyen.png').convert('RGBA')
a=np.array(im); a[a[...,3]<128]=0; a[...,3]=np.where(a[...,3]>0,255,0)
assert a.shape[:2]==(648,576), a.shape
p=f'nhan_vat/{ten}_di_chuyen.png'; Image.fromarray(a).save(p); imp(p)
m=a[...,3]>127
h=nd.gaussian_filter(np.sqrt(np.clip(nd.distance_transform_edt(m),0,7)/7)*7,.9)+nd.gaussian_filter(np.where(m,a[...,:3]/255.@np.array([.3,.59,.11]),0),.7)*2
gy,gx=np.gradient(h); n=np.dstack([-gx*.8,gy*.8,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
p=f'nhan_vat/{ten}_di_chuyen_khoi.png'; Image.fromarray(((n*.5+.5)*255).astype(np.uint8)).save(p); imp(p,True)
print('xong',p)
