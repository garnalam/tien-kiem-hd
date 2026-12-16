"""Thay rìu AI vẽ (méo dần qua từng khung) bằng đúng hình rìu thật, xoay theo góc dò được.
   python tools/gan_riu_chieu.py <thu muc khung (00..16.png)> <anh riu that> <ra>
   Dò: thử mọi góc (5°) x lật, khớp màu bằng FFT -> vị trí + góc rìu trong khung. Xóa thép xám AI vẽ, dán rìu thật lên."""
import os, sys, colorsys
import numpy as np
from PIL import Image
from scipy.signal import fftconvolve
from scipy import ndimage


def mau_rieng(a):
    """Mặt nạ thép xám (lưỡi rìu): ít bão hòa, không quá tối / quá trắng."""
    rgb = a[..., :3].astype(float) / 255; mx = rgb.max(2); mn = rgb.min(2)
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    return (a[..., 3] > 0) & (s < 0.13) & (mx > 0.33) & (mx < 0.93)


def mau_mat_cat(t):
    return t


def khuon(riu, goc, lat):
    im = Image.fromarray(riu)
    if lat: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    big = im.resize((im.width * 4, im.height * 4), Image.NEAREST).rotate(goc, Image.NEAREST, expand=True)
    k = big.resize((big.width // 4, big.height // 4), Image.NEAREST)
    k = k.crop(k.getbbox()); return np.array(k)


def dau_lon(m):
    l, n = ndimage.label(m, np.ones((3, 3)))
    if n == 0: return m
    s = ndimage.sum(m, l, range(1, n + 1)); return l == (np.argmax(s) + 1)


def do(khung, riu):
    """Khớp đầu rìu (thép) theo IoU với mảng thép lớn nhất trong khung; cán nằm trên người/tay là điểm phụ để phân chiều."""
    A = (khung[..., 3] > 0).astype(float)
    F = dau_lon(mau_rieng(khung)).astype(float); nF = F.sum()
    tot = None
    for lat in (False, True):
        for goc in range(0, 360, 4):
            T = khuon(riu, goc, lat)
            if T.shape[0] > khung.shape[0] or T.shape[1] > khung.shape[1]: continue
            Tg = mau_rieng(T); Tc = (T[..., 3] > 0) & ~ndimage.binary_dilation(Tg, np.ones((3, 3)))
            Tg = Tg.astype(float); Tc = Tc.astype(float)
            ov = fftconvolve(F, Tg[::-1, ::-1], 'valid')
            iou = ov / (Tg.sum() + nF - ov)
            can = fftconvolve(A, Tc[::-1, ::-1], 'valid') / max(Tc.sum(), 1)
            diem = iou + 0.25 * can
            y, x = np.unravel_index(np.argmax(diem), diem.shape)
            if tot is None or diem[y, x] > tot[0]: tot = (diem[y, x], goc, lat, x, y, T)
    return tot


def gan(khung, riu):
    d, goc, lat, x, y, T = do(khung, riu)
    o = khung.copy()
    thep = mau_rieng(o)
    # bỏ thép AI vẽ (cả mảnh méo lòi ra ngoài), giữ thép nhỏ lẻ xa rìu (khóa giáp...) nếu có
    l, n = ndimage.label(thep, np.ones((3, 3)))
    vung = np.zeros(thep.shape, bool); M = T[..., 3] > 0
    vung[y:y + T.shape[0], x:x + T.shape[1]] = M
    vung = ndimage.binary_dilation(vung, np.ones((9, 9)))
    for i in range(1, n + 1):
        c = l == i
        if (c & vung).any() or c.sum() > 25: o[c] = 0
    # dán rìu thật
    sub = o[y:y + T.shape[0], x:x + T.shape[1]]
    sub[M] = T[M]
    return o, (goc, lat, x, y, round(float(d), 3))


if __name__ == '__main__':
    vao, p_riu, ra = sys.argv[1:4]
    riu = np.array(Image.open(p_riu).convert('RGBA')); riu = riu[np.ix_(np.nonzero(riu[..., 3].any(1))[0], np.nonzero(riu[..., 3].any(0))[0])]
    os.makedirs(ra, exist_ok=True)
    for f in sorted(os.listdir(vao)):
        if not f.endswith('.png'): continue
        k = np.array(Image.open(f'{vao}/{f}').convert('RGBA'))
        o, tt = gan(k, riu); Image.fromarray(o).save(f'{ra}/{f}'); print(f, tt, flush=True)


# ---------------------------------------------------------------- neo theo tay (khung xương PixelLab estimate_skeleton)

def mau_riu(riu):
    """Đầu rìu (tâm thép), đuôi cán (điểm xa đầu nhất), trục đuôi -> đầu."""
    g = dau_lon(mau_rieng(riu)); ys, xs = np.nonzero(g); H = np.array([xs.mean(), ys.mean()])
    ya, xa = np.nonzero(riu[..., 3] > 0); d = (xa - H[0]) ** 2 + (ya - H[1]) ** 2; i = np.argmax(d)
    E = np.array([xa[i], ya[i]], float); return H, E


def dat(riu, H0, E0, Hc, u, lat, W):
    """Vẽ rìu thật lên nền W x W: tâm đầu rìu ở Hc, trục (đuôi->đầu) theo u."""
    im = Image.fromarray(riu); H0 = H0.copy(); E0 = E0.copy()
    if lat:
        im = im.transpose(Image.FLIP_LEFT_RIGHT); H0[0] = riu.shape[1] - 1 - H0[0]; E0[0] = riu.shape[1] - 1 - E0[0]
    u0 = (H0 - E0) / np.linalg.norm(H0 - E0)
    goc = np.degrees(np.arctan2(u0[1], u0[0]) - np.arctan2(u[1], u[0]))   # PIL quay ngược chiều kim đồng hồ
    k = 4; big = im.resize((im.width * k, im.height * k), Image.NEAREST)
    c = (H0 * k + k / 2)
    big = big.rotate(goc, Image.NEAREST, center=tuple(c), translate=(Hc[0] * k - c[0], Hc[1] * k - c[1]))
    nen = Image.new('RGBA', (W * k, W * k)); nen.paste(big.crop((0, 0, W * k, W * k)), (0, 0))
    return np.array(nen.resize((W, W), Image.NEAREST))


def gan_theo_tay(khung, riu, kp):
    W = khung.shape[0]
    tay = {p['label']: np.array([p['x'] * khung.shape[1], p['y'] * khung.shape[0]]) for p in kp}
    P = (tay['RIGHT ARM'] + tay['LEFT ARM']) / 2
    F = dau_lon(mau_rieng(khung)); ys, xs = np.nonzero(F)
    Hc = np.array([xs.mean(), ys.mean()]) if len(xs) else P + np.array([0, -30.0])
    u = (Hc - P); u = u / max(np.linalg.norm(u), 1e-6)
    H0, E0 = mau_riu(riu)
    tot = None
    for lat in (False, True):
        R = dat(riu, H0, E0, Hc, u, lat, W)
        g = mau_rieng(R); iou = (g & F).sum() / max((g | F).sum(), 1)
        if tot is None or iou > tot[0]: tot = (iou, lat, R)
    iou, lat, R = tot
    o = khung.copy()
    o[ndimage.binary_dilation(F, np.ones((3, 3))) & mau_rieng(o)] = 0
    for i in range(1, 4):   # mảnh thép AI vẽ còn sót (mép lưỡi méo)
        l, n = ndimage.label(mau_rieng(o), np.ones((3, 3)))
        for j in range(1, n + 1):
            c = l == j
            if c.sum() >= 12: o[c] = 0
    # bỏ cán AI vẽ: dải dọc trục cũ, chỉ điểm màu gỗ tối
    yy, xx = np.mgrid[0:W, 0:W]; v = np.stack([xx - P[0], yy - P[1]], -1)
    t = v @ u; d = np.abs(v @ np.array([-u[1], u[0]]))
    rgb = o[..., :3].astype(int); go = (rgb.max(2) < 110) & (rgb[..., 0] >= rgb[..., 2]) & (o[..., 3] > 0)
    o[(d <= 2.0) & (t > -14) & (t < np.linalg.norm(Hc - P)) & go] = 0
    M = R[..., 3] > 0; o[M] = R[M]
    # tay nắm đè lên cán
    for nm in ('RIGHT ARM', 'LEFT ARM'):
        x, y = np.round(tay[nm]).astype(int)
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                yy_, xx_ = y + dy, x + dx
                if 0 <= yy_ < W and 0 <= xx_ < W and khung[yy_, xx_, 3] > 0 and not mau_rieng(khung[yy_:yy_ + 1, xx_:xx_ + 1])[0, 0]:
                    if abs(dx) + abs(dy) <= 3: o[yy_, xx_] = khung[yy_, xx_]
    return o, (round(float(iou), 2), lat)
