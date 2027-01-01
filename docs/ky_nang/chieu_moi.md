# Bộ chiêu mới, nam nữ dùng chung (bản phác thảo, 30/12/2026)

Chiêu cũ đã cất ở [kho_chieu_cu.md](kho_chieu_cu.md). Bản chơi thử đã có trong game cho cả 10 phái (`chien_dau/kho_chieu_moi.gd`, mỗi phái một tệp `chien_dau/chieu_moi_<phái>.gd`); dáng người, hiệu ứng và hình ô chiêu còn mượn tạm. Đổi phái nào sang bộ nào: sửa `DUNG` trong `chien_dau/ky_nang.gd`. Thử: `tools/_thu_chieu_moi.gd`, `tools/_thu_quai_that.gd` (Tiêu nữ thì đừng thử ở Hoang Sa: nhiệm vụ của cô dọn hết quái ở đó); bài thử riêng của chiêu cũ thì chạy với `CHIEU=cu`.

## Người dùng đã chốt
- Mỗi phái 5 chiêu, nam nữ chung: 4 chiêu sát thương (có đánh đơn, có đánh bầy) + 1 chiêu buff.
- Chiêu buff nằm ở ô 3, ô 5 là chiêu mạnh nhất (chốt sau, 30/12/2026). Kiếm, Giáo, Cung, Gậy, Trượng, Quạt, Đao, Tiêu, Rìu, Đàn: cả mười phái đã đổi.
- Chiêu nào bấm lẻ cũng phải trọn một đòn; nối chiêu chỉ là phần thưởng thêm (người dùng chê Tiêu 1, 2, 3 bản trước "không dùng đơn lẻ được", 30/12/2026).
- Phái đánh gần: 3 chiêu gần + 1 chiêu xa. Phái đánh xa: cả 4 chiêu đều xa.
- Kim: sát thương trực tiếp lớn, đánh nhanh. Mộc: khống chế, hiệu ứng khó chịu. Thủy: hồi máu, hỗ trợ. Hỏa: thiêu đốt duy trì. Thổ: đỡ đòn, khiêu khích, khiên.

## Vẽ lại hiệu ứng (chốt từng phái, chỉ đổi hình, không đổi cách đánh)
- Đã chốt và đưa vào game (31/12/2026): Kiếm 1, 2, 4 (tàn ảnh vàng đậm hơn, vệt chém sắc, vòng bốn kiếm; hình `chien_dau/kn_kt_*.png`, bảng `HINH` trong `chieu_moi_kiem.gd`) và cú nổ của Quạt 5 (`vong_nuoc.gdshader`, `bung_nuoc.gdshader`; lốc và mặt xoáy giữ nguyên). Trượng giữ nguyên.
- Đao, cả năm chiêu, nam và nữ (31/12/2026, sau sáu lần sửa phác thảo): nét chém bút lông đen mép than đỏ, mực bắn, vòng sóng cam, tàn ảnh đen viền cam; không phượng, không rồng, không cột lửa. Lửa dưới đất vẫn là lửa gốc, cam đậm hơn, cứ năm ngọn thì một ngọn đen. Vòng lửa của chiêu 2 vẽ thưa cho thoáng, vùng bỏng không đổi.
  - Hình `chien_dau/kn_dm_*.png`, đồ nghề `net_muc.gd` (`vong_lan.gdshader`, `tan_muc.gdshader`), vẽ bằng `gen_ai/phac_thao_hieu_ung/lan_8/ve_dao.py`.
  - Vệt đao cam vẽ liền trong khung của Chu Dã được phủ mực đen lúc ra chiêu bằng tấm `hoa_dai_dao_vet_muc.png` (`tools/tach_vet_dao.gd` tạo; `phu_vet()` trong `nhan_vat.gd`). Hình gốc và đòn J, K giữ nguyên. Sửa `hoa_dai_dao_combo.png` thì chạy lại công cụ này.
- Tiêu, cả năm chiêu và đòn J, nam và nữ (31/12/2026): đuôi mực đen viền cam, bóng tiêu đen, tia mài phun ra như đá mài; lúc nổ thành một phi tiêu mực lớn rồi tách từng cánh (nam bốn cánh thẳng, nữ năm cánh cong). Bỏ quầng lửa quanh phi tiêu, cột lửa, chớp xanh lúc trúng đòn; giữ ngọn lửa nhỏ dưới đất. Bánh xe lửa (K) chưa đổi.
  - Vẽ bằng mã, không có hình mới: `chien_dau/ve_tieu.gd` với `net_tieu.gdshader` (nét mực), `tia_mai.gdshader` (tia bay), `cung_muc.gdshader` (lưỡi mực cong), `no_tieu.gdshader` (phi tiêu mực lúc nổ). Phác thảo gốc: `gen_ai/phac_thao_hieu_ung/tieu_1/phac_canh_6.gd.txt`.
- Gậy, cả năm chiêu, nam và nữ (31/12/2026): cành sống có lá quét, bổ, vươn ra từ tay; bóng gậy đổ mực theo sau; dây leo quấn chân; lá và cánh hoa rơi. Nam mực nâu gỗ viền lá non, cánh hoa hồng; nữ mực lam lục viền ngọc, cánh hoa trắng. Bỏ rễ gai, bụi cây, vành rễ, vệt gió xanh và chớp xanh dương trong chiêu. Đòn J ngoài lúc Ra Lá giữ vệt vung cũ, chỉ đổi dây trói chân cho giống chiêu.
  - Vẽ bằng mã: `chien_dau/ve_gay.gd` (con của `gay_song.gd`, dùng lại bút của `ve_tieu.gd` với bảng màu riêng), `gay_net.gdshader` (cành và bóng gậy), `but_gay.gdshader` (nét bút đầu gậy kéo ra). Hình `gs_{nam,nu}_{tron,canh}.png` do `tools/ve_gay_lon.gd` vẽ. Phác thảo gốc: `gen_ai/phac_thao_hieu_ung/gay_4/`; mã cũ: `luu_truoc_khi_ve_lai/gay/`.
