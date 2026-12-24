# Cơ chế phát triển nhân vật và cày cuốc (bản đề xuất, 17/12/2026, chờ duyệt)

> Truyện: [cot_truyen.md](cot_truyen.md). Chơi ngày đêm với mặt nạ: [co_che_vo_dien.md](co_che_vo_dien.md).
> Các con số là điểm bắt đầu để chơi thử rồi chỉnh, chưa đo trong game thật.

## 1. Game này chơi thế nào

**Một câu:** bạn nuôi một nhân vật trong nhiều tháng, đi săn để kiếm đồ và võ học, rồi tự ghép chúng thành một lối đánh không giống ai.

Vòng chơi:

> **Làm truyện** mở ra hệ thống và vùng đất mới → **đi săn** kiếm nguyên liệu, đồ, võ học → **ghép** thành lối đánh của mình → đánh được **trùm và sự kiện** khó hơn → kiếm đồ hiếm hơn → đi tiếp truyện.

Ba loại việc có ba nhiệm vụ khác nhau:

| Việc | Cho cái gì | Không cho cái gì |
|---|---|---|
| **Cốt truyện** | **Mở khóa:** hệ thống mới, ô mới, vùng mới | Không cho sức mạnh lớn, nên không ai phải chạy truyện cho xong |
| **Săn quái, săn trùm** | **Sức mạnh:** cấp, đồ, Thú Ấn, nguyên liệu | |
| **Sự kiện, hoạt động** | **Đồ đặc biệt:** Kỳ vật, Ý hiếm, ngoại hình | Không bắt buộc phải có để mạnh |

## 2. Bảy cách làm nhân vật mạnh lên

Không mở cùng lúc. Cứ vài cấp người chơi được học thêm một thứ.

| Cấp | Mở | Trả lời câu hỏi |
|---|---|---|
| 1 | **Tiềm năng** | Tôi khỏe, nhanh, hay trâu? |
| 1–15 | **5 chiêu của phái** | Tôi đánh bằng gì? |
| 5 | **Trang bị** | Tôi mặc gì? |
| 12 | **Ý chiêu** | Chiêu của tôi khác chiêu người ta chỗ nào? |
| 20 | **Kinh mạch** | Tôi chơi theo luật nào? |
| 25 | **Thú Ấn** | Tôi cần săn con gì? |
| 30 | **Vũ khí bản mệnh** | Món vũ khí nào theo tôi cả đời? |
| 60 | **Tự sáng tạo chiêu** | Tên tôi để lại được gì? |

**Điểm chính là Ý chiêu (mục 5).** Nếu chỉ được làm một hệ thống thì làm cái này.

## 3. Nền đánh nhau: hai luật ai cũng phải biết

Lấy từ 50 chiêu đã thiết kế trước đây trên nhánh `skill`.

**Luật 1: gắn ấn rồi kích nổ.** Nhiều chiêu để lại **ấn** trên địch, tối đa 5. Một số chiêu **kích nổ**: mỗi ấn thêm 15% sát thương, cùng hiệu ứng của hệ.

**Luật 2: hất lên rồi đập xuống.** Địch đang bay trên không mà trúng chiêu "đập" thì chịu gấp rưỡi.

| Hệ | Ấn nổ ra thì |
|---|---|
| Kim | Chảy máu, giảm thủ |
| Mộc | Trúng độc, trói chân, mình hút máu |
| Thủy | Chậm, đủ 5 ấn thì đóng băng |
| Hỏa | Cháy, lan sang con bên cạnh |
| Thổ | Choáng, hất tung |

**Nhãn.** Mỗi chiêu mang vài nhãn: *Lướt, Đạn bay, Vùng, Nhiều nhát, Nặng, Gắn ấn, Kích nổ, Hất, Đập, Hộ thân*. Đồ và kinh mạch ghi theo nhãn ("chiêu **Đạn bay** +20%"), không ghi theo phái. Nhờ vậy một món đồ dùng được cho nhiều phái, và thêm phái mới thì mọi món đồ cũ vẫn có ích.

## 4. Tiềm năng

Mỗi cấp được **3 điểm**, tới cấp 60 là 177 điểm. Tự cộng vào bốn loại:

