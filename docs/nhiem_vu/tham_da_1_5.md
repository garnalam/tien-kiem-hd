# Nhiệm vụ cấp 1–5: Thẩm Dạ, Kiếm nam

17/12/2026, chờ duyệt. Bản làm thử. Ưng bản này thì 19 nhân vật kia viết theo cùng khuôn. Truyện gốc: [vùng Kim](../truyen_nhan_vat/vung_kim.md).

**Vì sao chọn Thẩm Dạ:** Kiếm nam đã có đủ năm chiêu chạy được trong game, và là class duy nhất đã có [cây kỹ năng](../ky_nang/kiem_khach.md).

**Đã vào game (29/12/2026):** cả tám nhiệm vụ, lên cấp 2, 3, 4, 5 đúng chỗ trong bảng dưới. Lời và số liệu ở `ui/nhiem_vu/tuyen_tham_da.gd`, bốn đoạn chơi riêng ở `ui/nhiem_vu/kich_*.gd`. Thẩm Dạ vào game ở Kiếm Trủng: Chân Núi.

Đang tạm, chờ hình và bản đồ thật:

- Chưa có đường từ Kiếm Trủng xuống núi: nói chuyện với Thẩm Tùng thì ông đưa xuống Đồng Tuyết Trắng.
- Chưa có Tuyết Lĩnh và bậc thềm thành: nhiệm vụ 3 và 7 đặt ở Đồng Tuyết Trắng.
- Thẩm Tùng mượn hình ông lão giữ điện. Ba đối thủ trên đài, lính Hắc Vực và Đồng Vũ lúc đánh nhau dùng hình ghép từ hình người có sẵn (`tools/nv_doi_thu.gd`).
- Giáp, mão, gói bánh chỉ có trong lời thoại, chưa thành đồ trong túi.

Từ Kinh Thành sang vùng Kim thì đi xe của Cô Bán Vé ở Dịch Trạm (`ui/hoi_thoai/di_xe.gd`).

## 1. Cả chặng trong một bảng

| # | Nhiệm vụ | Ở đâu | Người chơi làm gì | Lên cấp |
|---|---|---|---|---|
| **1** | Cái bóng khó thắng nhất | Kiếm Trủng, ban đêm | Học đánh, học né, dùng chiêu 1 | 1 |
| **2** | Quét tuyết | Kiếm Trủng, sáng | Đi xem năm thanh kiếm, nói chuyện với cha | 1 |
| **3** | Xuống núi | Tuyết Lĩnh | Hạ sói tuyết, xem dấu chân lạ | 2 |
| **4** | Người còn sống | Bạch Ngọc thành | Ghi danh, nói chuyện với ba người | 2 |
| **5** | Ba trận | Đài đấu | Ba trận, ba kiểu địch khác nhau | 3 |
| **6** | Lưỡi hái | Đài đấu | Đánh người Hắc Vực, rồi cầm cự trước Đồng Vũ | 4 |
| **7** | Nửa cái bánh | Bậc thềm thành | Đưa dân ra, chặn yêu thú | 4 |
| **8** | Năm nhát trong một hơi | Sân Võ Đường, đêm | Học chiêu 2 | **5** |

Hai luật khi viết:

- **Mỗi trang thoại một hai câu.** Không ai phải đọc quá ba trang liền.
- **Mỗi nhiệm vụ dạy đúng một điều mới.** Dạy bằng cách cho làm, không bằng bảng chữ.

## 2. Từng nhiệm vụ

### Nhiệm vụ 1: Cái bóng khó thắng nhất

*Kiếm Trủng, ban đêm, tuyết rơi. Vào game là đánh luôn, không có đoạn mở đầu dài.*

Màn hình đen, một dòng chữ: **"Đêm thứ bốn nghìn ba trăm tám mươi."** Sáng lên thì Thẩm Dạ đã đứng trước một cái bóng vàng cầm cự kiếm.

| Lượt | Cái bóng làm gì | Người chơi học |
|---|---|---|
| **Một** | Đứng yên, chĩa kiếm, chờ | **Đánh thường** ba đòn liền |
| **Hai** | Giơ kiếm thật chậm rồi bổ xuống | **Lướt né** đúng lúc |
| **Ba** | Lùi ra xa, không cho lại gần | **Chiêu 1, Kim Quang Nhất Thiểm**: lướt xuyên qua |

