# Bảng phác chiêu 2 rìu nam lần 2 (23/12): 3 ý tông vàng thổ (phac_rn9_gen.py). python gen_ai/ket_qua/tho/phac_rn/phac_rn9.py
s = open('gen_ai/ket_qua/tho/phac_rn/phac_rn4.py', encoding='utf8').read()
dau, sau = s.split('HANG = [')[0], s.split('def gay')[1]
HANG = [('A. Lạn Kha (thời gian dừng lại)', 'Điển tích chàng tiều phu xem tiên đánh cờ, về nhà cán rìu đã mục. Anh nhìn lâu tới mức thời gian quanh anh ngừng: cả cảnh nhạt thành màu tranh cổ vàng úa, hạt sáng vàng và lá treo giữa không, quái đứng im giữa lúc nhảy. Chỉ anh còn màu, thong thả đi qua bổ từng con, mỗi nhát để lại một vệt sáng treo trong không khí. Lớp kính vỡ, thời gian chạy lại, mọi vệt chém cùng trúng một lúc.',
         'Đã soát: chưa ai làm dừng thời gian. Cơ chế khác chiêu 1 (khống chế đứng im + dồn sát thương, không nhấc lên). Đấu 1 người: đối thủ khựng lại trong vùng, các nhát nổ dồn một lần.',
         ('o_kha1', '1. thời gian dừng, chỉ anh còn màu'), ('o_kha2', '2. vệt chém treo quanh quái, lớp kính nứt')),
        ('B. Hổ Nhãn Giáp (giáp đá mắt hổ đỡ đòn, rồi phản một nhát)', 'Như ở đại hội, đối thủ đánh hai mươi chiêu anh đỡ đủ hai mươi. Giáp đá mắt hổ nâu vàng óng mọc phủ vai, tay, ngực anh, khe giáp sáng vàng nung. Quái chém vào chỉ tóe tia vàng. Bị đánh càng nhiều giáp càng sáng, rồi giáp nổ tung thành bão mảnh đá vàng óng đúng lúc anh quét một vòng rìu rộng.',
         'Đã soát: chưa ai có giáp đá. Đao nam 3 (Đốt Máu) cũng là chiêu tăng sức quanh người nhưng là lửa và vương miện. Đấu 1 người: đánh vào anh lúc này là tự hại mình.',
         ('o_giap1', '1. giáp đá mắt hổ phủ người, quái chém tóe tia'), ('o_giap2', '2. giáp nổ thành bão mảnh đá vàng, quét một vòng rìu')),
        ('C. Đêm Gió Tường Tây (đổi cảnh: đêm bão năm xưa)', 'Cả sân hóa thành đoạn tường tây trong đêm bão năm anh mười sáu tuổi: mưa xiên ánh đèn lồng vàng, chớp hổ phách, cờ rách, quái leo qua lỗ châu mai. Giữa bão có một sợi tiếng đàn sáng mảnh. Lần này anh quay về phía tiếng đàn, bổ một nhát dọc theo nó, xẻ màn mưa dạt hai bên như rèm, quái bị cuốn khỏi tường.',
         'Đã soát: đổi cả cảnh như Lạc Nhật, Ngân Hà. Màn mưa bị xẻ là hình mới; vệt chém dài hơi gần Lạc Nhật. Đấu 1 người: đẩy đối thủ ra mép.',
         ('o_gio1', '1. tường tây đêm bão, sợi tiếng đàn bay qua'), ('o_gio2', '2. một nhát theo tiếng đàn, màn mưa tách đôi'))]
TD = "'Rìu nam Nghiêm Thạch, phác chiêu 2 lần 2: tông vàng thổ'"
sau = (sau.replace("'Thổ rìu nam Nghiêm Thạch, phác lần 4: đá ngọc, pha lê xanh'", TD)
       .replace("'Mỗi ý hai cảnh gen liền khối (người, quái, hiệu ứng cùng ánh sáng). Đây là ảnh ý tưởng; làm thật vẫn là nhân vật trong game, rìu đúng hình gốc.'",
                "'Tông hợp giáp vàng: vàng kim nung, hổ phách, đá mắt hổ, trắng vàng; chỉ chiêu 1 là tím. Sạch, không bụi đất.'")
       .replace('riu_nam_bo5_phac4.png', 'riu_nam_chieu2_phac2.png').replace('(140, 255, 190)', '(255, 210, 120)').replace('(16, 22, 20)', '(24, 19, 14)').replace('(30, 40, 36)', '(46, 36, 26)'))
exec(dau + 'def gay' + sau)
