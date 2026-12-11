"""Bo don 9 nhan vat moi (11-12/12/2026): moi phai them nguoi khac gioi, J/JJ/JJJ rieng, K cung hieu ung voi ban cung phai.
Chi la du lieu: tools/nhan_vat_pixellab.py doc NV9 de tao muc BO; khung trung tu tools/bo_nv9_trung.json
(tools/trung_nv9.py uoc luong, da soat bang mat). Khung 0 = khung dau (trung voi khung cuoi don truoc) nen bo.
Khung AI ve vet cong / vun thi bo han; vun roi rac bo bang 'sach' (chi giu khoi lien than).
Ten hoat canh: ngang = west, xuong = south, len = north."""


def R(n=12, bo=(), chi=None):
    """khung 1..n, bo cac khung trong 'bo' (hoac chi lay 'chi')."""
    return tuple(chi) if chi else tuple(k for k in range(1, n + 1) if k not in bo)


def A(ten, len_=None, xuong=None, ngang=None):
    """ten hoat canh 3 huong: <ten>_ngang/_xuong/_len, rieng tung huong neu dua vao."""
    return {'west': ngang or f'{ten}_ngang', 'south': xuong or f'{ten}_xuong', 'north': len_ or f'{ten}_len'}


NV9 = {
    # ---- Kim nu giao (ban: kim_giao nam) ----
    'kim_giao_nu': dict(
        thu='kim/nu_giao', ban='kim_giao', he='kim',
        j1=(A('J1_giao_nu'), {'west': R(), 'south': R(bo=(3, 7)), 'north': R()}),
        j2=(A('J2_giao_nu'), {'west': R(), 'south': R(), 'north': R()}),
        j3=(A('J3_giao_nu'), {'west': R(), 'south': R(bo=(3, 4)), 'north': R()}),
        chieu=(A('K_giao_nu', len_='K_giao_nu2_len'), {'west': R(16), 'south': R(16), 'north': R(16)}),
        sach=('J3_giao_nu_xuong',)),
    # ---- Kim nam kiem (ban: kim_kiem nu) ----
    'kim_kiem_nam': dict(
        thu='kim/nam_kiem', ban='kim_kiem', he='kim',
        j1=(A('J1_kiem_nam'), {'west': R(), 'south': R(), 'north': R()}),
        j2=(A('J2_kiem_nam'), {'west': R(bo=(2, 3, 7)), 'south': R(bo=(5,)), 'north': R()}),
        j3=(A('J3_kiem_nam', len_='J3_kiem_nam2_len'), {'west': R(bo=(5, 6)), 'south': R(bo=(4, 5)), 'north': R(bo=(4,))}),
        chieu=(A('K_kiem_nam'), {'west': R(16), 'south': R(16, bo=(9, 10)), 'north': R(16, bo=(9, 10))})),
    # ---- Moc nu cung (ban: moc_cung nam) ----
    'moc_cung_nu': dict(
        thu='moc/nu_cung', ban='moc_cung', he='moc', xa=True,
        j1=(A('J1_cung_nu'), {'west': R(), 'south': R(), 'north': R()}),
        j2=(A('J2_cung_nu'), {'west': R(), 'south': R(), 'north': R()}),
        j3=(A('J3_cung_nu'), {'west': R(), 'south': R(bo=(8,)), 'north': R(bo=(7,))}),
        chieu=(A('K_cung_nu'), {'west': R(16), 'south': R(16), 'north': R(16)}),
        sach='*'),
    # ---- Moc nam gay (ban: moc_gay nu) ----
    'moc_gay_nam': dict(
        thu='moc/nam_gay', ban='moc_gay', he='moc',
        j1=(A('J1_gay_nam'), {'west': R(), 'south': R(bo=(7,)), 'north': R()}),
        j2=(A('J2_gay_nam'), {'west': R(bo=(7,)), 'south': R(bo=(1, 7, 8, 9)), 'north': R(bo=(3,))}),
        j3=(A('J3_gay_nam4'), {'west': R(bo=(4,)), 'south': R(bo=(3, 4)), 'north': R(bo=(5, 6, 7))}),
        chieu=(A('K_gay_nam'), {'west': R(16, bo=(9,)), 'south': R(16, bo=(8, 9)), 'north': R(16, bo=(10,))}),
        sach='*'),
    # ---- Thuy nu truong (ban: thuy_truong nam) ----
    'thuy_truong_nu': dict(
        thu='thuy/nu_truong', ban='thuy_truong', he='thuy',
        j1=(A('J1_truong_nu2'), {'west': R(), 'south': R(bo=(6, 7)), 'north': R(bo=(7, 8))}),
        j2=(A('J2_truong_nu2'), {'west': R(), 'south': R(bo=(4,)), 'north': R()}),
        j3=(A('J3_truong_nu'), {'west': R(), 'south': R(bo=(9, 10)), 'north': R()}),
        chieu=(A('K_truong_nu'), {'west': R(16), 'south': R(16, bo=(9,)), 'north': R(16, bo=(9,))}),
        sach=('J2_truong_nu2_xuong', 'J3_truong_nu_ngang')),
    # ---- Thuy nam quat (ban: thuy_quat nu) ----
    'thuy_quat_nam': dict(
        thu='thuy/nam_quat', ban='thuy_quat', he='thuy',
        j1=(A('J1_quat_nam'), {'west': R(), 'south': R(), 'north': R()}),
        j2=(A('J2_quat_nam', xuong='J2_quat_nam2_xuong'), {'west': R(), 'south': R(), 'north': R()}),
        j3=(A('J3_quat_nam', ngang='J3_quat_nam2_ngang', xuong='J3_quat_nam2_xuong'),
            {'west': R(bo=(9, 10)), 'south': R(bo=(8, 9, 10)), 'north': R(bo=(2, 3, 4, 5))}),
        chieu=(A('K_quat_nam'), {'west': R(16), 'south': R(16, bo=(13,)), 'north': R(16, bo=(10,))}),
        sach=('J3_quat_nam_len',)),
    # ---- Hoa nu dai dao (ban: hoa_dai_dao nam) ----
    'hoa_dai_dao_nu': dict(
        thu='hoa/nu_dai_dao', ban='hoa_dai_dao', he='hoa',
        j1=(A('J1_dd_nu'), {'west': R(bo=(7,)), 'south': R(bo=(6, 7)), 'north': R(bo=(7,))}),
        j2=(A('J2_dd_nu'), {'west': R(bo=(6,)), 'south': R(bo=(2, 7, 8)), 'north': R(bo=(7,))}),
        j3=(A('J3_dd_nu', len_='J3_dd_nu2_len'), {'west': R(bo=(6,)), 'south': R(bo=(7, 8)), 'north': R(bo=(6, 7))}),
        chieu=(A('K_dd_nu'), {'west': R(16, bo=(11, 12)), 'south': R(16, bo=(11,)), 'north': R(16, bo=(9, 10, 11))}),
        sach='*'),
    # ---- Hoa nam phi tieu 4 canh (ban: hoa_tieu4 nu); phi tieu bay la dan trong game ----
    'hoa_tieu4_nam': dict(
        thu='hoa/nam_tieu4', ban='hoa_tieu4', he='hoa', xa=True,
        chay=['chay_mau', 'chay_mau', 'chay16'],   # thu tu HUONG: len, xuong, trai (chay16 truoc/sau AI quay ngang nguoi)
        K_GIU='[13, 12, 12]',   # K: giu khung tay vuon ra (chi so trong hang trai/xuong/len) toi khi phi tieu bay ve
        dau_moi_don=True,   # moi don bat dau tu tu the dung (sau khi nem, phi tieu sau lung co the mat)
        o_di=144,   # o di/chay 144 (nguoi cao, toc dung): o 112 cat dinh toc
        j1=(A('J1_tieu_nam'), {'west': R(bo=(8,)), 'south': R(), 'north': R(bo=(7, 8))}),
        j2=(A('J2_tieu_nam'), {'west': R(), 'south': R(chi=(1, 2, 3, 4, 5, 6, 12)), 'north': R(chi=(1, 2, 3, 4, 8, 9, 10, 11, 12))}),
        j3=(A('J3_tieu_nam'), {'west': R(bo=(7,)), 'south': R(chi=(1, 2, 3, 4, 5, 6, 12)), 'north': R(chi=(1, 2, 3, 4, 7, 8, 9, 10, 11, 12))}),
        chieu=(A('K_tieu_nam', len_='K_tieu_nam2_len'), {'west': R(16), 'south': R(16, bo=(13, 14)), 'north': R(16, bo=(13, 14))}),
        sach='*'),
    # ---- Tho nu riu (ban: tho_riu nam) ----
    'tho_riu_nu': dict(
        thu='tho/nu_riu', ban='tho_riu', he='tho',
        o_di=128,   # rìu sau lưng lòi ra ngoài ô 112 khi quay lưng
        j1=(A('J1_riu_nu'), {'west': R(bo=(9,)), 'south': R(), 'north': R()}),
        j2=(A('J2_riu_nu'), {'west': R(), 'south': R(), 'north': R()}),
        j3=(A('J3_riu_nu'), {'west': R(bo=(5,)), 'south': R(bo=(5,)), 'north': R(bo=(7,))}),
        chieu=(A('K_riu_nu', xuong='K_riu_nu2_xuong', len_='K_riu_nu2_len'),
               {'west': R(16, bo=(3, 4, 5, 9)), 'south': R(16, bo=(5, 12, 13)), 'north': R(16, bo=(9, 10))}),
        sach='*'),
}
