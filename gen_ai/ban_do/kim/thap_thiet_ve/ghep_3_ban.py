"""Tháp Thiết Vệ: 3 phương án bố cục, cắt ghép từ chính ảnh gốc, không tốn lượt vẽ.  python -X utf8 ghep_3_ban.py   -> ban_1..3.png, chon_thap_thiet_ve.png"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
G = os.path.dirname(os.path.abspath(__file__)) + '/'; DU = G + '../../../../'
O = np.array(Image.open(G + 'anh_goc.png').convert('RGB')).astype(float); H, W = O.shape[:2]; R = np.random.default_rng(15)
def dan(A, m, x, y):
    h, w = m.shape[:2]; x, y = int(x), int(y); X0, Y0, X1, Y1 = max(0, x), max(0, y), min(A.shape[1], x + w), min(A.shape[0], y + h)
    if X1 > X0 and Y1 > Y0: s = m[Y0 - y:Y1 - y, X0 - x:X1 - x]; a = s[..., 3:] / 255; A[Y0:Y1, X0:X1] = A[Y0:Y1, X0:X1] * (1 - a) + s[..., :3] * a
def hinh(p, cw, o, cao, mau=(1, 1, 1), lat=False):                          # hình có sẵn trong game, đặt tạm để thấy vùng quái
    a = Image.open(DU + p).convert('RGBA'); a = a.crop((o * cw, 0, o * cw + cw, min(cw, a.height))); a = a.crop(a.getbbox()); a = a.resize((max(1, round(a.width * cao / a.height)), cao), Image.LANCZOS); a = np.array(a).astype(float); a[..., :3] = (a[..., :3] * np.array(mau)).clip(0, 255); return a[:, ::-1] if lat else a
def tha(A, q, L, k=1.):
    yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]]
    for i, (x, y) in enumerate(L):
        A *= (1 - .42 * np.clip(1.3 - np.hypot((xx - x) / (30 * k), (yy - y) / (10 * k)), 0, 1))[..., None]; m = q[i % len(q)]; dan(A, m, x - m.shape[1] / 2, y - m.shape[0])
def mem(w, h, n): z = np.zeros((h, w)); z[n:-n, n:-n] = 1; return nd.gaussian_filter(z, n * .5)[..., None]
def va(A, x0, y0, x1, y1, n=8):                                             # lát lại nền đá vào chỗ này, giữ độ sáng của viền chung quanh
    S = O[738:786, 350:1190]; w, h = x1 - x0, y1 - y0; T = np.zeros((h, w, 3))
    for y in range(0, h, 46):
        a = int(R.integers(0, 840 - min(w, 840) + 1)); hh = min(46, h - y); p = S[1:1 + hh, a:a + w]; T[y:y + hh, :p.shape[1]] = p
    T = T - nd.gaussian_filter(T, (30, 30, 0)); vien = np.concatenate([A[y0:y1, x0 - 6:x0].reshape(-1, 3), A[y0:y1, x1:x1 + 6].reshape(-1, 3), A[y0 - 6:y0, x0:x1].reshape(-1, 3), A[y1:y1 + 6, x0:x1].reshape(-1, 3)]); T += np.median(vien, 0); m = mem(w, h, n); A[y0:y1, x0:x1] = A[y0:y1, x0:x1] * (1 - m) + T * m
ROM = [hinh('chien_dau/bu_nhin.png', 96, o, 96) for o in (0, 6, 16)] + [hinh('chien_dau/bu_nhin.png', 96, o, 96, lat=True) for o in (0, 6, 16)]
gw = 160
GIAP = lambda c, l=False: hinh('canh/nguoi/linh_tuan.png', gw, 0, c, (.62, .68, .92), l)
def dep_nhan(A): va(A, 216, 352, 450, 626); va(A, 1096, 352, 1336, 626)
def phong(t):
    A = O.copy()
    if t == 2:                                                               # tầng giữ hàng: bỏ hình nhân rơm, giáp sắt đứng thành hàng
        dep_nhan(A)
        for x0, x1 in ((230, 440), (1110, 1320)): tha(A, [GIAP(92, x0 > 700)], [(x, y) for y in (430, 520, 610) for x in np.linspace(x0 + 20, x1 - 20, 4)])
    elif t == 3:                                                             # tầng cuối: phòng trống, một bộ giáp lớn ngồi giữ sàn
        dep_nhan(A); p = A[420:560, 860:1000].copy(); m = mem(140, 140, 10); A[425:565, 706:846] = A[425:565, 706:846] * (1 - m) + p * m; tha(A, [GIAP(210)], [(770, 560)], 2.6)
    return A
def luu(A, t): Image.fromarray(A.clip(0, 255).astype(np.uint8)).save(G + t); print(t)
if __name__ == '__main__':
    F = lambda n: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', n)
    # ---- Bản 1: đúng như ảnh, hình nhân hai bên sống dậy ----
    A = O.copy(); tha(A, ROM, [(560, 470), (620, 610), (540, 690), (960, 460), (1010, 590), (930, 680)]); luu(A, 'ban_1.png')
    # ---- Bản 2: ba tầng, mỗi tầng một phòng ----
    T = Image.new('RGB', (W, H), (12, 12, 18)); w, h = 756, 504
    P = [Image.fromarray(phong(t).clip(0, 255).astype(np.uint8)).resize((w, h), Image.LANCZOS) for t in (1, 2, 3)]
    a = np.array(P[0]).astype(float); tha(a, [q[::2, ::2] for q in ROM], [(290, 240), (300, 320), (470, 230), (480, 315)], .5); P[0] = Image.fromarray(a.clip(0, 255).astype(np.uint8)); C = [(390, 516), (780, 4), (0, 4)]
    d = ImageDraw.Draw(T); [T.paste(p, c) for p, c in zip(P, C)]
    def mt(p):                                                               # mũi tên lối lên thang
        d.line(p, fill=(20, 14, 6), width=16, joint='curve'); d.line(p, fill=(255, 206, 92), width=9, joint='curve'); (x0, y0), (x1, y1) = p[-2:]; L = np.hypot(x1 - x0, y1 - y0); u = np.array((x1 - x0, y1 - y0)) / L; n = np.array((-u[1], u[0])); e = np.array((x1, y1)) + u * 18; d.polygon([tuple(e), tuple(np.array((x1, y1)) - u * 6 + n * 17), tuple(np.array((x1, y1)) - u * 6 - n * 17)], fill=(255, 206, 92), outline=(20, 14, 6))
    mt([(872, 540), (872, 512), (1140, 512)]); mt([(1262, 14), (768, 14), (768, 512), (416, 512)])
    for (x, y), t in zip(C, ('Tầng 1: hình nhân rơm', 'Tầng 2: giữ hàng', 'Tầng 3: giáp lớn giữ sàn')): d.text((x + 14, y + 10), t, font=F(30), fill=(255, 236, 190), stroke_width=4, stroke_fill=(14, 10, 16))
    T.save(G + 'ban_2.png'); A2 = T
    # ---- Bản 3: một sảnh rộng gấp bốn, bốn sàn tập ----
    trong = O.copy(); p = trong[420:560, 860:1000].copy(); m = mem(140, 140, 10); trong[425:565, 706:846] = trong[425:565, 706:846] * (1 - m) + p * m
    def hang(S, tren=False):                                                 # nối ngang: nửa trái tới hết sàn gỗ, thêm một sàn gỗ nữa, nửa phải
        g = S[:, 455:1095].copy()
        if tren:                                                             # tường bắc: đoạn thêm chỉ có cửa sổ, giá thương, cờ, không có bục và thang thứ hai
            k = S[:350, 620:860]; g[:350, :240] = k; g[:350, 240:480] = k[:, ::-1]; g[:350, 480:640] = k[:, :160]
        return np.concatenate([S[:, :1095], g, S[:, 1095:]], 1)
    day = O.copy(); day2 = hang(day); k = O[735:, 340:600]; k = np.concatenate([k, k[:, ::-1], k], 1); day2[735:, 1095:1735] = k[:, :640]
    kh = trong[345:735].copy(); tmp = trong.copy(); va(tmp, 194, 650, 336, 735 + 60); va(tmp, 1200, 650, 1342, 735 + 60); kh = tmp[345:735]
    B = np.concatenate([hang(trong, True)[:345], hang(kh), hang(np.where(np.arange(W)[None, :, None] < 1536, trong, O))[345:735], day2[735:]], 0); nh = B.shape[1] * H // W
    tha(B, [O[430:550, 715:815]][:0] + ROM, [(560, 480), (700, 560), (860, 470), (930, 620), (1220, 480), (1330, 610), (1480, 500), (1600, 600), (560, 1010), (640, 860), (780, 1020), (900, 850), (1230, 860), (1340, 990), (1500, 880), (1620, 1010)])
    x0, y0 = 1000, 1110; nv = O[436:546, 716:824].copy(); q = mem(108, 110, 12); B[y0:y0 + 110, x0 - 60:x0 + 48] = B[y0:y0 + 110, x0 - 60:x0 + 48] * (1 - q) + nv * q
    B = np.concatenate([np.full(((nh - B.shape[0]) // 2, B.shape[1], 3), 12.), B, np.full((nh - B.shape[0] - (nh - B.shape[0]) // 2, B.shape[1], 3), 12.)], 0) if nh > B.shape[0] else B
    A = np.array(Image.fromarray(B.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)).astype(float); luu(A, 'ban_3.png')
    f = F(28); T = Image.new('RGB', (1714, 1256), (26, 24, 33)); d = ImageDraw.Draw(T)
    for i, (a, t) in enumerate([('anh_goc', 'Ảnh gốc'), ('ban_1', 'Bản 1: đúng như ảnh, một phòng, hình nhân sống dậy'), ('ban_2', 'Bản 2: tháp ba tầng, mỗi tầng một thử thách'), ('ban_3', 'Bản 3: một sảnh lớn, bốn sàn tập, đánh đông')]):
        x, y = 10 + (i % 2) * 852, 56 + (i // 2) * 618; T.paste(Image.open(G + a + '.png').convert('RGB').resize((842, 564), Image.LANCZOS), (x, y)); d.text((x + 6, y - 42), t, font=f, fill=(245, 230, 200))
    T.save(G + 'chon_thap_thiet_ve.png')
