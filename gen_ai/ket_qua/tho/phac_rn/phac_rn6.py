# Bảng phác lần 6 rìu nam: 6 ý user chọn 22/12, bám truyện đã duyệt (phac_rn6_gen.py). python gen_ai/ket_qua/tho/phac_rn/phac_rn6.py
s = open('gen_ai/ket_qua/tho/phac_rn/phac_rn4.py', encoding='utf8').read()
dau, sau = s.split('HANG = [')[0], s.split('def gay')[1]
HANG = [('1. Xem Vân (đứng nhìn, rồi một nhát tách đôi)', 'Anh đứng yên nhìn bầy quái như ba năm ngồi đọc tảng đá. Trên thân mỗi con hiện dần những đường vân mảnh sáng như vân đá, chỉ đúng chỗ sẽ vỡ. Rồi một nhát: con nào cũng tách đôi theo đường vân của nó.',
         'Đã soát: chưa ai có vân đánh dấu trên thân địch. Đấu 1 người: đứng nhìn càng lâu, vân càng rõ, nhát cuối càng nặng; đối thủ thấy vân trên người mình là biết phải chạy.',
         ('l_van1', '1. vân sáng hiện trên thân từng con'), ('l_van2', '2. một nhát: con nào cũng tách theo vân')),
        ('2. Lạn Kha (thời gian dừng lại)', 'Điển tích chàng tiều phu xem tiên đánh cờ, về nhà cán rìu đã mục. Anh nhìn lâu tới mức thời gian quanh anh ngừng lại: cảnh nhạt màu, lá rơi và bụi treo giữa không, quái đứng im giữa lúc nhảy. Chỉ anh còn màu, thong thả đi qua bổ từng con. Thời gian chạy lại thì mọi nhát cùng trúng một lúc.',
         'Đã soát: chưa ai làm chậm hay dừng thời gian. Đấu 1 người: đối thủ chậm hẳn trong vùng, các nhát dồn lại nổ một lần.',
         ('l_lankha1', '1. thời gian dừng, cảnh nhạt màu, chỉ anh còn màu'), ('l_lankha2', '2. vệt rìu treo quanh quái, màu trở lại')),
        ('3. Thạch Thân (hóa đá đỡ đòn, rồi phản một nhát)', 'Như ở đại hội: đối thủ đánh hai chục chiêu, anh đỡ đủ hai chục. Anh hóa thành tượng đá, quái chém vào chỉ làm vụn đá bay, vỏ đá nứt dần, khe nứt sáng ấm. Vỏ vỡ tung là lúc anh quét một nhát, càng bị đánh nhiều nhát càng mạnh.',
         'Đã soát: trượng nữ 3 có tượng nước làm mồi (tượng đứng riêng); ở đây chính anh hóa đá, đứng tại chỗ. Đấu 1 người: đánh vào anh lúc này là tự hại mình.',
         ('l_thach1', '1. anh hóa tượng đá, quái chém vào vụn đá bay'), ('l_thach2', '2. vỏ đá vỡ tung, anh quét một nhát')),
        ('4. Đêm Gió Tường Tây (đổi cảnh: đêm gió năm xưa)', 'Cả sân hóa thành đoạn tường tây trong đêm gió lớn năm anh mười sáu tuổi: mưa xiên, cờ rách, quái leo qua lỗ châu mai. Giữa tiếng gió có một sợi tiếng đàn rất mảnh. Lần này anh quay về phía tiếng đàn, bổ một nhát dọc theo nó, xẻ đôi cơn bão, quái bị thổi bay khỏi tường.',
         'Đã soát: đổi cả cảnh như Lạc Nhật, Ngân Hà. Cảnh 2 có sợi gió trắng xoắn TRÙNG quạt nam chiêu 2; làm thật sẽ đổi thành màn mưa bị xẻ dạt hai bên. Đấu 1 người: gió đẩy đối thủ ra mép tường.',
         ('l_gio1', '1. tường tây đêm gió, sợi tiếng đàn bay qua'), ('l_gio2', '2. một nhát theo tiếng đàn, bão tách đôi')),
        ('5. Địa Chấn (mặt đất cùng lên tiếng, nhiều nhịp)', 'Đúng như truyện: thôi không giữ trong lòng nữa, để cả mặt đất cùng lên tiếng. Anh dộng cán rìu theo nhịp như gõ trống. Mỗi nhịp, đá sỏi, cột gãy và quái quanh anh cùng nảy lên một lần, nhịp sau mạnh và rộng hơn nhịp trước.',
         'Đã soát: không vòng sóng dưới đất, không gai đá (là chiêu K). Bản đầu cảnh 2 gen ra vòng phiến đá nở như hoa nên đã gen lại. Đấu 1 người: mỗi nhịp hất đối thủ lên, ngắt chiêu của họ.',
         ('l_chan1', '1. nhịp đầu: đá sỏi và quái nảy lên'), ('l_chan2b', '2. nhịp sau: cả vùng bị hất cao')),
        ('6. Bá Phủ (chiêu cuối: gồng lâu, cả cảnh tách đôi)', 'Dồn cả ngày vào một nhát. Cả cảnh tối dần, im hẳn, chỉ còn một vệt sáng trên anh, bụi lắng xuống. Rồi một nhát chéo: cả khung hình nứt một đường sáng, nửa trên trượt lệch khỏi nửa dưới như tảng đá tách làm đôi.',
         'Đã soát: một nhát lớn hơi giống Lạc Nhật, nhưng không có mặt trời; cái lạ là chính cảnh vật bị chém lệch. Cảnh 2 là ảnh gen đã được cắt dời nửa trên dọc đường chém để thấy chỗ lệch (xem bức tường phía sau). Đấu 1 người: gồng lâu nên dễ bị ngắt.',
         ('l_ba1', '1. cả cảnh tối, im, anh đứng nhìn'), ('l_ba3', '2. một nhát: khung hình tách lệch theo đường chém'))]
TD = "'Thổ rìu nam Nghiêm Thạch, phác lần 6: đứng nhìn rất lâu, rồi một nhát'"
sau = (sau.replace("'Thổ rìu nam Nghiêm Thạch, phác lần 4: đá ngọc, pha lê xanh'", TD)
       .replace("'Mỗi ý hai cảnh gen liền khối (người, quái, hiệu ứng cùng ánh sáng). Đây là ảnh ý tưởng; làm thật vẫn là nhân vật trong game, rìu đúng hình gốc.'",
                "'6 ý bạn chọn, mỗi ý một cách dùng, bám truyện đã duyệt. Ảnh ý tưởng gen liền khối; làm thật vẫn là nhân vật trong game, rìu đúng hình gốc.'")
       .replace('riu_nam_bo5_phac4.png', 'riu_nam_bo5_phac6.png').replace('(140, 255, 190)', '(255, 205, 140)').replace('(16, 22, 20)', '(24, 20, 16)').replace('(30, 40, 36)', '(44, 36, 28)'))
exec(dau + 'def gay' + sau)