| | Mỗi điểm cho |
|---|---|
| **Lực** | +0,6% sát thương J và K |
| **Nội công** | +0,6% sát thương chiêu 1–5, +1 nội lực |
| **Thân pháp** | +0,1% bạo kích, +0,15% tốc độ đánh |
| **Thể chất** | +5 máu, giảm 0,1% thời gian bị khống chế |

Đạt mốc thì được thêm một khả năng. Vì chỉ có 177 điểm nên **không ai lấy đủ mốc**:

| Mốc | Lực | Nội công | Thân pháp | Thể chất |
|---|---|---|---|---|
| 40 | JJJ làm giảm thủ | Chiêu đầu trận không tốn nội lực | Né hoàn hảo hồi 10 nội lực | Hồi 1% máu mỗi 3 giây |
| 80 | JJJ gắn 1 ấn | Ấn tối đa 6 | Lướt được 2 lần liền | Đòn nhẹ không ngắt được bạn |
| 120 | J có 20% đánh thêm một nhát | Kích nổ xong có 30% hồi chiêu ngay | Bạo kích giảm 0,5 giây hồi chiêu | Suýt chết thì còn 1 máu, 3 phút một lần |

Ví dụ: 120 Nội công + 40 Thân pháp, hay 80 Lực + 80 Thể chất.

## 5. Ý chiêu: điểm riêng của game này

### 5.1 Nó là gì

Mỗi chiêu có phần **hình** (vung kiếm, ném rìu) và phần **ý** (tách ba, quay về, hút máu). Người chơi **tháo ý của chiêu này lắp vào chiêu khác**, kể cả ý của phái khác.

Ví dụ với **Kiếm Khí Trảm** (chém ra luồng kiếm khí):

| Lắp Ý | Thành ra |
|---|---|
| Quay Về (Phi Tiêu) | Kiếm khí bay đi rồi bay về, chém hai lần |
| Đóng Băng (Pháp Trượng) | Kiếm khí làm địch đang chậm đứng khựng lại |
| Quyết Đấu (Thương Khách) + Gồng (Phủ Khách) | Giữ phím, dồn tất cả vào một nhát thật mạnh lên một con |

**Dáng người không đổi nên không phải vẽ lại nhân vật.** Chỉ đổi số luồng, màu, cỡ và đường bay của hiệu ứng đã có.

### 5.2 Luật lắp

- Mỗi chiêu có **2 ô Ý**: ô đầu mở ở bậc 3, ô hai mở ở bậc 7.
- 5 chiêu là 10 ô. **Mỗi Ý chỉ dùng được một lần** trong cả bộ.
- Tối đa **4 Ý của phái khác**, để Kiếm Khách vẫn ra Kiếm Khách.
- Ý nào không hợp nhãn thì không lắp được, game báo rõ vì sao.
- Tháo lắp miễn phí khi không đánh nhau. Lưu được 5 bộ.

### 5.3 Ba mươi Ý đầu tiên

