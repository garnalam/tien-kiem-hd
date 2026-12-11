# 9 nhân vật mới (11/12/2026) — PixelLab pro 112, concept = người 2/3 trong ảnh mẫu từng hệ, style chép từ Kim
| Phái | Nhân vật | PixelLab id | Concept |
|---|---|---|---|
| Thủy | nữ trượng | d5b34a74-7cc6-497b-88fe-552924d16be2 | thuy/concept_nu_truong.png |
| Thủy | nam quạt | e07582b2-b9e5-405f-bb5f-711ebed381e0 | thuy/concept_nam_quat.png |
| Kim | nữ giáo | 1713770b-0f5b-470a-88f2-daad9ea364e2 | kim/concept_nu_giao.png |
| Kim | nam kiếm | 4aa9f4c8-c0dd-44bb-a806-06ff792cf975 | kim/concept_nam_kiem.png |
| Mộc | nữ cung | 9d9af13b-1cf7-4bcd-aaf9-92eabe4067cf | moc/concept_nu_cung.png |
| Mộc | nam gậy | 7a0b56d9-840a-4ddd-be0c-f02a611267cd | moc/concept_nam_gay.png |
| Hỏa | nữ đại đao | 6400e0a1-2b5b-47df-835f-bbbcf3a71722 | hoa/concept_nu_dai_dao_v2.png (mau_moi.webp người 2) |
| Hỏa | nam phi tiêu 4 cánh | fbdbcb9c-f00c-41d4-8af9-104476b33fe3 | hoa/concept_nam_tieu4.png (mau_moi.webp người 3) |
| Thổ | nữ rìu | ef383b3e-c1fd-4b30-b012-319ebd5bf21b | tho/concept_nu_riu.png |

Bỏ: 4a9bbd0d… và aafcc292… (lấy nhầm ảnh mẫu cũ hoa/mau_goc.png; ảnh mẫu Hỏa đúng là hoa/mau_moi.webp).

## Không vũ khí (state "Khong vu khi", 11/12) — dùng để gen động tác, vũ khí gắn lại bằng tools/vu_khi_lung.py
| Nhân vật | Không vũ khí id |
|---|---|
| Kim nữ giáo | 1bdc673e-eea3-4aa2-bf59-d4eedb35fba7 |
| Kim nam kiếm | 655887b5-28d9-48b5-9cfc-e2693ed49105 |
| Mộc nữ cung | 2da79a34-09a7-4c55-ba30-37e6d02ccc32 |
| Mộc nam gậy | 3459f118-eb5f-4f09-9d48-707c710fd513 |
| Thủy nữ trượng | db8158fb-ed25-43b8-95fa-eccefc9881f7 |
| Thủy nam quạt | 02136b41-38d7-436e-a9f7-a0fa91dfd772 |
| Hỏa nữ đại đao | b8d5c8da-dac9-4775-b95f-764d1b3fef26 |
| Hỏa nam phi tiêu 4 cánh | eb3e593b-2c10-4834-a811-1f8fa6c33a0b |
| Thổ nữ rìu | 14bc5751-fae5-4551-96f0-49817c032922 |

## Di chuyển (11/12) — xong cả 9
- Trên state Khong_vu_khi (pixminimax): dung8, di16, chay16 (3 hướng), trung_don2 (west, khung 1-2 AI vẽ vệt đỏ). nga: v3 trên Idle (có vũ khí).
- Hỏa nam phi tiêu: chay16 trước/sau AI quay ngang người -> dùng chay_mau (template "running") cho south+north.
- Tải lại: `sh tools/tai_nv9.sh [kim/nu_giao ...]` (giữ thư mục Ghep). Gắn vũ khí + ảnh soát: `python tools/xem_di_chuyen_nv9.py <hệ/thư mục>`
  -> <thư mục>/duyet_di_chuyen.png|.gif. GIF tổng: `python tools/gif_di_chuyen_nv9.py` -> tong_hop/di_chuyen_9_nhan_vat.gif.
- Khung lớn hơn 112: nam gậy (south 120), nam phi tiêu (128-136), nữ rìu nga (124).

