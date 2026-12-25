# Ngũ Hành Đại Lục — thiết kế thế giới (bản đề xuất, chờ duyệt)

Bố cục theo phác thảo của user (11/12/2026). Hình tổng: `docs/ban_do/the_gioi_de_xuat.png`.

```
            THỦY
     MỘC            HỎA
         TRUNG LẬP
     KIM            THỔ
           HẮC ÁM
```

- **Trung Lập** ở giữa, giáp cả 6 vùng: mọi đường đều đi qua được Trung Châu.
- Vòng ngoài: Kim, Mộc, Thủy, Hỏa, Thổ, Hắc Ám. Nước nào cũng giáp 2 vùng bên cạnh và Trung Lập.
- **Hắc Ám** nằm giữa Kim và Thổ, là vùng khó nhất. Hai nước này canh giữ biên giới với Hắc Ám.

Chủ đề mỗi nước không bó buộc theo nghĩa đen của hệ. Màu chủ đạo của hệ chỉ xuất hiện ở kiến trúc, cờ, đèn và ánh sáng.

## Bản đồ của từng vùng

Mỗi vùng **18–20 bản đồ** (yêu cầu của user, 11/12/2026). Khung mỗi vùng: kinh thành chia **4–7 khu**, **2 trấn/làng**, **6–7 vùng hoang dã** (có quái), **2–3 bí cảnh** (trùm), **3–4 cửa ải** sang nước láng giềng và Trung Châu. Nguồn ghi `game/số` lấy trong `kho/ban_do/`; ghi "PixelLab" là kho không có, phải tạo mới.
Tổng cộng **143 bản đồ**.


Bố cục từng bản đồ: xin PixelLab gợi ý vài phương án (`create_image_pro`, 10 lượt cho 4 phương án), user chọn rồi mới dựng. Ảnh gợi ý lưu ở `gen_ai/ban_do/<vung>/y_tuong/`.

### Trung Lập — Trung Châu (23 bản đồ, vùng trung tâm)

Bố cục theo đúng lục giác thế giới: Trung Châu là lục giác giữa, **6 cạnh giáp 6 nước, mỗi cạnh có đúng một cửa ải**. Kinh thành vuông ở tâm, 4 cổng thành (Thủy môn bắc, Tây môn, Đông môn, Nam môn). Đường từ thành ra mỗi ải đi qua một vùng hoang dã **mang dần sắc thái nước bên kia**: bắc ven sông (Thủy), tây bắc rừng phong (Mộc), đông bắc đồi khô (Hỏa), đông nam ruộng vàng (Thổ), tây nam đồi đá (Kim), nam đất sẫm dần (Hắc Ám). Sông Trung Hà từ Thủy chảy vào ở bắc, vòng phía tây, ra ở tây nam.

Sơ đồ khối: `gen_ai/ban_do/trung_chau/vung/so_do_nhan.png` (`tools/so_do_vung.py`). Bản đồ vùng do PixelLab vẽ: `gen_ai/ban_do/trung_chau/vung/pa_pro.png`.

| # | Bản đồ | Vị trí | Nối với | Nguồn kho |
|---|---|---|---|---|
| 1 | Quảng trường Ngũ Hành | Kinh thành — giữa | Nút trung tâm: Ngũ Hành Điện, Phố Tây, Chợ Đông, Dịch trạm; lối xuống Địa cung | xxlyz3/001; PixelLab |
| 2 | Ngũ Hành Điện: hoàng cung, nơi chọn phái | Kinh thành — bắc | Quảng trường, Hậu uyển, Thiên Cơ Các | xxlyz3/002, 004 |
| 3 | Hậu uyển: vườn thượng uyển, hồ sen | Kinh thành — sau điện | Ngũ Hành Điện; Thủy môn ra Bến đò (bắc) | xxlyz3/050–056 |
| 4 | Thiên Cơ Các: thư lâu, nhận nhiệm vụ | Kinh thành — đông bắc | Ngũ Hành Điện, Chợ Đông | PixelLab |
| 5 | Phố Tây: quán trọ, tiệm rèn, tiệm thuốc | Kinh thành — tây | Quảng trường; Tây môn ra Rừng Phong Đỏ và Thạch Lĩnh | xxlyz3/009, 013 |
| 6 | Chợ Đông: chợ, sạp hàng (đã dựng bản mẫu) | Kinh thành — đông | Quảng trường, Thiên Cơ Các; Đông môn ra Đồi Vọng Nguyệt và Bình An trấn | xxlyz3/001 |
| 7 | Dịch trạm: bến xe ngựa | Kinh thành — nam | Quảng trường; Nam môn ra Hoang Miếu; xe ngựa đi nhanh tới 6 ải | thien-tinh-su/002–004 |
| 8 | Bến đò Trung Hà: làng chài | Trấn — bắc (hướng Thủy) | Hậu uyển, Bờ sông Trung Hà, Ải Thủy | xxlyz2/023–025 |
| 9 | Bình An trấn: làng nông | Trấn — đông nam (hướng Thổ) | Chợ Đông, Ruộng Lúa Vàng | xxlyz3/007–012 |
| 10 | Bờ sông Trung Hà: cầu đá, bãi lau | Hoang dã — bắc/tây | Bến đò, Rừng Phong Đỏ, Thạch Lĩnh (sông chảy bắc → tây nam) | xxlyz3/050–056 |
| 11 | Rừng Phong Đỏ | Hoang dã — tây bắc (hướng Mộc) | Phố Tây, Bờ sông, Ải Mộc | tien-kiem-van-tam/18000000–0e (đổi màu thu) |
| 12 | Đồi Vọng Nguyệt: đồi cỏ khô | Hoang dã — đông bắc (hướng Hỏa) | Chợ Đông, Ải Hỏa | xxlyz2/000–011 (đổi màu khô) |
| 13 | Ruộng Lúa Vàng: ruộng bậc thang | Hoang dã — đông nam (hướng Thổ) | Bình An trấn, Ải Thổ | xxlyz3/029–035 |
| 14 | Thạch Lĩnh: đồi đá xám | Hoang dã — tây nam (hướng Kim) | Phố Tây, Bờ sông, Long Mạch Động, Ải Kim | xxlyz1/036–047 (bỏ tuyết) |
| 15 | Hoang Miếu: miếu cổ, đất sẫm dần | Hoang dã — nam (hướng Hắc Ám) | Dịch trạm, Ải Hắc Ám | tien-kiem-van-tam/1b000000–07 |
| 16 | Địa cung dưới thành: hầm mộ cổ | Bí cảnh (trùm) | Dưới Quảng trường | thien-tinh-su/014–025 (đổi màu) |
| 17 | Long Mạch Động: hang mạch đất | Bí cảnh (trùm) | Trong Thạch Lĩnh | thien-tinh-su/029–037 |
| 18 | Ải Thủy | Cửa ải — cạnh bắc | Bến đò → Vân Thủy Quốc | xxlyz3/007–012 |
| 19 | Ải Mộc | Cửa ải — cạnh tây bắc | Rừng Phong Đỏ → Thanh Lâm Quốc | xxlyz3/007–012 |
| 20 | Ải Hỏa | Cửa ải — cạnh đông bắc | Đồi Vọng Nguyệt → Xích Sa Quốc | xxlyz3/007–012 |
| 21 | Ải Thổ | Cửa ải — cạnh đông nam | Ruộng Lúa Vàng → Hoàng Thổ Quốc | xxlyz3/007–012 |
| 22 | Ải Kim | Cửa ải — cạnh tây nam | Thạch Lĩnh → Bạch Kim Quốc | xxlyz3/007–012 |
| 23 | Ải Hắc Ám (Hắc Quan) | Cửa ải — cạnh nam | Hoang Miếu → Hắc Vực | xxlyz3/007–012 (đổi màu tối) |

