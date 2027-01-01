# Cơ chế chơi (theo 5 quyết định đã chốt 17/12/2026)

> **Đọc `choi_lau_dai.md` trước:** cày, tài nguyên, sự kiện là phần chính của game. Tệp này là luật đánh, cảnh giới và chỗ cần sửa trong code. Các con số là điểm xuất phát để chơi thử rồi chỉnh, chưa phải số cuối.

## 1. Người chơi làm gì

Cày quái, đào mỏ, tham gia sự kiện để lấy tài nguyên, rồi chế đồ, luyện đồ, đột phá để mạnh hơn. Toàn bộ vòng này ở `choi_lau_dai.md`.

| Đánh ai | Để làm gì |
|---|---|
| **Quái** | Kinh nghiệm, nguyên liệu, trang bị, đột phá, và đi cốt truyện |
| **Người** | Võ đài, chiến trường, tranh mỏ. Lấy Quân Công, hạng và quyền thu thuế mỏ |

## 2. Chơi trực tuyến

| Nơi | Ai thấy ai | Dùng cho |
|---|---|---|
| **Chỗ chung:** Kinh Thành, bãi quái | Mọi người trong cùng kênh, khoảng 30 người một kênh | Gặp gỡ, chợ người chơi, cày quái, trùm thế giới |
| **Phó bản:** Hoang Miếu, Địa cung... | 1 tới 4 người trong tổ đội | Cốt truyện, trùm |
| **Võ đài, chiến trường** | Hai người, hoặc 10 đấu 10 | Đánh người |

**Luật chung:**
1. **Chơi một mình vẫn đi được hết cốt truyện.** Thiếu người thì đồng môn do máy điều khiển vào giúp. Máu trùm tăng theo số người: thêm mỗi người tăng 70%.
2. **Lựa chọn cốt truyện tính riêng từng người.** Đi nhóm 4 thì mỗi người tự chọn. Trong phó bản hiện kết quả của trưởng nhóm, còn Danh, Tâm và nhân vật ở lại bên bạn tính theo lựa chọn của bạn.
3. **Đồ rơi chia riêng.** Mỗi người thấy phần của mình, không tranh nhau.
4. **Ở bãi chung, ai đánh góp từ 10% máu trở lên đều được tính nhiệm vụ và đồ rơi.**
5. **Máy chủ quyết định máu, đồ rơi, cấp và kết quả đòn đánh.** Máy người chơi chỉ gửi "tôi bấm gì" và tự diễn hoạt ảnh ngay cho đã tay. Không làm vậy thì sửa tệp trên máy là có đồ.
6. **Không dừng game** khi mở túi đồ, bản đồ hay hội thoại.

**Một đòn phải đổi luật:** né hoàn hảo hiện làm **tất cả quái** chậm lại. Nhiều người cùng đánh thì một người né sẽ làm chậm quái của cả bãi. Đổi thành: chỉ con quái vừa đánh hụt bạn bị khựng 1,4 giây, đúng bằng khoảng thời gian được phản công.

## 3. Chiến đấu

### Giữ nguyên

Phần này đã tốt và là điểm mạnh nhất của game: J / JJ / JJJ, J-J-K hất tung, giữ J để gồng hai mức, lướt đâm, né hoàn hảo rồi phản công ×3 (phần làm chậm quái đổi như mục 2), chiêu K riêng từng phái, chiêu 1–5.

Đổi một chữ: thanh **"kiếm khí"** thành **"chiến ý"**, vì cung thủ và cầm sư cũng dùng nó. Hai thanh có việc khác nhau rõ ràng:

| Thanh | Có từ đâu | Dùng cho |
|---|---|---|
| Nội lực | Tự hồi 5 mỗi giây | Chiêu 1–5 |
| Chiến ý | Đánh trúng, né hoàn hảo | Chiêu K, mỗi lần 25 |

### Thêm 1: thanh Thế

Mỗi kẻ địch có thanh **Thế** dưới thanh máu. Đánh đầy thì địch **vỡ thế**: đứng hình 3 giây, nhận thêm 50% sát thương, và bạn có thể điểm huyệt. Thanh này cho người chơi lý do để né đúng lúc và đổi chiêu thay vì bấm J liên tục.

