# Cây kỹ năng, bản 2: danh sách gen, ref và prompt

17/12/2026, kiểu đã chốt. 18/12/2026: đã ghép đủ 10 phái vào bản chạy thử, rồi đưa vào game. Thay phần hình và prompt của [bản 1](CAY_KY_NANG_PHAC_THAO.md). Cơ chế vẫn theo `co_che_cay_ky_nang.md`.

**Trong game (18/12/2026):** [ui/cay_ky_nang/cay_ky_nang.gd](../ui/cay_ky_nang/cay_ky_nang.gd). Mở bằng phím T hoặc nút Kỹ năng (nút thứ 3 ở góc phải dưới HUD); Esc, T hoặc nút X để đóng; mở thì game tạm dừng.
- Cùng khung với túi đồ: cả màn là một cửa sổ sơn đỏ mái vàng, ghép rộng ra từ đúng các mảnh của `ui/tui_do/cua_so.png` (không vẽ thêm nét nào): bên trái là trang giấy "Chi Tiết" ghi thông tin ô, bên phải là ô gỗ "Cây Kỹ Năng" chứa cây trên tranh đêm của nước mình (lòng gỗ khoét trống, ke đồng ở góc giữ nguyên). Khung ghép bằng `tools/ghep_cua_so_cay.gd` (mã ghép ở `ui/cay_ky_nang/cua_so_rong.gd`), ra `ui/cay_ky_nang/cua_so.png`. Tên ô dùng biển đỏ, nút đỏ viền vàng, thẻ của túi đồ, thanh hướng dùng khung thanh tu vi. Ảnh so: [trước và sau](ui/cay_ky_nang/truoc_sau_khung_moi.png).
- Tầng đang thu gọn dùng bản ô thu nhỏ sẵn (Lanczos) nên nét hơn khi nhỏ.
- Điều khiển: nhấp để xem, nhấp đúp hoặc Enter để học, lăn chuột hoặc mũi tên để đổi tầng và đổi ô, phím 1 2 3 đổi thẻ cây. Thử: F9 lên 1 cấp, Shift+F9 lên 5 cấp.
- Cấp 23 và 6 điểm lúc đầu là giá trị thử (game chưa có cấp thật, HUD vẫn ghi Lv. 1). Đã học gì được giữ ở `ChuyenCanh.ky_nang` theo từng nhân vật, sang bản đồ khác không mất.
- Hình chép từ `do_moi/` sang `ui/cay_ky_nang/` bằng `python tools/dua_cay_ky_nang_vao_game.py` (ô kỹ năng tên `o/o_<phái>.png` vì Windows cấm tên `con.png`).
- Khi màn đã che kín thì tắt vẽ thế giới 3D phía sau: khoảng 50 đến 60 khung/giây trên máy này (game thường chạy 28 đến 31); khung cửa sổ gần như không tốn thêm.
- Đã soát cả 20 nhân vật (cây, khung xem chiêu, màn chọn class) và 15 thao tác chuột, phím (gồm nút X trên khung) bằng kịch bản tự chạy, không lỗi.

Bản chạy thử: [demo_cay_ky_nang.html](ui/cay_ky_nang/demo_cay_ky_nang.html) (mở bằng Chrome). Ảnh: [cây gốc](ui/cay_ky_nang/man_moi_1_cay_goc.png), [cây nâng cao](ui/cay_ky_nang/man_moi_2_cay_nang_cao.png), [Khai Danh](ui/cay_ky_nang/man_moi_3_khai_danh.png).

## 1. Vì sao đỡ rối

| Bản 1 | Bản 2 |
|---|---|
| 33 ô cùng to, cùng sáng | Chỉ tầng đang xem mở to và có tên, tầng khác thu nhỏ |
| 4 màu viền, ổ khóa, dấu X | 3 màu: tím là trái, vàng là phải, trắng ngà là thân. Sáng là đã học, mờ là chưa |
| Nội tại, chỉ số dùng hình màu | Ký hiệu một màu vàng nhạt, chỉ chiêu thức mới có màu |
| Mái đỏ, giấy vàng, nhiều khung lồng nhau | Nền đêm trống, không khung ngoài |
| Điều kiện tiến hóa hiện mãi | Chỉ còn hai thanh điểm và cái ấn ở đáy |

