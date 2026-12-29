"""Ghép bộ đòn mới (gen_ai/don_moi/<nv>/<đòn>/sach/<hướng>/NN.png) vào chien_dau/<nv>_combo.png (+_khoi) và <nv>_combo.gd.
   Thay hàng 0-17 (J1-J3 x 3 hướng, K, hất, đâm); giữ nguyên hàng trúng đòn/ngã (18) và lướt (19) của tấm cũ.
   Ngang trong game = nhìn sang trái: lật ảnh east. Chân đặt ở (75,112) theo khung đầu (dáng gốc).
   python tools/don_ghep.py <nv>"""
import os, re, sys
import numpy as np
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nhan_vat_kho import luu, khoi

G = 'gen_ai/don_moi/'; CW, CX, CY = 150, 75, 112
THE = [('west', 'east'), ('south', 'south'), ('north', 'north')]   # (hướng game, hướng gen)
# khung trúng (chỉ số trong sach/), hất = JJ từ khung a, đâm = J từ khung a..b
TRUNG = {'kim_kiem_nam': {'j1': {'east': 6, 'south': 5, 'north': 5}, 'j2': {'east': 7, 'south': 7, 'north': 8},
                          'j3': {'east': 12, 'south': 9, 'north': 9}, 'k': {'east': 7, 'south': 8, 'north': 8},
                          'hat': ('j2', {'east': 3, 'south': 3, 'north': 3}), 'dam': ('j1', {'east': (3, 10), 'south': (2, 9), 'north': (2, 9)})},
         'kim_kiem': {'j1': {'east': 5, 'south': 5, 'north': 6}, 'j2': {'east': 6, 'south': 6, 'north': 6},
                      'j3': {'east': 11, 'south': 9, 'north': 9}, 'k': {'east': 9, 'south': 9, 'north': 7},
                      'hat': ('j2', {'east': 3, 'south': 2, 'north': 3}), 'dam': ('j1', {'east': (3, 10), 'south': (3, 10), 'north': (3, 10)})},
         'kim_giao': {'j1': {'east': 5, 'south': 7, 'north': 4}, 'j2': {'east': 8, 'south': 5, 'north': 5},
                      'j3': {'east': 8, 'south': 7, 'north': 9}, 'k': {'east': 13, 'south': 13, 'north': 9},
                      'hat': ('j2', {'east': 3, 'south': 2, 'north': 3}), 'dam': ('j1', {'east': (3, 10), 'south': (3, 10), 'north': (2, 9)})},
         'kim_giao_nu': {'j1': {'east': 5, 'south': 5, 'north': 5}, 'j2': {'east': 8, 'south': 6, 'north': 6},
                         'j3': {'east': 7, 'south': 8, 'north': 9}, 'k': {'east': 11, 'south': 12, 'north': 12},
                         'hat': ('j2', {'east': 3, 'south': 2, 'north': 3}), 'dam': ('j1', {'east': (3, 10), 'south': (3, 10), 'north': (2, 9)})},
         'moc_cung': {'j1': {'east': 2, 'south': 1, 'north': 2}, 'j2': {'east': 2, 'south': 1, 'north': 2},
                      'j3': {'east': 12, 'south': 12, 'north': 9}, 'k': {'east': 9, 'south': 9, 'north': 9},
                      'hat': ('j2', {'east': 0, 'south': 0, 'north': 0}), 'dam': ('j1', {'east': (0, 9), 'south': (0, 9), 'north': (0, 9)})}}
TRUNG['moc_cung_nu'] = {'j1': {'east': 2, 'south': 1, 'north': 1}, 'j2': {'east': 2, 'south': 1, 'north': 1},
                        'j3': {'east': 11, 'south': 14, 'north': 10}, 'k': {'east': 9, 'south': 8, 'north': 9},
                        'hat': ('j2', {'east': 0, 'south': 0, 'north': 0}), 'dam': ('j1', {'east': (0, 9), 'south': (0, 9), 'north': (0, 9)})}
TRUNG['moc_gay'] = {'j1': {'east': 8, 'south': 7, 'north': 7}, 'j2': {'east': 4, 'south': 5, 'north': 5},
                    'j3': {'east': 11, 'south': 12, 'north': 11}, 'k': {'east': 8, 'south': 8, 'north': 7},
                    'hat': ('j2', {'east': 2, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (3, 10), 'south': (3, 10), 'north': (3, 10)})}
TRUNG['moc_gay_nam'] = {'j1': {'east': 6, 'south': 6, 'north': 9}, 'j2': {'east': 6, 'south': 5, 'north': 9},
                        'j3': {'east': 9, 'south': 10, 'north': 10}, 'k': {'east': 7, 'south': 6, 'north': 7},
                        'hat': ('j2', {'east': 2, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (3, 10), 'south': (3, 10), 'north': (3, 10)})}
