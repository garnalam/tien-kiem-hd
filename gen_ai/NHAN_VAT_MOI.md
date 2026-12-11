# Nhân vật mới: tạo hình và dáng chạy riêng từng con

Mười tạo hình, mỗi phái một con. **Mỗi con có kiểu chạy riêng**, hợp với tính cách và lối đánh của phái. Bạn chọn con nào thì gen con đó; các con còn lại để dành.

## Cách làm (3 bước, mỗi bước dán đúng 1 câu lệnh)

| Bước | Tải lên | Câu lệnh | Lưu kết quả vào |
|---|---|---|---|
| 1. Thiết kế | `gen_ai/tham_chieu/phong_cach_chung.png` + `gen_ai/khuon/khuon_thiet_ke.png` | **Lệnh 1** + phần *Tạo hình* của con đó | `gen_ai/dau_vao/<tên>/thiet_ke.png` |
| 2. Chạy ngang | ảnh bước 1 + `gen_ai/khuon/khuon_8_khung.png` | **Lệnh 2** + phần *Chạy ngang* | `gen_ai/dau_vao/<tên>/chay_ngang.png` |
| 3. Chạy xuống, chạy lên | ảnh bước 1 + `gen_ai/khuon/khuon_8_khung.png` | **Lệnh 2** + phần *Chạy xuống* / *Chạy lên* | `.../chay_xuong.png`, `.../chay_len.png` |
| 4. Đi bộ (3 hướng) | ảnh bước 1 + `gen_ai/khuon/khuon_8_khung.png` | **Lệnh 2**, đổi `RUN` thành `WALK`, + phần *Đi bộ* | `.../di_ngang.png`, `.../di_xuong.png`, `.../di_len.png` |
| 5. Đứng thở (3 hướng) | ảnh bước 1 + `gen_ai/khuon/khuon_8_khung.png` | **Lệnh 2**, đổi `RUN` thành `IDLE`, + phần *Đứng* | `.../dung_ngang.png`, `.../dung_xuong.png`, `.../dung_len.png` |

- **Khuôn** chỉ có ô xám, đường chân (xanh liền) và đường đỉnh đầu (xanh nét đứt). Không có hình nhân, nên AI tự vẽ dáng chạy theo mô tả từng khung, nhưng vẫn đúng cỡ người và đúng mặt đất.
- Mỗi bước nên gen 2 bản; gửi tôi cả hai, tôi chọn khung đẹp và chuyển thành sprite.
- Gửi ảnh bước 1 cho tôi duyệt **trước** khi làm bước 2, để không phí công nếu thiết kế chưa ưng.
- Đi bộ và đứng cũng mỗi con một kiểu riêng. Hiện đã viết cho Lệ Phong; con khác tôi viết khi bạn chọn tới.

### Lệnh 1: thiết kế

```
Image 1 shows the pixel art style of my game (4 example characters). Image 2 is a blank template with 3 cells.
Design a NEW original character in exactly the same pixel art style, pixel size and proportions as image 1: chibi, head about one third of the total height.
Draw the character standing still, unarmed, once in each cell of image 2: cell 1 back view, cell 2 front view facing the viewer, cell 3 side view facing right.
The feet stand on the solid blue line, the top of the head touches the dashed blue line. The blue lines and gray boxes are only guides: do not draw them.
Crisp 1px dark outline, flat cel shading, limited palette, plain pure white background, no text, no shadow, no weapon.
Character:
```
(dán phần *Tạo hình* tiếng Anh của con bạn chọn vào cuối)

### Lệnh 2: chạy

```
Image 1 is the finished game sprite of my character (back, front and side view). Image 2 is a blank template: 8 cells in 2 rows of 4, read left to right, top row first.
Draw an 8-frame looping RUN cycle of this character, one frame per cell, {HƯỚNG}.
All 8 frames are DIFFERENT poses in order: the bottom row continues the motion, it is NOT a copy of the top row.
CONSISTENCY IS THE TOP PRIORITY: all 8 frames are the same sprite, like a real game animation. Head, hair, face, clothes, colors and patterns are identical in every frame. Only the arms, legs, body lean, and flowing hair or cloth change.
The foot touching the ground stands on the solid blue line; when both feet are in the air the whole body is above the line. Keep the body exactly the size of image 1. The blue lines and gray boxes are only guides: do not draw them.
Same pixel art style and pixel size as image 1, crisp 1px dark outline, flat cel shading, plain pure white background, no text, no shadow, no motion lines, no dust, unarmed.
Running style and frames:
```

