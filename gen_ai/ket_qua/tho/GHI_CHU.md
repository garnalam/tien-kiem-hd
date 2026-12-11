# Thổ quốc – ghi chú dựng nhân vật

- Nam đại rìu: PixelLab bf45b0ce-a7be-4106-b7fd-5c61c2074848 (Idle, rìu sau lưng), không vũ khí 6ff769d9-… (Khong_vu_khi).
  Tải về: nam_riu/dl.
- Nữ song đao: PixelLab 38fcc5d7-2a71-41e2-bd49-720b113358e9 (Idle, hai đao chéo sau lưng),
  không vũ khí d894032e-73c8-401c-b02c-7d0bd8dec2c1. Tải về: nu_song_dao/dl.
- Concept: concept_nam_riu.png, concept_nu_song_dao.png. Khung đầu tự đặt cho đòn đánh: bd/ (upload_bd.txt).

Di chuyển: dung8, di16, chay16 (+ chay_mau cho nữ chạy lên), trung_don2, nga (khung 3 có vệt AI đỏ nên dùng trung_don2 khung 4).

Đòn đánh (tools/nhan_vat_pixellab.py, BO "tho_riu" và "tho_song_dao")
- Mỗi đòn có 2 bản: pixminimax (tên thường) và v3 (đuôi _v3). Chọn bản sạch hơn từng hướng; khung AI vẽ vệt chém thì bỏ,
  để hiệu ứng trong game vẽ vệt chém thay.
- Nữ song đao: ở bản v3 nhìn từ sau vẫn còn bao đao trên lưng lúc đang cầm đao -> dùng bản pixminimax (lưng trống) khi được.
  K hướng lên (pixminimax) chỉ có 7 khung sạch, còn yếu; nên làm lại sau.

SỬA TAY SAU KHI TẢI dl (phải chạy lại mỗi lần tải lại dl của nữ, từ thư mục gốc dự án):
  ~/anaconda3/python.exe -I tools/sua_bao_tho.py      # đầu bao đao ở hông (hướng trước) AI tô hồng -> nâu
  ~/anaconda3/python.exe -I tools/sua_song_dao_huong.py  # gồm luôn sua_dao_j3_tho.py (lưỡi nâu -> thép), cộng:
      hướng trước: lưỡi hồng -> thép, xóa chuôi trên vai khi đã cầm đao, J khung 2-6/11-12 và JJ khung 9 thay lưỡi
      (liềm cán dài / mảnh như chỉ) bằng lưỡi cắt từ JJ; hướng sau: vẽ hai bao RỖNG chéo trên lưng, K lưỡi -> thép.
      Không chạy riêng sua_dao_j3_tho.py sau bước này (nó sẽ ghi đè).
  Bản gốc nằm ở nu_song_dao/goc_sua/. KHÔNG để file lạ (vd .goc) trong thư mục khung của dl: builder đọc mọi file
  trong đó nên thứ tự khung sẽ lệch.

Hiệu ứng (vfx_workbench, gen_ai/ket_qua/tho/vfx; đã lưu trong My effects trên pixellab.ai; màu đất vàng/nâu)
- riu_chem (J1), riu_quet (J2): vẽ hướng trái, xoay cho hướng khác.
- riu_bo_west/south/north (J3): bổ rìu xuống đất -> đá trồi, đất nứt, bụi.
- riu_k_west/south/north (K): tụ lực, rìu bổ -> hàng cọc đá trồi lên theo hướng chém (Sơn băng).
- song_chem (J1): vệt chém chéo vàng. song_quet (J2): ba nhát chém liên hoàn.
- song_bo_west/south/north (J3): chém chữ X xuống đất, nứt đất, bụi.
- song_k_west/south/north (K): tụ lực, chém chữ X / liên hoàn, cọc đá trồi theo hướng chém (Lốc cát).
  song_k_north dài 22 khung (hoạt cảnh chỉ có 17) vì đòn trúng ở khung 15 – hiệu ứng chạy tiếp sau khung trúng.