Đồ cũ còn dùng: phông chữ, 5 biểu tượng chiêu kiếm nam và hình nhân vật múa chiêu. Không còn khung, nút hay nền cũ nào.

## 2. Đã gen xong (dùng chung cho cả 10 phái)

Trong [do_moi/](ui/cay_ky_nang/do_moi/). Đã dùng 120 lượt, còn 3.565.

| Hình | Dùng làm |
|---|---|
| [khung.png](ui/cay_ky_nang/do_moi/khung.png) | 5 kiểu khung ô, nút, nút đóng |
| [ky_hieu.png](ui/cay_ky_nang/do_moi/ky_hieu.png) | 24 ký hiệu nội tại, chiêu phụ, chỉ số |
| [nen.png](ui/cay_ky_nang/do_moi/nen.png) | Nền đêm |
| [an.png](ui/cay_ky_nang/do_moi/an.png) và `an_mo_00..16` | Ấn tiến hóa, 16 khung mở ấn |
| [bien_chieu.png](ui/cay_ky_nang/do_moi/bien_chieu.png) | 10 biến chiêu của Kiếm |
| [anh_kiem.png](ui/cay_ky_nang/do_moi/anh_kiem.png), [kiem_tien.png](ui/cay_ky_nang/do_moi/kiem_tien.png), `ak_dong`, `kt_dong` | Tranh hai class của Kiếm nam và vòng cử động 8 khung |

### Hình của 10 phái

Trong [do_moi/phai/](ui/cay_ky_nang/do_moi/phai/), do `tools/cat_cay_ky_nang.ps1` cắt từ ảnh ChatGPT ở `gen_ai/dau_vao/ui/cay_ky_nang/`. Thay ảnh đầu vào thì chạy lại công cụ này rồi đóng gói lại demo.

| Tệp | Nội dung |
|---|---|
| `o_<phái>.png` | Lưới 5 cột, 6 hàng, ô 68x68: chiêu chính nam, chiêu chính nữ, biến chiêu trái, biến chiêu phải, nâng cao trái, nâng cao phải. Hai hàng cuối có 4 ô: huy hiệu class, 2 chiêu mới, tuyệt chiêu |
| `tranh_<phái>_<trai/phai>_<nam/nu>` | Tranh class 512x512. Bản `.png` để làm game, `.jpg` chỉ cho demo |
| `nen_<nước>.png` | Nền Mộc, Thủy, Hỏa, Thổ. Kim dùng `nen.png` |
| `mua_<phái>_<nam/nu>.png`, `phai.js` | 5 đòn đánh thường và nhịp từng khung, chỉ để xem trước trong demo |

## 3. Chuyển động

Phần lớn chạy bằng code, không phải gen:

| Lúc | Chuyển động | Thời gian |
|---|---|---|
| Mở màn | Nét sáng chạy dọc thân, ô nảy ra từ giữa sang hai bên | 1,2 giây |
| Đổi tầng | Tầng mới nở ra, tầng cũ thu lại, không giật | 0,4 giây |
| Học ô | Hạt sáng hút vào, ô lóe, vòng sáng lan, đốm bay về thanh điểm, ô đối diện bị gạch | 1,2 giây |
| Đứng yên | Ánh sáng trôi trên đường đã học, sương và bụi sáng bay chậm | Lặp |
| Tẩy điểm | Các ô tắt lần lượt từ dưới lên | 0,05 giây mỗi ô |
| Khai Danh | Ấn bay ra giữa, nứt, vỡ sáng, hai tranh trượt vào | 3 giây |
| Chọn class | Tranh phóng to, tên đóng xuống, sang cây mới | 2,6 giây |

Bản chạy thử đạt 60 khung/giây trên máy này. Khi đưa vào Godot phải đo lại, vì màn này chạy cùng game.

## 4. Còn thiếu