Thay `{HƯỚNG}` bằng:
- Chạy ngang: `side view facing right`
- Chạy xuống: `front view, running toward the viewer`
- Chạy lên: `back view, running away from the viewer`
- Đi bộ và đứng: cùng 3 hướng như trên (`walking` / `standing` thay cho `running`).

Rồi dán phần mô tả chạy của con đó vào cuối.

---

## 1. Lệ Phong — Thiên Cương Môn (nam, đao)

Đao khách lạnh lùng. Chạy **cúi gập lao tới, hai tay quặt thẳng ra sau** như kiếm khách lướt, khăn đỏ bay dài.

**Tạo hình:**
```
young male blade swordsman, lean, sharp eyes, small scar over the left eyebrow, messy black hair tied in a high spiky ponytail, short fitted charcoal black jacket with dark crimson trim, sleeves wrapped tight with pale cloth bands from wrist to elbow, long crimson scarf around the neck with two tails, dark gray trousers tucked into black wrapped boots, wide crimson sash
```
**Chạy ngang:**
```
ninja dash: the body leans far forward (about 40 degrees), both arms stay swept straight back behind the body in every frame, head level and looking ahead, long low strides, scarf tails streaming straight back. The fists never reach forward: both hands stay behind the hips, arms straight.
1: right foot lands far in front, left leg stretched behind. 2: right knee bends deep, body at its lowest. 3: right leg pushes off, left knee drives forward. 4: both feet off the ground, legs split, body highest. 5-8: the same with the left foot.
```
**Chạy xuống / lên:**
```
ninja dash seen from the front (or back): body leaning toward the direction of travel, both arms swept down and back behind the hips (NOT spread out to the sides), knees driving high, short body bob, scarf tails flying behind. Pure front (or back) view in every frame, the body never turns sideways. 1-4: right foot step, low, push, airborne. 5-8: the same with the left foot.
```

**Đi bộ ngang:**
```
quiet stalking walk: upright with a slight forward lean, shoulders relaxed, arms hang low and barely swing, calm even steps that roll from heel to toe, small steady body bob, scarf tails swaying gently behind.
1: right heel touches down in front. 2: weight on the right foot, body lowest. 3: left foot passes under the body. 4: body highest on the right toe. 5-8: the same with the left foot.
```
**Đi bộ xuống / lên:**
```
quiet stalking walk seen from the front (or back): upright, arms hang low with a tiny swing, calm even steps, small bob, scarf tails swaying. 1-4: right step, down, pass, up. 5-8: the same with the left foot.
```
**Đứng (cả 3 hướng):**
```
cool idle: standing with arms crossed over the chest and weight on one leg, slow breathing: the shoulders rise and fall by one pixel, ponytail and scarf tails sway gently in the wind, eyes blink once in frame 6. Feet stay still on the line in every frame.
```

## 2. Vân Khanh — Vạn Kiếm Tông (nam, phi kiếm)

Kiếm tiên điềm tĩnh. Chạy kiểu **khinh công lướt**: lưng thẳng, **hai tay chắp sau lưng**, bước nhỏ rất nhanh, gần như không nhún, vạt áo và tay áo bay ngược.

**Tạo hình:**
```
calm young male immortal swordsman, long straight black hair half tied up with a small silver crown, white and pale silver long robe reaching the ankles, very wide long sleeves, light blue inner collar and blue cloth belt with a jade pendant, white soft boots
```
**Chạy ngang:**
```
immortal gliding run: body perfectly upright, both hands clasped behind the back in every frame, very short quick steps with feet barely lifting, almost no up-down bob, robe hem, sleeves and hair flowing straight back as if gliding on wind.
1: right foot slightly forward. 2: feet together under the body. 3: left foot slightly forward. 4: feet together. 5-8: repeat with the robe hem and hair swaying a little higher and lower.
```
**Chạy xuống / lên:**
```
immortal gliding run seen from the front (or back): upright, hands clasped behind the back, tiny quick steps hidden under the robe hem, sleeves and hair swaying behind, almost no bob. Frames alternate right step, together, left step, together.
```

## 3. Diệp Linh — Bách Thảo Cốc (nữ, song đoản kiếm)

Cô bé hái thuốc lanh lợi. Chạy **nhảy chân sáo**: nảy cao, gối nâng cao, hai tay dang ngang giữ thăng bằng.

**Tạo hình:**
```
cheerful young female herbalist, round face, big green eyes, brown hair in two side buns with leaf-shaped green clips and short braids hanging down, short leaf-green layered tunic dress over light brown leggings, small woven herb pouch on the left hip, yellow sash, brown sandals with straps up the calf
```
**Chạy ngang:**
```
happy skipping run: big bouncy hops, knees lifted very high, both arms spread wide out to the sides for balance, braids and buns bouncing, body upright and light.
1: right foot lands, left knee lifted high. 2: small hop on the right foot. 3: left foot lands, right knee lifted high. 4: small hop on the left foot, body highest. 5-8: the same again with the arms a little higher.
```
**Chạy xuống / lên:**
```
happy skipping run seen from the front (or back): big bouncy hops, knees lifted high, both arms spread wide to the sides, braids bouncing. 1-4: land right, hop right, land left, hop left. 5-8: the same again.
```

