"""Khuon trang cho AI ve nhan vat moi: chi co o, duong chan (xanh lam) va duong dinh dau (xanh lam, net dut).
Khong co hinh nhan -> AI tu ve dang chay rieng cua tung nhan vat theo mo ta tung khung, nhung van dung co nguoi va dong dat.
Cung luoi voi gen_ai/tu_the/luoi.json (o 288 = 72 px game x4, le 24) nen bo chuyen doi doc duoc nhu bang tu the.
Chay: python tools/khuon_nhan_vat.py -> gen_ai/khuon/khuon_thiet_ke.png (3 o: sau/truoc/ngang), khuon_8_khung.png (2 hang x 4)"""
import json, os
from PIL import Image, ImageDraw
L=json.load(open('gen_ai/tu_the/luoi.json')); O=L['o']; LE=L['le']; Z=L['ti_le_goc']
DAT=68*Z          # duong chan: hang pixel 68 trong o 72 (chan nhan vat goc khi dung)
DINH=DAT-L['cao_nguoi_goc']*Z   # dinh dau khi dung thang
VIEN=(214,214,214); XANH=(150,195,255)
def o_(d,x,y):
    d.rectangle((x,y,x+O-1,y+O-1),outline=VIEN,width=2)
    d.line((x+8,y+DAT,x+O-9,y+DAT),fill=XANH,width=4)
    for k in range(x+8,x+O-9,24): d.line((k,y+DINH,k+11,y+DINH),fill=XANH,width=3)
    c=x+O//2; d.line((c,y+DAT-10,c,y+DAT+10),fill=XANH,width=3)
def khuon(cot,hang,ten):
    im=Image.new('RGB',(cot*O+(cot+1)*LE,hang*O+(hang+1)*LE),(255,255,255)); d=ImageDraw.Draw(im)
    for r in range(hang):
        for c in range(cot): o_(d,LE+c*(O+LE),LE+r*(O+LE))
    im.save('gen_ai/khuon/'+ten); print(ten,im.size)
os.makedirs('gen_ai/khuon',exist_ok=True)
khuon(3,1,'khuon_thiet_ke.png')
khuon(4,2,'khuon_8_khung.png')
