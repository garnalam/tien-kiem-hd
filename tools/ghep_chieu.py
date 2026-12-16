"""Xếp 5 chiêu (phím 1-5) đã duyệt vào game. python tools/ghep_chieu.py kim_kiem_nam | kim_kiem
Người: chien_dau/<nv>_kn<n>.png (+_khoi), hàng 0 ngang (nhìn trái), 1 xuống, 2 lên; chân ở (ô ngang / 2, CY).
Giờ khung + cỡ ô + độ lệch chân so với ảnh động duyệt: chien_dau/<nv>_kn.gd (tự tạo).
Hiệu ứng: chien_dau/kn_<tên>.png (nữ: kn_nu_<tên>.png). Khung lấy đúng như tools/gif_chieu_kiem_nam.py, gif_chieu_kiem_nu.py nên trong game giống ảnh động bạn đã duyệt."""
import sys, glob, math; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageOps
from don_ghep import chan
from nhan_vat_kho import luu, khoi
import gif_chieu_kiem_nam as g5, gif_chieu_kiem_nu as gn
BO = {'kim_kiem_nam': g5, 'kim_kiem': gn}
KIM = 'gen_ai/ket_qua/kim/'
# tên tấm: (các khung nguồn, số cột)
HU = {'kn_tia_dai': ([('kim_quang/dai_ngan', range(8)), ('kim_quang/dai_vo', range(4, 99))], 4), 'kn_tia_ngan': ([('kim_quang/ngan_ngan', range(8)), ('kim_quang/ngan_vo', range(4, 99))], 6),
      'kn_mai_nho': ([('mai_hoa/nho_khep', range(8)), ('mai_hoa/nho_rung', range(11))], 8), 'kn_mai_lon': ([('mai_hoa/lon_khep', range(8)), ('mai_hoa/lon_rung', range(13))], 8),
      'kn_kiem_khi': ([('kiem_khi/manh_bay', range(12)), ('kiem_khi/manh_tan', range(1, 9))], 8),
      'kn_set_cam': ([('ngu_kiem/no', range(14))], 7), 'kn_set_vet': ([('ngu_kiem/vet', range(8))], 4),
      'kn_kiem_troi': ([('kiem_troi/dung', range(8)), ('kiem_troi/vo', range(16))], 8), 'kn_vong_set': ([('kiem_troi/song', range(13))], 5), 'kn_ho_dat': ([('kiem_troi/ho_0.png', [0])], 1)}


HU_NU = {'kn_nu_lua_dai': ([('lua_kim/dai_luon', range(8)), ('lua_kim/dai_tan', range(1, 13))], 4), 'kn_nu_lua_ngan': ([('lua_kim/ngan_luon', range(8)), ('lua_kim/ngan_tan', range(1, 13))], 5), 'kn_nu_en': ([('lua_kim/en_bay', range(8))], 4),
         'kn_nu_vong': ('vong', 8), 'kn_nu_bung': ([('mai_vu/bung_a', (1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12))], 4),
         'kn_nu_luoi': ([('trang_doi/luoi_bay', range(3, 11))], 4), 'kn_nu_cheo': ([('trang_doi/x_tan', range(10))], 5),
         'kn_nu_kiem': ([('kiem_bay/bay', (0, 1, 2, 3, 4, 8, 9, 10, 11))], 3), 'kn_nu_trung': ([('kiem_bay/trung_no', range(6))], 6), 'kn_nu_duoi': ('duoi', 1),
         'kn_nu_tran': ([('sen_kiem/tran_mo', range(11, -1, -1))], 4), 'kn_nu_sen': ([('sen_kiem/khep', range(11, 2, -1)), ('sen_kiem/rung', range(8)), ('sen_kiem/vo', [2] + list(range(5, 14)))], 7)}


def vong_nu():      # vòng hoa: 3 x 13 khung mọc dần trong 0,42 giây (ngang, xuống, lên mọc từ ba phía khác nhau) + 12 khung quay
    x = g5.doc(KIM + 'mai_vu/xoay/*.png')[:12]; R = []
    for h in ('east', 'south', 'north'):
        for i in range(13): u = (i + .5) / 13 * .42; R.append(gn.moc_vong(x[int(u * 16 + u * u * 5) % 12], u / .42, gn.MV[h][3]))
    return R + x


def nguon(ten, ng):
    if ng == 'vong': return vong_nu()
    if ng == 'duoi': return [Image.open(KIM + 'trang_doi/bay_3.png').convert('RGBA').crop((gn.VX[0], gn.VY[0], gn.VX[1], gn.VY[1]))]
    fs = []
    for d, ks in ng:
        a = [Image.open(p).convert('RGBA') for p in (sorted(glob.glob(KIM + d + '/*.png')) if not d.endswith('.png') else [KIM + d])]; fs += [a[k] for k in ks if k < len(a)]
    if ten == 'kn_nu_luoi': fs = [f.resize((144, 88), 0) for f in fs]
    if ten == 'kn_nu_kiem': fs = [Image.fromarray(np.roll(np.array(f), 1, 0)).resize((126, 46), 0) for f in fs]
    return fs