- Cung, cả năm chiêu và mũi tên đòn J, nam và nữ (31/12/2026, phác thảo từng chiêu một, người dùng chọn): **mộc độc cung**, tên gỗ tẩm nhựa độc. Trúng tên thì nhựa phủ dần lên người quái rồi ăn mòn, dưới chân thành hố, mỗi nhịp mất máu bốc một cụm hơi. Người dùng thấy bộ trước nghiêng về bồ công anh của nữ trong khi nam là muôn thú, nên bộ chung bỏ cả hai: không hạt bồ công anh, không thú, không lá, không dây leo. Cũng bỏ hết bầu gỗ, nang nhựa đã thử giữa chừng; thay bằng rất nhiều mũi tên bay sau lưng.
  - Tên luôn bay thẳng, không lượn, không quay. Mũi tên, cây cung vẫn đúng như cái đang cầm (bảng `CUNG` trong `ve_cung.gd`), màu nhựa chung cho cả hai (`DOC` trong `ve_cung_doc.gd`).
  - Vẽ bằng mã: `chien_dau/ve_cung_doc.gd` (con của `ve_cung.gd`), `nhua_phu.gdshader` (nhựa phủ theo hình con quái), `nhua_vung.gdshader` (hố, đốm nhựa). Ô chiêu `ui/hud/kn_cung_doc_1..5.png` do `gen_ai/phac_thao_hieu_ung/cung_doc_1/ve_o_chieu.py` vẽ. Phác thảo gốc cùng thư mục. Không dùng AI.
  - Đòn K của mọi phái sau này sẽ bỏ (người dùng nói 31/12/2026): không vẽ lại, không sửa hình đòn K nữa.
- Hiệu ứng phải đi theo vũ khí đang cầm (người dùng chốt 31/12/2026). Gậy khai hình và màu ở một chỗ: bảng `VU_KHI` trong `ve_gay.gd`, Cung ở bảng `CUNG` trong `ve_cung.gd`, Giáo ở bảng `GIAO` trong `ve_giao.gd`; Đàn làm theo mẫu này. Chưa có: vũ khí trong tay còn vẽ dính vào khung người, cây lớn trong tay là hình cố định, màu Tiêu còn cố định.
- Giáo (duyệt từng chiêu và đưa vào game 31/12/2026): thép trắng hai mặt sáng tối viền mực xanh, tua đỏ (nam) hoặc trắng (nữ), không lính, không bụi vàng, không rồng.
  - Vẽ bằng mã: `chien_dau/ve_giao.gd` (con của `ve_cung.gd`; vũ khí khai ở bảng `GIAO`), dáng người `tu_the_giao.gd` chọn lại từ khung có sẵn, tấm cầm thương một tay `kim_giao(_nu)_mot_tay.png` ghép từ khung cũ. Phác thảo và công cụ ghép: `gen_ai/phac_thao_hieu_ung/giao_1/`. Không dùng AI.
  - Tia sét trên cây thương: `giao_loi.gdshader`, chỗ cây giáo trong từng khung nằm ở bảng `giao_cho.gd` (`do_giao.py` đo; thay hình người thì đo lại).
- Rìu (duyệt từng chiêu và đưa vào game 31/12/2026): đất đá bị rìu chẻ ra, đá đúng kiểu đá trong map; chiêu 5 cây rìu đá khổng lồ làm chính. Xem mục Rìu bên dưới.
- Chưa ưng sau hai lần phác thảo: Đàn; game vẫn dùng hình cũ.
- Số sát thương cả game (chốt 31/12/2026, `chien_dau/so_sat_thuong.gd`): đòn thường vàng; chí mạng đỏ, có chùm gai nổ sau số; sát thương chuẩn trắng, có tấm giáp nứt đôi sau số. Độc, cháy, dòng nước theo giây giữ màu riêng, đừng dùng màu trắng.
- Phác thảo nằm ở `gen_ai/phac_thao_hieu_ung/` (chỉ trên máy).

Ô 1, 2, 3 đánh gần, ô 4 đánh xa, ô 5 buff (phái đánh xa: ô 1 tới 4 đều xa). (đơn) = một con, (bầy) = nhiều con.

## Mỗi phái một lối chơi riêng (người dùng chốt 30/12/2026)
Bản đầu bị chê "các chiêu na ná nhau": phái nào cũng một chiêu đơn, vài chiêu vùng, một chiêu bay, một chiêu buff; người chỉ vung một cái rồi xong. Vì vậy làm lại từng phái, mỗi phái một lối chơi:
Kiếm nuôi kiếm bay (đã làm) · Giáo thương nhanh và nặng: tăng tốc đánh, tăng tốc chạy, cây thương mang sét phá giáp (đã làm) · Cung là mộc độc cung, tên tẩm nhựa ăn mòn, bắn liên thanh và bắn xuyên (đã làm) · Gậy là cây sống, đánh trúng thì lớn dần (đã làm) · Trượng một hơi thở, cướp hơi của quái để hồi máu (đã làm) · Quạt là mắt xoáy, cuốn quái quay quanh mình (đã làm) · Đao là biển lửa, nhát nào cũng để lại vệt lửa trên đất (đã làm) · Tiêu là hồi tiêu, phi tiêu ném ra cắm lại cháy, gọi về thì cứa xuyên lưng địch (đã làm) · Rìu chẻ đất dựng đá: thành đá, giáp đá đỡ đòn rồi nổ ra trả lại, cuối cùng là cây rìu khổng lồ (đã làm) · Đàn gảy ra nốt nhạc bằng đá: khuông nhạc hộ thân, chuông úp cả bầy, cuối cùng là bàn tay đá khổng lồ gảy đàn (đã làm).
Bảng bên dưới: cột Trượng còn ghi bản cũ.
Từ phái Đao trở đi (30/12/2026): lấy luôn hướng chung nhất cho cả nam lẫn nữ làm bộ gốc, không cần hỏi chọn; hướng nghiêng về một người thì ghi lại làm nhánh tiến hóa.

