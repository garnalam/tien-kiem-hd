# Bảng phác chiêu 2 rìu nam (23/12): 3 ý, chung tông Trọng Sơn (phac_rn8_gen.py). python gen_ai/ket_qua/tho/phac_rn/phac_rn8.py
s = open('gen_ai/ket_qua/tho/phac_rn/phac_rn4.py', encoding='utf8').read()
dau, sau = s.split('HANG = [')[0], s.split('def gay')[1]
HANG = [('A. Lạn Kha (thời gian dừng lại)', 'Điển tích chàng tiều phu xem tiên đánh cờ, về nhà cán rìu đã mục. Anh nhìn lâu tới mức thời gian quanh anh ngừng: cả cảnh phủ một lớp tím nhạt như kính đông, mảnh pha lê treo giữa không, quái đứng im giữa lúc nhảy. Chỉ anh còn màu, thong thả đi qua bổ từng con, mỗi nhát để lại một vệt sáng treo trong không khí. Lớp kính vỡ, thời gian chạy lại, mọi vệt chém cùng trúng một lúc.',
         'Đã soát: chưa ai làm dừng thời gian. Cơ chế khác chiêu 1 (khống chế đứng im + dồn sát thương, không nhấc lên). Đấu 1 người: đối thủ khựng lại trong vùng, các nhát nổ dồn một lần.',
         ('n_kha1b', '1. thời gian dừng, chỉ anh còn màu'), ('n_kha2b', '2. vệt chém treo quanh quái, lớp kính nứt')),
        ('B. Hắc Diệu Giáp (giáp pha lê đỡ đòn, rồi phản một nhát)', 'Như ở đại hội, đối thủ đánh hai mươi chiêu anh đỡ đủ hai mươi. Giáp pha lê vỏ chai đen bóng mọc phủ vai, tay, ngực anh, khe giáp sáng tím. Quái chém vào chỉ tóe tia vàng. Bị đánh càng nhiều giáp càng sáng, rồi giáp nổ tung thành bão mảnh pha lê đúng lúc anh quét một vòng rìu rộng.',
         'Đã soát: chưa ai có giáp pha lê. Đao nam 3 (Đốt Máu) cũng là chiêu tăng sức quanh người nhưng là lửa và vương miện. Đấu 1 người: đánh vào anh lúc này là tự hại mình.',
         ('n_giap1b', '1. giáp vỏ chai mọc phủ người, quái chém tóe tia'), ('n_giap2', '2. giáp nổ thành bão pha lê, quét một vòng rìu')),
        ('C. Đêm Gió Tường Tây (đổi cảnh: đêm bão năm xưa)', 'Cả sân hóa thành đoạn tường tây trong đêm bão năm anh mười sáu tuổi: mưa bạc xiên, chớp tím, cờ rách, quái leo qua lỗ châu mai. Giữa bão có một sợi tiếng đàn sáng mảnh. Lần này anh quay về phía tiếng đàn, bổ một nhát dọc theo nó, xẻ màn mưa dạt hai bên như rèm, quái bị cuốn khỏi tường.',
         'Đã soát: đổi cả cảnh như Lạc Nhật, Ngân Hà. Màn mưa bị xẻ là hình mới; vệt chém dài hơi gần Lạc Nhật. Đấu 1 người: đẩy đối thủ ra mép.',
         ('n_gio1', '1. tường tây đêm bão, sợi tiếng đàn bay qua'), ('n_gio2', '2. một nhát theo tiếng đàn, màn mưa tách đôi'))]
TD = "'Rìu nam Nghiêm Thạch, phác chiêu 2: cùng tông Trọng Sơn'"
sau = (sau.replace("'Thổ rìu nam Nghiêm Thạch, phác lần 4: đá ngọc, pha lê xanh'", TD)
       .replace("'Mỗi ý hai cảnh gen liền khối (người, quái, hiệu ứng cùng ánh sáng). Đây là ảnh ý tưởng; làm thật vẫn là nhân vật trong game, rìu đúng hình gốc.'",
                "'Chung màu với chiêu 1 (tím trọng lực, pha lê vỏ chai, viền trắng vàng), sạch, không bụi đất. Mỗi ý một cơ chế khác chiêu 1.'")
       .replace('riu_nam_bo5_phac4.png', 'riu_nam_chieu2_phac.png').replace('(140, 255, 190)', '(225, 190, 255)').replace('(16, 22, 20)', '(18, 16, 26)').replace('(30, 40, 36)', '(36, 32, 50)'))
exec(dau + 'def gay' + sau)