**Công thức: Thế = hai phần ba sát thương gây ra, riêng phản công nhân thêm 2,5.** Tính theo sát thương thì các chiêu đánh nhiều nhịp và chiêu 1–5 tự có Thế hợp lý, không phải chỉnh tay từng chiêu. Với số hiện có trong game:

| Đòn | Sát thương | Thế |
|---|---|---|
| J | 12 | 8 |
| JJJ (đòn kết) | 24 | 16 |
| K | 40 | khoảng 27 |
| Phản công sau né hoàn hảo | 36 | 60 |
| Đánh trúng sau lưng | như thường | ×1,5 |

| Đối thủ | Máu | Vỡ thế ở |
|---|---|---|
| Quái thường | 40–80 | Không có thanh Thế, vì chúng chết trước khi vỡ |
| Tinh anh | 200 | 80 |
| Đồng môn, người có tên | 300 | 120 |
| Trùm | 800 trở lên | 200–300 |

Không bị đánh 2 giây thì Thế giảm 10 mỗi giây. Một cú né hoàn hảo rồi phản công lấy được ba phần tư thanh Thế của tinh anh: đó là phần thưởng cho người đánh đúng nhịp.

### Thêm 2: điểm huyệt

Địch vỡ thế thì bấm **E** để điểm huyệt. Bản đầu chỉ cần một kiểu là **Định Thân** (đứng yên 4 giây). Về sau học thêm chỉ pháp: khóa chiêu, hoặc giảm Thế tối đa.

Hạ một đối thủ **có tên** thì không chết ngay mà hiện ba lựa chọn: **Tha, Phế võ công, Giết**. Đây là chỗ chiến đấu nối vào truyện (mục 7).

### Thêm 3: nhiều kiểu quái

Hiện cả 3 loại quái đi cùng một kiểu: thấy thì đuổi, lại gần, giơ tay, đánh. Cày lâu sẽ chán. Mỗi kiểu dưới đây buộc người chơi đổi cách đánh, và đủ dùng cho Hồi 1:

| Quái | Cách đánh | Cách thắng |
|---|---|---|
| Hầu Yêu (đã có) | Nhanh, ít máu, đi bầy | Đòn quét, JJJ |
| Ma Ảnh (đã có) | Đánh gần, chớp đỏ trước khi ra đòn | Bài tập né hoàn hảo |
| Thiềm Yêu (đã có) | Chậm, trâu. Thêm: phun độc thành vũng | Đứng sai chỗ là mất máu, phải di chuyển |
| Quái bắn xa (mới) | Bắn, lại gần thì lùi | Lướt đâm áp sát |
| Quái mai cứng (mới) | Đỡ hết đòn J từ phía trước | Vòng ra sau, hoặc K, hoặc gồng |
| **Tinh anh** | Một trong các loại trên, to hơn, có viền sáng và thanh Thế | Vỡ thế rồi dồn chiêu |
| Trùm **Hầu Vương** (Hoang Miếu) | Hai giai đoạn, nửa máu thì gọi bầy | Vỡ thế lúc nó gọi bầy |
| Trùm **Thạch Tướng Trấn Ấn** (Địa cung) | Chậm, đòn phủ rộng, lưng có ấn sáng | Một người dụ, người kia đánh ấn |

**Tỉ thí trong cốt truyện:** cốt truyện vẫn có những trận đấu tay đôi với người có tên, như Trương Bưu ở Hồi 1 hay các đồng môn về sau. Đồng môn đã có đủ hình và bộ đòn, phần phải làm là cho máy điều khiển được họ (mục 13).

### Thêm 4: võ đài