### Kiếm: nuôi kiếm bay (`chien_dau/kiem_tran.gd`, `chien_dau/chieu_moi_kiem.gd`)
Tối đa sáu thanh xoè sau lưng. Còn kiếm thì từng thanh tự bay đi đâm quái trong 7,5 m (con đang nhắm trước, không đụng thú hiền) rồi quay về; càng nhiều kiếm mỗi nhát càng đau. Trên đầu người đếm số kiếm và số giây còn lại, hết giờ kiếm tan.
1. Xuyên Liêm (gần, đơn): lướt xuyên địch, để lại một thanh kiếm chỗ xuất phát. Trong 2,6 giây bấm 1 lần nữa thì vụt về chỗ kiếm, chém ngược một đường, không tốn chân khí. Thêm 1 kiếm, giữ ít nhất 8 giây.
2. Loạn Vũ Kim Tuyến (gần, đơn): người biến mất (không trúng đòn), bảy bóng kiếm chém từ khắp phía, hiện ra sau lưng địch rồi vết chém cuối mới bung. Thêm 2 kiếm, giữ ít nhất 8 giây.
3. Kiếm Ảnh Tùy Thân (buff): bốn thanh trồi lên từ đất, ở lại 12 giây; trong lúc đó mỗi đòn J gọi thêm một thanh.
4. Phong Luân Kiếm (gần, bầy): đàn kiếm (ít nhất 4) xoay quanh người 3,2 giây, vẫn đi lại và đánh J được.
5. Nhất Kiếm Phân Sơn (xa, bầy, mạnh nhất): cả đàn nhập thành một thanh khổng lồ bổ dọc đường dài; sức đánh 4 + 1 cho mỗi kiếm, thanh dài thêm. Dùng hết kiếm.

### Giáo: thương thép (`chien_dau/chieu_moi_giao.gd`, `than_toc.gd`, `loi_thuong.gd`, `don_giao.gd`)
Chung cho nam và nữ.
Đòn thường: J chọc, JJ quét vòng trước mặt, JJJ chọc liên thanh năm nhát rồi một nhát kết xuyên hàng. J, JJ đứng yên mà đánh, chỉ JJJ lướt một đoạn ngắn lúc lấy đà.
1. Bách Thương (đơn): mười nhát đâm liền tay xoè như quạt, một nhịp sau mọi lỗ thủng cùng bung.
2. Quét Ngang Nghìn Quân (gần, bầy): quét một vòng gom lại, vặn người quét ngược một vòng lớn; đường chém treo giữa không rồi mới xé toạc.
3. Thần Tốc (buff): 12 giây đánh nhanh gấp 1,6, chạy nhanh gấp 1,4, đòn J thêm vệt đâm phụ. Có đếm giờ.
4. Truy Phong (xa, bầy): cầm thương một tay khom người thủ thế, lao xuyên cả hàng, để lại tàn ảnh; tàn ảnh tắt tới đâu nổ gọn tới đó.
5. Thương Phá Giáp (bầy, mạnh nhất): hất cả bầy lên trời, nhảy theo, nhận sét vào mũi thương rồi vụt cả bầy xuống đất. Cú vụt là sát thương chuẩn. Sau đó 10 giây cây thương mang tia sét: đòn J ra sát thương chuẩn, mạnh gấp 1,3.

Ba bản Giáo trước cất kho, không xoá: `chieu_moi_giao_ban2.gd` + `doi_linh.gd`, `bong_linh.gd` (quân trận, bóng lính đánh cùng; bật lại bằng `GIAO_BAN2` trong `kho_chieu_moi.gd`), `chieu_moi_giao_da.gd` + `da_giao.gd` (lấy đà, bật lên trời; `GIAO_DA`) và `chieu_moi_giao_ban1.gd` (bản chơi thử đầu).

### Cung: mộc độc cung (`chien_dau/chieu_moi_cung.gd`, `chien_dau/dan_ten.gd`, `chien_dau/ten_thang.gd`)
Chung cho nam và nữ. Chiêu nào trúng cũng làm quái ngấm độc 3 giây, mỗi nửa giây 0,05 sức đánh.
1. Bắn Liên Thanh (đơn): đứng bắn bốn mũi liền tay vào một con (0,35 mỗi mũi), mũi thứ năm lớn xuyên qua nó (1,2), trúng cả con phía sau (0,9) trong 11 m.
2. Bắn Xuyên (bầy): giương lâu, một mũi lớn đâm thủng cả hàng dài 14 m, rộng 1,3 m mỗi bên (1,6, choáng 1,3 giây). Mỗi con bị cắm lại một chùm ba mũi, nhựa dâng dọc thân tên rồi nổ nối nhau từ gần ra xa (0,9).
3. Đàn Tên Độc (buff): 12 giây có mười sáu mũi tên chờ sau lưng, đi theo người. Mỗi đòn J, K phóng thêm ba mũi vào quái trước mặt (0,5 mỗi mũi; trước mặt chỉ có một con thì 0,25, hai con thì 0,375). Con nào dính đủ ba mũi thì bị ăn mòn.
4. Mưa Tên Nhựa (bầy): tám mũi vút lên trời, 26 mũi rơi xuống ghim cả bầy trong 4,2 m (mỗi con ba mũi, 0,35 mỗi mũi). Một nhịp sau mọi mũi cùng phụt nhựa (1,7), quái đi loạng choạng 2,6 giây.
5. Bão Tên (bầy, mạnh nhất): vòm 48 mũi tên hiện ra sau lưng, trói chân cả bầy phía trước rồi xả 56 mũi chia đều các con (cứ ba mũi 0,25), cả đàn lùi lại lấy đà rồi phóng hết một lượt (4,0 mỗi con, hất lên). Xong mà chiêu 3 còn giờ thì đàn tên của chiêu 3 hiện lại.

Bản Cung trước cất kho, bật lại trong `kho_chieu_moi.gd`: `CUNG_BAN1` (`chieu_moi_cung_ban1.gd`, bản chơi thử đầu), `CUNG_BAN2` (`..._ban2.gd`, tên bay lượn vòng), `CUNG_BAN3` (`chieu_moi_cung_ban3.gd` + `gio_hat_ban3.gd` + `tu_the_cung_ban3.gd`, hạt bồ công anh, tên bay thẳng).

### Gậy: gậy sống (`chien_dau/gay_song.gd`, `chien_dau/chieu_moi_gay.gd`, `chien_dau/tu_the_gay.gd`)
Theo truyện Kha Trì: cây gậy khô bảy năm rồi đâm chồi (gậy của Đỗ Linh Chi là trúc). Đòn J, K và chiêu trúng quái thì nhựa dâng, gậy lớn qua ba bậc: gậy trơn, đâm chồi, thành cây. Gậy dài tới đâu đòn với tới đó: J, K từ 2,8 m lên 3,7 rồi 4,8 m, đứng xa hơn mà quất chứ không lao sát tới; năm chiêu rộng thêm 22% rồi 50% (chiêu 5 thêm một nửa chừng ấy). Càng lớn càng nặng (10% rồi 25%, tính cả chiêu); gậy thành cây thì nhát J thứ ba trói chân. Năm giây không đánh trúng ai thì gậy nhỏ lại dần.
1. Bàn Căn Tảo Địa (gần, bầy): quét gậy sát đất một vòng; ai bị quét qua thì ngã và bị quấn chân 1,8 giây.
2. Bổ Thân Cây (gần, đơn): nhảy lên, gậy phình thành thân cây bổ xuống, choáng 2,2 giây.
3. Ra Lá (buff): 10 giây gậy lớn hết cỡ, mỗi cú J, K quất thêm một cành lá lớn trước mặt, xa 5,6 m, làm chậm.
4. Vươn Cành (xa, đơn): gậy mọc dài tới 8 m, đầu gậy ra cành móc lấy địch rồi co lại, lôi về trước mặt.
5. Vạn Mộc Hồi Xuân (gần, bầy, mạnh nhất): dộng gậy, chồi đâm lên hất cả bầy, rồi vung cả cổ thụ một vòng đập văng.

