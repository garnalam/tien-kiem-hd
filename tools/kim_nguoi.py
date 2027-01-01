"""Nguoi rieng cua vung Kim (ban da, ban tra, tho ren, tho mo, tho day xe), cung kieu ve voi nguoi Cho Dong (tools/nguoi_cho.py).
   py tools/kim_nguoi.py     (o thu muc project)
   PixelLab: create_character v3 112 low top-down, "chibi xianxia RPG townsfolk, ... of an ancient Chinese ...".
   ZIP: gen_ai/ban_do/kim/nguoi/<ten>.zip -> canh/nguoi/<ten>.png (+_khoi), ui/hoi_thoai/cd_<ten>.png
   O 160x160, chan (80,140), 8 khung. Hang: dung len/xuong/trai, di len/xuong/trai (khong co hoat canh 'di': lay hang dung), rieng."""
import io, os, sys, zipfile
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nhan_vat_kho import luu, khoi

O, CX, CY = 160, 80, 140
ZD = 'gen_ai/ban_do/kim/nguoi/'
# ten: (hoat canh rieng, huong, cac khung)
NV = {'ban_da': ('rieng', 'south', range(8)), 'ban_tra': ('rieng', 'south', range(8)), 'tho_ren': ('dap_bua', 'south-west', range(1, 9)),
      'kiem_su': ('mua_kiem', 'south-west', range(1, 9)), 'de_tu_nam': ('dam_kiem', 'south-west', range(1, 9)), 'de_tu_nu': ('chem_kiem', 'south-west', range(1, 9)), 'quet_san': ('quet', 'south-west', range(1, 9)),   # vo duong
      **{k: ('rieng', 'south', range(1, 9)) for k in ('be_den_mo', 'co_thanh_loan', 'thiet_hoanh', 'truong_lao_ghi', 'linh_gac_gia', 'de_tu_kiem_gay')},   # NPC bam truyen vung Kim
      'tho_mo': ('cuoc', 'south-west', range(1, 9)), 'tho_day': ('day', 'south-west', [3, 4, 5, 6, 7, 8, 3, 4])}
