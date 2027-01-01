# Tiên Kiếm HD

Game nhập vai hành động HD-2D làm bằng **Godot 4.7.2** (nhân vật pixel, cảnh 3D).

## Mở dự án
0. Tải mã về cho nhẹ: `git clone --depth 1 https://github.com/garnalam/tien-kiem-hd.git` (chỉ lấy bản mới nhất, không kéo lịch sử).
1. Tải Godot 4.7.2 (bản thường, không cần .NET).
2. Mở Godot → Import → chọn `project.godot` trong thư mục này.
3. Lần đầu Godot sẽ tự nhập lại toàn bộ hình (mất vài phút).
4. Chạy bằng trình vẽ **Vulkan** (Forward+). Không dùng D3D12: từng làm treo máy.
   Dòng lệnh: `Godot --path . --rendering-driver vulkan`

Trong game: **F2** đổi nhân vật (10 phái Kim, Mộc, Thủy, Hỏa, Thổ, mỗi phái nam + nữ), J đánh thường (J → JJ → JJJ), K chiêu, **1–5** năm chiêu của phái, L lướt, Shift bật tắt chạy, Tab khóa mục tiêu, B túi đồ, C tiềm năng, T cây kỹ năng, M bản đồ, N cưỡi ngựa.
Bộ 5 chiêu cũ vẫn còn: đặt biến môi trường `CHIEU=cu` trước khi mở game.

## Thư mục
| Thư mục | Nội dung |
|---|---|
| `nhan_vat/` | Nhân vật: hình đi/đứng/chạy, `nhan_vat.gd` (danh sách nhân vật `BO_HINH`, tỉ lệ `CO_NGUOI`) |
| `chien_dau/` | Đòn đánh, chiêu K, hiệu ứng, quái |
| `canh/` | Cảnh |
| `trang_bi/` | Áo, mũ, vũ khí sáu bậc của 20 nhân vật, khớp theo từng khung hình |
| `ui/` | Giao diện, hội thoại, nhiệm vụ, cây kỹ năng |
| `kho/` | Kho tham khảo (nhạc, số liệu bản đồ). Hình của kho chỉ để trên máy, không đưa lên GitHub |
| `tools/` | Công cụ Python tạo hình (vd `tools/nhan_vat_pixellab.py`, `tools/bo_nv9.py`) |
| `gen_ai/` | Ghi chú và lệnh tạo hình bằng AI. Hình nguồn (vài GB) chỉ để trên máy, không đưa lên GitHub; game không cần |
| `docs/` | Tài liệu |

## Công cụ Python
Cần Python 3 có `numpy`, `pillow`, `scipy`. Chạy từ thư mục gốc dự án, ví dụ:
`python tools/nhan_vat_pixellab.py kim_giao_nu` (dựng lại hình đòn đánh một nhân vật).
Tải hình từ PixelLab cần khóa riêng của bạn trong biến môi trường `PIXELLAB_SECRET` (không ghi khóa vào tệp).

## Trước khi đẩy lên GitHub
Chạy hai lệnh này cho tệp nhẹ nhất (chỉ đụng tệp mới hoặc vừa sửa; hình không đổi một điểm ảnh, mô hình không đổi một mặt):
```
python tools/gon_obj.py
python tools/gon_png.py
```
