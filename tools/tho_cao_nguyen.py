"""Bản đồ Thổ 03 - Cao Nguyên Gió, nhà của Thiên Âm Môn (ảnh chốt gen_ai/ban_do/tho/y_tuong/cao_nguyen_gio_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/tho/cao_nguyen_gio/ban_phac_bo_cuc.png). Đồ nghề: tools/tho_chung.py.
   py -X utf8 tools/tho_cao_nguyen.py <thu-muc-project>   ->  canh/tho/cao_nguyen_gio/
   Hai tầng cỏ trên bờ hẻm sâu. Gió luôn thổi từ đông sang tây: cờ, dây vải, cỏ, cành thông đều ngả về tây (trái).
   Tầng dưới: sàn nghe đàn, ba nhà đá tròn mái treo đá. Tầng trên: để trống cho gió, mũi đá có bàn đặt đàn của trạm báo tin; bên kia hẻm có lá cờ đứt đôi.
   Chân bậc nam có đường đá đi về tây, chui vào cửa hẻm, tạm nối cổng đông Thạch Sơn Phái (khi có Hẻm Hoàng Thạch thì chen vào giữa), cổng tây sang Đồng Cỏ Chăn Thả tạm khóa."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import moc_chung, time, sys, re
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)

OUT = G + '/canh/tho/cao_nguyen_gio/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/tho/cao_nguyen_gio/'
AIC = G + '/gen_ai/ban_do/tho/cao_nguyen_gio/ai/'; aC = lambda k: Image.open(AIC + k + '.png').convert('RGBA'); aC_ = lambda k: (lambda t: t.crop(t.getbbox()))(aC(k))
rng = np.random.default_rng(1203); moc_chung.rng = rng; at2 = Atlas(4096)
X0N, Z0N, W0, D0 = -70., -20., 100., 50.                                                     # tấm nền tầng dưới: góc tây bắc, rộng, sâu
HT, YH, YD = 4.6, -4.6, -14.                                                                # tầng trên, đất dưới bậc nam, đáy hẻm
CX_, ZB0, ZB1, BX = -7.5, -1., -11.4, 3.7                                                   # bậc thang lớn: giữa, chân, đỉnh, nửa rộng
ZS0, ZS1 = 34., 25.4                                                                        # bậc nam: chân (thấp), đỉnh
ZD0, ZD1, XCH = 35.2, 41.4, -30.                                                            # đường đá dưới chân núi: mép bắc, mép nam; cửa hẻm (sang Thạch Sơn Phái)
SX, SZ, SR, SY = -7.5, 12., 10., .46                                                        # sàn nghe đàn
NHA = [(-36., -.6), (-20.4, -1.6), (9.6, -1.4)]                                             # ba nhà đá tròn

tron_ = lambda dst, mau, t: dst * (1 - t[..., None]) + np.asarray(mau) * t[..., None]
def gan_duong(X, Z, ds):
    d = np.full(X.shape, 99.)
    for (a, b), (c, e) in zip(ds, ds[1:]): vx, vz = c - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
def ke_bo(ds, seed, buoc=1.35, lech=.2):                                                     # đường mép gãy khúc tự nhiên: chia nhỏ, xê dịch
    g = np.random.default_rng(seed); o = []
    for (a, b), (c, d) in zip(ds, ds[1:]):
        L = math.hypot(c - a, d - b); k = max(1, round(L / buoc))
        for j in range(k): e = g.uniform(-lech, lech) if j else 0; t = j / k; o.append((a + (c - a) * t - (d - b) / L * e, b + (d - b) * t + (c - a) / L * e))
    return o + [ds[-1]]
o0 = lambda V: [(x, z, 0) for x, z in V]
# ---- mép từng khối đất: (tên) = đường gãy khúc, đi theo chiều đất nằm bên TAY PHẢI khi nhìn từ trên (bắc ở trên)
TR_TAY = ke_bo([(-12.2, -11.4), (-70, -11.4)], 1, 1.6, .34)                                  # mép tầng trên, tây bậc thang (đi từ đông sang tây)
TR_DONG = ke_bo([(19, -16.4), (18, -11.6), (-2.8, -11.4)], 2, 1.6, .30)
TR_MUI1, TR_MUI2 = ke_bo([(17, -38), (20, -32), (27, -30.4), (31, -26), (30.6, -21), (25, -18)], 3, 1.5, .34), ke_bo([(25, -18), (19, -16.4)], 33, 1.5, .3); TR_MUI = TR_MUI1[:-1] + TR_MUI2
TR_BAC = ke_bo([(-70, -45), (-44, -44), (-30, -46), (-12, -44.4), (4, -45.6), (14, -43), (17, -38)], 4, 2.2, .5)
TREN = TR_TAY[:-1] + [(-70., -11.4)] + TR_BAC[:-1] + TR_MUI[:-1] + TR_DONG
DU_DONG = ke_bo([(18, -17), (25.4, -18.2), (27.2, -14), (27, -10), (27.6, -3), (24.6, 4), (25, 11), (20.6, 17), (19.4, 23.6)], 5, 1.5, .34)
DU_NAM1 = ke_bo([(19.4, 23.6), (12, 26.4), (4, 26.), (-2.8, 25.4)], 6, 1.5, .26); DU_NAM2 = ke_bo([(-12.2, 25.4), (-24, 27), (-36, 25), (-44, 26.4), (-70, 26)], 7, 1.6, .3)
DUOI = [(-70., -13.), (18., -13.)] + DU_DONG[:-1] + DU_NAM1 + DU_NAM2
HE_DONG = ke_bo([(17.4, 22), (15.6, 28), (18, 34), (17, 44), (20, 66)], 8, 1.8, .4); HEM = [(-70., 23.)] + HE_DONG + [(-70., 66.)]
D1 = ke_bo([(36, 66), (34, 46), (33, 34), (36, 20), (40, 8), (44, 2), (54, -1), (96, -2)], 9, 2., .5); DONG1 = D1 + [(96., 66.)]            # bên kia hẻm, chỉ để ngắm
D2 = ke_bo([(96, -29), (60, -29), (44, -31), (41.4, -38), (43, -50), (40, -64)], 10, 2., .5); DONG2 = D2[::-1] + [(96., -29.)][:0] + [(96., -64.)]
TRU = ke_bo([(36.6, -27.4), (40.6, -28), (42.4, -24.6), (40.6, -21.4), (37, -21.6), (35.6, -24.4), (36.6, -27.4)], 11, 1.4, .2)[:-1]          # trụ đá cắm cờ
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
class _A1: n = 1.
import pickle; NHO_ = os.environ.get('NHO_NEN', '')                                          # NHO_NEN=<tệp>: nhớ kết quả phần nền, chạy lại phần đồ cho nhanh (GIU_NEN=1 thì lấy ra dùng)
if NHO_ and os.environ.get('GIU_NEN') and os.path.exists(NHO_): _k = pickle.load(open(NHO_, 'rb')); MH.update(_k['MH']); at.__dict__.update(_k['at']); at2.__dict__.update(_k['at2']); [setattr(MH[k], 'at', a) for a, ds in ((at, _k['ds']), (at2, _k['ds2'])) for k in ds]; moc('lay nen da nho')
else:
    _cu = set(MH); chay('tho_cao_nguyen_nen.py')                                            # mặt đất
    if NHO_: _m = {k: v for k, v in MH.items() if k not in _cu}; pickle.dump(dict(MH=_m, at=at.__dict__, at2=at2.__dict__, ds=[k for k, v in _m.items() if v.at is at], ds2=[k for k, v in _m.items() if v.at is at2]), open(NHO_, 'wb'))
if os.environ.get('CHI_NEN'): sys.exit()
chay('tho_cao_nguyen_vach.py')                                                              # vách đá, đáy hẻm
chay('tho_cao_nguyen_do.py')                                                                # bậc, sàn, nhà, đồ vật, cây cỏ
chay('tho_cao_nguyen_dat.py')                                                               # đặt vật, người, cổng