### Thủy — Vân Thủy Quốc (20 bản đồ)

Làm lại 20/12/2026 theo truyện vùng Thủy (`vung_thuy.md`) và bối cảnh thế giới của user. Prompt phác thảo và ảnh ref từng map: `gen_ai/ban_do/thuy/PROMPT_MAP_THUY.html` (dữ liệu trong `map_thuy.json`).

Hướng: Mộc ở tây nam, Trung Châu ở nam, Hỏa ở đông nam, bắc là biển. Vân Thủy Cung giữa hồ lớn; Thủy Đô ở bờ đông nam, bến cảng ở chỗ hồ mở ra biển; Vân Đảo ngoài khơi; Long Vương Huyệt ở bắc hồ. Trận lớn: Bến Cảng → Cửa Long Vương Huyệt → Long Vương Huyệt. So với danh sách cũ: thêm Đài Tuyển Người, Xoáy Nước, Cửa Long Vương Huyệt; bỏ Đảo Rùa Cổ và Thủy Cung pha lê (thuộc bản truyện cũ).

| # | Bản đồ | Loại | Cấp | Nối với | Nguồn kho |
|---|---|---|---|---|---|
| 1 | Thủy Đô: Bến Cảng | Kinh thành, chặng 1 trận lớn (Quạt nam) | 1–15 | Đài Tuyển Người (nam), Làng chài Vân Đảo (bắc, đi thuyền), Bãi San Hô (đông), Cửa Long Vương Huyệt (tây, đi thuyền) | tien-kiem-van-tam/1800000f; tien-kiem-van-tam/18000011 |
| 2 | Thủy Đô: Đài Tuyển Người | Kinh thành | 1–5 | Phố Kênh (nam), Bến Cảng (bắc), Vân Thủy Cung (tây, đi thuyền) | xxlyz3/050; xxlyz3/009 |
| 3 | Thủy Đô: Phố Kênh | Kinh thành | 1–15 | Đài Tuyển Người (bắc), Chợ Nổi (tây), Ải Thủy Môn (nam), Cầu Cổng Đông (đông) | tien-kiem-van-tam/18000010; tien-kiem-van-tam/18000013 |
| 4 | Thủy Đô: Chợ Nổi | Kinh thành | 1–15 | Phố Kênh (đông), Liên Hoa Trạch (tây) | tien-kiem-van-tam/18000011; tien-kiem-van-tam/18000015 |
| 5 | Vân Thủy Cung (Bích Thủy Cung) | Nhà phái Trượng | 1–15 | Đài Tuyển Người (đông, đi thuyền), Sương Hồ (bắc, đi thuyền) | xxlyz3/051; xxlyz2/026 |
| 6 | Vân Đảo (Băng Tâm Các) | Nhà phái Quạt | 1–15 | Làng chài Vân Đảo (nam), Xoáy Nước (đông, đi thuyền) | xxlyz2/025; tien-kiem-van-tam/1c000004 |
| 7 | Liên Hoa trấn | Trấn/làng | 5–10 | Liên Hoa Trạch (đông), Thác Ngân Hà (bắc), Bến đò Tây (nam) | xxlyz3/054; xxlyz2/025 |
| 8 | Làng chài Vân Đảo | Trấn/làng | 5–10 | Vân Đảo (bắc), Bến Cảng (nam, đi thuyền) | xxlyz2/024 |
| 9 | Liên Hoa Trạch | Hoang dã | 3–8 | Chợ Nổi (đông), Liên Hoa trấn (tây) | tien-kiem-van-tam/1c000003; tien-kiem-van-tam/1c000006 |
| 10 | Bãi San Hô | Hoang dã | 5–10 | Bến Cảng (tây), Rừng Ngập Mặn (nam) | xxlyz2/023; tien-kiem-van-tam/1c000005 |
| 11 | Rừng Ngập Mặn | Hoang dã (cày cấp lại ở 30–45) | 8–12, 30–45 | Bãi San Hô (bắc), Cầu Cổng Đông (nam) | tien-kiem-van-tam/1c000002; tien-kiem-van-tam/1800000a |
| 12 | Thác Ngân Hà | Hoang dã | 3–8 | Liên Hoa trấn (nam), Sương Hồ (đông) | tien-kiem-van-tam/1c000008; tien-kiem-van-tam/1c000000 |
| 13 | Sương Hồ | Hoang dã | 10–15 | Thác Ngân Hà (tây), Vân Thủy Cung (nam, đi thuyền), Xác Thuyền Ma (bắc), Cửa Long Vương Huyệt (đông, đi thuyền) | tien-kiem-van-tam/1c000007; xxlyz3/053 |
| 14 | Xoáy Nước Vân Đảo | Hoang dã | 8–15 | Vân Đảo (tây, đi thuyền) | xxlyz2/023; tien-kiem-van-tam/1c000005 |
| 15 | Xác Thuyền Ma | Bí cảnh (trùm), cày cấp lại ở 30–45 | 12–15, 30–45 | Sương Hồ (nam) | thien-tinh-su/042; tien-kiem-van-tam/18000014 |
| 16 | Cửa Long Vương Huyệt | Bí cảnh, chặng 2 trận lớn (Trượng nữ) | 13–15 | Bến Cảng (đông, đi thuyền), Sương Hồ (tây, đi thuyền), Long Vương Huyệt (cửa hang, đi xuống) | thien-tinh-su/041 |
| 17 | Long Vương Huyệt | Bí cảnh (trùm), trụ trấn Thủy, chặng 3 và 4 trận lớn (Quạt nữ, Trượng nam) | 13–15 | Cửa Long Vương Huyệt (lên trên) | thien-tinh-su/042; tien-kiem-van-tam/1b000008 |
| 18 | Ải Thủy Môn | Cửa ải sang Trung Châu | 13–15 | Phố Kênh (bắc), Trung Châu: Ải Thủy / Bến đò Trung Hà (nam) | tien-kiem-van-tam/18000010; xxlyz2/052 |
| 19 | Bến đò Tây | Cửa ải sang Mộc | 10–15 | Liên Hoa trấn (bắc), Mộc: Đèo Bắc Lâm (nam) | xxlyz2/025; tien-kiem-van-tam/18000007 |
| 20 | Cầu Cổng Đông | Cửa ải sang Hỏa | 10–15 | Phố Kênh (tây), Rừng Ngập Mặn (bắc), Hỏa: Đèo Bắc (đông) | xxlyz3/050; tien-kiem-van-tam/1800000f |