Hiệu ứng chiêu: xem mục "Vẽ lại hiệu ứng". Hình cây ghép từ hiệu ứng cũ (`tools/ve_gay_song.gd`, `gs_go_*`, `gs_cay`, `gs_day`) còn cất, không dùng nữa. Cây gậy lớn dần thì `tools/ve_gay_lon.gd` tự vẽ, đúng kiểu và màu cây gậy trong tay người, che trọn cây gậy cũ, bàn tay vẽ lại nằm ngoài. Không dùng AI. Vệt vung của đòn J (`vet_gay.gd`) dài đúng bằng tầm đánh. Chỗ cây gậy trong từng khung người đo sẵn bằng `tools/do_gay.gd` → `gay_cho_<bộ>.gd`: thay hình người thì đo lại. Bản Gậy trước cất kho: `chieu_moi_gay_ban1.gd` (`GAY_BAN1` trong `kho_chieu_moi.gd`).

### Trượng: một hơi thở (`chien_dau/chieu_moi_truong.gd`, `chien_dau/hoi_tho.gd`, `chien_dau/tu_the_truong.gd`)
Theo truyện Giang Trạm (học đánh dưới đáy hồ, mỗi trận chỉ có một hơi) và Nguyệt Triều (trăng kéo nước lên xuống). Quái dính nước có ba bọt khí trên đầu. Mỗi đòn trúng (cả J, K) vỡ một bọt; bọt trôi về người, mỗi bọt hồi 1,3% máu. Hết bọt thì sặc nước: đau thêm 1,5 lần sức đánh, đứng ôm cổ 1,5 giây (trùm bằng nửa), ba giây sau mới có lại hơi. Tám giây không dính nước thì quái lấy lại hơi. Quái gục thì hơi còn lại trôi hết về người. Hồi dồn tối đa 30% máu, sau đó mỗi giây được thêm 5%.
1. Không Thừa Một Ly (đơn): tia nước mảnh, thẳng, vỡ liền hai bọt.
2. Dìm Xuống Đáy (bầy): khối nước rộng 3 m chụp 2,9 giây, quái chậm, cứ gần một giây vỡ một bọt.
3. Nín Thở (buff): hồi ngay 8% máu; 10 giây có màn nước đỡ 35% sát thương, bọt hồi gấp đôi.
4. Bong Bóng Giam (đơn): nhốt một con vào bong bóng, nhấc lên 1,7 giây, bóng vỡ là sặc; con bên cạnh cũng vỡ một bọt.
5. Đáy Hồ Dâng Lên (bầy, mạnh nhất): vùng 4,8 m ngập nước, quái nổi lềnh bềnh mất hơi, trăng soi mặt nước, nước rút thì cả bầy sặc; mỗi con thêm 10% sát thương, tối đa 80%.

Người dùng đã chơi thử và chốt, không sửa nữa (30/12/2026). Khối nước (`khoi_nuoc.gd`), bong bóng (`bong_nuoc.gd`) vẽ bằng shader; bọt khí do `tools/ve_bot_khi.gd` vẽ. Không dùng AI. Bản Trượng trước cất kho: `chieu_moi_truong_ban1.gd` (`TRUONG_BAN1`).

**Hai nhánh tiến hóa để dành** (người dùng chốt 30/12/2026: bộ trên là bộ gốc, hai hướng này làm nhánh sau):
- **Hai Chiều Con Nước** (nghiêng về Nguyệt Triều): dưới chân có con nước lên hoặc xuống, mỗi chiêu đổi chiều. Lên thì đẩy và gây đau, xuống thì kéo lại và hồi máu. 1 Lưỡi Trăng (chém xuyên / bay về hồi máu), 2 Vỗ Bờ (đẩy ngã / kéo bầy lại), 3 Trăng Rằm (10 giây ra cả hai mặt), 4 Xoáy Ngầm (hất lên / hút xuống giữ chân), 5 Triều Cường (biển rút cạn rồi sóng cao đổ xuống).
- **Long Vương Huyệt** (nghiêng về Giang Trạm): một con rồng nước bơi quanh người, chiêu là lệnh cho rồng, cắn được nhiều thì to ra rồi về nhả nước hồi máu. 1 Rồng Đớp, 2 Rồng Lượn, 3 Rồng Cuộn (buff), 4 Rồng Quấn, 5 Rồng Thức Giấc.

### Quạt: mắt xoáy (`chien_dau/chieu_moi_quat.gd`, `chien_dau/mat_xoay.gd`, `chien_dau/tu_the_quat.gd`)
Theo truyện Lam Tuyền (bị xoáy nước cuốn mà không xây xát) và Tạ Lãng (bẻ lái vào giữa bão). Người là tâm xoáy. Quái bị quạt trúng thì bị cuốn quay quanh người cách 2,35 m, không đánh được, đi đâu theo đó. Hai con va nhau thì cùng đau và đổi tốc độ; quệt trúng con đứng ngoài thì con ấy bật ra; vướng tường, cột thì dội ngược chiều. Mỗi nửa giây nước cứa một nhát và hồi máu: con đầu 1%, mỗi con thêm 0,5%. Một con bị quay lâu nhất 4,2 giây rồi văng ra, 2,6 giây sau mới cuốn lại được. Quá 6 con thì có vòng ngoài quay ngược chiều. Trùm và con cắm rễ đứng yên, chỉ bị nước cứa. J thứ ba và K cũng cuốn; đánh con đang quay thì xoáy nhanh thêm. Hồi dồn tối đa 30% máu, sau đó mỗi giây được thêm 5%.
1. Phẩy Quạt (gần, đơn): lướt xuyên qua một con, cuốn nó theo.
2. Thuận Dòng (gần, bầy): múa một vòng, hút cả bầy trong 4,6 m vào, ba nhịp, xoáy nhanh dần.
3. Mắt Bão (buff): 10 giây xoáy tự hút quái trong 4,6 m, không văng ra, hồi gấp đôi; trên đầu có đếm giây.
4. Buông Tay (xa): văng một con đang quay vào con ở xa, quệt trúng con nào con ấy ngã. Chưa có con nào quay thì phẩy một xoáy nhỏ đi bắt con ở xa (tới 11 m) lôi về.
5. Lốc Vân Đảo (bầy, mạnh nhất): lốc nước cuốn cả bầy trong 5 m lên quay tít rồi cùng giáng xuống; mỗi con thêm 12% sát thương, tối đa 8 con.

