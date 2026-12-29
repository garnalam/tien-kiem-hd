"""so khung vẽ trước / sau khi tách canh(): python so_cu.py luu|so"""
import sys, os; sys.path.insert(0,'tools')
import numpy as np
D='gen_ai/ket_qua/kim/lam_lai/kiem_nam/huong/cu.npz'
def mot(v):
    so,k=v
    if so==1: import gif_kiem_nam_b3 as m; return np.array(m.khung(k))
    import gif_kiem_nam_b3b as m; return np.array(m.khung((so,k)))
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    I=[(so,k) for so,n in ((1,118),(2,165),(3,118),(4,125),(5,116)) for k in range(3,n,7)]
    with ProcessPoolExecutor(9) as ex: A=list(ex.map(mot,I,chunksize=3))
    if sys.argv[1]=='luu': np.savez_compressed(D,*A)
    else:
        Z=np.load(D); e=[(abs(a.astype(int)-Z[f'arr_{i}']).max(),v) for i,(a,v) in enumerate(zip(A,I))]; print('khung',len(e),'khác',[x for x in e if x[0]>0][:20])