### Mộc — Thanh Lâm Quốc (20 bản đồ)

Làm lại 19/12/2026 theo truyện vùng Mộc (`vung_moc.md`) và bối cảnh thế giới của user. Prompt phác thảo và ảnh ref từng map: `gen_ai/ban_do/moc/PROMPT_MAP_MOC.html` (dữ liệu trong `map_moc.json`), gói gửi đi: `gen_ai/ban_do/map_vung_moc.zip`.

Hướng: Thủy ở đông bắc, Trung Châu ở đông nam, Kim ở nam. Mẫu Thụ ở giữa rừng; thành Thanh Lâm ở đông; Thụ Ốc và Rừng Tro nằm giữa thành và Mẫu Thụ; Thung Lũng Hoa và Làng Tiều Phu ở nam; rừng trúc, Trúc Hương trấn, Đầm Rêu ở bắc; Thiên Niên Lâm, Vách Dây Leo, Linh Mộc Cấm Địa, Nấm Lâm ở tây. Trận lớn đi qua bốn chặng: Vách Dây Leo → Linh Mộc Cấm Địa → Hang Rễ Cổ → Mẫu Thụ.

| # | Bản đồ | Loại | Cấp | Nối với | Nguồn kho |
|---|---|---|---|---|---|
| 1 | Thanh Lâm thành: Cổng Chính | Kinh thành | 1–5 | Ải Thanh Môn (đông), Đài Tuyển Người (tây), Chợ Thảo Dược (bắc) | tien-kiem-van-tam/1a00000c; tien-kiem-van-tam/1a00000b |
| 2 | Thanh Lâm thành: Đài Tuyển Người | Kinh thành | 1–5 | Cổng Chính (đông), Hoa Viên Cung (bắc), Thụ Ốc (tây), Thung Lũng Hoa (nam) | tien-kiem-van-tam/1a00000d; tien-kiem-van-tam/1a000010 |
| 3 | Thanh Lâm thành: Hoa Viên Cung | Kinh thành | 1–15 | Đài Tuyển Người (nam) | tien-kiem-van-tam/1a00000e; tien-kiem-van-tam/1a00000f |
| 4 | Thanh Lâm thành: Chợ Thảo Dược | Kinh thành | 1–15 | Cổng Chính (nam), Rừng Trúc Xanh (bắc) | tien-kiem-van-tam/18000013; tien-kiem-van-tam/18000012 |
| 5 | Thụ Ốc (Truy Phong Trại) | Nhà phái Cung | 1–10 | Đài Tuyển Người (đông), Rừng Tro (tây) | tien-kiem-van-tam/18000003; tien-kiem-van-tam/1a000002 |
| 6 | Thung Lũng Hoa (Bách Thảo Cốc) | Nhà phái Côn | 1–10 | Đài Tuyển Người (bắc), Làng Tiều Phu (nam) | tien-kiem-van-tam/1a00000a; tien-kiem-van-tam/1a000004 |
| 7 | Trúc Hương trấn | Trấn/làng | 5–10 | Rừng Trúc Xanh (nam), Đầm Rêu (tây), Đèo Bắc Lâm (bắc) | xxlyz2/013; xxlyz2/003 |
| 8 | Làng Tiều Phu | Trấn/làng | 5–10 | Thung Lũng Hoa (bắc), Đèo Nam Lâm (nam) | xxlyz2/012; xxlyz2/005 |
| 9 | Thiên Niên Lâm | Hoang dã | 3–8 | Rừng Tro (đông), Rừng Trúc Xanh (bắc), Vách Dây Leo (tây), Nấm Lâm (nam) | xxlyz2/000; tien-kiem-van-tam/18000004 |
| 10 | Rừng Tro | Hoang dã | 5–12 | Thụ Ốc (đông), Mẫu Thụ (tây, lối vào gốc), Thiên Niên Lâm (bắc) | xxlyz2/002 |
| 11 | Rừng Trúc Xanh | Hoang dã | 3–8 | Chợ Thảo Dược (đông), Trúc Hương trấn (bắc), Thiên Niên Lâm (tây) | xxlyz2/011; tien-kiem-van-tam/18000008 |
| 12 | Vách Dây Leo | Hoang dã, chặng 1 trận lớn (Cung nữ) | 8–15 | Thiên Niên Lâm (đông), Linh Mộc Cấm Địa (tây) | xxlyz2/006; tien-kiem-van-tam/18000006 |
| 13 | Linh Mộc Cấm Địa | Hoang dã, chặng 2 trận lớn (Cung nam) | 10–15 | Vách Dây Leo (đông), Hang Rễ Cổ (cửa hang) | thien-tinh-su/031; thien-tinh-su/034 |
| 14 | Đầm Rêu | Hoang dã (cày cấp lại ở 30–45) | 8–12, 30–45 | Trúc Hương trấn (đông) | tien-kiem-van-tam/1800000a; tien-kiem-van-tam/1800000c |
| 15 | Nấm Lâm | Bí cảnh (cày cấp lại ở 30–45) | 12–15, 30–45 | Thiên Niên Lâm (bắc) | tien-kiem-van-tam/18000005; tien-kiem-van-tam/1a000001 |
| 16 | Hang Rễ Cổ | Bí cảnh (trùm), chặng 3 trận lớn (Côn nữ) | 13–15 | Linh Mộc Cấm Địa (cửa hang), Mẫu Thụ (lên trên) | tien-kiem-van-tam/1b000008; tien-kiem-van-tam/1b00000a |
| 17 | Mẫu Thụ | Bí cảnh (trùm), trụ trấn Mộc, chặng 4 trận lớn (Côn nam) | 13–15 | Hang Rễ Cổ (dưới), Rừng Tro (đông) | tien-kiem-van-tam/1a000005; tien-kiem-van-tam/18000000 |
| 18 | Ải Thanh Môn | Cửa ải sang Trung Châu | 13–15 | Cổng Chính (tây), Trung Châu: Rừng Phong Đỏ / Ải Mộc (đông) | xxlyz2/052 |
| 19 | Đèo Bắc Lâm | Cửa ải sang Thủy | 10–15 | Trúc Hương trấn (nam), Thủy: Bến đò Tây (bắc) | xxlyz2/007; tien-kiem-van-tam/18000007 |
| 20 | Đèo Nam Lâm | Cửa ải sang Kim | 10–15 | Làng Tiều Phu (bắc), Kim: Đèo Tuyết (nam) | xxlyz2/008; xxlyz1/048 |