## 4. Tử Yên — Mê Hồn Cốc (nữ, quạt)

Vũ nữ huyền bí. Chạy **như múa**: nhón mũi chân, người hơi xoay, một tay giơ cao kéo dải lụa thành vòng cung.

**Tạo hình:**
```
elegant young female dancer, long wavy dark purple hair with a silver crescent moon hairpin, violet and lilac layered silk dress with a long slit skirt, translucent lavender shawl draped over both arms, gold bracelets, violet slippers
```
**Chạy ngang:**
```
graceful dance run: light steps on the tips of the toes, the body twists gently, the near arm is raised high and trails the shawl in a long arc, the far arm stays low and curved, hair and shawl flowing in waves.
1: right toe lands forward, raised arm high. 2: weight on the right toe, body turns slightly toward the viewer. 3: left leg sweeps forward in a soft arc. 4: brief float on the toes, shawl arc widest. 5-8: the same with the left foot, arm lowering then rising again.
```
**Chạy xuống / lên:**
```
graceful dance run seen from the front (or back): toe steps, gentle body sway left and right, one arm raised trailing the shawl, the other low, hair and shawl flowing in waves. 1-4: right step, sway, left step, sway. 5-8: the same with the arms swapped.
```

## 5. Lam Thủy — Bích Thủy Cung (nữ, trượng)

Thánh nữ chữa thương hiền hậu. Chạy **vén váy**: hai tay nâng vạt váy trước, bước nhỏ nhanh, bím tóc đung đưa.

**Tạo hình:**
```
gentle young female water priestess, long blue-black hair in a single thick braid over the shoulder, water-drop shaped pearl hairpin, teal and white priestess robe with wave pattern on the hem, long skirt to the ankles, light blue sash with hanging tassels, white shoes
```
**Chạy ngang:**
```
hurried run lifting the skirt: both hands hold up the front of the long skirt in every frame, upright body leaning only slightly forward, small quick steps showing the shoes under the lifted hem, braid swinging behind.
1: right foot forward. 2: body slightly low on the right foot. 3: left foot forward. 4: body slightly high, braid swings up. 5-8: the same again.
```
**Chạy xuống / lên:**
```
hurried run lifting the skirt seen from the front (or back): both hands hold up the skirt hem, small quick steps, slight bob, braid swinging side to side. 1-4: right step, low, left step, high. 5-8: the same again.
```

## 6. Hàn Nguyệt — Băng Tâm Các (nữ, kiếm mảnh)

Kiếm khách băng giá. Chạy **trượt như trên băng**: mỗi bước đạp chéo ra rồi lướt dài, tay giữ thăng bằng như người trượt băng.

**Tạo hình:**
```
cool young female fencer, long straight silver-white hair with straight bangs, pale blue eyes, fitted white and ice-blue robe with a short cape over one shoulder, pale blue sash, white trousers, knee-high pale gray boots, small snowflake hair ornament
```
**Chạy ngang:**
```
ice skating glide: each step pushes the back foot out diagonally, then the body glides far forward on the front foot, body leaning forward, the far arm swings forward and the near arm back for balance, hair streaming straight back.
1: push off with the left foot, right foot starts gliding. 2: long glide on the right foot, left leg stretched behind. 3: left foot comes forward. 4: weight change, both feet close. 5-8: the same with the left foot gliding.
```
**Chạy xuống / lên:**
```
ice skating glide seen from the front (or back): the body sways left and right as each foot pushes out to the side and glides, arms swinging wide for balance, hair streaming. 1-4: push left, glide right, bring feet together, shift. 5-8: push right, glide left, together, shift.
```

## 7. Viêm Liệt — Xích Viêm Giáo (nam, song đao)

Gã nóng tính hung hãn. Chạy **như vận động viên nước rút**: sải cực dài, hai nắm đấm đánh mạnh lên xuống, miệng gào.

