> **09/12/2026: bỏ kim1_nam.** Người dùng bỏ nhân vật này. Đã gỡ khỏi game (`nhan_vat/nhan_vat.gd` chỉ còn bộ `goc`) và cất toàn bộ file vào `kho/du_phong_kim1_nam_20261209/`. Nhân vật mới làm theo `gen_ai/NHAN_VAT_MOI.md`: mỗi con một dáng chạy riêng, vẽ trên khuôn trắng `gen_ai/khuon/` (không dùng hình nhân chung nữa). Các mục về kim1_nam bên dưới chỉ để tham khảo.

# Kế hoạch: làm thành công nhân vật đầu tiên (kim1_nam, Thiên Cương Môn)

**Mục tiêu:** kim1_nam chơi được trong game, chất lượng ngang nhân vật chính hiện tại: đủ khung, mượt, đồng nhất. Làm xong một nhân vật thì có quy trình chuẩn để làm 19 nhân vật còn lại.

## Thế nào là "đạt"

| Tiêu chí | Yêu cầu |
|---|---|
| Đồng nhất cỡ | Mọi khung cùng chiều cao người, cùng cỡ đầu (lệch tối đa 1 pixel) |
| Đồng nhất màu | Một bảng màu chung, viền tối 1 pixel liền nét |
| Đủ khung di chuyển | Đứng thở, đi, chạy × 3 hướng × 8 khung (72 khung), như nhân vật gốc |
| Đủ khung chiến đấu | 3 đòn combo × 3 hướng, đòn hất, đòn đâm, lướt, trúng đòn, ngã |
| Vũ khí | Tay không; mỗi khung đánh có điểm cầm để game ghép kiếm |
| Không tự chế | Không có khung "dựng tạm". Khung nào chưa có thì ghi rõ là thiếu |

## Các chặng (qua duyệt mới sang chặng sau)

### Chặng 1: thử quy trình bảng tư thế

- **Bạn:** gen 2 ảnh theo bảng tư thế `di_ngang` và `chay_ngang` (`gen_ai/tu_the/HUONG_DAN.md`).
- **Tôi:** chuyển sang sprite theo đúng lưới bảng, xuất `.ase` để xem, đặt cạnh nhân vật gốc.
- **Đạt khi:**
  - Đủ 8 khung, theo đúng tư thế (có vung tay).
  - Cỡ người bằng nhau trong cùng một bảng và giữa hai bảng.
  - Đúng thiết kế nhân vật.
  - **Không "sôi hình":** chi tiết (tóc, mặt, áo) giữ nguyên giữa các khung, chỉ tay chân đổi.
- **Không đạt** sau 2–3 lần gen thì dùng khung xương nhân vật gốc, vẽ lại mảnh theo thiết kế mới. (PixelLab đã loại: quá khó dùng.)
- **Tình trạng (09/12/2026):**
  - Lần 1 (8 bảng): đúng cỡ, đủ khung, nhưng sôi hình.
  - Đã xử lý: khoá đầu mỗi hướng; dáng đứng thở bằng một hình vẽ (`tools/khoa_chi_tiet.py`).
  - Đi/chạy ngang vẫn sai dáng và thân áo nhấp nháy; thiếu `dung_ngang`.
  - Lần 2: gen lại 3 bảng ngang bằng ảnh mẫu sprite + hình nhân sạch + câu lệnh chống sôi hình (`gen_ai/tu_the/HUONG_DAN.md`).
  - Kết quả lần 2: đủ 9 động tác × 8 khung, mức nhấp nháy ngang nhân vật gốc. Đầu khoá được dò bằng khớp màu, căn ngang theo đầu nhân vật gốc. Chờ duyệt để sang chặng 2 (đưa vào game).

### Chặng 2: đủ di chuyển, đưa vào game

- **Bạn:** gen 7 bảng còn lại (đứng × 3 hướng, đi lên/xuống, chạy lên/xuống).
- **Tôi:**
  - Chuyển tất cả bằng **một công cụ, một chuẩn cỡ**.
  - Sửa tay lỗi nhỏ.
  - Xuất `.ase` cho bạn duyệt.
  - Đưa vào game ở dạng bản thử, có công tắc đổi lại nhân vật cũ.
- **Đạt khi:** bạn và sếp đi lại trong game thấy ổn.
- **Tình trạng (09/12/2026): ĐẠT.**
  - Đầu và thân trên nhún đúng nhịp từng khung của nhân vật gốc khi đi/chạy (`nhun` trong `tools/khoa_chi_tiet.py`).
  - Gọt về 20 màu như nhân vật gốc, bỏ đốm lẻ 1–2 px.
  - Trong game: `nhan_vat/kim1_nam_di_chuyen.png`, phím F2 đổi qua lại nhân vật gốc.

### Chặng 3: chiến đấu (lối đánh Thiên Cương Môn)