### Hỏa — Xích Sa Quốc (20 bản đồ, không phải núi lửa)

Làm lại 21/12/2026 theo truyện vùng Hỏa (`vung_hoa.md`) và bối cảnh thế giới của user. Prompt phác thảo và ảnh ref từng map: `gen_ai/ban_do/hoa/PROMPT_MAP_HOA.html` (dữ liệu trong `map_hoa.json`).

Hướng: Thủy ở tây bắc, Trung Châu ở tây nam, Thổ ở nam, bắc và đông là sa mạc hoang. Xích Thành ở giữa; nước từ Thủy vào ở Đèo Bắc, chảy ngầm qua Lục Châu, Ốc Đảo trấn tới giếng trong thành; hai phái ở phía đông, Hỏa Diệm Động nằm giữa đất hai phái. Trận lớn: cả bốn chặng ở Đấu Trường. So với danh sách cũ: Hẻm Xích Nham tách thành Phượng Hoàng Sơn và Biển Lửa, thêm Xích Viêm Giáo; Rừng Xương Rồng đổi thành Rừng Hồ Dương; bỏ Kim Tự Tháp Cát (kiểu Ai Cập, trùng với Lăng Mộ Sa Vương).

| # | Bản đồ | Loại | Cấp | Nối với | Nguồn kho |
|---|---|---|---|---|---|
| 1 | Xích Thành: Đấu Trường | Kinh thành, cả bốn chặng trận lớn | 1–5, 13–15 | Phố Đá Đỏ (nam), Hỏa Vương Cung (bắc) | xxlyz3/009; xxlyz3/040 |
| 2 | Xích Thành: Phố Đá Đỏ | Kinh thành | 1–15 | Đấu Trường (bắc), Chợ Sa Mạc (tây), Phượng Hoàng Sơn (đông), Rừng Hồ Dương (nam) | xxlyz3/013 |
| 3 | Xích Thành: Chợ Sa Mạc | Kinh thành | 1–15 | Phố Đá Đỏ (đông), Hoàng Sa (bắc), Trạm Lạc Đà (tây) | xxlyz3/013; xxlyz3/019 |
| 4 | Hỏa Vương Cung | Kinh thành | 1–15 | Đấu Trường (nam) | xxlyz3/064 |
| 5 | Phượng Hoàng Sơn (Hẻm Xích Nham) | Nhà phái Đao | 1–15 | Phố Đá Đỏ (tây), Biển Lửa (đông) | xxlyz3/049; xxlyz3/047 |
| 6 | Xích Viêm Giáo (Thạch Lâm Đỏ) | Nhà phái Phi tiêu | 1–15 | Thạch Lâm Đỏ (tây), Hỏa Diệm Động (bắc, cửa giấu sau bàn thờ lửa) | xxlyz3/038; xxlyz3/037 |
| 7 | Ốc Đảo trấn | Trấn/làng | 5–10 | Ốc đảo Lục Châu (bắc), Trạm Lạc Đà (nam) | xxlyz3/019 |
| 8 | Trạm Lạc Đà | Trấn/trạm | 5–10 | Chợ Sa Mạc (đông), Ốc Đảo trấn (bắc), Ải Xích Môn (nam) | xxlyz3/016; xxlyz3/018 |
| 9 | Hoàng Sa | Hoang dã | 3–8 | Chợ Sa Mạc (nam), Ốc đảo Lục Châu (tây), Cồn Cát Hát (đông) | xxlyz3/017; xxlyz3/022 |
| 10 | Hẻm Xích Nham: Biển Lửa | Hoang dã | 8–15 | Phượng Hoàng Sơn (tây), Hỏa Diệm Động (nam, chỉ mở theo truyện) | xxlyz3/047; xxlyz3/042 |
| 11 | Thạch Lâm Đỏ | Hoang dã (cày cấp lại ở 30–45) | 8–12, 30–45 | Rừng Hồ Dương (tây), Xích Viêm Giáo (đông) | xxlyz3/046; xxlyz3/044 |
| 12 | Ốc đảo Lục Châu | Hoang dã | 5–10 | Đèo Bắc (bắc), Ốc Đảo trấn (nam), Hoàng Sa (đông) | xxlyz3/014; xxlyz3/019 |
| 13 | Rừng Hồ Dương | Hoang dã | 3–8 | Phố Đá Đỏ (bắc), Thạch Lâm Đỏ (đông), Đèo Nam (nam) | xxlyz3/021; xxlyz3/017 |
| 14 | Cồn Cát Hát | Hoang dã | 8–12 | Hoàng Sa (tây), Phế Tích Cổ Quốc (đông) | xxlyz3/071; xxlyz3/069 |
| 15 | Phế Tích Cổ Quốc | Hoang dã (cày cấp lại ở 30–45) | 10–15, 30–45 | Cồn Cát Hát (tây), Lăng Mộ Sa Vương (cầu thang xuống) | xxlyz3/020; xxlyz3/045 |
| 16 | Lăng Mộ Sa Vương | Bí cảnh (trùm), cày cấp lại ở 30–45 | 12–15, 30–45 | Phế Tích Cổ Quốc (lên trên) | xxlyz1/079; xxlyz3/039 |
| 17 | Hỏa Diệm Động | Bí cảnh (trùm), trụ trấn Hỏa | 13–15 | Biển Lửa (bắc), Xích Viêm Giáo (nam, cửa giấu) | xxlyz1/024; thien-tinh-su/024 |
| 18 | Ải Xích Môn | Cửa ải sang Trung Châu | 13–15 | Trạm Lạc Đà (bắc), Trung Châu: Ải Hỏa (tây nam) | xxlyz3/048; xxlyz3/014 |
| 19 | Đèo Bắc | Cửa ải sang Thủy | 10–15 | Thủy: Cầu Cổng Đông (tây), Ốc đảo Lục Châu (nam) | xxlyz3/043; xxlyz3/041 |
| 20 | Đèo Nam | Cửa ải sang Thổ | 10–15 | Rừng Hồ Dương (bắc), Thổ: Đèo Bắc Sơn (nam) | xxlyz3/041; xxlyz3/045 |