- Quy tắc builder: khung hiệu ứng = số tệp của khung trúng, rồi cứ mỗi ô game tăng 1 (không theo số tệp sau đó).

Hình đạn (tools/ve_tho.py -> chien_dau/): tho_khi, tho_nho, tho_lon.
Game: BO_HINH "tho_riu", "tho_song_dao" (F2 để đổi). Màu theo hệ: chien_dau.gd mau_den / mau_no / mau_vong; kiem_khi_bay.gd đèn tho_khi.
Duyệt: duyet/tho_riu_don_danh.gif, duyet/tho_song_dao_don_danh.gif.

## Nữ song đao – J hướng sau (10/12/2026)
- Bỏ bao vẽ thêm ở hướng sau (`VE_BAO_SAU = False` trong `tools/sua_song_dao_huong.py`).
- J sau dùng `dl/Idle/animations/J1_song_len_moi/north`: PixelLab chỉ vẽ người không vũ khí theo khung xương,
  đao chuẩn ghép bằng `tools/j_sau_song_dao.py` (bản A, rút xong không còn bao). Khung 000 = hình đứng, 001-012 = đòn.
  Làm lại: `python tools/j_sau_song_dao.py ghep <thư mục người> <ra>` rồi cắt (10,22,150,154) như lúc cài.
- Vệt chém J hướng sau: `vfx/song_chem_north` do `tools/vet_j_sau_song_dao.py` vẽ (hai vệt lưỡi liềm hai bên theo đường mũi đao,
  khung hiệu ứng 5-8 khớp khung đòn 5-8). Sửa khung đòn thì chạy lại script này.
- JJ hướng sau: `J2_song_len_moi/north` (cùng cách: `j_sau_song_dao.py ghep JJ ...`, vệt `vet_j_sau_song_dao.py JJ` -> `vfx/song_quet_north`).
  Hai lần quét ngang, tâm cung ở vai, cung bầu dục. `hat` và `dam` hướng sau cũng chuyển sang bản _moi để khớp vệt riêng.
- JJJ hướng sau: `J3_song_len_moi/north` (`j_sau_song_dao.py ghep JJJ ...`; khung 7-10 vẽ lại riêng từ khung 6 vì AI vẽ tay chống hông).
  Hiệu ứng bổ đất dùng lại `vfx/song_bo_north`: start_frame 5->7, vết nứt + chớp dời ra 5 px mỗi bên cho trùng mũi đao
  (bản gốc: `manifest.json.goc`, `*.png.goc`).

## Phái đàn tranh (10/12/2026) — thay nữ song đao
- Concept người dùng chốt: mau_dan.webp (cắt: concept_dan_1..4.png; 1 = nữ đeo đàn, 3 = nam đeo đàn).
- PixelLab (pro, low top-down, cùng style_character với các nhân vật cũ):
  - Nữ: 257d2529-4f54-45d5-b67d-285ebd7984b7 (cỡ 88) -> nu_dan2/dl. Bản cỡ 96 (34bf67ed…) bị to hơn các nữ khác, bỏ.
  - Nam: edf9760b-d7a0-45c3-a52b-f0cb01be2a55 (cỡ 100) -> nam_dan3/dl. Bản 112 (2c50f72b…) nhỏ, non; bản 124 (e61c032a…) quá to; bỏ.
  - So cỡ với các nhân vật cũ: duyet/dan_duyet.png.
- Không vũ khí: nữ fa3a146b-a0cc-4458-ae0f-3eee7a5ab9a8, nam 22cacd6c-9df9-4385-bfba-b6562f2a1a98.
- Di chuyển (pixminimax trên Khong_vu_khi, gắn đàn cố định từng khung bằng tools/vu_khi_lung.py -> dl/Ghep):
  dung8, di16, chay16, trung_don2 cho 3 hướng; hướng lên dùng mẫu chuẩn PixelLab vì pixminimax hỏng:
  nữ chạy lên = chay_mau (bản pixminimax xoay nghiêng người); nam đi lên = di_mau, chạy lên = chay_mau
  (bản pixminimax mất áo khoác ngoài, chân gần như đứng yên). nga: v3 trên Idle (có đàn).
  trung_don2 khung 0–1 AI vẽ vệt đỏ -> đưa vào sach. Xem: duyet/dan_di_chuyen.gif.