**Tạo hình:**
```
fierce young male fighter, spiky flame-red hair, orange headband with flame pattern, shouting grin with sharp teeth, sleeveless red-orange vest open at the chest, muscular arms wrapped with black bandages, wide black belt, baggy dark red trousers, black boots with orange trim
```
**Chạy ngang:**
```
aggressive sprint: very long strides, body leaning forward, both fists pumping hard up and down opposite to the legs, mouth open shouting, hair whipping back.
1: right foot strikes the ground far ahead, left fist forward high. 2: body drops low, powerful push. 3: right leg drives back, left knee comes up high. 4: long flying stride, both feet in the air. 5-8: the same with the left foot and the right fist forward.
```
**Chạy xuống / lên:**
```
aggressive sprint seen from the front (or back): knees driving up high, fists pumping hard, body leaning into the run, strong bob. 1-4: right step, low, push, airborne. 5-8: the same with the left foot.
```

## 8. Phượng Ca — Phượng Hoàng Sơn (nữ, trọng kiếm)

Nữ chiến binh lửa phượng. Chạy **bật nhảy dài như chim**: hai tay dang chéo ra sau như cánh, mỗi bước bay xa, áo choàng lông vũ phồng lên.

**Tạo hình:**
```
proud young female warrior, very high red ponytail with a long golden phoenix feather, crimson and gold robe, short cape with a feather pattern hanging from the shoulders like folded wings, gold armored bracers, black trousers, red boots with gold toe caps
```
**Chạy ngang:**
```
phoenix leaping run: each stride is a long bound with a long time in the air, both arms spread out and back like wings, chest forward and chin up, cape and ponytail billowing up behind.
1: right foot pushes off, arms sweeping back. 2: long flight, front knee up, arms spread wide like wings. 3: still in the air, body highest. 4: left foot lands, knee bends to absorb. 5-8: the same bound from the left foot.
```
**Chạy xuống / lên:**
```
phoenix leaping run seen from the front (or back): long bounds with a big rise and fall, both arms spread out to the sides like wings, cape and ponytail lifting with each jump. 1-4: push right, rise, top, land left. 5-8: push left, rise, top, land right.
```

## 9. Thiết Kiên — Hậu Thổ Môn (nam, khiên và chuỳ)

Hộ vệ vạm vỡ, chắc chắn. Chạy **như cầm khiên**: hai cánh tay co chặn trước ngực, vai đưa tới, bước ngắn nặng, ít nảy.

**Tạo hình:**
```
stocky broad-shouldered young male guardian, square jaw, short brown hair with a brown cloth headband, earth-brown sleeveless tunic under a bronze chest plate, big round bronze shoulder pads, thick leather belt with a square buckle, brown trousers, heavy dark brown boots
```
**Chạy ngang:**
```
guardian jog: both forearms held up together in front of the chest as if bracing a shield in every frame, shoulders forward, short heavy steps, flat feet, very little bounce, steady and solid.
1: right foot plants flat. 2: weight drops onto the right leg. 3: left foot steps forward. 4: weight shifts, body slightly up. 5-8: the same with the left foot.
```
**Chạy xuống / lên:**
```
guardian jog seen from the front (or back): forearms braced together in front of the chest, wide stance, short heavy steps, the body rocks a little side to side. 1-4: right plant, drop, left step, shift. 5-8: the same with the left foot.
```

## 10. Thạch Lan — Thạch Sơn Phái (nữ, chuỳ đá)

Cô nàng khoẻ như trâu. Chạy **cúi đầu húc tới**: đầu và vai lao trước, hai tay vung rộng ngang người, dậm chân bành bạch.

**Tạo hình:**
```
strong energetic young female brawler, short choppy dark green hair with a gray bandana, freckles, big confident grin, stone-gray sleeveless top with mossy green patches, rope belt tied in a big knot, wide gray trousers rolled up at the knees, big heavy brown boots, stone bead bracelets on both wrists
```
**Chạy ngang:**
```
charging bull run: head down and shoulders forward like ramming, both arms swing wide across and away from the body, heavy stomping steps, the body rocks forward and back, bandana tails flapping.
1: right boot stomps down flat, arms wide. 2: body dips low, head forward. 3: left knee swings up, arms swing across. 4: short airborne moment, body tilted forward. 5-8: the same with the left boot.
```
**Chạy xuống / lên:**
```
charging bull run seen from the front (or back): head down, shoulders forward, arms swinging wide, heavy stomping steps, strong side to side rock. 1-4: stomp right, dip, swing, short air. 5-8: the same with the left foot.
```

---

## Phần tôi làm sau khi có ảnh

- Tách từng khung, đưa về cỡ 72×72 như nhân vật gốc. Đặt chân lên **đường chân xanh** của khuôn, không ép theo nhịp chạy của nhân vật gốc, nên con nào giữ đúng dáng chạy của con đó.
- Gom màu, khoá các chi tiết (mặt, tóc, hoa văn) cho giống nhau giữa các khung, rồi đưa vào game và thêm vào danh sách bấm F2 để đổi nhân vật.