def hieu_ung(nv):
    for ten, (ng, cot) in (HU_NU if nv == 'kim_kiem' else HU).items():
        fs = nguon(ten, ng); w, h = fs[0].size; assert all(f.size == (w, h) for f in fs), ten
        T = Image.new('RGBA', (w * cot, h * math.ceil(len(fs) / cot)))
        for i, f in enumerate(fs): T.paste(f, (i % cot * w, i // cot * h))
        luu(T, f'chien_dau/{ten}.png'); print(ten, 'ô', (w, h), 'cột', cot, 'hàng', math.ceil(len(fs) / cot), 'khung', len(fs))


def lam(nv):
    m = BO[nv]; cb = {}; exec(''.join(l for l in open(f'chien_dau/{nv}_combo.gd', encoding='utf8').read().replace('const ', '').replace(':=', '=').splitlines(True) if l.startswith(('COT', 'HANG ', 'HANG='))), cb)
    C = Image.open(f'chien_dau/{nv}_combo.png').convert('RGBA'); o = C.width // cb['COT']; D = []
    for so, (don, ten, _, *nhip) in m.CHIEU.items():
        R = []
        for r, h in enumerate(('east', 'south', 'north')):
            fs = m.doc(f'gen_ai/don_moi/{nv}/{don}/sach/{h}/*.png'); gi = nhip[0](len(fs)) if nhip and nhip[0] else getattr(m, 'NHIP' + so)[h]; assert len(gi) == len(fs)
            cx, cy = getattr(m, 'CH0', {}).get(h) or chan(fs[0]); cy += 8 * (fs[0].height == 256 and h in getattr(m, 'CH0', {}))      # tấm cao 256: thêm 8 hàng phía trên
            if h == 'east': fs = [ImageOps.mirror(f) for f in fs]; cx = fs[0].width - 1 - cx
            # canh chỗ đứng theo khung đầu của đòn J (đã soát trong game)
            J = np.array(C.crop((0, r * 3 * o, o, r * 3 * o + o)).split()[3]) > 127; F = np.array(fs[0].split()[3]) > 127; P = np.zeros((o + 80, o + 80), bool); P[40:-40, 40:-40] = J; tot = (-1,)
            ys, xs = np.nonzero(F)
            for dy in range(-6, 7):
                for dx in range(-26, 27):
                    y, x = ys - cy + 112 + 40 + dy, xs - cx + 75 + 40 + dx; k = (y >= 0) & (y < P.shape[0]) & (x >= 0) & (x < P.shape[1]); s = P[y[k], x[k]].sum()
                    if s > tot[0]: tot = (s, dx, dy)
            print(so, h, 'khớp %.2f' % (tot[0] / max(len(ys), J.sum())), 'lệch', tot[1:]); R.append((fs, cx - tot[1], cy - tot[2], gi, tot[1], tot[2]))
        bb = [(f.getbbox(), cx, cy) for fs, cx, cy, *_ in R for f in fs]
        nua = max(max(cx - b[0], b[2] - cx) for b, cx, cy in bb) + 2; tr = max(cy - b[1] for b, cx, cy in bb) + 2; du = max(b[3] - cy for b, cx, cy in bb) + 2
        W, H = 2 * nua, tr + du; H += H % 2; n = max(len(r[0]) for r in R); cot = 10; mot = math.ceil(n / cot); T = Image.new('RGBA', (W * cot, H * 3 * mot))
        for r, (fs, cx, cy, *_ ) in enumerate(R):
            for i, f in enumerate(fs): T.alpha_composite(_dat(f, W, H, nua - cx, tr - cy), (i % cot * W, (r * mot + i // cot) * H))
        luu(T, f'chien_dau/{nv}_kn{so}.png'); khoi(T, f'chien_dau/{nv}_kn{so}_khoi.png'); print(so, ten, 'ô', (W, H), 'chân', tr, 'tấm', T.size)
        D.append('\t{cot = %d, mot = %d, cao = %d, chan = %d, gio = {trai = %s, xuong = %s, len = %s}, lech = {trai = Vector2(%d, %d), xuong = Vector2(%d, %d), len = Vector2(%d, %d)}},' % (cot, mot, H, tr, *[r[3] for r in R], *[v for i, r in enumerate(R) for v in ((r[4] if i else -r[4]), r[5])]))
    open(f'chien_dau/{nv}_kn.gd', 'w', encoding='utf8', newline='\n').write('extends RefCounted\n## Do tools/ghep_chieu.py tự tạo: khung người của 5 chiêu phím 1-5. mot = một hướng chiếm mấy hàng; chan = hàng điểm ảnh của mặt đất trong ô;\n## lech = chỗ đứng trong game lệch bao nhiêu so với ảnh động duyệt (điểm ảnh, hướng ngang tính theo chiều nhìn).\n\nconst CHIEU := [\n' + '\n'.join(D) + '\n]\n')


def _dat(f, W, H, x, y):
    t = Image.new('RGBA', (W, H)); t.paste(f, (x, y)); n = lambda a: int((np.array(a)[..., 3] > 0).sum()); assert n(t) == n(f), 'bị cắt'; return t


if __name__ == '__main__': hieu_ung(sys.argv[1]); lam(sys.argv[1])
