# Gen nhân vật bằng AI bên ngoài

## Gen được gì, không gen được gì

| Loại | Kết quả |
|---|---|
| Mẫu tạo hình nhân vật (dáng đứng toàn thân) | **Tốt** |
| Bảng 3 góc nhìn (trước / nghiêng / sau) | **Khá** (hay lệch giữa các góc) |
| Chân dung khung thoại, icon chiêu, quái/boss đứng yên | **Tốt** |
| Chuỗi động tác (đi, chém…) khớp từng khung | **Kém**, AI chưa làm ổn |
| Pixel art "thật" | AI thường ra pixel giả: lưới lệch, nhiều màu, mờ. Công cụ `tools/chuan_hoa_gen.py` sửa phần này |

**Cách dùng hợp lý:**
- Gen **mẫu tạo hình** cho từng phái. Tôi lấy mẫu đó vẽ lại trang phục lên 4 thân có sẵn, nên vẫn giữ đủ động tác đánh.
- Nếu ảnh gen ra đẹp và sạch, dùng thẳng làm **NPC** đứng/đi (đệ tử, trưởng lão).
- Gen thêm **chân dung** cho khung hội thoại.

## Các bước

1. Mở công cụ gen ảnh nào cũng được, miễn **cho tải ảnh tham chiếu lên**.
2. Tải lên 2 ảnh trong `gen_ai/tham_chieu/`:
   - `phong_cach_chung.png` (để AI bắt chước nét vẽ)
   - một ảnh thân tương ứng: `than_000…`, `than_001…`, `than_002…` hoặc `than_003…`
3. Dán **câu lệnh chung** bên dưới, thay `{MÔ TẢ}` bằng dòng của nhân vật cần gen.
4. Lưu ảnh vào `gen_ai/dau_vao/`, đặt tên theo mã, ví dụ `kim1_nam.png`. Gen vài bản thì thêm số: `kim1_nam_2.png`.
5. Báo tôi. Tôi chạy công cụ chuẩn hoá: tách nền, thu về đúng chiều cao nhân vật trong game (58 pixel), gom còn 24 màu, bỏ pixel lẻ, thêm viền. Kết quả nằm trong `gen_ai/ket_qua/`, có sẵn ảnh đặt cạnh nhân vật hiện tại để so.

## Câu lệnh chung

```
pixel art character turnaround sheet of a chibi xianxia cultivator, 16-bit JRPG sprite style matching the reference image, about 2.5 heads tall, three views side by side: front, three-quarter, back, standing idle pose, full body, {MÔ TẢ}, crisp 1px dark outline, limited palette, flat cel shading, plain pure white background, no text, no watermark, no ground shadow
```

**Câu lệnh loại trừ** (dán vào ô "negative" nếu công cụ có):

```
blurry, painterly, realistic, 3d render, gradient background, extra limbs, cropped, text, logo
```

## 20 nhân vật

Thân dùng: phái 1 lấy **000** (nam) và **001** (nữ); phái 2 lấy **003** (nam) và **002** (nữ).

