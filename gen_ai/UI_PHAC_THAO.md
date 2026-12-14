# Giao diện (UI): phác thảo trên ChatGPT

Làm UI qua 3 chặng:

| Chặng | Ai làm | Ra cái gì |
|---|---|---|
| 1. Phác | ChatGPT (bạn) | Ảnh phác từng màn hình: chọn kiểu khung, màu, chỗ đặt các ô. Không dùng thẳng trong game |
| 2. Làm đồ | PixelLab (tôi) | Từng món thật: khung, nút, thanh, ô chiêu, biểu tượng, ảnh mặt, logo. Lấy ảnh phác đã chọn làm mẫu phong cách |
| 3. Dựng | Godot (tôi) | Ghép các món vào màn hình, viết chữ bằng phông, nối với máu, chiêu, nhiệm vụ trong game |

File này lo chặng 1. Chặng 2 ở cuối file.

## Ảnh tham khảo cần tải lên

| Ảnh | Dùng để |
|---|---|
| `gen_ai/tham_chieu/ui/canh_kinh_thanh.png` | Cảnh thật trong game (Kinh thành), để UI hợp tông màu và nét pixel |
| `gen_ai/tham_chieu/ui/bo_cuc_hud.png` | Khung bố cục HUD, đánh số 1–8 vị trí các ô |
| `gen_ai/tham_chieu/ui/nhan_vat_20.png` | 20 nhân vật (5 hệ × nam/nữ) cho màn chọn nhân vật |
| `gen_ai/tham_chieu/ui/the_gioi.png` | Bố cục thế giới 6 nước cho màn bản đồ |

## Cách làm

1. **Lệnh 0 trước:** chọn bộ khung (UI kit). Gen 2–3 bản, gửi tôi; bạn chọn 1 kiểu.
2. Các lệnh sau đều tải thêm ảnh kit đã chọn, để mọi màn hình cùng một kiểu.
3. Lưu ảnh vào `gen_ai/dau_vao/ui/<tên lệnh>_1.png`, `_2.png`…
4. **Chữ trong ảnh không cần đúng.** ChatGPT hay viết sai dấu tiếng Việt. Trong game chữ do Godot viết bằng phông riêng; bản phác chỉ cần đúng chỗ, đúng cỡ.

Thứ tự gợi ý: Lệnh 0 → 3 (HUD, quan trọng nhất) → 1 → 2 → 4 → 5 → 6.

## Định hướng chung (đã ghép sẵn vào mỗi lệnh)

- Pixel art, cùng cỡ điểm ảnh với cảnh. Không làm kiểu mượt hay kiểu game di động bóng bẩy.
- Chất liệu: gỗ sơn son, viền đồng vàng, giấy cổ, ngọc. Góc khung có họa tiết mây hoặc vân rồng nhỏ.
- Màu 5 hệ dùng để đánh dấu: Kim vàng nhạt, Mộc xanh lá, Thủy xanh lam, Hỏa đỏ cam, Thổ nâu đất (Hắc Ám tím sau này).
- HUD gọn, nằm sát mép, không che nhân vật ở giữa màn hình.

---

### Lệnh 0: bộ khung (UI kit)

Tải lên: `canh_kinh_thanh.png`

```
Image 1 is a screenshot of my HD-2D pixel art xianxia (Chinese fantasy) RPG. Design a PIXEL ART UI KIT that matches its pixel size, palette and mood.
Show on one sheet, neatly arranged on a dark plain background:
- 3 window frames (large panel, small panel, tooltip) made of red lacquered wood with bronze-gold trim and small cloud motifs in the corners, aged paper inside
- 3 button states (normal, hover, pressed) and a round icon slot
- bars: health (red), mana/inner energy (blue), sword-qi (gold, segmented), experience (thin, jade green)
- a key-cap slot for skills showing a letter in the corner and a cooldown shade
- 5 small element emblems: Metal (pale gold), Wood (green), Water (blue), Fire (red-orange), Earth (earth brown)
- a scroll-style title banner and a divider line
Crisp pixels, no blur, no gradients that look painted, no realistic textures. Leave text areas empty or use short placeholder text.
```

---

### Lệnh 1: màn hình tiêu đề

