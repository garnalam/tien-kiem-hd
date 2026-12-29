# AI vẽ riêng cho game

21/12/2026. Đã chuẩn bị xong bộ hình để dạy (mục 7), **chưa dạy**. Ý của người dùng: lấy một AI vẽ pixel mở, dạy nó bằng hình của mình, để thành AI chuyên vẽ cho game này.

## 1. Kết luận

- **Kỹ thuật: làm được.** Đã có người làm y như vậy cho nhân vật pixel nhỏ, và hình của mình vừa đúng dạng họ dùng để dạy.
- **Giấy phép: chưa được.** Gần như toàn bộ hình của mình qua PixelLab. Điều khoản của họ cấm dùng hình đó dạy AI khác nếu chưa có đồng ý bằng văn bản.
- **Việc đầu tiên là gửi thư xin phép** (mục 6). Trong lúc chờ, chạy thử quy trình bằng hình được phép.

## 2. Hình nào dùng để dạy được

| Nguồn | Số lượng | Dạy được không |
|---|---|---|
| **Làm qua PixelLab** (nhân vật, đòn đánh, hiệu ứng, bản đồ, UI) | Phần lớn `gen_ai/` (77.000 tệp, kể cả bản nháp) | **Chưa.** [Điều khoản](https://pixellab.ai/termsofservice) mục 1.2 và 3.3: cần PixelLab đồng ý bằng văn bản |
| **`kho/`** | 1.134 tệp | **Không nên.** Hình lấy từ 5 game của người khác |
| **Bản phác ChatGPT** (`gen_ai/dau_vao/`) | 13 tệp | Chưa rõ, và quá ít. [OpenAI](https://openai.com/policies/row-terms-of-use/) cấm dùng hình để làm AI cạnh tranh với họ |
| **Hình bạn tự vẽ, hoặc thuê người vẽ có ghi rõ quyền** | Chưa có | **Được** |
| **Bộ hình mở trên mạng** (CC0) | Có sẵn | **Được**, nhưng không mang phong cách của mình |

## 3. Chọn AI gốc nào

| AI gốc | Giấy phép | Cần máy | Hợp việc gì |
|---|---|---|---|
| **[FLUX.2 klein base 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B)** | Apache 2.0, dùng bán game được | Card 24 GB | **Chọn trước.** Rẻ, dạy nhanh, nhận ảnh mẫu |
| [Qwen-Image-Edit-2511](https://huggingface.co/Qwen/Qwen-Image-Edit-2511) | Apache 2.0 | Khoảng 40 GB, theo [một nhóm đã làm](https://tantk.github.io/spriteforge-pipeline) | Dự phòng, nếu FLUX vẽ các khung không khớp nhau |
| [Wan 2.2](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) | Apache 2.0 | Card 24 GB | Làm video ngắn, để sau |

**Người đi trước gần mình nhất:** [pixel_spritesheet_4walk](https://huggingface.co/svntax-dev/pixel_spritesheet_4walk_small_lora_v1), dạy trên đúng FLUX.2 klein base 4B. Đưa vào một nhân vật, nó vẽ ra bảng 16 khung, bốn hướng. Tác giả tự nhận ba lỗi: tóc và mũ bị cắt, mặt sau lúc đúng lúc sai, và bản rút gọn của FLUX làm hỏng pixel nên phải dùng bản base.

Nhân vật của họ chỉ 32×32 và chủ yếu là đi bộ. Của mình to hơn, cầm vũ khí dài, đòn đánh nhiều khung, nên **khó hơn hẳn**.

## 4. Dạy thế nào

Dạy theo **cặp ảnh**, không chỉ ném một đống hình vào:

```
   ẢNH VÀO                                    ẢNH RA
   nhân vật đứng yên + câu tả chiêu    ──►    bảng 16 khung đòn đánh của nhân vật đó
```

| | Cần | Mình có |
|---|---|---|
| **Dạy phong cách** (ảnh đứng yên) | [15–40 hình](https://huggingface.co/blog/black-forest-labs/flux-2-klein-lora) | Dư |
| **Dạy đòn đánh** (cặp ảnh) | [50–200 cặp](https://huggingface.co/blog/black-forest-labs/flux-2-klein-lora) | Đủ: 319 cặp (211 đòn đánh, 108 đi và chạy) |

Chọn hình **đã duyệt**, không lấy bản nháp. AI học cả lỗi: một hình vũ khí nhấp nháy lọt vào là nó học nhấp nháy.

**Cất riêng hai nhân vật, không cho AI xem.** Dạy xong thì bắt nó vẽ đòn cho hai người đó rồi so với hình thật. Đó là bài thi thật.

## 5. Các bước và chi phí

| Bước | Làm gì | Tiền thuê máy (ước tính) |
|---|---|---|
| **0** | Gửi thư xin phép PixelLab | 0 |
| **1** | Chạy thử cả quy trình bằng hình mở CC0, để biết mọi thứ chạy được | 3–5 đô |
| **2** | *Có phép rồi:* dạy phong cách, vẽ đồ vật và biểu tượng | 3–5 đô |
| **3** | Dạy đòn đánh bằng cặp ảnh, thi bằng hai nhân vật cất riêng | 10–20 đô |
| **4** | Đạt thì dùng hằng ngày. Không đạt thì chỉ dùng cho ảnh đứng yên | 0,89 đô một giờ |

Một lần dạy FLUX klein 4B mất [khoảng một giờ trên RTX 4090](https://huggingface.co/blog/black-forest-labs/flux-2-klein-lora). [RunPod](https://www.runpod.io/pricing) cho thuê card đó 0,89 đô một giờ. Tiền chủ yếu đi vào việc dạy lại và chấm hình.

**Nếu PixelLab không cho:** chỉ còn hình tự vẽ hoặc thuê vẽ. Thuê họa sĩ vẽ khoảng 30 hình theo phong cách game là đủ cho bước 2, chưa đủ cho bước 3.

## 6. Thư xin phép

Gửi tới địa chỉ email ghi trong [điều khoản PixelLab](https://pixellab.ai/termsofservice) (công ty Pixel Heart AB). Bạn đọc, sửa, rồi tự gửi từ email đăng ký PixelLab.

> **Subject:** Permission to fine-tune a private model on my own PixelLab outputs
>
> Hello PixelLab team,
>
> I am an active PixelLab subscriber (Tier 3) and I am making a pixel art game with your tools.
>
> Sections 1.2 and 3.3 of your Terms say that training a model on generated images needs your explicit written permission. I would like to ask for that permission, for this use only:
>
> - Data: images I generated with my own account for my own game.
> - Model: a small LoRA on top of an open-weights model (FLUX.2 klein 4B).
> - Purpose: making more art for the same game, in the same style.
> - It stays private. I will not publish, sell or share the model, and I will not offer it as a service.
>
> Could you tell me whether this is allowed, and under what conditions? If you offer custom style training yourselves, I would be glad to hear about that too.
>
> Thank you,

**Bản tiếng Việt, để bạn biết thư nói gì:** tôi đang trả phí gói Tier 3 và làm game bằng công cụ của các bạn. Tôi xin phép dùng hình do chính tài khoản tôi tạo, để dạy thêm một AI mở, chỉ để vẽ tiếp cho game này. AI đó giữ riêng: không công khai, không bán, không chia sẻ, không mở dịch vụ. Việc này có được không, kèm điều kiện gì? Nếu các bạn có dịch vụ dạy phong cách riêng thì tôi cũng muốn biết.

## 7. Bộ hình để dạy (đã dựng)

Nằm ở `du_lieu_ai/`, 38 MB, chỉ có trên máy này (git và Godot đều bỏ qua). Làm lại từ đầu: `python tools/bo_du_lieu_ai.py`, khoảng 1 phút.

| Phần | Số lượng | Dùng để |
|---|---|---|
| `phong_cach/` | 71 hình có câu tả | Dạy phong cách: vật phẩm, chân dung, ấn hệ, nhân vật đứng |
| `don/`, `don_rong/` | 211 cặp | Dạy J, JJ, JJJ, K |
| `di_chuyen/` | 108 cặp | Dạy đi và chạy |
| `thi/` | 36 cặp, 2 hình | **Cất riêng, không dạy**: giáo nữ và thủy trượng nam |
| `1_phong_cach.yaml`, `2_don_danh.yaml` | 2 tệp | Cấu hình dạy. **Chưa chạy thử trên máy thật** |
| `bang_ke.json` | 355 dòng | Mỗi bảng lấy từ hàng nào, khung nào, để cắt ngược về game |

**Hình đã loại vì hỏng sẵn trong game** (lý do từng cái ghi trong `BO_HANG` và `BO_KHUNG` của `tools/bo_du_lieu_ai.py`):

- Rìu nam: đã sửa trong game ngày 21/12/2026, dùng đủ cả 12 hàng.
- Gậy nam: gậy đứt, mất đầu gậy, hoặc gậy có hai đầu. Bỏ lẻ khung ở 4 hàng.
- Kiếm nam: kiếm cụt, hai kiếm, hoặc kiếm hai đầu, ở JJ ngang và JJJ. Bỏ lẻ khung ở 3 hàng.
- Giáo nam: K nhìn từ sau, 7 trên 15 khung sai cây giáo, bỏ hàng. J nhìn từ trước có một khung giáo hai đầu.
- Rìu nữ: JJJ nhìn từ sau, rìu biến mất 8 khung. Bỏ hàng.
- Kiếm nữ: JJ nhìn từ sau, 4 khung có hai kiếm.
- Côn nữ: JJ ngang, 2 khung côn vụn.
- Đại đao nam: 3 hàng có hiệu ứng quá rộng, không vừa ô. Bỏ hàng.

Các lỗ thủng nhỏ (1–4 điểm) trong thân, có khi trúng ngay mắt, đã được vá trong bản sao này. Hình trong game giữ nguyên. Còn một chỗ chưa sửa: mũi kiếm của kiếm nam ở thế thủ nhìn ngang bị cắt phẳng.

### Khi có phép rồi, chạy thế nào

1. Thuê máy có sẵn ostris/ai-toolkit, card 24 GB. Báo hết bộ nhớ thì đổi sang card 48 GB, đừng hạ `resolution`.
2. Chép cả `du_lieu_ai/` lên `/workspace/`.
3. Chạy lần lượt trong `/app/ai-toolkit`:
   - `python run.py /workspace/du_lieu_ai/1_phong_cach.yaml`
   - `python run.py /workspace/du_lieu_ai/2_don_danh.yaml`
4. Cứ 250 bước nó tự vẽ bài thi. So với hình thật trong `thi/don/ra/`, chọn bản tốt nhất, không cứ phải bản cuối.
5. Tải kết quả trong `/workspace/ket_qua/` về rồi tắt máy thuê.

**Chấm bài thi:** vũ khí còn đủ và đúng cỡ ở mọi khung, người không đổi mặt và áo, chân đứng đúng chỗ, pixel vuông không nhòe.