MOC = 'gen_ai/ban_do/moc/nguoi/'                             # vung Moc: cung cach lam, ZIP o thu muc rieng
NV_MOC = {k: ('rieng', 'south', range(1, 9)) for k in ('be_tren_goc', 'linh_gac', 'thi_sinh_nam', 'thi_sinh_nu', 'hai_thuoc', 'phong_cuu_nuong', 'co_bach', 'cung_nu', 'quan_gia', 'lam_vuon', 'chu_thuoc', 'lao_gia_thuoc', 'trong_cay')}
NV_MOC.update(cung_thu=('ban', 'east', range(1, 9)), con_nam=('danh', 'east', range(1, 9)), con_nu=('do', 'west', range(1, 9)), tuoi_cay=('rieng', 'west', range(1, 9))); NV.update(NV_MOC)
NV_MOC.update(canh_tro=('cao_tro', 'south', range(1, 9)), bi_thuong=('rieng', 'south', range(1, 9))); NV.update(NV_MOC)   # Rung Tro
THUY = 'gen_ai/ban_do/thuy/nguoi/'                          # vung Thuy
NV['bay_soi'] = ('rieng', 'south', range(1, 9))      # Dong Tuyet Trang (ZIP o dong_tuyet/nguoi, chep sang kim/nguoi)
NV_THUY = {k: ('rieng', 'south', range(1, 9)) for k in ('ngu_dan', 'ban_ca', 'linh_ben', 'quan_ben', 'de_tu_thuy', 'thuy_thu')}; NV_THUY.update(lao_chai=('rieng', 'west', range(1, 9)))
NV_THUY.update({k: ('rieng', 'south', range(1, 9)) for k in ('tram_uyen', 'mac_hai_duong', 'trong_tai')}, thi_truong=('ban', 'east', [1, 2, 4, 4, 5, 6, 7, 8]), thi_quat=('do', 'west', range(1, 9)), danh_trong=('danh_trong', 'west', range(1, 9))); NV.update(NV_THUY)   # Dai Tuyen Nguoi
NV_THUY.update({k: ('rieng', 'south', range(1, 9)) for k in ('quan_soat', 'lao_cheo', 'ban_den', 'de_tu_truong')}, giat_ao=('giat', 'south', [3, 4, 5, 8, 9, 10, 11, 12]), be_thuyen=('tha', 'east', range(1, 9)), co_lai_do=('cheo', 'east', range(1, 9))); NV.update(NV_THUY)   # Pho Kenh
NV_THUY.update({k: ('rieng', 'south', range(1, 9)) for k in ('ba_vai', 'ban_qua', 'ban_gom', 'ban_gia_vi', 'buon_lau')}, co_sen=('cheo', 'east', range(1, 9))); NV.update(NV_THUY)   # Cho Noi
NV_THUY.update(de_tu_truong_danh=('ban', 'east', [1, 2, 4, 5, 6, 6, 7, 8]), de_tu_truong_nu=('ban', 'west', range(1, 9)), truong_lao_luat=('rieng', 'south', range(1, 9)), doi_truong_song=('tu_choi', 'west', range(1, 9)), su_gia_quat=('rieng', 'west', range(1, 9))); NV.update(NV_THUY)   # Van Thuy Cung
NV_THUY.update(so_no=('rieng', 'south', range(1, 9)), tho_thuyen=('rieng', 'west', range(1, 9)), de_tu_quat=('rieng', 'west', range(1, 9)), de_tu_quat_nu=('rieng', 'west', range(1, 9))); NV.update(NV_THUY)   # Van Dao
NV_THUY.update({k: ('rieng', 'south', range(1, 9)) for k in ('ba_nhat_ca', 'cao_ngheu')}); NV.update(NV_THUY)   # Bai San Ho
HOA = 'gen_ai/ban_do/hoa/nguoi/'                            # vung Hoa
NV_HOA = {k: ('rieng', 'south', range(1, 9)) for k in ('viem_ba', 'da_hong_lien', 'nguoi_xuong', 'lao_giu_cua', 'ban_nuoc')}; NV_HOA.update(de_tu_dao=('chem', 'south-west', range(1, 9)), de_tu_tieu=('nem', 'east', range(1, 9))); NV.update(NV_HOA)   # Dau Truong
NV_HOA.update(tho_ren_dao=('dap', 'south', range(1, 9)), nau_mi=('khuay', 'south', [1, 2, 3, 4, 5, 6, 2, 1]), keo_gau=('quay_truoc', 'south', range(1, 9)), chu_quan_tro=('rieng', 'south', range(1, 9)), linh_thanh=('di', 'south', range(8))); NV.update(NV_HOA)   # Pho Da Do
NV_HOA.update({k: ('rieng', 'south', range(1, 9)) for k in ('ban_tham', 'xay_gia_vi', 'lau_den')}, ban_lua=('rieng', 'south', [1, 2, 3, 4, 5, 6, 7, 0]), dat_lac_da=('di', 'east', range(8))); NV.update(NV_HOA)   # Cho Sa Mac
NV_HOA.update({k: ('rieng', 'south', range(1, 9)) for k in ('quan_cung', 'giu_lua', 'quet_la', 'tu_do', 'su_gia_nuoc')}, hau_tra=('di', 'south', range(8))); NV.update(NV_HOA)   # Hoa Vuong Cung
NV_HOA.update({k: ('rieng', 'south', range(1, 9)) for k in ('giao_dau', 'thuoc_bong')}, de_tu_dao_nu=('chem', 'south-west', range(1, 9)), be_dao=('chem', 'south-west', range(1, 9)), mai_dao=('mai_ngang', 'south-east', range(1, 9))); NV.update(NV_HOA)   # Phuong Hoang Son
NV_HOA.update({k: ('rieng', 'south', range(1, 9)) for k in ('dan_duong', 'buoc_vai')}); NV.update(NV_HOA)   # Hoang Sa
NV_HOA.update(do_tin=('rieng', 'south', range(1, 9)), ba_giu_lua=('le', 'south', range(1, 9)), be_nhat_tieu=('cui', 'south', [0, 1, 2, 2, 2, 1, 8, 8]), thay_tieu=('nem', 'east', range(1, 9)), hoc_tro_tieu=('bat', 'west', [0, 2, 3, 4, 5, 6, 7, 8])); NV.update(NV_HOA)   # Xich Viem Giao
THO = 'gen_ai/ban_do/tho/nguoi/'                            # vung Tho
NV_THO = dict(luc_son_ha=('go', 'west', range(1, 9)), tan_hoai=('rieng', 'south', range(1, 9)), linh_cu=('rieng', 'south', range(1, 9)), linh_trong=('go_trong', 'west', [2, 3, 4, 5, 6, 3, 4, 1]), thi_sinh_riu=('nang_riu', 'south-west', range(1, 9)), de_tu_dan=('rieng', 'south', range(1, 9)), linh_thach_son=('rieng', 'south', range(1, 9))); NV.update(NV_THO)   # Dai Tuyen Nguoi
NV_THO.update(thay_riu=('rieng', 'south', [1, 2, 3, 4, 5, 5, 1, 0]), linh_bep=('nem', 'south', range(1, 9)), de_tu_cui=('bo', 'south-west', [1, 2, 2, 7, 7, 7, 8, 8]), nu_de_tu_da=('nang', 'south', range(1, 9))); NV.update(NV_THO)   # Thach Son Phai
NV_THO.update(thay_nghe=('rieng', 'south', range(1, 9)), tho_day_dan=('rieng', 'south', range(1, 9)), de_tu_mai=('rieng', 'south', range(1, 9)), de_tu_dan_nam=('rieng', 'south', [1, 2, 3, 4, 4, 3, 2, 1])); NV.update(NV_THO)   # Cao Nguyen Gio
NV_THO.update(co_ban_mi=('rieng', 'south', range(1, 9)), tho_ren_riu=('rieng', 'south-west', [0, 1, 2, 3, 4, 5, 6, 1]), tho_dan=('rieng', 'south', range(1, 9)), xay_ke=('di', 'south', range(8))); NV.update(NV_THO)   # Pho Bac Thang
NV_THO.update(co_ban_bat=('rieng', 'south', range(1, 9)), ong_nan_tho=('rieng', 'south', range(1, 9)), ong_ban_chum=('lac', 'south', range(1, 9)), be_go_chum=('go', 'north-east', range(8))); NV.update(NV_THO)   # Cho Gom
NV_THO.update(lao_giu_dien=('lau2', 'north-east', range(1, 9)), truong_lang=('rieng', 'south', range(1, 9)), cau_dua_loi=('tho', 'south', range(1, 9))); NV.update(NV_THO)   # Hoang Tho Cung
NV_THO.update({k: ('rieng', 'south', range(1, 9)) for k in ('chan_bo', 'lua_be')}); NV.update(NV_THO)   # Dong Co Chan Tha
HAC = 'gen_ai/ban_do/hac_vuc/nguoi/'                        # Hac Vuc
NV_HAC = dict(linh_ma_cung=('rieng', 'south', range(1, 9)), lao_xep_gach=('xep2', 'north-east', range(1, 9)), ke_moi_toi=('rieng', 'south', range(1, 9)), co_lay_thuoc=('rieng2', 'south', [1, 2, 3, 4, 3, 4, 5, 5])); NV.update(NV_HAC)   # Cong Do
NV_HAC.update(tho_mai_xuong=('rieng', 'south', [2, 3, 3, 2, 4, 5, 6, 8]), ba_ve_bua=('rieng', 'south', range(1, 9)), nguoi_giu_quay=('rieng', 'south', range(1, 9)), nguoi_doi_thuoc=('rieng', 'south', range(1, 9))); NV.update(NV_HAC)   # Pho Ma
NV_HAC.update(thay_do_cot=('rieng', 'south', range(1, 9)), ke_xa_que=('rieng', 'south', range(1, 9))); NV.update(NV_HAC)   # Te Dan
NV_HAC.update(ke_cam_hai=('rieng', 'south', range(1, 9)), nguoi_cham_lua=('rieng', 'west', range(1, 9))); NV.update(NV_HAC)   # Tien Dien
NV_HAC.update(chin_muoi_chin=('rieng', 'south', range(1, 9)), nguoi_that_nut=('rieng', 'south', [0, 1, 2, 3, 3, 7, 8, 8]), ganh_nuoc=('di', 'south', range(8))); NV.update(NV_HAC)   # Huyet Hoa
NV_HAC.update(ba_giu_bep=('rieng', 'south', [0, 1, 2, 3, 3, 2, 1, 0]), trong_kieu=('di', 'south', range(8)), tre_trai=('rieng', 'south', range(1, 9)), va_luoi=('rieng', 'south', [0, 1, 2, 3, 4, 5, 6, 3])); NV.update(NV_HAC)   # Trai Luu Day
NV_HAC.update(do_nuoc=('rieng', 'south', range(1, 9)), cat_say=('di', 'south', range(8))); NV.update(NV_HAC)   # Dam Doc
TRAM = 'gen_ai/ban_do/phu_xe/'; NV_TRAM = dict(phu_xe=('rieng', 'south', range(1, 9))); NV.update(NV_TRAM)   # Phu Xe dua di cac vung (tools/phu_xe_ve.py)
LOC_CHAM = ('nguoi_giu_quay', 'nguoi_that_nut', 'chan_bo')      # bo vai cham le roi ngoai nguoi (duoi 6 diem anh)
DAU_TO = ('ke_cam_hai', 'ke_moi_toi', 'be_den_mo', 'be_tren_goc')
QUAY_DONG = ('linh_ma_cung', 'linh_thach_son', 'dat_lac_da', 'keo_gau', 'linh_thanh', 'de_tu_tieu', 'cung_thu', 'con_nam', 'thi_truong', 'de_tu_truong_danh', 'de_tu_truong', 'de_tu_truong_nu', 'be_thuyen', 'co_lai_do', 'co_sen')                          # dong tac rieng ve huong dong: hang 'trai' lay hinh dong lat guong, de khi lat lai thi dung tay cam
NGOI = ('ban_nam', 'ban_nu', 'ba_gia', 'thu_sinh', 'tieu_thu', 'tre_con')    # khan gia ngoi (Dai Tuyen Nguoi vung Moc): <ten>_ngoi, moi hang deu ngoi, hang 6 vo tay
NGOI_TAY = {'ban_nam': (7, range(8, 16)), 'ban_nu': (5, range(6, 14)), 'ba_gia': (8, range(9, 17)), 'thu_sinh': (5, range(4, 12)), 'tieu_thu': (7, range(8, 16)), 'tre_con': (7, range(8, 16))}    # khan gia ngoi quay mat sang trai (Dai Tuyen Nguoi vung Thuy): khung ngoi yen, cac khung vo tay
THEM = {'tho_day': [('day', 'north-east', [3, 4, 5, 6, 7, 8, 3, 4])], 'hoc_tro_tieu': [('tra', 'west', range(1, 9))]}                    # hang 7 tro di (canh/xe_goong.gd, dung 6 khung dau)


