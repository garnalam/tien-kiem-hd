"""Thành Lũy Hắc Biên: 3 phương án bố cục, cắt ghép từ chính ảnh gốc, không tốn lượt vẽ.  python -X utf8 ghep_3_ban.py   -> ban_1..3.png, chon_thanh_luy.png"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
G = os.path.dirname(os.path.abspath(__file__)) + '/'; DU = G + '../../../../'
O = np.array(Image.open(G + 'anh_goc.png').convert('RGB')).astype(float); H, W = O.shape[:2]; R = np.random.default_rng(18)
def dg(p, w=W, h=H): k = Image.new('L', (w, h), 0); ImageDraw.Draw(k).polygon(p, fill=255); return np.array(k) > 0
def mem(m, s=1.): return nd.gaussian_filter(m.astype(float), s)[..., None]
def cat(o, p=None, s=.7): x0, y0, x1, y1 = o; m = dg(p) if p else np.ones((H, W), bool); return np.dstack([O[y0:y1, x0:x1], mem(m, s if p else 0)[y0:y1, x0:x1] * 255])
def dan(A, m, x, y, lat=False):                                          # x, y: góc trên trái
    if lat: m = m[:, ::-1]
    h, w = m.shape[:2]; x, y = int(x), int(y); X0, Y0, X1, Y1 = max(0, x), max(0, y), min(A.shape[1], x + w), min(A.shape[0], y + h)
    if X1 > X0 and Y1 > Y0: s = m[Y0 - y:Y1 - y, X0 - x:X1 - x]; a = s[..., 3:] / 255; A[Y0:Y1, X0:X1] = A[Y0:Y1, X0:X1] * (1 - a) + s[..., :3] * a
def luu(A, t): Image.fromarray(A.clip(0, 255).astype(np.uint8)).save(G + t); print(t)
def quai(k, so_hang, cot, hang, o, cao):                                           # con quái có sẵn trong game, đặt tạm để thấy vùng quái
    a = Image.open(DU + f'chien_dau/{k}.png').convert('RGBA'); w, h = a.width // cot, a.height // so_hang; a = a.crop((o * w, hang * h, o * w + w, hang * h + h)); a = a.crop(a.getbbox()); return np.array(a.resize((max(1, round(a.width * cao / a.height)), cao), Image.LANCZOS)).astype(float)
def tha(A, q, L, k=1.):
    yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]]
    for i, (x, y) in enumerate(L):
        A *= (1 - .42 * np.clip(1.3 - np.hypot((xx - x) / (30 * k), (yy - y) / (10 * k)), 0, 1))[..., None]; m = q[i % len(q)]; dan(A, m, x - m.shape[1] / 2, y - m.shape[0], i % 3 == 1)
VIEN = [(0, 146), (352, 146), (352, 129), (371, 129), (371, 85), (396, 85), (396, 103), (424, 103), (424, 95), (441, 95), (441, 84), (421, 77), (421, 44), (450, 36), (450, 14), (545, 14), (545, 38), (576, 44), (576, 77), (558, 84), (562, 106), (575, 97), (598, 97), (598, 107), (624, 107), (624, 97), (646, 97), (646, 134), (658, 133), (670, 140), (670, 300), (640, 312),
        (778, 312), (748, 300), (748, 140), (772, 134), (775, 97), (796, 97), (796, 108), (822, 108), (822, 97), (845, 97), (858, 106), (865, 84), (847, 77), (845, 44), (876, 38), (876, 14), (969, 14), (969, 36), (998, 44), (998, 77), (980, 84), (982, 97), (1000, 97), (1000, 105), (1028, 105), (1028, 87), (1050, 87), (1052, 130), (1074, 130), (1074, 146),
        (1171, 146), (1171, 118), (1185, 118), (1186, 146), (1391, 146), (1391, 120), (1424, 120), (1424, 146), (1440, 146), (1432, 96), (1470, 46), (1500, 34), (1536, 26), (1536, 1024), (0, 1024)]
sang = O.max(2) > 84; rang = np.zeros((H, W), bool); rang[124:150] = nd.binary_opening(nd.binary_closing(sang[124:150], iterations=2), iterations=3); rang[:, 372:1050] = 0
THANH = dg(VIEN) | rang
THAP = cat((1066, 112, 1300, 545), [(1172, 117), (1184, 117), (1186, 135), (1222, 140), (1288, 172), (1288, 200), (1222, 192), (1200, 194), (1206, 206), (1250, 232), (1263, 256), (1258, 310), (1240, 320), (1240, 378), (1228, 384), (1240, 446), (1290, 446), (1290, 515), (1252, 530), (1222, 534), (1160, 534), (1098, 528), (1076, 498), (1080, 454), (1094, 446), (1100, 300), (1088, 300), (1080, 245), (1130, 215), (1138, 190), (1172, 194)])
QT = [quai('quai_tuyet', 2, 37, 1, 0, 74), quai('xuong_quy', 1, 32, 0, 1, 100), quai('quai_tuyet', 2, 37, 1, 6, 74)]

if __name__ == '__main__':
    # ---- Bản 1: đúng như ảnh ----
    A = O.copy(); tha(A, QT, [(70, 470), (225, 575), (330, 545), (1000, 560), (1110, 580), (1290, 560), (1300, 470)]); luu(A, 'ban_1.png')

    # ---- Bản 2: thành lùi xuống, ngoài cổng là bãi chiến trường ----
    B = np.array(Image.open(G + '../y_tuong/chien_truong_co_chot_moi.png').convert('RGB')).astype(float); D = 330
    p = B[628:726, 846:934].copy(); k = np.zeros((98, 88)); k[8:-8, 8:-8] = 1; k = nd.gaussian_filter(k, 4)[..., None]; B[628:726, 730:818] = B[628:726, 730:818] * (1 - k) + p * k
    n = np.zeros((H, W, 3)); n[:760] = B[230:990]; l = n.mean(2, keepdims=True); n = (l * .55 + n * .45) * np.array((.56, .50, .62)) + np.array((4, 0, 6)); yy = np.arange(H)[:, None, None]
    t = np.clip((150 - yy) / 150, 0, 1) ** 1.3 * .8; n = n * (1 - t) + np.array((52, 42, 66)) * t; A = n
    m = np.zeros((H, W)); m[D:] = THANH[:H - D]; o = np.zeros((H, W, 3)); o[D:] = O[:H - D]; a = nd.gaussian_filter(m, .7); a = np.where(np.arange(H)[:, None] > D + 296, nd.gaussian_filter(m, 2.), a)[..., None]
    for y0, y1 in ((D - 60, D + 146),): s = nd.gaussian_filter(np.roll(m, -14, 0), 16)[..., None]; A = A * (1 - .5 * s * (1 - a))
    A = A * (1 - a) + o * a
    tha(A, QT, [(180, 330), (300, 270), (330, 400), (90, 410), (215, 420), (960, 220), (1080, 290), (1180, 200), (1060, 390), (1250, 330), (560, 150), (690, 110), (800, 165)]); luu(A, 'ban_2.png')

    # ---- Bản 3: mặt tường dài hơn, hai tháp canh, không có trại bên dưới ----
    CT = np.array(Image.open(G + '../y_tuong/chien_truong_co_chot_moi.png').convert('RGB')).astype(float)
    def lat(S, o, h, w, B, V):                                             # lát kín một mặt từ các ô mẫu, mép hòa vào nhau
        T = np.zeros((h, w, 3)); K = np.zeros((h, w, 1)); f = (np.minimum(np.arange(B) + 1, np.arange(B)[::-1] + 1).clip(0, V) / V); f = (f[:, None] * f[None])[..., None]
        for y in range(0, h, B - V):
            for x in range(0, w, B - V): x0, y0, x1, y1 = o[int(R.integers(len(o)))]; a, b = int(R.integers(x0, x1 - B + 1)), int(R.integers(y0, y1 - B + 1)); hh, ww = min(B, h - y), min(B, w - x); T[y:y + hh, x:x + ww] += S[b:b + hh, a:a + ww] * f[:hh, :ww]; K[y:y + hh, x:x + ww] += f[:hh, :ww]
        T = T / np.maximum(K, 1e-3); return T - .7 * (nd.gaussian_filter(T, (24, 24, 0)) - T.mean((0, 1)))
    WC, HC, TR, E = 1980, 1320, 56, 250; X = 222; XP = WC - W; HN = HC - TR; nh = sum(nd.gaussian_filter(R.normal(size=(HN, WC)), s) * s for s in (4, 12, 30)); YC = np.arange(HN)[:, None]
    s = O[522:600, 652:778]; s = np.concatenate([s, s[:, ::-1]], 1); s = np.concatenate([s, s[::-1]], 0); san = np.tile(s, (10, 10, 1))[:HN, :WC]; san = san - .95 * (nd.gaussian_filter(san, (30, 30, 0)) - san.mean((0, 1))); A = san.copy()
    c = np.concatenate([O[:625, 300:372], O[:625, 122:122 + XP - X - 72]], 1); tren = np.concatenate([O[:625, :X][:, ::-1], O[:625, :1345], c, O[:625, 1345:]], 1)
    for x in (X + 1345, X + 1345 + 72, XP + 1345):                       # xóa vết nối trên trời
        b = nd.gaussian_filter(tren[:126, x - 110:x + 110], (3, 34, 0)); w = np.clip(1.4 - np.abs(np.arange(220) - 110) / 78, 0, 1)[None, :, None] * np.clip((118 - np.arange(126)) / 14, 0, 1)[:, None, None]; w = w * (1 - (np.abs(tren[:126, x - 110:x + 110].max(2) - 60) > 34)[..., None] * (x > XP + 1300)); tren[:126, x - 110:x + 110] = tren[:126, x - 110:x + 110] * (1 - w) + b * w
    v = np.clip((604 - np.arange(625)) / 60, 0, 1)[:, None, None]; v = np.repeat(v, WC, 1); k = np.clip((np.arange(625) - 540) / 20, 0, 1); A[:625] = A[:625] * (1 - v) + tren * v
    r = XP + 1345; A[545:HN, r:] = 0; vach = O[545:760, 1345:]; A[545:760, r:] = vach                      # vách băng bên phải chạy dọc xuống
    for q_ in range(760, HN, 170): h_ = min(170, HN - q_); A[q_:q_ + h_, r:] = O[640:640 + h_, 1345:]
    tuyet = lat(CT, [(560, 560, 720, 660), (845, 640, 1000, 760), (620, 690, 720, 780)], HN, WC, 56, 20) * np.array((.70, .70, .80))
    k = mem((nh > np.quantile(nh, .86)) & (YC > 610) & (YC < 800) & (np.arange(WC)[None] < r - 20), 1.2) * .62; A = A * (1 - k) + tuyet * k
    y0 = 555 + E; d = np.zeros((205, r, 3)); d[:, X:X + 1345] = O[555:760, :1345]; d[:, :X] = O[555:760, :X][:, ::-1]; e = r - X - 1345; d[:, X + 1345:] = O[555:760, 900:900 + e]
    f = np.clip((np.arange(205) - 8) / 14, 0, 1)[:, None, None]; A[y0:y0 + 205, :r] = A[y0:y0 + 205, :r] * (1 - f) + d * f
    face = lat(O, [(890, 652, 1040, 706), (1060, 652, 1160, 706)], 300, r, 54, 6); A[y0 + 104:y0 + 404, :r] = face
    mep = y0 + 232 + 10 * np.sin(np.arange(WC) / 60.) + 6 * np.sin(np.arange(WC) / 23.); k = mem((YC > mep[None]) & (np.arange(WC)[None] < r + 40), 1.5); A = A * (1 - k) + tuyet * k
    dan(A, cat((536, 548, 900, 985)), X + 536, 548 + E); dan(A, cat((0, 690, 134, 960), [(0, 700), (24, 712), (50, 760), (112, 800), (108, 870), (70, 930), (0, 955)], 2), 0, 1010); tx = cat((1258, 724, 1345, 840), [(1302, 724), (1322, 770), (1345, 826), (1345, 838), (1260, 838), (1262, 800), (1284, 770)], 1.5)
    for x, y in ((250, 1130), (330, 1150), (1290, 1130), (1400, 1148), (1500, 1128)): dan(A, tx, x, y)
    dan(A, THAP, 318, 112); GIA = cat((404, 376, 520, 486), None); LO = cat((508, 422, 582, 532), None); HOM = cat((340, 426, 408, 492), None)
    def mo(m, n=9): h_, w_ = m.shape[:2]; z = np.zeros((h_, w_)); z[n:-n, n:-n] = 255; m = m.copy(); m[..., 3] = nd.gaussian_filter(z, n * .5); return m
    for m, x, y in ((LO, 470, 640), (LO, 1330, 640), (GIA, 640, 690), (GIA, 1130, 690), (HOM, 560, 720), (HOM, 1250, 725), (GIA, 60, 640), (HOM, 170, 668)): dan(A, mo(m), x, y)
    dinh = np.repeat(nd.gaussian_filter(A[:3], (0, 40, 0)).mean(0)[None], TR, 0) + R.normal(size=(TR, WC, 1)) * 1.5; A = np.concatenate([dinh, A], 0)
    A = np.array(Image.fromarray(A.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)).astype(float); q = [np.array(Image.fromarray(z.astype(np.uint8)).resize((round(z.shape[1] * .776), round(z.shape[0] * .776)), Image.LANCZOS)).astype(float) for z in QT]
    tha(A, q, [(60, 480), (190, 520), (290, 610), (110, 640), (600, 610), (690, 560), (820, 620), (760, 665), (1190, 540), (1290, 600), (1140, 660), (1330, 520)], .776); luu(A, 'ban_3.png')

    f = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 28); T = Image.new('RGB', (1714, 1256), (26, 24, 33)); d = ImageDraw.Draw(T)
    for i, (a, t) in enumerate([('anh_goc', 'Ảnh gốc'), ('ban_1', 'Bản 1: đúng như ảnh, quái leo lên hai đầu sân tường'), ('ban_2', 'Bản 2: ngoài cổng lớn là bãi chiến trường đánh quái'), ('ban_3', 'Bản 3: mặt tường dài, hai tháp canh, bỏ trại dưới')]):
        x, y = 10 + (i % 2) * 852, 56 + (i // 2) * 618; T.paste(Image.open(G + a + '.png').convert('RGB').resize((842, 564), Image.LANCZOS), (x, y)); d.text((x + 6, y - 42), t, font=f, fill=(245, 230, 200))
    T.save(G + 'chon_thanh_luy.png')
