"""Bản đồ Kim 7 - Doanh Trại Thiên Cương Môn (ảnh chốt gen_ai/ban_do/kim/y_tuong/doanh_trai_chot.png; bản phác user duyệt 29/12/2026:
   gen_ai/ban_do/kim/doanh_trai/ban_phac_bo_cuc.png, số đo lấy từ bo_cuc.json).   py -X utf8 tools/chay_dung.py tools/kim_doanh_trai.py
   Trại lính KHÔNG có quái. Bắc: tường thành đen, bậc đá lên mặt tường (Thành Lũy, khóa). Đông: Tháp Thiết Vệ (khóa). Nam: Đồng Tuyết Trắng.
   Nhà gỗ, nền đất tuyết, cọc đèn mượn từ kim_lang_mo.py; cột cờ mượn từ kim_cho_tuyet.py. Vẽ mới: lính tập, đội trưởng, vải lều."""
import os, sys, math, json, re
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from scipy import ndimage as nd
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from ban_do import U, T, DOC, bo_o, ghep_nen, Atlas, M, dai, rung, viet_canh, lat2, _qa, _tri, phong_m, xoay_m, cau_thang, _nm
from khoi_nha import dun_khoi, hop6, cot_go, nha_mo, rao_3d
from khoi_go import thanh, luoi, mai_tuyet, vach_nui, cong_muot, duong_ray

G = sys.argv[1]; KIM = G + '/gen_ai/ban_do/kim/'; AI = KIM + 'lang_tho_mo/ai/'; CH_ = KIM + 'cho_tuyet/ai/'; PR = KIM + 'pho_ren_kiem/ai/'; KD = KIM + 'kim_dien/ai/'; DT_ = KIM + 'dai_tuyen_nguoi/ai/'; TR_AI = KIM + 'doanh_trai/ai/'
OUT = G + '/canh/kim/doanh_trai/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/kim/doanh_trai/'; NL = '\n'; rng = np.random.default_rng(707)
LM = open(os.path.join(here, 'kim_lang_mo.py'), encoding='utf8').read(); CT_ = open(os.path.join(here, 'kim_cho_tuyet.py'), encoding='utf8').read()
def khuc(s, a, b): i = s.index(a); return s[i:s.index(b, i)]                      # mượn nguyên một đoạn của map khác
BC = json.load(open(KIM + 'doanh_trai/bo_cuc.json', encoding='utf8'))

