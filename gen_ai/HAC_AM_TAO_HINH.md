# Hắc Ám: tạo mẫu nhân vật trên ChatGPT

Hệ thứ sáu, nước Hắc Ám (Hắc Vực, phía nam bản đồ, giữa Kim và Thổ). Đã chốt 2 phái:

| Phái | Vũ khí | Lối đánh |
|---|---|---|
| Lưỡi hái | Lưỡi hái lớn | Cận chiến, chém quét vòng cung, hút máu |
| Roi xích | Cửu tiết tiên (roi xích 9 đốt) | Tầm trung, quật xa, quấn và kéo quái |

Mỗi phái có nam và nữ, tổng cộng 4 nhân vật. Hiệu ứng chung của hệ là **Ám Ấn**: tím đen, hút máu.

## Ảnh tham khảo cần tải lên

| Ảnh | Dùng để |
|---|---|
| `gen_ai/tham_chieu/hac_am/phong_cach_truoc.png` | Nét vẽ, tỉ lệ chibi, cỡ vũ khí của 8 nhân vật đã có trong game (nhìn trước) |
| `gen_ai/tham_chieu/hac_am/vu_khi_sau_lung.png` | Cách đeo vũ khí sau lưng (nhìn sau) |
| `gen_ai/khuon/khuon_thiet_ke.png` | Khuôn 3 ô cho bước 2 (đường chân, đường đỉnh đầu) |

## Cách làm (3 bước)

| Bước | Tải lên | Dán lệnh | Lưu vào |
|---|---|---|---|
| 1. Cả nước 4 người | `phong_cach_truoc.png` | **Lệnh 1** | `gen_ai/dau_vao/hac_am/doi_hinh_1.png`, `_2.png`… |
| 2. Từng người 3 hướng | ảnh bước 1 đã chọn + `vu_khi_sau_lung.png` + `khuon_thiet_ke.png` | **Lệnh 2** + phần *Nhân vật* của người đó | `gen_ai/dau_vao/hac_am/<tên>.png` |
| 3. Vũ khí 3 bậc nâng cấp | ảnh bước 1 đã chọn | **Lệnh 3** + phần *Vũ khí* | `gen_ai/dau_vao/hac_am/vu_khi_<tên>.png` |

- Mỗi bước gen 2–3 bản rồi gửi tôi xem. Duyệt xong bước 1 rồi mới làm bước 2, để không phí công.
- Sau bước 2, tôi đưa ảnh vào PixelLab: dựng nhân vật 8 hướng, làm bản không vũ khí, đứng/đi/chạy, rồi gắn vũ khí sau lưng như 20 nhân vật trước.
- Rút kinh nghiệm từ Thổ rìu nữ: mặt phải có **mắt rõ, có điểm sáng, và miệng**. Lệnh đã ghi sẵn yêu cầu này.

---

### Lệnh 1: cả nước 4 người

```
Image 1 shows 8 characters from my game: copy exactly this pixel art style, pixel size, chibi proportions (head about one third of the total height), outline and shading.
Create a CHARACTER LINEUP for a new nation of my xianxia (Chinese fantasy) RPG: the Dark nation "Hac Am", a cursed land of ruined cities, dead forests and soul magic.
Draw 4 characters standing in one row, all in front view facing the viewer, full body, each holding their weapon:
1) male scythe warrior, 2) female scythe warrior, 3) male chain-whip fighter, 4) female chain-whip fighter.
All 4 clearly belong to the same nation: shared palette of black, deep violet and dark plum, with blood-crimson accents, bone-white and tarnished-silver trims; shared motifs of crescent moons, soul butterflies, chains and tattered cloth hems. Each has a distinct face, hairstyle and outfit. Dark and elegant, heroic, not horror: no skulls, no gore.
Faces must read clearly at small size: large eyes with a dark outline and a white highlight, visible eyebrows and a small visible mouth, like the characters in image 1.
Poses: bold, confident, battle-ready stances: planted legs, chest out, fierce faces, the weapon held out away from the body so its whole shape is visible. Leave generous space between the characters so the big weapons can extend freely.
Weapons are drawn LARGE: the scythes are taller than their owner; the chain whips are long, partly coiled in the air. Real black iron, silver, bone and leather: no glow, no runes, no magic effects on the weapons.
Crisp 1px dark outline, flat cel shading, limited palette, plain pure white background, no text, no shadow.
Characters:
1) male scythe warrior: tall and grim young man, pale skin, messy silver-white hair falling over one eye, violet eyes; long black layered robe with a tattered hem over a deep purple inner robe, one bone-white shoulder guard shaped like a crescent moon, blood-crimson sash, belt of small iron chain links, black wrapped boots. Weapon: a huge war scythe with a wide curved black-iron blade and a long shaft of pale bone banded with iron.
2) female scythe warrior: graceful and cold young woman, long straight black hair fading to violet at the tips, silver crescent-moon hairpin, violet eyes; fitted black and deep purple battle dress with high slits, sheer purple shawl, silver crescent ornaments at the waist, long black gloves, thigh-high boots. Weapon: a slender crescent-moon scythe with a thin silver shaft and a purple silk tassel.
3) male chain-whip fighter: rugged and wild young man, spiky dark red-black hair, a scar across the nose, sharp grin; black studded leather vest armor over a dark purple shirt, forearms wrapped in bandages, a black iron chain wound around his left forearm, crimson waist sash, loose dark trousers, iron-capped boots. Weapon: a nine-section chain whip of black iron rods joined by rings, ending in a large hooked spear tip.
4) female chain-whip fighter: agile and playful young woman, high ponytail of lavender-silver hair, a sheer black veil over the lower face, bright violet eyes; black fitted bodysuit with deep purple panels, short layered skirt with tattered hem, silver chain ornaments across the hips, fingerless gloves, soft black boots. Weapon: a slim silver chain whip with a teardrop crescent dart tip and a purple silk tassel.
```

