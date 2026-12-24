"""Xếp 5 chiêu (phím 1-5) đã duyệt vào game. python tools/ghep_chieu.py kim_kiem_nam | kim_kiem | kim_giao | kim_giao_nu | moc_cung | moc_cung_nu | moc_gay_nam | moc_gay | thuy_truong | thuy_truong_nu | thuy_quat_nam | thuy_quat | hoa_dai_dao | hoa_dai_dao_nu
Người: chien_dau/<nv>_kn<n>.png (+_khoi), hàng 0 ngang (nhìn trái), 1 xuống, 2 lên; chân ở (ô ngang / 2, CY).
Giờ khung + cỡ ô + độ lệch chân so với ảnh động duyệt: chien_dau/<nv>_kn.gd (tự tạo).
Hiệu ứng: chien_dau/kn_<tên>.png (kiếm nữ: kn_nu_, giáo nam: kn_gn_, giáo nữ: kn_gu_, cung nam: kn_cn_, cung nữ: kn_cu_). Khung lấy đúng như tools/gif_chieu_kiem_nam.py, gif_chieu_kiem_nu.py nên trong game giống ảnh động bạn đã duyệt."""
import sys, glob, math; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageOps
from don_ghep import chan
from nhan_vat_kho import luu, khoi
import gif_chieu_kiem_nam as g5, gif_chieu_kiem_nu as gn, gif_chieu_giao_nam as gg, gif_chieu_giao_nu as gu, gif_chieu_cung_nam as gc, gif_chieu_cung_nu as gw, gif_chieu_con_nam as gm, gif_chieu_con_nu as gcn, gif_chieu_truong_nam as gtn, gif_chieu_truong_nu as gtu, gif_chieu_quat_nam as gqn, gif_chieu_quat_nu as gqu, gif_chieu_dao_nam as gdn, gif_chieu_dao_nu as gdu, rong_uon
BO = {'kim_kiem_nam': g5, 'kim_kiem': gn, 'kim_giao': gg, 'kim_giao_nu': gu, 'moc_cung': gc, 'moc_cung_nu': gw, 'moc_gay_nam': gm, 'moc_gay': gcn, 'thuy_truong': gtn, 'thuy_truong_nu': gtu, 'thuy_quat_nam': gqn, 'thuy_quat': gqu, 'hoa_dai_dao': gdn, 'hoa_dai_dao_nu': gdu}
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

_n = range(7, -1, -1)      # ảnh khép lại chạy ngược = mở ra
HU_GN = {'kn_gn_vn': ([('xuyen_van/ngang_khep', _n), ('xuyen_van/ngang_tan', range(5, 14))], 6), 'kn_gn_vd': ([('xuyen_van/doc_khep', _n), ('xuyen_van/doc_tan', range(4, 12))], 4), 'kn_gn_mui': ([('xuyen_van/mui_bay', range(8)), ('xuyen_van/mui_tan', range(1, 11))], 6),
         **{'kn_gn_t' + n: ([(f'thuong_lam/{n}_thut', range(9)), (f'thuong_lam/{n}_vo', range(17))], 9) for n in 'abc'}, 'kn_gn_nut': ([('thuong_lam/nut_mo', range(9)), ('thuong_lam/nut_tan', (0, 1, 4, 7, 8))], 5),
         'kn_gn_lao': ([('giao_bay/giao.png', [0])], 1), 'kn_gn_xoay': ([('giao_bay/x1', range(1, 10))], 3), 'kn_gn_gio': ([('giao_bay/gio_mo', _n), ('giao_bay/gio_quay', range(12)), ('giao_bay/gio_tan', range(1, 11))], 6), 'kn_gn_vet': ([('giao_bay/vet_bay', range(8)), ('giao_bay/vet_tan', range(1, 11))], 6),
         'kn_gn_sao': ([('thien_truy/sao_bay', range(3)), ('thien_truy/sao_tan', range(1, 10))], 6), 'kn_gn_vong': ([('thien_truy/vong_mo', _n), ('thien_truy/vong_quay', range(12))], 5), 'kn_gn_no': ([('thien_truy/no_mo', _n), ('thien_truy/no_tan', range(1, 13))], 5),
         'kn_gn_may': ([('kim_long/may_mo', _n), ('kim_long/may_quay', range(12)), ('kim_long/may_tan', range(1, 12))], 8), 'kn_gn_bung': ([('kim_long/bung_mo', range(4, -1, -1)), ('kim_long/bung_tan', range(1, 9))], 5), 'kn_gn_vay': ([('kim_long/vay_roi', range(17))], 6), 'kn_gn_rong': ('rong', 2)}