Đánh trúng sai cách thì bóng chỉ lùi lại, giơ kiếm lên chờ. **Không thua được ở trận này**, vì bóng kiếm biết giữ mình và giữ cả người học.

Thắng rồi, cái bóng hạ kiếm, cúi chào, tan thành bụi vàng. Trời vừa hửng, thanh cự kiếm trên đá tự lỏng ra. Người chơi bấm để **rút kiếm**.

> **Thẩm Dạ:** "Mười hai năm. Cuối cùng cũng thắng được ông."

Máy quay ngước lên: trên đảo đá cao nhất còn một cái bóng nữa, đứng quay lưng, không nhúc nhích.

---

### Nhiệm vụ 2: Quét tuyết

*Cùng bản đồ, trời sáng. Không đánh nhau. Dạy: đi lại, bấm vào đồ vật, nói chuyện.*

> **Thẩm Tùng (cha):** "Dậy rồi à? Quét giúp cha năm thanh phía đông. Nhẹ tay, người ta đang ngủ."

Đi tới từng thanh kiếm, bấm để phủi tuyết. Mỗi thanh hiện một câu của Thẩm Dạ:

| Thanh kiếm | Thẩm Dạ nói |
|---|---|
| Kiếm gãy mũi | "Người này dạy mình té. Té sao cho đứng dậy được." |
| Kiếm mảnh | "Người này hay nhường. Mình chín tuổi đã biết." |
| Song kiếm, mất một thanh | "Thanh kia đâu? Hỏi mãi ông ấy không trả lời." |
| Kiếm có buộc dải lụa xanh | "Lụa này năm nào cũng có người lên thay. Mình chưa gặp người đó." |
| Cự kiếm vàng (chỗ trống) | "Trống rồi. Nhìn lạ thật." |

*Dải lụa xanh là của người đệ tử sẽ tới đòi đấu ở cấp 5–10.*

Quay lại gặp cha:

> **Thẩm Tùng:** "Nó chịu theo con rồi đấy à." *(nhìn cự kiếm)* "Vậy thì xuống núi đi."
>
> **Thẩm Dạ:** "Xuống làm gì ạ?"
>
> **Thẩm Tùng:** "Mười hai năm con toàn đánh với người chết. Xuống xem người sống đánh ra sao."

Người chơi chọn một trong hai câu, kết quả như nhau:

| Chọn | Cha đáp |
|---|---|
| "Còn mộ ai trông?" | "Cha trông từ hồi chưa có con kia mà." |
| "Con sợ con thua." | "Thua người sống thì hỏi lại được. Sướng hơn chứ." |

Cha đưa bộ giáp trắng viền vàng và mão: *"Hồi trẻ cha thắng ba trận mới được đấy. Mặc vào, kẻo lạnh."* Rồi cha dúi thêm một gói giấy: *"Ông to lớn hay ghé đầu tháng gửi cho con. Vẫn bánh cũ."*

**Nhận:** bộ giáp trắng, mão vàng, **một cái bánh** (đồ nhiệm vụ, đừng ăn).

---

### Nhiệm vụ 3: Xuống núi

*Tuyết Lĩnh. Dạy: cày quái, nhặt đồ, đánh nhiều con cùng lúc.*

Hạ **tám con sói tuyết** trên đường xuống. Ba con đầu đi lẻ. Năm con sau đi bầy, để người chơi thấy chiêu 1 lướt xuyên cả hàng thì lợi thế nào.

Giữa đường, một cô gái cầm thương bạc chạy từ trên cao xuống, suýt đâm vào anh. Đó là **Bạch Nhạn**.

> **Bạch Nhạn:** "Này! Anh có thấy nhóm người nào đi trong tuyết mà không đốt lửa không?"
>
> **Thẩm Dạ:** "Không đốt lửa thì chết cóng chứ."
>
> **Bạch Nhạn:** "Đúng rồi! Vậy mà họ không chết. Tôi đi báo đây!"

