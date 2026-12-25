# Cơ chế vận hành cây kỹ năng

Phiên bản 1.0, 17/12/2026. Áp dụng chung cho mọi phái. Ví dụ đầy đủ một cây: [kiem_khach.md](kiem_khach.md).

Tài liệu này chỉ nói **cây vận hành thế nào**. Kỹ năng cụ thể của từng phái viết riêng. Phím bấm chưa chốt nên không nhắc tới.

## 1. Cây kỹ năng là gì

Mỗi phái có một cây. Người chơi đi từ trên xuống, càng xuống càng rẽ nhiều nhánh, và cuối cùng phái gốc **tiến hóa thành 1 trong 2 class nâng cao**.

```
                  CLASS GỐC                cấp 1
        ô rẽ ──── Chiêu 1 ──── ô rẽ
        ô rẽ ──── Chiêu 2 ──── ô rẽ
        ô rẽ ──── Chiêu 3 ──── ô rẽ
        ô rẽ ──── Chiêu 4 ──── ô rẽ
        ô rẽ ──── Chiêu 5 ──── ô rẽ
                      │
            CỬA TIẾN HÓA                   cấp 30
      điểm + cốt truyện + thử thách
            ┌─────────┴─────────┐
      CLASS NÂNG CAO 1    CLASS NÂNG CAO 2
        cây mới             cây mới
            │                   │
         ngã rẽ              ngã rẽ        cấp 45
          ┌─┴─┐               ┌─┴─┐
          …   …               …   …        cấp 60
```

**Năm nguyên tắc:**

1. Ai cũng học đủ 5 chiêu chính. Điểm dùng để chọn **lối chơi**.
2. Không bao giờ đủ điểm để lấy hết.
3. Hai hướng tiến hóa **đều tấn công**, nhưng đánh khác nhau rõ rệt.
4. Lên class mới thì giữ nguyên mọi thứ đã có.
5. Ô quan trọng phải **đổi cách đánh**, không chỉ cộng số.

## 2. Cây gồm những ô nào

| Loại ô | Làm gì | Tốn điểm |
|---|---|---|
| **Chiêu chính** | 5 chiêu của phái, tới cấp là tự học | 0 |
| **Biến chiêu** | Đổi cách một chiêu chính hoạt động. Mỗi chiêu có 2 kiểu, **chọn 1** | 2 |
| **Nội tại** | Luôn có tác dụng, không cần bấm | 2 |
| **Chiêu phụ** | Chiêu nhỏ để né, đỡ hoặc áp sát | 2 |
| **Ô nối** | Nối hai bên cây, dành cho người trộn hai hướng | 2 |
| **Chỉ số** | HP, tốc độ, công... mỗi ô có 3 bậc | 1 mỗi bậc |

## 3. Cách xếp cây

5 chiêu chính là thân cây. Các ô nằm hai bên, **mỗi bên là một hướng tiến hóa**.

| Mở ở cấp | Bên trái (hướng 1) | Thân | Bên phải (hướng 2) |
|---|---|---|---|
| 1 | Chỉ số · Biến chiêu 1A | **Chiêu 1** | Biến chiêu 1B · Chỉ số |
| 5 | Chỉ số · Biến chiêu 2A · Nội tại | **Chiêu 2** | Nội tại · Biến chiêu 2B · Chỉ số |
| 10 | Chỉ số · Biến chiêu 3A · Chiêu phụ | **Chiêu 3** | Chiêu phụ · Biến chiêu 3B · Chỉ số |
| 16 | Chỉ số · Biến chiêu 4A · Nội tại | **Chiêu 4** | Nội tại · Biến chiêu 4B · Chỉ số |
| 20 | | **2 ô nối** | |
| 24 | Chỉ số · Biến chiêu 5A | **Chiêu 5** | Biến chiêu 5B · Chỉ số |

Phái nào cũng theo khuôn này, nên người chơi đổi phái vẫn hiểu ngay và game chỉ cần một màn hình cây.

## 4. Điểm kỹ năng

- Từ cấp 2, **mỗi cấp được 1 điểm**.
- Điểm chỉ tới từ lên cấp. Không bán điểm.

| | Cấp 30 | Cấp 60 |
|---|---|---|
| Điểm có được | **29** | **59** |
| Cần để lấy hết | 56 | 91 |

56 điểm của cây đầu gồm: chỉ số 30, biến chiêu 10, nội tại 8, chiêu phụ 4, ô nối 4.

## 5. Luật khi cộng điểm

1. Ô mở theo cấp. Đã tới cấp thì lấy ô nào trước cũng được.
2. Biến chiêu A và B của **cùng một chiêu** khóa nhau. Các chiêu khác nhau thì trộn thoải mái, ví dụ 1A, 2B, 3B.
3. Ô nối cần **ít nhất 6 điểm ở mỗi bên**.
4. Điểm dùng ở bên nào thì tính cho hướng đó. Điểm ô nối không tính cho bên nào.
5. **Tẩy điểm:** 3 lần đầu miễn phí, sau đó tốn bạc. Chỉ tẩy khi không đánh nhau.

