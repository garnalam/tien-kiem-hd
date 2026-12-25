import sys; sys.path.insert(0,'tools')
from gif_kiem_nu_b3 import SK
D={}
for s,v in SK.items():
    print(s,'chem',v['chem'],'dam',v['dam'])
    for b in v['bai']: D.setdefault(b[0],set()).add(b[1])
for c in sorted(D): print(c,sorted(D[c]))