### Kim — Bạch Kim Quốc (20 bản đồ)

Làm lại 19/12/2026 theo truyện vùng Kim (`vung_kim.md`) và bối cảnh thế giới của user. Prompt phác thảo và ảnh ref từng map: `gen_ai/ban_do/kim/PROMPT_MAP_KIM.html` (dữ liệu trong `map_kim.json`).

Hướng: Trung Châu ở đông bắc, Mộc ở bắc, Hắc Vực ở đông nam. Bạch Ngọc thành ở giữa; mỏ và đèo ở bắc; hồ băng và Kiếm Trủng ở tây; Tuyết Lĩnh ở tây nam; Đồng Tuyết và Hẻm Băng Lăng ở nam; Thành Lũy Hắc Biên ở đông nam.

| # | Bản đồ | Loại | Cấp | Nối với | Nguồn kho |
|---|---|---|---|---|---|
| 1 | Bạch Ngọc thành — Đài Tuyển Người: nơi mở đầu, trận lưỡi hái | Kinh thành | 1–5 | Kim Điện, Phố Rèn Kiếm, Chợ Tuyết, cổng nam ra Đồng Tuyết Trắng | xxlyz1/008–009 |
| 2 | Bạch Ngọc thành — Kim Điện: nơi hai đoàn trưởng bàn việc | Kinh thành | 1–15 | Đài Tuyển Người | xxlyz1/005–006 |
| 3 | Bạch Ngọc thành — Phố Rèn Kiếm | Kinh thành | 1–15 | Đài Tuyển Người, Võ Đường, cổng tây ra Băng Hồ | xxlyz1/003, 099 |
| 4 | Bạch Ngọc thành — Chợ Tuyết | Kinh thành | 1–15 | Đài Tuyển Người, cổng bắc ra Làng Thợ Mỏ, cổng đông ra Ải Bạch Môn | xxlyz1/002 |
| 5 | Võ Đường Kiếm Tông: nhà Vạn Kiếm Tông | Kinh thành | 5–10 | Phố Rèn Kiếm | xxlyz1/001, 010; PixelLab |
| 6 | Làng Thợ Mỏ Bạc | Trấn/làng | 5–10 | Chợ Tuyết, Mỏ Sắt Sâu, Đèo Tuyết | xxlyz1/041, 051 (phủ tuyết) |
| 7 | Doanh Trại Thiên Cương Môn: trại lính sau tường thành | Trấn/trại | 5–10 | Thành Lũy Hắc Biên, Tháp Thiết Vệ, Đồng Tuyết Trắng | thien-tinh-su/065; PixelLab |
| 8 | Tuyết Lĩnh: núi tuyết, rừng thông, trạm gác trên đỉnh | Hoang dã | 5–12 | Đồng Tuyết Trắng, Hẻm Băng Lăng | xxlyz1/052, 054 |
| 9 | Băng Hồ: hồ băng, trận lớn của Kiếm nữ | Hoang dã | 8–15 | Phố Rèn Kiếm, Băng Tinh Động, Chiến Trường Cổ | xxlyz1/049, 056 |
| 10 | Hẻm Băng Lăng: hẻm băng hẹp, trận lớn của Thương nữ | Hoang dã | 10–15 | Tuyết Lĩnh, cổng sau Thành Lũy | thien-tinh-su/062; xxlyz1/050 |
| 11 | Đồng Tuyết Trắng | Hoang dã | 3–8 | Bạch Ngọc (cổng nam), Tuyết Lĩnh, Doanh Trại | thien-tinh-su/058; xxlyz1/048 |
| 12 | Chiến Trường Cổ: kiếm cắm đầy đồng, khe nứt quỷ nhỏ | Hoang dã | 10–15, 30–45 | Băng Hồ, Kiếm Trủng — Chân Núi | thien-tinh-su/060; PixelLab |
| 13 | Kiếm Trủng — Chân Núi: nhà người trông coi, bóng kiếm vàng | Hoang dã | 10–15 | Chiến Trường Cổ, Kiếm Trủng — Đỉnh | thien-tinh-su/053; xxlyz1/007 |
| 14 | Kiếm Trủng — Đảo Đá Cao Nhất: trụ trấn Kim, trận lớn của Kiếm nam | Bí cảnh (trùm) | 13–15 | Kiếm Trủng — Chân Núi | thien-tinh-su/054–055 |
| 15 | Tháp Thiết Vệ: tháp tập trận của Thiên Cương Môn | Bí cảnh (tháp nhiều tầng) | 5–15 | Doanh Trại | xxlyz1/073; PixelLab |
| 16 | Mỏ Sắt Sâu: khe nứt trong lòng mỏ | Bí cảnh (trùm) | 8–12, 30–45 | Làng Thợ Mỏ Bạc | xxlyz1/039, 074 |
| 17 | Băng Tinh Động: hang gấu tuyết | Bí cảnh (trùm) | 12–15, 30–45 | Băng Hồ | thien-tinh-su/044 (đổi màu băng) |
| 18 | Thành Lũy Hắc Biên: tường thành, trận lớn của Thương nam | Cửa ải | 10–15 | Doanh Trại, Hẻm Băng Lăng → Hắc Vực (Cầu Vong Hồn) | xxlyz1/007, 076 |
| 19 | Ải Bạch Môn: sang Trung Châu | Cửa ải | 13–15 | Chợ Tuyết → Trung Châu (Ải Kim) | xxlyz1/005; xxlyz3/007–012 (phủ tuyết) |
| 20 | Đèo Tuyết: sang Mộc | Cửa ải | 10–15 | Làng Thợ Mỏ Bạc → Mộc (Đèo Nam Lâm) | xxlyz1/053, 057 |