TRUNG['hoa_dai_dao_nu'] = {'j1': {'east': 7, 'south': 8, 'north': 7}, 'j2': {'east': 8, 'south': 7, 'north': 7},
                           'j3': {'east': 7, 'south': 10, 'north': 10}, 'k': {'east': 8, 'south': 8, 'north': 9},
                           'hat': ('j2', {'east': 2, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (3, 10), 'south': (3, 10), 'north': (3, 10)})}
# rìu nam: J, JJ, JJJ làm lại 23/12 bằng tools/don_riu_nam.py (thân tay không + rìu thật xoay)
TRUNG['tho_riu'] = {'j1': {'east': 7, 'south': 7, 'north': 7}, 'j2': {'east': 11, 'south': 11, 'north': 11},
                    'j3': {'east': 11, 'south': 11, 'north': 11}, 'k': {'east': 10, 'south': 10, 'north': 11},
                    'hat': ('j2', {'east': 4, 'south': 4, 'north': 4}), 'dam': ('j1', {'east': (3, 14), 'south': (3, 14), 'north': (3, 14)})}
TRUNG['tho_dan_nam'] = {'j1': {'east': 8, 'south': 8, 'north': 8}, 'j2': {'east': 7, 'south': 7, 'north': 7},
                        'j3': {'east': 7, 'south': 7, 'north': 7}, 'k': {'east': 12, 'south': 12, 'north': 12},
                        'hat': ('j2', {'east': 2, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (3, 10), 'south': (3, 10), 'north': (3, 10)})}
# đòn ghép tay từ khung đã sạch của đòn khác: (nv, đòn, hướng) -> [(đòn nguồn, [chỉ số khung])]
GHEP = {('moc_cung', 'j2', 'south'): [('j1', list(range(13)) + [0, 1, 2])],     # AI quay ngang khi bắn liên 2 phát nhìn thẳng
        ('moc_cung', 'j2', 'north'): [('j1', list(range(13)) + [0, 1, 2])],
        ('moc_cung_nu', 'j2', 'south'): [('j1', list(range(12)) + [0, 1, 2])],
        ('moc_cung_nu', 'j2', 'north'): [('j1', list(range(10)) + [0, 1, 2])],
}
# chớp sáng lúc buông dây: chuỗi chớp cũ (gen_ai/don_moi/<nv>/chop/cu_01..09, mũi hướng trái, tâm (91,130) ô 240)
# hướng mũi tên theo (đòn, hướng gen); mốc = đầu mũi tên ở khung ngay trước khung trúng
CHOP = {'moc_cung': {'k': {'east': 'up', 'south': 'up', 'north': 'up'}, 'j3': {'south': 'right'}}}
CHOP['moc_cung_nu'] = CHOP['moc_cung']


NGA = {'kim_kiem_nam': [('trung', 3), ('trung', 4), ('nga', 5), ('nga', 8)],
       'kim_kiem': [('trung', 3), ('trung', 7), ('nga', 3), ('nga', 8)],
       'kim_giao': [('trung', 2), ('trung', 6), ('nga', 3), ('nga', 8)],
       'kim_giao_nu': [('nga', 3), ('nga', 4), ('nga', 5), ('nga', 8)],
       'thuy_quat_nam': [('trung2', 7), ('trung2', 9), ('nga2', 4), ('nga2', 8)],
       'thuy_quat': [('trung2', 5), ('trung2', 7), ('nga2', 4), ('nga2', 8)],
       'tho_dan_nam': [('trung2', 5), ('trung2', 9), ('nga2', 5), ('nga2', 12)],
       'tho_dan_nu': [('trung2', 5), ('trung2', 9), ('nga2', 5), ('nga2', 12)],
       'hoa_dai_dao': [('trung2', 3), ('trung2', 5), ('nga2', 5), ('nga2', 10)],
       'hoa_tieu4': [('trung2', 5), ('trung2', 7), ('nga2', 3), ('nga2', 8)],
       'hoa_tieu4_nam': [('trung2', 4), ('trung2', 6), ('nga2', 2), ('nga2', 8)],
       'thuy_truong': [('trung2', 4), ('trung2', 8), ('nga2', 4), ('nga2', 9)],
       'thuy_truong_nu': [('trung2', 5), ('trung2', 7), ('nga2', 4), ('nga2', 8)],
       'tho_riu_nu': [('trung2', 4), ('trung2', 7), ('nga2', 4), ('nga2', 8)],
       'tho_riu': [('nga', 1), ('nga', 2), ('nga', 5), ('nga', 8)],
       'hoa_dai_dao_nu': [('trung2', 8), ('trung2', 11), ('nga2', 7), ('nga2', 14)],
       'moc_gay_nam': [('trung', 2), ('trung', 7), ('nga', 3), ('nga', 8)],
       'moc_gay': [('trung', 4), ('trung', 6), ('nga', 5), ('nga', 8)],
       'moc_cung_nu': [('trung', 3), ('trung', 6), ('nga', 5), ('nga', 8)],
       'moc_cung': [('cu_cam_cung/trung', 5), ('cu_cam_cung/trung', 6), ('cu_cam_cung/nga', 4), ('cu_cam_cung/nga', 8)]}