Tải lên: `canh_kinh_thanh.png` + kit đã chọn

```
Image 1 is my game scene, image 2 is my chosen UI kit. Using exactly this pixel style and kit, design the TITLE SCREEN of my xianxia RPG "Tien Kiem HD", 16:9 (1280x720).
Background: a wide pixel art view of an ancient Chinese capital at dusk, palace roofs, lanterns, distant mountains and drifting cherry petals, slightly darkened so the menu reads clearly.
Centre top: a large calligraphy-style game logo "TIÊN KIẾM" with a sword drawn across it, small subtitle "HD".
Below the logo, a vertical menu using the kit's buttons: "Bắt đầu" (New game), "Tiếp tục" (Continue), "Cài đặt" (Settings), "Thoát" (Quit). The first item is highlighted.
Bottom corner: small version text. Pixel art only.
```

---

### Lệnh 1B: nền màn hình tiêu đề, bản hoành tráng (4 hướng, bạn chọn 1)

Bản 1 bị chê: nền chỉ là một quảng trường kinh thành, phẳng, thiếu choáng ngợp. Bản 1B chỉ vẽ **nền, không có logo, không có nút**. Logo và nút của bản 1 đã đẹp: lúc dựng tôi đặt chúng lên nền mới.

Tải lên: `gen_ai/tham_chieu/ui/khung_tieu_de.png` (chỗ chừa cho logo và nút) + `gen_ai/dau_vao/ui/tieu_de_1.png` (nét vẽ, màu)

Dán **phần chung** rồi thêm **một** trong 4 hướng bên dưới. Mỗi hướng gen 2 bản.

**Phần chung:**

```
Image 1 is a composition guide for the title screen of my xianxia (Chinese fantasy) RPG: the yellow box is where the logo will be placed and the blue box is where the menu will be placed, I will add them myself later. Image 2 shows the pixel art style I like.
Paint ONLY THE BACKGROUND, 16:9 (1920x1080), detailed high-resolution pixel art, epic and breathtaking like the key art of a big fantasy game: strong depth with a clear foreground, middle ground, far background and sky; dramatic lighting with god rays, glowing particles and atmosphere; rich but harmonious colours.
Keep the yellow and blue areas calmer and less detailed (soft sky, mist or simple ground) so the logo and menu read clearly; put the most spectacular details on the left and right sides and in the far distance.
No text, no logo, no buttons, no UI, no characters in the foreground. Crisp pixels, no blur.
```

**Hướng A: Kiếm Phong trên biển mây**

```
Scene: a colossal ancient sword, as tall as a mountain, stands embedded in a lonely peak rising from an endless sea of clouds, glowing runes along its blade. Around it float sky islands with xianxia palaces, long jade bridges and waterfalls pouring into the clouds. Sunrise behind the sword: golden god rays, warm pink and gold clouds, a flock of white cranes. Foreground left and right: pine branches on cliff edges and a stone terrace railing.
```

**Hướng B: Ngũ Hành Đại Lục nhìn từ trời cao**

```
Scene: a vast panoramic view from high above the world at twilight. In the centre distance a golden imperial capital glows with lanterns; around it the five lands spread to the horizon in their own colours: snow-white jade peaks (Metal), deep green ancient forests (Wood), shining lakes and islands (Water), red sand desert and canyons (Fire), golden terraced hills (Earth). In the sky a huge faint five-element sigil of light, stars appearing, aurora ribbons. Foreground: cliff edges with blossoming trees framing the view.
```

**Hướng C: Kinh thành đêm hội đèn lồng**

```
Scene: the imperial capital at night during the lantern festival, seen from a high terrace. Thousands of sky lanterns rise into a deep blue night with a huge full moon; fireworks bloom in gold and red; a grand arched bridge crosses a wide river that mirrors every light; layered palace roofs glow red and gold; distant mountains in moonlit mist. Foreground: red lacquered pillars and hanging lanterns at both sides, falling cherry petals.
```

**Hướng D: Nam Thiên Môn trên tiên giới**

```
Scene: the gate of the heavenly realm on top of the clouds: a monumental white jade and gold gate with towering pillars wrapped by carved dragons, a long staircase of clouds leading up to it, celestial palaces floating behind in golden light. A golden dragon and a fire phoenix circle in the sky, trailing light. Blue sky turning to sunset gold, beams of holy light. Foreground: cloud banks and floating rocks with small waterfalls at both sides.
```

