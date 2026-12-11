# Hệ tu tiên Ngũ Hành (bản phác thảo)

## 1. Gốc từ game cũ

Dữ liệu của 修仙炼妖传3 cho thấy game gốc đã chia ngũ hành rất rõ:

**Quái xếp theo nhóm 9 con, mỗi nhóm có một linh thú đầu đàn:**

| Hệ | Linh thú đầu đàn | Ví dụ quái trong nhóm |
|---|---|---|
| Kim | Bạch Hổ | Thiên Tướng, Tiên Sư |
| Mộc | Thanh Long | Phệ Hồn Thảo, Phược Mộc Yêu |
| Hỏa | Chu Tước | Viêm Đằng, Hỏa Linh Thú |
| Thổ | Kỳ Lân | Binh Dũng, Thạch Sư |
| Thủy | Huyền Vũ | Hoá Xà, Băng Lung |

**50 phép, mỗi hệ 10 phép.** Đã lưu trong `kho/du_lieu/phep_ngu_hanh_goc.json`. Vai trò của từng hệ trong game gốc gần như trùng với ý sếp:

| Hệ | Game gốc làm gì | Ý sếp |
|---|---|---|
| **Kim** | Sát thương đơn mục tiêu, chắc chắn chí mạng (Thiên Cương Chiến Khí), phản phép, miễn sát thương 1 lượt | Sát thương tay lớn ✔ |
| **Mộc** | Độc vụ trừ máu theo lượt, phong ấn phép (Chướng Khí), gai phản đòn, giảm chính xác của địch | Khống chế, khó chịu ✔ |
| **Thủy** | Hồi máu, giải trạng thái, hồi sinh, hồi máu theo lượt, đóng băng | Hồi máu, hỗ trợ ✔ |
| **Hỏa** | Bỏng liên tục, phá giáp, cuồng nộ, đổi máu lấy sát thương | Thiêu đốt duy trì ✔ |
| **Thổ** | Tăng thủ, làm chậm, giữ lại 1 máu khi sắp chết, sát thương tăng khi mình bị thương nặng | Đỡ đòn, khiên ✔ (khiêu khích là phần ta thêm) |

Tên phép gốc dùng lại được làm tên kỹ năng, và hiệu ứng phép trong kho được gắn sẵn theo hệ.

## 2. Vấn đề cần chốt: game chỉ có 1 nhân vật

Hồi máu đồng đội và khiêu khích chỉ có nghĩa khi có **người khác** để bảo vệ. Có hai hướng:

- **A. Linh thú đồng hành (đề xuất).**
  - Đúng chất 炼妖传: thu phục quái, cho đi theo đánh cùng. Kho đã có sẵn hơn 100 quái kèm animation.
  - Anh hùng mang tối đa 2 linh thú. Linh thú tự đánh theo AI.
  - Thủy hồi máu cho cả nhóm. Thổ khiêu khích để kéo quái khỏi linh thú, đỡ đòn thay chúng.
  - Hệ của linh thú cộng hưởng với hệ của anh hùng.
- **B. Mỗi hệ là một lối chơi cho riêng anh hùng.**
  - Không cần đồng hành. Thủy thành tự hồi máu, hút máu. Thổ thành khiên, phản đòn, và "khiêu khích" để gom quái lại một chỗ rồi đập.
  - Làm nhanh hơn, nhưng chất healer/tank bị loãng.

Bên dưới viết theo hướng **A**, nhưng mỗi kỹ năng đều chạy được ở hướng B (hồi máu/khiên vẫn tác dụng lên chính anh hùng).

## 3. Cách người chơi tu luyện và bố cục phím

**Tổng số kỹ năng: 100.** Mỗi hệ có 20 thứ:

| Mỗi hệ có | Số lượng |
|---|---|
| Biến thể đòn thường (J, gồng, hất, lướt đâm, lướt L) | 5 |
| Chiêu thức | 8 |
| Tuyệt kỹ | 1 |
| Nội tại | 4 |
| Linh thú đầu đàn của hệ (2 chiêu riêng khi thu phục) | 2 |

Cộng thêm 10 hợp kích khi ghép hai hệ (mục 4.6).

**Phím:**