def lam(ten):
    z = zipfile.ZipFile((TRAM if ten in NV_TRAM else MOC if ten in NV_MOC else THUY if ten in NV_THUY else HOA if ten in NV_HOA else THO if ten in NV_THO else HAC if ten in NV_HAC else ZD) + ten + '.zip'); ds = z.namelist()
    def anh(n):
        t = Image.open(io.BytesIO(z.read(n))).convert('RGBA')
        if ten not in LOC_CHAM: return t
        from scipy import ndimage as nd
        a = np.array(t); lb, k = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(k + 1)); a[(d[lb] < 6) & (lb > 0)] = 0; return Image.fromarray(a)
    xoay = lambda h: anh(next(n for n in ds if n.endswith(f'rotations/{h}.png')))
    def hang(ac, h, ks):
        """Khung hoat canh ve tren o rong hon o goc, nguoi o giua: neo theo hinh dung nen doi hang khong giat."""
        g = xoay(h); m = np.array(g)[..., 3] > 127; gx, gy = int(round(np.median(np.where(m)[1]))), np.where(m.any(1))[0].max()
        fs = sorted(n for n in ds if ac and f'/animations/{ac}/{h}/frame_' in n)
        o = Image.new('RGBA', (8 * O, O))
        for i in range(8):
            k = anh(fs[list(ks)[i]]) if fs else g
            le = (k.width - g.width) // 2; t = Image.new('RGBA', (O, O)); dx, dy = CX - gx - le, CY - gy - le
            t.alpha_composite(k, (max(0, dx), max(0, dy)), (max(0, -dx), max(0, -dy))); o.paste(t, (i * O, 0))
        return o
    d = [hang('dung', h, range(8)) for h in ('north', 'south', 'west')]
    def guong(ac):                                                               # hinh huong dong lat guong thanh huong tay
        e = hang(ac, 'east', range(8)); o = Image.new('RGBA', e.size); [o.paste(e.crop((i * O, 0, i * O + O, O)).transpose(Image.FLIP_LEFT_RIGHT), (i * O, 0)) for i in range(8)]; return o
    if ten in QUAY_DONG: d[2] = guong('dung')
    di = [hang('di', h, range(8)) for h in ('north', 'south', 'west')]           # co hoat canh 'di' thi dung, khong thi dung yen
    if ten in QUAY_DONG: di[2] = guong('di_dong' if any('/di_dong/east/' in n for n in ds) else next((n.split('/animations/')[1].split('/')[0] for n in ds if '/animations/di-' in n and '/east/' in n), 'di'))                                   # khong co 'di' huong dong thi dung yen
    hs = d + di + [hang(*e) for e in [NV[ten]] + THEM.get(ten, [])]
    sh = Image.new('RGBA', (8 * O, len(hs) * O))
    for r, a in enumerate(hs): sh.paste(a, (0, r * O))
    luu(sh, f'canh/nguoi/{ten}.png'); khoi(sh, f'canh/nguoi/{ten}_khoi.png')
    g = xoay('south'); b = g.getbbox(); x = int(np.median(np.where(np.array(g)[b[1]:b[1] + 40, :, 3] > 127)[1]))
    cd = g.crop((x - 26, b[1] - 3, x + 27, b[1] + 50)).resize((159, 159), 0)
    if ten in DAU_TO: cd = g.crop((x - 36, b[1] - 1, x + 37, b[1] + 72)).resize((160, 160), 0)      # nguoi ngoi ve to hon, dau cao hon khung thuong
    if ten == 'dan_duong': _a = np.array(cd); _l, _n = __import__('scipy.ndimage', fromlist=['label']).label(_a[..., 3] > 127, np.ones((3, 3))); _a[_l != np.bincount(_l[_l > 0]).argmax()] = 0; cd = Image.fromarray(_a)      # bo khuc gay lem vao mep chan dung
    o = Image.new('RGBA', (160, 160)); o.paste(cd, (0, 0)); luu(o, f'ui/hoi_thoai/cd_{ten}.png')
    print(ten, sh.size)


