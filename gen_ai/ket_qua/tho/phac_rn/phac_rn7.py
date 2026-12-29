# Bảng phác lần 7 rìu nam: 4 hướng sang, sáng hơn sau khi user chê Xem Vân "quê mùa" (phac_rn7_gen.py). python gen_ai/ket_qua/tho/phac_rn/phac_rn7.py
s = open('gen_ai/ket_qua/tho/phac_rn/phac_rn4.py', encoding='utf8').read()
dau, sau = s.split('HANG = [')[0], s.split('def gay')[1]
HANG = [('A. Kim Liệt (giữ cách đánh Xem Vân, đổi hình cho rực)', 'Vẫn là đứng nhìn rồi một nhát, nhưng thay vạch vân mảnh bằng vết nứt vàng nung đỏ rực trên thân quái (như đồ gốm hàn vàng), càng nhìn càng nóng sáng. Nhát bổ là một lưỡi sáng trắng vàng cao hơn cả màn hình, quái vỡ thành mảnh đá đen tóe lửa vàng.',
         'Đã soát: vết nứt vàng trên thân địch chưa ai dùng. Lưỡi sáng dọc cả màn hơi gần Lạc Nhật (đao nữ 5) ở chỗ một nhát lớn. Đấu 1 người: thấy vết nứt trên người là biết phải chạy.',
         ('m_van1b', '1. đứng nhìn: vết nứt vàng nung hiện trên quái'), ('m_van2', '2. một nhát: lưỡi sáng xé dọc màn, quái vỡ')),
        ('B. Trọng Sơn (rìu nặng như núi, trọng lực đè bẹp)', 'Anh từ từ nâng rìu, không khí cong đi trong quầng tím: đá thiên thạch đen và cả bầy quái mất trọng lượng, nổi lơ lửng quanh anh. Anh hạ rìu: một cột trọng lực ập xuống, đá và quái bị đè bẹp xuống đất, để lại hố sâu viền vàng.',
         'Đã soát: chưa ai dùng trọng lực. Nhấc lơ lửng hơi giống bọt khí trượng nam 3 và cảnh 2 bảng Địa Chấn, nhưng ở đây là đè bẹp xuống chứ không hất văng. Đấu 1 người: đối thủ bị nhấc lên rồi nện xuống, ngắt chiêu.',
         ('m_luc1', '1. nâng rìu: đá và quái nổi lơ lửng trong quầng tím'), ('m_luc2', '2. hạ rìu: cột trọng lực đè bẹp, hố viền vàng')),
        ('C. Việt Đồng (pháp tướng rìu đế vương)', 'Cái Việt là rìu đồng nghi lễ của bậc đế vương thời cổ, tượng trưng quyền cầm quân. Sau lưng anh dựng lên một bóng rìu Việt đồng xanh khổng lồ, mặt thao thiết dữ tợn, chữ triện vàng rực. Anh vung rìu, rìu đồng vung theo, quét một vầng trăng sáng trắng.',
         'Đã soát: chưa ai có đồ đồng cổ, mặt thao thiết. Bóng vũ khí to sau lưng hơi gần "vũ khí khổng lồ" đã lặp, nhưng không rơi từ trời: nó đứng sau lưng như cờ trận và chém cùng anh. Đấu 1 người: tầm đánh rộng gấp mấy lần.',
         ('m_viet1', '1. rìu Việt đồng khổng lồ dựng sau lưng'), ('m_viet2', '2. anh vung rìu, rìu đồng chém cùng')),
        ('D. Long Mạch (đọc mạch đất, chặt đúng huyệt)', 'Như thầy phong thủy đọc long mạch: anh chạm tay xuống đất, mạng mạch sáng ngọc lam tỏa ra dưới đất như bản đồ sông, chạy qua chân từng con quái, cùng dồn về một huyệt dưới chân anh. Anh chặt đúng huyệt: ánh sáng phun lên dọc mọi mạch như suối phun, hất tung quái đứng trên đó.',
         'Đã soát: mạch sáng chảy dưới đất HƠI GIỐNG Ngân Hà (quạt nữ 4) và Mạch Ngọc bảng 4; cột sáng phun hơi giống côn nam 4. Đấu 1 người: đứng tránh khỏi mạch là thoát.',
         ('m_mach1', '1. chạm đất: mạch sáng tỏa dưới chân bầy quái'), ('m_mach2', '2. chặt đúng huyệt: sáng phun lên dọc mạch'))]
TD = "'Thổ rìu nam Nghiêm Thạch, phác lần 7: bốn hướng sang, rực hơn'"
sau = (sau.replace("'Thổ rìu nam Nghiêm Thạch, phác lần 4: đá ngọc, pha lê xanh'", TD)
       .replace("'Mỗi ý hai cảnh gen liền khối (người, quái, hiệu ứng cùng ánh sáng). Đây là ảnh ý tưởng; làm thật vẫn là nhân vật trong game, rìu đúng hình gốc.'",
                "'Chiêu đã duyệt nào cũng có một hình lớn, rực trên nền tối; Xem Vân chỉ có vạch mảnh, bụi be nên quê.'")
       .replace('riu_nam_bo5_phac4.png', 'riu_nam_bo5_phac7.png').replace('(140, 255, 190)', '(255, 215, 120)').replace('(16, 22, 20)', '(18, 18, 24)').replace('(30, 40, 36)', '(36, 36, 46)'))
exec(dau + 'def gay' + sau)