### Thổ — Hoàng Thổ Quốc (20 bản đồ)

Làm lại 22/12/2026 theo truyện vùng Thổ (`vung_tho.md`) và bối cảnh thế giới của user. Prompt phác thảo và ảnh ref từng map: `gen_ai/ban_do/tho/PROMPT_MAP_THO.html` (dữ liệu trong `map_tho.json`).

Hướng: Hỏa ở bắc, Trung Châu ở tây bắc, Hắc Vực ở tây nam. Sơn thành ở giữa; Trường Thành Nam chạy dọc cạnh tây nam và cạnh nam, đầu tây nối sang tường của Kim; nhà phái Rìu ở chân tường, nhà phái Đàn trên cao nguyên phía đông, cách nhau Hẻm Hoàng Thạch; Lăng Đất Nung trong núi phía nam. Trận lớn: ngày một, ba, bảy ở Cổng Chính, ngày năm ở Lăng Đất Nung. So với danh sách cũ: thêm Đài Tuyển Người, Thạch Sơn Phái, Đoạn Tường Phía Tây; Cổng Đá gộp vào Phố Bậc Thang; bỏ Thạch Quặng (trùng Mỏ Sắt Sâu của Kim).

| # | Bản đồ | Loại | Cấp | Nối với | Nguồn kho |
|---|---|---|---|---|---|
| 1 | Trường Thành Nam: Đài Tuyển Người | Khu chân tường, nơi mở đầu | 1–5 | Phố Bậc Thang (bắc), Thạch Sơn Phái (đông), Cổng Chính (nam), Đoạn Tường Phía Tây (tây, lên mặt tường) | xxlyz3/009; tien-kiem-van-tam/1b000011 |
| 2 | Thạch Sơn Phái (Trường Thành Nam) | Nhà phái Rìu | 1–15 | Đài Tuyển Người (tây), Rừng Thông Núi (bắc), Hẻm Hoàng Thạch (đông) | xxlyz1/036; tien-kiem-van-tam/1b000011 |
| 3 | Cao Nguyên Gió (Thiên Âm Môn) | Nhà phái Đàn | 1–15 | Đồng Cỏ Chăn Thả (tây), Hẻm Hoàng Thạch (nam) | tien-kiem-van-tam/1b000002; xxlyz1/047 |
| 4 | Sơn thành: Phố Bậc Thang | Kinh thành | 1–15 | Hoàng Thổ Cung (bắc), Chợ Gốm (đông), Làng Nông Trại (tây), Đài Tuyển Người (nam, qua Cổng Đá) | thien-tinh-su/000; xxlyz3/013 |
| 5 | Sơn thành: Chợ Gốm | Kinh thành | 1–15 | Phố Bậc Thang (tây), Làng Thợ Gốm (đông) | xxlyz3/013 |
| 6 | Hoàng Thổ Cung | Kinh thành | 1–15 | Phố Bậc Thang (nam) | tien-kiem-van-tam/1b00000e; thien-tinh-su/004 |
| 7 | Làng Nông Trại | Trấn/làng | 5–10 | Đồi Bậc Thang (bắc), Ải Hoàng Môn (tây), Phố Bậc Thang (đông), Đoạn Tường Phía Tây (nam) | xxlyz3/031; xxlyz3/030 |
| 8 | Làng Thợ Gốm | Trấn/làng | 5–10 | Chợ Gốm (tây), Thác Đá (bắc), Rừng Thông Núi (nam) | xxlyz1/042; xxlyz3/033 |
| 9 | Đồi Bậc Thang | Hoang dã | 3–8 | Đèo Bắc Sơn (bắc), Đồng Cỏ Chăn Thả (đông), Làng Nông Trại (nam) | thien-tinh-su/008; xxlyz3/062 |
| 10 | Đồng Cỏ Chăn Thả | Hoang dã | 3–8 | Đồi Bậc Thang (tây), Cao Nguyên Gió (đông), Thác Đá (nam) | thien-tinh-su/006; xxlyz3/060 |
| 11 | Hẻm Hoàng Thạch | Hoang dã | 8–13 | Thạch Sơn Phái (tây), Cao Nguyên Gió (bắc) | xxlyz1/043; xxlyz3/042 |
| 12 | Rừng Thông Núi | Hoang dã | 8–12 | Làng Thợ Gốm (bắc), Sơn Tự (đông, đường vòng lên núi), Thạch Sơn Phái (nam), Lăng Đất Nung (cửa đá trong vách núi) | xxlyz1/054; xxlyz2/006 |
| 13 | Thác Đá | Hoang dã | 5–10 | Đồng Cỏ Chăn Thả (bắc), Sơn Tự (đông), Làng Thợ Gốm (nam), Động Thạch Nhũ (cửa hang sau màn nước) | xxlyz2/005; xxlyz1/050 |
| 14 | Sơn Tự | Hoang dã, chỗ yên tĩnh | 8–12 | Thác Đá (tây), Rừng Thông Núi (nam) | tien-kiem-van-tam/1b00000f; tien-kiem-van-tam/1b000003 |
| 15 | Đoạn Tường Phía Tây | Hoang dã (cày cấp lại ở 30–45) | 10–15, 30–45 | Làng Nông Trại (bắc), Đài Tuyển Người (đông, theo mặt tường) | thien-tinh-su/001; xxlyz1/038 |
| 16 | Động Thạch Nhũ | Bí cảnh (trùm), cày cấp lại ở 30–45 | 10–13, 30–45 | Thác Đá (lối ra sau màn nước) | xxlyz1/045; xxlyz1/079 |
| 17 | Lăng Đất Nung | Bí cảnh (trùm), trụ trấn Thổ, chặng ngày năm của trận lớn | 13–15 | Rừng Thông Núi (lên trên, cửa đá) | tien-kiem-van-tam/1b000006; xxlyz1/041 |
| 18 | Ải Hoàng Môn | Cửa ải sang Trung Châu | 13–15 | Trung Châu: Ải Thổ (tây), Làng Nông Trại (đông) | thien-tinh-su/003; xxlyz3/048 |
| 19 | Đèo Bắc Sơn | Cửa ải sang Hỏa | 10–15 | Hỏa: Đèo Nam (bắc), Đồi Bậc Thang (nam) | xxlyz3/043; xxlyz1/036 |
| 20 | Trường Thành Nam: Cổng Chính | Cửa ải sang Hắc Vực, chặng ngày một, ba và bảy của trận lớn | 13–15 | Đài Tuyển Người (bắc), Hắc Vực: Hẻm Hắc Môn (nam, chỉ mở về sau) | thien-tinh-su/000; xxlyz3/048 |

