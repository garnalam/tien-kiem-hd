# Hỏa quốc – ghi chú dựng nhân vật

- Nam đao: PixelLab ff36d81d-a513-438e-8065-d056f81cf884 (Idle, đao sau lưng), không vũ khí cbd5895f-d8f2-4bc3-8a46-a7e246848105.
  Tải về: nam_dao/dl (đòn đánh trên Idle), nam_dao/dl_kvk (di chuyển trên Khong_vu_khi, đã ghép đao).
- Nữ phi tiêu: PixelLab 7d18cc38-4b01-46d6-89f5-d1a6f7586b70 (ô 96), không vũ khí cc926351-8967-4aae-9cba-80645c1c2118,
  bao tiêu sau lưng 7715f873-ec92-44b4-aa46-86118f14a106 (Tieu_sau_lung). Tải về: nu_tieu/dl.
- Mẫu gốc: mau_goc.png. Khác mẫu: phi tiêu đeo hông đổi thành bao tiêu sau lưng (ghép hông bị vụn đè lên chân).

Di chuyển: dung8, di16, chay16 (+ chay_mau = template "running" cho nữ chạy xuống), trung_don2, nga.

Đòn đánh
- Nam đao: gen trên Idle từ hình xoay đặt trong ô 128 (bd/), J2/J3 lên và K xuống làm lại bằng v3 (pixminimax quay sai hướng).
  Lưỡi đao cầm tay AI tô bạc trơn -> builder `luoi_lua` tô vân lửa giữa lưỡi như lúc đeo sau lưng.
  K lên: quần xanh lam -> `quan_den`. K ngang/xuống nối với đoạn rút đao J1 (`noi` K_noi_ngang, K_noi_xuong).
  Đã soát hướng đao từng khung: chuôi trong tay, mũi hướng ra ngoài, lưng cong đúng.
- Nữ phi tiêu: gen trên Khong_vu_khi (bản trên Tieu_sau_lung làm mất bao tiêu, J2 xoay ngang người),
  rồi gắn bao tiêu từng khung (vu_khi_lung.lam_thu_muc tự tìm chỗ hình xoay trong ô lớn hơn).
  Phi tiêu AI vẽ bay dưới chân (hướng xuống) -> builder `cat` xóa từ hàng y trở xuống ở vài khung.

Hiệu ứng (vfx_workbench, gen_ai/ket_qua/hoa/vfx; đã lưu trong My effects trên pixellab.ai)
- dao_chem (J1), dao_quet (J2): vẽ hướng trái, xoay cho hướng khác.
- dao_bo_west/south/north (J3): lửa bùng từ đất chỗ đao bổ xuống, riêng từng hướng.
- dao_hoa_long_west/south/north (K): tụ lửa trên đao giơ cao, chém lửa, hàng lửa chạy dọc mặt đất.
  Hoạt cảnh nối: `vfx_nguon` cho biết hiệu ứng vẽ trên hoạt cảnh gốc nào; khung hiệu ứng theo số tệp của hoạt cảnh gốc.
- tieu_phong (J1/J2/J3/hất/đâm): phi tiêu đỏ lên trong tay, chớp lửa và vệt lửa lúc phóng.
- tieu_vu_* (K): cánh lửa phượng hai bên, vòng lửa bung, vòng lửa lúc đáp đất.

Hình đạn (tools/ve_hoa.py -> chien_dau/): hoa_khi, hoa_nho, hoa_lon (cầu lửa), tieu_bay, tieu_khi, tieu_nho, tieu_lon.
Game: BO_HINH "hoa_dao", "hoa_tieu". Nữ dùng BAN_XA + TIEU (phi tiêu lửa thay mũi tên), chiêu K ROI "tieu" (mưa phi tiêu).
Màu theo hệ: chien_dau.gd mau_den / mau_no / mau_vong.

## Thiết kế lại theo ảnh mẫu (10/12/2026)
- Ảnh mẫu: `mau_moi.webp`; cắt `concept_nam_dai_dao.png` (người 1), `concept_nu_tieu4.png` (người 4).
- Nam đại đao: PixelLab 32f3c2b4-8da8-4eee-bdfa-ab256c58f8d4 (ô 112). Trạng thái `Dao_sau_lung` c25b760d-1b48-4d08-932a-6cf36bf92919
  (vẽ lại cho hai hướng ngang có đao; dùng làm hình "có vũ khí"), `Khong_vu_khi` 9bdcb801-a4b7-4b1f-a179-711dfa0e0194. Thư mục `nam_dai_dao/dl`.
