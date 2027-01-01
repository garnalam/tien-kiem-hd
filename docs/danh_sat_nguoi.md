# Vùng chính của chiêu rơi đúng con quái đang nhắm

Có con quái đang nhắm (vòng vàng dưới chân) thì tâm chiêu, cả hình lẫn chỗ tính sát thương, rơi vào nó, đứng gần hay xa cũng vậy. Vùng chiêu giữ nguyên to nhỏ. Không nhắm con nào thì chiêu rơi cách người như ảnh động duyệt.

- Chiêu phát lại theo số liệu khung hình (côn, trượng): khai `_dat_tam(hu, i, ...)` trong `_vao`, `i` là đòn chính trong bảng `DON` (`chien_dau/chieu_giao.gd`).
- Đao, rìu nam: `_nham`, `_toi_ra` trong `chien_dau/chieu_dao_chung.gd`. Kiếm, giáo nam: `_tinh_dich`, `_doi` trong `chieu_vai_chung.gd`. Rìu nữ: `_tinh_dich`, `_doi_o`.
- Cung, giáo nữ, đàn: tính `xa` từ chỗ con quái, tới lúc ra tay thì `_nham_lai()` một lần nữa.
- Quạt, phi tiêu nam: `_nham...`, `_giua_bay` ưu tiên con đang nhắm. Đòn J J J và K: trong `nhan_vat/nhan_vat.gd`.
- `gan_sat` (tính trúng ảo cho quái đứng gần) nay chỉ còn ở chiêu 2 côn nam.
- Phi tiêu nữ: xem mục riêng bên dưới.

Vẫn nổ quanh người, không dời: chiêu 1 côn nam, chiêu 4 trượng nam, chiêu 3 trượng nữ, chiêu 1 quạt nam, chiêu 3 đại đao nam, chiêu 3 đàn nam, chiêu 2 và 5 đàn nữ, chiêu 2 rìu nữ.
Ba chiêu bổ trợ không gây sát thương: Niết Bàn, Thiên Địa Quy Nhất, Vũ Y Nước.

Chiêu 3 trượng nam (Bọt Khí Đáy Hồ): quái trúng bọt thì bị nhốt giữa bọt, nổi theo bọt, bọt vỡ thì bị hất vọt lên (`_bot_nhot`, `_bot_vo` trong `chieu_truong_nam.gd`, `tung_len` trong `quai.gd`). Con quá to (`nang`) chỉ bị giữ chân. Thử: `tools/_thu_bot_nhot.gd`.

## Phi tiêu nữ: quái thật đóng vai quái trong ảnh động

Ảnh động duyệt của năm chiêu vẽ cho một bầy năm con đứng ở chỗ định sẵn (vết cắt, tóe lửa, lưỡi thủy tinh nằm ngay trên từng con). `tools/gan_tieu_nu.py` dò xem hình nào, đòn nào thuộc con thứ mấy, ghi ra `chien_dau/tieu_nu_gan.gd`. Trong game `_giao_vai` (`chieu_tieu_nu.gd`) giao các vai đó cho con đang nhắm và quái trong vòng 4,5 m quanh nó; một mình thì nhận hết các vai, từ vai thứ hai trở đi sát thương còn 35%.

- Chiêu 1, 2, 4: quái bị khựng từ nhát đầu tới nhát cuối. Chiêu 2 cô chạy vòng quanh con quái, chiêu 4 múa xuyên qua nó.
- Chiêu 3: thành mọc sau lưng quái, quái bị hút vào cổng, nhỏ dần rồi khuất (`_hut_thanh`, `thu` trong `quai.gd`), thành sụp thì văng ra chỗ cũ. Con quá to (`nang`) chỉ bị giữ chân.
- Chiêu 5: trúng mọi con trong 3,4 m quanh cô và quanh con đang nhắm.
- Không có quái thì phát lại y ảnh động. Thử: `tools/_thu_tieu_nu_vai.gd -- <chiêu 1-5>`.

Đo và chụp lại một nhân vật:

    godot --headless --fixed-fps 60 --path . -s res://tools/_thu_tam_chieu.gd -- moc_cung
    godot --headless --fixed-fps 60 --path . -s res://tools/_thu_sat_nguoi.gd -- moc_cung