W0, D0 = 104, 80; ZT, HW, DWA = -18.0, 6.4, 5.0                                    # mặt trước tường, cao tường, dày tường
SAN = [(-30.6, -19), (30.6, -19), (30.6, 0), (46, .2), (46, 5), (30.6, 5), (30.6, 23), (5.4, 25), (4.6, 40), (-4.6, 40), (-5.4, 25), (-30.6, 23)]
YARD = (8.8, -14.4, 27.6, -2.8); HANG = [(10.6 + i * 2.8, -12.4 + j * 2.6) for j in range(4) for i in range(5)]
LEU = [('leu_lon', -13, -5.2, 0), ('leu_lon', -24.0, -9.8, 6), ('leu_nho', -26.0, -.9, 14), ('leu_linh', -13.6, 22.4, 4), ('leu_linh', -24.4, 21.0, 9), ('leu_linh', 12.2, 22.4, -4)]      # x, z mặt trước, xoay
NHA = [(12.4, 12.4, 0), (24.2, 13.2, -5)]; CHOI = (28.4, -15.6); NOI = (-17.0, 3.2)
BAN = [(-22.4, 2.0), (-22.8, 6.8), (-11.4, 1.4), (-11.6, 6.2)]; TRONG = (22.6, 18.6); GO_N = [(26.6, 17.4), (28.4, 19.6), (26.2, 21.6)]
CHAU = [(-6.6, -12.4), (6.6, -12.4)]; CHAU_T = [(-21, -20.4), (-7.6, -20.4), (7.6, -20.4), (21, -20.4)]
DEN = [(-5.4, -3.6, 0), (6.0, 9.2, 0), (29.2, -4.6, 1), (-7.6, 12.6, 0), (-19.6, -14.6, 0), (29.2, 6.2, 1)]
CO = [(-6.6, 16.6), (6.4, 25.6)]
TW, TH = round(W0 / (T * U)), round(D0 / (T * U)); px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U)); S_ = 8
exec(khuc(LM, 'def mat_na(', 'DEO_C ='), globals())
VET_BUI = [(-9.4, 1), (6.8, 1.8), (-28.4, 14.0), (28.6, 9.2), (-19.6, 13.4), (6.2, 18.6), (-28.6, -15.6), (-9.8, -16.2), (28.8, 7.6), (-6.4, 11.2), (17.8, 9.0), (-28.8, 21.8), (28.8, 22.4), (-7.8, 24.0), (8.0, 24.2), (-18.6, 24.0)]
VET = [(-9, 1, 1.5), (4.8, -6.4, 1.6), (6.6, 1.6, 1.3), (-28, 11.6, 2.2), (-6.4, 7.8, 1.6), (16.6, 17.8, 1.8), (28.4, 8.6, 1.6), (-19.2, 14.0, 1.6), (4.4, 18.4, 1.7), (-28, -14.8, 1.8), (7.4, -16.8, 1.3), (-9.6, -15.8, 1.6), (22, -.6, 1.4), (-4.6, -9.4, 1.2), (3.6, 7.2, 1.0), (-29, 22, 2.2)]
nen_ = khuc(LM, 'dat_ = mat_na(SAN)', '# ---------------- vat the')
nen_ = re.sub(r'^dat_ = .*$', 'dat_ = mat_na(SAN)', nen_, flags=re.M); nen_ = re.sub(r'^for x_, z_, r_ in .*$', 'for x_, z_, r_ in VET:', nen_, flags=re.M)
nen_ = re.sub(r'^duong = .*$', 'duong = np.zeros(tuyet.shape, bool)', nen_, flags=re.M); nen_ = re.sub(r'^toa = .*$', 'toa = nd.gaussian_filter(phong(mat_na([(0, 40), (0, -12)], 3.4) | mat_na([(0, 2.6), (44, 2.6)], 2.2)), 50)', nen_, flags=re.M)
nen_ = re.sub(r'^than_ = .*$', '', nen_, flags=re.M); nen_ = re.sub(r'^a\[than_.*$', '', nen_, flags=re.M)
nen_ = re.sub(r'^SANG = .*$', 'SANG = [(x_, z_ + .6, 3.0, .65) for x_, z_ in CHAU] + [(x_, z_ + .6, 2.0, .4) for x_, z_, l_ in DEN] + [(*NOI, 3.4, .7)] + [(x_ + 1.5, z_ + 2, 3.2, .5) for x_, z_, q_ in NHA] + [(x_, z_ + 1.6, 2.4, .35) for k_, x_, z_, q_ in LEU]', nen_, flags=re.M)
def ke_san():                                                                       # vạch trắng sân tập, vệt tuyết bị giẫm mòn
    x0, z0, x1, z1 = YARD; im = Image.new('L', (W_, H_)); d = ImageDraw.Draw(im); R_ = lambda *q: [px(q[0], q[1]), px(q[2], q[3])]
    d.rectangle(R_(x0, z0, x1, z1), outline=255, width=5); d.rectangle(R_(x0 + .5, z0 + .5, x1 - .5, z1 - .5), outline=120, width=2); d.line([px(24.2, z0), px(24.2, z1)], fill=255, width=4)
    v = np.array(im) / 255. * np.clip(.72 + .35 * on(1.0), 0, 1)
    t = np.zeros((H_, W_)); (a0, b0), (a1, b1) = R_(x0, z0, x1, z1); t[b0:b1, a0:a1] = 1; t = nd.gaussian_filter(t, 14)[..., None] * .30; a[..., :3] = a[..., :3] * (1 - t) + np.array((170, 156, 168)) * t
    a[..., :3] = a[..., :3] * (1 - v[..., None] * .8) + np.array((244, 246, 254)) * v[..., None] * .8
nen_ = nen_.replace("Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'nen.png')", "ke_san(); Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'nen.png')"); exec(nen_, globals())
exec(khuc(LM, 'def anh(k, d=AI)', '# ---- 1. lo ren lang'), globals()); exec(khuc(LM, 'def rao(L):', '# ---- 12.'), globals())
exec(khuc(LM, 'CDB = CD.crop', 'm = M(at); hop6(m, -.16'), globals())
def khoi(k, im, R, st, tl=1., la=0.):
    m = M(at); phong_m(m, im, R, st); m.v = [np.asarray(v_) * tl for v_ in m.v]
    if la: rung(m, la=la, y0=1.0 * tl, y1=im.height * U * DOC * tl)
    MH[k] = m
exec(khuc(CT_, 'CC = anh(', '# ---- ').split('for k, m in MH.items(): m.save')[0].replace("anh('cot_co')", "anh('cot_co', CH_)"), globals())
phang = lambda c, w=16, h=16: Image.new('RGBA', (w, h), (*c, 255)); VANG = phang((236, 184, 84)); VANG_T = phang((176, 118, 52)); SAT = phang((58, 54, 66)); SAT_S = phang((92, 88, 104)); TT2 = TT.crop((0, 0, 28, 28))
def tien(m, prof, tex, n=20, y0=0., x=0., z=0.):                                      # khối tiện tròn quanh trục đứng: prof [(bán kính, cao)] từ dưới lên
    for (r0, h0), (r1, h1) in zip(prof, prof[1:]):
        t = lat2(tex, max(4, 2 * math.pi * max(r0, r1) / n / U), max(2, math.hypot(h1 - h0, r1 - r0) / U)); nn = _nm(h1 - h0, r0 - r1, 0)
        for i in range(n):
            a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; am = (a0 + a1) / 2; c = lambda r, a, h: (x + r * math.sin(a), y0 + h, z + r * math.cos(a))
            _qa(m, t, c(r0, a0, h0), c(r0, a1, h0), c(r1, a1, h1), c(r1, a0, h1), (nn[0] * math.sin(am), nn[1], nn[0] * math.cos(am)))
exec(open(os.path.join(here, 'kim_doanh_trai_do.py'), encoding='utf8').read(), globals()); exec(open(os.path.join(here, 'kim_doanh_trai_dat.py'), encoding='utf8').read(), globals())