- Tranh class đã thu về 256x256 ở `do_moi/phai/t256/` (`tools/tranh_class_256.ps1`). Ba tấm sửa bằng PixelLab, nằm ở `gen_ai/dau_vao/ui/cay_ky_nang/sua/`: Bá Phủ nữ vẽ lại (tấm ChatGPT bị thô), Cuồng Đao nữ và Hỏa Đao nữ nối lại cán đại đao bị cụt (`tools/sua_tranh_class.py`). Hình lỗi chỉ sửa bằng PixelLab, không tự vá.
- Cử động cho 36 tranh class. Đã có Kiếm nam và Thương nam, các tranh khác mới có ánh sáng và đốm sáng chạy bằng code. Làm tiếp bằng `tools/dong_tranh_class.py` (8 lượt mỗi tranh), thêm mô tả vào bảng `LOI`, rồi chạy `tools/dua_cay_ky_nang_vao_game.py`: game tự nhận khung `dong/<phái>_<trai/phai>_<giới>_0..7.png`. Không dùng khung 0 khi lặp, chỉ khung 1 đến 8.

Mục 5 đến 7 giữ lại để tra cứu. Prompt thật đã dùng nằm trong `gen_ai/chatgpt_cay_ky_nang/PROMPT_CHATGPT.html`.

## 5. Ref cần đưa kèm

| Lệnh | Ref |
|---|---|
| A, B, C | [bien_chieu.png](ui/cay_ky_nang/do_moi/bien_chieu.png) làm ảnh phong cách |
| D | Một khung đứng yên của nhân vật, cắt từ `nhan_vat/<mã>_di_chuyen.png` (hàng 2, ô 1). Thêm [anh_kiem.png](ui/cay_ky_nang/do_moi/anh_kiem.png) làm ảnh phong cách |
| E | Chính tranh vừa gen ở lệnh D, dùng làm cả khung đầu và khung cuối |
| F | [nen.png](ui/cay_ky_nang/do_moi/nen.png) |

## 6. Prompt

Thay chữ trong ngoặc vuông theo bảng ở mục 7. Em chạy được hết bằng PixelLab, anh không cần dán sang ChatGPT.

### Lệnh A: chiêu chính (`create_ui_asset`, 10 ô)

```
Ten square skill icons for a wuxia [WEAPON] fighter, pixel art, each one clear bold subject on a flat dark indigo background, same style as the reference icons, no frames, no text. Main colour [ELEMENT COLOUR] with white highlights. Top row for the male fighter, heavier and sharper shapes; bottom row for the female fighter, same five skills, lighter and more flowing. The five skills in order: [SKILL 1], [SKILL 2], [SKILL 3], [SKILL 4], [SKILL 5, the ultimate: the largest and brightest].
```

### Lệnh B: biến chiêu (`create_ui_asset`, 10 ô)

```
Ten square skill icons for a wuxia [WEAPON] fighter, pixel art, each one clear bold subject on a flat dark indigo background, same style as the reference icons, no frames, no text. Top row is [LEFT COLOUR] and silver and shows five skills of the [LEFT CLASS IDEA] path. Bottom row is [RIGHT COLOUR] and white and shows five skills of the [RIGHT CLASS IDEA] path. Every icon has a different silhouette that can be recognised at 32 pixels.
```

### Lệnh C: cây nâng cao (`create_ui_asset`, 8 ô)

```
Eight square skill icons for two advanced classes of a wuxia [WEAPON] fighter, pixel art, each one clear bold subject on a flat dark indigo background, same style as the reference icons, no frames, no text. Top row, [LEFT COLOUR], [LEFT CLASS IDEA]: the class emblem, a new attack, a stronger new attack, the ultimate skill. Bottom row, [RIGHT COLOUR], [RIGHT CLASS IDEA]: the class emblem, a new attack, a stronger new attack, the ultimate skill. The two ultimates fill the whole icon and are the most impressive.
```

### Lệnh D: tranh class (`create_image_pro`, 256x256, gen riêng từng tranh)

```
Dramatic pixel art illustration of this exact [WEAPON] fighter, keep the face, hair, outfit and weapon of the reference. [POSE AND POWER]. Main light colour [CLASS COLOUR], dark indigo background fading to black at the edges. Full body, centred, one hero, no text, no frame.
```

### Lệnh E: cho tranh cử động (`animate_image`, 8 khung, khung cuối = khung đầu)

```
The hero holds the pose almost still, hair and clothes move softly in the wind, [POWER] behind the hero glows and flows, small sparks rise; ends in exactly the same pose.
```