| Phím | Dùng để |
|---|---|
| J | Chém. Giữ J để gồng, J-J-K để hất, lướt rồi J để đâm (đã có). Hệ chủ tu đổi hiệu ứng của cả 4 đòn này |
| K | Chiêu chính |
| U / I / O | 3 ô chiêu phụ |
| K + L cùng lúc | Tuyệt kỹ, khi kiếm khí đầy 100 |
| L | Lướt. Mỗi hệ lướt một kiểu |

**Mang theo được:** 4 chiêu (K, U, I, O), 1 tuyệt kỹ, 2 nội tại (chọn trong 4). Đổi ở điểm tu luyện (tượng, trận pháp).

**Cảnh giới:**

| Cảnh giới | Mở được |
|---|---|
| Luyện Khí | 2 chiêu, 1 nội tại |
| Trúc Cơ | +2 chiêu, ô nội tại thứ 2 |
| Kim Đan | +2 chiêu, tuyệt kỹ, mở **phụ tu** (hệ thứ hai) |
| Nguyên Anh | +2 chiêu, mở hợp kích. Được mang tối đa 2 chiêu của hệ phụ tu |

## 4. Năm hệ

### 4.1 Kim: kiếm tu, sát thương tay lớn

Bộ chiêu hiện tại (chém 3 đòn, kiếm khí, phản công) chính là Kim, nên làm Kim trước.

**Đòn thường đổi thành:**
- **Chuỗi J:** đòn 3 gây **Phá Giáp** (nhận thêm 25% sát thương trong 4 giây).
- **Gồng:** kiếm khí to hơn, xuyên khiên.
- **Hất:** khi hất có 3 thanh kiếm bay theo chém quái trên không.
- **Lướt đâm:** để lại vệt kiếm, nổ sau 0.5 giây.
- **Lướt L:** để lại ảnh kiếm. Né hoàn hảo thì ảnh kiếm tự bắn vào quái.

| # | Chiêu | Làm gì |
|---|---|---|
| 1 | Kiếm Ảnh | Kiếm khí bay thẳng, xuyên quái (đã có) |
| 2 | Thước Kim | Chém quét 180°, mạnh ×2.5. Quái đang Phá Giáp bị choáng 0.5 giây |
| 3 | Kim Quang Diệu Nhãn | Lóe sáng hình nón: quái bị **Mù** 3 giây (đánh trượt 50%) |
| 4 | Thiên Cương Chiến Khí | 5 giây: mọi đòn chí mạng, tốc đánh +20% |
| 5 | Kim Cương Bất Hoại | 0.6 giây bất tử. Bị đánh trúng trong lúc đó thì tự phản công |
| 6 | Kính Phản | Gương vàng 3 giây: đạn và phép bay vào bị dội ngược về |
| 7 | Vạn Kiếm Quy Tông | 12 thanh kiếm từ trời cắm xuống vùng chọn |
| 8 | Bạch Câu Quá Khích | Lướt xuyên 3 lần liên tiếp, chém mọi quái trên đường |

**Tuyệt kỹ: Tru Tiên Kiếm Trận.** Dựng kiếm trận 6 giây (dùng hình trận kiếm của Tiên Kiếm Vấn Tâm có sẵn trong kho). Trong trận, mỗi đòn J phóng thêm kiếm khí. Hết giờ, trận gom lại thành một nhát chém khổng lồ.

**Nội tại (chọn 2):**
- **Kim Phong:** né hoàn hảo hoặc phản công làm 2 đòn kế tiếp chắc chắn chí mạng.
- **Phong Mang:** mỗi đòn trúng liên tiếp +3% sát thương, tối đa 10 tầng. Bị đánh thì mất hết.
- **Kiếm Tâm:** kiếm khí hồi nhanh hơn 30%.
- **Tài Nguyên Quảng Tiến:** quái chết bởi đòn chí mạng rơi thêm tiền (theo phép gốc của hệ Kim).

### 4.2 Mộc: khống chế, độc

**Đòn thường đổi thành:**
- **Chuỗi J:** đòn 3 cắm gai, **Trói** 0.5 giây.
- **Gồng:** sóng lá phóng hình quạt, gây **Độc**.
- **Hất:** dây leo quật quái lên và giữ trên không lâu hơn.
- **Lướt đâm:** để lại một hàng gai.
- **Lướt L:** thả hạt giống, nổ Trói sau 1 giây.

