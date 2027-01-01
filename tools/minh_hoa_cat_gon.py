"""Minh họa cắt gọn bộ động tác giáo nam: cùng hiệu ứng đã duyệt, người lấy từ đòn đánh thường (kim_giao_combo.png) thay cho hoạt cảnh riêng của chiêu.
python tools/minh_hoa_cat_gon.py <1|4> [nhịp,nhịp ảnh soi]    ra gen_ai/trang_bi/minh_hoa/chieu<n>.gif: trên hiện tại, dưới sau khi cắt gọn"""
import os, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import gif_giao_nam_b3 as g
nu = g.nu; goc_nguoi = g.nguoi; O = 150; _c = [None]; _l = [None]
def o_combo(h, k):      # một khung đòn đánh thường, quay mặt sang phải, đặt chân đúng chỗ như khung gốc
    if _c[0] is None: _c[0] = Image.open('chien_dau/kim_giao_combo.png').convert('RGBA')
    f = lambda h, k: _c[0].crop((k * O, h * O, k * O + O, h * O + O)).transpose(Image.FLIP_LEFT_RIGHT)
    if _l[0] is None: a, b = goc_nguoi('g1', 0).getbbox(), f(0, 0).getbbox(); _l[0] = (round((a[0] + a[2] - b[0] - b[2]) / 2), a[3] - b[3]); print('lệch', a, b, _l[0]) if os.environ.get('XEM') else 0
    W = Image.new('RGBA', goc_nguoi('g1', 0).size); W.paste(f(h, k), _l[0]); return W
def rai(k, moc):      # moc: [(khung gốc từ, khung đòn thường)], lấy khung đòn thường của mốc gần nhất phía trước
    return [v for a, v in moc if k >= a][-1]
DOI = {'g1': [(0, (0, 0)), (1, (0, 1)), (2, (0, 2)), (3, (0, 3)), (6, (0, 2)), (8, (0, 1))],
       'g2': [(0, (0, 2)), (2, (0, 3)), (3, (0, 4)), (4, (0, 5)), (5, (0, 6)), (6, (0, 7)), (8, (0, 8)), (10, (0, 9)), (12, (0, 10)), (14, (0, 11)), (16, (0, 12)), (18, (0, 9)), (19, (0, 10))],
       'g3': [(0, (0, 5)), (3, (0, 3)), (5, (0, 2)), (7, (0, 1))], 'g4': [(0, (0, 0))],
       'm1': [(0, (2, 0)), (3, (2, 1)), (7, (2, 1)), (9, (2, 2))],
       'm2': [(0, (2, 1)), (1, (2, 2))],
       'm3': [(0, (2, 2)), (2, (2, 3)), (5, (2, 4)), (8, (2, 5)), (11, (2, 6))],
       'm4': [(0, (2, 7)), (1, (2, 8)), (3, (2, 9)), (5, (2, 10)), (8, (2, 11)), (11, (2, 12)), (14, (2, 13)), (17, (2, 14))],
       'm5': [(0, (2, 15)), (3, (2, 15)), (5, (2, 16)), (8, (2, 0))]}
def nguoi_gon(c, k): return o_combo(*rai(k, DOI[c])) if c in DOI else goc_nguoi(c, k)
goc_kiem = g.kiem
def kiem_gon(c, k):      # mũi thương của khung đòn thường, để hiệu ứng bám đúng mũi (chỗ cầm = mũi lùi lại 56 điểm theo hướng thương)
    if c not in DOI: return goc_kiem(c, k)
    h, j = rai(k, DOI[c]); im = o_combo(h, j); A = np.array(im)
    if (h, j) in ((2, 1), (2, 2)): x, y, gg = _l[0][0] + 89, _l[0][1] + 30, 0
    else: xs = np.flatnonzero((A[..., 3] > 60).any(0)); x = xs[-1]; y = np.flatnonzero(A[:, x, 3] > 60).mean(); gg = 90
    r = np.radians(gg); return x - 56 * np.sin(r), y + 56 * np.cos(r), gg
def ve(a):
    so, k, gon = a; nu.nguoi = g.nguoi = nguoi_gon if gon else goc_nguoi; nu.kiem = g.kiem = kiem_gon if gon else goc_kiem; return nu.khung((so, k))
def chu(co): return ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', co)
def ghep(so, a, b):
    W, H = a.size; T = 46; P = Image.new('RGB', (W, 2 * (H + T)), (28, 32, 40)); d = ImageDraw.Draw(P)
    for y, im, ten, mau in ((0, a, f'HIỆN TẠI: chiêu {so} có hoạt cảnh riêng', (255, 196, 110)), (H + T, b, f'SAU NÀY: chiêu {so} dùng lại động tác đánh thường, hiệu ứng giữ nguyên', (140, 224, 160))):
        d.text((14, y + 8), ten, font=chu(22), fill=mau); P.paste(im, (0, y + T))
    return P
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    so = int(sys.argv[1]); s1 = so + 10; n = int(g.Bai(s1).het / nu.DT); soi = len(sys.argv) > 2; K = [int(v) for v in sys.argv[2].split(',')] if soi else list(range(0, n, 2))
    with ProcessPoolExecutor(int(os.environ.get('NHAN', 2))) as ex: A = list(ex.map(ve, [(s1, k, 0) for k in K], chunksize=4)); B = list(ex.map(ve, [(s1, k, 1) for k in K], chunksize=4))
    F = [ghep(so, a, b) for a, b in zip(A, B)]
    if soi:
        V = Image.new('RGB', (4 * 480, -(-len(F) // 4) * 556))
        for j, f in enumerate(F): V.paste(f.resize((480, 556), Image.LANCZOS), (j % 4 * 480, j // 4 * 556)); ImageDraw.Draw(V).text((j % 4 * 480 + 4, j // 4 * 556 + 36), str(K[j]), fill='red')
        V.save(sys.argv[3])
    else:
        m = Image.new('RGB', (F[0].width, F[0].height * 6)); [m.paste(F[int(i * (len(F) - 1) / 5)], (0, i * F[0].height)) for i in range(6)]
        pal = m.quantize(255, kmeans=1); Q = [f.quantize(palette=pal, dither=0) for f in F]
        Q[0].save(f'gen_ai/trang_bi/minh_hoa/chieu{so}.gif', save_all=True, append_images=Q[1:], duration=[60] * (len(Q) - 1) + [900], loop=0, optimize=False); print(so, len(Q), 'khung', os.path.getsize(f'gen_ai/trang_bi/minh_hoa/chieu{so}.gif') // 1024, 'KB')
