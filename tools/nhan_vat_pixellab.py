"""Dua nhan vat ve hoan toan tren PixelLab (tai ZIP ve gen_ai/ket_qua/...) vao game thanh nhan vat choi duoc.
   python tools/nhan_vat_pixellab.py kim_giao   (o thu muc project)
   -> nhan_vat/<ten>_di_chuyen.png (+_khoi)  : o 112x112, chan o (56,88), 16 khung moi hang
      chien_dau/<ten>_combo.png (+_khoi), chien_dau/<ten>_combo.gd : o 150, chan o (75,112), cung thu tu hang voi combo.gd
      chien_dau/<ten>_combo_vet.png : lop hieu ung, o 240, chan o (120,157) (cung tam voi o 150)
   Don danh ve rieng 3 goc: trai (west), xuong (south), len (north) -> nhan vat quay mat ve phia danh.
   Them nhan vat: them 1 muc vao BO, roi them 1 dong vao BO_HINH trong nhan_vat/nhan_vat.gd."""
import os,sys,json,shutil
import numpy as np
from PIL import Image, ImageChops
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nhan_vat_kho import luu,khoi
GOC=os.getcwd()

# Don danh: (hoat canh, cac khung, gio tung khung, khung trung dich, hieu ung).
#   hoat canh: ten chung cho 3 huong, hoac {huong: ten} khi moi huong mot ten.
#   hieu ung: (ten hieu ung trong thu muc vfx, khung hieu ung luc trung) hoac None.
# Bam J lien tuc thi don sau cat don truoc tu khung (so khung - 3): khung trung phai som hon.
def don(ten,ks,gio,tr,hu=None): return (ten,list(ks),gio if isinstance(gio,list) else [gio]*len(ks),tr,hu)
# Don ve rieng tung goc: moi huong (cac khung, khung PixelLab luc trung). Gio tu tinh: nhanh truoc trung, cham dan sau trung.
def dg(ten,goc,hu=None,vung=0.045):
    r={}
    for h,g in goc.items():
        ks,kt=g[0],g[1]; tr=g[2] if len(g)>2 else list(ks).index(kt); n=len(ks)
        gio=[vung]*tr+[0.05]+[round(min(0.06+0.015*i,0.12),3) for i in range(n-tr-1)]
        r[h]=(list(ks),gio,tr,kt)
    return ('dg',ten,r,hu)