| # | Chiêu | Làm gì |
|---|---|---|
| 1 | Hấp Huyết Đằng Mạn | Dây leo mọc theo đường thẳng: Trói 1.5 giây, hút 30% sát thương thành máu |
| 2 | Độc Vụ | Sương độc 6 giây: ai đứng trong bị Chậm và Độc |
| 3 | Kinh Cức Hộ Thể | 6 giây phản 40% sát thương cận chiến. Ai đánh mình bị dính Độc |
| 4 | Chướng Khí | Vùng lớn: **Phong Ấn** 3 giây (quái không dùng được chiêu; boss chỉ bị Chậm) |
| 5 | Toàn Phong | Lốc xoáy đi chậm, hút quái vào giữa (gom quái) |
| 6 | Xuân Phong Phất Diện | Gió hoa: quái trong vùng bị **Mê** 3 giây, quay sang đánh lẫn nhau |
| 7 | Phệ Hồn Thảo | Trồng 2 cây ăn thịt cắn quái gần trong 8 giây (dùng hình quái Phệ Hồn Thảo trong kho) |
| 8 | Phù Vân Lưu Phong | Mình +40% tốc chạy 5 giây. Chạy xuyên qua quái nào thì quái đó bị Chậm |

**Tuyệt kỹ: Đạo Pháp Tự Nhiên.** Rừng cổ thụ trùm một vùng lớn 8 giây. Quái trong rừng bị Trói lặp đi lặp lại và mất máu mỗi giây; lượng máu đó hồi cho mình.

**Nội tại (chọn 2):**
- **Sinh Cơ:** mỗi quái đang dính trạng thái của mình hồi cho mình 1% máu mỗi giây.
- **Kịch Độc:** Độc cộng dồn tối đa 5 tầng thay vì 3.
- **Bàn Căn:** Trói kéo dài thêm 50%.
- **Mê Hương:** quái bị Mê đánh đồng bọn mạnh gấp đôi.

### 4.3 Thủy: hồi máu, hỗ trợ

**Đòn thường đổi thành:**
- **Chuỗi J:** mỗi đòn trúng hồi 1% máu.
- **Gồng:** sóng nước đẩy lùi, gây **Ướt** (Chậm −20%).
- **Hất:** cột nước hất cao; quái rơi xuống bị Ướt.
- **Lướt đâm:** hoá dòng nước. Đi qua quái thì làm Ướt, đi qua linh thú thì hồi máu cho nó.
- **Lướt L:** để lại vũng nước làm Chậm.

| # | Chiêu | Làm gì |
|---|---|---|
| 1 | Thủy Nhuận | Hồi 25% máu cho mình và linh thú ở gần |
| 2 | Băng Chùy | 3 mũi băng hình quạt: gây Ướt, quái đã Ướt thì bị **Đóng Băng** 1.2 giây |
| 3 | Thủy Vụ | Vòng nước 8 giây: ai đứng trong hồi 3% máu mỗi giây và được giải trạng thái xấu |
| 4 | Phục Sinh | Hồi sinh linh thú với 50% máu (hướng B: lần chết kế tiếp tự sống lại) |
| 5 | Tịnh Y Chú | Giải hết trạng thái xấu, miễn trạng thái 3 giây |
| 6 | Băng Vũ | Mưa băng 4 giây trên vùng lớn: Ướt rồi Đóng Băng dần |
| 7 | Đại Hải Triều Âm | Bong bóng nước bọc mình hoặc linh thú: miễn sát thương 1.5 giây |
| 8 | Cuồng Đào Cự Lãng | Sóng lớn quét ngang, đẩy quái ra xa, dập tắt lửa và độc trên đất |

**Tuyệt kỹ: Thủy Mạn Kim Sơn.** Nước dâng khắp màn hình: hồi đầy máu cho mình và linh thú, mọi quái bị Đóng Băng 2 giây.

**Nội tại (chọn 2):**
- **Thượng Thiện:** hồi máu vượt mức tối đa thì phần dư thành khiên nước (tối đa 20% máu).
- **Hàn Khí:** Đóng Băng lâu thêm 50%. Quái chỉ cần Ướt 1 lần là đóng băng được.
- **Tuyền Dũng:** mọi lượng máu được hồi tăng 30%.
- **Linh Tuyền:** hồi máu cho linh thú thì mình được thêm kiếm khí.

