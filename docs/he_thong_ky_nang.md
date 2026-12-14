# Hệ thống kỹ năng (bản thiết kế, 09/12/2026)

Hướng game: nhập vai cổ trang kiểu Khí Phách Anh Hùng, không phải game đối kháng ăn combo.

## 0. Ngũ đại cường quốc (người dùng chốt 09/12/2026)

Thế giới có 5 cường quốc, mỗi nước theo một hệ ngũ hành và mạnh về 2 loại vũ khí:

| Cường quốc (hệ) | Vũ khí 1 | Vũ khí 2 |
|---|---|---|
| Kim | Giáo | Kiếm |
| Mộc | Cung | Gậy |
| Thủy | Trượng | Quạt |
| Hỏa | Đao | Tiêu (phi tiêu) |
| Thổ | Búa | Khiên |

Nhân vật thuộc một nước và dùng một trong hai vũ khí của nước đó. **Vũ khí chính là nhánh nâng cấp**: mỗi vũ khí có cây kỹ năng riêng. Hiệu ứng xấu và nội tại chung thì theo hệ của nước.

## 1. Thanh kỹ năng 5 ô

- Có 5 ô, bấm phím **1 đến 5** để dùng. J vẫn là đánh thường, tự nhắm con quái gần nhất.
- Mỗi chiêu tốn **mana (MP)** và có **thời gian hồi**. Ô đang hồi thì tối lại và hiện số giây.
- Nhân vật có thể học **nhiều hơn 5 chiêu**. Người chơi tự chọn 5 chiêu đặt lên thanh và đổi được ngoài trận.

## 2. Các loại kỹ năng

| Loại | Cách dùng | Ví dụ (hệ Hỏa) |
|---|---|---|
| Chủ động, đánh 1 con | Bấm là dùng | Huyền Hỏa: cầu lửa |
| Chủ động, đánh nhiều con kèm hiệu ứng xấu | Bấm là dùng | Phần Giáp: đốt 2 con, giảm thủ |
| Chủ động, buff cho mình | Bấm là dùng | Hỏa Vũ Hộ Thân: tăng phòng thủ |
| Tuyệt kỹ, đánh cả vùng | Bấm là dùng, hồi lâu | Tam Muội Chân Hỏa |
| **Nội tại** | Luôn có tác dụng, không chiếm ô | Lửa Cháy Lan: đòn đánh thường có tỉ lệ đốt |

**Hiệu ứng xấu theo hệ:**

| Hệ | Hiệu ứng |
|---|---|
| Hỏa | Đốt (mất máu theo giây) |
| Thủy | Làm chậm, đóng băng |
| Kim | Chảy máu, phá giáp |
| Mộc | Trúng độc, hút máu |
| Thổ | Choáng, đẩy lùi |

## 3. Nhánh nâng cấp

- Lên cấp được **điểm kỹ năng**. Mỗi chiêu nâng được nhiều bậc, ví dụ 1 đến 5: mạnh hơn, hồi nhanh hơn, tốn ít MP hơn.
- Mỗi hệ có **2 nhánh, chính là 2 vũ khí** của cường quốc đó. Đổ điểm sâu vào nhánh nào thì mở nội tại và tuyệt kỹ của nhánh đó. Ví dụ nước Hỏa:
  - **Nhánh Đao (đánh gần, sát thương):**
    1. Huyền Hỏa Đao
    2. Phần Giáp
    3. Nội tại "Cháy Lan"
    4. Thị Huyết Nộ Diễm
    5. Tuyệt kỹ: Tam Muội Chân Hỏa
  - **Nhánh Tiêu (đánh xa, nhiều mục tiêu):**
    1. Hỏa Tiêu
    2. Liệt Hỏa Phần Kim
    3. Nội tại "Hỏa Vũ"
    4. Liệt Hỏa Phần Tâm
    5. Tuyệt kỹ: Vạn Thiên Kiếp Hỏa
- Chiêu bậc sau chỉ mở khi chiêu bậc trước đã đạt đủ cấp.

## 4. Dữ liệu

- Mỗi chiêu là một dòng dữ liệu gồm:
  - tên, hệ, loại, MP, thời gian hồi, sát thương theo bậc;
  - tầm đánh, số mục tiêu, hiệu ứng kèm;
  - dáng ra chiêu (khung hình) và hình hiệu ứng.
- Thêm chiêu mới chỉ cần thêm dữ liệu, không phải sửa code.
- Tên và ý tưởng chiêu lấy từ 50 phép gốc trong `kho/du_lieu/phep_ngu_hanh_goc.json`. Hình hiệu ứng lấy từ kho (lửa, kim, thổ có sẵn) hoặc gen trên PixelLab.

## 5. Làm theo thứ tự

1. Thêm máu/MP, thanh kỹ năng 5 ô, thời gian hồi. Mẫu đầu tiên là nữ 024 hệ Hỏa, 5 chiêu.
2. Thêm hiệu ứng xấu (đốt, chậm, choáng…) và nội tại.
3. Thêm cấp, điểm kỹ năng, bảng nhánh để nâng và chọn chiêu đặt lên thanh.
4. Làm bộ kỹ năng cho các nhân vật, hệ khác.

## 6. Đã làm (11/12/2026)

