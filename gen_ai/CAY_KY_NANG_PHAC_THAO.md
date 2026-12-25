# Cây kỹ năng: mockup, ảnh ref và prompt

> **Đã có [bản 2](CAY_KY_NANG_BAN_2.md)**: bố cục, hình và prompt mới. Tệp này giữ lại để so sánh.

17/12/2026, chờ duyệt. Theo `co_che_cay_ky_nang.md` và nối tiếp [UI_PHAC_THAO.md](UI_PHAC_THAO.md) (Lệnh 0 tới 6). Làm mẫu bằng **Kiếm**, vì đây là phái duy nhất đã đủ 5 biểu tượng chiêu cho cả nam và nữ.

## 1. Ba màn cần có

| Màn | Mockup | Dùng khi |
|---|---|---|
| Cây gốc | [mockup_1](ui/cay_ky_nang/mockup_1_cay_goc.png) | Cấp 1–30 |
| Cây nâng cao | [mockup_2](ui/cay_ky_nang/mockup_2_cay_nang_cao.png) | Cấp 30–60 |
| Cửa tiến hóa (Khai Danh) | [mockup_3](ui/cay_ky_nang/mockup_3_cua_tien_hoa.png) | Cấp 30, một lần |

Cả ba dựng từ khung, nút, biểu tượng và phông **đang có trong game**, đúng 1280x720. Sửa bố cục ở [phac_thao.html](ui/cay_ky_nang/phac_thao.html).

**Biểu tượng trong mockup phần lớn là mượn tạm.** Quyển sách thay cho nội tại, hình chiêu chính đổi màu thay cho biến chiêu. Chỉ 5 chiêu chính là hình thật.

### Quy ước để nhìn là hiểu

| Hình ô | Loại | | Màu viền | Nghĩa |
|---|---|---|---|---|
| Vuông lớn, bốn góc đồng | Chiêu chính | | Vàng | Đã học |
| Vuông nhỏ, nhãn A/B | Biến chiêu | | Xanh lá | Học được ngay |
| Tròn lớn | Nội tại | | Xám, ổ khóa | Chưa đủ cấp |
| Lục giác | Chiêu phụ, ngã rẽ | | Đỏ, dấu X | Đã chọn ô kia |
| Thoi | Ô nối | | | |
| Tròn nhỏ, ba vạch | Chỉ số | | | |

Bên trái màu tím, bên phải màu vàng: người chơi luôn biết điểm đang chảy về hướng nào.

## 2. Cần những gì

### Hình

| Món | Số lượng cho một phái | Ghi chú |
|---|---|---|
| Khung ô | 6 hình, 4 trạng thái | Làm một lần, dùng cho cả 10 phái |
| Chiêu chính | 5 nam + 5 nữ | Kiếm đã có. 9 phái còn lại chưa có |
| Biến chiêu | 10 | Muốn tiết kiệm thì đổi màu hình chiêu chính, gắn nhãn A/B |
| Nội tại, chiêu phụ, ô nối | 4 + 2 + 2 | Phải vẽ mới |
| Cây nâng cao | 9 mỗi hướng, 18 cả hai | 1 luật riêng, 2 chiêu mới, 1 tuyệt chiêu, 3 nội tại, 2 ngã rẽ. 5 ô nâng chiêu cũ thì đổi màu hình sẵn có |
| Chỉ số | 6 tới 8 | Làm một lần, dùng chung |

Mỗi phái cần **36 biểu tượng mới**, hoặc **26** nếu biến chiêu dùng cách đổi màu. Em đề xuất 26 cho bản đầu: 10 phái là 260 thay vì 360.

### Nội dung

Cần điền cho từng ô: tên, một câu mô tả, loại, cấp mở, điểm, hướng, ô khóa nhau. Cây gốc có 33 ô, mỗi cây nâng cao có 17 ô, nên **một phái là 67 ô**.

Tệp `kiem_khach.md` chưa có trong máy. Hiện mới biết tên **Liên Thiểm** (biến chiêu 1A) và hai ngả "một bóng mạnh / nhiều bóng yếu", nên các ô khác trong mockup chưa có tên thật.

### Cách dùng trên màn hình

- Rê chuột vào ô: bảng bên phải đổi theo. Bấm vào ô: giữ chọn. Nút **Học** mới thật sự trừ điểm, tránh bấm nhầm.
- **Xem thử:** nhân vật múa chiêu trong khung minh họa trước khi tốn điểm.
- **Tẩy điểm:** hỏi lại một lần, ghi rõ còn mấy lần miễn phí. Đang đánh nhau thì nút xám.