| Phái | Ý 1 | Ý 2 | Ý 3 |
|---|---|---|---|
| **Thương Khách** | **Xuyên:** đi xa thêm 40%, xuyên mọi con, sát thương −10% | **Quyết Đấu:** chỉ trúng 1 con, sát thương +60% | **Kéo:** trúng thì kéo địch về trước mặt |
| **Kiếm Khách** | **Tách Ba:** thành ba phần tỏa ra, mỗi phần 45%, một con trúng tối đa hai phần | **Bóng Kiếm:** nửa giây sau bóng của bạn làm lại chiêu, 35% | **Cứa:** gây chảy máu thêm 40% trong 4 giây |
| **Cung Thủ** | **Viễn Xạ:** càng xa càng đau, tới +50%; sát người thì −20% | **Truy Đuổi:** tự tìm địch, sát thương −15% | **Tẩm Độc:** gây độc, cộng dồn 5 lần |
| **Côn Khách** | **Hút Máu:** 5% sát thương thành máu | **Rễ Trói:** trói chân 1 giây | **Xoay Vòng:** đánh cả quanh người, tầm ngắn lại một nửa |
| **Pháp Trượng** | **Bọc Nước:** dùng xong được khiên bằng 8% máu | **Đóng Băng:** địch đang chậm thì đóng băng 1 giây | **Lan Tỏa:** lan sang 2 con gần đó, 50% |
| **Phiến Khách** | **Nhẹ Tay:** hồi chiêu nhanh hơn 25%, sát thương −15% | **Vừa Đi Vừa Đánh:** di chuyển được khi ra chiêu | **Để Lốc:** để lại lốc nhỏ 3 giây, hút quái |
| **Đao Khách** | **Đốt Máu:** tốn 6% máu thay cho nội lực, sát thương +35% | **Liều Mạng:** máu càng thấp càng đau, tới +60% | **Đất Cháy:** để lại lửa trên đất 3 giây |
| **Phi Tiêu Khách** | **Quay Về:** bay về trúng lần hai, 60% | **Nảy:** nảy sang 3 con, mỗi lần −20% | **Dồn Lượt:** tích được 2 lần dùng |
| **Phủ Khách** | **Gồng:** giữ phím để mạnh dần, tới +120% | **Choáng:** choáng 0,6 giây | **Thân Đá:** ra chiêu không bị ngắt, đang ra chiêu nhận ít hơn 30% |
| **Cầm Sư** | **Ngân Xa:** vùng rộng thêm 50%, sát thương −15% | **Hòa Tấu:** đồng đội đứng gần mạnh thêm 10% trong 5 giây | **Dư Âm:** kích nổ xong giữ lại 2 ấn |

Chọn 10 trong 30 Ý đã có hơn 30 triệu cách, chưa tính lắp vào chiêu nào. Phần lớn sẽ dở. Việc của người chơi là tìm ra cách hay.

### 5.4 Kiếm Ý ở đâu

- **Ý của phái mình:** học dần khi lên cấp, đủ 3 Ý ở cấp 30.
- **Ý của phái khác:** tới nước của phái đó, làm chuỗi nhiệm vụ "Học trộm" hoặc "Bái sư", rồi thắng một cao thủ.
- **Ý hiếm:** rơi từ trùm thế giới và sự kiện, thành 10 mảnh. Đủ mảnh là chắc chắn có.
- **Nâng Ý** từ bậc 1 tới 5 bằng mảnh trùng, mỗi bậc mạnh hơn khoảng 6%. Chủ yếu là để có thứ mà cày, không quyết định thắng thua.

## 6. Nâng chiêu

- Mỗi chiêu 10 bậc, mỗi bậc mạnh thêm 8%.
- Mỗi cấp được 1 điểm, thêm 3 điểm từ truyện: tổng **62 điểm**.
- Bậc 2–5 tốn 1 điểm, bậc 6–10 tốn 2 điểm. Đầy một chiêu là 14 điểm, nên **chỉ nâng đầy được 4 trong 6 chiêu** (5 chiêu và K).
- Về sau mỗi phái có thêm chiêu mới, người chơi chọn 5 để mang, đúng như thiết kế cũ của bạn.

## 7. Kinh mạch

Một bản đồ cơ thể người, gồm 120 huyệt nối nhau thành đường. Từ cấp 11 tới 60, mỗi cấp được 1 điểm để thông huyệt. Bảng kinh mạch mở ở cấp 20, lúc đó bạn có sẵn 10 điểm dồn lại. Truyện và trùm cho thêm 15 điểm. Tổng **65 trên 120**, nên không ai thông hết.

- **Huyệt nhỏ (108):** cộng ít một, ví dụ chiêu Đạn bay +4%, máu +3%.
- **Đại huyệt (12):** **đổi luật chơi**, luôn có được có mất. Mỗi người thông tối đa **3**.