### 4.4 Hỏa: thiêu đốt duy trì

**Bỏng:** cộng dồn tối đa 5 tầng. Mỗi tầng trừ 2% máu tối đa mỗi giây, kéo dài 4 giây, làm mới khi bị đánh tiếp.

**Đòn thường đổi thành:**
- **Chuỗi J:** mỗi đòn +1 tầng Bỏng.
- **Gồng:** kiếm khí lửa, nổ thành vùng cháy ở điểm cuối.
- **Hất:** cột lửa. Quái đang bay cháy nhanh gấp đôi.
- **Lướt đâm:** để lại vệt lửa trên đất 3 giây.
- **Lướt L:** để lại đường lửa sau lưng.

| # | Chiêu | Làm gì |
|---|---|---|
| 1 | Huyền Hỏa | Cầu lửa nổ: +2 tầng Bỏng cho cả vùng |
| 2 | Phần Giáp | Chém lửa: quái đang Bỏng mất 30% thủ trong 5 giây |
| 3 | Tam Muội Chân Hỏa | Kích nổ toàn bộ Bỏng: gây ngay phần sát thương còn lại ×1.5. Tốn 10% máu của mình |
| 4 | Hỏa Vũ Hộ Thân | Lông vũ lửa xoay quanh người 6 giây. Chạm quái nào thì quái đó +1 Bỏng |
| 5 | Liệt Hỏa Phần Kim | Dựng tường lửa 5 giây, chặn đường và đốt quái đi qua |
| 6 | Nộ Hỏa Trung Thiêu | Cuồng nộ 6 giây: sát thương +40%, nhận thêm 20% |
| 7 | Vạn Thiên Kiếp Hỏa | Mưa thiên thạch rơi xuống vùng lớn |
| 8 | Thị Huyết Nộ Diễm | 6 giây: đánh quái đang Bỏng thì hút máu. Càng ít máu, lửa càng mạnh |

**Tuyệt kỹ: Phượng Hoàng Niết Bàn.** Hoá Chu Tước 8 giây, J để lại vệt cháy. Hết giờ hồi 30% máu. Nếu chết trong lúc hoá thân thì sống lại.

**Nội tại (chọn 2):**
- **Liệu Nguyên:** quái chết khi đang Bỏng thì lửa lan sang quái gần nhất.
- **Hỏa Thế:** Bỏng cộng dồn tối đa 8 tầng.
- **Dư Tẫn:** Bỏng kéo dài thêm 50%.
- **Hỏa Tâm:** đánh quái đang Bỏng 5 tầng chắc chắn chí mạng.

### 4.5 Thổ: đỡ đòn, khiêu khích, khiên

**Đòn thường đổi thành:**
- **Chuỗi J:** đòn 3 dậm đất, choáng ngắn.
- **Gồng:** nện đất, sóng chấn tỏa vòng quanh mình thay vì phóng đi xa.
- **Hất:** cột đá trồi lên hất quái.
- **Lướt đâm:** húc vai đẩy quái theo; quái đập vào tường thì bị choáng.
- **Lướt L:** lướt ngắn hơn, nhưng được một lớp khiên nhỏ.

| # | Chiêu | Làm gì |
|---|---|---|
| 1 | Cao Tường Thâm Lũy | Dậm đất: **Khiêu Khích** mọi quái trong 6 mét trong 4 giây, mỗi quái trúng cho khiên 15% máu |
| 2 | Địa Liệt | Đường nứt: choáng 1 giây, quái đang bay rơi xuống ngay |
| 3 | Nê Túc Thâm Hãm | Khiên đá 30% máu. Khi khiên vỡ: sóng chấn hất lùi quái xung quanh |
| 4 | Nhất Tức Thượng Tồn | Lần sát thương chết người kế tiếp chỉ để lại 1 máu (hồi chiêu dài) |
| 5 | Lạc Thạch | Ném tảng đá lớn: choáng, tảng đá nằm lại 6 giây làm vật chắn đạn |
| 6 | Phi Sa Tẩu Thạch | Bão cát quanh mình 5 giây: quái bị Chậm, quái đánh xa bị Mù |
| 7 | Thần Châu Lục Trầm | 6 giây: sát thương nhận vào chuyển thành kiếm khí |
| 8 | Đấu Chuyển Tinh Di | Đổi chỗ với một quái hoặc linh thú (cứu linh thú đang bị vây) |