Người dùng đã chơi thử và chốt (30/12/2026). Mặt xoáy, vách nước (`xoay_nuoc.gd`, `xoay_dia.gdshader`, `xoay_vach*.gdshader`) vẽ bằng shader, uốn theo đất dốc; không dùng AI. Bản Quạt trước cất kho: `chieu_moi_quat_ban1.gd` (`QUAT_BAN1`).

**Hai nhánh tiến hóa để dành:**
- **Có Vay Có Trả** (nghiêng về Lam Tuyền): máu vừa mất hoá thành giọt nước quay quanh người 5 giây, đánh trúng quái thì giọt về thành máu và bắn trả kẻ đã đánh. 1 Trả Đòn, 2 Nước Cuốn Tay, 3 Soi Mặt Hồ (buff), 4 Sóng Dội, 5 Trả Cả Vốn Lẫn Lời.
- **Ném Ra Phải Về** (nghiêng về Tạ Lãng): quạt rời tay, nảy qua quái rồi về chỗ mình đứng, bắt được thì hồi máu và lần ném sau mạnh hơn. 1 Quạt Én, 2 Trăm Lượt Sóng, 3 Gió Thuận (buff), 4 Ra Khơi, 5 Bốn Mươi Trận Thua.

### Đao: biển lửa (`chien_dau/chieu_moi_dao.gd`, `chien_dau/bien_lua.gd`, `chien_dau/tu_the_dao.gd`)
Theo truyện Đan Hà (chín lần bỏng, lần thứ mười đi qua được biển lửa) và Chu Dã (đao mẻ, càng đánh càng hăng). Nhát đao nào, kể cả J và K, cũng để lại vệt lửa trên đất vài giây. Quái đứng trong lửa: mỗi nửa giây bỏng một nhát, mỗi giây thêm một tầng cháy (tối đa 5). Mình đứng trong lửa không sao: chạy nhanh hơn 25%, chiêu mạnh hơn 20%. Các vệt lửa khép thành vòng thì khoảng đất bên trong bùng lên (2,4 sức đánh, hất nhẹ). Lửa tối đa 260 đốm, tắt khi mình đi xa quá 25 m.
1. Bước Qua Lửa (gần, đơn): lướt chém xuyên một con, kéo theo đường lửa dài 6 giây.
2. Khép Vòng (gần, bầy): mũi đao kéo lửa chạy một vòng 3,1 m quanh mình, khép lại là bùng.
3. Lần Thứ Mười (buff): 10 giây đi tới đâu lửa mọc tới đó, lửa đốt gấp đôi, J cộng thêm tầng cháy; trên đầu có đếm giây.
4. Lửa Bò (xa): bổ đao, lửa bò sát đất tới con ở xa (11 m); chạm vệt cũ thì cả vệt ấy cháy bùng lại.
5. Cả Biển Cùng Cháy (bầy, mạnh nhất): mọi vệt lửa trong 13 m bay về lưỡi đao, nhảy bổ xuống nổ tung, rồi hai nhát chữ thập; càng nhiều lửa càng đau (4,4 tới 7,5 sức đánh), xong để lại một vũng lửa mới.

Lửa vẽ bằng shader (`lua_ngon.gdshader`, `lua_than.gdshader`), uốn theo đất dốc; nét chém, mực bắn xem mục "Vẽ lại hiệu ứng"; không dùng AI. Đan Hà dùng khung của bộ chiêu cũ, Chu Dã dùng khung đòn J, K (khung chiêu cũ của Chu Dã tay không). Bản Đao trước cất kho: `chieu_moi_dao_ban1.gd` (`DAO_BAN1`).

**Hai nhánh tiến hóa để dành:**
- **Chung Một Sợi Xích** (nghiêng về Chu Dã): nối các con quái bằng một sợi xích lửa, một con đau thì cả dây cùng đau, lửa bò theo dây. 1 Lưỡi Sứt, 2 Giật Xích, 3 Không Biết Dừng (buff: 10 giây, càng mất máu đánh càng mạnh, không bị đẩy lùi), 4 Quăng Xích, 5 Trận Thứ Một Trăm.
- **Lửa Cũng Thở** (nghiêng về Đan Hà): lửa trên người quái phồng xẹp theo nhịp, chém đúng lúc phồng thì nổ và lan. 1 Nhắm Mắt Bước Vào, 2 Hai Nhát Chéo, 3 Nín Lửa (buff: 8 giây lửa luôn ở đỉnh), 4 Thổi Tàn, 5 Phượng Hoàng Dang Cánh.

### Tiêu: hồi tiêu (`chien_dau/chieu_moi_tieu.gd`, `chien_dau/hoi_tieu.gd`, `chien_dau/tu_the_tieu.gd`)
Theo truyện Dạ Ảnh (tập bắt tiêu trước khi tập ném, ném đi đâu cũng gọi về được) và Nhật Sa (phi tiêu đi trọn một vòng, về từ phía họ quên nhìn). Phi tiêu ném ra không mất: xuyên qua quái, cắm xuống đất phía sau và cháy ở đó 12 giây, con nào đứng sát (1,25 m) thì bỏng; có vệt tàn lửa nối từ phi tiêu về tay để biết đường bay về. Gọi về hoặc đi ngang (1,5 m) thì phi tiêu bay thẳng về tay, cứa mọi con nằm giữa đường; hết 12 giây không ai nhặt thì nguội rồi tan.

