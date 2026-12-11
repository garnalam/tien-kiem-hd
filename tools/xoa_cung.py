# Xoa vet cung xanh AI: thanh phan lien thong mau xanh lam sang (khong phai cau ngoc nho) bi xoa
import sys, os
from PIL import Image
from collections import deque
def xanh(p):
    r,g,b,a=p
    return a>0 and b>150 and b-r>70 and g>90
def xu_ly(src,dst,lon=9):
    im=Image.open(src).convert('RGBA'); w,h=im.size; px=im.load(); da=set()
    for y in range(h):
        for x in range(w):
            if (x,y) in da or not xanh(px[x,y]): continue
            q=deque([(x,y)]); da.add((x,y)); cum=[]
            while q:
                cx,cy=q.popleft(); cum.append((cx,cy))
                for dx in (-1,0,1):
                    for dy in (-1,0,1):
                        nx,ny=cx+dx,cy+dy
                        if 0<=nx<w and 0<=ny<h and (nx,ny) not in da and xanh(px[nx,ny]):
                            da.add((nx,ny)); q.append((nx,ny))
            xs=[c[0] for c in cum]; ys=[c[1] for c in cum]
            if max(max(xs)-min(xs),max(ys)-min(ys))>=lon:
                for c in cum: px[c]=(0,0,0,0)
    # bo dom le loi: diem con lai khong co hang xom
    im2=im.copy(); p2=im2.load()
    for y in range(h):
        for x in range(w):
            if px[x,y][3]==0: continue
            n=sum(1 for dx in (-1,0,1) for dy in (-1,0,1) if (dx or dy) and 0<=x+dx<w and 0<=y+dy<h and px[x+dx,y+dy][3]>0)
            if n<=1: p2[x,y]=(0,0,0,0)
    # giu lai manh lon (nguoi + truong), bo manh roi nho (mau vet sot)
    p2=im2.load(); da=set()
    for y in range(h):
        for x in range(w):
            if (x,y) in da or p2[x,y][3]==0: continue
            q=deque([(x,y)]); da.add((x,y)); cum=[]
            while q:
                cx,cy=q.popleft(); cum.append((cx,cy))
                for dx in (-1,0,1):
                    for dy in (-1,0,1):
                        nx,ny=cx+dx,cy+dy
                        if 0<=nx<w and 0<=ny<h and (nx,ny) not in da and p2[nx,ny][3]>0:
                            da.add((nx,ny)); q.append((nx,ny))
            if len(cum)<30:
                for c in cum: p2[c]=(0,0,0,0)
    os.makedirs(os.path.dirname(dst),exist_ok=True); im2.save(dst)
A=sys.argv[1]
DS=(('J2m_phep_ngang','west',range(2,8)),('J2m_phep_xuong','south',range(3,7)),('J2m_phep_len','north',range(3,6)),('Km_thuy_lao_ngang','west',(7,)),('Km_thuy_lao_xuong','south',(5,6,10,11,12)),('Km_thuy_lao_len','north',(7,)))
for an,d,ks in DS:
    for f in sorted(os.listdir(f'{A}/{an}/{d}')):
        i=int(f[6:9]); s=f'{A}/{an}/{d}/{f}'; t=f'{A}/{an}_s/{d}/{f}'
        if i in ks: xu_ly(s,t)
        else: os.makedirs(os.path.dirname(t),exist_ok=True); Image.open(s).save(t)