def lan(nv, don):
    import json; return json.load(open(f'{G}{nv}/{don}/viec.json'))['chon']['east']
# Hỏa tiêu nữ + nam làm lại 15/12 (pixminimax, cầm phi tiêu to): J/JJ/JJJ/K lấy nguyên bộ khung sạch của đòn mới
for _nv in ('hoa_tieu4', 'hoa_tieu4_nam'):
    for _d, _m in (('j1', 'nem_muot'), ('j2', 'jj_muot'), ('j3', 'jjj_muot'), ('k', 'k_muot')):
        for _h in ('east', 'south', 'north'):
            _p = f'{G}{_nv}/{_m}/sach/{_h}'
            if os.path.isdir(_p): GHEP[(_nv, _d, _h)] = [(_m, list(range(len(os.listdir(_p)))))]
TRUNG['hoa_tieu4'] = {'j1': {'east': 9, 'south': 8, 'north': 9}, 'j2': {'east': 7, 'south': 9, 'north': 8},
                      'j3': {'east': 8, 'south': 9, 'north': 5}, 'k': {'east': 7, 'south': 5, 'north': 7},
                      'hat': ('j2', {'east': 2, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (3, 14), 'south': (3, 14), 'north': (3, 14)})}
TRUNG['hoa_tieu4_nam'] = {'j1': {'east': 11, 'south': 9, 'north': 9}, 'j2': {'east': 11, 'south': 8, 'north': 8},
                          'j3': {'east': 7, 'south': 9, 'north': 7}, 'k': {'east': 4, 'south': 5, 'north': 6},
                          'hat': ('j2', {'east': 2, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (3, 14), 'south': (3, 14), 'north': (3, 14)})}
# Thổ rìu nữ làm lại 15/12 (pixminimax, cầm rìu to hai tay)
for _d, _m in (('j1', 'j_muot'), ('j2', 'jj_muot'), ('j3', 'jjj_muot'), ('k', 'k_muot')):
    for _h in ('east', 'south', 'north'):
        _p = f'{G}tho_riu_nu/{_m}/sach/{_h}'
        if os.path.isdir(_p): GHEP[('tho_riu_nu', _d, _h)] = [(_m, list(range(len(os.listdir(_p)))))]
TRUNG['tho_riu_nu'] = {'j1': {'east': 6, 'south': 5, 'north': 6}, 'j2': {'east': 8, 'south': 8, 'north': 9},
                       'j3': {'east': 5, 'south': 6, 'north': 5}, 'k': {'east': 7, 'south': 6, 'north': 4},
                       'hat': ('j2', {'east': 2, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (2, 12), 'south': (2, 12), 'north': (2, 12)})}

# Thủy trượng nam làm lại 15/12 (đánh xa, đòn nối liền: khung 0 = thế đứng, khung vào khai ở VAO_* trong combo .gd)
for _d, _m in (('j1', 'j_phep'), ('j2', 'jj_lien'), ('j3', 'jjj_lien'), ('k', 'k_lien')):
    for _h in ('east', 'south', 'north'):
        _p = f'{G}thuy_truong/{_m}/sach/{_h}'
        if os.path.isdir(_p): GHEP[('thuy_truong', _d, _h)] = [(_m, list(range(len(os.listdir(_p)))))]
TRUNG['thuy_truong'] = {'j1': {'east': 5, 'south': 4, 'north': 6}, 'j2': {'east': 8, 'south': 5, 'north': 8},
                        'j3': {'east': 7, 'south': 7, 'north': 6}, 'k': {'east': 8, 'south': 8, 'north': 7},
                        'hat': ('j2', {'east': 5, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (2, 12), 'south': (1, 11), 'north': (2, 12)})}


# Thủy trượng nữ làm lại 15/12 (múa trăng, đánh xa, đòn nối liền). K bay lên giơ trượng cao hơn ô 150 nên dùng ô riêng
for _d, _m in (('j1', 'j_trang'), ('j2', 'jj_xoay'), ('j3', 'jjj_song'), ('k', 'k_lien')):
    for _h in ('east', 'south', 'north'):
        _p = f'{G}thuy_truong_nu/{_m}/sach/{_h}'
        if os.path.isdir(_p): GHEP[('thuy_truong_nu', _d, _h)] = [(_m, list(range(len(os.listdir(_p)))))]
TRUNG['thuy_truong_nu'] = {'j1': {'east': 6, 'south': 6, 'north': 6}, 'j2': {'east': 8, 'south': 6, 'north': 5},
                           'j3': {'east': 6, 'south': 7, 'north': 6}, 'k': {'east': 6, 'south': 6, 'north': 6},
                           'hat': ('j2', {'east': 4, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (2, 12), 'south': (2, 12), 'north': (2, 12)})}