| Đại huyệt | Được | Mất |
|---|---|---|
| **Độc Chiêu** | Chỉ mang 3 chiêu, ba chiêu đó +35% | Hai ô còn lại bỏ trống |
| **Tử Chiến** | Sát thương +40% | Máu tối đa còn một nửa |
| **Huyết Công** | Hết nội lực thì dùng máu để ra chiêu | Không tự hồi nội lực |
| **Khí Hải** | Nội lực gấp đôi | Không dùng được K |
| **Kim Thân** | 30% phòng thủ cộng thành sát thương | Không bao giờ bạo kích |
| **Liên Hoàn** | Mỗi đòn trúng +2%, tới +40% | Dính một đòn là mất hết |
| **Ấn Sư** | Địch mang được 8 ấn | Sát thương trực tiếp −20% |
| **Bất Động** | Đứng yên 1 giây thì +35% | Lướt xa kém một nửa |
| **Phân Thân** | Bóng, lốc, đất cháy mạnh thêm 60% | Bản thân −25% |
| **Phản Chấn** | Phản công trúng cả vùng và hồi ngay K | Lướt hồi lâu hơn 50% |
| **Thuận Thiên** | Không bạo kích, mọi đòn +25% | Mất hết bạo kích từ đồ |
| **Cộng Sinh** | Máu hồi dư thành khiên, tới 30% | Sát thương −15% |

**Tẩy lại** tốn ít bạc, ba lần đầu miễn phí. Người chơi phải được thử sai.

## 8. Trang bị và cách mix đồ

Giữ 6 ô đã có: vũ khí, mũ, giáp, ngọc, giày, đai. Giữ 5 phẩm đã có.

| Phẩm | Dòng phụ | Thêm |
|---|---|---|
| Thường | 1 | |
| Tốt | 2 | |
| Hiếm | 3 | Có thể thuộc một **bộ** |
| Quý | 4 | Có thể thuộc một **bộ** |
| Thần (Kỳ vật) | 3 | Một **khả năng riêng**, đổi cách chơi |

### 8.1 Mix bộ

Bộ chỉ cho thưởng ở **2 món và 4 món**. Sáu ô thì mix được `4+2`, `2+2+2`, hoặc `4 món và 2 Kỳ vật`.

| Bộ | 2 món | 4 món |
|---|---|---|
| **Bão Cát** | Đạn bay +12% | Đạn bay trúng con thứ ba trở đi thì đau gấp rưỡi |
| **Trăng Máu** | Hút máu +3% | Máu dưới 40% thì hút gấp đôi |
| **Núi Đứng** | Thủ +15% | Đỡ một đòn lớn thì chiêu kế không tốn nội lực |
| **Chim Én** | Tốc chạy +10% | Lướt xong, đòn kế chắc chắn bạo kích |
| **Nghìn Vết** | Chảy máu, độc, cháy +15% | Địch dính hai loại trở lên thì chịu thêm 20% |
| **Sấm Muộn** | Kích nổ +15% | Ấn tự nổ khi địch chết, lan sang xung quanh |
| **Bạn Đường** | Hồi máu, khiên +15% | Khiên bạn tạo ra chia một nửa cho đồng đội |
| **Một Hơi** | Nội lực tối đa +25 | Nội lực đầy thì chiêu kế +40% |

### 8.2 Kỳ vật

Mặc tối đa **2 món**. Một số ví dụ:

| Kỳ vật | Khả năng |
|---|---|
| **Giày Đi Ngược** | Lướt lùi thì để lại một bóng phát nổ |
| **Đai Buộc Vội** | Đổi được 1 chiêu ngay giữa trận |
| **Nón Người Chèo Đò** | Lướt qua đồng đội thì hồi máu cho họ |
| **Ngọc Rạn** | Hồi chiêu nhanh hơn 30%, mỗi chiêu mất 2% máu |
| **Áo Vá Trăm Mảnh** | Mỗi món đồ khác bộ trên người cho +5% mọi thứ |
| **Mũ Che Mắt** | Không thấy máu địch. Sát thương +20% |
| **Đai Đá Cuội** | Không lướt được. Mỗi 2 giây tự đỡ một đòn |
| **Ngọc Hai Lòng** | Một Ý được dùng hai lần trong bộ |

### 8.3 Nâng đồ

- **Cường hóa** +1 tới +12, luôn thành công, chỉ tốn nguyên liệu.
- **Tôi lại:** chọn một dòng phụ để đổi. Game đưa ra 3 dòng, chọn 1 hoặc giữ dòng cũ.
- **Đổi đồ không mất công:** chuyển cấp cường hóa từ món cũ sang món mới cùng ô.