- **1 đấu 1**, thắng 2 trong 3 hiệp, mỗi hiệp 60 giây.
- **Sức mạnh thật:** cày được đồ tốt thì lên võ đài phải thấy lợi. Chia hạng theo cảnh giới để người mới không gặp người quá mạnh.
- **Chênh lệch có trần:** hai người cùng cảnh giới thì người đồ tốt nhất hơn người đồ thường khoảng 40% sức mạnh khi đấu võ đài. Đủ để cày có ích, chưa đủ để thắng mà không cần tay nghề.
- **Dùng được mọi phép của phái**, kể cả chiêu 5. Luật riêng cho phép khi đánh người ở mục 4.
- Thách đấu nhau ở đâu cũng được, không mất gì. Ở bãi cày thì không ai đánh lén được ai.

## 4. Phép thuật nằm trong chiêu của phái

Không có hệ phép riêng phải học thêm. Chọn phái là có phép của phái đó, càng về sau càng mạnh. Ví dụ với Kiếm Khách, các chiêu đã có trong game:

| Mức | Phím | Trông ra sao | Tốn |
|---|---|---|---|
| Không phép | J, JJ, JJJ | Chém kiếm | Không |
| Phép yếu | Gồng J, K | Kiếm khí bay ra từ lưỡi kiếm, kiếm vàng giáng xuống địch | Gồng: không. K: 25 chiến ý |
| Phép vừa | Chiêu 1–4 | Lướt kim quang, mưa kiếm hoa mai, cưỡi kiếm | 15–22 nội lực, hồi 4–8 giây |
| Phép mạnh | Chiêu 5 | Vạn kiếm từ trời cắm xuống | 45 nội lực, hồi 20 giây |

**Cùng một chiêu cũng có yếu có mạnh.** Lên cấp, có đồ tốt và lên cảnh giới thì sát thương tăng và hình to hơn: chiêu 5 ở Luyện Khí gọi vài thanh kiếm, tới Nguyên Anh thì kín trời. Người khác nhìn chiêu là đoán được bạn tu tới đâu.

**Dùng được với cả quái lẫn người.** Cùng một chiêu, nhưng đánh người cần thêm luật để không ai bị khóa cứng tới chết:

| | Đánh quái | Đánh người |
|---|---|---|
| Sát thương phép | 100% | Có hệ số riêng cho từng chiêu, chỉnh được mà không ảnh hưởng lúc cày quái |
| Choáng, trói, đóng băng | Đủ thời gian | Tối đa 1 giây, sau đó miễn khống chế 3 giây |
| Hất tung | Đánh tiếp trên không thoải mái | Trúng thêm 3 đòn thì tự rơi xuống, đứng dậy có nửa giây bất tử |
| Chiêu 5 | Ra ngay | Có vòng báo dưới đất trước nửa giây, đối thủ kịp né |
| Né hoàn hảo | Quái khựng lại 1,4 giây | Không khựng, chỉ được phản công ×1,5 |

## 5. Võ học

**Mỗi người chơi chỉ có một nhân vật, thuộc một phái.** Cách lắp nhân vật đó:

| Ô | Số lượng | Lấy ở đâu |
|---|---|---|
| Cây kỹ năng | 1 | Chiêu chính, biến chiêu, nội tại, chiêu phụ, chỉ số. **Luật đầy đủ ở `co_che_cay_ky_nang.md`** |
| Class nâng cao | 1 | Chọn 1 trong 2 ở cấp 30. Đổi được bằng cách làm thử thách của class kia |
| Tâm pháp | 1 | Quyết định **hành** của chân khí (mục 6) |
| Khinh công | 1 | Đổi kiểu lướt: xa hơn, hai lần liền, hoặc để lại bóng dụ địch |

**Cây kỹ năng, tóm tắt:**

- Từ cấp 2, mỗi cấp được 1 điểm. Chiêu 1–5 tự học ở cấp 1, 5, 10, 16, 24.
- Chiêu **không có tầng để nâng**. Chiêu mạnh lên theo Công, từ cấp và từ đồ. Điểm dùng để chọn lối chơi.
- Tẩy điểm: 3 lần đầu miễn phí, sau đó tốn bạc. Không tẩy khi đang đánh nhau.
- Chiêu 1, 3, 4 gắn ấn. Chiêu 2 và 5 nổ ấn. Đây là lý do phải nghĩ về thứ tự ra chiêu.

