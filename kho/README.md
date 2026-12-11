# Kho tài nguyên (gom từ 5 game)

Toàn bộ tài nguyên dùng được của 5 game gốc, đã chuẩn hoá, nằm chung một chỗ.
Có file `.gdignore` nên Godot **không** nạp kho này vào game. Muốn dùng thứ nào thì chép nó sang thư mục của game (`chien_dau/`, `nhan_vat/`…).

**Xem nhanh:** mở `danh_muc.html` qua máy chủ "kho-tai-nguyen" (thanh Browser của app). Trang này cho lọc theo loại và theo hệ, hình chạy động.

| Thư mục | Nội dung |
|---|---|
| `hinh/quai` | 101 quái (修仙炼妖传 1/2/3) |
| `hinh/hieu_ung` | 15 hiệu ứng phép |
| `hinh/nhan_vat` | 46 nhân vật (Thiện Tình Sử) |
| `hinh/npc` | 265 NPC |
| `hinh/tkvt_*` | 123 vật thể, nhân vật và kiến trúc của Tiên Kiếm Vấn Tâm |
| `ban_do/<game>` | 436 bản đồ, mỗi bản đồ là một ảnh toàn cảnh |
| `giao_dien`, `chan_dung`, `hieu_ung_le` | giao diện, chân dung, ảnh lẻ |
| `am_nhac/<game>` | nhạc MIDI |
| `du_lieu/phep_ngu_hanh_goc.json` | 50 phép ngũ hành gốc (tên, hệ, mô tả), đọc từ dữ liệu 修仙炼妖传3 |
| `du_lieu/tu_ve.json` | các hình đã tự vẽ hoặc ráp lại trong game (anh hùng, kiếm khí…) |
| `hinh.json` | danh mục tất cả hình |

## Quy cách chuẩn hoá

- **Một bộ = một PNG.** Mỗi animation nằm trên một hàng. Mọi ô trong bộ có cùng kích thước, nên đổi animation không bị giật.
- **File `.json` đi kèm** ghi:
  - `o`: kích thước ô
  - `goc`: điểm gốc trong ô
  - `anim`: số khung và thời gian từng khung
  - `he`: hệ ngũ hành
  - `he_nguon`: hệ lấy từ đâu (`goc` = dữ liệu game, `ten` = theo tên, `mat` = xem bằng mắt, `mau` = đoán theo màu, cần xem lại)
- **Pixel giữ nguyên 1:1**, không phóng to, không làm mịn.

## Làm lại kho

```powershell
~/anaconda3/python.exe -I tools/gom_kho.py
~/anaconda3/python.exe -I tools/gan_he.py
~/anaconda3/python.exe -I tools/lam_danh_muc.py
```