### Hắc Ám — Hắc Vực (20 bản đồ, vùng khó nhất)

Làm lại 22/12/2026 theo bối cảnh thế giới của user (`boi_canh_the_gioi.md`, mục 4); Hắc Vực chưa có file truyện riêng. Prompt phác thảo và ảnh ref từng map: `gen_ai/ban_do/hac_vuc/PROMPT_MAP_HAC_VUC.html` (dữ liệu trong `map_hac_vuc.json`).

Hướng: Trung Châu ở bắc, Kim ở tây bắc, Thổ ở đông bắc, phía nam là Vô Đáy Uyên. Ba đường vào đi qua Đầm Độc, Hắc Lâm, Núi Tro rồi gặp nhau ở Trại Lưu Đày. Ma Cung tựa vách núi đen giữa vùng, quay mặt về nam, vào từ Cổng Đổ. So với danh sách cũ: thêm Trại Bệnh và Luyện Huyết Đường; cửa sang Trung Châu đổi tên Hắc Quan thành Cổ Đạo Hắc Quan vì Hắc Quan là map của Trung Châu.

| # | Bản đồ | Loại | Cấp | Nối với | Nguồn kho |
|---|---|---|---|---|---|
| 1 | Phế Thành: Cổng Đổ | Ma thành, cổng ngoài | 52–54 | Phố Ma (bắc, qua cổng), Trại Bệnh (tây), Vô Đáy Uyên (nam) | xxlyz3/049; tien-kiem-van-tam/1b000008 |
| 2 | Phế Thành: Phố Ma | Ma thành, phố chính | 54–56 | Cổng Đổ (nam), Tế Đàn (bắc), Luyện Huyết Đường (đông), Hầm Ngục Ma (tây, bậc xuống hầm) | xxlyz2/019; xxlyz1/073 |
| 3 | Phế Thành: Tế Đàn | Ma thành, nơi làm phép gọi quỷ | 56–58 | Phố Ma (nam), Ma Cung: Tiền Điện (bắc) | tien-kiem-van-tam/1b00000b; tien-kiem-van-tam/1b00000c |
| 4 | Ma Cung: Tiền Điện | Nhà của Ma Vương, sân trước | 57–59 | Tế Đàn (nam), Ngai Ma Vương (bắc, qua cửa điện), Hầm Ngục Ma (góc tây nam, bậc kín) | xxlyz2/018; xxlyz3/040 |
| 5 | Cánh Đồng Huyết Hoa | Nhà của Huyền Nguyệt Giáo | 50–60 | Trại Bệnh (đông), Vô Đáy Uyên (nam, lối kín) | xxlyz2/017; xxlyz2/021 |
| 6 | Trại Lưu Đày | Trấn, chỗ nghỉ chính của vùng | 45–60 | Hắc Lâm (bắc), Đầm Độc (tây), Núi Tro (đông) | xxlyz3/012; xxlyz3/007 |
| 7 | Làng Bỏ Hoang | Trấn/làng | 47–50 | Đầm Độc (bắc), Trại Bệnh (nam) | xxlyz3/041; xxlyz2/015 |
| 8 | Trại Bệnh | Trấn, nhà thương của Ôn Hành | 48–60 | Làng Bỏ Hoang (bắc), Cánh Đồng Huyết Hoa (tây), Cổng Đổ (đông) | xxlyz3/009; xxlyz3/008 |
| 9 | Hắc Lâm | Hoang dã | 45–48 | Cổ Đạo Hắc Quan (bắc), Trại Lưu Đày (nam) | xxlyz2/014; xxlyz2/022 |
| 10 | Đầm Độc | Hoang dã | 46–49 | Cầu Vong Hồn (tây), Trại Lưu Đày (đông), Làng Bỏ Hoang (nam) | xxlyz2/024; xxlyz1/038 |
| 11 | Núi Tro | Hoang dã | 47–50 | Hẻm Hắc Môn (bắc), Trại Lưu Đày (tây), Bãi Xương (nam) | xxlyz1/036; xxlyz1/039 |
| 12 | Bãi Xương | Hoang dã | 50–53 | Núi Tro (bắc), Huyết Trì (tây, dốc xuống), Vô Đáy Uyên (nam) | xxlyz3/045; thien-tinh-su/052 |
| 13 | Vô Đáy Uyên | Hoang dã | 52–55 | Cánh Đồng Huyết Hoa (tây bắc, lối kín), Cổng Đổ (bắc), Bãi Xương (đông bắc) | tien-kiem-van-tam/1b00000a; thien-tinh-su/051 |
| 14 | Luyện Huyết Đường | Bí cảnh (trùm) | 54–56 | Phố Ma (tây), Huyết Trì (đông) | xxlyz1/074; xxlyz3/037 |
| 15 | Huyết Trì | Bí cảnh (trùm) | 53–55 | Bãi Xương (đông, dốc lên), Luyện Huyết Đường (tây, theo rãnh nước) | thien-tinh-su/024; thien-tinh-su/019 |
| 16 | Hầm Ngục Ma | Bí cảnh (trùm) | 55–57 | Phố Ma (đông, bậc lên phố), Ma Cung: Tiền Điện (bắc, bậc kín) | xxlyz2/028; xxlyz2/031 |
| 17 | Ma Cung: Ngai Ma Vương | Bí cảnh, trùm cuối | 58–60 | Ma Cung: Tiền Điện (nam) | tien-kiem-van-tam/1b000013; xxlyz1/080 |
| 18 | Cầu Vong Hồn | Cửa ải sang Kim | 45–47 | Kim: Thành Lũy Hắc Biên (tây), Đầm Độc (đông) | thien-tinh-su/044; thien-tinh-su/054 |
| 19 | Hẻm Hắc Môn | Cửa ải sang Thổ | 45–47 | Thổ: Trường Thành Nam, Cổng Chính (bắc), Núi Tro (nam) | xxlyz3/044; xxlyz1/077 |
| 20 | Cổ Đạo Hắc Quan | Cửa ải sang Trung Châu | 45–46 | Trung Châu: Hắc Quan (bắc), Hắc Lâm (nam) | xxlyz1/040; xxlyz2/020 |

