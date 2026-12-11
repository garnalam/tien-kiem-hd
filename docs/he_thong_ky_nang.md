# Hệ thống kỹ năng (bản thiết kế, 09/12/2026)

Hướng game: nhập vai cổ trang kiểu Khí Phách Anh Hùng, không phải game đối kháng ăn combo.

## 0. Ngũ đại cường quốc (người dùng chốt 09/12/2026)

Thế giới có 5 cường quốc, mỗi nước theo một hệ ngũ hành và mạnh về 2 loại vũ khí:

| Cường quốc (hệ) | Vũ khí 1 | Vũ khí 2 |
|---|---|---|
| Kim | Giáo | Kiếm |
| Mộc | Cung | Gậy |
| Thủy | Trượng | Quạt |
| Hỏa | Đao | Tiêu (phi tiêu) |
| Thổ | Búa | Khiên |

Nhân vật thuộc một nước và dùng một trong hai vũ khí của nước đó. **Vũ khí chính là nhánh nâng cấp**: mỗi vũ khí có cây kỹ năng riêng. Hiệu ứng xấu và nội tại chung thì theo hệ của nước.

## 1. Thanh kỹ năng 5 ô

- Có 5 ô, bấm phím **1 đến 5** để dùng. J vẫn là đánh thường, tự nhắm con quái gần nhất.
- Mỗi chiêu tốn **mana (MP)** và có **thời gian hồi**. Ô đang hồi thì tối lại và hiện số giây.
- Nhân vật có thể học **nhiều hơn 5 chiêu**. Người chơi tự chọn 5 chiêu đặt lên thanh và đổi được ngoài trận.

## 2. Các loại kỹ năng

| Loại | Cách dùng | Ví dụ (hệ Hỏa) |
|---|---|---|
| Chủ động, đánh 1 con | Bấm là dùng | Huyền Hỏa: cầu lửa |
| Chủ động, đánh nhiều con kèm hiệu ứng xấu | Bấm là dùng | Phần Giáp: đốt 2 con, giảm thủ |
| Chủ động, buff cho mình | Bấm là dùng | Hỏa Vũ Hộ Thân: tăng phòng thủ |
| Tuyệt kỹ, đánh cả vùng | Bấm là dùng, hồi lâu | Tam Muội Chân Hỏa |
| **Nội tại** | Luôn có tác dụng, không chiếm ô | Lửa Cháy Lan: đòn đánh thường có tỉ lệ đốt |

**Hiệu ứng xấu theo hệ:**

| Hệ | Hiệu ứng |
|---|---|
| Hỏa | Đốt (mất máu theo giây) |
| Thủy | Làm chậm, đóng băng |
| Kim | Chảy máu, phá giáp |
| Mộc | Trúng độc, hút máu |
| Thổ | Choáng, đẩy lùi |

## 3. Nhánh nâng cấp

- Lên cấp được **điểm kỹ năng**. Mỗi chiêu nâng được nhiều bậc, ví dụ 1 đến 5: mạnh hơn, hồi nhanh hơn, tốn ít MP hơn.
- Mỗi hệ có **2 nhánh, chính là 2 vũ khí** của cường quốc đó. Đổ điểm sâu vào nhánh nào thì mở nội tại và tuyệt kỹ của nhánh đó. Ví dụ nước Hỏa:
  - **Nhánh Đao (đánh gần, sát thương):**
    1. Huyền Hỏa Đao
    2. Phần Giáp
    3. Nội tại "Cháy Lan"
    4. Thị Huyết Nộ Diễm
    5. Tuyệt kỹ: Tam Muội Chân Hỏa
  - **Nhánh Tiêu (đánh xa, nhiều mục tiêu):**
    1. Hỏa Tiêu
    2. Liệt Hỏa Phần Kim
    3. Nội tại "Hỏa Vũ"
    4. Liệt Hỏa Phần Tâm
    5. Tuyệt kỹ: Vạn Thiên Kiếp Hỏa
- Chiêu bậc sau chỉ mở khi chiêu bậc trước đã đạt đủ cấp.

## 4. Dữ liệu

- Mỗi chiêu là một dòng dữ liệu gồm:
  - tên, hệ, loại, MP, thời gian hồi, sát thương theo bậc;
  - tầm đánh, số mục tiêu, hiệu ứng kèm;
  - dáng ra chiêu (khung hình) và hình hiệu ứng.
- Thêm chiêu mới chỉ cần thêm dữ liệu, không phải sửa code.
- Tên và ý tưởng chiêu lấy từ 50 phép gốc trong `kho/du_lieu/phep_ngu_hanh_goc.json`. Hình hiệu ứng lấy từ kho (lửa, kim, thổ có sẵn) hoặc gen trên PixelLab.

## 5. Làm theo thứ tự

1. Thêm máu/MP, thanh kỹ năng 5 ô, thời gian hồi. Mẫu đầu tiên là nữ 024 hệ Hỏa, 5 chiêu.
2. Thêm hiệu ứng xấu (đốt, chậm, choáng…) và nội tại.
3. Thêm cấp, điểm kỹ năng, bảng nhánh để nâng và chọn chiêu đặt lên thanh.
4. Làm bộ kỹ năng cho các nhân vật, hệ khác.