- Bước 1, 2, 3 xong cho nước **Hỏa** (nu_024, hoa_dai_dao, hoa_dai_dao_nu: nhánh Đao chính; hoa_tieu4, hoa_tieu4_nam: nhánh Tiêu chính). Nhân vật các nước khác chưa có bộ kỹ năng (bước 4).
- Dữ liệu: `ky_nang/du_lieu.gd` (bảng chiêu, nhánh, nhân vật thuộc nước nào). Thêm chiêu = thêm một dòng, chọn `kieu` ra đòn có sẵn: diem, phong, quat, mua, mua_lon, quanh, buff.
- Sổ tay từng nhân vật (cấp, kinh nghiệm, điểm, bậc chiêu, 5 ô, hồi chiêu): `ky_nang/so_tay.gd`. Bảng kỹ năng phím B: `ky_nang/bang_ky_nang.gd` (mở bảng thì game dừng).
- MP 100, hồi 4/giây. Giết quái được kinh nghiệm, lên cấp +1 điểm. Vào game có sẵn 4 điểm. Chiêu sau mở khi chiêu trước đạt bậc 2.
- Hiệu ứng xấu trên quái (`quai.gd` gay_hieu_ung): đốt, chảy máu, trúng độc (mất máu mỗi 0.5 giây, độc hút máu về người), phá giáp, chậm, đóng băng, choáng, đẩy lùi.
- Nội tại: Cháy Lan (đòn trúng có tỉ lệ đốt), Hỏa Vũ (quái đang cháy chịu thêm sát thương). Buff: Thị Huyết Nộ Diễm (tăng công, hút máu), Hỏa Vũ Hộ Thân (giảm sát thương nhận).
- Hình hiệu ứng riêng cho 9 chiêu Hỏa có ra đòn (vẽ bằng PixelLab vfx_workbench, lưu ở "My effects" trên pixellab.ai): `chien_dau/kn_<id>.png`. Dữ liệu chiêu có thêm `vfx` (sheet, cột, hàng, số khung, cỡ ô, điểm neo, fps, cỡ, lúc trúng), `co_bay` (cỡ phi tiêu bay) và `aura` (buff: hình lặp sau lưng / trước người tới khi hết buff, `nhan_vat.gd` _hien_aura). Chiêu mới chỉ cần thêm sheet và mấy khoá này.
- Thử hình kỹ năng trong game và chụp màn hình: `Godot --path . --rendering-driver vulkan -s res://ky_nang/thu_ky_nang.gd -- <id> <id>...` (ảnh ra `gen_ai/ket_qua/ky_nang/`).
- Chưa làm: lưu tiến độ khi tắt game, quy định "chỉ đổi thanh ngoài trận", dáng ra chiêu riêng (vẫn dùng dáng chiêu K / nhát bổ / nhát 1).
- Bản 2 hiệu ứng (11/12/2026): vẽ lại to hơn, nhiều lớp, có lúc gồng và khói/than tàn (Huyền Hỏa Đao, Phần Giáp, Tam Muội Chân Hỏa có cột lửa trời giáng, Liệt Hỏa Phần Tâm có vòng phù và vòng lửa, Vạn Thiên Kiếp Hỏa thiên thạch to có vết nứt). Hai chiêu buff có hình bùng lúc bật (`vfx` trong kieu buff). Phi tiêu chạy 6 khung (`khung_bay`, ảnh `<hinh>_0..5.png`) và nổ lửa chỗ trúng (`vfx_trung`).
- Cảm giác đòn: khóa `rung`, `chop`, `dung`, `cham` trong dữ liệu chiêu; chien_dau.gd `_kn_va`, `den_chop`, `chop_man`, `dung_hinh`; hai tuyệt kỹ bật `lam_cham()`.

## 7. Chiêu vũ khí kiểu kiếm hiệp (11/12/2026)

Theo ý chủ dự án ("giống phép thuật quá, chưa ra chất kiếm hiệp"): 9 chiêu Hỏa chủ động giờ là đòn vũ khí do nhân vật tự múa. Lửa chỉ ánh trên lưỡi đao, vệt chém và phi tiêu.

- Dữ liệu: khóa `chuoi` trong `ky_nang/du_lieu.gd`, một mảng các bước. Mỗi bước là một hàng đòn có sẵn (j1, j2, j3, hat, dam, chieu, luot) hoặc một dáng vẽ riêng (`anh`), kèm lao tới, xoay, vùng trúng (quat, tron, dat, khong), đao khí, phi tiêu (`tieu`), mưa phi tiêu (`mua`), bật buff, rung, chớp, khựng. Chú thích đầy đủ nằm ở cuối `nhan_vat/nhan_vat.gd` và ở `chien_dau.gd` `kn_buoc`. Chiêu có `chuoi` thì không dùng `kieu`/`vfx` cũ.
- Dáng vẽ riêng: `chien_dau/<combo>_kn_<anh>.png`, mỗi ô 150 x 150, chân ở (75, 112), 3 hàng ngang/xuống/lên. Nhân vật nào chưa có tệp này thì múa bằng hàng combo ghi trong bước.
- Dáng đã vẽ bằng PixelLab (v3, 81 lượt):
  - hoa_dai_dao, hoa_dai_dao_nu: kn_huyen_hoa_dao (3 hướng), kn_tam_muoi, kn_thi_huyet, kn_ho_than.
  - hoa_tieu4, hoa_tieu4_nam: kn_phan_tam (3 hướng), kn_van_thien, kn_ho_than.
  - Hai nhân vật hoa_dai_dao và hoa_tieu4 nằm ở tài khoản PixelLab cũ, nên tôi vẽ bằng ảnh xoay của họ làm khung bắt đầu trên nhân vật cùng phái ở tài khoản mới.
  - Khung tải về: scratchpad, không giữ trong repo. Ghép tấm bằng PowerShell, vì máy không có Python nên không chạy được tools/nhan_vat_pixellab.py.
