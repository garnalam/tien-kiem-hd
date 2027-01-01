# Phôi người: bản chốt 28/12/2026

**Phôi** là thân của một nhân vật, tay không, chưa cầm vũ khí. Dựng phôi một lần, về sau mặc món nào thì hiện món đó. Mọi trang bị trong game phải theo bản này.

## 1. Quy tắc của phôi

1. **Mỗi nhân vật một phôi riêng.** Đủ 20 người, 20 phôi. Không dùng chung thân nam, thân nữ.
2. **Giữ nguyên nhân vật cũ.** Mặt, tóc, dáng người, cách đi đứng và 5 chiêu đều như đang có.
3. **Tay không, lưng không.** Không sót một mẩu vũ khí nào trên phôi.
4. **Đủ hướng, đủ động tác.** Đứng, đi, chạy, mỗi động tác 16 khung, nhìn từ 5 hướng. Ba hướng còn lại là lật ngang.
5. **Đứng đúng một chỗ.** Quay sang hướng nào chân cũng ở giữa ô, trên cùng một mặt đất.
6. **Chạy liền mạch.** Vòng chạy không được lẫn khung đang đứng.
7. **Đúng cỡ trong game.** Cỡ từng người theo bảng `CO_NGUOI`. Ảnh nào có nhiều người cũng phải bày theo cỡ này.
8. **Nét sạch.** Viền gọn, không điểm mờ, không đốm lạ, không bị cắt mép.
9. **Mặt giống hình gốc ở mọi khung.**
10. **Áo quần Á Đông, kín đáo, nghiêm chỉnh.**
11. **Không làm cưỡi ngựa.**

## 2. Quy tắc mặc đồ lên phôi

| Món | Vẽ thế nào | Ai dùng được | Tốn |
|---|---|---|---|
| **Vũ khí** | Một hình duy nhất. Máy đặt lên lưng hoặc xoay theo tay, không bao giờ phình hay co | Người cùng loại vũ khí | Vẽ một lần |
| **Mũ, trâm** | Vẽ một lần đủ 5 hướng, máy đội theo đầu từng khung. Cỡ mũ giữ nguyên, không phóng theo người | Cả 20 người | Khoảng 10 lượt, mũ có lông bay thì 20 |
| **Áo giáp, quần, giày, đai** | Vẽ liền một bộ theo từng động tác của phôi, vì áo phải gập theo người | Riêng từng nhân vật | Đứng, đi, chạy: khoảng 30 lượt một bộ. PixelLab vẽ các dáng khác nhau, máy tự nối các khung còn lại (`tools/giap_ghep.py`). Chiêu thức tính riêng |

- Thứ tự lớp: vũ khí đeo lưng nằm **sau** người khi nhìn từ trước và nhìn ngang, nằm **trước** người khi nhìn từ sau. Mũ luôn trên cùng. Riêng phi tiêu nhìn ngang thì áp ngoài lưng, để thấy trọn chiếc.
- Lên bậc phải **đổi dáng** món đồ, không chỉ đổi màu. Mỗi món 2 màu chính và 1 màu nhấn theo hệ của phái.
- Nam và nữ cùng phái phải khác nhau.
- Vũ khí đeo lưng phải **nguyên cây**: cắt từ hình gốc nhìn từ sau, chỗ bị tóc hay áo che thì nối cho liền. Vũ khí nào đã có hình rời trong game (phi tiêu) thì dùng đúng hình đó. Cấm cắt từ tấm đang chạy trong game, vì ở đó chỉ còn phần lộ ra, ghép lại là vỡ và lấm chấm.
- Người chỉ được dùng màu có trên hình đứng yên của chính họ. Vết lạ như chân xanh, tay cam phải đưa về màu gốc. Chấm sáng lẻ một điểm ở viền cũng phải xóa.
- Cấm cắt mảnh áo cứng dán lên người. Cấm để AI vẽ lại vũ khí ở từng khung.
- Hình mới do AI vẽ. Máy chỉ cắt, đặt, xoay, lật.

## 3. Đã có gì

| Phần | Xong |
|---|---|
| Đứng, đi, chạy tay không | **20 / 20 người** |
| Vũ khí đeo lưng tách thành món riêng | **20 / 20 người** |
| Đánh thường và chiêu K đổi được vũ khí | **18 / 20 người** (trừ hai người dùng cung) |
| 5 chiêu đổi được vũ khí | chưa có ai |

Đánh thường không cần vẽ lại phôi: máy bóc cây cũ khỏi hình đang có, vá chỗ thân bị che rồi đặt cây mới vào tay (`tools/lap_tay.py`, 0 lượt). Năm chiêu có thể làm theo cùng cách. Chi tiết ở `docs/ten_trang_bi.md`.

**Còn một chỗ phải vẽ lại:** giáo nữ nhìn ngang búi tóc, không có chùm lông trắng và tóc dài như bốn hướng kia. Lỗi này có từ hình gốc.

Phôi đứng, đi, chạy đã vào game cùng 120 bộ đồ và 120 vũ khí (29/12/2026).

## 4. Tệp và lệnh

Mọi tệp nằm trong `gen_ai/trang_bi/phoi_chuan/`:

- `<tên>.png`: phôi, 15 hàng x 16 khung, ô 144 x 144, chân ở điểm (72, 104).
- `<tên>_vk.png`: vũ khí đeo lưng nguyên cây, 5 hướng. Hàng trên là khi nằm sau người, hàng dưới là khi nằm trước người; mỗi hướng chỉ dùng một hàng.
- `vu_khi/<tên>_s.png`, `_c.png`, `_w.png`: vũ khí nguyên cây nhìn thẳng, nhìn chéo, nhìn ngang. `vu_khi/dat.json`: mỗi hướng dùng hình nào, đặt ở đâu.
- `<tên>.json`: chỗ đội mũ và chỗ đeo vũ khí ở từng khung, cỡ người, độ dời so với hình trong game.

```
python tools/chot_phoi.py lam     dựng lại cả bộ
python tools/vu_khi_deo.py cat    cắt lại vũ khí nguyên cây từ hình gốc
python tools/chot_phoi.py dat_vk  đặt vũ khí nguyên cây lên lưng, vá khung hỏng, bỏ màu lạ và chấm lẻ
python tools/chot_phoi.py soat    ghép người với vũ khí rồi so với hình trong game
python tools/chot_phoi.py anh     ảnh 20 người
python tools/chot_phoi.py gif     ảnh động 20 người
python tools/chot_phoi.py cham    chấm từng quy tắc bằng máy
```

Thứ tự 15 hàng: đứng, đi, chạy (mỗi động tác lên, xuống, trái), rồi đứng, đi, chạy (mỗi động tác chéo xuống, chéo lên).
