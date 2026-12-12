"""Nguoi trong cho (NPC khong danh nhau) tu PixelLab -> canh/nguoi/<ten>.png (+_khoi.png).
   python tools/nguoi_cho.py [ten ...]   (o thu muc project; khong ten = lam het; --tai = tai lai ZIP)
   O 160x160, chan o (80,140), 8 khung moi hang. Hang: dung len/xuong/trai, di len/xuong/trai, rieng (nhin xuong).
   Thieu huong/hoat canh thi lay cai gan nhat (nguoi ban chi co nhin xuong).
   ZIP: gen_ai/ban_do/trung_chau/cho_dong/nguoi/<ten>.zip (tai bang PIXELLAB_SECRET, khong in ra)."""
import os, sys, io, json, zipfile, urllib.request
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nhan_vat_kho import luu, khoi

O, CX, CY = 160, 80, 140
NV = {   # ten: id PixelLab (12/12, cho Dong kinh thanh)
    'ban_nam': '32151cc3-63fe-4f54-838b-d14a8548482a', 'ban_nu': '36e188f8-6050-409e-b5b7-17713037c0b8',
    'dau_bep': '544c28c1-5d97-4dda-9ede-73b97396eb95', 'thu_sinh': '2e28f020-db45-4e10-aac3-10a9e635d377',
    'tieu_thu': '5eea6987-fc67-4f8a-91cd-394196dd75d5', 'ba_gia': '6c09c4cf-6cda-4f1f-b076-43bf06da7b0a',
    'phu_ganh': 'ded758d5-d208-42df-b44a-6678581ef304', 'tre_con': 'b2ef863a-e8af-42c8-9130-3303cb4e3e0f',
    'linh_tuan': 'a71161c2-625b-4a7a-8dda-5dc2cdeac02b', 'lam_xiec': 'd7861ecf-2e0a-44ae-9e2e-085af8c3a6be'}
ZD = 'gen_ai/ban_do/trung_chau/cho_dong/nguoi/'; OUT = 'canh/nguoi/'
HUONG = ('north', 'south', 'west')


def tai(ten):
    p = ZD + ten + '.zip'
    if '--tai' in sys.argv or not os.path.exists(p):
        rq = urllib.request.Request(f'https://api.pixellab.ai/mcp/characters/{NV[ten]}/download',
                                    headers={'Authorization': 'Bearer ' + os.environ['PIXELLAB_SECRET']})
        open(p, 'wb').write(urllib.request.urlopen(rq).read())
    return zipfile.ZipFile(p)


def lam(ten):
    z = tai(ten); ds = z.namelist()
    def anh(n): return Image.open(io.BytesIO(z.read(n))).convert('RGBA')
    def khung(a, h):          # cac khung cua hoat canh a, huong h (hoac None)
        fs = sorted(n for n in ds if f'/animations/{a}/{h}/frame_' in n)
        return [anh(n) for n in fs] or None
    xoay = {h: anh(next(n for n in ds if n.endswith(f'rotations/{h}.png'))) for h in HUONG}
    def lay(a, h):
        for a_, h_ in ((a, h), (a, 'south'), ('dung', h), ('dung', 'south')):
            k = khung(a_, h_)
            if k: return k
        return [xoay[h]] * 8
    # 13/12: 'di2' = lam lai 1 huong di bi hong (ban_nam di xuong bi quay nghieng) -> uu tien neu co
    hang = [lay('dung', h) for h in HUONG] + [khung('di2', h) or lay('di', h) for h in HUONG]
    if any('/animations/rieng/' in n for n in ds): hang.append(lay('rieng', 'south'))
    sheet = Image.new('RGBA', (8 * O, len(hang) * O))
    for r, ks in enumerate(hang):
        ks = [ks[int(i * len(ks) / 8)] for i in range(8)]
        m = [np.array(k)[..., 3] > 127 for k in ks]
        day = max(np.where(a.any(1))[0].max() for a in m if a.any())               # chan thap nhat trong ca hoat canh
        cot = np.concatenate([np.where(a)[1] for a in m if a.any()]); gx = int(round(np.median(cot)))
        for i, k in enumerate(ks):                                                   # cung do lech cho ca hang -> khong giat
            o_ = Image.new('RGBA', (O, O)); o_.alpha_composite(k, (max(0, CX - gx), max(0, CY - day)), (max(0, gx - CX), max(0, day - CY)))
            sheet.alpha_composite(o_, (i * O, r * O))
    os.makedirs(OUT, exist_ok=True)
    luu(sheet, OUT + ten + '.png'); khoi(sheet, OUT + ten + '_khoi.png')
    print(ten, sheet.size, 'hang', len(hang))


