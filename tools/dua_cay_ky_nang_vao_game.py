"""Chep hinh cay ky nang (da cat, da sua) vao thu muc game ui/cay_ky_nang/.
   Khung xem chieu khong lay dai mua don danh nua: dung doan quay that chieu 1-5 (tools/quay_xem_chieu.gd).
   Chay sau tools/cat_cay_ky_nang.ps1 va tools/tranh_class_256.ps1:  python tools/dua_cay_ky_nang_vao_game.py"""
import os, re, shutil
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\', '/')
M = G + '/gen_ai/ui/cay_ky_nang/do_moi/'
P = M + 'phai/'
R = G + '/ui/cay_ky_nang/'
PHAI = 'kiem thuong cung con truong quat dao tieu riu dan'.split()


def chep(a, b):
    os.makedirs(os.path.dirname(R + b), exist_ok=True)
    shutil.copyfile(a, R + b)


chep(M + 'khung.png', 'khung.png'); chep(M + 'ky_hieu.png', 'ky_hieu.png'); chep(M + 'nen.png', 'nen_kim.png')
for n in ('moc', 'thuy', 'hoa', 'tho'):
    chep(P + f'nen_{n}.png', f'nen_{n}.png')
for i in range(17):
    chep(M + f'an_mo_{i:02d}.png', f'an/{i:02d}.png')
for p in PHAI:
    chep(P + f'o_{p}.png', f'o/o_{p}.png')     # khong dat ten con.png: Windows cam
    for g in ('nam', 'nu'):
        for b in ('trai', 'phai'):
            chep(P + f't256/{p}_{b}_{g}.png', f'tranh/{p}_{b}_{g}.png')
# tranh co cu dong that (PixelLab): 8 khung lap, ten dong/<phai>_<trai|phai>_<gioi>_<0..7>.png
for i in range(8):
    chep(M + f'ak_dong_{i:02d}.png', f'dong/kiem_trai_nam_{i}.png')
    chep(M + f'kt_dong_{i:02d}.png', f'dong/kiem_phai_nam_{i}.png')
for f in os.listdir(P):
    m = re.fullmatch(r'dong_(\w+?)_([1-8])\.png', f)
    if m:
        chep(P + f, f'dong/{m.group(1)}_{int(m.group(2)) - 1}.png')
print('xong', sum(len(f) for _, _, f in os.walk(R)), 'tep')