- **Tôi:** dựng bảng tư thế cho từng đòn: chém ngang, xoay người chém vòng, rút đao lướt xuyên, vẩy hất, đâm, lướt, trúng đòn, ngã. Mỗi đòn có 3 hướng.
- **Bạn:** gen theo bảng, kèm kiếm.
- **Tôi:** tách kiếm, đánh dấu điểm cầm, nối vào hệ combo hiện có, vẽ vệt chém.
- **Đạt khi:** đánh thử trong game thấy mượt, đòn ra đúng nhịp.
- **Tình trạng (09/12/2026):**
  - Bảng đòn: `gen_ai/tu_the/don/` (`tools/mau_don.py`). Ô 112×104 px game, người cùng cỡ bảng di chuyển.
  - Hình nhân lấy từ **khung vẽ tay** của nhân vật gốc (40, 41, 43, 33 và các mảnh tay, đao vẽ tay của `tools/ve_don.py`). Bản đầu dùng tay ống tròn của `ve_combo.py`, khớp tay và đao trông giả nên đã bỏ.
  - Theo SLYNYRD Pixelblog 56: 4 tư thế mỗi đòn (lấy đà, vung, chém tới, thu về). Vệt chém do game vẽ, giữ lâu ở lấy đà và chém tới. Đao vẽ xanh lam đủ dài; tôi tô lại theo vũ khí đang trang bị.
  - Đòn 1: 3 bảng `chem1_*` (ngang: bổ từ trên xuống; trước: chém chéo; sau: hất chéo lên).
  - Đã xem đòn đánh của toàn bộ nhân vật trong 5 game ở `games-project` (khoảng 190 bộ). Bảng ý tưởng: `gen_ai/tham_chieu/don_tham_khao.png`.
  - Rút ra từ các game đó:
    - Mỗi đòn chỉ 5–8 tư thế thân người khác nhau; phần lớn khung còn lại là giữ nguyên tư thế, để vệt chém hoặc hiệu ứng tạo chuyển động. Vừa bảng 8 khung.
    - Nhịp chung: lấy đà (lùi đao, hạ trọng tâm), một khung vung thật nhanh, rồi **giữ lâu** ở thế chém xong.
    - Đòn lướt dùng khung bóng mờ, nhân vật hiện ra ở phía bên kia địch.
    - Vệt chém, đao khí là lớp riêng, không vẽ chung vào người (game mình cũng thế: `combo_vet.png`).
  - Bộ đòn đề xuất cho Thiên Cương Môn: chém ngang (J), xoay người chém vòng (J-J), rút đao lướt xuyên (J-J-J), vẩy hất (J-J-K), chiêu đao khí trăng khuyết (K).
  - **Sửa đòn đánh nhân vật gốc trong game (09/12/2026):**
    - Bản cũ dùng tay ống tròn và đao xoay bằng máy, nhiều khung chèn, nên khớp tay và đao trông giả.
    - Bản mới chỉ dùng khung vẽ tay (fr 33–50, D1–D3, U1–U3), không chèn khung, không xoay đao. Nhịp SLYNYRD: lấy đà, vung, chém tới (giữ), thu về.
    - Vệt chém bám mũi đao thật (`khop_vet` trong `tools/ve_combo.py`).
    - `combo.gd` có thêm `gong`, `vao_gong`, `vao_phan` thay cho số khung cứng trong `nhan_vat.gd`.
    - Bản cũ lưu ở `kho/du_phong_combo_cu_20261209/`.
  - **Chém xuống/lên nhân vật gốc đã được duyệt (09/12/2026)** sau nhiều vòng sửa theo ảnh mẫu người dùng gửi:
    - Giơ đao (trước): nắm tay ngang đỉnh đầu, lưỡi 79/5 vắt qua trên tóc.
    - Chém xong (trước): tay buông, đầu chuôi ló trên nắm tay, đao 78/6 chếch ra ngoài, mũi cong xuống.
    - Giơ đao (sau): U3 với đao lật 78/0.
    - Chém xong (sau): tay buông, đao 78/3 chếch ra ngoài.
    - Tất cả là mảnh vẽ tay gốc, xem `DX_`, `UX_`, `D1_`, `U3_` trong `tools/ve_combo.py`.
  - Việc tiếp: bảng tư thế chém xuống/lên của kim1_nam (`tools/mau_don.py`) vẫn dùng hình ghép cũ có tay thừa, phải đổi sang các tư thế trên trước khi gen; sau đó gen thử `chem1_ngang`.

### Chặng 4: hoàn thiện và nhân rộng

- Chân dung hội thoại, icon vũ khí, hiệu ứng chiêu hệ Kim.
- Ghi quy trình thành danh sách việc từng bước cho các nhân vật sau.

## Quy tắc làm việc

- Mỗi bước đều có ảnh hoặc file `.ase` để duyệt trước khi đi tiếp.
- Không tự chế khung để lấp chỗ trống.
- Mọi ảnh đi qua cùng một công cụ chuyển đổi, cùng một chuẩn cỡ (lưới bảng tư thế).
- Chỉ đụng vào game khi đã duyệt. Luôn giữ nhân vật cũ làm dự phòng.

## Số ảnh cần gen (ước tính)

| Chặng | Số ảnh |
|---|---|
| 1 | 2 |
| 2 | 7 |
| 3 | Khoảng 25 (8 đòn × 3 hướng, cộng thử lại) |