**Để nền thật sự "mãn nhãn" trong game:** khi dựng, tôi tách nền đã chọn thành 3–4 lớp (trời, núi xa, cảnh giữa, cảnh gần) bằng PixelLab, để chúng trôi nhẹ ở tốc độ khác nhau. Thêm mây bay, hoa rơi, đom đóm, ánh sáng nhấp nháy. Ảnh tĩnh đẹp, lúc chạy trong game còn sống động hơn.

---

### Lệnh 2: chọn nhân vật

Tải lên: `nhan_vat_20.png` + kit đã chọn

```
Image 1 shows the 20 playable characters of my game (5 elements, each with a female and a male version, 2 classes per element). Image 2 is my UI kit. Design the CHARACTER SELECT screen, 16:9, pixel art, same style.
Left: 5 element tabs stacked vertically with their emblems: Kim (Metal), Mộc (Wood), Thủy (Water), Hỏa (Fire), Thổ (Earth). Kim is selected.
Centre: the selected character drawn large on a round stone platform with a soft element-coloured glow, plus a small female/male toggle under it.
Right: an info panel with class name, weapon, a short 2-line description, 4 stat bars (Attack, Defense, Speed, Range) and 4 small skill icons.
Bottom: a row of the 2 classes of the chosen element as portrait cards, and a big "Chọn" (Select) button.
Keep the characters' look exactly as in image 1.
```

---

### Lệnh 3: HUD khi chơi (quan trọng nhất)

Tải lên: `bo_cuc_hud.png` + `canh_kinh_thanh.png` + kit đã chọn

```
Image 1 is a layout sketch on top of my game screenshot: each numbered box is where a HUD element goes. Image 2 is the clean game scene, image 3 is my UI kit.
Draw the IN-GAME HUD over the clean scene (image 2), keeping the scene, the hero in the centre and the camera exactly as they are. 16:9, pixel art, same pixel size.
1 top-left: hero portrait in a round frame, name, cultivation realm label (e.g. "Luyện Khí tầng 3"), red HP bar, blue MP bar, gold segmented sword-qi bar.
2 under it: a row of small buff/debuff icons with tiny timers.
3 top-right: round or square minimap with the map name above it.
4 under the minimap: quest tracker, 2 quests, each a title and one short line.
5 bottom-centre: skill bar of 6 key slots labelled J, K, U, I, O, L with skill icons, one slot shows a cooldown shade; small slots for potions 1 and 2 and a horse icon N.
6 bottom-left: thin experience bar with level, and a small faded chat/system log of 3 lines.
7 bottom-right: 4 small round menu buttons (bag, character, world map, settings).
8 top-centre: an enemy name and long HP bar, shown during fights.
HUD must be compact, hug the screen edges and never cover the centre. Remove the debug text in the top-left of the screenshot.
```

---

### Lệnh 4: bảng nhân vật và túi đồ

Tải lên: kit đã chọn + `nhan_vat_20.png`

```
Using my UI kit (image 1) and one character from image 2 (the armoured Metal spear man, top-left), design the CHARACTER + INVENTORY window of my xianxia RPG, 16:9, pixel art, opened over a darkened game scene.
Left page: the character standing in the middle, 6 equipment slots around him (weapon, helmet, armour, belt, boots, jade pendant), below them stats (HP, MP, Attack, Defense, Crit, Speed) and his cultivation realm with a progress bar.
Right page: inventory grid 6 x 5 with item icons (potions, herbs, ores, scrolls, weapons), tabs on top (All, Equipment, Medicine, Materials, Quest), gold coins count at the bottom.
A tooltip pops up from one item showing its name, rarity colour and 3 short lines.
```

---

### Lệnh 5: bản đồ thế giới

Tải lên: `the_gioi.png` + kit đã chọn