---

### Lệnh 2: từng người, 3 hướng, vũ khí đeo sau lưng

```
Image 1 is the approved design of one character from my game (pick the one described at the end). Image 2 shows how my game characters carry their weapon on the back (back view). Image 3 is a blank template with 3 cells.
Redraw this exact character, same face, hair, outfit, colors and weapon, once in each cell of image 3: cell 1 back view, cell 2 front view facing the viewer, cell 3 side view facing right.
The character stands still, relaxed, with EMPTY hands, and the weapon is carried on the back exactly like image 2 ({CÁCH ĐEO}). In the back view the whole weapon is clearly visible on top of the clothes, never hidden under the cloak.
Faces must read clearly: large eyes with a dark outline and a white highlight, visible eyebrows and a small visible mouth.
The feet stand on the solid blue line, the top of the head touches the dashed blue line. The blue lines and gray boxes are only guides: do not draw them.
Same pixel art style and pixel size as image 1, crisp 1px dark outline, flat cel shading, limited palette, plain pure white background, no text, no shadow.
Character:
```

Thay `{CÁCH ĐEO}` bằng:
- Lưỡi hái: `the scythe strapped diagonally across the back, the curved blade above one shoulder, the end of the shaft below the opposite hip`
- Roi xích: `the chain whip coiled into a loop and slung diagonally across the back over one shoulder like a bandolier, the dart tip hanging at the hip`

Rồi dán phần *Nhân vật* (đoạn tiếng Anh của người đó trong Lệnh 1, ví dụ `male scythe warrior: tall and grim young man, ...`).

---

### Lệnh 3: vũ khí 3 bậc nâng cấp

```
Image 1 is the approved character lineup of my game. Draw the weapon of the character described at the end in its 3 upgrade tiers, side by side from left to right (tier 1, tier 2, tier 3), all at the same large size, in exactly the same pixel art style as image 1.
Each tier keeps the same weapon type and silhouette family, but looks clearly stronger and more ornate than the previous one. Only the weapon, no character.
Crisp 1px dark outline, flat cel shading, limited palette, plain pure white background, no text, no shadow.
Weapon:
```

Rồi dán một trong 4 đoạn *Vũ khí*:

**Lưỡi hái nam**
```
male war scythe. Tier 1: plain black-iron scythe with a wooden shaft. Tier 2: "Soul Hook Scythe", a bone shaft banded with iron and a wider black blade with a hooked back spike. Tier 3: a double-bladed scythe of dark steel with violet flame engraved along both blades and a bone-white crescent guard.
```
**Lưỡi hái nữ**
```
female crescent scythe. Tier 1: slender iron scythe with a silver shaft. Tier 2: "Moon Scythe", a thin crescent-moon blade with a purple silk tassel and silver crescent ornaments. Tier 3: a violet crystal crescent blade on an ornate silver shaft, with small silver soul-butterfly ornaments.
```
**Roi xích nam**
```
male nine-section chain whip. Tier 1: plain black-iron chain whip with a simple spear tip. Tier 2: bone-segment chain with iron rings and a large hooked spear tip. Tier 3: a serpent chain whip, segments shaped like snake scales, the tip a black iron serpent head with crimson eyes.
```
**Roi xích nữ**
```
female chain whip. Tier 1: slim iron chain with a teardrop dart tip. Tier 2: silver chain with a crescent-moon dart tip and a purple silk tassel. Tier 3: violet crystal chain segments with a silver soul-butterfly dart tip.
```