# ---------------- do vat dong: ga, khoi lua bep (canh/hinh_dong.gd) ----------------
DG = 'gen_ai/ban_do/trung_chau/cho_dong/ai/kinh_thanh/dong/'   # a<n>_<k>.png: k=0 anh goc, 1..8 khung
OD = 'canh/trung_chau/cho_dong/dong/'


def khung_dong(n): return [Image.open(DG + f'a{n}_{k}.png').convert('RGBA') for k in range(9)]


def ga(ten, an, di):
    """gà: hàng 0 mổ thóc, hàng 1 đi; đáy ảnh = chân."""
    rows = [khung_dong(an)[1:], khung_dong(di)[1:]]
    goc = khung_dong(an)[0]; b = goc.getbbox(); x0, x1 = b[0] - 2, b[2] + 2
    day = max(max(k.getbbox()[3] for k in r) for r in rows)
    ks = [k.crop((x0, 0, x1, day)) for r in rows for k in r]; w, h = ks[0].size
    sh = Image.new('RGBA', (8 * w, 2 * h))
    for i, k in enumerate(ks): sh.alpha_composite(k, ((i % 8) * w, (i // 8) * h))
    os.makedirs(OD, exist_ok=True); luu(sh, OD + ten + '.png'); print(ten, sh.size)


def khoi_bep(ten, n):
    """chỉ giữ chỗ khác ảnh gốc (khói, lửa) để phủ lên tấm bếp sẵn có; cắt theo khung ảnh gốc như anh() của cho_dong."""
    ks = khung_dong(n); g = np.array(ks[0]).astype(int); b = ks[0].getbbox()
    out = []
    for k in ks[1:]:
        a = np.array(k).astype(int)
        r, gg, bb = a[..., 0], a[..., 1], a[..., 2]; mx = a[..., :3].max(2); mn = a[..., :3].min(2)
        khoi_ = (mn > 150) & (mx - mn < 50)                               # hơi nước trắng xám
        lua = (r > 200) & (r >= gg) & (gg > bb + 30) & (mx - mn > 80)       # lửa cam vàng
        doi = (np.abs(a - g).sum(2) > 60) & (a[..., 3] > 127) & ((g[..., 3] < 128) | khoi_ | lua)   # chỉ khói, lửa; không lấy chỗ vẽ lại lệch
        o = np.zeros_like(a); o[doi] = a[doi]; out.append(Image.fromarray(o.astype(np.uint8)))
    ks = [o.crop((b[0], 0, b[2], b[3])) for o in out]; w, h = ks[0].size
    sh = Image.new('RGBA', (8 * w, h))
    for i, k in enumerate(ks): sh.alpha_composite(k, (i * w, 0))
    os.makedirs(OD, exist_ok=True); luu(sh, OD + ten + '.png'); print(ten, sh.size, 'chieu cao goc', b[3] - b[1])


def lam_dong():
    ga('ga_0', 0, 1); ga('ga_1', 2, 3); ga('ga_2', 4, 5)
    for i, n in enumerate((6, 7, 8, 9)): khoi_bep(f'khoi_bep_{i}', n)



if __name__ == '__main__':
    if '--dong' in sys.argv: lam_dong()
    else:
        for t in [a for a in sys.argv[1:] if not a.startswith('--')] or list(NV): lam(t)
