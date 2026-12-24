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
Tổng cộng **136 bản đồ**.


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

### Thủy — Vân Thủy Quốc (19 bản đồ)
| # | Bản đồ | Loại | Nguồn kho |
|---|---|---|---|
| 1 | Thủy Đô — Bến Cảng | Kinh thành | tien-kiem-van-tam/1800000f–13 |
| 2 | Thủy Đô — Phố Kênh: cầu đá, thuyền | Kinh thành | tien-kiem-van-tam/1800000f–13 |
| 3 | Thủy Đô — Chợ Nổi | Kinh thành | PixelLab |
| 4 | Vân Thủy Cung: hoàng cung trên hồ | Kinh thành | tien-kiem-van-tam/1a00000b–10 (đổi màu lam) |
| 5 | Liên Hoa trấn: làng nhà sàn | Trấn/làng | xxlyz3/050–056 |
| 6 | Làng chài Vân Đảo | Trấn/làng | xxlyz2/023–025 |
| 7 | Liên Hoa Trạch: hồ sen, cầu ván | Hoang dã | xxlyz3/050–056 |
| 8 | Vân Đảo: quần đảo, bãi cát | Hoang dã | tien-kiem-van-tam/1c000000–09; xxlyz2/039–040 |
| 9 | Bãi San Hô | Hoang dã | tien-kiem-van-tam/1c000000–09 |
| 10 | Thác Ngân Hà | Hoang dã | xxlyz2/000–011 |
| 11 | Rừng Ngập Mặn | Hoang dã | PixelLab |
| 12 | Sương Hồ: hồ sương mù | Hoang dã | thien-tinh-su/058–069 (bỏ băng) |
| 13 | Đảo Rùa Cổ | Hoang dã | PixelLab |
| 14 | Thủy Cung: hang pha lê dưới nước | Bí cảnh (trùm) | thien-tinh-su/038–042 |
| 15 | Xác Thuyền Ma: tàu đắm | Bí cảnh (trùm) | PixelLab |
| 16 | Long Vương Huyệt | Bí cảnh (trùm) | thien-tinh-su/038–042 |
| 17 | Ải Thủy Môn: sang Trung Châu | Cửa ải | xxlyz3/007–012 |
| 18 | Bến đò Tây: sang Mộc | Cửa ải | xxlyz2/023–025 |
| 19 | Cầu Cổng Đông: sang Hỏa | Cửa ải | PixelLab |

### Mộc — Thanh Lâm Quốc (19 bản đồ)
| # | Bản đồ | Loại | Nguồn kho |
|---|---|---|---|
| 1 | Thanh Lâm thành — Hoa Viên Cung | Kinh thành | tien-kiem-van-tam/1a00000b–10 |
| 2 | Thanh Lâm thành — Phố Cây Cổ Thụ | Kinh thành | tien-kiem-van-tam/1a00000b–10 |
| 3 | Thanh Lâm thành — Chợ Thảo Dược | Kinh thành | PixelLab |
| 4 | Thụ Ốc: nhà trên cây | Kinh thành | PixelLab |
| 5 | Trúc Hương trấn | Trấn/làng | xxlyz2/003, 012–013, 041, 052 |
| 6 | Làng Tiều Phu | Trấn/làng | xxlyz2/000–011 |
| 7 | Thiên Niên Lâm: rừng già, suối | Hoang dã | xxlyz2/000–011; tien-kiem-van-tam/18000000–0e |
| 8 | Rừng Trúc Xanh | Hoang dã | xxlyz2/003, 012–013 |
| 9 | Thung Lũng Hoa | Hoang dã | tien-kiem-van-tam/1a00000b–10 |
| 10 | Nấm Lâm: rừng nấm khổng lồ | Hoang dã | PixelLab |
| 11 | Đầm Rêu | Hoang dã | tien-kiem-van-tam/1b000008–0c (đổi màu xanh) |
| 12 | Vách Dây Leo | Hoang dã | xxlyz3/036–049 (phủ cây) |
| 13 | Suối Linh Tuyền | Hoang dã | xxlyz2/000–011 |
| 14 | Linh Mộc Cấm Địa: rừng phát sáng bên vực | Bí cảnh (trùm) | thien-tinh-su/029–037 |
| 15 | Mẫu Thụ: gốc cây thần | Bí cảnh (trùm) | PixelLab |
| 16 | Hang Rễ Cổ | Bí cảnh (trùm) | xxlyz1/036–047 (phủ rễ) |
| 17 | Ải Thanh Môn: sang Trung Châu | Cửa ải | xxlyz3/007–012 |
| 18 | Đèo Bắc Lâm: sang Thủy | Cửa ải | xxlyz2/000–011 |
| 19 | Đèo Nam Lâm: sang Kim | Cửa ải | xxlyz1/048–059 |