**Điểm tiềm năng (chốt lại 28/12/2026):** mỗi cấp 3 điểm, cộng thẳng vào Ngoại lực (Công vật lí), Nội lực (Công phép), Thân pháp (Bạo kích, Nhanh nhẹn), Thể chất (Sinh lực). Con số nằm ở `nhan_vat/tu_vi.gd`. Thanh xanh dùng để ra chiêu nay gọi là Chân khí. Ô chỉ số của cây kỹ năng dự kiến đổi sang thứ điểm tiềm năng không cho.

**Đã bỏ so với bản trước** vì trùng với cây kỹ năng: 5 tầng của chiêu, hai lối chơi mở từ Trúc Cơ (nay là hai hướng của cây).

**Học thêm ngoài cây** chỉ có tâm pháp và khinh công, không có may rủi: thắng một cao thủ có tên, giúp đúng người, hoặc ghép đủ tàn quyển. Không dạy chiêu tấn công của phái khác, vì mỗi chiêu cần hình riêng cho từng nhân vật ở 3 hướng.

## 6. Ngũ hành

Giữ vòng khắc: Kim → Mộc → Thổ → Thủy → Hỏa → Kim.

**Cần sửa một chỗ trong `ngu_hanh.md`.** Bản cũ cho khắc hệ nhân thẳng vào máu (×1,5 khi khắc, ×0,75 khi sinh, nhận ×1,25 khi bị khắc). Trong game này mỗi nhân vật có một hành cố định và mỗi nước cũng thuộc một hành, nên việc chọn nhân vật ở đầu game quyết định luôn nước nào dễ, nước nào khó. Ví dụ chọn Kim:

| Vào nước | Theo luật cũ |
|---|---|
| Mộc | Cả nước dễ (đánh ×1,5) |
| Thủy | Cả nước đánh mãi không chết (×0,75) |
| Hỏa | Cả nước bị đánh đau hơn (×1,25) |

Đề xuất thay bằng hai luật:
1. **Khắc hệ tác động vào Thế, không vào máu:** khắc thì Thế ×1,5, sinh thì ×0,75. Đánh sai hệ vẫn thắng được, chỉ lâu vỡ thế hơn.
2. **Đổi hành bằng tâm pháp:** mỗi nước dạy một tâm pháp. Trang bị vào thì chân khí của bạn mang hành đó, chiêu giữ nguyên, hiệu ứng đổi màu. Đổi ở chỗ tĩnh tọa.

Trước một vùng mới, người chơi có việc để suy nghĩ: mang tâm pháp nào, và đi cùng ai.

Mỗi hành kèm một hiệu ứng xấu, theo `he_thong_ky_nang.md`: Kim phá giáp, Mộc độc, Thủy chậm, Hỏa đốt, Thổ choáng.

## 7. Danh và Tâm

> Phần này thuộc cốt truyện, làm sau vòng cày. Bản đầu chỉ cần Danh.

Kiếm hiệp hay ở chỗ người được ca tụng chưa chắc là người tốt. Một thanh thiện ác không diễn tả được điều đó, nên dùng **hai số độc lập**, từ −100 tới 100:

- **Danh:** người đời nghĩ gì về bạn. Chỉ đổi khi có người thấy. Hiện rõ trên bảng nhân vật.
- **Tâm:** bạn thật sự đã làm gì. Không hiện số, chỉ thấy qua **màu Ngọc Bội Bình An**, trong hay đục.

| | Tâm cao | Tâm thấp |
|---|---|---|
| **Danh cao** | Đại hiệp | **Ngụy quân tử** |
| **Danh thấp** | **Lãng khách** | Ma đầu |

| Việc làm | Danh | Tâm |
|---|---|---|
| Tha tướng cướp đã đầu hàng, không ai thấy | 0 | +5 |
| Giết hắn giữa chợ cho dân hả giận | +5 | −5 |
| Khai với cấm quân Điệp Vũ là người từ vùng quỷ | +10 | −10 |
| Nhận Điệp Vũ là người nhà, bị gọi là đồng đảng của quỷ | −10 | +5 |
| Cứu người rồi nhận công | +5 | +3 |
| Cứu người rồi bỏ đi | 0 | +5 |