## 9. Thú Ấn: lý do để săn từng loại quái

**Mỗi loại quái có một Thú Ấn riêng**, gắn vào mũ, giáp, ngọc, giày, đai. Năm ô, mỗi ô một ấn. Vì thế con quái cấp thấp vẫn có người săn.

| Quái | Thú Ấn |
|---|---|
| **Ma Ảnh** (đã có) | Né hoàn hảo xong vô hình 1 giây |
| **Hầu Yêu** (đã có) | Cứ 10 đòn J thì có một đòn đánh đôi |
| **Thiềm Yêu** (đã có) | Bị đánh thì nhả vũng độc dưới chân |
| **Hầu Vương** (trùm) | Máu còn nửa thì gọi hai con khỉ giúp 8 giây |
| Sói tuyết | Địch dưới 30% máu thì bạn chạy nhanh hơn 25% |
| Rùa đá | Đứng yên thì thủ tăng dần |
| Bướm đêm | Hạ địch thì hồi 8 nội lực |
| Nhím lửa | Bị đánh gần thì địch cháy |
| Cáo sương | Lần đầu bị đánh trong trận thì trượt |
| Rắn nước | Chiêu làm chậm kéo dài gấp rưỡi |

- Tỉ lệ rơi 2%, và **chắc chắn có ở con thứ 80**. Tính thử 200.000 lượt: trung bình 40 con là có.
- **Đạo hành:** cùng một ấn nhặt thêm 3 cái thì lên bậc, tối đa bậc 5.
- **Sổ săn quái** ghi đã hạ bao nhiêu con, còn bao nhiêu nữa thì chắc chắn rơi.
- Kho có hình 101 con quái làm mẫu. Muốn dùng phải làm lại thành hình của mình.

## 10. Vũ khí bản mệnh

Ở cấp 30, chọn một vũ khí làm **bản mệnh**. Từ đó nó đi theo bạn.

- **Đặt tên** cho nó. Người khác xem đồ sẽ thấy tên đó.
- Vũ khí nhặt được về sau có thể **luyện vào** bản mệnh, lấy một dòng hay, hoặc lấy tên **bộ** của nó để bản mệnh được tính là một món trong bộ. Nhặt vũ khí tốt luôn có ích, và không bao giờ phải bỏ cây cũ.
- Đổi dáng ở bậc 20, 40, 60: cùng một cây nhưng đẹp dần.
- **Có tiểu sử**: hạ trùm nào đầu tiên, cứu ai, thua ai. Tự ghi, không xóa được.

## 11. Tự sáng tạo chiêu: mục tiêu của cao thủ

Ở cấp 60, bạn được **tạo một chiêu của riêng mình**: chọn một chiêu gốc, lắp **3 Ý** thay vì 2, chọn màu, rồi **đặt tên**.

- Mỗi lần bạn ra chiêu, tên đó hiện trên đầu cho mọi người thấy.
- **Truyền dạy:** nhận đồ đệ và dạy họ chiêu này. Bảng chiêu luôn ghi "Sáng tạo: [tên bạn]".
- **Bảng võ học:** chiêu được nhiều người học nhất mỗi mùa được khắc lên bia ở Thiên Cơ Các.
- Đổi công thức được mỗi tuần một lần. Tên phải qua bộ lọc từ xấu.

Đây là phần kiếm hiệp nhất của game: ai cũng có thể lập ra võ công và có người nối nghiệp.

## 12. Mười phái, mỗi phái ít nhất ba lối chơi

Lối chơi không phải nút để bấm chọn, mà là kết quả khi ghép các thứ ở trên. Đây là các gợi ý ban đầu.