Cô chạy mất. Đi thêm một đoạn thì thấy một chỗ nghỉ: **nhiều dấu chân, không có tro**. Bấm vào xem:

> **Thẩm Dạ:** "Chừng hai chục người. Ngủ giữa tuyết, không nhóm lửa. Cô ấy nói thật."

**Lên cấp 2.** Điểm kỹ năng đầu tiên. Bảng cây kỹ năng mở ra, chỉ sáng đúng các ô chọn được.

---

### Nhiệm vụ 4: Người còn sống

*Bạch Ngọc thành. Dạy: thành đông người, bản đồ nhỏ, hỏi chuyện.*

Người ghi danh không ngẩng đầu lên:

> **Người ghi danh:** "Tên? Quê? Thầy là ai?"
>
> **Thẩm Dạ:** "Thẩm Dạ. Kiếm Trủng. Thầy thì... chết cả rồi."
>
> **Người ghi danh:** "Ờ. Chia buồn." *(dừng bút)* "Khoan. Cả là mấy người?"

Trong lúc chờ tới lượt, nói chuyện với **ba người**, thứ tự nào cũng được:

| Người | Nói gì | Để làm gì cho truyện |
|---|---|---|
| **Lính Thiên Cương Môn** | "Bà Cố Thanh Loan ấy à? Đêm rằm nào cũng trốn việc. Kiêu lắm. Đoàn trưởng chúng tôi thì ăn chung nồi với lính." | Gieo hiểu lầm giữa hai phái |
| **Bà bán khoai nướng** | "Năm ngoái có đứa thắng một trận rồi khóc suốt đêm. Thắng mà khóc, lạ không? Ăn khoai đi cháu." | Cho thấy đài này quan trọng với người ta thế nào |
| **Người trẻ đứng ở góc** | Ôm một vật dài bọc vải. "Anh có nhớ tên ai từng **thua** trên đài này không?" | Đây là **Đồng Vũ**. Người chơi chưa biết |

Với người trẻ ở góc, chọn câu nào hắn cũng đáp như nhau:

> **Người trẻ:** "Ừ. Chẳng ai nhớ cả." *(nhìn lên đài)* "Thi tốt nhé."

---

### Nhiệm vụ 5: Ba trận

*Đài đấu. Dạy: mỗi kiểu địch phải đánh một cách khác.*

Bước lên đài, Thẩm Dạ nhìn thấy hai đoàn trưởng ngồi trên cao, và đứng sững. Người phụ nữ hay lên núi đêm rằm. Ông to lớn hay ghé đầu tháng. Thiết Hoành thấy anh thì toét miệng cười, đưa tay lên làm bộ **cắn một cái bánh**.

| Trận | Đối thủ | Hắn đánh thế nào | Cách thắng |
|---|---|---|---|
| **1** | **Công tử nhà họ Kim**, kiếm dát vàng | Hô tên chiêu thật to rồi mới đánh | Nghe hô thì né, xong đánh lại |
| **2** | **Lính Thiên Cương Môn** cầm thương | Đứng yên, đâm rất dài, không ai vào gần được | Chiêu 1 lướt qua bên hông, đánh từ sau |
| **3** | **Đệ tử Vạn Kiếm Tông** | Dùng **đúng chiêu 1 của bạn** | Chờ hắn lướt hết đà rồi mới ra tay |

Thua thì đánh lại ngay trận đó, không phải làm lại từ đầu.

Giữa trận ba, ba ông trưởng lão **đứng bật dậy**:

> **Trưởng lão:** "Dừng! Chiêu đó là của sư phụ ta. Người mất ba mươi năm rồi. Ai dạy ngươi?"
>
> **Thẩm Dạ:** "Dạ, chính ông ấy."
>
> **Cố Thanh Loan:** "Để nó đánh."

Thắng đủ ba trận, cả sân vỗ tay. **Lên cấp 3.** Người giữ đài năm nay bước ra để đấu trận cuối với anh: **Yến Sương**. Hai người đứng đối diện, cùng cúi chào.

---

### Nhiệm vụ 6: Lưỡi hái

*Nối thẳng từ nhiệm vụ 5, không tải lại cảnh.*

