"""Khoá hình phi tiêu (Hỏa tiêu nữ) trong đòn AI vẽ: giữ chuyển động của AI, thay phi tiêu AI (hay méo, phình, thành chữ X)
   bằng đúng hình phi tiêu gốc.

   Phi tiêu là vật phẳng: nhìn nghiêng thì chỉ là hình gốc bị ép dẹt theo một hướng (phép biến đổi affine). Với mỗi khung:
     1. tìm khối vàng lớn = phi tiêu AI vẽ;
     2. đo tâm, hướng dẹt và độ dẹt của khối đó (mô-men bậc 2), làm mượt qua các khung;
     3. vẽ hình gốc ĐÚNG CỠ GỐC, quay/ép dẹt theo đó, chọn góc xoay khớp khối AI nhất;
     4. chỉ vẽ lên chỗ trống hoặc chỗ phi tiêu AI cũ -> tay/thân AI vẽ phía trước vẫn che phi tiêu;
     5. điểm vàng AI còn thừa: sát chỗ trống thì xoá, nằm trong thân thì lấy màu thân bên cạnh.
   python tools/khoa_tieu4.py <đòn> [hướng:lần ...]     vd: j1r east:1 south:2 north:1  -> <đòn>/lan8/<hướng>
   Khung không có phi tiêu (đã ném) để nguyên. Khung bỏ (chớp lửa...) đặt ở BO của don_gen như mọi đòn."""
import json
import os
import shutil
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen_ai', 'don_moi', 'hoa_tieu4') + '/'
LAN = 8
TO = 4                       # vẽ ở 4x rồi thu lại -> nét gọn
NHO = 30                     # khối vàng nhỏ hơn thế là viền áo, không phải phi tiêu


def vang(x):
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    return (x[..., 3] > 0) & (r >= 150) & (g >= r * 0.62) & (b <= g * 0.75) & (r - b >= 70)


def khoi(x):
    """Mặt nạ phi tiêu AI: các khối vàng >= NHO điểm (nối 8 hướng, nới 1 điểm để gộp các cánh rời)."""
    m = vang(x); lb, n = ndimage.label(ndimage.binary_closing(m, np.ones((3, 3))), np.ones((3, 3)))
    if not n: return m & False
    sz = ndimage.sum(m, lb, range(1, n + 1)); giu = np.nonzero(sz >= NHO)[0] + 1
    return m & np.isin(lb, giu)


def mau():
    """Hình phi tiêu gốc (nhìn thẳng), tâm = viên ngọc đỏ ~ tâm khối."""
    t = Image.open(D + 'tieu_north.png').convert('RGBA'); a = np.array(t)[..., 3] > 0
    ys, xs = np.nonzero(a); return t, (xs.mean(), ys.mean()), float(((xs - xs.mean()) ** 2 + (ys - ys.mean()) ** 2).mean() / 2)