| Phái | Lối 1 | Lối 2 | Lối 3 |
|---|---|---|---|
| **Thương Khách** | **Phá Trận:** Xuyên + lướt đâm, càn qua cả đàn | **Kéo Đập:** kéo lại, hất lên, đập xuống | **Giữ Cổng:** Thân Đá + Phản Chấn, đứng chắn cho đội |
| **Kiếm Khách** | **Một Nhát:** Gồng + Quyết Đấu, dồn một đòn | **Mưa Kiếm:** Tách Ba + Bóng Kiếm, phủ kín sân | **Đỡ Rồi Trả:** sống bằng né và phản công |
| **Cung Thủ** | **Thiện Xạ:** Viễn Xạ + Bất Động, bắn tỉa | **Tên Độc:** Nhiều nhát + Tẩm Độc, chạy vòng | **Bẫy Rừng:** trói, để lốc, không cho ai tới gần |
| **Côn Khách** | **Lốc Côn:** Xoay Vòng, đứng giữa đàn | **Rừng Sống:** hút máu + Cộng Sinh, không chết | **Bật Nhảy:** hất, đạp, ít chạm đất |
| **Pháp Trượng** | **Thầy Thuốc:** khiên và hồi máu cho đội | **Băng Giá:** chậm rồi đóng băng cả sân | **Sóng Lớn:** Khí Hải, dồn nội lực vào chiêu 5 |
| **Phiến Khách** | **Vũ Công:** Vừa Đi Vừa Đánh, không đứng yên | **Gọi Lốc:** Phân Thân + Để Lốc | **Cắt Nhanh:** Nhẹ Tay, ra chiêu liên tục |
| **Đao Khách** | **Cuồng Đao:** Đốt Máu + Liều Mạng, sống ở mép chết | **Biển Lửa:** Đất Cháy, ép địch vào lửa | **Trảm Tướng:** gắn ấn rồi nổ một lần lên trùm |
| **Phi Tiêu Khách** | **Boomerang:** Quay Về + Nảy | **Ám Sát:** bộ Chim Én, lướt vào, giết, lướt ra | **Bão Tiêu:** J thật nhanh, gần như không cần chiêu |
| **Phủ Khách** | **Khổng Lồ:** Gồng + Kim Thân, chậm mà khủng khiếp | **Động Đất:** Choáng, địch không đứng nổi | **Bức Tường:** thủ, kéo quái, bảo vệ đội |
| **Cầm Sư** | **Nhạc Trưởng:** Hòa Tấu, cả đội mạnh lên | **Âm Sát:** Dư Âm + Ấn Sư, nổ ấn liên tục | **Cầm Độc:** Ngân Xa + Tẩm Độc, phủ độc cả vùng |

### Ví dụ đầy đủ: bốn Kiếm Khách cấp 60, cùng phái mà khác hẳn nhau

| | Một Nhát | Mưa Kiếm | Đỡ Rồi Trả | Đốt Máu |
|---|---|---|---|---|
| Tiềm năng | Nội công 120, Thể chất 57 | Nội công 120, Thân pháp 57 | Lực 80, Thân pháp 97 | Lực 80, Nội công 57, Thể chất 40 |
| Ý chính | Gồng, Quyết Đấu, Thân Đá | Tách Ba, Bóng Kiếm, Lan Tỏa | Nhẹ Tay, Hút Máu | Đốt Máu, Liều Mạng, Cứa |
| Đại huyệt | Độc Chiêu | Khí Hải | Phản Chấn | Tử Chiến, Huyết Công |
| Đồ | 4 Một Hơi + 2 Núi Đứng | 4 Bão Cát + 2 Một Hơi | 4 Chim Én + 2 Núi Đứng | 4 Trăng Máu + 2 Nghìn Vết |
| Cảm giác | Chờ, chờ, rồi một đòn | Bấm liên tục, kín màn hình | Đọc đòn địch | Suýt chết mà đánh đau nhất |
| **Mạnh nhất khi** | Đánh trùm | Cày đàn đông | Đấu tay đôi | Săn nhanh, tay cứng |
| **Yếu khi** | Bị vây | Gặp trùm | Địch bắn từ xa | Lỡ một nhịp là chết |

**Tính thử sát thương mỗi giây** bằng mô hình đơn giản, 60 giây liên tục, chưa kể né và di chuyển:

| | Một con | Năm con |
|---|---|---|
| Một Nhát | 70 | 133 |
| Mưa Kiếm | 53 | 205 |
| Đỡ Rồi Trả | 71 | 177 |
| Đốt Máu | 66 | 224 |