## 3. Ảnh ref cần tải lên

| Ảnh | Dùng để |
|---|---|
| [bo_cuc_cay_ky_nang.png](tham_chieu/ui/bo_cuc_cay_ky_nang.png) | Bố cục cây gốc, đánh số 1–10 |
| [mockup_2](ui/cay_ky_nang/mockup_2_cay_nang_cao.png), [mockup_3](ui/cay_ky_nang/mockup_3_cua_tien_hoa.png) | Bố cục hai màn còn lại |
| [bang_o_ky_nang.png](tham_chieu/ui/bang_o_ky_nang.png) | 6 hình ô, 4 trạng thái |
| [mau_bieu_tuong_chieu.png](tham_chieu/ui/mau_bieu_tuong_chieu.png) | Nét vẽ biểu tượng, từ 10 hình kiếm đã có |
| [bo_khung_1.png](dau_vao/ui/bo_khung_1.png) | Bộ khung đã chốt |
| [tui_do.png](ui/tui_do/tui_do.png) | Cửa sổ túi đồ thật trong game, để cùng một kiểu |

## 4. Prompt (dán vào ChatGPT)

Chữ trong ảnh không cần đúng, game tự viết chữ. Lưu kết quả vào `gen_ai/dau_vao/ui/`.
Thứ tự: **Lệnh 7 trước**, chốt kiểu rồi mới làm 8, 9, 10, 11.

### Lệnh 7: cây gốc

Tải lên, đúng thứ tự: `bo_cuc_cay_ky_nang.png`, `bo_khung_1.png`, `tui_do.png`. Lưu: `cay_ky_nang_1.png`, `_2.png`

```
Image 1 is the layout mockup of the SKILL TREE window of my HD-2D pixel art wuxia RPG. Image 2 is my UI kit. Image 3 is a finished window from the same game: match its quality, materials and mood.
Redesign image 1 into a beautiful finished game screen, 16:9, pixel art. Keep the layout, the number of nodes and their positions exactly. The yellow numbered circles are only notes for you: do not draw them.
1 three tabs: base class (selected) and two locked advanced classes
2 skill points counter
3 centre trunk: 5 large square main skills, top to bottom, connected like the trunk of an ancient tree or a flowing energy meridian
4 small square variant nodes, one on each side of every main skill
5 round passive nodes; on the third row these are hexagonal minor-skill nodes
6 small round stat nodes with 3 pips below
7 two diamond link nodes joining both sides, between the 4th and 5th main skill
8 evolution gate at the bottom: a sealed round medallion, with a progress bar on each side
9 dark detail panel: icon, title, short text lines, a framed preview box showing the hero performing the skill
10 one big button and two small buttons
Left half has a calm violet tint (shadow clones path), right half a warm gold tint (flying swords path). Behind the nodes, on the aged paper, add a very faint ink painting: overlapping sword shadows on the left, a fan of floating swords on the right. It must stay subtle so the nodes read first.
State colours: gold border = learned, green border = available, grey with padlock = locked, dark red with a cross = blocked by the other choice. Learned connection lines glow, the others are dull bronze.
Crisp pixels, no blur, no glossy mobile-game look. Vietnamese text can be placeholder.
```

### Lệnh 8: cây nâng cao

Tải lên: `mockup_2_cay_nang_cao.png`, ảnh Lệnh 7 đã chọn. Lưu: `cay_nang_cao_1.png`

```
Image 1 is the layout mockup of the ADVANCED CLASS page of my skill tree. Image 2 is the approved style of the base page. Draw image 1 in exactly the style of image 2, 16:9, pixel art. Keep all nodes and positions.
This page belongs to one class only, "Ảnh Kiếm" (Shadow Sword: one swordsman becomes many). The whole tree area is violet and midnight blue, with a faint ink painting of one swordsman and his overlapping after-images behind the nodes.
Top to bottom: a large medallion (the class rule), 3 stat nodes, 1 new skill, 3 round passives with a row of 5 upgraded old skills under them, then a clear FORK where the trunk splits into two hexagonal nodes (one chosen and glowing, one blocked), then it rejoins to 1 new skill, and ends in the largest and most impressive node of the page, the ultimate skill, still sealed.
Make the fork and the ultimate the two focal points. Crisp pixels, no blur.
```