## 6. Các chiêu nối với nhau: ấn và nổ ấn

Mọi phái dùng chung luật này. Nó làm cho **thứ tự ra chiêu** có ý nghĩa.

| | Luật |
|---|---|
| **Gắn ấn** | Chiêu 1, 3, 4 trúng địch thì để lại 1 ấn |
| **Nổ ấn** | Chiêu 2 và 5 làm nổ hết ấn, càng nhiều ấn càng đau |
| **Giới hạn** | Tối đa 5 ấn mỗi địch, giữ 8 giây |

- Người mới cứ đánh là được.
- Người chơi giỏi gom đủ ấn rồi mới nổ.
- Biến chiêu và nội tại có thể đổi luật này, ví dụ gắn 2 ấn một lần, hoặc nổ lan sang địch bên cạnh.

## 7. Chiêu mạnh lên bằng gì

| Nguồn | Cho gì |
|---|---|
| **Lên cấp và đồ** | Tăng Công. Mọi chiêu tự mạnh theo Công |
| **Điểm kỹ năng** | Chọn lối chơi: biến chiêu, nội tại, chỉ số |
| **Tiến hóa** | Luật đánh mới, chiêu mới |

Chiêu không có cấp riêng để nâng. Nhờ vậy điểm kỹ năng không bị tốn vào việc tăng sát thương cho từng chiêu.

## 8. Cửa tiến hóa ở cấp 30

Cần đủ **cả ba**:

| Điều kiện | Lấy từ đâu |
|---|---|
| Cấp 30 và **12 điểm** ở bên muốn lên | Cày quái, nhiệm vụ, săn trùm |
| Xong chương truyện làm mốc | Cốt truyện |
| Thắng thử thách riêng của class đó | Đánh một mình |

- Đủ 12 điểm cả hai bên thì được chọn.
- Thua thử thách thì làm lại được ngay.
- Muốn đổi sang class kia thì làm thử thách của class kia. Không phải tạo lại nhân vật.

Cốt truyện là **điều kiện để mở cửa**. Giữa hai cửa, người chơi tự do săn quái, săn trùm, đi sự kiện.

## 9. Sau khi tiến hóa, cấp 30 tới 60

Giữ nguyên 5 chiêu và các ô đã lấy, rồi có thêm cây mới của class đó:

| Cấp | Mở | Điểm |
|---|---|---|
| 30 | **Luật riêng của class**, thay đổi hẳn cách đánh | 0 |
| 31 | 3 ô chỉ số | 9 |
| 35 | Chiêu mới thứ nhất | 2 |
| 40 | 3 nội tại, và 5 ô nâng chiêu cũ theo class mới | 16 |
| 45 | **Ngã rẽ**, chọn 1 trong 2 | 3 |
| 50 | Chiêu mới thứ hai | 2 |
| 55 | **Tuyệt chiêu** | 3 |
| | **Cộng** | **35** |

Điểm mới cũng dùng được cho những ô còn bỏ lại ở cây cũ.

## 10. Ví dụ một người chơi

| Cấp | Việc xảy ra |
|---|---|
| 1 | Chọn Kiếm Khách, có chiêu 1 |
| 3 | Lấy **Liên Thiểm**: chiêu lướt giờ lướt được hai lần |
| 5 | Tự học chiêu 2. Bắt đầu biết gom ấn rồi nổ |
| 12 | Dồn điểm bên trái: tốc đánh, HP |
| 18 | Thử bên phải thấy không hợp, tẩy điểm miễn phí |
| 24 | Tự học chiêu 5 |
| 30 | Có 12 điểm bên trái, xong chương truyện, thắng cái bóng của mình → **Ảnh Kiếm** |
| 45 | Ngã rẽ: chọn một bóng mạnh thay vì nhiều bóng yếu |
| 60 | Hai Ảnh Kiếm gặp nhau vẫn khác nhau vì chọn ô khác nhau |

## 11. Mở rộng về sau

Không sửa cây cũ, chỉ thêm vào. Xếp từ ít công tới nhiều công:

1. Thêm ô nối, thêm nội tại.
2. Thêm biến chiêu thứ ba cho từng chiêu.
3. Thêm chiêu chính thứ 6, thứ 7, người chơi chọn 5 chiêu để mang.
4. Thêm bậc class sau cấp 60.
5. Thêm phái mới, dùng lại đúng khuôn này.

## 12. Chưa chốt

- Phím bấm.
- Chương truyện nào là mốc cấp 30.
- Đồ ảnh hưởng tới cây kỹ năng ra sao.
- Các con số trong tài liệu này chưa được thử trong game.