Không lối nào đứng đầu cả hai cột. **Đốt Máu đang hơi cao** ở cột đông quái; nó trả giá bằng một nửa máu, nhưng chỉ chơi thử mới biết cái giá đó đã đủ chưa. Mô hình chỉ để dò số lệch lớn, không thay cho đo trong game.

## 13. Thế giới hơi mở: đi đâu cũng có việc

Mỗi vùng hoang dã mở từ đầu tới cuối, vào từ cổng nào cũng được. Không dẫn đường từng bước. Mỗi vùng có:

| Thứ | Bao nhiêu mỗi vùng | Cho gì |
|---|---|---|
| **Bãi quái** | 3–4 bãi, mỗi bãi một loại chính | Kinh nghiệm, nguyên liệu, Thú Ấn |
| **Tinh anh** | 2–3 con, hiện lại sau 10 phút | Đồ Hiếm, mảnh Ý |
| **Chỗ bí mật** | 3–5 chỗ: hang sau thác, gác chuông, đáy giếng | Điểm kinh mạch, Kỳ vật, một câu chuyện |
| **Người lạ** | 2–4 người, có người chỉ hiện lúc mưa hoặc ban đêm | Nhiệm vụ ẩn, Ý của phái khác |
| **Chuyện bất ngờ** | Cứ 5–8 phút một chuyện | Bạc, nguyên liệu |

Vào vùng cao hơn cấp mình vẫn được. Game chỉ cảnh báo, không chặn. Ai chơi giỏi có quyền liều.

## 14. Làm gì mỗi ngày, mỗi tuần

| Hoạt động | Khi nào | Mấy người | Kiếm gì |
|---|---|---|---|
| **Bãi quái** | Lúc nào cũng được | 1+ | Cấp, Huyền Thiết, Thú Ấn |
| **Lệnh săn** | Mỗi ngày chọn 3 trong 8 | 1+ | Bạc, kinh nghiệm |
| **Bí cảnh** | Lúc nào cũng được, mỗi lần một luật khác | 1–4 | Đồ theo bộ |
| **Kỳ án** (phá án) | Lúc nào cũng được | 1–4 | Kỳ vật loại lạ |
| **Săn đêm** | Ban đêm trong game | Đấu người | Hạng, ngoại hình |
| **Trùm thế giới** | 4 khung giờ mỗi ngày | Đông | Mảnh Ý hiếm |
| **Trùm tổ đội** | Mỗi tuần tính thưởng 1 lần | 5 | Đồ Quý, Kỳ vật |
| **Tháp Trăm Tầng** | Lúc nào cũng được | 1 | Điểm kinh mạch, danh hiệu |
| **Đêm Nghìn Mặt** | Cuối tuần | Đông | Ngoại hình, mảnh Ý |
| **Lễ hội** | Theo tháng: Trung Thu, Tết | Đông | Đồ kỷ niệm |

### Trùm phải bắt người chơi đổi bài

Mỗi trùm khắc một kiểu chơi, để không có một bộ đồ dùng cho mọi nơi:

| Trùm | Đặc điểm | Phải nghĩ lại điều gì |
|---|---|---|
| **Hầu Vương** | Gọi bầy liên tục | Bộ chỉ đánh một con sẽ khổ |
| **Rùa Núi** | Chỉ đau khi trúng sau lưng | Cần di chuyển, đứng bắn không ăn |
| **Hoa Ăn Thịt** | Hút máu mỗi khi bạn trúng độc | Cần giải độc hoặc giết nhanh |
| **Tướng Đất Nung** | Phản lại 20% sát thương mỗi nhát | Đánh nhiều nhát nhỏ là tự sát |
| **Song Sinh** | Hai con phải chết cách nhau dưới 10 giây | Cần chia đội, chia sức |
| **Bóng Của Bạn** | Sao chép bộ chiêu của chính bạn | Tự tìm điểm yếu của mình |

## 15. Cày mà không chán, không ức

