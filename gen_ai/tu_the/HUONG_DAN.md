# Gen động tác theo bảng tư thế mẫu

## Vì sao làm thế này

Gen từng ảnh rời thì mỗi lần AI vẽ người to nhỏ khác nhau và số khung tuỳ hứng. Bảng tư thế cố định ba thứ:

- **Cỡ người:** mọi bảng dùng cùng lưới ô và cùng đường chân.
- **Số khung:** 8 khung, sắp 2 hàng × 4 ô, như sprite gốc.
- **Chuyển động:** dáng người trong bảng là một hình nhân xám, đã có vung tay, nhún người, bước chân.

AI chỉ cần **"mặc" nhân vật mới lên đúng từng tư thế**. Nhờ vậy các động tác khớp nhau.

**Tự do sáng tạo:**
- Đứng, đi, chạy lấy chuyển động từ nhân vật gốc, vì phần này đã mượt và chuẩn.
- Đòn đánh riêng từng phái (xoay người chém, rút đao lướt, kiếm chỉ...) tôi sẽ dựng **bảng tư thế mới** cho từng đòn. Không bị giới hạn theo nhân vật gốc.

## Cách gen (bản 2: chống "sôi hình")

Bản 1 cho ra đúng cỡ, nhưng AI vẽ lại từng khung như một bức tranh riêng. Tóc, mặt, hoa văn áo đổi liên tục nên khi chạy hình bị nhấp nháy. Bản 2 sửa bằng 3 thay đổi:

- **Ảnh 1 là sprite đã gọt** (`gen_ai/tu_the/kim1_nam_mau.png`: sau / trước / ngang), không dùng ảnh vẽ 3 góc nữa. AI chép thiết kế đơn giản, cố định.
- **Hình nhân sạch hơn:** chỉ còn viền và 2 mảng. Tay chân phía xa sẫm, phía gần sáng.
- **Câu lệnh** yêu cầu rõ: 8 khung là cùng một sprite, chỉ tay chân và độ nghiêng người thay đổi.

1. Tải lên **2 ảnh**:
   - Ảnh 1: `gen_ai/tu_the/kim1_nam_mau.png`
   - Ảnh 2: bảng tư thế, ví dụ `gen_ai/tu_the/chay_ngang.png`
2. Dán câu lệnh dưới đây, thay `{ĐỘNG TÁC}` theo bảng.
3. Gửi kết quả cho tôi. Tôi lưu vào `gen_ai/dau_vao/tt/kim1_nam_tt_<tên bảng>`.

```
Image 1 is the finished game sprite of my character (back, front and side view). Image 2 is a pose sheet of a gray mannequin: 8 animation frames in 2 rows of 4, {ĐỘNG TÁC}. Draw the character of image 1 in every pose of image 2.
CONSISTENCY IS THE TOP PRIORITY: all 8 frames are the same sprite, like a real game animation. The head, hair spikes, face, gold headband, red ribbons, white and gold robe, red sash, dark pants and boots must be identical in every frame, same shapes, same colors, same pattern. Only the arms, legs and body lean change between frames.
Copy each mannequin pose exactly: how far the legs spread, where each arm is, the forward lean of the body. Dark gray limbs are the far side, light gray limbs are the near side. Ignore the mannequin's own hair and clothes, only follow its pose.
Keep exactly the same layout, cell positions, body size and ground line as image 2, one character per cell. Same pixel art style and pixel size as image 1, crisp 1px dark outline, flat cel shading, plain pure white background, no text, no grid lines, no shadow, unarmed.
```

| Bảng | {ĐỘNG TÁC} |
|---|---|
| `di_ngang.png` | walk cycle, side view facing right |
| `di_xuong.png` | walk cycle, front view facing the viewer |
| `di_len.png` | walk cycle, back view facing away from the viewer |
| `chay_ngang.png` | running cycle, side view facing right, body leaning forward, long strides, arms pumping |
| `chay_xuong.png` | running cycle, front view facing the viewer, arms swinging |
| `chay_len.png` | running cycle, back view facing away from the viewer, arms swinging |
| `dung_ngang.png` | idle breathing, side view facing right |
| `dung_xuong.png` | idle breathing, front view facing the viewer |
| `dung_len.png` | idle breathing, back view facing away from the viewer |