| Mã | Phái | Thân | {MÔ TẢ} |
|---|---|---|---|
| kim1_nam | Thiên Cương Môn | 000 | young man, short spiky black hair with gold headband, white and silver martial robe with gold trim, red sash, broad saber |
| kim1_nu | Thiên Cương Môn | 001 | young woman, high bun with gold hairpin, white and gold short battle dress, silver arm guards, twin short swords |
| kim2_nam | Vạn Kiếm Tông | 003 | young man, long black hair in topknot with silver crown, flowing white robe with pale gold cloud patterns, flying sword behind his back |
| kim2_nu | Vạn Kiếm Tông | 002 | young woman, high ponytail, white and steel-blue robe with gold trim, large greatsword on her back |
| moc1_nam | Bách Thảo Cốc | 000 | young herbalist man, brown hair tied with leaf ribbon, jade green robe, brown leather belt with herb pouches, short saber |
| moc1_nu | Bách Thảo Cốc | 001 | young woman, braided brown hair with small flowers, light green and yellow layered dress, vine bracelets, twin daggers |
| moc2_nam | Mê Hồn Cốc | 003 | mysterious young man, dark green hair, dark green robe with violet trim and moth patterns, pale skin |
| moc2_nu | Mê Hồn Cốc | 002 | enchantress, long dark hair with purple flower, deep green and violet robe with long sleeves, greatsword wrapped in thorn vines |
| thuy1_nam | Bích Thủy Cung | 000 | gentle young healer, long dark blue hair, light blue and white robe with wave patterns, jade pendant |
| thuy1_nu | Bích Thủy Cung | 001 | young healer woman, long black hair with pearl hairpin, pale blue and white flowing dress, water ribbons around arms |
| thuy2_nam | Băng Tâm Các | 003 | cold young swordsman, silver white hair, icy blue robe with white fur collar, ice crystal sword |
| thuy2_nu | Băng Tâm Các | 002 | ice maiden, white hair in high ponytail, pale cyan robe with frost patterns, large ice greatsword |
| hoa1_nam | Xích Viêm Giáo | 000 | fiery young man, spiky red hair, black and crimson robe with flame patterns, orange sash, saber |
| hoa1_nu | Xích Viêm Giáo | 001 | young woman, red hair in twin buns, crimson and orange short dress with gold bells, twin blades |
| hoa2_nam | Phượng Hoàng Sơn | 003 | noble young man, black hair with phoenix feather crown, red and gold robe with phoenix embroidery |
| hoa2_nu | Phượng Hoàng Sơn | 002 | young woman, long black hair with phoenix hairpin, vermilion and gold robe, phoenix-feather greatsword |
| tho1_nam | Hậu Thổ Môn | 000 | sturdy young man, short brown hair, ochre and brown robe, stone bead necklace, heavy saber |
| tho1_nu | Hậu Thổ Môn | 001 | young woman, brown hair with headband, sandy yellow and brown martial outfit, stone bracers, twin short staffs |
| tho2_nam | Thạch Sơn Phái | 003 | broad young man, topknot, dark brown and amber robe with rock-plate shoulder armor |
| tho2_nu | Thạch Sơn Phái | 002 | young woman, high ponytail, earthy amber robe with bronze armor, huge stone greatsword |

## Chân dung khung thoại (tuỳ chọn)

```
pixel art bust portrait of {MÔ TẢ}, xianxia game dialogue portrait, 16-bit JRPG style, facing three-quarter left, clean outline, limited palette, plain white background, no text
```

Lưu tên `chandung_<mã>.png` vào `gen_ai/dau_vao/`.

## Gen thêm động tác cho cùng một nhân vật

Tải lên **chính ảnh nhân vật đã gen** (ví dụ `gen_ai/dau_vao/kim1_nam.webp`) làm tham chiếu, rồi gen lần lượt từng câu dưới đây. Lưu tên `<mã>_<động tác>.png`, ví dụ `kim1_nam_di_ngang.png`.

| Động tác | Câu lệnh |
|---|---|
| di_ngang | `pixel art sprite sheet of the same character from the reference image, walk cycle, side view facing right, 6 frames in one row, same size and proportions in every frame, plain pure white background, no text` |
| di_xuong | `... walk cycle, front view facing the viewer, 6 frames in one row ...` |
| di_len | `... walk cycle, back view, 6 frames in one row ...` |
| chem_ngang | `... sword slash attack, side view facing right, 5 frames in one row: ready, wind-up, slash, follow-through, recover ...` |
| dung | `... idle breathing animation, front view, 4 frames in one row ...` |

(Thay `...` bằng phần đầu và phần cuối giống câu `di_ngang`.)

Không cần khung nào cũng hoàn hảo. Ảnh nào có từ 3–4 khung dùng được, tôi sẽ chuyển thành pixel, căn cho thẳng hàng, bù khung giữa và sửa tay.