- Thử: `-s res://ky_nang/thu_ky_nang.gd -- nv=hoa_dai_dao khung=0.07 so=12 huyen_hoa_dao`.
- Còn lại:
  - nu_024 chưa có dáng riêng, nên đang múa bằng hàng combo.
  - Phần Tâm vẫn dùng mưa phi tiêu của chiêu K, có vòng trận mờ dưới đất.
  - Vài khung AI vẽ còn lệch: Tam Muội của nữ đại đao xoay chưa rõ; Phần Tâm chưa bật nhảy cao.
- Đồng bộ phong cách game (theo ý chủ dự án):
  - Khung PixelLab được lọc theo bảng màu của chính nhân vật (khung 0): vệt sáng, chớp trắng, quầng hồng mà AI vẽ thêm bị xoá. Khung nào AI tô lại cả người thì thay bằng khung sạch liền trước.
  - Lúc múa dáng riêng, vệt chém lửa là lớp `vet` gốc của combo (cùng nét với đòn J/JJ/JJJ).
  - Phi tiêu ném ra dùng hình gốc `tieu_bay`. Hỏa Tiêu của nữ phi tiêu ném chính phi tiêu bốn cánh (`tieu4_bay.gd`), bay ra rồi về tay, có đốt.
  - Mưa phi tiêu của Phần Tâm không vẽ vòng bát quái nữa (`tha_kiem(..., vong = false)`).

### 7.1 Nhánh Tiêu dùng phi tiêu bốn cánh, mỗi chiêu một cơ chế (11/12/2026)

Chủ dự án nhắc: vũ khí nhánh Tiêu là phi tiêu bốn cánh, không phải kunai, và các chiêu không được na ná nhau. Mọi chiêu nhánh Tiêu giờ ném chính phi tiêu bốn cánh (`chien_dau/tieu4_bay.gd`, hình `tieu4_*.png`) qua khóa `tieu4` trong bước của `chuoi`:

| Chiêu | kieu | Cơ chế |
|---|---|---|
| Hỏa Tiêu | (j) + anh = tieu4_banh | một phi tiêu lớn bốc lửa bay ra rồi về, trúng cả hai lượt |
| Liệt Hỏa Phần Kim | nay | nảy từ con này sang con khác (so_nay 3 tới 6 theo bậc), mỗi lần trúng phá giáp |
| Liệt Hỏa Phần Tâm | cua | vọt lên vòng cung, cắm xuống chỗ nhắm, xoáy tại chỗ như lưỡi cưa lửa 2 tới 3 giây rồi về |
| Vạn Thiên Kiếp Hỏa | quanh | 4 tới 8 phi tiêu bay vòng quanh người, nở rộng dần, rồi cùng phóng ra bốn phía và về |
| Hỏa Vũ Hộ Thân | khien (rieng) | 2 tới 4 phi tiêu bay vòng sát người suốt buff; nhân vật không phải phái phi tiêu thì chỉ múa vũ khí |

Nhánh Đao:
- Huyền Hỏa Đao: giữ nguyên, lướt tới bổ đao, đao khí trăng khuyết.
- Phần Giáp: chém chéo hai nhát thành chữ X, rồi hai mũi đâm (hàng `dam`). Không bổ đất, không đao khí.
- Thị Huyết Nộ Diễm: giữ nguyên, đứng tấn vận khí.
- Tam Muội Chân Hỏa: lốc xoáy tiến, dùng khóa bước mới:
  - `lap`: múa lặp trong 1.6 giây.
  - `di`: tốc độ tiến. Bấm hướng để lái; không bấm thì tự kéo về con đang nhắm.
  - `nhip`: cứ 0.2 giây cứa một lần.
  - Kết thúc bằng nhát chém hất (hàng `hat`, khóa `hat` = lực hất tung). Không bổ đất nữa.

## 8. Class Đao Hỏa: 5 chiêu nối combo (12/12/2026)

Chủ dự án muốn làm xong một class trước: Đao Hỏa (hoa_dai_dao, hoa_dai_dao_nu). Class có 5 chiêu, mỗi chiêu một cách ra đòn riêng, mang thuộc tính hỏa, nối được thành combo.