# giáo nữ: tên tấm: ([(thư mục, khung, cỡ)], số cột)
_U, _R, _N, _P = 'long_cong/', 'ung_bac/', 'lac_nhan/', 'kim_phuong/'
HU_GU = {'kn_gu_canh_b': ([('canh_hac/ben_mo', _n, .8), ('canh_hac/ben_dap', (1, 2), .8), ('canh_hac/ben_tan', range(5, 11), .8)], 8), 'kn_gu_canh_t': ([('canh_hac/truoc_mo', _n, .8), ('canh_hac/truoc_dap', (1, 2, 3), .8), ('canh_hac/truoc_tan2', range(3, 15), .8)], 8), 'kn_gu_vong1': ([('canh_hac/vong_mo', (7, 6, 5, 4)), ('canh_hac/vong_tan', range(11))], 5),
         **{'kn_gu_duoi_' + e: ([(_U + n + '_khep', _n, .8), (_U + n + '_rung', range(8), .8), (_U + n + '_ban', b, .8)], 5) for e, n, b in (('b', 'ben', (7, 8, 9)), ('t', 'quat', (6, 7, 8)))}, 'kn_gu_long': ([(_U + 'mui3_bay', range(8))], 4), 'kn_gu_cham': ([(_U + 'cham2_tan', range(10))], 5),
         **{'kn_gu_ung_' + e: ([(_R + n + '_bay', range(6)), (_R + n + '_tan', range(9))], 5) for e, n in (('b', 'ngang'), ('x', 'xuong'), ('l', 'len'))}, 'kn_gu_cao': ([(_R + 'cao_tan', (0, 4, 5, 6, 7, 8))], 3), 'kn_gu_dau': ([(_R + 'dau_cat2', range(12, -1, -1), .8), (_R + 'dau_tan', range(2, 9), .8)], 5),
         **{'kn_gu_nhan_' + e: ([(_N + n + '_bay', range(6), .75)], 6) for e, n in (('b', 'ngang'), ('x', 'truoc'), ('l', 'sau'))}, **{'kn_gu_bien_' + e: ([(_N + n + '_bien', range(1, k), .8)], 4) for e, n, k in (('b', 'ngang', 7), ('x', 'truoc', 8), ('l', 'sau', 6))},
         'kn_gu_cam': ([(_N + 'canh_rung', range(8)), (_N + 'canh_tan', range(1, 13))], 5), 'kn_gu_dat': ([(_N + 'vong_tan', range(9), .85)], 3), 'kn_gu_no': ([(_N + 'no_tan3', range(13))], 5),
         'kn_gu_ph_b': ([(_P + 'ngang_tu', (13, 12, 11, 10, 9, 5, 4, 3, 2, 1), .8), (_P + 'ngang_bay', range(16), .8), (_P + 'ngang_luot', range(1, 17), .8)], 7),
         'kn_gu_ph_x': ([(_P + 'truoc_tu', (15, 14, 13, 12, 11, 6, 5, 4, 3, 2, 1), .8), (_P + 'truoc_bay', range(16), .8), (_P + 'truoc_lao', (2, 4, 5, 6, 7), .8), (_P + 'ngang_luot', range(2, 12), .8)], 7),
         'kn_gu_ph_l': ([(_P + 'sau_tu', (13, 12, 11, 10, 9, 6, 5, 4, 3, 2, 1), .8), (_P + 'sau_bay', range(16), .8), (_P + 'sau_luot', range(2, 17), .8)], 7),
         'kn_gu_bung': ([(_P + 'no_tan', (2, 3, 4, 5), .8), (_P + 'no_vo0', (1, 2, 2), .8), (_P + 'no_tan', (7,), .8), (_P + 'no_vo0', range(4, 14), .8)], 6), 'kn_gu_tia5': ([(_N + 'no_tan3', range(13), 1.2)], 5), 'kn_gu_vong5': ([(_N + 'vong_tan', range(10), 1.5)], 5)}