# Thủy quạt nữ làm lại 15/12 (quạt tròn, đánh gần, đòn nối liền): J hất dọc, JJ quét vòng quanh người, JJJ nhảy áp quạt xuống đất gọi sen nước, K thiên nga
for _d, _m in (('j1', 'j_mua'), ('j2', 'jj_vanh'), ('j3', 'jjj_sen'), ('k', 'k_thien_nga')):
    for _h in ('east', 'south', 'north'):
        _p = f'{G}thuy_quat/{_m}/sach/{_h}'
        if os.path.isdir(_p): GHEP[('thuy_quat', _d, _h)] = [(_m, list(range(len(os.listdir(_p)))))]
TRUNG['thuy_quat'] = {'j1': {'east': 6, 'south': 6, 'north': 6}, 'j2': {'east': 8, 'south': 8, 'north': 8},
                      'j3': {'east': 10, 'south': 10, 'north': 10}, 'k': {'east': 7, 'south': 7, 'north': 7},
                      'hat': ('j1', {'east': 2, 'south': 2, 'north': 2}), 'dam': ('j2', {'east': (4, 15), 'south': (4, 16), 'north': (4, 16)})}
# Thủy quạt nam làm lại 15/12 (quạt xếp to, đánh gần): J chồm quét ngang, JJ bổ từ trên, JJJ phi quạt bay về tay (quat_bay.gd), K xuống tấn đẩy lốc
for _d, _m in (('j1', 'j_dam'), ('j2', 'jj_bo'), ('j3', 'jjj_phi'), ('k', 'k_day')):
    for _h in ('east', 'south', 'north'):
        _p = f'{G}thuy_quat_nam/{_m}/sach/{_h}'
        if os.path.isdir(_p): GHEP[('thuy_quat_nam', _d, _h)] = [(_m, list(range(len(os.listdir(_p)))))]
TRUNG['thuy_quat_nam'] = {'j1': {'east': 5, 'south': 5, 'north': 6}, 'j2': {'east': 6, 'south': 6, 'north': 6},
                          'j3': {'east': 5, 'south': 5, 'north': 5}, 'k': {'east': 7, 'south': 7, 'north': 7},
                          'hat': ('j2', {'east': 2, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (2, 14), 'south': (2, 16), 'north': (3, 15)})}
# Hỏa đại đao nam làm lại 15/12 (đao to hai tay, đòn nối liền): J quét ngang, JJ xoay người hất lên, JJJ nhảy bổ nứt đất (hoa_dai_dao_nut.png), K xoay đao rồi đâm gọi Hỏa long
for _d, _m in (('j1', 'j_quet'), ('j2', 'jj_hat'), ('j3', 'jjj_bo'), ('k', 'k_dam')):
    for _h in ('east', 'south', 'north'):
        _p = f'{G}hoa_dai_dao/{_m}/sach/{_h}'
        if os.path.isdir(_p): GHEP[('hoa_dai_dao', _d, _h)] = [(_m, list(range(len(os.listdir(_p)))))]
TRUNG['hoa_dai_dao'] = {'j1': {'east': 6, 'south': 6, 'north': 6}, 'j2': {'east': 8, 'south': 8, 'north': 7},
                        'j3': {'east': 7, 'south': 6, 'north': 6}, 'k': {'east': 8, 'south': 8, 'north': 8},
                        'hat': ('j2', {'east': 4, 'south': 4, 'north': 3}), 'dam': ('j1', {'east': (2, 14), 'south': (2, 15), 'north': (2, 14)})}
# Hỏa đại đao nữ làm lại 16/12 (đòn nối liền): J xoay đao rồi chém chéo xuống, JJ quét sát đất một vòng, JJJ bật lên thả phượng hoàng lửa (phuong_hoang.gd), K xoay gót cắm đao gọi Hỏa long
for _d, _m in (('j1', 'j_lien'), ('j2', 'jj_quet_dat'), ('j3', 'jjj_phuong'), ('k', 'k_cam_dao')):
    for _h in ('east', 'south', 'north'):
        _p = f'{G}hoa_dai_dao_nu/{_m}/sach/{_h}'
        if os.path.isdir(_p): GHEP[('hoa_dai_dao_nu', _d, _h)] = [(_m, list(range(len(os.listdir(_p)))))]
TRUNG['hoa_dai_dao_nu'] = {'j1': {'east': 7, 'south': 7, 'north': 7}, 'j2': {'east': 8, 'south': 7, 'north': 7},
                           'j3': {'east': 7, 'south': 7, 'north': 8}, 'k': {'east': 8, 'south': 8, 'north': 8},
                           'hat': ('j3', {'east': 2, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (2, 15), 'south': (2, 15), 'north': (2, 15)})}
# Thổ đàn nam làm lại 16/12 (đánh xa, đòn nối liền): J chém tay qua dây, JJ dựng đàn vuốt xuống, JJJ nhảy đập đàn (3 sóng âm: song_dan.gd), K ngồi bay gảy đàn gọi đàn trời (thien_am.gd)
for _d, _m in (('j1', 'j_quet_day'), ('j2', 'jj_dung_dan'), ('j3', 'jjj_nhay_dap'), ('k', 'k_thien_am')):
    for _h in ('east', 'south', 'north'):
        _p = f'{G}tho_dan_nam/{_m}/sach/{_h}'
        if os.path.isdir(_p): GHEP[('tho_dan_nam', _d, _h)] = [(_m, list(range(len(os.listdir(_p)))))]