## Đòn đánh và đưa vào game (10/12/2026)
Cả hai đánh xa bằng sóng âm (người dùng chốt: "Cả hai đánh xa"; K cũng phải đánh xa).
- Đòn PixelLab pixminimax, khung đầu JJ/JJJ/K = khung cuối J (bd_dan/upload.txt). Khung AI vẽ vệt/bụi: nữ lọc bằng
  `xoa_vet.py <nguồn> <đích>` thành hoạt cảnh `*_s` (xoá vùng sáng nối với nền + mảnh vụn); nam chỉ bỏ mảnh vụn
  (`xoa_vet.py ... chi_manh`) vì áo kem của nam không có viền, bị xoá thủng. Khung còn vệt thì bỏ hẳn (xem BO trong builder).
- Nữ: J rút đàn gảy (sóng âm 3 vòng), JJ quét dây, JJJ nâng đàn đập đất -> vòng chấn động + 3 cụm gai đất nối nhau phía trước,
  K "Sơn Hà Khúc": quỳ đập đàn -> bức sóng âm lớn cày đất bay xa, xuyên thấu, hết tầm nổ vòng chấn động.
- Nam: J/JJ sóng mảnh nhanh, JJJ đàn nổi lên chơi dồn -> xả 6 luồng so le, K "Thiên Âm Phá": giơ hai ngón tay ->
  trận đồ vàng ở chỗ địch, 0.42 giây sau cột sóng âm giáng xuống hất tung.
- Hiệu ứng PixelLab vfx_workbench (My effects: "Tho dan - ..."), tệp ở vfx_dan/, đưa vào game bằng
  `python tools/vfx_dan_tranh.py` -> chien_dau/tho_dan_*.png (bản _xuong/_len xoay sẵn cho sóng bay dọc màn hình).
- Game: builder BO 'tho_dan_nu' / 'tho_dan_nam' (`python tools/nhan_vat_pixellab.py tho_dan_nu tho_dan_nam`),
  nhan_vat.gd BO_HINH + _dan_song_am / _xa_song_am + chiêu "son_ha" / "thien_am", chien_dau/song_am_bay.gd,
  chien_dau.gd: hieu_ung_dat, vong_chan_tho, ban_song_am, gai_dat_tho, song_lon_tho, thien_am_pha.
  tho_song_dao bỏ khỏi danh sách nhân vật (tệp vẫn còn).
- Xem trước đã duyệt: duyet/dan_danh_nu.gif, dan_danh_nam.gif, dan_k_nu.gif, dan_k_nam.gif.

## Đổi JJJ nam <-> nữ (11/12/2026)
Người dùng: đổi JJJ của nam thành của nữ và ngược lại; đòn đập đất phải xa bằng tầm đánh thường.
- Nữ JJJ mới: J3_xa_* (ôm đàn ngang hông chơi dồn) lọc thành J3_xa_*_s, xả 5 luồng sóng âm nữ so le (_xa_song_am).
- Nam JJJ mới: J3_dap_* (nâng đàn qua đầu đập đất), bỏ các khung AI vẽ vệt trắng/bụi lúc đập (không lọc vì áo kem bị thủng).
  gai_dat_tho(cho, huong, sat, tam_xa=10): hàng gai cách nhau 1.2 m chạy tới đúng tầm sóng đánh thường của nam.
- Bản JJJ cũ vẫn còn: nữ J3_dan_*_s (đập đất), nam J3_dan_* (xả sóng).
- Xem trước: duyet/dan_danh_nu2.gif, dan_danh_nam2.gif.
