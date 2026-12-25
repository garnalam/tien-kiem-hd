# sa_2: PixelLab to duong xam; doi mang xam thanh cat co vet banh xe chay doc theo duong
from PIL import Image
import numpy as np, collections, os
from scipy.ndimage import distance_transform_edt as edt, label
Y='D:/tien-kiem-hd/gen_ai/ban_do/hoa/y_tuong/'; T=Y+'sa_2_duong_xam.png'
if not os.path.exists(T): Image.open(Y+'sa_2.png').save(T)
a=np.array(Image.open(T).convert('RGB')).astype(int); c=collections.Counter(map(tuple,a[150:,:].reshape(-1,3))); print(c.most_common(4))
x=np.array([k for k,_ in c.most_common(6) if max(k)-min(k)<30][0]); m=np.abs(a-x).sum(2)<14; l,n=label(m,np.ones((3,3))); m=l==np.argmax(np.bincount(l.ravel())[1:])+1
r=np.random.default_rng(4); d=edt(np.pad(m,((0,30),(30,30)),mode='edge'))[:-30,30:-30]
NEN,VET,SANG=(250,182,104),(226,158,88),(255,198,122); o=a.copy()
v=(d+r.normal(0,.35,d.shape))%5; o[m]=NEN; o[m&(v<1.1)&(d>1.5)]=VET; o[m&(v>=1.1)&(v<1.9)&(d>1.5)]=SANG
# vien xam sot canh duong
g=(a.max(2)-a.min(2)<34)&(a.sum(2)<330)&(edt(~m)<1.6)&~m; o[g]=VET
Image.fromarray(o.astype('uint8')).save(Y+'sa_2.png')
