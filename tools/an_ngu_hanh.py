"""Chuan hoa an Ngu Hanh (Quang truong) thanh hinh tron deu, nhin thang tu tren, cung tong voi nen that.
   python tools/an_ngu_hanh.py <project> <tam_x_px> <tam_y_px>
   Vao : gen_ai/ban_do/trung_chau/quang_truong/{an_ngu_hanh.png (PixelLab, nhin xien, lech), nen_tho.png}
   Ra  : quang_truong/an_vao.png  (384x384: nen that + an da chuan hoa, lam anh dau vao cho PixelLab)
   Cach lam (khong ve tay): lay dai mau vong tron PixelLab ve theo ban kinh roi quet deu 360 do;
   5 canh sao deu nhau, moi canh lay 2 mau sang/toi cua chinh canh do trong anh PixelLab."""
import sys, math
import numpy as np
from PIL import Image

G = sys.argv[1]; Q = G + '/gen_ai/ban_do/trung_chau/quang_truong/'
TX, TY = float(sys.argv[2]), float(sys.argv[3])
src = np.array(Image.open(Q + 'an_ngu_hanh.png').convert('RGB')).astype(float)
CX, CY, A, B = 188, 160, 187, 153            # elip mat tren cua an goc (do tren anh)
N, R = 384, 170                              # khung ra, ban kinh an
lum = lambda c: c @ [.299, .587, .114]

# 1) dai mau theo ban kinh: trung vi (theo do sang) giua cac goc khong co canh sao
goc = np.radians(np.r_[np.arange(112, 141, 2), np.arange(40, 69, 2)])
prof = []
for r in range(R + 1):
    rn = r / R
    px = np.clip((CX + rn * A * np.cos(goc)).round().astype(int), 0, src.shape[1] - 1)
    py = np.clip((CY - rn * B * np.sin(goc)).round().astype(int), 0, src.shape[0] - 1)
    c = src[py, px]; prof.append(c[np.argsort(lum(c))[len(c) // 2]])
prof = np.array(prof)

# 2) mau canh sao: 2 nua sang/toi cua tung canh trong anh goc
CANH = [90, 162, 234, 306, 18]               # trang, xanh la, xanh lam, do, vang (dung vi tri anh goc)
sat = src.max(2) - src.min(2)
def mau_canh(g):
    t = math.radians(g); ux, uy = math.cos(t), -math.sin(t)
    yy, xx = np.mgrid[0:src.shape[0], 0:src.shape[1]]; dx, dy = xx - CX, (yy - CY) * A / B
    doc = dx * ux + dy * uy; ngang = dx * -uy + dy * ux
    vung = (doc > 45) & (doc < 120) & (np.abs(ngang) < doc * .3)
    vung &= (sat > 40) if g != 90 else (lum(src) > 200)
    out = []
    for s in (ngang < 0, ngang >= 0):
        c = src[vung & s]; out.append(np.median(c, 0) if len(c) else src[vung].mean(0))
    return out
MC = {g: mau_canh(g) for g in CANH}

# 3) dung an: vong quet + sao deu (ngoai 0.8R, trong 0.45 x ngoai)
RS, RI = .80 * R, .80 * R * .45
yy, xx = np.mgrid[0:N, 0:N]; dx, dy = xx - N / 2 + .5, -(yy - N / 2 + .5); d = np.hypot(dx, dy)
an = prof[np.clip(d.round().astype(int), 0, R)]
for g in CANH:
    t = math.radians(g); ux, uy = math.cos(t), math.sin(t)
    doc = dx * ux + dy * uy; ngang = dx * -uy + dy * ux
    # canh = tam giac dinh RS, day qua 2 dinh trong (goc +-36 do, ban kinh RI)
    xb = RI * math.cos(math.radians(36)); hb = RI * math.sin(math.radians(36))
    trong = (doc >= 0) & (doc <= RS) & (np.abs(ngang) <= np.where(doc < xb, hb * doc / xb, hb * (RS - doc) / (RS - xb)))
    sang, toi = MC[g]
    an[trong & (ngang >= 0)] = sang; an[trong & (ngang < 0)] = toi

# 4) cung tong voi nen: nhan tung kenh cho mau trung binh cua vong da = nen
nen = np.array(Image.open(Q + 'nen_tho.png').convert('RGB')).astype(float)
x0, y0 = int(round(TX - N / 2)), int(round(TY - N / 2)); manh = nen[y0:y0 + N, x0:x0 + N].copy()
da = (d <= R) & (np.abs(an - prof[np.clip(d.round().astype(int), 0, R)]).sum(2) < 1)
k = manh[d > R].mean(0) / an[da].mean(0)
an[da] = np.clip(an[da] * k, 0, 255)
out = manh.copy(); out[d <= R] = an[d <= R]
Image.fromarray(out.astype(np.uint8)).save(Q + 'an_vao.png')
print('he so tong', k.round(3), 'goc dan', x0, y0)
