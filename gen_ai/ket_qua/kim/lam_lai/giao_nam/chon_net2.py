from PIL import Image; import numpy as np
R='gen_ai/ket_qua/kim/lam_lai/giao_nam/net/'
for h,f in dict(nov='nov_p2',chamn='chamn_p2').items(): a=np.array(Image.open(R+f+'_0.png').convert('RGBA')); a[a[...,3]<128]=0; a[a[...,3]>0,3]=255; Image.fromarray(a).save(f'{R}k_{h}.png')