**Tuyệt kỹ: Thiên Tháp Địa Hãm.** Đất sụp quanh mình: mọi quái rơi xuống hố, choáng 2 giây và bị Khiêu Khích. Mình nhận khiên 50% máu và 8 giây không thể chết.

**Nội tại (chọn 2):**
- **Hậu Đức:** cứ mất 10% máu thì giảm sát thương nhận vào 3%, tối đa 24%.
- **Trấn Sơn:** không bị đẩy lùi, không bị ngã.
- **Phản Chấn:** khiên vỡ thì gây sát thương bằng lượng khiên cho quái xung quanh.
- **Thủ Hộ:** linh thú ở gần nhận ít hơn 30% sát thương; phần đó chuyển sang mình.

### 4.6 Hợp kích: chủ tu + phụ tu (mở ở Nguyên Anh)

Ghép hai hệ thì kiếm khí và chiêu K mang thêm tính chất của hệ phụ. Cặp **tương sinh** mạnh hơn 20%. Cặp **tương khắc** yếu hơn nhưng có thêm hiệu ứng khống chế.

| Ghép | Tên | Làm gì |
|---|---|---|
| Kim + Mộc | Kiếm Đằng | Kiếm khí bay qua để lại dây leo, Trói |
| Kim + Thủy | Băng Kiếm | Kiếm khí băng. Quái Đóng Băng bị trúng thì vỡ vụn, chắc chắn chí mạng |
| Kim + Hỏa | Xích Viêm Kiếm | Kiếm khí lửa, đường bay để lại vệt cháy |
| Kim + Thổ | Trọng Kiếm | Kiếm khí chậm nhưng to gấp đôi, xuyên khiên, gây choáng |
| Mộc + Thủy | Xuân Vũ | Vùng độc thành vùng hồi máu cho phe mình, vẫn độc quái |
| Mộc + Hỏa | Dã Hỏa | Độc gặp lửa thì nổ lan, Độc đổi thành Bỏng gấp đôi |
| Mộc + Thổ | Trầm Trạch | Đầm lầy: Trói và kéo quái lún dần vào giữa |
| Thủy + Hỏa | Vân Vụ | Ướt gặp Bỏng thì nổ hơi nước, quái trong làn hơi mất dấu mình |
| Thủy + Thổ | Băng Sơn | Khiên băng đá: mỗi lần bị đánh hồi 2% máu |
| Hỏa + Thổ | Dung Nham | Đường nứt phun nham thạch: Bỏng và choáng |

### 4.7 Linh thú đầu đàn

Thu phục được linh thú đầu đàn của hệ thì có thêm 2 chiêu do nó dùng. Hình đều có sẵn trong kho.

| Hệ | Linh thú | Chiêu 1 | Chiêu 2 |
|---|---|---|---|
| Kim | Bạch Hổ | Hổ Khiếu: gầm làm quái Sợ, bỏ chạy 2 giây | Hổ Trảo: vồ quái yếu máu nhất |
| Mộc | Thanh Long | Long Quyển: lốc rồng hút quái | Mộc Linh: rải hạt hồi máu |
| Thủy | Huyền Vũ | Quy Giáp: cho mình khiên mai rùa | Xà Triền: rắn quấn, Trói quái mạnh nhất |
| Hỏa | Chu Tước | Viêm Dực: đập cánh, rải Bỏng hình quạt | Tước Minh: hồi kiếm khí cho mình |
| Thổ | Kỳ Lân | Lân Đạp: húc mở đường, choáng | Thụy Thú: mỗi 10 giây chặn hộ mình một đòn |

## 5. Sinh khắc

- **Tương khắc:** Kim → Mộc → Thổ → Thủy → Hỏa → Kim.
  - Đánh vào hệ mình khắc: sát thương ×1.5, trạng thái kéo dài thêm 50%.
  - Bị hệ khắc mình đánh: nhận ×1.25.
- **Tương sinh:** Kim → Thủy → Mộc → Hỏa → Thổ → Kim.
  - Đánh vào hệ mình sinh ra: ×0.75 (game gốc: "xuất hiện sinh thì giảm sát thương").