# cung nam: tên tấm: (hàm trả về các khung, số cột). Khung trong một tấm được cắt / nới cho cùng cỡ, TÂM ô giữ nguyên.
def _mo(d, ks, *co):
    a = gc.doc(gc.KQ + d + '/*.png'); kx, ky = (co * 2)[:2] if co else (1, 1); return [gc.dep(a[k], kx, ky) if co else a[k] for k in ks]
def _gon(*ds, le=None):      # le: giữ nguyên ô (điểm neo tính theo ô)
    fs = [f for d in ds for f in d]; w, h = max(f.width for f in fs), max(f.height for f in fs); w += w % 2; h += h % 2; R = []
    for f in fs: t = Image.new('RGBA', (w, h)); t.paste(f, ((w - f.width) // 2, (h - f.height) // 2)); R.append(t)
    if le: return R
    b = [f.getbbox() for f in R if f.getbbox()]; x = min(min(q[0] for q in b), w - max(q[2] for q in b)); y = min(min(q[1] for q in b), h - max(q[3] for q in b)); return [f.crop((x, y, w - x, h - y)) for f in R]
def _soi(e, n): T, ta = gc.TAN[e]; return lambda: _gon(_mo('soi_nha/' + T, ta[3::-1], gc.CS), _mo(f'soi_nha/{n}_chay', range(12), gc.CS), _mo(f'soi_nha/{n}_nhay', gc.NHAY[e], gc.CS), _mo('soi_nha/' + T, ta, gc.CS))
def _huou(n): L = 'linh_loc/' + n; return lambda: _gon(_mo(L + '_roi1', (7, 6, 5, 4)), _mo(L + '_bay', range(12)), _mo(L + '_dap', (0, 1, 2, 3, 4, 5, 13, 14, 15, 16, 10)), _mo(L + '_roi1', range(4, 11)), le=1)
_V = range(4, 12); _vg = 'soi_nha/vong_go'; _nvc = lambda n: lambda: _gon(_mo(f'van_tien/{n}_tu', range(9, -1, -1)), _mo(f'van_tien/{n}' + ('_re' if n == 'mayb' else '_re3'), range(13)))
HU_CN = {**{'kn_cn_soi_' + c: (_soi(e, n), 8) for c, e, n in (('b', 'east', 'ngang'), ('x', 'south', 'xuong'), ('l', 'north', 'len'))}, 'kn_cn_tu': (lambda: _gon(_mo('soi_gio/vong_tu', range(12), .5)), 6), 'kn_cn_net': (lambda: _gon(_mo('soi_nha/net_go', range(6), .7)), 3),
         'kn_cn_vong': (lambda: _gon(_mo(_vg, (11, 10, 9, 8, 7, 6, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11), 1.25)), 6), 'kn_cn_vt_b': (lambda: _gon(*[_mo(_vg, [k], (.45 + .05 * i) * .42, .45 + .05 * i) for i, k in enumerate(_V)]), 8), 'kn_cn_vt_d': (lambda: _gon(*[_mo(_vg, [k], .45 + .05 * i, (.45 + .05 * i) * .62) for i, k in enumerate(_V)]), 4),
         'kn_cn_tnho': (lambda: _gon(_mo('lien_chau/tnho_bay', range(8))), 4), 'kn_cn_tcuoi': (lambda: _gon(_mo('lien_chau/ten_bay', range(8))), 4), 'kn_cn_chau': (lambda: _gon(_mo('lien_chau/chau_xoay1', range(12))), 6), 'kn_cn_nu': (lambda: _gon(_mo('lien_chau/hnho1_khep', range(9)), _mo('lien_chau/hnho1_tan', range(5, 10))), 7),
         'kn_cn_nul': (lambda: _gon(_mo('lien_chau/hoa_khep2', range(13)), _mo('lien_chau/hoa_tan2', range(6, 14))), 7), 'kn_cn_lua': (lambda: _gon(_mo('lien_chau/lua_go', range(12)), le=1), 3),
         **{'kn_cn_truc' + c: ((lambda n, a: lambda: _gon(_mo(f'truc_lam/{n}_thu', range(11, -1, -1)), _mo(f'truc_lam/{n}_dua', range(12)), _mo(f'truc_lam/{n}_roi1', range(a, 11)), le=1))(n, a), 11) for c, n, a in (('a', 'nho1', 3), ('b', 'nho5', 2))}, 'kn_cn_gio': (lambda: _gon(_mo('truc_lam/gio_xoay', range(1, 16), .95, .55)), 5),
         **{f'kn_cn_dat{i}': ((lambda x, y: lambda: _gon(_mo(_vg, _V, x, y)))(x, y), 4) for i, (x, y) in enumerate(((.42, .2), (.5, .21), (1.5, .63), (2.1, .882)))},
         **{'kn_cn_huou_' + c: (_huou(n), 8) for c, n in (('b', 'ngang'), ('x', 'xuong'), ('l', 'len'))}, **{'kn_cn_hoa' + c: ((lambda i: lambda: _gon(_mo(f'linh_loc/hoa{i}_thu', range(11, -1, -1)), _mo(f'linh_loc/hoa{i}_roi', range(4, 12)), le=1))(i), 5) for c, i in (('a', 0), ('b', 3))},
         'kn_cn_keo': (lambda: _gon(_mo('van_tien/cung_keo1', range(4, 17)), le=1), 7), 'kn_cn_cung': (lambda: _gon(_mo('van_tien/cung_tho', range(12)), _mo('van_tien/cung_tan1', range(5, 12)), le=1), 10), **{'kn_cn_' + n: (_nvc(n), 6) for n in ('may3', 'may4', 'mayb')},
         'kn_cn_tien': (lambda: _gon(_mo('van_tien/tienN_bay', range(5, 13)), _mo('van_tien/tienN_bay', [0])), 3), 'kn_cn_tienl': (lambda: _gon(_mo('van_tien/tienL_bay', range(8))), 4), 'kn_cn_no': (lambda: _gon(_mo('van_tien/no_khep', range(10, -1, -1)), _mo('van_tien/no_xoay', (0, 1, 2, 3, 4, 7, 8, 9, 10, 11))), 7)}


# cung nữ: như cung nam; _day: điểm neo ở GIỮA MÉP DƯỚI ô (cx: cột gốc cây trong khung nguồn)
def _day(*ds, cx=None):
    fs = [f for d in ds for f in d]; R = []
    for f in fs: c = f.width / 2 if cx is None else cx; n = math.ceil(max(c, f.width - c)); t = Image.new('RGBA', (2 * n, f.height)); t.paste(f, (round(n - c), 0)); R.append(t)
    w = max(f.width for f in R); h = max(f.height for f in R); Q = []
    for f in R: t = Image.new('RGBA', (w, h)); t.paste(f, ((w - f.width) // 2, h - f.height)); Q.append(t)
    b = [f.getbbox() for f in Q if f.getbbox()]; x = min(min(q[0] for q in b), w - max(q[2] for q in b)); y = min(q[1] for q in b); return [f.crop((x, y, w - x, h)) for f in Q]
def _het(d, a=0): return range(a, len(glob.glob(gc.KQ + d + '/*.png')))
_B, _L, _D, _T, _Q = 'bo_cong_anh/', 'la_lieu/', 'duong_xi/', 'tu_dang/', 'bach_qua/'
def _ao_anh():      # 5 ảo ảnh chiêu 2: ngang, xuống, lên x 5 dáng; ô 176, chân (88, 144)
    R = []
    for h in ('east', 'south', 'north'): f = gw.doc(f'gen_ai/don_moi/moc_cung_nu/kn2_lien_chau/lan30/{h}/*.png'); n = gw.LC[h][1]; R += [gw.anh_ngoc(f[i]) for i in (n - 1, n, n + 1, n + 2, n - 2)]
    return R
def _du(): a = Image.open(gc.KQ + _T + 'du_2.png').convert('RGBA'); a = a.crop(a.getbbox()); R = Image.new('RGBA', (a.width, 3 * a.height - 48)); c = a.crop((0, 0, a.width, a.height - 24)); [R.alpha_composite(c, (0, i * c.height)) for i in (0, 1)]; R.alpha_composite(a, (0, 2 * c.height)); return [R]
def _du_ngang():      # xích đu nhìn ngang: hai dây + tấm ván; trục quay ở (giữa ô, đáy - 7)
    d = Image.open(gc.KQ + _T + 'day_4.png').convert('RGBA'); a = Image.open(gc.KQ + _T + 'du_2.png').convert('RGBA'); a = a.crop(a.getbbox()); van = a.crop((14, a.height - 17, a.width - 14, a.height - 5)).resize((26, 10), 0)
    R = Image.new('RGBA', (60, 2 * d.height + 11)); [R.alpha_composite(d, (x, y)) for x, y0 in ((30 - d.width // 2 - 5, 0), (30 - d.width // 2 + 5, 3)) for y in (y0, d.height + y0)]; k = np.array(R); k[2 * d.height + 4:] = 0; R = Image.fromarray(k); R.alpha_composite(van, (17, 2 * d.height - 1)); return [R]
def _xi(l, z): return lambda: _day(_mo(_D + f'cuon{l}_lan', range(11, -1, -1), z), _mo(_D + f'la{l}_cuon', range(17), z), _mo(_D + f'la{l}_dua', range(12), z), _mo(_D + f'la{l}_tan', range(13), z), cx=gw.GOC * z)
def _treo(n, z): return lambda: _day(_mo(_T + n + '_moc', range(11, -1, -1), z), _mo(_T + n + '_dua', range(12), z), _mo(_T + n + '_tan', range(14), z))
HU_CU = {'kn_cu_gio': (lambda: [Image.fromarray(gw.sang(np.array(Image.open(gc.KQ + _B + 'gio_vet.png').convert('RGBA'))))], 1),
         'kn_cu_ten': (lambda: _gon(_mo(_B + 'tien_bay', range(8), .72)), 4), 'kn_cu_bnho': (lambda: _day(_mo(_B + 'nho2_thu', range(8, -1, -1), .8), _mo(_B + 'nho2_bay', range(4, 11), .8)), 8), 'kn_cu_hat': (lambda: _gon(*[_mo(_B + f'hat{k}_bay', range(8), .75) for k in (1, 2, 5)]), 8),
         'kn_cu_dat': (lambda: _gon(_mo(_vg, _V, .7, .294)), 4), 'kn_cu_lon': (lambda: _day(_mo(_B + 'lon_thu', range(15, -1, -1), .7), _mo(_B + 'lon_dua', range(12), .7), [gw.nho(gw.bo_cut(x), .7) for x in _mo(_B + 'lon_bay1', range(3, 15))]), 8),
         'kn_cu_tla': (lambda: _gon(_mo(_L + 'ten_bay', range(8), .8)), 4), 'kn_cu_tlon': (lambda: _gon(_mo(_L + 'tenb_bay', range(8))), 4), 'kn_cu_la': (lambda: _gon(_mo(_L + 'la_bay', range(8), .55)), 8), 'kn_cu_anh': (_ao_anh, 5),
         'kn_cu_xoay': (lambda: _gon(_mo(_L + 'nob_thu', range(10, 1, -1), .5, .26), _mo(_L + 'nob_tan', range(3, 12), .5, .26)), 6), 'kn_cu_no': (lambda: _gon(_mo(_L + 'no_thu', range(11, -1, -1), 1, .72), _mo(_L + 'no_xoay', range(12), 1, .72), _mo(_L + 'no_tan', range(4, 13), 1, .72)), 6),
         'kn_cu_xi0': (_xi(0, .58), 9), 'kn_cu_xi5': (_xi(5, .34), 9), 'kn_cu_bui': (lambda: _day(_mo(_D + 'bui_lan', range(7, -1, -1), .5)), 4), 'kn_cu_b3': (lambda: _day(_mo(_D + 'bung3_tan', range(12), .5)), 4), 'kn_cu_b5': (lambda: _day(_mo(_D + 'bung5_tan', range(12), .5)), 4),
         'kn_cu_du': (_du, 1), 'kn_cu_dun': (_du_ngang, 1), 'kn_cu_chum0': (_treo('chum0', .72), 10), 'kn_cu_chum5': (_treo('chum5', .72), 10), 'kn_cu_man0': (_treo('man0', .82), 8), 'kn_cu_man1': (_treo('man1', .78), 8),
         'kn_cu_thoa': (lambda: _gon(_mo(_T + 'ten2_bay', range(8), .8)), 4), 'kn_cu_thoal': (lambda: _gon(_mo(_T + 'ten0_bay', range(8), 1.15)), 4), 'kn_cu_canh': (lambda: _gon(_mo(_T + 'canh2_bay', range(8), .34), _mo(_T + 'canh4_bay', range(8), .30)), 8),
         'kn_cu_cay': (lambda: _day(_mo(_Q + 'cay_moc', range(18, -1, -1), .85), _mo(_Q + 'cay_dua', range(16), .85), _mo(_Q + 'cay_tan', range(5, 15), .85)), 9), 'kn_cu_bao': (lambda: _gon(_mo(_Q + 'baob_thu', range(11, -1, -1), 1.1, .88), _mo(_Q + 'baob_xoay', range(12), 1.1, .88), _mo(_Q + 'baob_tan', range(11), 1.1, .88)), 7),
         'kn_cu_tq': (lambda: _gon([x.rotate(90, expand=True) for x in _mo(_Q + 'ten_bay', range(8))]), 2), 'kn_cu_lq': (lambda: _gon(*[_mo(_Q + n + '_bay', range(8), z) for n, z in (('la', .55), ('lab', .42), ('lac', .42), ('la', .40))]), 8)}


def vong_nu():      # vòng hoa: 3 x 13 khung mọc dần trong 0,42 giây (ngang, xuống, lên mọc từ ba phía khác nhau) + 12 khung quay
    x = g5.doc(KIM + 'mai_vu/xoay/*.png')[:12]; R = []
    for h in ('east', 'south', 'north'):
        for i in range(13): u = (i + .5) / 13 * .42; R.append(gn.moc_vong(x[int(u * 16 + u * u * 5) % 12], u / .42, gn.MV[h][3]))
    return R + x


def nguon(ten, ng):
    if callable(ng): return ng()
    if ng == 'vong': return vong_nu()
    if ng == 'duoi': return [Image.open(KIM + 'trang_doi/bay_3.png').convert('RGBA').crop((gn.VX[0], gn.VY[0], gn.VX[1], gn.VY[1]))]
    if ng == 'rong': return [Image.fromarray(a) for a in rong_uon.khung()]
    fs = []
    for d, ks, *co in ng:
        a = [Image.open(p).convert('RGBA') for p in (sorted(glob.glob(KIM + d + '/*.png')) if not d.endswith('.png') else [KIM + d])]; fs += [a[k].resize((round(a[k].width * co[0]), round(a[k].height * co[0])), 0) if co else a[k] for k in ks if k < len(a)]
    if ten == 'kn_nu_luoi': fs = [f.resize((144, 88), 0) for f in fs]
    if ten == 'kn_nu_kiem': fs = [Image.fromarray(np.roll(np.array(f), 1, 0)).resize((126, 46), 0) for f in fs]
    if ten in ('kn_gn_vn', 'kn_gn_vd'): fs = [f.resize((round(f.width * .8), round(f.height * .8)), 0) for f in fs]
    if ten == 'kn_gn_sao': fs = [f.crop((0, 14, 80, 176)) for f in fs]
    return fs


def hieu_ung(nv):
    for ten, (ng, cot) in {'kim_kiem': HU_NU, 'kim_giao': HU_GN, 'kim_giao_nu': HU_GU, 'moc_cung': HU_CN, 'moc_cung_nu': HU_CU}.get(nv, HU).items():
        fs = nguon(ten, ng); w, h = fs[0].size; assert all(f.size == (w, h) for f in fs), ten
        T = Image.new('RGBA', (w * cot, h * math.ceil(len(fs) / cot)))
        for i, f in enumerate(fs): T.paste(f, (i % cot * w, i // cot * h))
        luu(T, f'chien_dau/{ten}.png'); print(ten, 'ô', (w, h), 'cột', cot, 'hàng', math.ceil(len(fs) / cot), 'khung', len(fs))


def lam(nv):
    m = BO[nv]; cb = {}; exec(''.join(l for l in open(f'chien_dau/{nv}_combo.gd', encoding='utf8').read().replace('const ', '').replace(':=', '=').splitlines(True) if l.startswith(('COT', 'HANG ', 'HANG=', 'O_LECH'))), cb)
    C = Image.open(f'chien_dau/{nv}_combo.png').convert('RGBA'); o = C.width // cb['COT']; D = []; ox, oy = o // 2, o // 2 + 37 + cb.get('O_LECH', 0)      # chân trong ô của combo (ô 150: 75, 112)
    for so, (don, ten, _, *nhip) in sorted(x for x in m.CHIEU.items() if x[0] in '12345'):
        R = []
        for r, h in enumerate(('east', 'south', 'north')):
            fs = m.doc(f'gen_ai/don_moi/{nv}/{don}/{"lan30" if nv in ("kim_giao_nu", "moc_cung", "moc_cung_nu", "moc_gay_nam", "moc_gay", "thuy_truong", "thuy_truong_nu", "thuy_quat_nam", "thuy_quat", "hoa_dai_dao", "hoa_dai_dao_nu", "hoa_tieu4_nam") else "sach"}/{h}/*.png'); gi = nhip[0](len(fs)) if nhip and nhip[0] else getattr(m, 'NHIP' + so)[h]; gi = gi[:len(fs)] if nv in ('thuy_quat_nam', 'thuy_quat', 'hoa_dai_dao', 'hoa_dai_dao_nu', 'hoa_tieu4_nam') else gi; assert len(gi) == len(fs)
            if nv == 'hoa_dai_dao' and so == '3': import ghep_dao_nam as gd; them = gd.khung_chay(h); fs = fs + them; gi = list(gi) + [gd.GIO_R] * len(them)      # Đốt Máu: nối thêm 8 khung chạy bốc lửa (97-104)
            cx, cy = m.CH if nv in ('moc_cung', 'moc_cung_nu', 'moc_gay_nam', 'moc_gay', 'thuy_truong', 'thuy_truong_nu', 'thuy_quat_nam', 'thuy_quat', 'hoa_dai_dao', 'hoa_dai_dao_nu', 'hoa_tieu4_nam') else m.CHO(fs[0]) if hasattr(m, 'CHO') else getattr(m, 'CH0', {}).get(h) or chan(fs[0]); cy += 8 * (fs[0].height == 256 and h in getattr(m, 'CH0', {}))      # tấm cao 256: thêm 8 hàng phía trên
            if h == 'east': fs = [ImageOps.mirror(f) for f in fs]; cx = fs[0].width - 1 - cx
            # canh chỗ đứng theo khung đầu của đòn J (đã soát trong game)
            J = np.array(C.crop((0, r * 3 * o, o, r * 3 * o + o)).split()[3]) > 127; F = np.array(fs[0].split()[3]) > 127; P = np.zeros((o + 80, o + 80), bool); P[40:-40, 40:-40] = J; tot = (-1,)
            ys, xs = np.nonzero(F)
            for dy in range(-18 if nv == "hoa_tieu4_nam" else -6, 13):
                for dx in range(-26, 27):
                    y, x = ys - cy + oy + 40 + dy, xs - cx + ox + 40 + dx; k = (y >= 0) & (y < P.shape[0]) & (x >= 0) & (x < P.shape[1]); s = P[y[k], x[k]].sum()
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


if __name__ == '__main__':
    if sys.argv[1] not in ('moc_gay_nam', 'moc_gay', 'thuy_truong', 'thuy_truong_nu', 'thuy_quat_nam', 'thuy_quat', 'hoa_dai_dao', 'hoa_dai_dao_nu'): hieu_ung(sys.argv[1])      # côn nam, côn nữ, trượng nam: hiệu ứng do tools/ghep_con_nam.py, ghep_con_nu.py, ghep_truong_nam.py, ghep_truong_nu.py
    lam(sys.argv[1])