- Nữ phi tiêu 4 cánh: PixelLab 084db458-a041-4a9d-9874-a22feb0c111a (ô 96), `Khong_vu_khi` 4e9649b1-bf49-47ad-8e64-f7cd2d21e2cd. Thư mục `nu_tieu4/dl`.
- Đã có: dung8/di16/chay16/trung_don2 (pixminimax, trên bản không vũ khí, ghép vũ khí cố định) và nga (v3, trên bản có vũ khí).
- Chưa có: J/JJ/JJJ/K, hiệu ứng; game vẫn dùng `hoa_dao`/`hoa_tieu` cũ. Xem thử: `duyet_di_chuyen_moi.gif`.
- J nam (rút đại đao, chém chéo xuống): `Dao_sau_lung/animations/J1_dd_ngang|xuong|len` (pixminimax, khung đầu bd/nam_dd_*, ô 144).
  Bỏ khung AI vẽ vệt: ngang 8, xuống 7, lên 5. Dãy dùng: ngang (0,2,4,5,6,7,9..12), xuống (0..6,8..12), lên (0..4,6..12).
- J nữ (rút phi tiêu, ném ngang tay): AI vẽ phi tiêu méo cả pixminimax lẫn v3 -> thân tay không `Khong_vu_khi/J1_nem_ngang|nem_xuong|nem_len_v3`
  + phi tiêu chuẩn `nu_tieu4/moi_J/tieu.png` dán ở nắm tay (tools/j_tieu4.py) -> `Ghep/animations/J1_t4m_*`.
  Dãy dùng: ngang (0,4..12) thả ở 9; xuống (0..12) thả ở 8; lên (0..8,11,12) thả ở 9.
- Xem: `duyet_J_moi.gif`. Chưa làm hiệu ứng J (vệt chém đại đao; phi tiêu xoay bay ra rồi quay về).
- Hiệu ứng J nam: `tools/vet_hoa_dai_dao.py` -> `vfx/dd_chem_west|south|north` (lớp behind = vệt lửa bị người che, front = tàn lửa + chớp ở mũi đao).
  Khung hiệu ứng e = kt + (i - tr) theo dãy khung dùng; tâm cung/bán kính dò từ đường mũi đao. Xem: `duyet_J_dd_vet.gif`.
- Phi tiêu bay nữ: `tools/ve_tieu4.py` -> `chien_dau/tieu4_bay.png` (đúng phi tiêu cầm tay) + `tieu4_lua.png` (vòng lửa xoáy).
  Ý định trong game: bay ra chậm dần (~7 đơn vị), quay về người nhanh dần, xoay tròn, trúng được cả lượt đi lẫn về; về tới người thì biến mất
  (phi tiêu lại nằm sau lưng). CHƯA viết code game (làm khi đưa nhân vật vào game). Xem thử: `duyet_J_tieu4_bay.gif`.
- JJ nam (xoay đại đao quét ngang): ngang `J2_dd_ngang` dãy (0..5,7..12) trúng 7; xuống `J2_dd_xuong` (0..7,9..12) trúng 9;
  lên `J2_dd_len_c` (pixminimax có khung cuối ép quay lưng = bd/nam_dd_jj_len_cuoi.png; các bản khác quay mặt ra trước) (0..12) trúng 9.
  Hiệu ứng `vfx/dd_quet_*` (tools/vet_hoa_dai_dao.py JJ_*): cung bầu dục dẹt, nửa vòng gần máy quay (TRUOC) vẽ đè lên người.
- JJ nữ (hai tay giơ phi tiêu qua đầu, ném mạnh): thân `Khong_vu_khi/J2_nem_ngang|nem_xuong|nem_len` + tools/j_tieu4.py J2 -> `Ghep/J2_t4m_*`.
  Dãy: ngang (0..12) thả ở 9; xuống (0..6,8..12) thả ở 8; lên (0..7,9..12) thả ở 9. Xem: `duyet_JJ_dd_vet.gif`, `duyet_JJ_tieu4.gif`.
  Game: đòn 2 của cung thủ bắn 2 mũi; nữ phi tiêu 4 cánh sẽ đổi thành 1 phi tiêu (khi viết code boomerang).
- JJJ nam (nhảy lên bổ đại đao xuống đất): khung AI ở `Dao_sau_lung/J3_dd_ngang|J3_dd_xuong|J3_dd_len_v3` (bản pixminimax hướng lên bị lăn/quay ngang -> bỏ),
  dọn bụi/tia sáng AI bằng tools/j3_dai_dao.py -> `Ghep/J3_dd_*`. Dãy: ngang (0..5,7..12) trúng 7; xuống (0..5,8..12) trúng 8; lên (0..6,8..12) trúng 8.
  Hiệu ứng `vfx/dd_bua_*` (tools/vet_hoa_bua_dat.py): chớp sáng, cột lửa, vòng lửa loang mặt đất, lưỡi lửa, vết nứt, tàn lửa. Xem `duyet_JJJ_dd_vet.gif`.
