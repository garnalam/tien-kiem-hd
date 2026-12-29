# Bảng phác lần 5 rìu nam: cảnh và chất liệu vùng Thổ, ngọc xanh nằm trong đá (phac_rn5_gen.py). python gen_ai/ket_qua/tho/phac_rn/phac_rn5.py
s = open('gen_ai/ket_qua/tho/phac_rn/phac_rn4.py', encoding='utf8').read()
dau, sau = s.split('HANG = [')[0], s.split('def gay')[1]
HANG = [('A. Ngọc Trong Đá (điển Biện Hòa: đá thô, ngọc bên trong)', 'Anh vung rìu một đường rộng trên cao nguyên đá cát: con nào trúng bị bọc trong một lớp đá thô, đứng im như hòn đá. Nhát bổ thứ hai: vỏ đá nứt toác, ánh ngọc xanh từ bên trong bùng ra hất văng cả bầy.',
         'Ý truyện: như Biện Hòa ôm khối đá có ngọc mà không ai tin, Nghiêm Thạch giữ sự thật trong lòng. Đã soát: chưa ai hóa đá địch; "đông lại rồi vỡ" hơi giống đao nữ 1 (thủy tinh hổ phách). Đấu 1 người: trúng nhát đầu thì đứng im một nhịp.',
         ('k_ngoc_da1', '1. trúng rìu, quái bị bọc trong vỏ đá thô'), ('k_ngoc_da2b', '2. nhát thứ hai: đá nứt, ánh ngọc bùng ra')),
        ('B. Sóng Lúa (ruộng bậc thang dưới trăng)', 'Cả cảnh hóa ruộng bậc thang dưới trăng, lúa chín ánh bạc. Anh quét ngang một nhát thật rộng, cả cánh đồng gợn thành một con sóng lớn, hạt lúa sáng ngọc bay lên như đom đóm cuốn bầy đi.',
         'Ý truyện: Thổ nuôi cơm cả nước, năm nay lúa chết đen từ gốc. Đã soát: chưa ai dùng ruộng lúa; đổi cả cảnh như Lạc Nhật; hạt sáng bay hơi giống sao đom đóm của Ngân Hà. Đấu 1 người: sóng đi theo một hướng, né được.',
         ('k_ruong1', '1. cả sân hóa ruộng bậc thang dưới trăng'), ('k_ruong2', '2. quét ngang: cả cánh đồng dậy sóng')),
        ('C. Tường Thành Khép (Trường Thành vây rồi đổ xuống)', 'Một đoạn tường thành đất nện có đèn ngọc trên mặt thành dựng lên quây nửa vòng quanh bầy. Anh đứng ở cửa mở, bổ xuống: cả đoạn tường đổ ập vào trong, gạch đá và ánh đèn ngọc tràn ra.',
         'Ý truyện: "Tường còn thì nhà còn"; Thạch Sơn Phái giữ Trường Thành Nam. Đã soát: chưa ai dựng tường; "mọc từ đất" là kiểu đã lặp, tường dựng lên nên hơi giống. Đấu 1 người: nhốt đối thủ, có khe để thoát.',
         ('k_tuong1', '1. tường thành quây nửa vòng quanh bầy'), ('k_tuong2', '2. bổ xuống: tường đổ ập vào trong')),
        ('D. Lăng Đất Nung (đạo quân trong lòng núi)', 'Cảnh hóa thành lòng Lăng Đất Nung, đèn ngọc leo lét, hàng hàng tượng lính đất nung đứng sau lưng anh, mắt sáng dần. Anh lao lên với rìu giơ cao, cả đạo quân giương giáo xông theo, thân nứt ánh ngọc.',
         'Ý truyện: Lăng Đất Nung là trụ trấn của vùng Thổ. Đã soát: lính cùng xông như phân thân phi tiêu nam 4 (ở đây là tượng lính); anh vẫn dẫn đầu và tự chém. Đấu 1 người: cả hàng lao thẳng, né sang bên được.',
         ('k_lang1', '1. trong lăng, tượng lính đất nung mở mắt'), ('k_lang2', '2. anh dẫn đầu, cả đạo quân xông theo')),
        ('E. Hẻm Núi Đỏ (một nhát xẻ đôi hẻm núi)', 'Cảnh hóa thành hẻm núi đá cát đỏ nhiều tầng dưới trời đêm xanh. Anh giơ rìu bổ thẳng xuống: một vết nứt ánh ngọc chạy dọc đáy hẻm xuyên qua cả bầy, hai vách đá hai bên trượt đổ.',
         'Ý truyện: "mỗi ngày một nhát", nhát bổ tách đá làm đôi. Đã soát: vết nứt là kiểu của chiêu K rìu (cọc đá theo đường nứt); vách đá nhiều tầng thì mới. Đấu 1 người: đường nứt thẳng, né sang bên được.',
         ('k_hem1', '1. cả cảnh hóa hẻm núi đá đỏ'), ('k_hem2', '2. bổ xuống: vết nứt ngọc xẻ dọc hẻm núi'))]
dau = dau.replace("'Thổ rìu nam Nghiêm Thạch, phác lần 4: đá ngọc, pha lê xanh'", "'Thổ rìu nam Nghiêm Thạch, phác lần 5: đất Thổ, ngọc trong đá'")
sau = (sau.replace("'Thổ rìu nam Nghiêm Thạch, phác lần 4: đá ngọc, pha lê xanh'", "'Thổ rìu nam Nghiêm Thạch, phác lần 5: đất Thổ, ngọc trong đá'")
       .replace("'Mỗi ý hai cảnh gen liền khối (người, quái, hiệu ứng cùng ánh sáng). Đây là ảnh ý tưởng; làm thật vẫn là nhân vật trong game, rìu đúng hình gốc.'",
                "'Cảnh và chất liệu vùng Thổ (đá cát, đất nung, ruộng bậc thang, tường thành), ngọc xanh nằm bên trong đá. Ảnh ý tưởng gen liền khối.'")
       .replace('riu_nam_bo5_phac4.png', 'riu_nam_bo5_phac5.png').replace('(140, 255, 190)', '(255, 205, 140)').replace('(16, 22, 20)', '(24, 20, 16)').replace('(30, 40, 36)', '(44, 36, 28)'))
exec(dau + 'def gay' + sau)