| Ô | Chiêu | Cách ra đòn | Vai trò trong combo |
|---|---|---|---|
| 1 | Huyền Hỏa Đao | lướt xuyên qua địch, rút đao chém ngang (dáng `kn_bat_dao`) | mở đòn: chém dọc đường lướt, gắn 1 Hỏa ấn, để lại đường lửa cháy 3 giây |
| 2 | Phần Giáp | chém chéo hai nhát thành chữ X, rồi đâm hai mũi | phá giáp; mũi cuối kích nổ Hỏa ấn (+50% sát thương mỗi tầng) |
| 3 | Liệt Diễm Thăng Long | hạ người, chém hất ngược lên (dáng `kn_thang_long`), hàng cột lửa trước mặt | hất quái lên không, gắn Hỏa ấn |
| 4 | Thiên Hỏa Lạc | lướt tới, nhảy bổ đao xuống (dáng `kn_huyen_hoa_dao` cũ), vòng cột lửa | đập quái đang bay xuống đất, ×1.5 sát thương lên quái trên không, gắn Hỏa ấn |
| 5 | Tam Muội Chân Hỏa | lốc đao lửa tiến tới, lái được, hút quái vào | mỗi nhát gắn Hỏa ấn; nhát bổ kết kích nổ mọi ấn (+60% mỗi tầng) |

Hệ thống mới:
- Hỏa ấn (`chien_dau/hoa_an.gd`): tối đa 3 tầng, mỗi tầng là một ngọn lửa nhỏ quanh chân quái, tắt sau 6 giây. Khóa bước: `an` (gắn thêm tầng), `no_an` (kích nổ, phần sát thương thêm mỗi tầng).
- Huỷ đuôi chiêu: ở bước cuối, sau khi nhát chém đã ra, bấm J hoặc phím ô khác thì nối ngay (`_kn_huy_duoc`).
- Liên hoàn:
  - Ra chiêu trong 2.5 giây kể từ chiêu trước (đánh trúng thì giữ cửa sổ) thì đếm lên. Chữ "Liên hoàn ×n" bật trên đầu.
  - Mỗi bậc liên hoàn thêm 8% sát thương, tối đa +40%.
  - Ra đủ Huyền Hỏa → Thăng Long → Thiên Hỏa Lạc → Tam Muội trong một liên hoàn thì nhát kết (`ket`) thêm màn "HỎA LONG LIÊN HOÀN!": chớp lửa, khựng cảnh, hai vòng cột lửa.
- Giáp cứng: đang múa chiêu vũ khí bị đánh vẫn mất máu nhưng không bị ngắt chiêu.
- Tia trúng đòn khi đang ra chiêu vũ khí mang màu chiêu (lửa), đòn thường giữ màu gốc.
- Khóa bước mới:
  - `qua`: lướt xuyên, dừng sau lưng con nhắm.
  - `giu`: không quay lại nhắm.
  - vùng `duong`: chém dọc đường đã lướt.
  - `vet_lua` / `gio_lua`: đường lửa.
  - `cot`: hàng cột lửa trước mặt.
  - `cot_vong`: vòng cột lửa.
  - `hat`: lực hất tung.
  - `khong_trung`: nhân sát thương lên quái đang bay.
  - `hut`: lốc cuốn quái.
  - `ket`: đòn kết liên hoàn.
- Bộ chiêu khởi đầu: `KHOI_DAU` trong `du_lieu.gd` cho hai nhân vật Đao Hỏa học sẵn 5 chiêu bậc 1, xếp ô 1 tới 5 (để thử). Xoá khỏi `KHOI_DAU` thì về như cũ.
- Nhánh Đao: huyen_hoa_dao, phan_giap, chay_lan (nội tại), liet_diem_thang_long, thien_hoa_lac, tam_muoi_chan_hoa. Thị Huyết chuyển sang nhánh Chung cạnh Hộ Thân. Bảng kỹ năng (B) cao thêm cho vừa 6 chiêu.
- Thử combo: `-s res://ky_nang/thu_ky_nang.gd -- nv=hoa_dai_dao combo=1,2,3,J,J,4,5 khung=0.1 so=48`. Ảnh ra ở `combo_<n>.png`.

### 8.1 Vung đao có lực (khóa bước)
- `da`: lấy đà. Các khung trước nhát chém chậm đi `da` lần, khung ngay trước giữ lâu gấp 1.8 lần nữa, hai khung vung thì nhanh gấp đôi.
- `nhich`: bước dồn người tới (m/s cộng vào lúc vung).
- `cung`: vệt đao lửa đậm `chien_dau/vet_dao_lua.png` (6 khung, vẽ bằng ve_cung). Khóa con: `xoay` (độ), `dep` (ép dẹt = chém ngang), `co`, `nguoc` (quét từ dưới lên), `vong` (đủ vòng, cho lốc), `giay`. Trúng thì máy quay giật theo hướng chém (`rung_huong`).
- `bep`: quái trúng bị ép bẹp mạnh rồi nảy lại, hình giật lùi theo hướng chém (`quai.bep`).
- `dung`: dừng hình cả cảnh khi trúng. Chiêu 4 dùng 0.11 giây, nhát kết chiêu 5 dùng 0.13 giây.
- Bóng lướt: `_de_bong_mo` với `chien_dau/bong_mo.gdshader` (mờ dần đều, màu chiêu).

### 8.2 Lối kiếm hiệp (12/12/2026)
Cả 5 chiêu dùng dáng đao pháp vẽ lại bằng PixelLab:
- `kn_dao_phap` (Huyền Hỏa Đao);
- `kn_phan_giap`;
- `kn_thang_long2`;
- `kn_thien_hoa`;
- `kn_tam_muoi_ket` (nhát kết của Tam Muội).