### Hỏa — Xích Sa Quốc (19 bản đồ, không phải núi lửa)
| # | Bản đồ | Loại | Nguồn kho |
|---|---|---|---|
| 1 | Xích Thành — Chợ Sa Mạc | Kinh thành | xxlyz3/023–028 |
| 2 | Xích Thành — Phố Đá Đỏ | Kinh thành | xxlyz3/062–065 |
| 3 | Xích Thành — Đấu Trường | Kinh thành | PixelLab |
| 4 | Hỏa Vương Cung | Kinh thành | xxlyz3/023–028; PixelLab |
| 5 | Ốc Đảo trấn | Trấn/làng | PixelLab |
| 6 | Trạm Lạc Đà | Trấn/làng | xxlyz3/015–022 |
| 7 | Hoàng Sa: sa mạc cát vàng | Hoang dã | xxlyz3/015–022, 069–071 |
| 8 | Hẻm Xích Nham: hẻm núi, vách đá | Hoang dã | xxlyz3/036–049 |
| 9 | Ốc đảo Lục Châu | Hoang dã | PixelLab |
| 10 | Rừng Xương Rồng | Hoang dã | xxlyz3/015–022 |
| 11 | Cồn Cát Hát | Hoang dã | xxlyz3/069–071 |
| 12 | Thạch Lâm Đỏ: rừng cột đá | Hoang dã | xxlyz3/036–049 |
| 13 | Phế Tích Cổ Quốc | Hoang dã | xxlyz1/072–080 (đổi màu cát) |
| 14 | Hỏa Diệm Động: dung nham dưới lòng đất | Bí cảnh (trùm) | xxlyz1/020–035; thien-tinh-su/014–025 |
| 15 | Kim Tự Tháp Cát | Bí cảnh (trùm) | PixelLab |
| 16 | Lăng Mộ Sa Vương | Bí cảnh (trùm) | thien-tinh-su/014–025 |
| 17 | Ải Xích Môn: sang Trung Châu | Cửa ải | xxlyz3/007–012 |
| 18 | Đèo Bắc: sang Thủy | Cửa ải | xxlyz3/036–049 |
| 19 | Đèo Nam: sang Thổ | Cửa ải | xxlyz3/036–049 |

### Kim — Bạch Kim Quốc (19 bản đồ)
| # | Bản đồ | Loại | Nguồn kho |
|---|---|---|---|
| 1 | Bạch Ngọc thành — Cung Điện | Kinh thành | xxlyz1/000–010, 099 |
| 2 | Bạch Ngọc thành — Phố Rèn Kiếm | Kinh thành | xxlyz1/000–010 |
| 3 | Bạch Ngọc thành — Chợ Tuyết | Kinh thành | xxlyz1/000–010 |
| 4 | Võ Đường Kiếm Tông | Kinh thành | PixelLab |
| 5 | Làng Thợ Mỏ Bạc | Trấn/làng | xxlyz1/036–047 (phủ tuyết) |
| 6 | Trạm Gác Biên Ải | Trấn/làng | xxlyz1/048–059 |
| 7 | Tuyết Lĩnh: núi tuyết, rừng thông | Hoang dã | xxlyz1/048–059 |
| 8 | Băng Hồ: hồ băng | Hoang dã | thien-tinh-su/058–069 |
| 9 | Rừng Bạch Hoa | Hoang dã | xxlyz1/048–059 |
| 10 | Đồng Tuyết Trắng | Hoang dã | xxlyz1/048–059 |
| 11 | Hẻm Băng Lăng | Hoang dã | thien-tinh-su/058–069 |
| 12 | Chiến Trường Cổ: kiếm cắm đầy đồng | Hoang dã | PixelLab |
| 13 | Suối Nước Nóng | Hoang dã | PixelLab |
| 14 | Kiếm Trủng: mộ kiếm trên đảo đá lơ lửng | Bí cảnh (trùm) | thien-tinh-su/043–056 |
| 15 | Băng Tinh Động | Bí cảnh (trùm) | thien-tinh-su/058–069 |
| 16 | Tháp Thiết Vệ | Bí cảnh (trùm) | PixelLab |
| 17 | Ải Bạch Môn: sang Trung Châu | Cửa ải | xxlyz3/007–012 (phủ tuyết) |
| 18 | Đèo Tuyết: sang Mộc | Cửa ải | xxlyz1/048–059 |
| 19 | Thành Lũy Hắc Biên: canh giữ Hắc Ám | Cửa ải | xxlyz1/072–080 |

