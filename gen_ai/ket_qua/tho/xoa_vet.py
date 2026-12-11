# xoa_vet.py src_dir dst_dir : xoa vet sang (bui trang, vet hong) noi voi nen trong suot, roi bo manh vun nho
import sys,os,glob
import numpy as np
from PIL import Image
from scipy import ndimage
src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True)
for f in sorted(glob.glob(src+'/*.png')):
    a=np.array(Image.open(f).convert('RGBA')).astype(int)
    r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
    op=al>40
    sang=op&(r>150)&(g>110)&(b>100)&~((r-b>90)&(g-b>60))   # trang/kem/hong, khong phai vang dong
    nen=~op
    # loang tu nen vao vung sang
    lab,n=ndimage.label(sang|nen)
    ngoai=set(np.unique(lab[nen]))-{0}
    xoa=sang&np.isin(lab,list(ngoai))
    if len(sys.argv)>3: xoa[:]=False
    a[xoa,3]=0
    op=a[...,3]>40
    lab,n=ndimage.label(op,structure=np.ones((3,3)))
    if n>1:
        sz=ndimage.sum(op,lab,range(1,n+1)); keep=[i+1 for i,s in enumerate(sz) if s>=0.03*sz.max()]
        a[op&~np.isin(lab,keep),3]=0
    Image.fromarray(a.astype(np.uint8)).save(os.path.join(dst,os.path.basename(f)))
print('ok',dst)