- **Trên màn hình:** một quả cầu nhỏ trên đầu quái báo hệ. Khi đánh trúng hiện chữ **"Khắc!"** (đỏ) hoặc **"Sinh"** (xám), như game gốc.
- **Phối hợp khi có phụ tu:** xem bảng hợp kích ở mục 4.6.

## 6. Quái theo hệ (lấy từ kho)

| Hệ | Quái | Cách đánh |
|---|---|---|
| Kim | Bạch Hổ, Thiên Tướng, Tiên Sư | Giáp cứng, đòn đơn nặng |
| Mộc | Phệ Hồn Thảo, Phược Mộc Yêu | Đứng yên, phun độc, quăng dây trói |
| Hỏa | Viêm Đằng, Hỏa Linh Thú, Chu Tước | Lao vào, để lại vệt cháy |
| Thổ | Thạch Sư, Binh Dũng | Chậm, nhiều máu, có khiên |
| Thủy | Hoá Xà, Băng Lung, Huyền Vũ | Đánh xa, làm chậm, hồi máu cho đồng bọn |

## 7. Thứ tự làm

1. **Nền:**
   - Thuộc tính hệ cho quái, bảng sinh khắc.
   - Hệ thống trạng thái chung: Bỏng, Độc, Chậm, Trói, Choáng, Mù, Mê, Phong Ấn, Ướt, Đóng Băng, Khiên, Khiêu Khích.
   - 3 ô chiêu U/I/O và tuyệt kỹ K+L.
   - Quả cầu hệ và chữ Khắc/Sinh.
2. **Kim đủ bộ** (8 chiêu, tuyệt kỹ, nội tại; phần lớn dựa trên đòn sẵn có) và **Hỏa**. Mang 3–4 quái có hệ từ kho vào để thử khắc chế.
3. **Mộc.**
4. **Linh thú đồng hành** (nếu chọn hướng A), rồi **Thủy** và **Thổ**.
5. Màn chọn công pháp, cảnh giới, phụ tu, hợp kích.

## 8. Môn phái (5 hệ × 2 phái, mỗi phái có nam và nữ)

**Tài nguyên** (xem `docs/nhan_vat_co_san.png`):

- **4 bộ thân có đủ động tác đánh**, đều của Tiên Kiếm Vấn Tâm:

  | Thân | Mô tả |
  |---|---|
  | 000 | Nam, đao (đang dùng) |
  | 001 | Nữ, song kiếm/trượng |
  | 002 | Trọng kiếm, tóc buộc cao (dùng làm nữ) |
  | 003 | Bạch y, phi kiếm (dùng làm nam) |

- **12 bộ chỉ có đi/đứng**, dùng làm đệ tử và trưởng lão từng phái.
- Mỗi thân ghép từ nhiều mảnh, nên đổi được trang phục, màu, phụ kiện bằng công cụ `tools/tao_hinh.py` mà vẫn giữ nguyên dáng và động tác.

**Cách dựng 20 nhân vật:** phái thứ nhất của mỗi hệ dùng thân 000/001, phái thứ hai dùng thân 003/002. Hai phái cùng hệ khác hẳn dáng và vũ khí. Các phái khác hệ có thể trùng dáng, nên phân biệt bằng tạo hình, màu hệ, phụ kiện và hiệu ứng chiêu.

| Hệ | Phái 1 (nam 000 / nữ 001) | Phái 2 (nam 003 / nữ 002) |
|---|---|---|
| Kim | Thiên Cương Môn: đao pháp, chí mạng | Vạn Kiếm Tông: phi kiếm, kiếm trận |
| Mộc | Bách Thảo Cốc: độc, dây leo trói | Mê Hồn Cốc: mê hoặc, phong ấn |
| Thủy | Bích Thủy Cung: hồi máu, hồi sinh | Băng Tâm Các: băng, đóng băng |
| Hỏa | Xích Viêm Giáo: thiêu đốt, kích nổ | Phượng Hoàng Sơn: cuồng nộ, niết bàn |
| Thổ | Hậu Thổ Môn: khiên, khiêu khích | Thạch Sơn Phái: đập đất, choáng |

8 chiêu của mỗi hệ (mục 4) chia cho 2 phái. Mỗi phái mạnh về một nửa và có thêm 1–2 chiêu riêng.

### 8.1 Lối đánh riêng từng phái