Mỗi tấm 17 khung, 3 hàng, có cho cả nam và nữ.

Khóa bước mới:
- `lang`: khoảng lặng, tính bằng giây. Nhân vật đứng giữ thế; `khoang_lang` làm cảnh tối và quái chậm lại. Hết lặng thì chớp sáng.
- `cung_vao`: nét đao vẽ ngay khi vào bước, hoặc khi hết lặng.
- `bui`: bụi gió dọc đường lướt (`bui_gio`).
- `muc_quai`: nét mực chém ngang người từng con trúng đòn.
- `cung.anh = "vet_dao_muc"`: nét bút lông mực, lửa chỉ ở mép (`chien_dau/vet_dao_muc.png`, vẽ bằng `gen_ai/ve_muc.ps1`).

Bước có `hang = "luot"` kèm `anh` thì không hiện vệt chém cũ của hàng combo. Bảng tên chiêu thư pháp đã bỏ theo ý chủ dự án.

### 8.3 Đao rõ, vệt sáng, bỏ tối màn (12/12/2026)
- Đao to bản: `gen_ai/dao_to.ps1 -tam <tấm dáng>` phóng lưỡi đao 1.4 lần quanh chuôi, tô thép sáng, mép trắng, viền tối; bản gốc PixelLab giữ ở `<tấm>_goc.png`, mặt nạ lưỡi ở `<tấm>_luoi.png` (lưỡi bừng sáng khi vung).
- `cung.thep`: vệt thép đặc theo đường vung (`chien_dau/vet_dao_thep.png`, `gen_ai/ve_thep_sang.ps1`); `co_thep`, `cao_thep`.
- Vệt chém `vet_dao_muc.png` vẽ lại tươi sáng: lõi trắng vàng, viền cam đỏ (`gen_ai/ve_muc_sang.ps1`).
- `nhay`: bật lên không trong khoảng lặng rồi bổ xuống. `tre_cot`: trễ vòng cột lửa để thấy vũ khí trước.
- Khoảng lặng (`lang`) không còn tối màn, không nhạt màu: chỉ làm quái chậm (`cham_kn` trong `chien_dau.gd`). Hiệu ứng né hoàn hảo giữ nguyên.

## 9. Class Hỏa Tiêu: 5 chiêu nối combo (12/12/2026)

Nhân vật `hoa_tieu4`, `hoa_tieu4_nam` (phi tiêu bốn cánh). `KHOI_DAU` học sẵn 5 chiêu ở ô 1 tới 5.

| Ô | Chiêu | Dáng | Cách ra đòn | Vai trò |
|---|---|---|---|---|
| 1 | Hỏa Tiêu | `kn_nem` | rút phi tiêu, lấy đà, lặng, ném mạnh; phi tiêu lửa lớn bay ra rồi về | gắn Hỏa ấn; lượt về kéo quái lại gần (`keo`) |
| 2 | Liệt Hỏa Phần Kim | `kn_phan_kim` | cuộn tay, lặng, hất trái tay; phi tiêu nảy từ con này sang con khác | mỗi lần nảy kích nổ Hỏa ấn (`no_an`), phá giáp |
| 3 | Liệt Hỏa Phần Tâm | `kn_phan_tam` | lấy đà, lặng, ném vọt cao cắm xuống thành lưỡi cưa lửa | gắn ấn; bật khỏi đất thì hất tung quái (`hat_cuoi`) |
| 4 | Truy Phong Hỏa Tiêu (mới) | `kn_truy` | ném, lướt đuổi theo, bật lên bắt phi tiêu, bổ xuống đất | đập quái trên không ×1.5, vòng cột lửa, gắn ấn |
| 5 | Vạn Thiên Kiếp Hỏa | `kn_van_thien` | bão phi tiêu bay vòng nở rộng, lặng, bung ra bốn phía | gắn ấn khi cứa; nhát bung kích nổ mọi ấn; kết liên hoàn |

- Chuỗi đỉnh (`CHUOI_DINH_TIEU` trong `nhan_vat.gd`): Hỏa Tiêu → Phần Tâm → Truy Phong → Vạn Thiên; đủ thì nhát kết hiện "VẠN HỎA LIÊN HOÀN!".
- Khóa mới trong `tieu4` (`chien_dau/tieu4_bay.gd`): `an`, `no_an`, `bep`, `dung`, `keo`, `hat_cuoi`, `co`; phi tiêu bay để vệt sáng trắng vàng ngả cam đỏ (`vet`).
- Vạn Thiên bỏ `cham` (không tối màn, không nhạt màu).
- Dáng mới vẽ bằng PixelLab: `kn_nem`, `kn_phan_kim`, `kn_truy` cho cả nam và nữ, 3 hướng (khoảng 61 lượt).


## 10. Class Kim Kiếm: 5 chiêu nối combo (12/12/2026)

Nhân vật `kim_kiem`, `kim_kiem_nam`. Ấn của hệ Kim là Kiếm ấn (thanh kiếm vàng cắm quanh chân quái).