**Dùng để làm gì:**

| | Cao | Thấp |
|---|---|---|
| Danh | Mua rẻ, vào được cung điện, cao thủ chịu tiếp | Bị tra hỏi ở cửa ải, nhưng chợ đen và Trại Lưu Đày tin bạn |
| Tâm | Đồng môn và Điệp Vũ quý bạn hơn, mở việc phụ của họ | Mặc Ly và người của anh ta tin bạn, mở việc phụ của họ |

Cả bốn góc đều đi được hết nhiệm vụ chính. Hai số này đổi lời thoại, danh hiệu và việc phụ, **không rẽ nhánh cốt truyện**. Cốt truyện chỉ rẽ theo hệ (`cot_truyen_ngu_hanh_khuyet.md`, mục 7).

## 8. Đồng môn đồng hành

> Ngoài bãi, người chơi đi cùng **người chơi khác**. Đồng môn do máy điều khiển chỉ xuất hiện trong phó bản và chiến trường khi thiếu người.

- Bạn đường chính là **đồng môn của phái kia cùng hệ** (`cot_truyen_ngu_hanh_khuyet.md`, mục 4). Đi cùng **một người mỗi lúc**, đổi ở quán trọ. Máy tự đánh. Không chỉnh trang bị cho họ.
- **Hợp kích:** khi hành của bạn và của đồng môn tương sinh, địch vỡ thế thì hai người ra một đòn chung. Có 5 cặp sinh, nên có 5 hợp kích thay cho 10 như bản cũ.
- **Thân thiết phải nói rõ lý do.** Bảng nhân vật ghi thẳng: người này thích gì, ghét gì, việc nào của bạn vừa làm họ đổi ý, và cần thêm gì thì có chuyện riêng. Không tặng quà để mua tình cảm. Thân thiết đổi theo việc bạn làm khi có họ đi cùng.
- Họ bỏ đi được, và quay lại được.

## 9. Cảnh giới, cày đồ, trang bị

### Cảnh giới

Giữ bốn bậc Luyện Khí, Trúc Cơ, Kim Đan, Nguyên Anh. Trong thế giới này chúng là **bậc của nội lực**, không phải đường thành tiên: "Kim Đan" là chân khí kết đặc ở đan điền. Không ai bay hay sống mãi.

| Cảnh giới | Cấp | Mở |
|---|---|---|
| **Luyện Khí** (tầng 1–9) | 1–15 | Chiêu 1, 2, 3 và biến chiêu của chúng, điểm huyệt, đồ bậc Thường và Tốt |
| **Trúc Cơ** | 16–30 | Chiêu 4, ô nối, chiêu 5, tâm pháp, đồ bậc Hiếm, **năm nước và nhánh truyện của hệ mình** |
| **Kim Đan** | 31–45 | **Class nâng cao** và cây mới, chiêu mới thứ nhất, hợp kích, đồ bậc Quý, Hắc Vực vòng ngoài |
| **Nguyên Anh** | 46–60 | Ngã rẽ, chiêu mới thứ hai, tuyệt chiêu, bậc đồ cao nhất, Phế Thành và Ma Cung |
| **Hóa Thần** | 61–80 | Mở 29/12/2026 khi nâng giới hạn lên cấp 100. Chưa có truyện, chưa định mở gì |
| **Luyện Hư** | 81–100 | Như trên |

**Cảnh giới giới hạn ba thứ:**
1. **Đồ được mặc và dùng.** Món nào cũng ghi "Cần: Trúc Cơ". Nhặt sớm thì cất được, chưa mặc được.
2. **Phần sau của cây kỹ năng.** Chưa đột phá Kim Đan thì chưa có class nâng cao. Chưa đột phá Nguyên Anh thì chưa lấy được ngã rẽ.
3. **Vùng đất.** Cửa ải hỏi cảnh giới.

Tới cấp 15, 30, 45 thì kinh nghiệm dừng lại cho tới khi đột phá. Bản đầu dừng ở cấp 20, vừa đủ để nếm Trúc Cơ.

### Đột phá