```
Image 1 is the layout of my game world: 6 nations as hexagons around a central neutral land. Image 2 is my UI kit.
Turn it into an in-game WORLD MAP screen, 16:9: an old painted paper map in pixel art, same hexagon layout, each region drawn as real terrain (snowy mountains for Metal, forest for Wood, lakes and islands for Water, red desert for Fire, terraced hills for Earth, a capital city in the centre, a dark cursed land for the Dark nation at the bottom).
Region names on scroll banners, a "you are here" marker in the centre city, a small legend panel on the right, and a close button. Pixel art only.
```

---

### Lệnh 6: hộp thoại NPC

Tải lên: `canh_kinh_thanh.png` + kit đã chọn

```
Using my game scene (image 1) and UI kit (image 2), draw a DIALOGUE scene, 16:9, pixel art.
Bottom third of the screen: a wide dialogue box in the kit style; on its left a large bust portrait of an old Taoist shopkeeper; a name tag above the box; 2 lines of text; a small blinking arrow at the bottom right.
Above the box, on the right: 3 reply choices as buttons, the first highlighted.
The game scene stays visible above and slightly darkened.
```

---

## Chặng 2: làm đồ thật bằng PixelLab

Lấy ảnh phác bạn đã chọn làm **ảnh mẫu phong cách** (`style_image`). PixelLab chỉ chép nét, màu, cỡ điểm ảnh từ ảnh đó, không chép bố cục, nên mỗi món vẫn vẽ riêng, sạch, đúng cỡ để ghép.

| Món | Công cụ PixelLab | Ghi chú | Ước tính lượt |
|---|---|---|---|
| Bộ khung: khung lớn, khung nhỏ, khung chú thích, nút, ô tròn, 4 thanh (máu, nội lực, kiếm khí, kinh nghiệm), ô phím chiêu | `create_ui_asset` 512×512, rồi `update_ui_asset` tách từng món và đặt 9-slice (kéo giãn không vỡ viền) | Làm 2 bản, bạn chọn 1 | 50 |
| Trạng thái nút: rê chuột, bấm, khóa, đang chọn | `create_ui_states` | Một lần cho cả bộ nút nên đồng màu | 15–25 |
| Khung HUD riêng: ô nhân vật, khung bản đồ nhỏ, thanh chiêu, thanh máu boss | `create_ui_asset` khổ 16:9 hoặc dài, kèm ảnh bộ khung đã chốt làm mẫu | Mỗi khung 10–15 | 50 |
| 5 biểu tượng hệ (+ Hắc Ám), biểu tượng túi đồ, nhân vật, bản đồ, cài đặt | `create_ui_asset` có ô nhãn `icon`, hoặc vẽ ảnh nhỏ 32×32 | Cùng một lần cho đồng bộ | 15–25 |
| Ảnh mặt 20 nhân vật (HUD, hộp thoại, màn chọn) | Lấy từ chính nhân vật đã có trong PixelLab | Giữ đúng mặt nhân vật trong game | tính sau |
| Biểu tượng chiêu (J, K, U, I, O, L của 10 phái) | Vẽ ảnh nhỏ 32×32 | Nhiều nhất, làm sau cùng, khi chốt danh sách chiêu | tính sau |
| Logo "TIÊN KIẾM" | Cắt logo từ `gen_ai/dau_vao/ui/tieu_de_1.png` (đã đúng dấu), làm sạch bằng `image_to_pixelart_pro` | PixelLab tự vẽ chữ hay sai dấu | 5–10 |
| Nền màn hình tiêu đề | Ảnh nền ChatGPT đã chọn (Lệnh 1B), tách 3–4 lớp bằng PixelLab (`remove_background`, `inpaint`) để trôi nhẹ | Thêm mây, hoa rơi, ánh sáng chạy trong game | 10–30 |

**Chữ:** phông của PixelLab (`create_font`) chỉ có chữ không dấu, nên không viết được tiếng Việt. Chữ trong game sẽ dùng một phông pixel miễn phí có đủ dấu tiếng Việt.

**Tổng chặng 2 (chưa tính ảnh mặt và biểu tượng chiêu):** khoảng 150–200 lượt. Hiện còn khoảng 3.100 lượt.

**Thứ tự:** bộ khung → trạng thái nút → khung HUD → dựng HUD trong game để bạn duyệt → mới làm tiếp các màn khác. Mỗi món làm xong gửi bạn xem ngay, không chạy ngầm cả loạt.
