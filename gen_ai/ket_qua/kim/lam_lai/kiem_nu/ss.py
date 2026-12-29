import sys; sys.path.insert(0,'tools'); import numpy as np
import _b3_cu as a, gif_kiem_nu_b3 as b
so=int(sys.argv[1])
for k in (8,30,46,58,78,90,99,108,112): x,y=np.array(a.khung((so,k))).astype(int),np.array(b.khung((so,k))).astype(int); print(so,k,abs(x-y).max(),end='; ')
print()