### Lệnh 9: cửa tiến hóa

Tải lên: `mockup_3_cua_tien_hoa.png`, ảnh Lệnh 7 đã chọn, `nhan_vat_20.png`. Lưu: `khai_danh_1.png`

```
Image 1 is the layout mockup of the CLASS EVOLUTION screen of my wuxia RPG. Image 2 is the approved UI style. Image 3 shows my characters: use the Metal swordsman with white hair, keep his look exactly.
Draw a solemn, once-in-a-lifetime moment, 16:9, pixel art. Keep the layout of image 1: two tall cards side by side and a medallion between them.
Left card, "Ảnh Kiếm": the hero in a fast sword stance with violet after-images splitting from his body.
Right card, "Kiếm Tiên": the same hero standing still, robe lifted by wind, a wheel of golden swords floating behind him.
Both cards are equally attractive and equally powerful: neither looks like the right answer. Under each picture leave room for one line of text, three check lines and one button. The left button is active, the right one is disabled.
The centre medallion glows, light leaks towards both cards. Crisp pixels, no blur, no extra characters.
```

### Lệnh 10: bộ khung ô

Tải lên: `bang_o_ky_nang.png`, ảnh Lệnh 7 đã chọn. Lưu: `o_ky_nang_1.png`

```
Image 1 shows the 6 node shapes and 4 states of my skill tree. Image 2 is the approved style. Draw a clean SPRITE SHEET of EMPTY node frames on a plain flat magenta background (#FF00FF).
Grid: 6 columns (large square main skill with bronze corner caps, small square variant, round passive, hexagon minor skill, diamond link, small round stat with 3 pips) and 4 rows (learned gold, available green, locked grey bronze, blocked dark red).
Each frame is perfectly centred in its cell, front view, same size in every row, with an empty dark centre where an icon will go. No icons, no padlocks, no crosses, no text, no glow outside the frame, no shadows on the background.
Materials: carved bronze and red lacquer, the same as image 2. Crisp pixel art with clean 1-pixel dark outlines.
```

### Lệnh 11: biểu tượng cho phái Kiếm

Tải lên: `mau_bieu_tuong_chieu.png`. Lưu: `bt_kiem_1.png`. Ý hình bên dưới là gợi ý, thay khi có tên chiêu thật.

```
Image 1 shows skill icons already in my game. Draw 16 NEW icons in exactly the same pixel size, outline, shading and gold-steel palette, as a 4 x 4 grid. Each icon is square, with one clear subject on a dark flat background, readable at 40x40 pixels. No text, no frames, no borders, equal gaps between icons.
Row 1, violet-blue shadow path: a running swordsman leaving one after-image; an eye with a blade reflection; two crossed shadow blades; a boot with wind streaks.
Row 2, golden flying-sword path: three small swords circling a palm; a sword standing upright inside a ring of light; a round shield made of swords; a meditating figure with a sword above the head.
Row 3, Shadow Sword class: one swordsman and one solid violet twin back to back; five thin ghost blades; a cracked mirror with a sword tip coming out; a black crescent slash.
Row 4, Sword Immortal class: a fan of nine golden swords; a giant sword falling from clouds; a man standing on a flying sword; a lotus made of blades.
Crisp pixels, no blur, no gradients, no anti-aliasing.
```

## 5. Xem thêm ngoài game

Chỉ để học cách sắp xếp, không chép hình. Gõ tên game kèm "skill tree" là ra ảnh:

| Game | Xem gì |
|---|---|
| **Diablo 2** | Ba trang cây riêng, mũi tên nối rõ |
| **World of Warcraft (Dragonflight)** | Hình ô khác nhau theo loại, ô chọn 1 trong 2 |
| **Last Epoch** | Mỗi chiêu có nhánh biến đổi, tiến hóa thành class nâng cao |
| **Where Winds Meet** | Không khí kiếm hiệp trong bảng võ công |

## 6. Sau khi chốt hình

1. Tách khung ô bằng PixelLab, cắt về đúng cỡ.
2. Viết dữ liệu 67 ô của phái Kiếm.
3. Dựng màn trong Godot theo cách cửa sổ túi đồ đang làm, nối với cấp và điểm.
4. Nhân ra 9 phái còn lại: chỉ thay dữ liệu và biểu tượng, không dựng lại màn.