### Lệnh F: nền theo nước (`create_image_pro`, 640x360)

```
Wide night background for a skill tree menu in a Chinese wuxia game, painted as pixel art ink wash, same darkness and calm as the reference. [LANDSCAPE] only along the bottom quarter, very dark. The whole centre is an almost empty dark area for UI on top. Low contrast, elegant, no characters, no frames, no text.
```

| Nước | [LANDSCAPE] |
|---|---|
| Kim | Đã có |
| Mộc | Layered bamboo forest silhouettes with drifting mist and a few green fireflies |
| Thủy | A still sea with faint waves, distant cliffs and a pale blue moon reflection |
| Hỏa | Dark volcanic ridges with thin glowing red cracks and a few embers |
| Thổ | Flat-topped rocky canyons, sand haze and the silhouette of an old fortress wall |

## 7. Bảng điền cho từng phái

Màu bên trái và bên phải luôn phải khác hẳn nhau. Ý tư thế là gợi ý theo tên class, anh sửa thoải mái.

| Phái | Trái: tư thế và sức mạnh | Màu | Phải: tư thế và sức mạnh | Màu |
|---|---|---|---|---|
| Thương | **Thương Long Kỵ:** charging forward, a dragon of light wrapped around the spear | blue | **Thần Thương:** standing still, spear raised, a rain of light spears behind | gold |
| Cung | **Thần Xạ:** full draw, one huge arrow of light, hawk eye glow | gold | **Độc Tiễn:** crouching, dripping poison arrows, toxic mist | toxic green |
| Côn | **Cuồng Côn:** roaring, staff smashing down, shock waves | red orange | **Phi Côn:** staff spinning in the air around the fighter, light footed leap | jade green |
| Trượng | **Băng Sư:** ice spikes rising in a ring, frozen breath | pale ice | **Hải Vương:** a giant wave curling behind, arms open | deep sea blue |
| Quạt | **Vũ Phiến:** dancing spin, many fans flying like petals | pink | **Phong Sư:** calm pose, a tornado rising behind | teal |
| Đao | **Cuồng Đao:** savage leap, huge blade trails | blood red | **Hỏa Đao:** blade on fire, flames shaped like a dragon | orange gold |
| Phi tiêu | **Ám Ảnh:** half dissolved into shadow, glowing eyes | violet | **Hồi Tiêu:** ring of returning flaming shuriken around the body | orange |
| Rìu | **Bá Phủ:** axe on the shoulder, a giant ghost axe behind | gold | **Địa Chấn:** axe buried in the ground, rocks bursting upward | earth brown |
| Đàn | **Âm Sát:** strings turning into flying sound blades | silver blue | **Ma Cầm:** dark spirits rising from the zither | dark violet |

5 chiêu cho Lệnh A lấy theo tên chiêu trong các tệp vùng. Khi gen em mô tả hình của chiêu bằng tiếng Anh, vì PixelLab không hiểu tên tiếng Việt.

## 8. Chỗ còn tạm

- Hình múa trong bảng bên phải: Kiếm là chiêu thật, 9 phái còn lại là đòn đánh thường vì chưa có hoạt cảnh chiêu.
- Trong demo, ô nội tại và chỉ số vẫn chiếu hình múa chiêu của tầng đó. Vào game nên thay bằng hình phù hợp hơn.
- Phần lớn ô chưa có tên thật, vì chưa có nội dung từng ô của phái nào.
- Năm ô "Nâng chiêu" ở cây nâng cao dùng lại hình biến chiêu.
- Màu và câu giới thiệu của 20 class do Claude đặt, sửa ở bảng `PHAI` trong cay_ky_nang.gd (bản chạy thử: demo_nguon.html).
- Ô nối cấp 20 đòi đủ 6 điểm mỗi hướng mới học được (bản chạy thử chưa đòi).
- Chưa có tiếng. Nên có: mở màn, học ô, bị khóa, mở ấn, đóng tên class.

Sửa demo thì sửa [demo_nguon.html](ui/cay_ky_nang/demo_nguon.html) rồi chạy `python gen_ai/ui/cay_ky_nang/dong_goi.py`.