J1G={'north':'J1_dam_len','south':'J1_dam_3huong','west':'J1_dam_3huong'}   # J1 nam giao: moi huong mot hoat canh
BO={
 # Nuoc Kim, nam cam giao (PixelLab 90576756-249a-41e6-8c82-facc525b14be)
 'kim_giao':dict(
    dl='gen_ai/ket_qua/kim/nam_giao_v3/dl_kvk', trang_thai='Idle', vfx='gen_ai/ket_qua/kim/vfx',
    them={'CHIEU':'"bach_diem"','MAU':'Color(1.25, 0.95, 0.4)'},   # K: bong giao vang dam lien hoan, giao vang khong lo bay xuyen
    # dung / di / chay gen tren than khong vu khi, giao gan co dinh tung khung (tools/vu_khi_lung.py)
    ghep=dict(khong='Khong_vu_khi',anim=['dung8','di16','chay16','trung_don2']), sach=('trung_don2',),
    di=[['dung8']*3,['di16']*3,['chay16']*3],
    # Bo don moi 12-16 khung (tai khoan PixelLab moi, nhan vat 8acd4ad9): JJ/JJJ/K bat dau tu khung cuoi J1
    # cac thu muc *_s: da bo manh vun AI (gen_ai/ket_qua/tho/xoa_vet.py chi_manh); khung co vet cong AI thi bo han
    goc={'west':('J1m_dam_ngang_s',12),'south':('J1m_dam_xuong_s',12),'north':('J1m_dam_len2_s',12)},
    # rut giao, dam thang
    j1=dg({'west':'J1m_dam_ngang_s','south':'J1m_dam_xuong_s','north':'J1m_dam_len2_s'},
          {'west':((1,2,3,4,5,6,7,8,9,10,11,12),4),'south':((1,2,3,4,6,7,8,9,10,11,12),6),'north':((1,2,3,7,8,9,10,11,12),7)},('kimv_giao_j1',None)),
    # quet giao ngang
    j2=dg({'west':'J2m_quet_ngang_s','south':'J2m_quet_xuong_s','north':'J2m_quet_len_s'},
          {'west':((1,2,3,4,6,7,8,9,10,11,12),6),'south':((1,2,3,4,6,7,8,9,10,11,12),6),'north':((1,4,5,6,7,8,9,10,11,12),4)},('kimv_giao_j2',None)),
    # nhay len dap giao xuong dat
    j3=dg({'west':'J3m_dap_ngang_s','south':'J3m_dap_xuong_s','north':'J3m_dap_len2_s'},
          {'west':((1,2,3,4,5,6,9,10,11,12),9),'south':((1,2,3,4,6,7,8,9,10,11,12),6),'north':((1,2,3,4,6,7,8,9,10,11,12),6)},('kimv_giao_j3',None)),
    # bach diem thuong: dam lien hoan, nhat cuoi manh nhat
    chieu=dg({'west':'Km_bach_diem_ngang_s','south':'Km_bach_diem_xuong_s','north':'Km_bach_diem_len_s'},
             {'west':(tuple(range(1,17)),13),'south':(tuple(range(1,17)),12),'north':((1,2,3,4,5,6,7,8,9,10,14,15,16),10)},('kimv_giao_chieu',None),0.06),
    hat=dg({'west':'J2m_quet_ngang_s','south':'J2m_quet_xuong_s','north':'J2m_quet_len_s'},
           {'west':((3,4,6,7,8,9,10,12),6),'south':((3,4,6,7,8,9,10,12),6),'north':((1,4,5,6,7,8,10,12),4)},('kimv_giao_hat',None)),
    dam=dg({'west':'J1m_dam_ngang_s','south':'J1m_dam_xuong_s','north':'J1m_dam_len2_s'},
           {'west':((3,4,5,6,8,10),4),'south':((4,6,7,8,9,11),6),'north':((3,7,8,9,10,11),7)},('kimv_giao_dam',None)),
    nga=[('trung_don2',4),('trung_don2',6),('nga2',3),('nga2',6)],
 ),
 # Nuoc Kim, nu cam kiem (PixelLab moi 8c45647a, trang thai "Kiem_sau_lung")
 'kim_kiem':dict(
    dl='gen_ai/ket_qua/kim/nu_kiem_v3/dl_kvk', trang_thai='Kiem_sau_lung', vfx='gen_ai/ket_qua/kim/vfx',
    them={'CHIEU':'"kim_quang"','MAU':'Color(1.25, 0.95, 0.4)'},   # K: 8 phi kiem vang xoay quanh nguoi roi tu lao vao quai
    # di chuyen gen tren than khong vu khi, kiem gan co dinh tung khung (tools/vu_khi_lung.py)
    ghep=dict(khong='Khong_vu_khi',anim=['dung8','di16','chay16','trung_don2']), sach=('trung_don2',),
    di=[['dung8']*3,['di16']*3,['chay16']*3],
    goc={'west':('J1m_chem_ngang2_s',12),'south':('J1m_chem_xuong_s',12),'north':('J1m_chem_len2_s',12)},
    # rut kiem, chem cheo
    j1=dg({'west':'J1m_chem_ngang2_s','south':'J1m_chem_xuong_s','north':'J1m_chem_len2_s'},
          {'west':((1,2,3,4,5,8,9,10,11,12),8),'south':((1,2,3,4,6,7,8,9,10,11,12),6),'north':((1,2,3,4,6,7,8,9,10,11,12),6)},('kimv_kiem_j1',None)),
    # vat kiem tu duoi len
    j2=dg({'west':'J2m_vat_ngang_s','south':'J2m_vat_xuong_s','north':'J2m_vat_len2_s'},
          {h:((1,2,3,4,7,8,9,10,11,12),7) for h in ('west','south','north')},('kimv_kiem_j2',None)),
    # xoay nguoi chem vong, nhat cuoi manh
    j3=dg({'west':'J3m_xoay_ngang_s','south':'J3m_xoay_xuong_s','north':'J3m_xoay_len_s'},
          {'west':((1,2,3,4,5,6,8,9,10,11,12),8),'south':((1,2,3,4,8,9,10,11,12),8),'north':((1,2,3,4,8,9,10,11,12),8)},('kimv_kiem_j3',None)),
    # kim quang: gio kiem qua dau, nhay bo xuong
    chieu=dg({'west':'Km_kim_quang_ngang_s','south':'Km_kim_quang_xuong_s','north':'Km_kim_quang_len_s'},
             {'west':((1,2,3,4,5,6,7,10,11,12,13,14,15,16),10),'south':((1,2,3,4,5,6,7,8,11,12,13,14,15,16),11),
              'north':((1,2,3,4,5,6,7,8,11,12,13,14,15,16),11)},('kimv_kiem_chieu',None),0.06),
    hat=dg({'west':'J2m_vat_ngang_s','south':'J2m_vat_xuong_s','north':'J2m_vat_len2_s'},
           {h:((3,4,7,8,9,10,12),7) for h in ('west','south','north')},('kimv_kiem_hat',None)),
    dam=dg({'west':'J1m_chem_ngang2_s','south':'J1m_chem_xuong_s','north':'J1m_chem_len2_s'},
           {'west':((4,5,8,9,10,11),8),'south':((4,6,7,8,9,10),6),'north':((4,6,7,8,9,10),6)},('kimv_kiem_dam',None)),
    nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)],
 ),
 # Nuoc Moc, nam cam cung (PixelLab 22c9f249-53a0-482d-804b-ffe6e0917aca): ban xa, mui ten bay that trong game
 'moc_cung':dict(
    dl='gen_ai/ket_qua/moc/nam_cung/dl_kvk', trang_thai='Idle', vfx='gen_ai/ket_qua/moc/vfx',
    ghep=dict(khong='Khong_vu_khi',anim=['dung8','di16','chay16','trung_don2']),
    di=[['dung8']*3,['di16']*3,['chay16']*3],
    goc={'west':('J1_ban',10),'south':('J1_ban_xuong_pmm',12),'north':('J1_ban_len2',12)},
    sach=('trung_don2','J1_ban','J1_ban_xuong_pmm','J1_ban_len2','J2_song_tien','J2_song_tien-45df3bb1','J2_song_tien_len',
          'J3_ban_tu_luc-51e2064b','J3_tu_luc_xuong','J3_tu_luc_len','K_mua_ten','K_mua_ten_xuong'),
    loc_bang=('J2_song_tien-45df3bb1','J3_tu_luc_xuong','J3_tu_luc_len','K_mua_ten','K_mua_ten_xuong','trung_don2'),
    doi_vet={'south':(0,-24),'north':(6,18)}, tach_sau=True, mo_mep=22,
    them={'BAN_XA':'true','KHI':'"ten_khi"','ROI':'"ten"','CHIEU':'"pha_lam"','MAU':'Color(0.45, 1.25, 0.5)'},   # K: ten xanh khong lo cam xuong, gai + day leo troi chan
    # keo cung ban mot mui ten
    j1=dg({'west':'J1_ban','south':'J1_ban_xuong_pmm','north':'J1_ban_len2'},
          {'west':((1,2,3,4,6,9,10,8,4,4),10),'south':((1,2,3,4,6,8,10,11,12,12,12),11),'north':((1,2,3,4,5,7,9,10,11,12,12),10)},('cung_ban',10)),
    # rut ten nhanh, song tien: hai mui mot luc
    j2=dg({'west':'J2_song_tien','south':'J2_song_tien-45df3bb1','north':'J2_song_tien_len'},
          {'west':((1,3,4,5,6,7,8,9,10,11,12),9),'south':((1,2,3,4,5,6,7,8,8),5),'north':((1,2,3,4,5,8,9,10,11,12),8)},('cung_song',9)),
    # quy goi tu luc, mot mui xuyen thau
    j3=dg({'west':'J3_ban_tu_luc-51e2064b','south':'J3_tu_luc_xuong','north':'J3_tu_luc_len'},
          {'west':((1,3,5,7,9,10,11,12,13,14,15,16),12),'south':((1,2,3,4,6,8,10,12,13,14,15,16),13),'north':((1,2,3,5,7,9,11,12,13,14,15,16),13)},('cung_tu_luc',12)),
    # mua ten: ban len troi, ten roi xuong cho dich
    chieu=dg({'west':'K_mua_ten','south':'K_mua_ten_xuong','north':'K_mua_ten'},
          {'west':(tuple(range(1,17)),8),'south':((0,5,6,7,8,9,10,11,12,12,12,12),10),'north':(tuple(range(1,17)),9)},('cung_mua_ten',None),0.06),
    hat=dg({'west':'J2_song_tien','south':'J2_song_tien-45df3bb1','north':'J2_song_tien_len'},
          {'west':((5,6,7,8,9,10,11,12),9),'south':((2,3,4,5,6,7,8),5),'north':((3,4,5,8,9,10,11,12),8)},('cung_song',9)),
    dam=dg({'west':'J1_ban','south':'J1_ban_xuong_pmm','north':'J1_ban_len2'},
          {'west':((6,9,10,8,4,4),10),'south':((6,8,10,11,12,12,12),11),'north':((5,7,9,10,11,12,12),10)},('cung_ban',10)),
    nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)],
 ),
 # Nuoc Thuy, nam cam truong ngoc (PixelLab b653ee7b-2154-4dc4-92ad-47d6fab3cbca; khong vu khi 9d8a4dc2-9461-430f-a4d6-f87519701986)
 # Don gen tu hinh xoay dat trong o 128 (dau/), bo cac khung AI ve tia/vet chem (xem gen_ai/ket_qua/thuy/GHI_CHU.md)
 'thuy_truong':dict(
    dl='gen_ai/ket_qua/thuy/nam_truong_v2/dl_kvk', trang_thai='Idle', vfx='gen_ai/ket_qua/thuy/vfx',
    ghep=dict(khong='Khong_vu_khi',anim=['dung8','di16','chay16','chay16_v3','trung_don2'],tu_lam=True),
    di=[['dung8']*3,['di16']*3,['chay16','chay16','chay16_v3']],   # chay ngang: ban v3 (ban pixminimax ve quan xanh ngoc)
    goc={'west':('J1_truong_ngang',12),'south':('J1_truong_xuong',12),'north':('J1_truong_len_v3',12)},
    sach=('trung_don2','J1_truong_ngang','J1_truong_xuong','J2_xoay_ngang','J2_xoay_xuong','J3_cam_ngang','J3_cam_xuong','J3_cam_len',
          'K_thuy_long_ngang','K_thuy_long_xuong','K_thuy_long_len'),
    loc_bang=('trung_don2','J1_truong_ngang','J1_truong_xuong','J2_xoay_ngang','J2_xoay_xuong','J3_cam_ngang','J3_cam_xuong','J3_cam_len',
          'K_thuy_long_ngang','K_thuy_long_xuong','K_thuy_long_len'),
    tach_sau=True,
    them={'KHI':'"thuy_khi"','ROI':'"thuy"','CHIEU':'"thuy_lao"','PHEP_JJ':'true','MAU':'Color(0.45, 0.85, 1.3)'},   # quyen truong: JJ thi phep ba cau nuoc, K Thuy Lao
    # rut truong, dam ngoc ve phia truoc (thi phep)
    j1=dg({'west':'J1_truong_ngang','south':'J1_truong_xuong','north':'J1_truong_len_v3'},
          {'west':((1,2,3,5,6,7,9,10,11,12),9),'south':((1,4,7,8,9,10,11,12),7),'north':((1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12),5)},('truong_dam',9)),
    # thi phep: gio truong ve vong roi chia toi, ba cau nuoc bay hinh quat (game: _phep_cau_nuoc)
    # J2m_phep_*_s: da xoa vet cung xanh AI (scratchpad xoa_cung.py); north bo khung 3-4 con vet
    j2=dg({'west':'J2m_phep_ngang_s','south':'J2m_phep_xuong_s','north':'J2m_phep_len_s'},
          {'west':(tuple(range(1,13)),6),'south':(tuple(range(1,13)),7),'north':((1,2,5,6,7,8,9,10,11,12),5)},None),
    # gio truong cam xuong dat, mach nuoc phun
    j3=dg({'west':'J3_cam_ngang','south':'J3_cam_xuong','north':'J3_cam_len'},
          {'west':((1,2,3,4,7,8,9,10,11,12),7),'south':((1,2,3,4,5,7,8,9,10,11,12),7),'north':((1,2,3,4,5,7,8,9,10,11,12),7)},('truong_dap',7,99)),
    # Thuy Lao: gio truong tu luc, chia toi, nam tay nhac len -> bong nuoc nhot quai (game: thuy_lao, thuy_lao_bong.gd)
    chieu=dg({'west':'Km_thuy_lao_ngang_s','south':'Km_thuy_lao_xuong_s','north':'Km_thuy_lao_len_s'},
          {'west':(tuple(range(1,17)),9),'south':((1,2,3,4,6,7,8,9,10,11,12,13,14,15,16),9),'north':(tuple(range(1,17)),9)},None,0.06),
    hat=dg({'west':'J2m_phep_ngang_s','south':'J2m_phep_xuong_s','north':'J2m_phep_len_s'},
          {'west':((4,5,6,7,8,9,10),6),'south':((4,5,6,7,8,9,10),7),'north':((5,6,7,8,9,10),5)},None),
    dam=dg({'west':'J1_truong_ngang','south':'J1_truong_xuong','north':'J1_truong_len_v3'},
          {'west':((6,7,9,10,11,12),9),'south':((4,7,8,9,10,11),7),'north':((3,4,5,6,8,10),5)},('truong_dam',9)),
    nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)],
 ),
 # Nuoc Thuy, nu cam quat (PixelLab 5163ca79-27fa-4e5b-a6c3-76592332ef2b, o 96; khong vu khi 86243bcd-f0cb-45b0-9a2d-959acdf66f8d)
 # J2/J3/K gen tu khung cuoi J1 (quat da mo) de quat giong nhau moi don
 'thuy_quat':dict(
    dl='gen_ai/ket_qua/thuy/nu_quat_v3/dl_kvk', trang_thai='Idle', vfx='gen_ai/ket_qua/thuy/vfx',
    ghep=dict(khong='Khong_vu_khi',anim=['dung8','di16','chay16','trung_don2'],tu_lam=True),
    di=[['dung8']*3,['di16']*3,['chay16']*3],
    goc={'west':('J1_quat_ngang',12),'south':('J1_quat_xuong',12),'north':('J1_quat_len',12)},
    sach=('trung_don2','J1_quat_ngang','J1_quat_xuong','J1_quat_len','J2_quat_xoay_ngang2','J2_quat_xoay_xuong2','J2_quat_xoay_len2',
          'J3_quat_nhay_ngang2','J3_quat_nhay_xuong2','J3_quat_nhay_len3','K_vu_quat_ngang2','K_vu_quat_xuong2','K_vu_quat_len'),
    loc_bang=('trung_don2',),
    nan_thep=('J1_quat_ngang','J1_quat_xuong','J1_quat_len','J2_quat_xoay_ngang2','J2_quat_xoay_xuong2','J2_quat_xoay_len2',
          'J3_quat_nhay_ngang2','J3_quat_nhay_xuong2','J3_quat_nhay_len3','K_vu_quat_ngang2','K_vu_quat_xuong2','K_vu_quat_len'),
    tach_sau=True,
    noi={'K_noi_ngang':{'west':[('J1_quat_ngang',(1,2,3,4,5,6)),('K_vu_quat_ngang2',(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16))]},
         'K_noi_xuong':{'south':[('J1_quat_xuong',(1,2,3,4,5)),('K_vu_quat_xuong2',(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16))]}},
    them={'KHI':'"thuy_khi"','ROI':'"thuy"','CHIEU':'"bang_phong"','MAU':'Color(0.45, 0.85, 1.3)'},   # K: Bang Phong Toan, loc nuoc bang hut quai
    # rut quat, bung mo, chem cheo
    j1=dg({'west':'J1_quat_ngang','south':'J1_quat_xuong','north':'J1_quat_len'},
          {'west':((1,2,3,4,5,6,7,8,10,11,12,12),10),'south':((1,2,3,4,5,6,8,9,10,11,12),8),'north':((1,2,3,4,5,6,8,9,10,11),8)},('quat_chem',10)),
    # mua xoay mot vong, quat quet ngang
    j2=dg({'west':'J2_quat_xoay_ngang2','south':'J2_quat_xoay_xuong2','north':'J2_quat_xoay_len2'},
          {'west':((1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12),4),'south':((1,2,5,6,7,8,9,10,11,12),7),'north':((1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12),4)},('quat_xoay',4,99)),
    # nhay len, quat manh xuong
    j3=dg({'west':'J3_quat_nhay_ngang2','south':'J3_quat_nhay_xuong2','north':'J3_quat_nhay_len3'},
          {'west':((1,2,3,4,7,8,9,10,11,12),7),'south':((1,2,3,4,5,6,8,9,10,11,12),8),'north':((1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12),9)},('quat_dap',7,99)),
    # vu quat: mua quat tu luc, quet mot dai song lon
    chieu=dg({'west':'K_noi_ngang','south':'K_noi_xuong','north':'K_vu_quat_len'},
          {'west':((0,1,2,3,4,5,7,9,11,12,13,14,15,16,17,18,19,20,21),17),
           'south':((0,1,2,3,4,5,7,9,11,12,15,16,17,18,19,20),15),
           'north':((1,2,3,4,5,6,7,10,11,12,13,15,16),10)},('quat_vu',None),0.06),
    hat=dg({'west':'J2_quat_xoay_ngang2','south':'J2_quat_xoay_xuong2','north':'J2_quat_xoay_len2'},
          {'west':((2,3,4,5,6,7,8),4),'south':((2,5,6,7,8,9,10,11),7),'north':((2,3,4,5,6,7,8),4)},('quat_xoay',4,99)),
    dam=dg({'west':'J1_quat_ngang','south':'J1_quat_xuong','north':'J1_quat_len'},
          {'west':((5,6,7,8,10,11,12,12),10),'south':((5,6,8,9,10,11),8),'north':((5,6,8,9,10,11),8)},('quat_chem',10)),
    nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)],
 ),
 # Nuoc Moc, nu cam truong con (PixelLab 2f6c904d-b61d-4042-b954-4180d5d53147, trang thai "Con_sau_lung")
 'moc_gay':dict(
    dl='gen_ai/ket_qua/moc/nu_gay/dl_kvk', trang_thai='Con_sau_lung', vfx='gen_ai/ket_qua/moc/vfx',
    ghep=dict(khong='Khong_vu_khi',anim=['dung8','di16','chay16','trung_don2']),
    di=[['dung8']*3,['di16']*3,['chay16']*3],
    goc={'west':('J1_rut_con_dam',12),'south':('J1_rut_con_dam-b91a7082',12),'north':('J1_con_dam_len_v3',12)},
    sach=('trung_don2','J1_rut_con_dam','J2_quet_len','J2_quet_xuong2','J3_nhay_dap_con','J3_nhay_dap_con-7f90dba1','J3_nhay_dap_len',
          'K_moc_linh','K_moc_linh_xuong2','K_moc_linh_len'),
    loc_bang=('trung_don2','J1_rut_con_dam','J3_nhay_dap_con','J3_nhay_dap_con-7f90dba1','K_moc_linh','K_moc_linh_xuong2'),
    # chiêu K huong len: xoay con sau lung roi gio cao nhay dap xuong
    tach_sau=True,
    goc_rieng={'J3_nhay_dap_len':('J2_quet_len',12)},
    noi={'K_noi_len':{'north':[('K_moc_linh_len',(1,3,5,7,8)),('J3_nhay_dap_len',(2,3,5,7,8,9,10,11,12))]}},
    them={'KHI':'"moc_khi"','ROI':'"moc"','CHIEU':'"moc_linh"','MAU':'Color(0.45, 1.25, 0.5)'},   # K: cot sang xanh + hai vong re cay troi len hat tung
    # rut con sau lung, dam thang
    j1=dg({'west':'J1_rut_con_dam','south':'J1_rut_con_dam-b91a7082','north':'J1_con_dam_len_v3'},
          {'west':((1,3,4,5,6,7,8,9,10,11,12),9),'south':((1,2,3,4,5,6,7,8,9,11,12),7),'north':((1,2,3,4,5,6,8,10,11,12),5)},('con_dam',9)),
    # xoay con quet ngang
    j2=dg({'west':'J2_xoay_con_quet','south':'J2_quet_xuong2','north':'J2_quet_len'},
          {'west':(tuple(range(1,13)),8),'south':(tuple(range(1,13)),7),'north':(tuple(range(1,13)),4)},('con_quet',8)),
    # nhay len dap con xuong dat
    j3=dg({'west':'J3_nhay_dap_con','south':'J3_nhay_dap_con-7f90dba1','north':'J3_nhay_dap_len'},
          {'west':(tuple(range(1,13)),7),'south':(tuple(range(1,13)),6),'north':(tuple(range(1,13)),8)},('con_dap',7)),
    # moc linh: cam con xuong dat, re cay troi len
    chieu=dg({'west':'K_moc_linh','south':'K_moc_linh_xuong2','north':'K_noi_len'},
          {'west':(tuple(range(1,17)),8),'south':(tuple(range(1,17)),8),'north':(tuple(range(0,14))+(13,13),9)},('con_moc_linh',None),0.06),
    hat=dg({'west':'J2_xoay_con_quet','south':'J2_quet_xuong2','north':'J2_quet_len'},
          {'west':((3,5,6,7,8,9,10,11),8),'south':((3,4,5,6,7,8,9,10),7),'north':((2,3,4,5,6,8,10,12),4)},('con_quet',8)),
    dam=dg({'west':'J1_rut_con_dam','south':'J1_rut_con_dam-b91a7082','north':'J1_con_dam_len_v3'},
          {'west':((7,8,9,10,11,12),9),'south':((5,6,7,8,9,11),7),'north':((3,4,5,6,8,10),5)},('con_dam',9)),
    nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)],
 ),
 # Nuoc Hoa, nam cam dao (PixelLab ff36d81d-a513-438e-8065-d056f81cf884; khong vu khi cbd5895f-d8f2-4bc3-8a46-a7e246848105)
 # Don gen tu hinh xoay dat trong o 128 (bd/); bo khung AI ve vet chem; luoi dao cam tay to van lua nhu luc deo sau lung
 'hoa_dao':dict(
    dl='gen_ai/ket_qua/hoa/nam_dao/dl', trang_thai='Idle', vfx='gen_ai/ket_qua/hoa/vfx',
    ghep=dict(khong='Khong_vu_khi',anim=['dung8','di16','chay16','trung_don2']),
    di=[['dung8']*3,['di16']*3,['chay16']*3],
    goc={'west':('J1_dao_ngang',12),'south':('J1_dao_xuong',12),'north':('J1_dao_len',12)},
    sach=('trung_don2','J1_dao_ngang','J1_dao_xuong','J1_dao_len','J2_dao_ngang','J2_dao_xuong','J2_dao_len_v3',
          'J3_dao_ngang','J3_dao_xuong','J3_dao_len_v3','K_dao_ngang','K_dao_xuong_v3','K_dao_len'),
    luoi_lua=('J1_dao_ngang','J1_dao_xuong','J1_dao_len','J2_dao_ngang','J2_dao_xuong','J2_dao_len_v3',
          'J3_dao_ngang','J3_dao_xuong','J3_dao_len_v3','K_dao_ngang','K_dao_xuong_v3','K_dao_len'),
    quan_den=('K_dao_len',),
    noi={'K_noi_xuong':{'south':[('J1_dao_xuong',(1,2,3,4,5,6)),('K_dao_xuong_v3',(3,4,5,6,7,8,9,10,14,15,16))]},
         'K_noi_ngang':{'west':[('J1_dao_ngang',(1,2,3)),('K_dao_ngang',(2,3,4,5,6,9,10,12,13,14,15,16))]}},
    vfx_nguon={'K_noi_ngang':'K_dao_ngang','K_noi_xuong':'K_dao_xuong_v3'},
    tach_sau=True,
    them={'KHI':'"hoa_khi"','ROI':'"hoa"','MAU':'Color(1.45, 0.62, 0.3)'},
    # rut dao, chem cheo xuong
    j1=dg({'west':'J1_dao_ngang','south':'J1_dao_xuong','north':'J1_dao_len'},
          {'west':((1,2,3,4,7,8,9,10,11,12),7),'south':((1,2,3,4,5,6,8,9,10,11,12),8),'north':((1,2,3,4,8,9,10,11,12),8)},('dao_chem',7)),
    # xoay nguoi chem ngang
    j2=dg({'west':'J2_dao_ngang','south':'J2_dao_xuong','north':'J2_dao_len_v3'},
          {'west':((3,4,5,6,8,9,10,11,12),8),'south':((2,3,4,8,9,10,11,12),8),'north':(tuple(range(1,13)),9)},('dao_quet',8)),
    # nhay len bo dao xuong dat, lua bung len
    j3=dg({'west':'J3_dao_ngang','south':'J3_dao_xuong','north':'J3_dao_len_v3'},
          {'west':((2,3,4,7,8,9,10,11,12),7),'south':((1,2,3,4,5,7,8,9,10,11,12),7),'north':(tuple(range(1,13)),8)},('dao_bo',7,99)),
    # hoa long tram: tu luc, chem hat len roi bo xuong
    chieu=dg({'west':'K_noi_ngang','south':'K_noi_xuong','north':'K_dao_len'},
          {'west':(tuple(range(0,15)),10),'south':(tuple(range(0,17))+(16,16),14),
           'north':((1,2,3,4,5,6,7,8,11,12,13,14,15,16),11)},('dao_hoa_long',None),0.06),
    hat=dg({'west':'J2_dao_ngang','south':'J2_dao_xuong','north':'J2_dao_len_v3'},
          {'west':((4,5,6,8,9,10,11),8),'south':((3,4,8,9,10,11),8),'north':((3,4,5,6,7,8,9,10,11,12),9)},('dao_quet',8)),
    dam=dg({'west':'J1_dao_ngang','south':'J1_dao_xuong','north':'J1_dao_len'},
          {'west':((3,4,7,8,9,10,11),7),'south':((4,5,6,8,9,10,11),8),'north':((3,4,8,9,10,11),8)},('dao_chem',7)),
    nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)],
 ),
 # Nuoc Hoa, nu phi tieu (PixelLab 7d18cc38-4b01-46d6-89f5-d1a6f7586b70, o 96; khong vu khi cc926351-8967-4aae-9cba-80645c1c2118;
 # bao tieu sau lung 7715f873-ec92-44b4-aa46-86118f14a106). Moi dong tac gen tren than khong vu khi, gan bao tieu co dinh tung khung.
 'hoa_tieu':dict(
    dl='gen_ai/ket_qua/hoa/nu_tieu/dl', trang_thai='Tieu_sau_lung', vfx='gen_ai/ket_qua/hoa/vfx',
    ghep=dict(co='Tieu_sau_lung',khong='Khong_vu_khi',anim=['dung8','di16','chay16','chay_mau','trung_don2',
          'J1_tieu_ngang','J1_tieu_xuong','J1_tieu_len','J2_tieu_ngang','J2_tieu_xuong','J2_tieu_len',
          'J3_tieu_ngang','J3_tieu_xuong','J3_tieu_len','K_tieu_ngang','K_tieu_xuong','K_tieu_len']),
    di=[['dung8']*3,['di16']*3,['chay16','chay_mau','chay16']],   # chay xuong: ban mau "running" (ban pixminimax van xoan nguoi)
    goc={},
    sach=('trung_don2','J1_tieu_ngang','J1_tieu_xuong','J1_tieu_len','J2_tieu_ngang','J2_tieu_xuong','J2_tieu_len',
          'J3_tieu_ngang','J3_tieu_xuong','J3_tieu_len','K_tieu_ngang','K_tieu_xuong','K_tieu_len'),
    cat={('J1_tieu_xuong','south'):{10:131,11:131},('J3_tieu_xuong','south'):{6:99,7:108}},
    tach_sau=True,
    them={'BAN_XA':'true','TIEU':'true','KHI':'"hoa_khi"','ROI':'"tieu"','MAU':'Color(1.45, 0.62, 0.3)'},
    # rut mot phi tieu, phong thang
    j1=dg({'west':'J1_tieu_ngang','south':'J1_tieu_xuong','north':'J1_tieu_len'},
          {'west':((1,3,4,5,6,7,8,10,11,12,12),10),'south':((1,2,3,4,5,6,10,11,12,12),10),'north':(tuple(range(1,13)),7)},('tieu_phong',9)),
    # hai tay phong hai phi tieu
    j2=dg({'west':'J2_tieu_ngang','south':'J2_tieu_xuong','north':'J2_tieu_len'},
          {'west':((1,2,3,4,5,7,8,10,11,12),5),'south':(tuple(range(1,13)),6),'north':((1,2,3,4,5,7,8,10,11,12),7)},('tieu_phong',9)),
    # nhay len phong quat ba phi tieu
    j3=dg({'west':'J3_tieu_ngang','south':'J3_tieu_xuong','north':'J3_tieu_len'},
          {'west':(tuple(range(1,13)),6),'south':(tuple(range(1,13)),6),'north':((1,2,3,4,5,8,9,10,11,12),8)},('tieu_phong',9)),
    # phuong hoa tieu vu: bay len phong mua phi tieu lua
    chieu=dg({'west':'K_tieu_ngang','south':'K_tieu_xuong','north':'K_tieu_len'},
          {'west':(tuple(range(1,17)),8),'south':(tuple(range(1,17)),8),'north':(tuple(range(1,17)),8)},('tieu_vu',None),0.06),
    hat=dg({'west':'J2_tieu_ngang','south':'J2_tieu_xuong','north':'J2_tieu_len'},
          {'west':((3,4,5,7,8,10,11),5),'south':((3,4,5,6,7,8,9,10),6),'north':((3,4,5,7,8,10,11),7)},('tieu_phong',9)),
    dam=dg({'west':'J1_tieu_ngang','south':'J1_tieu_xuong','north':'J1_tieu_len'},
          {'west':((5,6,7,8,10,11,12,12),10),'south':((4,5,6,10,11,12,12),10),'north':((5,6,7,8,9,10,11),7)},('tieu_phong',9)),
    nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)],
 ),
 # Nuoc Tho, nam dai riu (PixelLab bf45b0ce-a7be-4106-b7fd-5c61c2074848, o 112; khong vu khi 6ff769d9-6cef-4a4e-b321-0fca8d092bee)
 'tho_riu':dict(
    dl='gen_ai/ket_qua/tho/nam_riu/dl', trang_thai='Idle', vfx='gen_ai/ket_qua/tho/vfx',
    # 13/12: riu khai son moi (Vu_khi_moi) gan bang tools/doi_vu_khi_game.py --lat -> khong tu gan lai riu cu
    ghep=dict(khong='Khong_vu_khi',anim=['dung8','di16','chay16','trung_don2'],tu_lam=True),
    di=[['dung8']*3,['di16']*3,['chay16']*3],
    goc={},
    sach=('trung_don2','J1_riu_ngang','J1_riu_xuong','J1_riu_len','J2_riu_ngang','J2_riu_xuong_v3','J2_riu_len_v3',
          'J3_riu_ngang_v3','J3_riu_xuong_v3','J3_riu_len_v3','K_riu_ngang_v3','K_riu_xuong_v3','K_riu_len_v3'),
    tach_sau=True,
    them={'KHI':'"tho_khi"','ROI':'"tho"','CHIEU':'"khai_son"','MAU':'Color(1.4, 1.0, 0.45)'},   # K: Khai Son Phu, coc da ba hang hinh quat
    # rut riu, bo cheo xuong truoc mat
    j1=dg({'west':'J1_riu_ngang','south':'J1_riu_xuong','north':'J1_riu_len'},
          {'west':(tuple(range(1,13)),7),'south':((1,2,3,4,5,6,7,8,10,11,12,12),10),'north':((1,2,3,4,5,7,8,9,10,11,12),7)},('riu_chem',7)),
    # vung riu quet ngang
    j2=dg({'west':'J2_riu_ngang','south':'J2_riu_xuong_v3','north':'J2_riu_len_v3'},
          {'west':(tuple(range(1,13)),6),'south':(tuple(range(1,13)),7),'north':(tuple(range(1,13)),9)},('riu_quet',6)),
    # nhay len bo riu xuong dat, dat nut da troi
    j3=dg({'west':'J3_riu_ngang_v3','south':'J3_riu_xuong_v3','north':'J3_riu_len_v3'},
          {'west':(tuple(range(1,13)),7),'south':(tuple(range(1,13)),8),'north':(tuple(range(1,13)),7)},('riu_bo',7,99)),
    # son bang dia liet: xoay riu, nhay bo xuong, coc da troi len
    chieu=dg({'west':'K_riu_ngang_v3','south':'K_riu_xuong_v3','north':'K_riu_len_v3'},
          {'west':((1,2,3,4,5,6,7,8,9,10,11,13,14,15,16),13),'south':(tuple(range(1,17)),11),'north':(tuple(range(1,17)),12)},('riu_k',None),0.06),
    hat=dg({'west':'J2_riu_ngang','south':'J2_riu_xuong_v3','north':'J2_riu_len_v3'},
          {'west':((3,4,5,6,7,8,9,10),6),'south':((4,5,6,7,8,9,10,11),7),'north':((5,6,7,8,9,10,11,12),9)},('riu_quet',6)),
    dam=dg({'west':'J1_riu_ngang','south':'J1_riu_xuong','north':'J1_riu_len'},
          {'west':((4,5,6,7,8,9,10,11),7),'south':((5,6,7,8,10,11,12,12),10),'north':((3,4,5,7,8,9,10),7)},('riu_chem',7)),
    nga=[('trung_don2',4),('trung_don2',5),('nga',3),('nga',6)],   # khung 3 AI ve vet do
 ),
 # Nuoc Tho, nu song dao (PixelLab 38fcc5d7-2a71-41e2-bd49-720b113358e9, o 96; khong vu khi d894032e-73c8-401c-b02c-7d0bd8dec2c1).
 # Moi huong chon ban sach nhat giua pixminimax va v3 (_v3); khung AI ve vet chem thi bo, vet do hieu ung game ve.
 'tho_song_dao':dict(
    dl='gen_ai/ket_qua/tho/nu_song_dao/dl', trang_thai='Idle', vfx='gen_ai/ket_qua/tho/vfx',
    ghep=dict(khong='Khong_vu_khi',anim=['dung8','di16','chay16','chay_mau','trung_don2']),
    di=[['dung8']*3,['di16']*3,['chay_mau','chay16','chay16']],   # chay len: ban mau "running" (ban pixminimax xoay nghieng nguoi)
    goc={},
    sach=('trung_don2','J1_song_ngang','J1_song_xuong_v3','J1_song_len_v3','J1_song_len','J2_song_ngang','J2_song_xuong_v3','J2_song_len',
          'J3_song_ngang','J3_song_xuong_v3','J3_song_len','K_song_ngang','K_song_xuong_v3','K_song_len'),
    tach_sau=True,
    them={'KHI':'"tho_khi"','ROI':'"tho"','MAU':'Color(1.4, 1.0, 0.45)'},
    # rut song dao, chem cheo chu X
    # huong sau: J1_song_len_moi = nguoi PixelLab theo khung xuong + dao chuan ghep (tools/j_sau_song_dao.py, ban A khong bao)
    j1=dg({'west':'J1_song_ngang','south':'J1_song_xuong_v3','north':'J1_song_len_moi'},
          {'west':((1,2,3,4,5,8,9,10,11,12),8),'south':(tuple(range(1,13)),7),'north':(tuple(range(1,13)),7)},('song_chem',7)),
    # hai dao quet ngang lien tiep
    # huong sau: J2_song_len_moi = nguoi theo khung xuong + dao chuan (tools/j_sau_song_dao.py JJ), vet tools/vet_j_sau_song_dao.py JJ
    j2=dg({'west':'J2_song_ngang','south':'J2_song_xuong_v3','north':'J2_song_len_moi'},
          {'west':((1,2,4,6,7,8,9,10,11,12),6),'south':(tuple(range(1,13)),8),'north':(tuple(range(1,13)),8)},('song_quet',6)),
    # nhay len bo ca hai dao xuong dat
    # huong sau: J3_song_len_moi (tools/j_sau_song_dao.py JJJ); vfx/song_bo_north doi start_frame 5->7 (ban goc: manifest.json.goc)
    j3=dg({'west':'J3_song_ngang','south':'J3_song_xuong_v3','north':'J3_song_len_moi'},
          {'west':((1,2,3,4,5,7,8,9,10,11,12),7),'south':(tuple(range(1,13)),7),'north':(tuple(range(1,13)),7)},('song_bo',7,99)),
    # loan dao: chem lien hoan roi chem chu X
    chieu=dg({'west':'K_song_ngang','south':'K_song_xuong_v3','north':'K_song_len'},
          {'west':((1,2,3,4,5,12,13,14,15,16),12),'south':((1,2,3,4,5,6,8,9,10,11,12,13,14,14,14),12),'north':((1,2,3,4,5,15,16,16,16),15)},('song_k',None),0.06),
    hat=dg({'west':'J2_song_ngang','south':'J2_song_xuong_v3','north':'J2_song_len_moi'},
          {'west':((4,6,7,8,9,10),6),'south':((5,6,7,8,9,10,11),8),'north':((6,7,8,9,10,11),8)},('song_quet',6)),
    dam=dg({'west':'J1_song_ngang','south':'J1_song_xuong_v3','north':'J1_song_len_moi'},
          {'west':((4,5,8,9,10,11),8),'south':((4,5,6,7,8,9,10),7),'north':((4,5,6,7,8,9,10),7)},('song_chem',7)),
    nga=[('trung_don2',4),('trung_don2',5),('nga',3),('nga',6)],   # khung 3 AI ve vet do
 ),
 # Nuoc Hoa (thiet ke lai 10/12), nam dai dao (PixelLab 32f3c2b4-8da8-4eee-bdfa-ab256c58f8d4, trang thai Dao_sau_lung).
 # Don va hieu ung: xem gen_ai/ket_qua/hoa/GHI_CHU.md (vet: tools/vet_hoa_dai_dao.py, vet_hoa_bua_dat.py, vet_hoa_long.py)
 'hoa_dai_dao':dict(
    dl='gen_ai/ket_qua/hoa/nam_dai_dao/dl', trang_thai='Dao_sau_lung', vfx='gen_ai/ket_qua/hoa/vfx',
    di=[['dung8']*3,['di16']*3,['chay16']*3],
    goc={}, tach_sau=True, mo_mep=14,
    them={'KHI':'"hoa_khi"','ROI':'"hoa"','CHIEU':'"hoa_long"','MAU':'Color(1.45, 0.62, 0.3)'},
    # rut dai dao, chem cheo xuong
    j1=dg({'west':'J1_dd_ngang','south':'J1_dd_xuong','north':'J1_dd_len'},
          {'west':((0,2,4,5,6,7,9,10,11,12),9),'south':((0,1,2,3,4,5,6,8,9,10,11,12),8),'north':((0,1,2,3,4,6,7,8,9,10,11,12),6)},('dd_chem',0)),
    # xoay dai dao quet ngang
    j2=dg({'west':'J2_dd_ngang','south':'J2_dd_xuong','north':'J2_dd_len_c'},
          {'west':((0,1,2,3,4,5,7,8,9,10,11,12),7),'south':((0,1,2,3,4,5,6,7,9,10,11,12),9),'north':(tuple(range(13)),9)},('dd_quet',0)),
    # nhay len bo dai dao xuong dat, lua bung loang
    j3=dg({'west':'J3_dd_ngang','south':'J3_dd_xuong','north':'J3_dd_len'},
          {'west':((0,1,2,3,4,5,7,8,9,10,11,12),7),'south':((0,1,2,3,4,5,8,9,10,11,12),8),'north':((0,1,2,3,4,5,6,8,9,10,11,12),8)},('dd_bua',0)),
    # hoa long tram: giu dao tu lua, chem xuong, hang cot lua chay doc mat dat (sat thuong: chien_dau.gd hoa_long)
    chieu=dg({'west':'K_dd_ngang','south':'K_dd_xuong','north':'K_dd_len'},
          {'west':(tuple(range(11))+(13,14,15,16,16,16,16),13),'south':(tuple(range(9))+(12,13,14,15,16,16,16),12),
           'north':(tuple(range(13))+(15,16,16,16,16,16,16),15)},('dd_hoa_long',0),0.06),
    hat=dg({'west':'J2_dd_ngang','south':'J2_dd_xuong','north':'J2_dd_len_c'},
          {'west':((2,3,4,5,7,8,9,10,11),7),'south':((3,4,5,6,7,9,10,11,12),9),'north':((4,5,6,7,8,9,10,11,12),9)},('dd_quet',0)),
    dam=dg({'west':'J1_dd_ngang','south':'J1_dd_xuong','north':'J1_dd_len'},
          {'west':((5,6,7,9,10,11,12),9),'south':((4,5,6,8,9,10,11),8),'north':((3,4,6,7,8,9,10),6)},('dd_chem',0)),
    nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)],
 ),
 # Nuoc Hoa (thiet ke lai 10/12), nu phi tieu 4 canh (PixelLab 084db458-a041-4a9d-9874-a22feb0c111a, o 96).
 # Than tay khong + phi tieu chuan dan o nam tay (tools/j_tieu4.py). Phi tieu bay la dan trong game (chien_dau/tieu4_bay.gd):
 # khung "trung" = khung tay vua buong phi tieu. K "banh xe lua": nguoi giu khung K_GIU cho toi khi phi tieu bay ve.
 'hoa_tieu4':dict(
    dl='gen_ai/ket_qua/hoa/nu_tieu4/dl', trang_thai='Idle', vfx='gen_ai/ket_qua/hoa/vfx',
    di=[['dung8']*3,['di16']*3,['chay16']*3],
    goc={}, tach_sau=True,
    them={'BAN_XA':'true','TIEU4':'true','KHI':'"hoa_khi"','ROI':'"tieu"','CHIEU':'"banh_lua"','MAU':'Color(1.45, 0.62, 0.3)',
          'K_GIU':'[12, 13, 11]'},
    # rut phi tieu sau lung, nem ngang tay: bay ra cham dan roi quay ve
    j1=dg({'west':'J1_t4m_ngang','south':'J1_t4m_xuong','north':'J1_t4m_len'},
          {'west':((0,4,5,6,7,8,9,10,11,12),9),'south':(tuple(range(13)),8),'north':((0,1,2,3,4,5,6,7,8,11,12,12,12),11)}),
    # hai tay gio phi tieu qua dau, nem manh
    j2=dg({'west':'J2_t4m_ngang','south':'J2_t4m_xuong','north':'J2_t4m_len'},
          {'west':(tuple(range(13)),9),'south':((0,1,2,3,4,5,6,8,9,10,11,12),8),'north':((0,1,2,3,4,5,6,7,9,10,11,12),9)}),
    # nhay len phong phi tieu xuong dat phia truoc, xoay tai cho trong vong lua roi bay ve
    j3=dg({'west':'J3_t4m_ngang','south':'J3_t4m_xuong','north':'J3_t4m_len'},
          {'west':((0,1,2,3,4,5,6,7,8,10,11,12,12,12),11),'south':((0,1,2,3,4,5,6,8,9,10,11,12),8),'north':(tuple(range(13))+(12,),10)}),
    # banh xe lua: xoay mot vong lay da, nem; phi tieu bung lua lan toi dich, xoay tai cho, bay ve tay
    chieu=dg({'west':'K2_t4m_ngang','south':'K2_t4m_xuong','north':'K2_t4m_len'},
          {'west':(tuple(range(17)),8),'south':(tuple(range(17)),8),'north':(tuple(range(16)),7)},None,0.06),
    hat=dg({'west':'J2_t4m_ngang','south':'J2_t4m_xuong','north':'J2_t4m_len'},
          {'west':(tuple(range(3,13)),9),'south':((2,3,4,5,6,8,9,10,11,12),8),'north':((3,4,5,6,7,9,10,11,12),9)}),
    dam=dg({'west':'J1_t4m_ngang','south':'J1_t4m_xuong','north':'J1_t4m_len'},
          {'west':(tuple(range(5,13)),9),'south':(tuple(range(4,13)),8),'north':((4,5,6,7,8,11,12,12,12),11)}),
    nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)],
 ),
 # Nuoc Tho (thay song dao 10/12): phai dan tranh, ca hai danh xa bang song am (xem gen_ai/ket_qua/tho/GHI_CHU.md).
 # Khung AI ve vet/bui da loc san thanh cac hoat canh *_s (gen_ai/ket_qua/tho/xoa_vet.py). Dan song am, gai dat, chieu K
 # la hieu ung bay trong game (chien_dau/song_am_bay.gd, chien_dau.gd: gai_dat_tho, song_lon_tho, thien_am_pha).
 # Nu dan tranh (PixelLab 257d2529-4f54-45d5-b67d-285ebd7984b7; khong vu khi fa3a146b-a0cc-4458-ae0f-3eee7a5ab9a8)
 'tho_dan_nu':dict(
    dl='gen_ai/ket_qua/tho/nu_dan2/dl', trang_thai='Idle', vfx='gen_ai/ket_qua/tho/vfx_dan',
    ghep=dict(khong='Khong_vu_khi',anim=['dung8','di16','chay16','chay_mau','trung_don2'],tu_lam=True), sach=('trung_don2',),
    di=[['dung8']*3,['di16']*3,['chay_mau','chay16','chay16']],   # chay len: ban mau "running"
    goc={'west':('J1_dan_ngang',12),'south':('J1_dan_xuong',12),'north':('J1_dan_len',12)},
    tach_sau=True,
    them={'BAN_XA':'true','DAN':'"nu"','KHI':'"tho_khi"','ROI':'"tho"','CHIEU':'"thien_am"','MAU':'Color(1.4, 1.0, 0.45)'},   # K chung voi nam: Thien Am Pha (bo Son Ha)
    # rut dan sau lung, om ngang hong, gay: mot luong song am lon
    j1=dg({'west':'J1_dan_ngang','south':'J1_dan_xuong','north':'J1_dan_len'},{h:(tuple(range(13)),7) for h in ('west','south','north')}),
    # gio tay quet manh day dan (bo 2 khung AI ve vet)
    j2=dg({'west':'J2_dan_ngang2_s','south':'J2_dan_xuong2_s','north':'J2_dan_len'},
          {'west':((1,2,5,6,7,8,9,10,11,12),5),'south':((1,2,5,6,7,8,9,10,11,12),5),'north':(tuple(range(1,13)),5)}),
    # om dan ngang hong choi don dap: xa lien tiep nhieu luong song am (doi voi nam 11/12; ban dap dat cu: J3_dan_*_s)
    j3=dg({'west':'J3_xa_ngang_s','south':'J3_xa_xuong_s','north':'J3_xa_len_s'},
          {'west':((1,2,5,6,9,10,11,12),5),'south':((1,4,5,6,8,9,10,11,12),5),'north':(tuple(range(1,13)),4)}),
    # Son Ha Khuc: quy dap dan, buc song am lon cay dat bay xa
    chieu=dg({'west':'K_dan_ngang_s','south':'K_dan_xuong_s','north':'K_dan_len_s'},
          {'west':(tuple(range(1,17)),10),'south':(tuple(range(1,17)),9),'north':(tuple(range(1,17)),10)},None,0.06),
    hat=dg({'west':'J2_dan_ngang2_s','south':'J2_dan_xuong2_s','north':'J2_dan_len'},
          {'west':((2,5,6,7,8,9,10,11,12),5),'south':((2,5,6,7,8,9,10,11,12),5),'north':(tuple(range(3,13)),5)}),
    dam=dg({'west':'J1_dan_ngang','south':'J1_dan_xuong','north':'J1_dan_len'},{h:(tuple(range(4,13)),7) for h in ('west','south','north')}),
    nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)],
 ),
 # Nam thu sinh dan tranh (PixelLab edf9760b-d7a0-45c3-a52b-f0cb01be2a55; khong vu khi 22cacd6c-9df9-4385-bfba-b6562f2a1a98)
 'tho_dan_nam':dict(
    dl='gen_ai/ket_qua/tho/nam_dan3/dl', trang_thai='Idle', vfx='gen_ai/ket_qua/tho/vfx_dan',
    ghep=dict(khong='Khong_vu_khi',anim=['dung8','di16','chay16','di_mau','chay_mau','trung_don2'],tu_lam=True), sach=('trung_don2',),
    di=[['dung8']*3,['di_mau','di16','di16'],['chay_mau','chay16','chay16']],   # di / chay len: ban mau
    goc={'west':('J1_dan_ngang',12),'south':('J1_dan_xuong',12),'north':('J1_dan_len',12)},
    tach_sau=True,
    them={'BAN_XA':'true','DAN':'"nam"','KHI':'"tho_khi"','ROI':'"tho"','CHIEU':'"thien_am"','MAU':'Color(1.4, 1.0, 0.45)'},
    # dat dan len canh tay, bat mot day: song am manh va nhanh
    j1=dg({'west':'J1_dan_ngang','south':'J1_dan_xuong','north':'J1_dan_len'},{h:(tuple(range(13)),7) for h in ('west','south','north')}),
    j2=dg({'west':'J2_dan_ngang','south':'J2_dan_xuong','north':'J2_dan_len'},
          {'west':(tuple(range(1,13)),8),'south':(tuple(range(1,13)),8),'north':(tuple(range(1,13)),5)}),
    # nang dan qua dau dap xuong dat: hang gai dat chay xa bang tam ban thuong (doi voi nu 11/12; ban xa song cu: J3_dan_*)
    # bo cac khung AI ve vet trang / bui luc dap: tu dan tren dau xuong thang tu the quy
    j3=dg({'west':'J3_dap_ngang','south':'J3_dap_xuong','north':'J3_dap_len'},
          {'west':((1,2,3,4,8,9,10,11,12),8),'south':((1,2,3,4,5,9,10,11,12),9),'north':((1,2,3,4,7,8,9,10,11,12),7)}),
    # Thien Am Pha: gio hai ngon tay goi tran do o cho dich, chi toi: cot song am giang xuong (bo khung AI ve vet)
    chieu=dg({'west':'K_dan_ngang_s','south':'K_dan_xuong_s','north':'K_dan_len_s'},
          {'west':(tuple(range(1,17)),10),'south':((1,2,3,4,5,6,7,8,9,10,12,13,14,15,16),10),'north':((1,2,3,4,5,6,7,8,9,10,11,12,15,16),9)},None,0.06),
    hat=dg({'west':'J2_dan_ngang','south':'J2_dan_xuong','north':'J2_dan_len'},
          {'west':(tuple(range(3,13)),8),'south':(tuple(range(3,13)),8),'north':(tuple(range(2,13)),5)}),
    dam=dg({'west':'J1_dan_ngang','south':'J1_dan_xuong','north':'J1_dan_len'},{h:(tuple(range(4,13)),7) for h in ('west','south','north')}),
    nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)],
 ),
}
# --- 9 nhan vat moi (12/12/2026): bo don trong tools/bo_nv9.py, khung trung tools/bo_nv9_trung.json (tools/trung_nv9.py).
#     K cung CHIEU (hieu ung trong game) voi ban cung phai; J/JJ/JJJ khong co lop vet rieng (hu=None).
def _them_nv9():
    from bo_nv9 import NV9
    T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bo_nv9_trung.json')))
    def cat(ks,kt,bo):   # bo bot khung dau (hat/dam), van giu khung trung va it nhat 4 khung sau trung
        i=list(ks).index(kt); return tuple(ks[min(bo,max(i-1,0)):])
    for ten,N in NV9.items():
        ban=BO[N['ban']]; tr=T[ten]
        def mk(d,bo=0,vung=0.045):
            ten_a,ks=N['j2' if d=='hat' else 'j1' if d=='dam' else d]; dd='j2' if d=='hat' else 'j1' if d=='dam' else d
            return dg(ten_a,{h:(cat(ks[h],tr[dd][h],bo),tr[dd][h]) for h in ('west','south','north')},None,vung)
        tat=[a for d in ('j1','j2','j3','chieu') for a in N[d][0].values()]
        s=N.get('sach',())
        them=dict(ban['them']); them.pop('K_GIU',None)
        if 'K_GIU' in N: them['K_GIU']=N['K_GIU']
        chay=N.get('chay',['chay16']*3)
        BO[ten]=dict(dl=f"gen_ai/ket_qua/{N['thu']}/dl", trang_thai='Idle', vfx=ban['vfx'],
            di=[['dung8']*3,['di16']*3,chay], goc={},
            sach=tuple(['trung_don2']+(tat if s=='*' else list(s))), them=them, o_di=N.get('o_di',112),
            j1=mk('j1'), j2=mk('j2'), j3=mk('j3'), chieu=mk('chieu',vung=0.06), hat=mk('hat',2), dam=mk('dam',3),
            nga=[('trung_don2',3),('trung_don2',5),('nga',3),('nga',6)])
        if not N.get('dau_moi_don'):   # JJ bat dau tu khung cuoi J, JJJ tu khung cuoi JJ: dat chan theo khung do
            BO[ten]['goc_rieng']={N[b][0][h]:(N[a][0][h],12) for a,b in (('j1','j2'),('j2','j3')) for h in ('west','south','north')}