| Ô | Chiêu | Dáng | Cách ra đòn | Vai trò |
|---|---|---|---|---|
| 1 | Kim Quang Nhất Thiểm | `kn_nhat_thiem` | hạ tấn, lặng, lướt đâm xuyên | chảy máu, gắn ấn |
| 2 | Mai Hoa Kiếm Vũ | `kn_mai_hoa` | lướt tới, chém liên hồi, nhát cuối | gắn ấn mỗi nhát; nhát cuối kích nổ |
| 3 | Kiếm Khí Trảm | `kn_kiem_khi` | vung kiếm hất tung, ba luồng kiếm khí vàng bay ra | hất tung; kiếm khí gắn ấn |
| 4 | Ngự Kiếm Phi Tiên | `kn_ngu_kiem` | phóng phi kiếm, lướt, bật lên bổ xuống | đập quái trên không ×1.5, vòng kiếm cắm |
| 5 | Vạn Kiếm Quy Tông | `kn_van_kiem` | phi kiếm bay vòng, lặng, kiếm trận hai vòng | kích nổ mọi ấn; kết "THIÊN KIẾM LIÊN HOÀN!" |

## 11. Ấn và hiệu ứng các hệ dùng chung (13/12/2026)

- `chien_dau/an_he.gd`: ấn của Kim, Mộc, Thủy, Thổ (Hỏa vẫn dùng `hoa_an.gd`). Mỗi tầng là một vật nhỏ của hệ (`<he>_nho`) cắm quanh chân quái, tối đa 3 tầng, tắt sau 6 giây.
- Chiêu chọn hệ bằng khóa `he` trong `du_lieu.gd`. `chien_dau.gd` lo phần còn lại:
  - `gan_an` / `lay_an`: gắn và lấy ấn đúng hệ.
  - `_no_an_he`: ấn nổ. Kim: nhát chém vàng bắt chéo, chảy máu. Mộc: rễ cây trói chân, trúng độc, người đánh hút máu. Thủy: cột nước, đóng băng. Thổ: cọc đá hất tung, choáng.
  - `cot_he`: cột trồi lên (khóa `cot`, `cot_vong`, `tran_kiem`). Kim: kiếm vàng từ trời cắm xuống. Mộc: rễ cây. Thủy: cột nước. Thổ: cọc đá.
  - `_ket_lien_hoan`: hệ khác Hỏa thì hai vòng cột của hệ, chữ lấy từ khóa `ket_ten` của chiêu.
  - Khóa mới `goi = [{ham, sat, so, rong, cach, tre, lech, kieu}]`: gọi đòn có sẵn của phái từ một bước chiêu (`_goi_ham`): `giao_ao`, `giao_vang`, `ten`, `mua`, `pha_lam`, `moc_linh`, `thuy_long`, `thuy_lao`, `bang_phong`, `cot_nuoc`, `khai_son`, `gai_dat`, `song_am`, `song_lon`, `thien_am`, `dam_vung`.
- Vệt sáng theo hệ: `vet_kiem_muc` (vàng), `vet_moc_muc` (lục), `vet_thuy_muc` (lam), `vet_tho_muc` (vàng đất).
- Chuỗi đỉnh của mọi class lấy chiêu ô 1, 3, 4, 5 trong `KHOI_DAU` (`nhan_vat.gd` `lien_du`).

## 12. Bảy class còn lại: 5 chiêu theo vũ khí (13/12/2026)

Dáng chiêu vẽ mới trên PixelLab, khung đầu là một khung đánh thường của chính nhân vật (`kn_<lop>_<1..5>`, 3 hướng, cả hai giới).
Mỗi class dùng 5 khuôn bước giống nhau (mở đòn lướt xuyên hoặc bắn xa, liên hồi rồi kích nổ, hất tung, truy kích bổ xuống, tuyệt kỹ có nhát kết) và gọi đòn riêng của phái qua khóa `goi`. Ô 1, 3, 4, 5 là chuỗi đỉnh.

### 12.0 Gậy, Giáo, Rìu mỗi thứ một nét (làm lại 14/12/2026)

Người dùng thấy chiêu Mộc Gậy, Kim Giáo, Thổ Rìu giống y nhau: cả ba dùng chung một khuôn (lao đâm xuyên, lao tới loạn đả, hất lên, lướt nhảy bổ xuống, xoay vòng rồi giáng), cùng nhịp, cùng số. Làm lại để mỗi vũ khí một nhịp riêng, không hai class nào có chiêu cùng cơ chế:
- Giáo: tầm với dài, đường thẳng, đâm xuyên. Vùng trúng `vung = "thang"` (dải thẳng dài `tam`, rộng mỗi bên `rong`).
- Gậy: nhanh, nhiều nhát nhỏ, quật vòng quanh người (`vung = "tron"`), linh hoạt (lốc vừa đánh vừa lướt theo hướng bấm).
- Rìu: nặng, chậm, ít nhát; nhát nào cũng gồng (`lang`), khựng hình lâu (`dung`, `khung_dung` 0,16–0,22), rung mạnh, phá giáp, choáng.

Dáng mới vẽ trên PixelLab từ khung J của chính nhân vật, cả nam lẫn nữ: `kn_giao_nem` (phóng giáo), `kn_gay_tao` (quét gậy sát đất), `kn_gay_bat` (chống gậy bật người đạp), `kn_riu_nem` (xoay người ném rìu), `kn_riu_dap` (nhấc gối giậm đất), `kn_riu_bo` (giơ rìu quá đầu bổ dọc, không nhảy), `kn_giao_tu` (thu giáo tụ lực rồi đâm thẳng một mũi dài). Dáng cũ `kn_<lop>_1..5` vẫn dùng cho các chiêu còn giữ.