Yến Sương chưa kịp ngẩng lên thì lưỡi hái bổ xuống giữa hai người. Trên núi xa, phía Kiếm Trủng, **có khói**.

> **Thiết Hoành:** "Bà nhanh chân hơn. Đi đi."
>
> **Cố Thanh Loan:** *(nhìn ông một cái, rồi nhảy qua tường thành)*
>
> **Tiếng trong đám đông:** "Bà ta bỏ chạy kìa!"

Từ lúc lính Hắc Vực xông vào, **mọi người trong sân hoảng loạn**, vừa chạy tán loạn vừa kêu; lính gác đứng chỉ đường ra. Cả nhiệm vụ này mọi cổng đều đóng, người chơi không bỏ sang bản đồ khác được.

**Phần một:** hạ **sáu người Hắc Vực** đang xông vào khán đài. **Lên cấp 4.**

**Phần hai:** Đồng Vũ. Hắn đánh không đỡ, không né, trúng đòn vẫn bước tới.

> **Đồng Vũ:** "Kiếm đẹp đấy. Có ai nhớ tên ngươi chưa?"

Đây là trận **không thắng được**. Mục tiêu hiện trên màn hình là: *"Giữ chân hắn tới khi mọi người ra hết"*, kèm số người còn lại trong sân. Số ấy về 0 thì Đồng Vũ tung đòn cuối, Thẩm Dạ ngã. Nếu người chơi ngã sớm, **Hàn Liệt** kéo ra sau hàng người, nghỉ mấy giây, rồi cho vào lại.

> **Thẩm Dạ:** "Mấy ông ấy... lúc nào cũng chừa một bước lùi. Hắn thì không."

Đồng Vũ giơ lưỡi hái lên. Tay hắn run bần bật. Hắn lục lấy thuốc, uống, rồi quay đi.

---

### Nhiệm vụ 7: Nửa cái bánh

*Bậc thềm trước thành. Dạy: làm hai việc cùng lúc.*

Đất nứt. Lần đầu tiên trong đời, Thẩm Dạ thấy yêu thú. Đưa **năm người dân** ra cổng trong lúc chặn **Hầu Yêu** và **Thiềm Yêu** chui lên từ khe nứt. Lại gần ai thì người ấy bám theo sau lưng, dẫn về tới cổng thì họ tự chạy vào. Yêu thú chỉ đánh người chơi, không bắt phải giết hết. Chưa đưa đủ năm người thì cổng thành không cho qua.

Ở cuối bậc thềm, **Thiết Hoành** đứng một mình trước bốn kẻ địch, không lùi bước nào. Người chơi không tới kịp. Khi tới nơi, bốn kẻ kia đã nằm đó, và ông **vẫn đứng**, hai tay chống cây thương sắt. Ông không còn thở nữa.

Trong áo ông rơi ra một gói giấy. Cùng loại giấy, cùng loại bánh.

> **Thẩm Dạ:** "Cháu còn chưa kịp cảm ơn ông."

Không có câu chọn nào ở đây. Người chơi bấm một lần, Thẩm Dạ lấy cái bánh trong túi mình, **bẻ đôi, đặt một nửa xuống cạnh ông**.

---

### Nhiệm vụ 8: Năm nhát trong một hơi

*Sân Võ Đường Kiếm Tông, đêm ba mươi, không trăng, chỉ có đèn lồng trên tuyết. Yên tĩnh.*

Ngoài cổng, lính Thiên Cương Môn đang chửi Cố Thanh Loan. Trong sân, bà ngồi một mình, cố cầm chén trà. **Tay bà run**, y như những sáng sau đêm rằm trên núi.

> **Thẩm Dạ:** "Cha cháu còn ở trên đó..."
>
> **Cố Thanh Loan:** "Ông ấy không sao. Ta vừa ở trên đó về." *(nhìn anh)* "Cậu là đứa đêm nào cũng đánh nhau ầm ầm, không cho ai ngồi yên."

Người chơi được hỏi một câu:

| Chọn | Bà đáp |
|---|---|
| "Sao hôm nay bà bỏ đi?" | "Ta không trả lời được." *(im một lúc)* "Cảm ơn vì đã hỏi, thay vì chửi." |
| "Sao cháu thua hắn?" | "Vì thầy cậu toàn là người biết giữ mình. Hắn thì không giữ gì cả." |