_them_nv9()

def mo_mep(o,n):   # hieu ung dai qua o: tan dan bang cham pixel (Bayer) trong n pixel sat mep, khong cat cung
    w,h=o.size; y,x=np.mgrid[0:h,0:w]; d=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))
    by=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0
    giu=(d/n)>by[y%4,x%4]
    a=np.array(o); a[...,3]=np.where(giu,a[...,3],0); return Image.fromarray(a)
HUONG=['north','south','west']        # len, xuong, trai: thu tu hang trong di_chuyen.png
THE=['west','south','north']          # trai, xuong, len: thu tu hang don danh (THE trong nhan_vat.gd)
O=112; OX,OY=56,88; SO=16
CW=150; CX,CY=75,112
VW=240; VX,VY=120,157                 # o hieu ung: cung tam voi o 150 (chan cach tam 37 px)

def ghep_vu_khi(B):
    """Dong tac gen tren trang thai KHONG vu khi + vu khi cat tu hinh xoay co vu khi, gan co dinh moi khung.
    Ket qua o <dl>/Ghep/animations/<hoat canh>/<huong> (xem tools/vu_khi_lung.py)."""
    import vu_khi_lung as vk
    g=B['ghep']; dl=B['dl']; co=f"{dl}/{g.get('co',B['trang_thai'])}/rotations"; kh=f"{dl}/{g['khong']}"
    if g.get('tu_lam'): return   # Ghep da lam rieng (vu khi moi, tools/doi_vu_khi_game.py)
    for a in g['anim']:
        for h in sorted(os.listdir(f'{kh}/animations/{a}')):
            ra=f'{dl}/Ghep/animations/{a}/{h}'
            if os.path.isdir(ra): shutil.rmtree(ra)
            vk.lam_thu_muc(co,f'{kh}/rotations',f'{kh}/animations/{a}/{h}',h,ra)