Đòn mới trong `chien_dau.gd`, gọi qua `goi`:
- `giao_keo`: giáo vàng bay thẳng xuyên hàng 10 m, trúng tới đâu tính tới đó; rồi giật về, kéo mọi con vừa trúng về trước mặt người và hất lên.
- `phi_phu`: rìu xoay tít (`tho_riu_phi.png`, 8 khung xoay) bay 8 m rồi quay về tay; lượt đi, lượt về đều chém (`song_am_bay.gd` thêm `ve`, `hu`, `an`).

### 12.1 Kim Giáo (`kim_giao`, `kim_giao_nu`)

| Ô | Chiêu | Cách ra đòn | Vai trò |
|---|---|---|---|
| 1 | Long Thương Xuyên Vân | hạ tấn, lặng, xung phong đâm xuyên hàng (cú lướt duy nhất trong 3 class) | chảy máu, gắn Kiếm ấn |
| 2 | Bách Điểm Thương Ảnh | đứng tấn đâm liên hồi một dải thẳng dài 4 m trước mặt, mũi cuối phóng giáo vàng khổng lồ | phá giáp; kích nổ ấn |
| 3 | Phi Long Hồi Thương (mới) | phóng giáo bay xuyên 10 m rồi giật về | kéo cả hàng về trước mặt, hất tung |
| 4 | Thiên Thương Trụy | phóng 3 bóng giáo, tung người cắm giáo xuống | đập quái trên không ×1.5 |
| 5 | Kim Long Phá Thiên | thu giáo tụ lực, đâm một mũi thẳng: 3 giáo vàng nối đuôi, hàng kiếm khí dài 9 m | kích nổ mọi ấn trên đường; "KIM LONG LIÊN HOÀN!" |

### 12.2 Mộc Cung (`moc_cung`, `moc_cung_nu`)

| Ô | Chiêu | Cách ra đòn | Vai trò |
|---|---|---|---|
| 1 | Truy Hồn Tiễn | lùi lại, giương cung, lặng, bắn mũi xuyên hàng | đánh ngã, độc, gắn Mộc ấn |
| 2 | Liên Châu Tiễn | bắn liên châu, loạt 3 mũi cuối | kích nổ Mộc ấn: rễ trói chân, độc, hút máu |
| 3 | Phá Lâm Tiễn | bắn lên trời, tên xanh khổng lồ cắm xuống | hất tung, rễ cây thành hàng |
| 4 | Lạc Nhạn Xạ | 3 mũi toả quạt, bật lên bắn chúc xuống | đập quái trên không ×1.5 |
| 5 | Vạn Tiễn Xuyên Vân | 5 mũi toả quanh, quỳ bắn lên trời, mưa tên | kích nổ mọi ấn; "VẠN TIỄN LIÊN HOÀN!" |

### 12.3 Mộc Gậy (`moc_gay` nữ, `moc_gay_nam`)

| Ô | Chiêu | Cách ra đòn | Vai trò |
|---|---|---|---|
| 1 | Bàn Căn Tảo Địa (mới) | hạ người quét gậy hai vòng sát đất quanh người | vòng đầu gắn ấn, vòng sau quật ngã; độc, rễ trói chậm |
| 2 | Phong Ba Loạn Côn | lốc gậy nhịp 0,08 giây quanh người, vừa đánh vừa lướt theo hướng bấm, nhát giáng cuối | kích nổ Mộc ấn |
| 3 | Thăng Long Côn | gậy sát đất hất ngược lên; sửa: hất tại chỗ, không văng xa (`hat` 11 → 7,5, `day` 2 → 0,3) để chiêu 4 không trượt | hất tung, rễ cây thành hàng |
| 4 | Thanh Long Bật Côn (mới) | chống gậy bật người, phi tới đạp song cước | đạp văng quái trên không ×1.5; Mộc Linh Trấn ở chỗ địch |
| 5 | Vạn Mộc Hồi Xuân | lốc gậy cuốn quái quanh vào, quật liên hồi, rồi giáng xuống | kích nổ mọi ấn; "VẠN MỘC LIÊN HOÀN!" |

### 12.4 Thủy Trượng: đánh xa, giữ vị trí (làm lại 14/12/2026)

Người dùng chốt: Thủy Trượng là class chuyên xả chiêu từ xa, đứng yên giữ vị trí, có một chiêu hộ thân. Không lướt, không bật nhảy tới quái.
Dáng mới vẽ trên PixelLab (`kn_tt_1..5`), đứng tại chỗ: đâm trượng, chỉ trượng xuống chỗ xa, hất trượng lên, cắm trượng, múa trượng.

