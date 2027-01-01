"""Từ một bộ đồ đã vẽ đủ khung: tách áo choàng thành lớp riêng, đổi chất liệu từng phần (thép, viền, vải, áo choàng). Chỉ cắt và đổi màu, không vẽ.
   python tools/tach_lop_ao.py soi <ảnh>"""
import glob, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
K3 = np.ones((3, 3)); GOC = 'gen_ai/don_moi/tho_riu/kn1_trong_son2/lan30/east/*.png'; GIAP = 'gen_ai/trang_bi/thay_ao/son_nhac_7/lan30/*.png'
def doc(f): return [np.array(Image.open(p).convert('RGBA')) for p in sorted(glob.glob(f))]
def kenh(q): return [q[..., i].astype(int) for i in range(3)] + [q[..., 3] > 128]
def cam(q): r, g, b, co = kenh(q); return co & (r > 80) & (r - g > 48) & (g - b > 6) & (g < .56 * r)      # vải áo choàng, cả nếp tối
def manh(m, n): lb, k = nd.label(m, K3); s = np.bincount(lb.ravel()); s[0] = 0; return s[lb] >= n


def choang(q):      # mặt nạ áo choàng của một khung: vải cam + lót đỏ tối phía sau người + viền tối bao quanh
    r, g, b, co = kenh(q); yy = np.mgrid[:q.shape[0], :q.shape[1]][0]; y0 = np.nonzero(co.any(1))[0][0]; duoi = yy > y0 + 30; da = co & (r > 150) & (b > 74)
    c = cam(q); lot = co & duoi & (r > 60) & (r - g > 36) & (g < .42 * r) & (np.abs(g - b) < 24); lot = lot & nd.binary_dilation(nd.binary_opening(lot, np.ones((3, 3))), K3)      # lót phải là mảng dày, đai lưng mảnh thì chừa lại
    m = c | lot; lb, n = nd.label(nd.binary_dilation(m, K3), K3); hat = nd.binary_opening(c & (r > 130), np.ones((2, 2))); s = np.bincount(lb[hat], minlength=n + 1); s[0] = 0; dat = np.bincount(lb[lot], minlength=n + 1); m &= (s[lb] >= 8) | (dat[lb] >= 7); lon = manh(m, 14) | (lot & m); m &= nd.binary_dilation(lon, K3)
    toi = co & ~m & (q[..., :3].max(-1) < 84); day = nd.binary_dilation(nd.binary_opening(toi, np.ones((3, 3))), K3) & toi; than = manh(co & ~m & ~toi, 4) | day; xa = ~nd.binary_dilation(than, K3); v = m.copy(); gan = nd.binary_dilation(m, K3, 2) & ~nd.binary_dilation(da, K3, 2)
    for _ in range(3): v |= toi & xa & gan & nd.binary_dilation(v, K3)
    con = co & ~v; lb, n = nd.label(con, K3); s = np.bincount(lb.ravel()); s[0] = 0; v |= con & (lb != s.argmax()) & (s[lb] < 40); return v


def bo_choang(q):      # bỏ áo choàng; chấm đỏ sót ở mép thành viền tối của thân
    c = choang(q); a = q.copy(); a[c] = 0; r, g, b, co = kenh(a); yy = np.mgrid[:q.shape[0], :q.shape[1]][0]; y0 = np.nonzero(q[..., 3].any(1))[0][0]
    sot = co & nd.binary_dilation(c, K3, 4) & (yy <= y0 + 32) & (r > 80) & (r - g > 40) & (b < g) & (g < .5 * r); a[sot] = 0; r, g, b, co = kenh(a)
    mep = co & nd.binary_dilation(~co, K3) & nd.binary_dilation(c, K3, 2) & (yy > y0 + 26) & ~((r > 150) & (b > 74)); a[mep, :3] = (a[mep, :3] * .3).astype(np.uint8); lb, n = nd.label(a[..., 3] > 128, K3); s = np.bincount(lb.ravel()); s[0] = 0; a[(s[lb] < 40)] = 0; return a


def nhuom(q, m, d):      # đổi chất liệu: giữ sáng tối, thay dải màu d = [(độ sáng, (r, g, b)), ...]
    l = q[..., :3] @ np.array([.3, .59, .11]); x = [t for t, _ in d]
    for i in range(3): q[..., i] = np.where(m, np.interp(l, x, [k[i] for _, k in d]), q[..., i]).astype(np.uint8)