**Khi chuyển ảnh về sprite,** tôi dùng đúng lưới của bảng (mỗi ô ứng với 72×72 pixel trong game). Mọi động tác ra cùng một cỡ, không còn tình trạng to nhỏ lệch nhau.

## Đòn đánh (chặng 3)

Bảng đòn đánh nằm trong `gen_ai/tu_the/don/` (do `tools/mau_don.py` dựng).

**Hình nhân lấy từ khung vẽ tay của nhân vật gốc** (khung 40–43 và 33, cùng các mảnh tay và mảnh đao vẽ tay), nên vai, khuỷu, cổ tay và cách cầm đao đều thật. Bản trước dùng tay vẽ bằng code nên trông giả, đã bỏ.

**Nhịp đòn theo bài SLYNYRD Pixelblog 56**, mỗi đòn 4 tư thế (2 hàng × 2 ô):

| Ô | Tư thế | Trong game |
|---|---|---|
| 1 | Lấy đà: đao vung ra sau | giữ khoảng 0,1 giây |
| 2 | Vung | khung nhanh, game vẽ vệt chém hình lưỡi liềm đè lên |
| 3 | Chém tới: đao ở cuối đường chém | giữ khoảng 0,1 giây cho đòn có lực |
| 4 | Thu về thế thủ | 0,05 giây rồi về đứng |

Bảng trước / sau chỉ có 3 tư thế vẽ tay, nên ô 4 lặp lại ô 3. AI sẽ vẽ 2 bản, tôi chọn bản đẹp hơn. Tôi không tự chế thêm tư thế.

**Thanh đao màu xanh lam** chỉ để đánh dấu: AI giữ đúng hình và chỗ cầm, tôi tô lại bằng màu của vũ khí đang trang bị. Nhờ vậy mọi khung có cùng một thanh đao, đổi vũ khí chỉ cần đổi màu.

1. Tải lên **2 ảnh**:
   - Ảnh 1: `gen_ai/tu_the/kim1_nam_mau.png`
   - Ảnh 2: bảng đòn, ví dụ `gen_ai/tu_the/don/chem1_ngang.png`
2. Dán câu lệnh dưới đây, thay `{ĐỘNG TÁC}` theo bảng.
3. Gửi kết quả cho tôi. Tôi lưu vào `gen_ai/dau_vao/don/kim1_nam_don_<tên bảng>`.

```
Image 1 is the finished game sprite of my character (back, front and side view). Image 2 is a pose sheet of a gray mannequin: 4 key frames of a sword attack in 2 rows of 2, {ĐỘNG TÁC}. Draw the character of image 1 in every pose of image 2.
The mannequin holds a saber drawn in flat BLUE. In every frame draw exactly the same blue saber in the character's hand: same shape, same position, same angle, same length, the hand wrapped around the hilt. Keep it flat bright blue with a darker blue outline, no other colors on it. No other weapon, no scabbard, nothing at the hip.
CONSISTENCY IS THE TOP PRIORITY: all 4 frames are the same sprite, like a real game animation. The head, hair spikes, face, gold headband, red ribbons, white and gold robe, red sash, dark pants and boots must be identical in every frame, same shapes, same colors, same pattern. Only the arms, legs, body lean and body turn change between frames.
Copy each mannequin pose exactly: shoulders, elbows and wrists, how far the legs spread, the lean and twist of the body. Dark gray limbs are the far side, light gray limbs are the near side. Ignore the mannequin's own hair and clothes, only follow its pose.
Keep exactly the same layout, cell positions, body size and ground line as image 2, one character per cell. Same pixel art style and pixel size as image 1, crisp 1px dark outline, flat cel shading, plain pure white background, no text, no grid lines, no shadow, no slash trails, no motion blur, no speed lines.
```

| Bảng | {ĐỘNG TÁC} |
|---|---|
| `chem1_ngang.png` | overhead saber chop, side view facing right: saber raised behind the head, swinging forward, cut down to the ground in front, back to guard stance |
| `chem1_xuong.png` | diagonal saber slash, front view facing the viewer: saber raised high on one side, cut down across the body, follow-through low on the other side |
| `chem1_len.png` | rising saber slash, back view facing away from the viewer: saber low on one side, swung up, finishing high over the other shoulder |

**Gen thử trước:** chỉ `chem1_ngang`. Đạt thì gen 2 bảng còn lại, rồi tôi dựng bảng cho các đòn riêng của Thiên Cương Môn theo cùng cách.