TRUNG['tho_dan_nam'] = {'j1': {'east': 7, 'south': 6, 'north': 6}, 'j2': {'east': 6, 'south': 7, 'north': 7},
                        'j3': {'east': 7, 'south': 7, 'north': 7}, 'k': {'east': 15, 'south': 15, 'north': 15},
                        'hat': ('j3', {'east': 2, 'south': 2, 'north': 2}), 'dam': ('j1', {'east': (2, 14), 'south': (2, 14), 'north': (2, 14)})}
# Thổ đàn nữ làm lại 16/12 (đánh xa, đòn nối liền): J phản đàn thả hoa âm, JJ xoay rồi quỳ thả hoa lớn, JJJ bay lướt thả bướm vàng (song_dan.gd), K ôm đàn như tỳ bà gọi đàn trời (thien_am.gd, chung với nam)
for _d, _m in (('j1', 'j_phan_dan'), ('j2', 'jj_xoay_quy'), ('j3', 'jjj_phi_thien'), ('k', 'k_ty_ba')):
    for _h in ('east', 'south', 'north'):
        _p = f'{G}tho_dan_nu/{_m}/sach/{_h}'
        if os.path.isdir(_p): GHEP[('tho_dan_nu', _d, _h)] = [(_m, list(range(len(os.listdir(_p)))))]
TRUNG['tho_dan_nu'] = {'j1': {'east': 7, 'south': 7, 'north': 7}, 'j2': {'east': 9, 'south': 8, 'north': 8},
                       'j3': {'east': 8, 'south': 7, 'north': 7}, 'k': {'east': 15, 'south': 15, 'north': 15},
                       'hat': ('j3', {'east': 2, 'south': 1, 'north': 2}), 'dam': ('j1', {'east': (2, 14), 'south': (2, 14), 'north': (2, 14)})}
# Mộc cung nam làm lại 17/12 (tools/cung_nhin.py): mặt nhìn dọc theo mũi tên ở cả J JJ JJJ K; JJJ nhìn xuống không còn chĩa tên ngang; K ngửa đầu nhìn trời
for _d, _m in (('j1', 'j_nhin'), ('j2', 'jj_nhin'), ('j3', 'jjj_nhin'), ('k', 'k_nhin')):
    for _h in ('east', 'south', 'north'):
        for _n in ('moc_cung', 'moc_cung_nu'):
            _p = f'{G}{_n}/{_m}/sach/{_h}'
            if os.path.isdir(_p): GHEP[(_n, _d, _h)] = [(_m, list(range(len(os.listdir(_p)))))]
TRUNG['moc_cung'] = {'j1': {'east': 2, 'south': 2, 'north': 2}, 'j2': {'east': 2, 'south': 2, 'north': 2},
                     'j3': {'east': 9, 'south': 7, 'north': 10}, 'k': {'east': 7, 'south': 6, 'north': 9},
                     'hat': ('j2', {'east': 0, 'south': 0, 'north': 0}), 'dam': ('j1', {'east': (0, 9), 'south': (0, 9), 'north': (0, 9)})}
TRUNG['moc_cung_nu'] = {**TRUNG['moc_cung'], 'j3': {'east': 9, 'south': 6, 'north': 10}, 'k': {'east': 8, 'south': 6, 'north': 5}}      # cung nữ: cùng cách làm, nhìn thẳng cầm cung ngang
NGUC = {}      # bắn thẳng về phía người xem: chớp nằm ở mấy phần chiều cao người (mặc định 0.45, cung nam mới hạ xuống ngực cho khỏi che mặt)
NGUC['moc_cung'] = NGUC['moc_cung_nu'] = 0.62
CHOP['moc_cung'] = CHOP['moc_cung_nu'] = {'k': {'east': 'cheo', 'south': 'up', 'north': 'up'}}
# nhịp khung riêng (đòn gảy đàn dài hơn nhịp chém thường)
GIO_RIENG = {('tho_dan_nam', 'k'): [0.06, 0.05, 0.05] + [0.045] * 12 + [0.07, 0.08, 0.09, 0.1, 0.09, 0.08, 0.08, 0.08]}
GIO_RIENG[('tho_dan_nu', 'k')] = GIO_RIENG[('tho_dan_nam', 'k')]
from don_riu_nam_gio import GIO as _GR
for _d in ('j1', 'j2', 'j3'): GIO_RIENG[('tho_riu', _d)] = _GR[_d]
GIO_RIENG[('tho_riu', 'hat')], GIO_RIENG[('tho_riu', 'dam')] = _GR['j2'][4:], _GR['j1'][3:15]
# ô riêng (cỡ ô, chân x, chân y); game dời hình theo hằng O_LECH = (chân y - cỡ/2) - 37 ghi trong combo .gd
O_RIENG = {'thuy_truong_nu': (172, 86, 150), 'thuy_quat': (180, 90, 164), 'thuy_quat_nam': (180, 90, 150), 'hoa_dai_dao': (264, 132, 200), 'hoa_dai_dao_nu': (264, 132, 200), 'tho_dan_nam': (192, 96, 144), 'tho_dan_nu': (172, 86, 140), 'tho_riu': (264, 132, 200)}