## Bộ đòn (khác nhân vật cùng phái; K cùng hiệu ứng với bạn cùng phái, tư thế khác)
Khung đầu J = hình xoay Idle đặt vào ô 144 ở (16,24): <thư mục>/bd/dau_<hướng>.png, mã tải lên trong bd/upload.txt.
JJ/JJJ/K bắt đầu từ khung cuối J (vũ khí đã trong tay).
| Nhân vật | J | JJ | JJJ | K |
|---|---|---|---|---|
| Kim nữ giáo | rút giáo xoay một vòng, đâm hất chéo từ dưới lên | xoay giáo quanh người như chong chóng | lướt tới đâm xuyên một nhát dài | Bách Điểm: đâm liên hoàn vừa xoay người |
| Kim nam kiếm | rút kiếm đâm thẳng | chém ngang hai nhát qua lại | giơ kiếm bổ dọc từ trên xuống | Kim Quang: giơ kiếm chỉ trời gọi phi kiếm rồi chỉ tới |
| Mộc nữ cung | bắn nhanh ngang hông | nhảy lùi về sau bắn | bắn liên thanh ba mũi | Phá Lâm: nhảy lên, kéo căng cung bắn chếch lên trời |
| Mộc nam gậy | vụt gậy chéo từ trên xuống | chọc đầu gậy rồi hất đầu kia lên | xoay gậy trên đầu rồi quét thấp | Mộc Linh: giơ gậy lên cao, cắm mạnh xuống đất |
| Thủy nữ trượng | vẫy trượng ngang tung nước | vẽ vòng tròn bằng trượng trước người | giơ trượng lên trời gọi nước | Thủy Lao: hai tay nâng trượng tụ lực rồi chỉ tới |
| Thủy nam quạt | quạt gập đâm thẳng | mở quạt phẩy hai lần qua lại | xoay người hai vòng quạt quét vòng | Băng Phong Toàn: giơ quạt mở trên đầu, phẩy mạnh xuống trước |
| Hỏa nữ đại đao | hất đao chém ngược từ dưới lên | đâm mũi đao tới rồi giật ngang | xoay đao trên đầu như cối xay rồi chém xuống | Hỏa Long: kéo lưỡi đao lê đất rồi hất mạnh lên |
| Hỏa nam phi tiêu | rút phi tiêu, ném vòng thấp ngang hông | xoay người một vòng rồi ném | quỳ một gối ném từ sau vai | Bánh Lửa: xoay phi tiêu trên tay tụ lửa, ném mạnh |
| Thổ nữ rìu | vung rìu từ dưới hất lên | xoay người một vòng quét rìu | giáng rìu xuống đất hai lần | Khai Sơn: xoay rìu quanh người tụ lực rồi bổ thẳng xuống |

## Bộ đòn đã ghép vào game (12/12)
- Khung chọn (bỏ khung AI vẽ vệt) và hoạt cảnh dùng: `tools/bo_nv9.py`. Khung trúng: `tools/bo_nv9_trung.json`
  (ước lượng bằng `tools/trung_nv9.py`, sửa tay trong khóa "tay"; ảnh soát `trung_<tên>.png`).
- Builder: `python tools/nhan_vat_pixellab.py kim_giao_nu ...` (mục BO tạo trong `_them_nv9`); JJ/JJJ đặt chân theo khung cuối đòn trước (goc_rieng),
  riêng Hỏa nam phi tiêu mọi đòn bắt đầu từ tư thế đứng. Ô đi/chạy: phi tiêu nam 144, nữ rìu 128 (ô 112 cắt tóc/rìu).
- Làm lại: JJJ Mộc nam gậy = J3_gay_nam4 (đâm thẳng, bản xoay gậy đầy vệt); K Kim nữ hướng lên K_giao_nu2_len (bản cũ quay mặt ra);
  K Hỏa nam hướng lên K_tieu_nam2_len; K Thổ nữ xuống/lên K_riu_nu2_* (không xoay rìu, bản xoay đầy vệt).
- K dùng chung hiệu ứng CHIÊU trong game với bạn cùng phái; J/JJ/JJJ chưa có lớp vệt riêng.
- Tỉ lệ CO_NGUOI: soát bằng `python tools/xep_hang_nv.py ra.png [ten=co ...]`. Kiểm tra headless: `godot --headless --path . -s tools/kiem_tra_nv.gd`.
- GIF đòn: `python tools/gif_don_nv9.py` -> gen_ai/ket_qua/tong_hop/don_<tên>.gif