## Cách dựng 2.5D từ bản đồ kho

Cảnh hiện tại (`main.tscn`) gồm 3 lớp: mặt đất là một ảnh pixel phẳng (`MatDat`, 24 px = 1 đơn vị), nhà cửa và cây là mô hình 3D thật phủ pixel (`tools/mo_hinh.py`), nhân vật là sprite. Mỗi bản đồ mới dựng theo đúng cách đó:

1. **Chuẩn hóa ảnh kho.** 5 game có cỡ ô gạch và bảng màu khác nhau. Đưa về cùng một tỉ lệ (24 px = 1 đơn vị, khớp nhân vật), rồi tách ảnh thành 3 lớp:
   - mặt đất phẳng: cỏ, nước, cát, sân gạch
   - vách và bậc cao
   - đồ vật đứng: nhà, cây, đá
2. **Biến đổi thành bản của mình bằng PixelLab.**
   - Mặt đất: dùng ảnh kho làm ảnh khởi đầu cho `create_image_pixflux`, rồi vẽ lại theo một bảng màu chung của game, để 5 nguồn trông như cùng một game.
   - Thiếu loại nền nào thì dùng `create_topdown_tileset`.
   - Nước, dung nham chuyển động bằng shader, như hoa bay hiện có.
3. **Dựng khối 3D.** Vách và bậc cao thành bậc 3D thật (theo cách `tools/tao_khoi.py`). Nhà và cây thay bằng mô hình 3D phủ pixel. Hình phủ lấy từ vật thể kho (`kho/hinh/tkvt_*`); loại kho không có thì PixelLab làm (`create_map_object`, `create_1_direction_object`).
4. **Ánh sáng và không khí theo vùng.**
   - Thủy: sương, phản chiếu.
   - Hỏa: nắng gắt, bụi cát.
   - Kim: tuyết rơi.
   - Mộc: lá bay.
   - Thổ: nắng chiều.
   - Hắc Ám: tối, hạt tím.
5. **Cổng chuyển bản đồ** ở mép mỗi bản đồ, nối theo bảng trên.

Bản đồ mẫu đầu tiên: Trung Châu — Chợ Đông (`canh/trung_chau/trung_chau.tscn`). Quy tắc rút ra: đồ cao (tường, cổng, nhà lớn) đặt phía bắc, vì camera nhìn từ phía nam.
