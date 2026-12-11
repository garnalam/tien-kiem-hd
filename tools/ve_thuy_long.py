# Ve hinh cho chieu K "Thuy Long Ngam" cua Thuy truong vao chien_dau/:
#   thuy_dau.png         16 khung 128x128, dau rong nuoc thon (dau quay trai, co nuoc chay ra mep phai)
#   thuy_dau_xuong.png / thuy_dau_len.png  cung dau rong xoay chuc xuong / ngang len
#   thuy_tia.png         7 khung 64x64, tia nuoc va bot ban ra tu than nuoc khi bay
#   thuy_cot.png         29 khung 150x187, cot nuoc phun bang hat (mat dat o hang 161)
# Than rong la dai nuoc dung trong game (chien_dau/thuy_long_bay.gd), van nuoc ve bang tools/ve_dong_nuoc.py.
# Nguon: gen_ai/ket_qua/k_moi/dau_rong/anim_thon (mau "Thon 3": PixelLab create_image_pro + animate_image 16 khung lap),
#        gen_ai/ket_qua/k_moi/cot_nuoc2/game (cot nuoc PixelLab VFX "Thuy long - cot nuoc phun that"),
#        gen_ai/ket_qua/k_moi/rong_nuoc/tia_vfx/game (tia nuoc, PixelLab VFX).
import json, os
from PIL import Image

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = f'{GOC}/gen_ai/ket_qua/k_moi'
RA = f'{GOC}/chien_dau'


def dai(khung):
    o = Image.new('RGBA', (khung[0].width * len(khung), khung[0].height))
    for i, f in enumerate(khung):
        o.paste(f, (i * f.width, 0))
    return o


def cat_clip(p, ten):
    M = json.load(open(f'{p}/manifest.json'))
    c = [x for x in M['clips'] if x['name'] == ten][0]
    sh = c['sheets'][0]
    fw, fh = c['frame']['w'], c['frame']['h']
    S = Image.open(f"{p}/{sh['file']}").convert('RGBA')
    fs = [S.crop(((i % sh['columns']) * fw, (i // sh['columns']) * fh,
                  (i % sh['columns'] + 1) * fw, (i // sh['columns'] + 1) * fh)) for i in range(c['frames'])]
    return fs, c


# dau rong: 12 cot cuoi (co nuoc) mo dan theo luoi Bayer de than nuoc ben duoi hien dan, khong lo vet noi
dau = [Image.open(f'{K}/dau_rong/anim_thon/f_{i}.png').convert('RGBA') for i in range(16)]
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
co = []
for f in dau:
    hang = [y for y in range(128) if f.getpixel((124, y))[3] > 0]
    if hang:
        co.append((min(hang), max(hang)))
    p_ = f.load()
    for x in range(116, 128):
        m = (x - 115) / 13 * 16
        for y in range(128):
            if BAYER[y % 4][x % 4] < m:
                p_[x, y] = (0, 0, 0, 0)
print('co rong o cot 124 (tren, duoi):', co)
dai(dau).save(f'{RA}/thuy_dau.png')
dai([f.rotate(90) for f in dau]).save(f'{RA}/thuy_dau_xuong.png')
dai([f.rotate(-90) for f in dau]).save(f'{RA}/thuy_dau_len.png')

# cot nuoc: lay nguyen ca hieu ung (sau + truoc), them 1 khung trong de tat gon
cot, c = cat_clip(f'{K}/cot_nuoc2/game', 'whole')
print('cot nuoc', len(cot), 'khung', c['frame'], 'mat dat o hang', -c['offset']['y'])
dai(cot + [Image.new('RGBA', cot[0].size)]).save(f'{RA}/thuy_cot.png')

# tia nuoc theo than: bo cac khung trong o cuoi
fs, c = cat_clip(f'{K}/rong_nuoc/tia_vfx/game', 'whole')
tia = []
for f in fs:
    o = Image.new('RGBA', (64, 64))
    o.paste(f, (32 + c['offset']['x'], 32 + c['offset']['y']), f)
    if o.getbbox():
        tia.append(o)
dai(tia).save(f'{RA}/thuy_tia.png')
print('tia', len(tia), 'khung')