def ve(t, c0, cx, cy, phi, r, th, W, H):
    """Vẽ phi tiêu: quay th (độ) quanh tâm, ép dẹt hệ số r theo hướng phi (độ), đặt tâm ở (cx, cy). Trả RGBA W x H."""
    big = t.resize((t.width * TO, t.height * TO), Image.NEAREST)
    a, b = np.radians(th), np.radians(phi)
    R = lambda q: np.array([[np.cos(q), -np.sin(q)], [np.sin(q), np.cos(q)]])
    M = R(b) @ np.diag([1, r]) @ R(-b) @ R(a)          # điểm nguồn (quanh tâm) -> điểm đích (quanh tâm)
    Mi = np.linalg.inv(M)
    # PIL affine: với điểm đích (X, Y) lấy điểm nguồn = Mi @ ((X, Y) - c_dich) + c_nguon, ở toạ độ 4x
    cd = np.array([cx * TO + TO / 2, cy * TO + TO / 2]); cn = np.array([c0[0] * TO + TO / 2, c0[1] * TO + TO / 2])
    off = cn - Mi @ cd
    out = big.transform((W * TO, H * TO), Image.AFFINE, (Mi[0, 0], Mi[0, 1], off[0], Mi[1, 0], Mi[1, 1], off[1]), Image.NEAREST)
    return np.array(out)[TO // 2::TO, TO // 2::TO].astype(int)


def do(m, s0):
    """Tâm, hướng trục dài (độ), độ dẹt của khối AI."""
    ys, xs = np.nonzero(m); cx, cy = xs.mean(), ys.mean()
    C = np.cov(np.vstack([xs - cx, ys - cy])); w, v = np.linalg.eigh(C)
    r = float(np.clip(np.sqrt(max(w[0], 1e-6) / max(w[1], 1e-6)), 0.22, 1.0))
    phi = float(np.degrees(np.arctan2(v[1, 0], v[0, 0])))         # hướng trục NGẮN (ép dẹt theo hướng này)
    return cx, cy, phi, r


def muot(xs, k=(0.25, 0.5, 0.25)):
    xs = np.array(xs, float); o = xs.copy()
    for i in range(1, len(xs) - 1): o[i] = k[0] * xs[i - 1] + k[1] * xs[i] + k[2] * xs[i + 1]
    return o


def lam(don, chon):
    t, c0, s0 = mau()
    for h, lan in chon.items():
        vao = f'{D}{don}/lan{lan}/{h}'; ra = f'{D}{don}/lan{LAN}/{h}'
        shutil.rmtree(ra, ignore_errors=True); os.makedirs(ra)
        fs = sorted(f for f in os.listdir(vao) if f.endswith('.png'))
        X = [np.array(Image.open(f'{vao}/{f}').convert('RGBA')).astype(int) for f in fs]
        M = [khoi(x) for x in X]; co = [m.sum() >= 60 for m in M]
        so = [do(m, s0) if c else None for m, c in zip(M, co)]
        # làm mượt tâm/độ dẹt qua các khung liên tiếp có phi tiêu (hướng dẹt làm mượt theo vector 2*phi)
        idx = [i for i, c in enumerate(co) if c]
        if idx:
            cx = muot([so[i][0] for i in idx]); cy = muot([so[i][1] for i in idx]); r = muot([so[i][3] for i in idx])
            u = muot([np.cos(np.radians(2 * so[i][2])) for i in idx]); w = muot([np.sin(np.radians(2 * so[i][2])) for i in idx])
            for k, i in enumerate(idx): so[i] = (cx[k], cy[k], float(np.degrees(np.arctan2(w[k], u[k])) / 2), r[k])
        th0 = None
        for i, (x, m) in enumerate(zip(X, M)):
            if co[i]:
                cx, cy, phi, r = so[i]; H, W = x.shape[:2]
                tot = None
                for th in range(0, 90, 6):                    # 4 cánh -> 90 độ là đủ vòng
                    s = ve(t, c0, cx, cy, phi, r, th, W, H); a = s[..., 3] > 0
                    diem = (a & m).sum() / max((a | m).sum(), 1) - (0.004 * min(abs(th - th0), 90 - abs(th - th0)) if th0 is not None else 0)
                    if tot is None or diem > tot[0]: tot = (diem, th, s)
                th0 = tot[1]; s = tot[2]; a = s[..., 3] > 0
                y = x.copy()
                cho = a & ((x[..., 3] == 0) | m)                 # chỉ vẽ lên chỗ trống / phi tiêu AI cũ
                y[cho] = s[cho]
                thua = m & ~a                                     # vàng AI thừa ngoài phi tiêu mới
                than = (x[..., 3] > 0) & ~m
                gan_trong = ndimage.binary_dilation(x[..., 3] == 0, np.ones((3, 3)))
                y[thua & gan_trong] = 0
                con = thua & ~gan_trong
                if con.any():                                     # lỗ trong thân: lấy màu điểm thân gần nhất
                    _, (iy, ix) = ndimage.distance_transform_edt(~than, return_indices=True)
                    y[con] = x[iy[con], ix[con]]
                # mảnh vàng rời còn sót -> giữ khối lớn nhất của người + phi tiêu
                lb, n = ndimage.label(y[..., 3] > 0, np.ones((3, 3)))
                if n > 1:
                    sz = ndimage.sum(y[..., 3] > 0, lb, range(1, n + 1)); y[(lb > 0) & (sz[lb - 1] < 12)] = 0
                X[i] = y
            Image.fromarray(X[i].astype(np.uint8)).save(f'{ra}/{fs[i]}')
        print(don, h, 'lan', lan, '-> lan', LAN, 'khung co phi tieu:', idx, flush=True)
    v_p = f'{D}{don}/viec.json'; v = json.load(open(v_p))
    for h in chon: v['chon'][h] = LAN
    v.setdefault('nguon8', {}).update(chon); json.dump(v, open(v_p, 'w'), indent=1)


if __name__ == '__main__':
    lam(sys.argv[1], {a.split(':')[0]: int(a.split(':')[1]) for a in sys.argv[2:]})