**Nhặt tiêu** (người dùng chốt 31/12/2026): mỗi phi tiêu từ dưới đất về được tới tay làm mọi chiêu đánh mạnh thêm 8%, cộng dồn tới 8 cái là +64%; mỗi lần nhặt thì tính lại 12 giây, hết giờ mất hết. Trên đầu hiện "Tiêu ×5 +40%". Phi tiêu ném ra rồi tự bay về (chiêu 2, chiêu 3, phi tiêu kèm J) không tính. J, K và lửa cháy không được cộng. Số nằm ở `R_NHAT`, `THEM`, `LAU_NHAT` trong `hoi_tieu.gd`.

 Chiêu nào bấm lẻ cũng trọn một đòn; đứng sao cho bầy quái nằm giữa mình và phi tiêu cắm sẵn thì được thêm. Tối đa 8 cái; bắt được mỗi cái hồi 1,5 chân khí; J thứ ba để lại thêm một cái; đi xa quá 25 m thì phi tiêu mất.
1. Ghim Lửa (đơn): phi tiêu lớn ghim vào một con, khoan năm nhát trong 0,75 giây (nó đứng im), nổ lan ra mấy con sát bên rồi bật về tay. Khoảng 4,8 sức đánh; để lại hai phi tiêu cắm sau lưng nó.
2. Năm Ngả Cùng Về (bầy): xoè năm phi tiêu thành hình quạt, tới nơi xoáy một nhịp rồi tự bay về, cứa cả bầy hai lượt. Cái nào đang cắm sẵn thì về cùng và tính là nhặt: đây là chiêu gom tiêu.
3. Tay Không Bắt Tiêu (buff): vừa bật thì gọi hết phi tiêu dưới đất về tay, ném ba phi tiêu quét quanh người (4,2 m); 10 giây sau đó mỗi đòn J ném thêm hai phi tiêu, K ném thêm bốn, tự lượn về tay. J mạnh hơn khoảng một nửa; lửa cháy dưới chân, trên đầu đếm giây.
4. Trọn Một Vòng (bầy): phi tiêu lớn lượn hai vòng quanh bầy, để lại bốn phi tiêu bốn phía.
5. Vạn Tiêu Quy Tâm (bầy, mạnh nhất): mọi phi tiêu bay lên vây thành vòng rồi cùng lao vào giữa; phi tiêu đang cắm cũng bay lên cùng và tính là nhặt nên càng nhiều càng đau (4,4 tới 7,2 sức đánh), nổ xong cắm lại quanh đó nên gọi về được ngay.

Hình phi tiêu dùng hình có sẵn; không dùng AI. Hai người đều dùng khung của bộ chiêu cũ. Bản Tiêu trước cất kho: `chieu_moi_tieu_ban1.gd` (`TIEU_BAN1`, bản chơi thử đầu) và `chieu_moi_tieu_ban2.gd` + `hoi_tieu_ban2.gd` (`TIEU_BAN2`, chiêu 1 chỉ cắm, chiêu 2 chỉ gọi về). Lưu ý khi thêm hiệu ứng: hình tự phát sáng (`phat`) đứng cạnh đèn mạnh thì đừng để quá 1, quá thì hình ngả xanh lá.

**Hai nhánh tiến hóa để dành:**
- **Lửa Trong Bóng** (nghiêng về Dạ Ảnh): không ai thấy người ném, mình nhảy tới chỗ phi tiêu đang cắm, đánh từ sau lưng thì đau hơn. 1 Tiêu Không Tiếng, 2 Đổi Chỗ Với Bóng, 3 Tắt Đèn (buff: 8 giây quái mất dấu mình, đòn đầu tiên rất đau), 4 Bóng Nào Cũng Có Lửa, 5 Đêm Không Người Ném.
- **Báo Trước Bốn Phía** (nghiêng về Nhật Sa): báo trước chỗ sẽ ném, quái còn đứng trong vạch báo thì đau gấp bội, càng bị vây đông càng mạnh. 1 Nói Trước Một Câu, 2 Bốn Phương Cùng Lúc, 3 Đứng Giữa Vòng Vây (buff: 10 giây, mỗi con quanh mình thêm sức đánh), 4 Phía Họ Quên Nhìn, 5 Mặt Trời Giữa Sa Mạc.

### Rìu: chẻ đất, dựng đá (`chien_dau/chieu_moi_riu.gd`, `chien_dau/ve_riu.gd`)
Nam nữ chung, phác thảo từng chiêu một và người dùng chọn (31/12/2026). Đứng yên mà bổ, chỉ chiêu 1 bước tới cho vừa tầm. Phái đỡ đòn: chiêu 1, 2, 3, 5 cho khiên, chiêu 2, 3 khiêu khích.
1. Rẽ Sóng Đá (đơn): bóng rìu núi bổ xuống, đất đá rẽ sang hai bên. Con đang nhắm chịu 4,5 sức đánh, choáng 1 giây; con đứng cạnh chịu 1,5 và bị xô sang bên. Khiên 4% máu.
2. Thành Đá (bầy): nện rìu, vòng cột đá trồi quanh mình hất bầy quái ra (1,1), gần một giây sau tảng trên bắn tung ra ngoài (1,2, choáng 0,7 giây). Khiên 9% máu, thêm 2% mỗi con trúng (tối đa bốn con); quái trong 6,5 m bị khiêu khích 4 giây.
3. Giáp Đá (buff, 10 giây): phiến đá ôm quanh người, khiên 28% máu, đau ít đi 40%, quái trong 7 m bị khiêu khích 5 giây. Ai đánh thì một phiến bật ra, đá trồi dưới chân nó (1 sức đánh, 0,4 giây một lần). Hết giờ cả giáp nổ tung (2).
4. Vực Khép Núi Mọc (bầy, xa): đất toác thành vực dài 9 m nuốt quái (1,3), vực sập từ gần tới xa, sập tới đâu núi đá mọc lên hất quái tới đó (2,7, choáng 1 giây), ngọn cuối lớn nhất đánh thêm quanh nó (1,4), rồi cả dãy đổ theo hướng đánh.
5. Khai Thiên Phủ (bầy, mạnh nhất): giơ rìu, trời tối lại, đất đá bay lên tụ thành cây rìu khổng lồ dựng thẳng lên trời (quái trong 11 m đứng choáng), một nhát bổ xuống toác đôi mặt đất dài 14,5 m, rộng mỗi bên 3,4 m: 7 sức đánh, choáng 1,6 giây, khiên 12% máu. Máy quay lùi ra lúc rìu dựng (`xa_chieu` trong `canh/may_quay.gd`).