> **Cố Thanh Loan:** "Hắn không cần mạng. Cậu thì cần. Vậy phải nhanh hơn hắn."
>
> **Thẩm Dạ:** "Có một ông dạy cháu đâm năm nhát. Cháu chưa bao giờ làm kịp."
>
> **Cố Thanh Loan:** "Cậu thở mấy lần?"
>
> **Thẩm Dạ:** "...Năm."
>
> **Cố Thanh Loan:** "Thở một lần thôi."

**Học chiêu 2, Mai Hoa Kiếm Vũ.** Người chơi đánh thử lên năm cọc gỗ có tuyết phủ. Đủ năm nhát trong một lần ra chiêu thì tuyết trên cả năm cọc **cùng rơi xuống một lúc**.

> **Cố Thanh Loan:** "Mai tới tập. Đừng tới sớm quá."

**Lên cấp 5. Vào Vạn Kiếm Tông.** Trong phòng, trên bàn, còn nửa cái bánh.

## 3. Kinh nghiệm và quái

Chặng đầu phải đi nhanh. Đề xuất: **nhiệm vụ cho khoảng 8 phần kinh nghiệm, quái trên đường cho 2 phần**, nên làm hết nhiệm vụ là đủ cấp 5, không phải dừng lại cày. Bắt đầu từ cấp 5 mới cần cày, đúng như [cơ chế chơi](../co_che_choi.md).

Trước ngày tuyển người thì **chưa có yêu thú**, vì đất chưa nứt. Vì vậy nhiệm vụ 1 tới 5 chỉ có bóng kiếm, sói và người.

## 4. Game có sẵn gì, còn thiếu gì

| | Có sẵn | Còn thiếu |
|---|---|---|
| **Nhân vật chính** | Thẩm Dạ: đi, đánh thường, né, chiêu 1, chiêu 2 | Dáng bị thương (có thể để sau) |
| **Nhân vật khác** | Hình của Yến Sương, Hàn Liệt, Bạch Nhạn, vì họ là nhân vật chơi được. Lính tuần, bà lão | Thẩm Tùng, Cố Thanh Loan, Thiết Hoành, Đồng Vũ, trưởng lão |
| **Kẻ địch** | Hầu Yêu, Thiềm Yêu | Sói tuyết, người Hắc Vực, ba đối thủ trên đài |
| **Bóng kiếm** | Chưa có | Gợi ý: lấy hình Thẩm Dạ nhuộm ánh vàng trong suốt, cần gửi duyệt |
| **Bản đồ** | Chưa có bản đồ nào của Kim | Kiếm Trủng, Tuyết Lĩnh, Bạch Ngọc thành (đài đấu và bậc thềm), sân Võ Đường |
| **Hội thoại** | Hộp thoại, chân dung, câu chọn | Thoại đổi theo nhiệm vụ, hai người nói qua lại |
| **Nhiệm vụ** | Bảng nhiệm vụ trên màn hình, nhưng chỉ có hai việc viết cứng. Chữ "Lv. 1" và thanh kinh nghiệm mới chỉ là hình | Nhận, làm, trả nhiệm vụ thật. Cấp và kinh nghiệm thật. Lưu game |

## 5. Làm theo thứ tự nào

Không làm cả tám cùng lúc. Mỗi bước xong là chơi thử được:

1. **Phần máy nhiệm vụ.** Nhận việc, đếm việc, trả việc, lên cấp, lưu lại. Thử ngay trên bản đồ Chợ Đông đang có, chưa cần hình mới.
2. **Bản đồ Kiếm Trủng**, rồi nhiệm vụ 1 và 2. Đây là năm phút đầu tiên của game, nên làm kỹ nhất.
3. **Tuyết Lĩnh** và sói tuyết, nhiệm vụ 3.
4. **Bạch Ngọc thành**, nhiệm vụ 4 tới 7.
5. **Sân Võ Đường**, nhiệm vụ 8.

Bản đồ và hình mới vẫn theo cách cũ: gửi phương án trước, bạn chọn rồi mới dựng.