def phan(q, c):      # thép, viền vàng, vải tối (chỉ dưới đầu, bỏ da và tóc)
    r, g, b, co = kenh(q); yy = np.mgrid[:q.shape[0], :q.shape[1]][0]; y0 = np.nonzero(co.any(1))[0][0]; hop = q[..., :3].max(-1).astype(int) - q[..., :3].min(-1)
    tay_ = manh(co & (yy <= y0 + 26) & (yy > y0 + 12) & (hop <= 26) & (r > 52) & (r < 150), 7); tay_ = nd.binary_dilation(tay_, K3, 2) & (yy > y0 + 12); d = co & ~c & ((yy > y0 + 26) | tay_); da = d & (r > 120) & (b > .40 * r) & (r - b > 40); toc = d & (r - g > 24) & (b >= g - 4) & (r < 150)
    vien = d & ~da & (r > 96) & (r - b > 46) & (g > .5 * r) & (b < .45 * r); thep = d & ~da & ~toc & ~vien & (hop <= 26) & (r + g + b > 105); vai = d & ~da & ~toc & ~vien & ~thep & (r + g + b > 60); return thep, vien, vai


BO = {'bac': dict(thep=[(30, (40, 52, 84)), (60, (104, 124, 160)), (90, (176, 194, 220)), (130, (244, 248, 255))], vien=[(40, (96, 64, 24)), (120, (214, 160, 60)), (190, (255, 226, 130))], vai=[(15, (16, 18, 40)), (60, (52, 62, 112))], choang=[(20, (10, 14, 44)), (60, (28, 48, 128)), (100, (56, 96, 200)), (130, (96, 144, 236))]),
      'do': dict(thep=[(30, (60, 8, 16)), (60, (136, 22, 30)), (90, (190, 44, 44)), (130, (240, 110, 84))], vien=[(40, (110, 70, 20)), (120, (230, 176, 64)), (190, (255, 236, 150))], vai=[(15, (18, 12, 14)), (60, (62, 40, 42))], choang=[(20, (20, 16, 20)), (60, (60, 52, 60)), (100, (110, 100, 108)), (130, (150, 140, 146))])}


def mac(q, bo=None, co_choang=True):
    c = choang(q); a = q.copy() if co_choang else bo_choang(q)
    if bo:
        t, v, z = phan(q, c); B = BO[bo]; song = a[..., 3] > 128; nhuom(a, t & song, B['thep']); nhuom(a, v & song, B['vien']); nhuom(a, z & song, B['vai'])
        if co_choang: r, g, b, co = kenh(q); nhuom(a, c & (r > 58), B['choang'])
    return a


def ghep_choang(than, giap, bo=None):      # lấy riêng áo choàng của bộ giáp, đặt sau lưng một bộ áo khác
    c = choang(giap); k = giap.copy(); 
    if bo: r = giap[..., 0]; nhuom(k, c & (r > 58), BO[bo]['choang'])
    k[~c] = 0; h = Image.fromarray(k); h.alpha_composite(Image.fromarray(than)); return np.array(h)


def soi2(ra):
    L = doc(GIAP); G = doc(GOC); I = [0, 6, 17, 22, 26, 34, 42, 47, 52, 58, 66, 71, 78]; W = Image.new('RGB', (13 * 190, 5 * 200), (64, 78, 60))
    for j, i in enumerate(I):
        for k, z in enumerate((L[i], mac(L[i], None, False), mac(L[i], 'bac'), mac(L[i], 'do', False), ghep_choang(G[i], L[i]))): im = Image.fromarray(z).crop((36, 38, 131, 138)).resize((190, 200), 0); W.paste(im, (j * 190, k * 200), im)
    W.save(ra)


def soi(ra, chon=None):
    L = doc(GIAP); I = [int(x) for x in chon.split(',')] if chon else range(84); W = Image.new('RGB', (14 * 180, (2 if chon else 12) * 180), (64, 78, 60))
    for j, i in enumerate(I):
        q = L[i]; c = choang(q); a = q.copy(); a[c] = 0; b = q.copy(); b[~c] = 0
        for k, z in enumerate((a, b)): im = Image.fromarray(z).crop((40, 40, 130, 130)).resize((180, 180), 0); W.paste(im, (j % 14 * 180, (j // 14 * 2 + k) * 180), im)
    W.save(ra)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