- JJJ nữ (nhảy lên, giơ phi tiêu sau đầu, phóng xuống đất phía trước): thân `Khong_vu_khi/J3_nem_ngang|J3_nem_xuong|J3_nem_len_v3` + tools/j_tieu4.py J3
  (hướng lên AI không nhảy -> nhấc khung 5-8 lên 5-9 px). Dãy: ngang (0..8,10..12) thả 11; xuống (0..6,8..12) thả 8; lên (0..12) thả 10.
  Phi tiêu: bay xuống đất ~80 px phía trước, xoáy tại chỗ 6 khung với vòng lửa (vet_hoa_bua_dat COT=False), rồi bay về. Xem `duyet_JJJ_tieu4.gif`.
- K nam "Hỏa long trảm" (giơ đao tụ lửa, chém xuống, hàng cột lửa chạy dọc đất): `Dao_sau_lung/K_dd_ngang|K_dd_xuong|K_dd_len_v3` (16 khung)
  + tools/j3_dai_dao.py K -> `Ghep/K_dd_*`. Dãy (lặp khung cuối cho lửa kịp chạy): ngang (0..10,13..16,16,16,16) trúng 13;
  xuống (0..8,12..16,16,16) trúng 12; lên (0..12,15,16 x6) trúng 15. Hiệu ứng `vfx/dd_hoa_long_*` (tools/vet_hoa_long.py).
- K nữ "Phượng hỏa tiêu vũ" (tung phi tiêu thẳng lên trời, dang tay, cánh phượng lửa): `Khong_vu_khi/K_nem_ngang` (pixminimax),
  `K_nem_xuong_v3`, `K_nem_len_v3` (pixminimax xuống có vệt sáng đè người, lên quay ngang -> bỏ) + tools/j_tieu4.py K -> `Ghep/K_t4m_*`, dùng đủ 17 khung.
  Hiệu ứng `vfx/t4_phuong_*` (tools/vet_hoa_phuong.py): phi tiêu bay lên, cánh phượng, vòng lửa chân. Mưa phi tiêu rơi xuống do game vẽ
  (trong ảnh xem thử chỉ minh hoạ; khi đưa vào game cần hình đạn mưa mới theo phi tiêu 4 cánh). Xem `duyet_K_dd_vet.gif`, `duyet_K_tieu4.gif`.

## K nữ phi tiêu — làm lại "Bánh xe lửa" (10/12)
- Bản cũ (tung lên trời + cánh phượng vẽ tay) bị chê → bỏ (duyet_K_tieu4_cu_bi_che.gif).
- Thân: Khong_vu_khi K2_xoay_* (pmx). Hướng lên ghép K2_len: khung 3–6 lấy từ bản hướng xuống (bản gốc đổi màu quần áo).
- Phi tiêu trong tay: tools/j_tieu4.py ('K2',…): rut 1, tha 8/8/7, bắt lại 13/14/12, từ khung ve về lưng.
- Hiệu ứng (PixelLab vfx_workbench, My effects): vfx/t4_cua_lua/banh.png (lưỡi cưa lửa 144, 16 khung lặp, phi tiêu xoay 22.5°/khung dán đè),
  dat.png (vệt lửa đất 48, 16 khung), bung.png (bùng lửa 96, 9 khung).
- Nhịp: rời tay trơn 3 khung → bùng lửa → lăn 120px để lại lửa đất → xoay tại chỗ 16 khung → về, tắt lửa 3 khung cuối. Xem: tools/xem_k2_tieu4.py

## Đưa vào game (10/12)
- Bộ dựng `tools/nhan_vat_pixellab.py hoa_dai_dao hoa_tieu4` -> nhan_vat/<tên>_di_chuyen*.png, chien_dau/<tên>_combo*.png/.gd.
  F2 trong game: "hoa_dai_dao", "hoa_tieu4" thay cho "hoa_dao", "hoa_tieu" cũ (tệp cũ vẫn còn, chỉ bỏ khỏi BO_HINH).
- Nam: hiệu ứng đòn là lớp vet (dd_chem, dd_quet, dd_bua, dd_hoa_long; mo_mep 14 cho hàng cột lửa K tan dần ở mép ô).
  K "hoa_long": chien_dau.gd hoa_long() đốt quái trong dải 1 m x 5 m trước mặt, lần lượt theo lúc lửa chạy tới.
- Nữ: không có lớp vet; phi tiêu là đạn `chien_dau/tieu4_bay.gd` (boomerang, trúng cả lượt đi lẫn về).
  J ném ngang (7 m), JJ ném mạnh (9 m), JJJ "dat" phóng xuống đất phía trước (2–4,5 m) bùng lửa xoáy tại chỗ, hất/phản công.
  K "banh_lua": lưỡi cưa lửa lăn tới đích (2,5–6 m), xoáy 0,8 s, bay về; người giữ khung K_GIU [12, 13, 11] tới khi phi tiêu về.
  Hình đạn: tools/ve_tieu4.py -> chien_dau/tieu4_xoay|tran|banh|dat|bung.png (16 góc xoay đúng điểm ảnh).
- Đã kiểm tra: Godot headless (không mở cửa sổ) nạp cảnh, đánh J liên hoàn + K cho cả hai, không lỗi.