### Thổ — Hoàng Thổ Quốc (19 bản đồ)
| # | Bản đồ | Loại | Nguồn kho |
|---|---|---|---|
| 1 | Sơn thành — Cổng Đá | Kinh thành | xxlyz3/009, 013 |
| 2 | Sơn thành — Phố Bậc Thang | Kinh thành | tien-kiem-van-tam/1b00000e–11 |
| 3 | Sơn thành — Chợ Gốm | Kinh thành | PixelLab |
| 4 | Hoàng Thổ Cung | Kinh thành | tien-kiem-van-tam/1b00000e–11 |
| 5 | Làng Nông Trại | Trấn/làng | xxlyz3/057–061 |
| 6 | Làng Thợ Gốm | Trấn/làng | xxlyz3/029–035 |
| 7 | Đồi bậc thang: ruộng, rào gỗ | Hoang dã | xxlyz3/007–012, 029–035 |
| 8 | Đồng Cỏ Chăn Thả | Hoang dã | xxlyz3/057–061 |
| 9 | Hẻm Hoàng Thạch | Hoang dã | xxlyz3/036–049 (đổi màu vàng) |
| 10 | Rừng Thông Núi | Hoang dã | xxlyz1/048–059 (bỏ tuyết) |
| 11 | Thác Đá | Hoang dã | xxlyz2/000–011 |
| 12 | Cao Nguyên Gió | Hoang dã | PixelLab |
| 13 | Sơn Tự: chùa đá giữa vách núi | Hoang dã | tien-kiem-van-tam/1b000000–07 |
| 14 | Thạch Quặng: mỏ đá, hang đất | Bí cảnh (trùm) | xxlyz1/036–047 |
| 15 | Động Thạch Nhũ | Bí cảnh (trùm) | xxlyz1/036–047 |
| 16 | Lăng Đất Nung: đội quân tượng | Bí cảnh (trùm) | PixelLab |
| 17 | Ải Hoàng Môn: sang Trung Châu | Cửa ải | xxlyz3/007–012 |
| 18 | Đèo Bắc Sơn: sang Hỏa | Cửa ải | xxlyz3/036–049 |
| 19 | Trường Thành Nam: canh giữ Hắc Ám | Cửa ải | xxlyz1/072–080 |

### Hắc Ám — Hắc Vực (18 bản đồ, vùng khó nhất)
| # | Bản đồ | Loại | Nguồn kho |
|---|---|---|---|
| 1 | Phế Thành — Cổng Đổ | Kinh thành (ma thành) | xxlyz1/072–080 |
| 2 | Phế Thành — Phố Ma | Kinh thành (ma thành) | xxlyz2/016–019 |
| 3 | Phế Thành — Tế Đàn | Kinh thành (ma thành) | xxlyz1/072–080 |
| 4 | Ma Cung — Tiền Điện | Kinh thành (ma thành) | tien-kiem-van-tam/1b000012–18 |
| 5 | Trại Lưu Đày | Trấn/làng | PixelLab |
| 6 | Làng Bỏ Hoang | Trấn/làng | xxlyz2/016–019 |
| 7 | Hắc Lâm: rừng chết | Hoang dã | tien-kiem-van-tam/1b000008–0c |
| 8 | Đầm Độc | Hoang dã | tien-kiem-van-tam/1b000008–0c |
| 9 | Bãi Xương | Hoang dã | PixelLab |
| 10 | Núi Tro | Hoang dã | xxlyz1/020–035 (đổi màu tro) |
| 11 | Cánh Đồng Huyết Hoa | Hoang dã | PixelLab |
| 12 | Vô Đáy Uyên: vực thẳm, đảo đá | Hoang dã | thien-tinh-su/043–056 (đổi màu tối) |
| 13 | Huyết Trì | Bí cảnh (trùm) | thien-tinh-su/014–025 (đổi màu đỏ tối) |
| 14 | Hầm Ngục Ma | Bí cảnh (trùm) | xxlyz1/036–047 (đổi màu) |
| 15 | Ma Cung — Ngai Ma Vương (trùm cuối) | Bí cảnh (trùm) | tien-kiem-van-tam/1b000012–18 |
| 16 | Cầu Vong Hồn: sang Kim | Cửa ải | thien-tinh-su/043–056 |
| 17 | Hẻm Hắc Môn: sang Thổ | Cửa ải | xxlyz3/036–049 (đổi màu tối) |
| 18 | Hắc Quan: sang Trung Châu | Cửa ải | xxlyz3/007–012 (đổi màu tối) |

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