def lam(ten,chi_xem=False):
    B=BO[ten]; R=f"{B['dl']}/{B['trang_thai']}"
    def mo(p): return Image.open(p).convert('RGBA')
    def mask(im): return np.array(im)[...,3]>127
    if 'ghep' in B: ghep_vu_khi(B)
    def thu_muc(a,h):       # uu tien khung da gan vu khi co dinh (Ghep), roi trang thai chinh, roi Idle
        for s in ('Ghep',B['trang_thai'],'Idle'):
            p=f"{B['dl']}/{s}/animations/{a}/{h}"
            if os.path.isdir(p): return p
        raise FileNotFoundError(f'{a}/{h}')
    BM=[]
    def BANG_MAU():          # mau cua nhan vat lay tu cac hinh xoay (trang thai chinh, co vu khi, khong vu khi)
        if not BM:
            mau=set()
            for st in {B['trang_thai'],B.get('ghep',{}).get('co',B['trang_thai']),B.get('ghep',{}).get('khong',B['trang_thai'])}:
                d=f"{B['dl']}/{st}/rotations"
                for f in os.listdir(d):
                    x=np.array(mo(f'{d}/{f}'))
                    mau|={tuple(int(v) for v in c[:3]) for c in x[x[...,3]>0]}
            BM.append(np.array(sorted(mau)))
        return BM[0]
    def khung(a,h,k):
        p=thu_muc(a,h); fs=sorted(os.listdir(p)); im=mo(f'{p}/{fs[k%len(fs)]}')
        cy=B.get('cat',{}).get((a,h),{}).get(k%len(fs))
        if cy is not None:            # xoa phi tieu bay AI ve duoi chan (tu hang cy tro xuong; so khung = so tep)
            x=np.array(im); x[cy:,:,3]=0; im=Image.fromarray(x)
        if a in B.get('loc',()):      # xoa hieu ung mau xanh / cam AI ve san (khong hop tong vang kim)
            x=np.array(im).astype(int); r,g,b=x[...,0],x[...,1],x[...,2]
            bo=((b>170)&(b>r+50))|((r>200)&(g<170)&(b<110)&(r>g+60))
            x[bo,3]=0; im=Image.fromarray(x.astype(np.uint8))
        if a in B.get('loc_bang',()):  # bo diem mau xa bang mau nhan vat (tia sang, vet AI ve them)
            x=np.array(im).astype(int); m=x[...,3]>0
            if m.any():
                c=x[m][:,:3]; d=np.sqrt(((c[:,None,:]-BANG_MAU()[None,:,:])**2).sum(2)).min(1)
                bo=np.zeros(m.shape,bool); bo[m]=d>28; x[bo,3]=0; im=Image.fromarray(x.astype(np.uint8))
        if a in B.get('nan_thep',()):  # nan quat AI to nau do -> thep xanh sam (giong cac goc khac)
            x=np.array(im).astype(int); r,g,b=x[...,0],x[...,1],x[...,2]; L=r*0.3+g*0.59+b*0.11
            nau=(x[...,3]>0)&(r>g+15)&(r>b+5)&(L<110); k=np.clip(L/255,0,1)
            x[nau,0]=(30+120*k[nau]).astype(int); x[nau,1]=(34+130*k[nau]).astype(int); x[nau,2]=(56+150*k[nau]).astype(int)
            im=Image.fromarray(x.astype(np.uint8))
        if a in B.get('sach',()):     # chi giu khoi lien voi than (bo tia lua / vun AI ve them)
            from scipy import ndimage
            x=np.array(im); nh,n=ndimage.label(x[...,3]>0,structure=np.ones((3,3)))
            if n>1:
                lon=1+int(np.argmax(ndimage.sum(x[...,3]>0,nh,range(1,n+1)))); x[nh!=lon,3]=0; im=Image.fromarray(x)
        if a in B.get('quan_den',()):  # AI to quan xanh lam -> den nhu hinh xoay
            x=np.array(im).astype(int); r,g,b=x[...,0],x[...,1],x[...,2]; L=r*0.3+g*0.59+b*0.11
            xanh=(x[...,3]>0)&(b>r+12)&(b>g); k=np.clip(L/200,0,1)
            x[xanh,0]=(22+70*k[xanh]).astype(int); x[xanh,1]=(14+42*k[xanh]).astype(int); x[xanh,2]=(18+46*k[xanh]).astype(int)
            im=Image.fromarray(x.astype(np.uint8))
        if a in B.get('luoi_lua',()):  # luoi dao cam tay AI to bac tron -> co van lua do cam giua luoi nhu luc deo sau lung
            from scipy import ndimage
            x=np.array(im).astype(int); r,g,b=x[...,0],x[...,1],x[...,2]
            mx=np.maximum(np.maximum(r,g),b); mn=np.minimum(np.minimum(r,g),b)
            m=(x[...,3]>0)&((mx-mn)/np.maximum(mx,1)<0.25)&(r*0.3+g*0.59+b*0.11>115)
            nh,n=ndimage.label(m,structure=np.ones((3,3)))
            if n:
                s=ndimage.sum(m,nh,range(1,n+1)); m=np.isin(nh,[i+1 for i,v in enumerate(s) if v>=14])
            d=ndimage.distance_transform_edt(m); cong=np.array([[0,1,0],[1,1,1],[0,1,0]])
            giua=m&(d>=2)&(d>=ndimage.maximum_filter(d,size=3)-0.5)
            giua=ndimage.binary_dilation(giua,structure=cong)&m&(d>=1.5)
            yy,xx=np.mgrid[:m.shape[0],:m.shape[1]]
            c=np.array([[200,52,30],[236,118,38],[150,30,24]])[((xx+yy)//3)%3]
            x[giua,:3]=c[giua]; im=Image.fromarray(x.astype(np.uint8))
        return im
    CHAN={}
    def chan(h):            # cho dat chan tren hinh xoay cua huong h
        if h not in CHAN:
            m=mask(mo(f'{R}/rotations/{h}.png')); ys,xs=np.nonzero(m); y=ys.max()
            CHAN[h]=(int(round(xs[ys>=y-2].mean())),int(y))
        return CHAN[h]
    def khop(f0,ref):       # vi tri dat ref trong f0, it pixel sai nhat; do quanh cho canh day-giua trung nhau
        ys,xs=np.nonzero(f0); yr,xr=np.nonzero(ref)
        bx=int(round(xs.mean()-xr.mean())); by=int(ys.max()-yr.max())
        P=64; F=np.pad(f0,P); rh,rw=ref.shape; tot=None; S=F.sum()
        for oy in range(by-24,by+25):
            for ox in range(bx-24,bx+25):
                y0,x0=oy+P,ox+P
                if y0<0 or x0<0 or y0+rh>F.shape[0] or x0+rw>F.shape[1]: continue
                w=F[y0:y0+rh,x0:x0+rw]; d=int((w!=ref).sum()+(S-w.sum()))
                if tot is None or d<tot[0]: tot=(d,ox,oy)
        return tot
    NEO={}
    def neo(a,h):           # cho dat chan trong cac khung cua hoat canh a, huong h
        if (a,h) in NEO: return NEO[(a,h)]
        p=thu_muc(a,h)
        if not a.startswith(('J','K')):
            # dung/di/chay/trung don/nga: chan = mat dat cua chinh no, x theo hinh xoay
            ds=[mask(mo(f'{p}/{x}')) for x in sorted(os.listdir(p))]
            day=[int(np.nonzero(m)[0].max()) for m in ds]
            if '/Idle/' in p.replace('\\','/') and B['trang_thai']!='Idle':
                ys,xs=np.nonzero(ds[0]); cx=int(round(xs[ys>=ys.max()-2].mean()))
            else: cx=chan(h)[0]
            NEO[(a,h)]=(cx,day[0] if a in ('trung_don','nga') else max(day))
            print(f'  neo {a}/{h}: mat dat {NEO[(a,h)][1]}')
            return NEO[(a,h)]
        f0=mask(khung(a,h,0)); ung=[]
        d,ox,oy=khop(f0,mask(mo(f'{R}/rotations/{h}.png'))); cx,cy=chan(h); ung.append((d,cx+ox,cy+oy,'xoay'))
        g=B.get('goc_rieng',{}).get(a) or B['goc'].get(h)   # goc_rieng: hoat canh bat dau tu khung cuoi cua hoat canh khac
        if g and g[0]!=a:
            ga,gk=g; gx,gy=neo(ga,h); d,ox,oy=khop(f0,mask(khung(ga,h,gk))); ung.append((d,gx+ox,gy+oy,ga))
        d,x,y,tu=min(ung); NEO[(a,h)]=(x,y)
        print(f'  neo {a}/{h}: chan ({x},{y}) theo {tu}, sai {d}')
        return NEO[(a,h)]
    # Noi nhieu doan hoat canh thanh mot (vd chiêu K: xoay con roi nhay dap): khop cho dat chan tung doan
    for ten_noi,theo in B.get('noi',{}).items():
        for h,doan in theo.items():
            ra=f"{B['dl']}/Ghep/animations/{ten_noi}/{h}"
            if os.path.isdir(ra): shutil.rmtree(ra)
            os.makedirs(ra); W,H,AX,AY=200,160,100,130; i=0
            for a,ks in doan:
                ax,ay=neo(a,h)
                for k in ks:
                    t=Image.new('RGBA',(W,H)); t.paste(khung(a,h,k),(AX-ax,AY-ay)); t.save(f'{ra}/frame_{i:03d}.png'); i+=1
            NEO[(ten_noi,h)]=(AX,AY)
    tran=[0]
    def dat(dst,a,h,k,x,y,o,cx,cy):
        im=khung(a,h,k); ax,ay=neo(a,h)
        t=Image.new('RGBA',(o,o)); t.paste(im,(cx-ax,cy-ay))
        tran[0]+=int((np.array(im)[...,3]>127).sum()-(np.array(t)[...,3]>127).sum())
        dst.alpha_composite(t,(x,y))
    # --- dung / di / chay: 9 hang x 16 khung (hoat canh 8 khung thi moi khung 2 lan)
    Od=B.get('o_di',O); OXd,OYd=Od//2,Od//2+32   # o to hon (chan van cach tam o 32 px) cho nhan vat cao / vu khi to
    D=Image.new('RGBA',(Od*SO,Od*9))
    for k in range(3):
        for hh,h in enumerate(HUONG):
            a=B['di'][k][hh]; n=len(os.listdir(thu_muc(a,h)))
            for i in range(SO): dat(D,a,h,i*n//SO,i*Od,(k*3+hh)*Od,Od,OXd,OYd)
    print(ten,'di chuyen: pixel bi cat',tran[0]); tran[0]=0
    # --- don danh: moi loai 3 hang trai/xuong/len
    def ten_a(a,h): return a[h] if isinstance(a,dict) else a
    LOAI=[]
    for h in THE: LOAI+=[(B['j1'],h),(B['j2'],h),(B['j3'],h)]
    for l in ('chieu','hat','dam'): LOAI+=[(B[l],h) for h in THE]
    COT=max(max(len(d[2][h][0]) if d[0]=='dg' else len(d[1]) for d,h in LOAI),12)
    C=Image.new('RGBA',(COT*CW,(len(LOAI)+2)*CW))
    V=Image.new('RGBA',(COT*VW,len(LOAI)*VW))
    HU={}
    def hieu_ung(hu,a,h,kt):  # khung hieu ung theo huong h, chan game o (VX,VY); tra ve (cac khung, khung luc trung)
        t=hu[0]; rieng=os.path.isdir(f"{B['vfx']}/{t}_{h}")
        if rieng: thu,nh,k=f'{t}_{h}',h,kt            # ve rieng cho huong nay, theo chinh hoat canh nay
        else: thu,nh,k=t,'west',hu[1]                   # ve huong trai, xoay cho huong khac
        if (thu,h) not in HU:
            p=f"{B['vfx']}/{thu}/game"; M=json.load(open(f'{p}/manifest.json'))
            # PixelLab dat "chan" o day-giua phan hien cua ca dai khung; doi ve cho dat chan cua game
            na=ten_a(a,'west') if not rieng else ten_a(a,h)
            na=B.get('vfx_nguon',{}).get(na,na)   # hoat canh noi: hieu ung ve tren hoat canh goc, dat theo no
            hop=None
            for f in sorted(os.listdir(thu_muc(na,nh))):
                b=Image.open(f'{thu_muc(na,nh)}/{f}').getchannel('A').getbbox()
                if b: hop=b if hop is None else (min(hop[0],b[0]),min(hop[1],b[1]),max(hop[2],b[2]),max(hop[3],b[3]))
            gx,gy=neo(na,nh); dx=round(gx-(hop[0]+hop[2]-1)/2); dy=gy-(hop[3]-1)
            def lop(ten_lop):   # cac khung cua mot lop (whole / behind / front), dat vao o VW
                cs=[x for x in M['clips'] if x['name']==ten_lop]
                if not cs: return None
                c=cs[0]; sh=c['sheets'][0]; fw,fh=c['frame']['w'],c['frame']['h']
                S=mo(f"{p}/{sh['file']}"); ox,oy=c['offset']['x'],c['offset']['y']
                fs=[None]*c['start_frame']
                for i in range(c['frames']):
                    f=S.crop(((i%sh['columns'])*fw,(i//sh['columns'])*fh,(i%sh['columns']+1)*fw,(i//sh['columns']+1)*fh))
                    t2=Image.new('RGBA',(VW,VW)); t2.paste(f,(VX+ox-dx,VY+oy-dy),f); fs.append(t2)
                if not rieng and h!='west':
                    g=90 if h=='south' else -90; tu=hu[2] if len(hu)>2 else 0
                    fs=[f if (f is None or i<tu) else f.rotate(g,center=(VX,VY-30),resample=Image.NEAREST) for i,f in enumerate(fs)]
                    d=B.get('doi_vet',{}).get(h)   # doi vet xoay cho khop vu khi (vd cung cam truoc nguc)
                    if d: fs=[f if (f is None or i<tu) else f.rotate(0,translate=d) for i,f in enumerate(fs)]
                return fs
            if B.get('tach_sau'):   # phan "sau lung" bi nhan vat che, phan "truoc" ve de len
                sau,truoc=lop('behind'),lop('front')
                n=max(len(sau or []),len(truoc or []))
                HU[(thu,h)]=[((sau[i] if sau and i<len(sau) else None),(truoc[i] if truoc and i<len(truoc) else None)) for i in range(n)]
            else: HU[(thu,h)]=[(None,f) for f in lop('whole')]
        return HU[(thu,h)],k
    BANG=[]
    for j,(dn,h) in enumerate(LOAI):
        if dn[0]=='dg': _,a,r,hu=dn; ks,gio,tr,kt=r[h]
        else: a,ks,gio,tr,hu=dn; kt=ks[tr]
        an=ten_a(a,h); vet=[False]*len(ks)
        for i,k in enumerate(ks): dat(C,an,h,k,i*CW,j*CW,CW,CX,CY)
        if hu and (os.path.isdir(f"{B['vfx']}/{hu[0]}") or os.path.isdir(f"{B['vfx']}/{hu[0]}_{h}")):
            fs,k=hieu_ung(hu,a,h,kt)
            nguon=B.get('vfx_nguon',{}).get(an)
            if nguon:
                ban=[kk if sa==nguon else None for sa,kss in B['noi'][an][h] for kk in kss]
            for i in range(len(ks)):
                e=i-tr+k            # khung hieu ung k dung luc trung
                if nguon: e=ban[ks[i]]
                if e is None: continue
                if not 0<=e<len(fs): continue
                sau,truoc=fs[e]; o=Image.new('RGBA',(VW,VW))
                if sau is not None:
                    hinh=Image.new('L',(VW,VW)); hinh.paste(C.crop((i*CW,j*CW,(i+1)*CW,(j+1)*CW)).getchannel('A'),(VX-CX,VY-CY))
                    sau=sau.copy(); sau.putalpha(ImageChops.multiply(sau.getchannel('A'),hinh.point(lambda v:0 if v else 255)))
                    o.alpha_composite(sau)
                if truoc is not None: o.alpha_composite(truoc)
                if B.get('mo_mep'): o=mo_mep(o,B['mo_mep'])
                if o.getbbox(): V.alpha_composite(o,(i*VW,j*VW)); vet[i]=True
        BANG.append((gio,vet,tr,len(ks)))
    for i,(a,k) in enumerate(B['nga']): dat(C,a,'west',k,i*CW,len(LOAI)*CW,CW,CX,CY)
    # luot: ngang, xuong, len = 4 khung chay moi huong
    for hh,h in enumerate(THE):
        a=B['di'][2][HUONG.index(h)]
        for i in range(4): dat(C,a,h,i*4,(hh*4+i)*CW,(len(LOAI)+1)*CW,CW,CX,CY)
    print(ten,'don danh: pixel bi cat',tran[0])
    if chi_xem: return D,C,V,COT
    luu(D,f'{GOC}/nhan_vat/{ten}_di_chuyen.png'); khoi(D,f'{GOC}/nhan_vat/{ten}_di_chuyen_khoi.png')
    luu(C,f'{GOC}/chien_dau/{ten}_combo.png'); khoi(C,f'{GOC}/chien_dau/{ten}_combo_khoi.png')
    luu(V,f'{GOC}/chien_dau/{ten}_combo_vet.png')
    NL='\n'; TB='\t'
    g=['extends RefCounted',f'## Do tools/nhan_vat_pixellab.py tu tao cho "{ten}". Cung thu tu hang voi combo.gd.','',
       f'const COT := {COT}',f'const HANG := {len(LOAI)+2}',f'const HANG_VET := {len(LOAI)}',f'const HANG_NGA := {len(LOAI)}',f'const HANG_LUOT := {len(LOAI)+1}',
       'const CHI_NGANG := false']+[f'const {k} := {v}' for k,v in B.get('them',{}).items()]+['','const DON := [']
    for gio,vet,tr,n in BANG:
        assert len(gio)==n and tr<n-3, (gio,tr)
        g.append(TB+'{gio = %s, vet = %s, truoc = true, trung = %d, gong = [0, 1], vao_gong = %d, vao_phan = 0},'%(gio,str(vet).lower(),tr,min(1,tr-1)))
    open(f'{GOC}/chien_dau/{ten}_combo.gd','w',newline=NL).write(NL.join(g+[']','']))
    print(ten,'di',D.size,'combo',C.size,'vet',V.size,'COT',COT)

if __name__=='__main__':
    for t in sys.argv[1:] or BO: lam(t)
