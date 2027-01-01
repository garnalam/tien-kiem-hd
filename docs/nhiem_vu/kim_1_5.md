# Nhiệm vụ cấp 1–5 vùng Kim: Yến Sương, Hàn Liệt, Bạch Nhạn

29/12/2026. Đã vào game, 24 nhiệm vụ. Sườn gốc: [sơ bộ 19 nhân vật](so_bo_19_nguoi.md). Mẫu: [Thẩm Dạ](tham_da_1_5.md). Lời thoại nằm trong `ui/nhiem_vu/tuyen_yen_suong.gd`, `tuyen_han_liet.gd`, `tuyen_bach_nhan.gd`.

Cả ba người lên cấp giống nhau: xong nhiệm vụ 3 lên cấp 2, nhiệm vụ 5 cấp 3, nhiệm vụ 6 cấp 4, nhiệm vụ 8 cấp 5. Chỉ làm nhiệm vụ là đủ, không phải cày thêm.

## Yến Sương

| # | Tên | Làm gì | Điều mới học |
|---|---|---|---|
| 1 | Tà áo không rách | Né năm nhát của sư phụ, rồi chạm bà bằng chiêu 1 | Né, chiêu 1 |
| 2 | Người chưa thua | Chỉ bài cho ba đệ tử | Nói chuyện, chọn câu |
| 3 | Mở đường | Hạ 4 sói ở Đồng Tuyết Trắng, báo lính gác | Tab đổi mục tiêu |
| 4 | Những người đã thua | Gặp ba người từng thua mình, không nhớ tên ai | |
| 5 | Người giữ đài | Ba người thách đấu, máu không hồi giữa trận | Giữ máu |
| 6 | “Nhớ tên ta không?” | Hạ 6 lính, cầm cự với Đồng Vũ | |
| 7 | Chiếc ghế trống | Đưa bốn người bị thương lên Kim Điện | Đi chậm chờ người |
| 8 | Năm vòng vàng | Tìm ra tên Đồng Vũ trong sổ, bay xuyên năm vòng | Chiêu 2 |

## Hàn Liệt

| # | Tên | Làm gì | Điều mới học |
|---|---|---|---|
| 1 | Nhát thứ một nghìn | Một nhát xuyên ba cọc, ba lần, mỗi lần một hướng | Đứng thẳng hàng, chiêu 1 |
| 2 | Tám mùa tua đỏ | Hỏi chuyện tua đỏ | Nói chuyện, chọn câu |
| 3 | Giữ hàng | Đứng trong hàng ba người, chặn ba đợt sói | Giữ vị trí |
| 4 | Thiếu người hai bên | Xin Thiết Hoành cho lên đài | |
| 5 | Ba nhát | Ba trận; kết bằng chiêu 1 thì đối thủ có lời riêng | Chọn lúc ra chiêu |
| 6 | “Giữ hàng!” | Gom bốn người trẻ vào hàng, đứng đầu hàng chặn Đồng Vũ | |
| 7 | Quay đầu lại | Báo cáo với Thiết Hoành, đứng giữa ngăn hai phái | |
| 8 | Hàng không người | Một mình đâm đủ tám cọc | Chiêu 2 |

## Bạch Nhạn

| # | Tên | Làm gì | Điều mới học |
|---|---|---|---|
| 1 | Con hạc | Chuyện nhớ lại: xem hạc bổ xuống ụ tuyết rồi làm theo | Căn khoảng cách, chiêu 1 |
| 2 | Người không đốt lửa | Xem bếp lạnh, dấu chân, mảnh áo | Tìm dấu |
| 3 | Chạy xuống núi | Thoát vòng vây sáu sói, gặp Thẩm Dạ giữa đường | Nhảy ra khỏi vòng vây |
| 4 | Không ai tin | Báo tin ở ba nơi, không ai nghe | |
| 5 | Ba trận đổi một câu | Ba trận, mỗi trận trời tối thêm | |
| 6 | Trễ mất rồi | Hạ 6 lính, cầm cự với Đồng Vũ | |
| 7 | Chỉ cô biết lối | Dẫn ba lính lần theo dấu, cùng hạ toán lính Hắc Vực | Đồng đội đánh cùng |
| 8 | Đuôi công trong tuyết | Đánh cho cha xem, một lần trúng năm cọc | Chiêu 2 |

## Đang tạm

- **Cố Thanh Loan lúc đấu tập** là hình ghép từ hình có sẵn (`tools/nv_doi_thu.gd`).
- **Con hạc, bếp lạnh, mảnh áo, quyển sổ** là hình vẽ tay nhỏ trong mã.
- **Hai chiếc ghế ở Kim Điện** mượn của Đài Tuyển Thổ.
- **Thành Lũy** chưa có bản đồ, nên cảnh ở đó đặt tạm tại Đồng Tuyết Trắng. **Băng Hồ** đã có bản đồ nhưng cảnh của Yến Sương vẫn còn đặt ở Võ Đường.
- **Hàn Liệt** vào game ở Doanh Trại: việc 1, 8 ở đó; việc 2 nhận ở đó rồi ra Đồng Tuyết Trắng. **Bạch Nhạn** vào game ở Tuyết Lĩnh: việc 1 tới 3 ở đó, việc 3 xong thì gặp Thẩm Dạ ở Đồng Tuyết Trắng.
- **Thiết Hoành** ngã ở chân thành phía Đồng Tuyết Trắng, cùng chỗ với tuyến Thẩm Dạ. Bản sơ bộ ghi ở Đài Tuyển Người, đã đổi cho khớp.

## Chạy thử

`tools/_thu_nhiem_vu_kim.gd`, các phần `ys1`–`ys6`, `hl1`–`hl6`, `bn1`–`bn6`, chạy song song được. Dữ liệu cả bốn tuyến kiểm ở phần `du_lieu` của `tools/_thu_nhiem_vu.gd`.

## Đấu trên đài

Bước có `dau` (cả bốn người vùng Kim): bước lên đài rồi thì không xuống được tới khi xong trận cuối. Đối thủ nào ra cũng đếm 3 2 1 rồi mới đánh, thua đánh lại cũng đếm. Mã ở phần "trên đài" của `ui/nhiem_vu/viec_nv.gd`; thử bằng `tools/_thu_mui_ten.gd -- dai_dau`.