| Ô | Chiêu | Cách ra đòn | Vai trò |
|---|---|---|---|
| 1 | Thủy Tiễn | đâm trượng liên tiếp, mỗi nhát một mũi tên nước bay 12 m, nhát cuối 3 mũi toả quạt | chậm, gắn Thủy ấn |
| 2 | Băng Lăng Thứ | chỉ trượng xuống chỗ địch ở xa: cụm cột nước băng phụt lên dưới chân nó | đóng băng cả cụm; kích nổ ấn, gắn ấn mới |
| 3 | Thủy Lao Thăng | hất trượng lên: bong bóng nước nhốt quái phía trước, nhấc bổng rồi đập xuống | hất tung quanh con đang nhắm |
| 4 | Thủy Kính Hộ Thể (hộ thân) | cắm trượng: vòng cột nước hất văng quái quanh người, màn bong bóng nước bọc người 5–7 giây | giảm 30–50% sát thương phải nhận; con nào áp sát bị hất ra và chậm |
| 5 | Đại Hải Triều Âm | múa trượng tung 3 rồng nước, đâm trượng: hai vòng cột nước quanh con đang nhắm | kích nổ mọi ấn, đóng băng; "ĐẠI HẢI TRIỀU ÂM!" |

Khóa mới:
- `vung = "xa"`: vùng trúng là vòng tròn bán kính `tam` quanh con đang nhắm, người đứng yên; vòng cột (`cot_vong`) và trận (`tran_kiem`) mọc quanh chỗ đó.
- `nham = true`: bước quay hướng bắn về con đang nhắm (mũi tên nước `khi`, rồng nước).
- `khi_xa`: tầm bay của luồng khí / mũi tên nước.
- `ho_than = {giay, r, sat}`: màn nước bọc người (`chien_dau/thuy_ho_than.gd`), mỗi 0,3 giây hất văng và làm chậm con trong bán kính r.

Đòn J cũng tầm xa hết (người dùng chốt 14/12/2026: không có đòn cận chiến). `thuy_truong_combo.gd` và bản nữ đặt `BAN_XA = true`, `nhan_vat.gd` `_phep_nuoc`: đòn 1 một cầu nước, đòn 2 ba cầu nước hình quạt, đòn 3 cầu nước lớn xuyên hàng đánh ngã, hất là cột nước dưới chân địch, phản công thả rồng nước tại chỗ (không bay tới).

### 12.5 Thủy Quạt (`thuy_quat` nữ, `thuy_quat_nam`)

| Ô | Chiêu | Cách ra đòn | Vai trò |
|---|---|---|---|
| 1 | Phong Diệp Trảm | bật quạt, lặng, lướt xuyên cứa ngang bằng mép quạt | chậm, gắn Thủy ấn |
| 2 | Tán Hoa Phiến Vũ | cứa quạt liên hồi, nhát quét cuối | kích nổ Thủy ấn |
| 3 | Phiến Phong Lãng | quạt một cú thật mạnh cả người vặn theo | hất tung, cột nước thành hàng |
| 4 | Toàn Phong Phiến | lốc nước băng lướt tới, xoay người bay lên bổ quạt | đập quái trên không ×1.5 |
| 5 | Băng Phong Quyển | múa quạt tung 3 lốc băng, đẩy quạt tới | kích nổ mọi ấn, đóng băng; "BĂNG PHONG LIÊN HOÀN!" |

### 12.6 Thổ Rìu (`tho_riu`, `tho_riu_nu`)

| Ô | Chiêu | Cách ra đòn | Vai trò |
|---|---|---|---|
| 1 | Khai Sơn Liệt Địa (mới) | giơ rìu quá đầu, gồng, bổ dọc: đất nứt một đường gai đá 9 m | choáng, gắn Thổ ấn |
| 2 | Hồi Toàn Phi Phủ (mới) | xoay người ném rìu bay 8 m rồi quay về tay | phá giáp, chém cả lượt đi lẫn về |
| 3 | Chấn Địa Liệt Thạch (mới) | nhấc gối giậm đất: vòng cọc đá quanh người | hất tung mọi con quanh, choáng |
| 4 | Bá Vương Hoành Tảo (mới) | kéo rìu gồng tụ lực, bước một bước chém ngang rộng | đập quái trên không ×1.8, ép bẹp, choáng |
| 5 | Khai Thiên Phá Thạch | vung rìu lấy đà chậm, gồng, bổ chẻ đất: 3 đường đất nứt, 2 vòng cọc đá | kích nổ mọi ấn; "KHAI SƠN LIÊN HOÀN!" |

### 12.7 Thổ Đàn tranh (`tho_dan_nam`, `tho_dan_nu`)

| Ô | Chiêu | Cách ra đòn | Vai trò |
|---|---|---|---|
| 1 | Cầm Âm Trảm | ôm đàn, lặng, gảy mạnh một tiếng: lưỡi sóng âm xuyên hàng | có thể choáng, gắn Thổ ấn |
| 2 | Liên Huyền Khúc | gảy liên hồi, tiếng quét cuối bắn 3 luồng toả quạt | kích nổ Thổ ấn |
| 3 | Thạch Âm Chấn | giơ đàn quét mạnh dây, gai đá chạy thẳng tới | hất tung, cọc đá thành hàng |
| 4 | Sơn Hà Chấn | bức sóng âm lớn, lướt tới nhấc đàn đập đất | đập quái trên không ×1.5 |
| 5 | Thiên Âm Quy Tông | xoay người gảy 5 luồng sóng âm, quét hết dây; Thiên Âm Phá | kích nổ mọi ấn; "THIÊN ÂM LIÊN HOÀN!" |

PixelLab cho mục 12: 210 hoạt cảnh (7 class × 5 chiêu × 3 hướng × 2 nhân vật), 965 lượt.