Phím bấm giống nhau cho mọi phái: J-J-J là combo 3 đòn, J-J-K là đòn hất, lướt rồi J là đòn đâm, K là chiêu. **Mỗi phái có động tác và cảm giác đánh khác nhau.** Không phái nào dùng chung bộ đòn.

| Phái | Vũ khí | Đòn 1 | Đòn 2 | Đòn 3 (kết) | Hất (J-J-K) | Cảm giác |
|---|---|---|---|---|---|---|
| Thiên Cương Môn | Đao | Chém ngang | Xoay người chém vòng | Rút đao lướt xuyên qua địch, dừng sau lưng | Đao vẩy hất lên | Nhanh, gọn, chí mạng |
| Vạn Kiếm Tông | Phi kiếm | Kiếm chỉ, 1 kiếm bay đâm | 2 kiếm bay chéo | Kiếm trận xoay quanh người | Kiếm vụt từ đất lên | Đứng yên, điều khiển kiếm từ xa |
| Bách Thảo Cốc | Song đoản kiếm | Đâm nhanh tay phải | Đâm nhanh tay trái | Quất dây leo trói | Dây leo trồi từ đất | Rất nhanh, nhiều đòn nhỏ |
| Mê Hồn Cốc | Quạt | Vẩy quạt chéo | Xoay người, quạt quét ngang | Tung quạt bay vòng rồi bắt lại | Gió xoáy hất lên | Mềm mại, như múa |
| Bích Thủy Cung | Trượng | Quét ngang | Quay trượng | Chống trượng xuống, sóng nước toả ra | Cột nước phun lên | Chậm, tầm rộng |
| Băng Tâm Các | Kiếm mảnh | Đâm thẳng | Đâm liên hoàn | Đâm xuyên, băng nổ phía trước | Gai băng trồi lên | Tầm xa theo đường thẳng |
| Xích Viêm Giáo | Song đao | Chém chéo 2 tay | Chém bắt chéo | Hai đao chém xuống, lửa nổ | Lửa phụt hất lên | Dồn dập, hung hãn |
| Phượng Hoàng Sơn | Trọng kiếm | Chém nặng ngang | Xoay một vòng | Nhảy bổ xuống, cánh lửa | Vung trọng kiếm hất lên | Nặng, chậm, mạnh |
| Hậu Thổ Môn | Khiên và chuỳ | Đập chuỳ | Đập khiên | Húc vai lao tới | Khiên hất tung | Chắc, đẩy lùi |
| Thạch Sơn Phái | Chuỳ đá lớn | Đập ngang | Đập chéo | Đập xuống đất, đá trồi | Đá nhọn trồi lên | Chậm, gây choáng |

Nam và nữ cùng phái dùng chung lối đánh, chỉ khác dáng người.

## 9. Vũ khí là vật phẩm riêng

- **Nhân vật luôn vẽ tay không.** Vũ khí là trang bị: nhặt được, rèn được, mua được, đổi được. Vũ khí cũng có hệ ngũ hành và chỉ số riêng.
- **Hiển thị:**
  - Khi đi lại, vũ khí đeo sau lưng (trọng kiếm dựng đứng, song kiếm bắt chéo, quạt giắt hông).
  - Khi đánh, game chuyển vũ khí lên tay. Có khung "rút vũ khí" ngắn ở đòn đầu và tự cất lại sau vài giây không đánh.
- **Cách làm trong game:**
  - Vũ khí là một lớp hình riêng nằm trên nhân vật.
  - Mỗi khung động tác của nhân vật ghi sẵn điểm cầm (vị trí tay, góc xoay, vũ khí vẽ trước hay sau người) và điểm đeo sau lưng. Game đặt và xoay vũ khí theo các điểm đó.
  - Vệt chém lấy màu theo vũ khí đang cầm.
  - Thêm vũ khí mới chỉ cần 1 ảnh.
- **Nhóm vũ khí** quyết định bộ đòn: kiếm/đao, trọng kiếm, song kiếm, trượng, quạt. Mỗi môn phái dùng 1–2 nhóm, nên nhân vật chỉ cần động tác cho nhóm của phái mình.
- **Nhân vật hiện tại** vốn đã vẽ thanh đao thành một lớp riêng trong `tools/ve_combo.py`. Chuyển sang cách mới chỉ cần xuất thêm điểm cầm từng khung, không phải vẽ lại.