def khung(nv, don, h):
    if (nv, don, h) in GHEP: return [khung_tho(nv, d, h)[k] for d, ks in GHEP[(nv, don, h)] for k in ks]
    return khung_tho(nv, don, h)


def khung_tho(nv, don, h):
    p = f'{G}{nv}/{don}/sach/{h}'
    return [Image.open(f'{p}/{f}').convert('RGBA') for f in sorted(os.listdir(p))]


def chan(im):
    m = np.array(im)[..., 3] > 127; ys, xs = np.nonzero(m); y = ys.max()
    return int(round(xs[ys >= y - 2].mean())), int(y)


def gio(n, tr, vung=0.045):
    vung = round(min(vung, 0.36 / max(tr, 1)), 3)      # lấy đà tối đa 0,36 giây
    return [vung] * tr + [0.05] + [round(min(0.06 + 0.015 * i, 0.12), 3) for i in range(n - tr - 1)]


VC = 240; VD = (VC - CW) // 2      # ô lớp hiệu ứng 240, cùng tâm với ô nhân vật 150


def mui(t, huong, nguc=0.45):
    """Đầu mũi tên trong ô đã đặt: điểm xa nhất theo hướng bắn (giữa ngực nếu bắn thẳng về phía người xem)."""
    a = np.array(t)[..., 3] > 127; ys, xs = np.nonzero(a)
    if huong == 'left': k = xs.argmin(); return int(xs[k]) + 3, int(ys[k])
    if huong == 'right': k = xs.argmax(); return min(int(xs[k]) - 20, VC - VD - 100), int(ys[k])     # lùi về cung: vòng sáng trôi sang phải không bị cắt mép ô
    if huong == 'cheo': k = (xs + ys).argmin(); return int(xs[k]) + 3, int(ys[k]) + 2      # tên chĩa chéo lên trái
    if huong == 'up': k = ys.argmin(); return int(xs[k]), int(ys[k]) + 3
    return int(round(xs.mean())), int(ys.min() + nguc * (ys.max() - ys.min()))


def chop(nv, V, j, don, h, o_hang, tr, COT):
    """Dán chuỗi chớp cũ (9 khung) vào hàng j của lớp hiệu ứng, vòng sáng rơi đúng khung trúng."""
    goc = don if don in ('j1', 'j2', 'j3', 'k') else ('j2' if don == 'hat' else 'j1')
    mac = {'east': 'left', 'south': 'down', 'north': 'up'}[h]
    huong = CHOP[nv].get(goc, {}).get(h, mac)
    if huong == 'right' and h == 'east': huong = 'left'
    mx, my = mui(o_hang[max(tr - 1, 0)], huong, NGUC.get(nv, 0.45))
    co = [False] * len(o_hang)
    for t in range(len(o_hang)):
        s_ = 6 + t - tr
        if not 1 <= s_ <= 9: continue
        f = Image.open(f'{G}{nv}/chop/cu_{s_:02d}.png').convert('RGBA')
        L = Image.new('RGBA', (2 * VC, 2 * VC)); L.paste(f, (VC - 91, VC - 130), f)     # tâm chớp ở giữa
        if huong == 'right': L = ImageOps.mirror(L)
        elif huong == 'cheo': L = L.rotate(-40, Image.NEAREST)
        elif huong == 'up': L = L.rotate(-90, Image.NEAREST)
        elif huong == 'down': L = L.rotate(90, Image.NEAREST)
        x, y = mx + VD - VC, my + VD - VC
        o = Image.new('RGBA', (VC, VC)); o.alpha_composite(L.crop((-x, -y, -x + VC, -y + VC)))
        V.alpha_composite(o, (t * VC, j * VC)); co[t] = True
    return co


# Dời thêm (ngang, dọc) để khung đầu của đòn đứng trùng chỗ lúc đứng yên: điểm chân tự dò hay bị vũ khí chúc xuống đất kéo lệch
# (Kim kiếm nữ nhảy 22 điểm ảnh và bị nhấc khỏi đất). Đo bằng tools/soat_chan.py + xem phóng to.
LECH = {'kim_giao': {'east': (5, 0)}, 'moc_cung': {'east': (-3, 0)}, 'kim_kiem': {'south': (-22, 7)}, 'kim_kiem_nam': {'north': (-8, 0)},
        'moc_cung_nu': {'east': (6, 0), 'south': (8, 0), 'north': (6, 0)},
        'hoa_dai_dao': {'east': (10, 1), 'north': (-9, -1)}, 'hoa_dai_dao_nu': {'east': (10, 0)},
        'hoa_tieu4': {'east': (-7, 4), 'south': (-5, 3), 'north': (5, 1)},
        'hoa_tieu4_nam': {'east': (8, 0), 'south': (11, 0), 'north': (10, 1)},
        'tho_dan_nam': {'east': (6, 0), 'south': (8, 0), 'north': (8, 0)}, 'tho_dan_nu': {'east': (6, 0), 'south': (7, 0), 'north': (6, 0)},
        'tho_riu': {'east': (5, 2), 'south': (-6, 2)}, 'tho_riu_nu': {'east': (6, 2)}}