Cần đủ ba thứ: đầy cấp, **đủ Linh Thạch** cày từ quái và trùm, rồi thắng trận **vấn tâm**, một trận đấu ngắn trong tâm trí với người bạn nợ nhiều nhất. Thua thì đánh lại ngay, không mất Linh Thạch. **Không có tỉ lệ thất bại.**

**Ở cấp 30, đột phá Kim Đan và cửa tiến hóa là một.** Trận vấn tâm chính là thử thách riêng của class. Người chơi cần đủ: cấp 30, 12 điểm ở một bên cây, Linh Thạch, và nửa đầu nhiệm vụ 8 của nhánh truyện (`cot_truyen_ngu_hanh_khuyet.md`, mục 7). Ở cấp 15 và 45, vấn tâm là trận đấu với đối thủ và với Mặc Ly.

### Cày đồ, chế đồ, luyện đồ

Nằm ở `choi_lau_dai.md`, mục 3 tới 5. Ba luật cần nhớ khi viết code:

- Quái lệch quá 5 cấp so với người chơi thì không rơi nguyên liệu.
- Luyện từ +8 trở lên có thể thất bại: mất nguyên liệu, không tụt cấp, không vỡ đồ, mỗi lần hụt cộng 10% cho lần sau.
- Bảng đồ rơi công khai, và món hiếm có số lần đánh tối đa là chắc chắn rơi.

**Trang bị:** giữ 6 ô đang có: vũ khí, mũ, giáp, ngọc bội, giày, đai.

### Nếu sau này bán gì đó

Nên chỉ bán đồ đổi dáng: áo, ngựa, hiệu ứng chiêu. Bán thẳng nguyên liệu luyện đồ thì chợ người chơi và công sức cày mất giá.

## 10. Thua trận và lưu

- Nhân vật lưu **trên máy chủ**, mỗi khi nhặt đồ, lên cấp, xong nhiệm vụ. Không có lưu tay.
- Thua ở bãi quái: tỉnh lại ở chỗ tĩnh tọa gần nhất, không mất đồ, không mất kinh nghiệm.
- Trong phó bản, đồng đội cứu dậy được trong 10 giây. Cả nhóm gục thì đánh lại trước cửa trùm.
- Rớt mạng: nhân vật đứng lại 60 giây, vào lại thì tiếp tục đúng chỗ cũ.

## 11. Cưỡi ngựa

Đã có đủ hình cho 20 nhân vật. Dùng để đi nhanh ở vùng hoang dã và di chuyển giữa các ải từ Dịch trạm. Chưa làm đánh nhau trên ngựa.

## 12. Bỏ hoặc để sau

| Thứ | Vì sao |
|---|---|
| Cấm thuật: chiêu rất mạnh nhưng có tác hại cho người dùng | Phép của phái đã đủ. Trong bản đầu, cấm thuật chỉ là chiêu của kẻ địch Hắc Vực |
| Phụ tu, 10 hợp kích | Thay bằng đổi tâm pháp và 5 hợp kích |
| Tuyệt kỹ K+L | Chiêu 5 đã là chiêu lớn (45 nội lực, hồi 20 giây) |
| Phím U / I / O cho chiêu | Game đang dùng 1–5 cho chiêu, U và I cho thuốc. Giữ như vậy |
| Trao đồ tay đôi giữa hai người chơi | Dễ lừa đảo. Bản đầu chỉ bán qua sạp ở Chợ Đông |
| Đánh lén ngoài bãi cày, công thành | Cần đông người mới vui |
| Linh thú | Thêm sau, như một hướng tiêu tài nguyên |
| Nấu ăn, câu cá | Chỉ thêm khi vòng cày đã vui |

## 13. Cần sửa gì trong code

Xếp theo thứ tự nên làm. Số dòng tính theo bản ngày 17/12/2026. Việc 1 tới 5 là mốc 0.

