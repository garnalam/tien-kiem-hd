# Biến kim1_nam (nhân vật AI) thành nhân vật chơi được

> **Lối đánh:** kim1 thuộc Thiên Cương Môn: đao pháp nhanh, gọn, chí mạng (xem `docs/ngu_hanh.md` mục 8.1). Các đòn bên dưới viết riêng cho phái này; phái khác có bộ đòn khác.

> **Quy tắc mới:** nhân vật luôn **tay không**. Vũ khí là vật phẩm riêng (xem `gen_ai/vu_khi_can_gen.md`). Khi trang bị, game tự ghép vũ khí vào: đeo sau lưng lúc đi lại, cầm trên tay lúc đánh. Thanh đao đeo hông trong ảnh `kim1_nam` hiện tại tôi sẽ xoá bằng tay, không cần gen lại.

## Game cần những động tác gì

Mỗi động tác cần 3 hướng: **ngang** (lật hình là ra hướng trái), **xuống** (mặt trước), **lên** (sau lưng).

| Động tác | Đã có | Ai làm |
|---|---|---|
| Đứng thở | 3 góc đứng yên | **Tôi tự làm** (nhấp nhô, tóc và vạt áo lay) |
| Đi, chạy | – | **Tôi tự làm được** vì áo dài che gần hết chân. Gen thêm thì đẹp hơn (mục 2) |
| Chém 3 đòn (J-J-J) | – | **Cần gen** tư thế mấu chốt (mục 1) |
| Ra chiêu (K) | – | **Cần gen** |
| Hất tung (J-J-K) | – | **Cần gen** |
| Đâm khi lướt | – | **Cần gen** |
| Trúng đòn, ngã | – | **Cần gen** |
| Lướt (L) | – | **Cần gen** |
| Vệt chém, khung bù giữa, căn thẳng hàng, sửa tay | – | **Tôi làm** |
| Điểm cầm vũ khí (vị trí tay, góc) và điểm đeo sau lưng cho từng khung | – | **Tôi làm** |

## Cách gen để AI giữ đúng nhân vật

- Lần nào cũng tải lên ảnh `gen_ai/dau_vao/kim1_nam.webp` làm tham chiếu.
- Mở đầu câu lệnh bằng đoạn **GỐC** dưới đây, sau đó thêm phần động tác.
- **Đòn chém nên gen KÈM kiếm** (thử lần đầu với tay không thì AI vẽ thành đấm, tay vung quá ngắn). Tôi tách kiếm ra, tiện lấy luôn vị trí tay và góc cầm. Các đòn chém còn lại cũng thay `empty-hand ... motion` bằng `holding a plain simple sword ... sword slash`.
- Nếu đầu nhân vật to ra so với ảnh gốc, thêm: `exactly the same body proportions as the reference, head about one third of the total height`.
- Mỗi lần chỉ xin **1 hàng 3–5 khung**. Xin nhiều quá thì AI dễ vẽ lệch.
- Mỗi câu nên gen 2–3 bản. Lưu hết vào `gen_ai/dau_vao/` theo tên ở cột Tên file (bản thứ hai thêm `_2`, bản thứ ba thêm `_3`). Tôi sẽ chọn khung đẹp nhất trong các bản.

**GỐC:**
```
pixel art sprite sheet of the exact same character as the reference image (same face, spiky black hair, gold headband, white and gold robe, red sash, dark pants), unarmed, no weapon anywhere, same pixel size and proportions in every frame, frames in one row evenly spaced, plain pure white background, no text, no ground shadow,
```

### 1. Bắt buộc (theo thứ tự nên làm)

| Tên file | Phần động tác (ghép sau GỐC) |
|---|---|
| `kim1_nam_nghieng.png` | standing idle, pure side view profile facing right, 1 frame |
| `kim1_nam_chem1_ngang.png` | holding a plain simple sword in the right hand (the sword will be removed later), big horizontal sword slash, side view facing right, 4 frames: sword raised behind the shoulder, swinging forward, arm fully extended at the end of a wide arc, follow-through with the blade pointing back |
| `kim1_nam_chem2_ngang.png` | holding a plain simple saber in the right hand, spinning slash: the body turns a full circle and the saber sweeps horizontally around, side view facing right, 5 frames: turning away, back to the viewer with saber trailing, saber sweeping across the front, arm fully extended, recover facing right |
| `kim1_nam_chem3_ngang.png` | holding a plain simple saber, iaido quick-draw dash slash: crouch with hand on the hilt at the hip, explode forward in a long low dash, one fast horizontal slash while passing, freeze in the finishing pose with the saber held out behind, side view facing right, 5 frames |
| `kim1_nam_chem_xuong.png` | empty-hand slash motion toward the viewer, front view, 4 frames: wind-up, slash, follow-through, recover |
| `kim1_nam_chem_len.png` | empty-hand slash motion away from the viewer, back view, 4 frames: wind-up, slash, follow-through, recover |
| `kim1_nam_chieu.png` | casting a spell: left hand making a sword-finger sign in front of the chest, right hand raised, glowing, front view, 4 frames |
| `kim1_nam_chieu_ngang.png` | same spell casting, side view facing right, 4 frames |
| `kim1_nam_hat.png` | holding a plain simple saber, quick upward flick slash from low to high with one hand, light hop on the toes, side view facing right, 4 frames |
| `kim1_nam_dam.png` | fast forward lunge thrust with an empty gripping hand stretched forward, body leaning forward, side view facing right, 3 frames |
| `kim1_nam_dam_xuong.png` | forward lunge thrust toward the viewer, front view, 3 frames |
| `kim1_nam_dam_len.png` | forward lunge thrust away from the viewer, back view, 3 frames |
| `kim1_nam_trung.png` | getting hit and knocked down, side view facing right, 4 frames: flinch, stagger, kneel, lying on the ground |
| `kim1_nam_luot.png` | quick dash forward, body low and leaning, robe flowing back, side view facing right, 3 frames |
| `kim1_nam_luot_xuong.png` | quick dash toward the viewer, front view, 3 frames |
| `kim1_nam_luot_len.png` | quick dash away from the viewer, back view, 3 frames |

### 2. Nên có (đẹp hơn phần tôi tự dựng)

| Tên file | Phần động tác |
|---|---|
| `kim1_nam_di_ngang.png` | walk cycle, side view facing right, 6 frames |
| `kim1_nam_di_xuong.png` | walk cycle, front view, 6 frames |
| `kim1_nam_di_len.png` | walk cycle, back view, 6 frames |
| `kim1_nam_chay_ngang.png` | running cycle, side view facing right, 6 frames |

## Sau khi có ảnh

Tôi sẽ:
1. Chuyển ảnh thành pixel thật.
2. Lọc khung lệch, căn cho chân đứng cùng một chỗ.
3. Bù khung giữa cho mượt, lật hình cho hướng trái.
4. Đánh dấu điểm cầm và điểm đeo vũ khí cho từng khung. Vệt chém vẽ theo vũ khí đang cầm.
5. Xuất ra đúng bảng động tác game đang dùng.

Hệ chiến đấu (combo, né hoàn hảo, phản công, gồng, hất, đâm) giữ nguyên, chỉ thay hình.
