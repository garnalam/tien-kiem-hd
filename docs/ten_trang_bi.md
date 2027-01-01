# Tên trang bị

Người dùng chốt ngày 29/12/2026: đồ dùng chung cho mọi nhân vật, **tên = tiền tố vùng + loại đồ**. Không chia đồ theo nhánh class, không có đồ riêng của từng nhân vật.

Các chữ dưới đây là đề xuất, chờ người dùng xem.

| Vùng | Tiền tố |
|---|---|
| Kim | Bạch Kim |
| Mộc | Thanh Mộc |
| Thủy | Huyền Thủy |
| Hỏa | Xích Hỏa |
| Thổ | Hoàng Thổ |
| Trung Châu | Hoàng Triều |
| Hắc Vực | Hắc Ma |

| Bậc | Cấp | Áo | Mũ | Vũ khí |
|---|---|---|---|---|
| 1 | 1 | Bố Y | Bố Mạo | Ngân |
| 2 | 5 | Bì Giáp | Bì Mạo | Cương |
| 3 | 13 | Lân Giáp | Lân Khôi | Lân |
| 4 | 20 | Vũ Giáp | Vũ Mão | Vũ |
| 5 | 30 | Vân Giáp | Vân Mạo | Vân |
| 6 | 40 | Liên Giáp | Liên Hoa Quan | Liên |

Tên vũ khí ghép thêm loại ở cuối: Kiếm, Thương, Cung, Côn, Trượng, Phiến, Đao, Tiêu, Phủ, Cầm. Ví dụ Bạch Kim Lân Kiếm.

Đồ có sẵn từ đầu: Y Phục Môn Phái, Mũ Môn Phái. Ví dụ ở vùng Kim: Bạch Kim Lân Giáp, Bạch Kim Lân Khôi. Cấp mới chỉ ghi trong bảng thông tin, chưa chặn mặc.

## Hình dáng: mỗi người một kiểu, theo truyện vùng

Người dùng yêu cầu ngày 29/12/2026: tên vẫn chung theo vùng, nhưng **trang phục phải theo cốt truyện của vùng và không ai giống ai**. Bảng thiết kế đầy đủ nằm trong `tools/do_rieng.py`. Hướng này đã duyệt cùng ngày.

## Vũ khí (29/12/2026)

Đủ 120 cây: 20 người, mỗi người sáu bậc, bậc nào cũng một dáng riêng. Người dùng yêu cầu bậc thấp cũng phải đẹp, và mọi cây phải đều cỡ, đều nét.

- Mỗi cây chỉ có **một hình**, vẽ đúng cỡ dùng. Năm hướng đeo lưng và 48 góc cầm tay đều xoay ra từ hình đó, không bóp, không phóng.
- Nhìn ngang thì cây nằm nửa khuất sau lưng.
- Lúc ra đòn thường và chiêu K, máy bóc cây cũ khỏi hình, vá chỗ thân bị che, rồi vẽ cây đang đeo vào đúng tay. Cách này không tốn lượt PixelLab nào.
- **18 trên 20 người đã cầm vũ khí mới khi đánh.** Cung nam và cung nữ vẫn hiện cây cung gốc, vì dây cung kéo cong theo tay.
- Năm chiêu (phím 1 đến 5) của mọi người vẫn hiện vũ khí gốc. Quạt nam ném quạt và giáo nam phóng bóng giáo cũng vậy. Phi tiêu bay ra thì đã đổi theo cây đang đeo.

Tệp và lệnh:

- `trang_bi/<người>/vk_0..6.png` (đeo lưng), `cay_1..6.png` (48 góc cầm tay), `tay_combo.png` và `tay_combo_so.png` (chỗ bóc, chỗ vá, thế cầm từng khung), `bay_1..6.png` (phi tiêu lúc bay), `bieu_tuong_vk.png`.
- `tools/vu_khi_dang.py` vẽ dáng, `tools/lap_tay.py` lắp vào tay (`sua`, `soi`, `xuat <người>`), `tools/tieu_bay_moi.py` phi tiêu bay.
- `tools/lap_tay_sua.json` là bản chính ghi các khung chỉ tay. Hai cây đàn chỉ tay trong `tools/dan_nam_chi_tay.txt`, `tools/dan_nu_chi_tay.txt`, sửa xong thì chạy `tools/dan_chi_tay.py <người> <tệp>`.
- Xem thử: `tools/xem_vu_khi.py gif` (đeo lưng), `tools/xem_danh.py gif` (lúc đánh).

## Trong game

Đủ 120 bộ (20 người, sáu bậc), có đứng, đi, chạy tám hướng. Áo, mũ, vũ khí tách riêng nên mặc lẫn bậc được. Bấm B mở túi: rê chuột xem chi tiết, bấm để mặc, bấm món đang mặc để tháo. Tháo vũ khí thì cầm lại cây của môn phái.

- Hình nằm ở `trang_bi/<người>/`: `ao_0..7` (0 là áo môn phái, 7 là áo lót khi tháo giáp), `mu_0..6`, `bieu_tuong`, `mau` và `ao_combo`, `ao_kn1..5` (đổi màu áo khi ra đòn).
- Mã: `trang_bi/trang_bi.gd` (món đồ, chỉ số, ghép hình), `ui/tui_do/tui_do.gd` (túi), `chien_dau/hinh.gdshader` (đổi màu áo).
- Làm lại hình: `tools/mac_do.py` (dáng đi, chạy), `tools/do_vao_game.py xuat_het het 8` rồi `du_lieu`, `tools/mau_danh.py lam het 9`.
- Kiểm: `tools/_thu_trang_bi.gd` (PHAN=0..3), `tools/_thu_moi_nguoi.gd` với MAC=1 (đổi đồ giữa lúc đánh).
- Đổi đồ mất khoảng 0,25 giây để ghép hình. Tấm đổi màu áo và tấm cầm vũ khí được đọc ngầm (`TB.giu_tam`), không làm game khựng.
- Còn thiếu: lúc ra đòn chỉ vũ khí và màu áo đổi theo, dáng áo và mũ vẫn là đồ môn phái; cưỡi ngựa vẫn mặc đồ môn phái; thoát game thì đồ về ban đầu vì chưa có phần lưu.