| # | Việc | Chỗ sửa |
|---|---|---|
| 1 | Tách phím bấm khỏi nhân vật: nhân vật nhận lệnh từ bàn phím, từ mạng, hoặc từ máy điều khiển | `nhan_vat/nhan_vat.gd` đọc phím ở 4 chỗ: dòng 341, 379, 746, 1414 |
| 2 | Nhiều người chơi trong một cảnh | Các cảnh và cổng đang tìm đúng một nút tên `NhanVat` (`canh/cong_canh.gd:25`, `canh/chuyen_canh.gd:77`, `canh/nguoi_cho.gd:66, 89`). `chien_dau/chien_dau.gd:4` chỉ giữ một `nguoi` |
| 3 | Quái chọn mục tiêu gần nhất hoặc người đánh nó nhiều nhất | `chien_dau/quai.gd:20` đang giữ một `nguoi` cố định |
| 4 | Máy chủ tính máu và đòn trúng | Mọi sát thương lên quái đi qua `trung_don()` (`chien_dau/quai.gd:280`), hơn 30 chỗ gọi. Chặn ở hàm này: máy người chơi báo trúng, máy chủ kiểm tra tầm và hồi chiêu rồi mới trừ máu |
| 5 | Bỏ các chỗ dừng cả game và làm chậm cả bãi | `get_tree().paused` ở `ui/ban_do/ban_do.gd:89`, `ui/tui_do/tui_do.gd:183`. Làm chậm quái ở `nhip_quai()`, `chien_dau/chien_dau.gd:124` |
| 6 | Tài khoản và dữ liệu nhân vật trên máy chủ: cấp, cảnh giới, túi đồ, nhiệm vụ, Danh, Tâm | Mới hoàn toàn. `canh/chuyen_canh.gd` đang giữ tạm số quái và bản đồ đã tới |
| 7 | Bỏ số viết cứng | `ui/hud/hud.gd:276-277, 373`; `ui/tui_do/tui_do.gd:338, 342`; hằng `TUI`, `MAC` trong `ui/tui_do/tui_do.gd` |
| 8 | Quái là dữ liệu: thêm hành, Thế, kinh nghiệm, đồ rơi, cảnh giới, kiểu đánh | Bảng `LOAI` trong `chien_dau/quai.gd`; danh sách thả `THA` trong `chien_dau/chien_dau.gd`, cần đặt riêng theo từng bản đồ |
| 9 | Thế, vỡ thế, điểm huyệt | Tính ngay trong `trung_don()` từ sát thương, chỉ phản công cần báo thêm. Trạng thái đứng hình dùng lại được `troi_chan()` |
| 10 | Thoại có điều kiện và hệ quả | `ui/hoi_thoai/loi_thoai.gd`: mỗi câu trả lời hiện chỉ có biểu tượng, chữ, đoạn kế. Thêm phần "cần" và "làm" |
| 11 | Chiêu 1–5 cho các phái còn lại | `BO` trong `chien_dau/ky_nang.gd`, hiện có 2 trên 20 nhân vật |
| 12 | Bỏ phím F2 đổi nhân vật trong game, chỉ giữ ở bản thử | `nhan_vat/nhan_vat.gd:344` |
| 13 | Âm thanh | Chưa có tiếng động hay nhạc nào trong game |
| 14 | Chợ, bang hội, lịch sự kiện theo giờ máy chủ | Mới hoàn toàn. Mọi lần mua bán phải do máy chủ xử lý trọn gói |
| 15 | Cấp của các nước | `ui/ban_do/ban_do.gd:13-18` đang để mỗi nước một bậc cấp khác nhau. Nay cả năm nước cùng là cấp 16–30, Hắc Vực 31–60, Trung Châu 1–20 |
| 16 | Những thứ cốt truyện cần | Trận thua theo kịch bản: hết máu thì chuyển cảnh thay vì báo thua. Trận dừng giữa chừng để vào thử thách tiến hóa rồi quay lại đúng chỗ (nhiệm vụ 8 của Hồi 2). Nhiệm vụ cấm giết (nhánh Mộc), mực nước dâng theo nhiệm vụ (nhánh Thủy), giữ tường theo đợt (nhánh Thổ). Nhiệm vụ lọc theo hệ, lời thoại lọc theo phái. Quái xuất hiện một lần trong thành ở Dịch trạm và Quảng trường |
