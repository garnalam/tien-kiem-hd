# Thủy quốc – ghi chú dựng nhân vật

- Nam trượng: PixelLab b653ee7b-2154-4dc4-92ad-47d6fab3cbca (Idle, có trượng), không vũ khí 9d8a4dc2-9461-430f-a4d6-f87519701986. Tải về: nam_truong_v2/dl_kvk
- Nữ quạt: PixelLab 5163ca79-27fa-4e5b-a6c3-76592332ef2b (ô 96, có quạt), không vũ khí 86243bcd-f0cb-45b0-9a2d-959acdf66f8d. Tải về: nu_quat_v3/dl_kvk
- Mẫu gốc: mau_goc.png (người 1 = nam trượng, người 4 = nữ quạt)

Di chuyển (gen trên Khong_vu_khi, ghép vũ khí bằng tools/vu_khi_lung.py):
- dung8, di16, chay16 (south/north/west), trung_don2 (west; có vệt đỏ AI -> loc_bang/sach)
- Nam trượng chạy ngang dùng chay16_v3 (chay16 và chay16b pixminimax vẽ quần xanh ngọc, sai với lúc đứng/đi)
  -> trong BO: ghep anim thêm 'chay16_v3', di=[['dung8']*3,['di16']*3,['chay16','chay16','chay16_v3']]