- **Món nào cũng có bảo hiểm:** số lần tối đa ghi rõ trong sổ.
- **Không buổi nào về tay không:** đồ thừa phân rã thành nguyên liệu.
- **200 quái đầu mỗi ngày rơi gấp đôi.** Cày thêm vẫn được, nhận bình thường. Người ít giờ đỡ bị bỏ xa.
- **Không tự động đánh.** Phần đánh nhau là chỗ hay nhất của game.
- **Không bán sức mạnh, không quay thưởng.** Chỉ bán ngoại hình.

**Thời gian lên cấp** tính thử theo công thức: số phút để qua cấp L = 6 + 2,6 × L.

| Tới cấp | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|
| Tổng giờ chơi | 3 | 10 | 22 | 38 | 58 | 83 |

Chơi một giờ mỗi ngày thì khoảng ba tháng tới cấp 60. **Cấp 60 không phải là hết**, mà là lúc bắt đầu tự sáng tạo chiêu.

## 16. Gắn bó với một nhân vật

- **Một nhân vật chính.** Vũ khí bản mệnh, chiêu tự tạo, tiểu sử đều ở nhân vật này.
- Vẫn tạo được nhân vật phụ để thử phái khác. Nhân vật phụ lên cấp nhanh gấp ba, và **gửi được Ý đã học về cho nhân vật chính**. Nhờ vậy chơi phái mới không phải là bỏ nhân vật cũ.
- **Sau cấp 60** không tăng cấp nữa mà tăng **Công lực**. Mỗi bậc cho một điểm chọn ngang: thêm một bộ lưu, một ô màu chiêu, hoặc chút chỉ số có trần theo mùa.

## 17. Game lớn dần ra sao

Mỗi mùa khoảng ba tháng thêm một gói. Vì mọi thứ nói chuyện với nhau qua **nhãn**, thêm một Ý mới là cả 10 phái có thêm cách chơi.

| Mỗi mùa thêm | Số lượng |
|---|---|
| Vùng đất và chương truyện | 1 |
| Ý mới | 3–5 |
| Đại huyệt mới | 1–2 |
| Bộ đồ, Kỳ vật | 1 bộ, 3–4 món |
| Quái và Thú Ấn | 6–10 |
| Trùm | 1–2 |
| Chiêu thứ 6, 7 cho các phái | 2–3 phái mỗi mùa |
| **Phái mới** | Một năm một phái, nam và nữ |

Phái mới có thể từ nước Hắc Ám: **lưỡi hái** và **roi xích**, đã có bản tả tạo hình.

**Khi một lối chơi quá mạnh:** ưu tiên nâng lối yếu. Phải giảm thì báo trước và cho tẩy điểm miễn phí, vì người chơi đã bỏ công vào đó.

## 18. Làm gì trước

Không làm cả bảy hệ thống rồi mới chơi thử. Thử phần quyết định trước:

| Bước | Làm | Câu hỏi phải trả lời |
|---|---|---|
| **1** | Ấn và kích nổ, **8 Ý** cho kiếm nam: Tách Ba, Bóng Kiếm, Quyết Đấu, Quay Về, Gồng, Hút Máu, Đốt Máu, Nhẹ Tay. Một màn để tháo lắp, một bãi quái để thử | Đổi Ý xong có thấy **khác hẳn** không? |
| **2** | Cấp, tiềm năng, đồ rơi, mặc đồ có tác dụng, lưu game | Có muốn đánh thêm một con nữa không? |
| **3** | 3 đại huyệt, 2 bộ đồ, 2 Kỳ vật, 3 Thú Ấn của ba quái đang có | Hai người chơi thử có ra hai lối khác nhau không? |
| **4** | Một trùm và một vùng hoang dã | Trùm có làm người ta muốn đổi bài không? |
| **5** | Nhân ra kiếm nữ, giáo nam, rồi các phái khác | |

Bước 1 làm được ngay vì kiếm nam đã có đủ 5 chiêu trong game. Nếu bước 1 không vui thì sửa ngay ở đó, đừng xây tiếp lên trên.

**Vướng cần biết:** hiện chỉ 3 trên 20 nhân vật có chiêu 1–5. Trong game chưa có ấn, hiệu ứng xấu, cấp, đồ rơi hay lưu game; túi đồ mới là hình để xem.