def lam(nv):
    global CW, CX, CY
    CW, CX, CY = O_RIENG.get(nv, (150, 75, 112))
    T = TRUNG[nv]; hang = []          # (khung, trung)
    for gh, h in THE:
        for don in ('j1', 'j2', 'j3'): hang.append((don, h, khung(nv, don, h), T[don][h]))
    for gh, h in THE: hang.append(('k', h, khung(nv, 'k', h), T['k'][h]))
    for gh, h in THE:
        a = T['hat'][1][h]; fs = khung(nv, T['hat'][0], h)
        hang.append(('hat', h, fs[a:], T[T['hat'][0]][h] - a))
    for gh, h in THE:
        a, b = T['dam'][1][h]; fs = khung(nv, T['dam'][0], h)
        hang.append(('dam', h, fs[a:b + 1], T[T['dam'][0]][h] - a))
    # giữ đủ 3 khung sau khung trúng (để J sau cắt đòn trước): thiếu thì giữ thế khung cuối
    hang = [(d, h, fs + [fs[-1]] * max(0, tr + 4 - len(fs)), tr) for d, h, fs, tr in hang]
    COT = max(16, max(len(fs) for _, _, fs, _ in hang))
    cu = Image.open(f'chien_dau/{nv}_combo.png').convert('RGBA')
    C = Image.new('RGBA', (COT * CW, 20 * CW))
    if NGA.get(nv):     # hàng 18: trúng đòn, trúng đòn, quỵ, nằm (gen hướng ngang, lật sang trái)
        goc_cu = nv in ('moc_cung', 'moc_cung_nu')      # khung trúng đòn/ngã vẽ cùng cỡ với j1 cũ, không phải j_nhin: lấy mốc chân của j1 cũ
        g0 = ImageOps.mirror((khung_tho if goc_cu else khung)(nv, 'k' if nv == 'tho_riu' else 'j1', 'east')[0]); cx, cy = chan(g0)
        lx, ly = (0, 0) if nv == 'moc_cung' else LECH.get(nv, {}).get('east', (0, 0))
        for i, (don, k) in enumerate(NGA[nv]):
            im = Image.open(f'{G}{nv}/{don}/lan{lan(nv, don)}/east/{k:02d}.png').convert('RGBA')
            x = np.array(im).astype(int); xanh = (x[..., 3] > 0) & (x[..., 2] > x[..., 0] + 40) & (x[..., 1] > x[..., 0] + 20)
            if nv.startswith('thuy'): xanh[:] = False      # áo xanh, trượng bạc: đừng tẩy màu nước
            x[xanh, 3] = 0; im = ImageOps.mirror(Image.fromarray(x.astype(np.uint8)))
            from chieu_gen import sach; im = sach(im, __import__('don_gen').HE.get(nv, 'kim'))
            nx, ny = cx, cy
            if don.endswith('2'):      # trung2 / nga2: khung ảnh cỡ riêng -> canh theo khung 0 của chính nó, bỏ vụn rời AI vẽ thêm
                from scipy import ndimage
                nx, ny = chan(ImageOps.mirror(Image.open(f'{G}{nv}/{don}/lan{lan(nv, don)}/east/00.png').convert('RGBA')))
                y_ = np.array(im); l_, n_ = ndimage.label(y_[..., 3] > 0, structure=np.ones((3, 3)))
                lon = int(ndimage.sum(y_[..., 3] > 0, l_, range(1, n_ + 1)).argmax()) + 1
                for k_ in range(1, n_ + 1):      # giữ giọt nước lơ lửng trong vầng trăng (Thủy trượng nữ)
                    c_ = y_[l_ == k_][:, :3].mean(0)
                    if k_ != lon and not (nv == 'thuy_truong_nu' and (l_ == k_).sum() > 8 and c_[2] > 120): y_[l_ == k_, 3] = 0
                im = Image.fromarray(y_)
            nx -= lx; ny -= ly
            b_ = im.getbbox(); x_ = CX - nx; x_ = max(x_, -b_[0]); x_ = min(x_, CW - b_[2])     # vũ khí dài: nhích vào cho khỏi lấn ô bên
            C.alpha_composite(im.crop(b_), (i * CW + x_ + b_[0], 18 * CW + CY - ny + b_[1]))
    else: C.paste(cu.crop((0, 18 * CW, cu.width, 19 * CW)), (0, 18 * CW))
    # hàng 19 (lướt): khung chạy 0,4,8,12 của tấm đi lại hiện tại (ô 112, chân (56,88)), ngang/xuống/lên
    D = Image.open(f'nhan_vat/{nv}_di_chuyen.png').convert('RGBA')
    od = D.height // 9        # ô tấm đi lại khác nhau: 112, 128 (Thổ rìu nữ), 144 (Hỏa tiêu nam); chân luôn ở tâm ô + 32
    for hh, hang_di in enumerate((8, 7, 6)):
        for i in range(4):
            o = D.crop((i * 4 * od, hang_di * od, (i * 4 + 1) * od, (hang_di + 1) * od))
            t = Image.new('RGBA', (CW, CW)); t.paste(o, (CX - od // 2, CY - od // 2 - 32), o)
            C.alpha_composite(t, ((hh * 4 + i) * CW, 19 * CW))
    cat = 0; DON = []; V = Image.new('RGBA', (COT * VC, 18 * VC)) if nv in CHOP or os.path.isdir(f'{G}{nv}/j1/vet') else None
    for j, (don, h, fs, tr) in enumerate(hang):
        lat = h == 'east'
        nguon = {'hat': T['hat'][0], 'dam': T['dam'][0]}.get(don, don)     # mốc chân = khung đầu của chính đòn đó (mỗi lần gen có khung ảnh cỡ khác)
        g0 = khung(nv, nguon, h)[0]; cx, cy = chan(ImageOps.mirror(g0) if lat else g0)
        lx, ly = LECH.get(nv, {}).get(h, (0, 0)); cx -= lx; cy -= ly
        o_hang = []
        for i, im in enumerate(fs):
            if lat: im = ImageOps.mirror(im)
            b = im.getbbox(); x_ = CX - cx      # vũ khí dài lòi khỏi ô vài điểm ảnh ở khung vươn xa nhất: nhích khung đó vào cho khỏi cụt
            if x_ + b[0] < 0: x_ += min(10, -(x_ + b[0]))
            elif x_ + b[2] > CW: x_ -= min(10, x_ + b[2] - CW)
            t = Image.new('RGBA', (CW, CW)); t.paste(im, (x_, CY - cy), im); o_hang.append(t)
            _c = int((np.array(im)[..., 3] > 127).sum() - (np.array(t)[..., 3] > 127).sum()); cat += _c
            if _c: print("  cat hang", j, "khung", i, _c)
            C.alpha_composite(t, (i * CW, j * CW))
        n = len(fs); assert tr < n - 3, (don, h, tr, n)
        co = chop(nv, V, j, don, h, o_hang, tr, COT) if nv in CHOP else [False] * n
        if V is not None and os.path.isdir(f'{G}{nv}/{nguon}/vet/{h}'):      # vệt đã vẽ sẵn ô 240, chân (120,157)
            a_ = {'hat': T['hat'][1][h], 'dam': T['dam'][1][h][0] if don == 'dam' else 0}.get(don, 0)
            for i in range(n):
                q_ = f'{G}{nv}/{nguon}/vet/{h}/{a_ + i:02d}.png'; v_ = Image.open(q_).convert('RGBA') if os.path.exists(q_) else None
                if v_ is not None and v_.getbbox(): co[i] = True; V.alpha_composite(ImageOps.mirror(v_) if lat else v_, (i * VC, j * VC))
        DON.append('\t{gio = %s, vet = %s, truoc = true, trung = %d, gong = [0, 1], vao_gong = %d, vao_phan = 0},'
                   % (GIO_RIENG.get((nv, don)) or gio(n, tr), str(co).lower(), tr, min(1, tr - 1)))
    print(nv, 'pixel bị cắt', cat, 'COT', COT)
    luu(C, f'chien_dau/{nv}_combo.png'); khoi(C, f'chien_dau/{nv}_combo_khoi.png')
    # .gd: giữ hằng cũ (CHIEU, MAU...), thay COT và 18 dòng đầu của DON, giữ 2 dòng cuối (ngã, lướt) nếu có
    s = open(f'chien_dau/{nv}_combo.gd', encoding='utf8').read()
    s = re.sub(r'const COT := \d+', f'const COT := {COT}', s)
    dau, than = s.split('const DON := [\n'); dong, duoi = than.split('\n]', 1)
    dong = dong.split('\n'); giu = dong[18:]
    s = dau + 'const DON := [\n' + '\n'.join(DON + giu) + '\n]' + duoi
    if nv in O_RIENG:
        s = re.sub(r'const O_LECH := \d+\n', '', s).replace('const HANG := 20\n', f'const HANG := 20\nconst O_LECH := {CY - CW // 2 - 37}\n', 1)
    if 'don_ghep' not in s: s = s.replace('Do tools/nhan_vat_pixellab.py tu tao', 'Do tools/nhan_vat_pixellab.py tu tao (hang 0-19: tools/don_ghep.py)')
    open(f'chien_dau/{nv}_combo.gd', 'w', encoding='utf8', newline='\n').write(s)
    vet = f'chien_dau/{nv}_combo_vet.png'
    if V is not None: luu(V, vet); print('vet mới', V.size)
    print('xong', C.size, 'vet cũ giữ nguyên' if os.path.exists(vet) and V is None else '')


if __name__ == '__main__':
    lam(sys.argv[1])