def lam_ngoi(ten):
    z = zipfile.ZipFile(MOC + ten + '_ngoi.zip'); fs = sorted(n for n in z.namelist() if '/animations/vo_tay/south/frame_' in n); k = [Image.open(io.BytesIO(z.read(n))).convert('RGBA') for n in fs[:9]]
    m = np.array(k[0])[..., 3] > 127; gx, gy = int(round(np.median(np.where(m)[1]))), np.where(m.any(1))[0].max(); sh = Image.new('RGBA', (8 * O, 7 * O))
    def o_(im): t = Image.new('RGBA', (O, O)); dx, dy = CX - gx, CY - gy; t.alpha_composite(im, (max(0, dx), max(0, dy)), (max(0, -dx), max(0, -dy))); return t
    for r in range(7):
        for i in range(8): sh.paste(o_(k[i + 1] if r == 6 else k[0]), (i * O, r * O))
    luu(sh, f'canh/nguoi/{ten}_ngoi.png'); khoi(sh, f'canh/nguoi/{ten}_ngoi_khoi.png'); print(ten + '_ngoi', sh.size)


def lam_ngoi_tay(ten):
    z = zipfile.ZipFile(THUY + ten + '_ngoi.zip'); fs = sorted(n for n in z.namelist() if '/animations/ngoi_tay/west/frame_' in n); k = [Image.open(io.BytesIO(z.read(n))).convert('RGBA') for n in fs]; yen, vo = NGOI_TAY[ten]
    m = np.array(k[yen])[..., 3] > 127; gx, gy = int(round(np.median(np.where(m)[1]))), np.where(m.any(1))[0].max(); sh = Image.new('RGBA', (8 * O, 7 * O))
    def o_(im): t = Image.new('RGBA', (O, O)); dx, dy = CX - gx, CY - gy; t.alpha_composite(im, (max(0, dx), max(0, dy)), (max(0, -dx), max(0, -dy))); return t
    for r in range(7):
        for i in range(8): sh.paste(o_(k[vo[i]] if r == 6 else k[yen]), (i * O, r * O))
    luu(sh, f'canh/nguoi/{ten}_ngoi_tay.png'); khoi(sh, f'canh/nguoi/{ten}_ngoi_tay_khoi.png'); print(ten + '_ngoi_tay', sh.size)


for t in sys.argv[1:] or [*NV, *(n + '_ngoi' for n in NGOI), *(n + '_ngoi_tay' for n in NGOI_TAY)]: lam_ngoi_tay(t[:-9]) if t.endswith('_ngoi_tay') else lam_ngoi(t[:-5]) if t.endswith('_ngoi') else lam(t)