Tảng đá và cây rìu lớn là khối thật dựng bằng mã trong `ve_riu.gd` (theo cách `tools/hoa_dien.py` dựng đá các map, phủ vân đá Thạch Sơn Phái `riu_van_da.png`, `riu_van_lon.png`), không dùng AI. Khung người mượn từ đòn thường. Mấy mảnh khiên vàng bay quanh người tắt riêng cho phái này (khóa `khien_an`). Ô chiêu `ui/hud/kn_riu_da_1..5.png` do `gen_ai/phac_thao_hieu_ung/riu_1/ve_o_chieu.py` vẽ.
Cất kho: `RIU_BAN1` (`chieu_moi_riu_ban1.gd`, bản chơi thử đầu), `RIU_BAN2` (`chieu_moi_riu_ban2.gd`, dựng cột đá, chiêu 4 là tảng đá lăn), `RIU_BAN3` (`chieu_moi_riu_ban3.gd`, `tu_the_riu_ban3.gd`, `dung_da.gd`: dựng cột đá quanh mình, đòn J bổ vỡ thì đá văng).

**Hai nhánh tiến hóa để dành:**
- **Mỗi Ngày Một Nhát** (nghiêng về Nghiêm Thạch): đứng nhìn càng lâu, đỡ càng nhiều thì nhát kế càng nặng. 1 Nhìn Thớ Đá, 2 Đỡ Hai Mươi Nhát, 3 Nín (buff: 6 giây chỉ đỡ, dồn hết vào nhát sau), 4 Vết Nứt Đi Xa, 5 Chẻ Đôi.
- **Bò Thắng Nhau Bằng Chân** (nghiêng về Kiều Mãn): không ai xô nổi, còn mình thì xô được cả bầy; đẩy quái vào vách đá thì đau gấp bội. 1 Húc Thẳng, 2 Gót Lún Đất, 3 Lùi Một Bước (buff: lùi rồi húc lại, càng bị dồn càng khỏe), 4 Quăng Qua Vai, 5 Bầy Trâu Qua Đồng.

### Đàn: nốt nhạc đá (`chien_dau/chieu_moi_dan.gd`, `chien_dau/ve_dan_da.gd`, `chien_dau/tu_the_dan.gd`)
Nam nữ chung, phác thảo từng chiêu một và người dùng chọn (31/12/2026): tiếng đàn thành nốt nhạc tạc bằng đá đất vàng. Đứng xa mà gảy, không lao tới. Dây tơ, cát, chữ Hán đã thử và bỏ.
1. Ngũ Âm Ấn (đơn): bốn nốt đá nện quanh con quái, khóa Sol lớn dập vào giữa rồi cả năm cùng vỡ, hất nó lên. Khoảng 5,2 sức đánh, choáng 1,2 giây.
2. Vuốt Dây (bầy): vuốt đi rồi vuốt lại, hai lượt năm nốt bắn xoè như quạt, tới 7 rồi 7,8 m. Nốt vỡ văng trúng cả con đứng sát bên (2 m); lượt đi 0,9, lượt về 1,7 và hất lên, mỗi lượt một con chịu nhiều nhất hai nốt.
3. Khuông Nhạc Đá (buff, 10 giây): năm dòng kẻ bằng đá vòng quanh chân, sáu nốt đứng trên đó. Khiên 25% máu, đau ít đi 35%, quái trong 8 m bị khiêu khích 5 giây. Đòn J trúng thì một nốt bật đi nện thêm (0,55) rồi mọc lại; ai đánh mình thì bị ném trả một nốt lớn (1 sức đánh, 0,4 giây một lần). Hết giờ cả khuông nổ tung (1,8).
4. Chuông Đá (bầy, xa): chuông đá úp cả bầy (tới tám con dồn vào giữa), ba nốt đá gõ ba tiếng, chuông vỡ. Khoảng 4,6, choáng 1 giây.
5. Địa Thủ Gảy Đàn (bầy, mạnh nhất): cây đàn đá trồi lên đỡ cả bầy (tới mười con), bàn tay đá khổng lồ phá đất chui lên, gảy năm dây, mỗi dây hất cả bầy nảy lên, rồi giơ cao giáng cả lòng bàn tay xuống đập nát cây đàn. Khoảng 7 sức đánh (cộng các nhịp), choáng 1,5 giây, khiên 12% máu.

Nốt nhạc, chuông, cây đàn, bàn tay là khối thật dựng bằng mã, phủ vân đá của map, không dùng AI. Khuôn nốt `dan_not_48/72/100.png` do `gen_ai/phac_thao_hieu_ung/dan_1/ve_not.py` vẽ; ô chiêu `ui/hud/kn_dan_da_1..5.png` do `ve_o_chieu.py` cùng thư mục vẽ. Khung người lấy từ bộ chiêu cũ. Khóa `khien_an`: không vẽ mấy mảnh khiên vàng quanh người.
Cất kho: `DAN_BAN1` (`chieu_moi_dan_ban1.gd`, bản chơi thử đầu), `DAN_BAN2` (`chieu_moi_dan_ban2.gd`, `tu_the_dan_ban2.gd`, `day_dan.gd`: buộc dây đàn vào bầy quái, đánh một con cả chuỗi đau).

**Hai nhánh tiến hóa để dành:**
- **Gảy Ngược Gió** (nghiêng về Cao Tịch): gảy một dây thật mỏng thật xa, càng gảy liền không nghỉ thì lưỡi âm càng sắc. 1 Cầm Âm Trảm, 2 Cờ Đứt Đôi, 3 Sáu Năm Trên Cao Nguyên (buff: đứng yên gảy, mỗi tiếng sắc thêm), 4 Bảy Dây Đứt, 5 Âm Sát.
- **Khúc Thứ Mười Ba** (nghiêng về Phù Dao): đàn bướm vàng, đổi thứ tự chiêu thì khúc khác đi. 1 Bướm Đậu Dây, 2 Hoa Nở Theo Tiếng, 3 Sửa Lại Cho Hay (buff: chiêu kế tiếp có thêm một đoạn), 4 Lượn Qua Gió, 5 Cả Đàn Cùng Bay.

### Nhiệm vụ cần rà soát sau (người dùng bảo tạm bỏ qua)
Cao Tịch, Phù Dao: lời nhắc chiêu còn theo bản Đàn đầu tiên.
Nghiêm Thạch, Kiều Mãn: lời nhắc chiêu còn theo bản Rìu đầu tiên.
Dạ Ảnh, Nhật Sa: lời nhắc chiêu còn theo bản Tiêu đầu tiên.
Chu Dã, Đan Hà: lời nhắc chiêu còn theo bản Đao đầu tiên.
Tạ Lãng, Lam Tuyền: lời nhắc chiêu còn theo bản Quạt đầu tiên.
Lời nhắc và điều kiện còn theo bản Giáo đầu tiên: Bạch Nhạn (con hạc, sói vây, đuôi công), Hàn Liệt (tám cọc, nhất nghìn). Lời nhắc tập chiêu của Thanh Nha và Lâm Vọng đã theo bản bắn thẳng; trong truyện vẫn còn nhiều câu nói tên của Thanh Nha "biết đi vòng" (Phong Cửu Nương, Ôn Hành, bé trốn ngoài đài). Kha Trì, Đỗ Linh Chi: lời nhắc chiêu 1, 2.

## Phái đánh gần
| Ô | Kiếm (Kim) | Giáo (Kim) | Gậy (Mộc) |
|---|---|---|---|
| 1 | Xuyên Liêm (đơn): xem trên | Bách Thương (đơn): xem trên | Bàn Căn Tảo Địa (bầy): xem trên |
| 2 | Loạn Vũ Kim Tuyến (đơn): xem trên | Quét Ngang Nghìn Quân (bầy): xem trên | Bổ Thân Cây (đơn): xem trên |
| 3 | Kiếm Ảnh Tùy Thân (buff): xem trên | Thần Tốc (buff): xem trên | Ra Lá (buff): xem trên |
| 4 | Phong Luân Kiếm (bầy): xem trên | Truy Phong (bầy): xem trên | Vươn Cành (đơn): xem trên |
| 5 | Nhất Kiếm Phân Sơn (bầy): xem trên | Thương Phá Giáp (bầy): xem trên | Vạn Mộc Hồi Xuân (bầy): xem trên |

| Ô | Quạt (Thủy) | Đao (Hỏa) | Rìu (Thổ) |
|---|---|---|---|
| 1 | Phẩy Quạt (đơn): xem trên | Bước Qua Lửa (đơn): xem trên | Rẽ Sóng Đá (đơn): xem trên |
| 2 | Thuận Dòng (bầy): xem trên | Khép Vòng (bầy): xem trên | Thành Đá (bầy): xem trên |
| 3 | Mắt Bão (buff): xem trên | Lần Thứ Mười (buff): xem trên | Giáp Đá (buff): xem trên |
| 4 | Buông Tay (đơn, xa): xem trên | Lửa Bò (đơn, xa): xem trên | Vực Khép Núi Mọc (bầy, xa): xem trên |
| 5 | Lốc Vân Đảo (bầy): xem trên | Cả Biển Cùng Cháy (bầy): xem trên | Khai Thiên Phủ (bầy): xem trên |

## Phái đánh xa
| Ô | Cung (Mộc) | Trượng (Thủy) |
|---|---|---|
| 1 | Bắn Liên Thanh (đơn): xem trên | Giọt Ngân (đơn): giọt nước đuổi theo địch, trúng thì hồi máu |
| 2 | Bắn Xuyên (bầy): xem trên | Dải Suối (đơn): dòng nước nối mình với địch 3 giây, hút máu đều đều |
| 3 | Đàn Tên Độc (buff): xem trên | Cột Triều (bầy): cột nước phun dưới chân địch, hất lên |
| 4 | Mưa Tên Nhựa (bầy): xem trên | Mưa Lạnh (bầy): mưa làm chậm, địch gục trong mưa để lại giọt hồi máu |
| 5 | Bão Tên (bầy): xem trên | Cam Lộ: vùng nước 6 giây, ai đứng trong cũng hồi máu |

| Ô | Tiêu (Hỏa) | Đàn (Thổ) |
|---|---|---|
| 1 | Ghim Lửa (đơn): xem trên | Ngũ Âm Ấn (đơn): xem trên |
| 2 | Năm Ngả Cùng Về (bầy): xem trên | Vuốt Dây (bầy): xem trên |
| 3 | Tay Không Bắt Tiêu (buff): xem trên | Khuông Nhạc Đá (buff): xem trên |
| 4 | Trọn Một Vòng (bầy): xem trên | Chuông Đá (bầy): xem trên |
| 5 | Vạn Tiêu Quy Tâm (bầy): xem trên | Địa Thủ Gảy Đàn (bầy): xem trên |

## Phần nền dùng chung (đã có)
- Quái: chậm, trói chân, bị kéo, hất tung, cháy theo tầng (tối đa 5), độc ngấm, khiêu khích, đi loạng choạng.
- Người chơi: khiên, hồi máu, đánh nhanh, chạy nhanh, thêm bạo kích, đáp trả con vừa đánh mình (`bi_danh`).
- Chưa có: hiệu ứng xấu trên người chơi. Vì vậy phần "xoá hiệu ứng xấu" của Áo Sương chưa có gì để xoá; tạm thay bằng hồi thêm 1,5% máu mỗi giây trong sáu giây.

## Hình của Cung và đất dốc (30-12-2026)

- Lúc tung chiêu, Cung nam và nữ dùng khung người vẽ riêng của bộ chiêu cũ (`moc_cung_kn1..5`, `moc_cung_nu_kn1..5`), chọn lại khung và nhịp trong `chien_dau/tu_the_cung.gd`. Phái khác có tấm `_kn` riêng cũng làm được như vậy: thêm khoá `tu_the` trong `kho_chieu_moi.gd`.
- Mũi tên đòn J của Cung vẽ bằng `ve_cung_doc.gd` như trong chiêu (từ 31/12/2026). Đồ nghề gió lá `chien_dau/phep_gio.gd`, `chien_dau/dai_gio.gd` nay chỉ còn bản cất kho và vài phái khác dùng.
- Map đất dốc theo ảnh (`canh/mat_cao_anh.gd`: Hoàng Sa, Lục Châu, Biển Lửa, Tuyết Lĩnh, Động Cổ) nay báo độ cao cho phần vẽ chiêu, nên cồn cát, sườn đồi không che chiêu của phái nào nữa.
- Xem hiệu ứng trên đất dốc: `tools/_chup_chieu_doc.gd`.
