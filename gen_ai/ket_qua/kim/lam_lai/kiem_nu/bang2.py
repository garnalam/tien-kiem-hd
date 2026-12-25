# Bảng chọn ý mới cho chiêu 2 và 3 kiếm nữ. python .../bang2.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/kim/lam_lai/kiem_nu/'; K = 14; PW, PH = 640, 415
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
CHON = dict(f1='2', f2='1', f3='1', g1='3', g2='2', g3='1', h1='2', h2='2', h3='2', i1='3', i2='4', i3='4', j1='3', j2='3', j3='1', k1='2', k2='2', k3='2')
Y = [('CHIÊU 2: múa kiếm, bỏ hẳn hoa mai', None),
 ('2A. Ngũ Hoàn: múa qua năm vòng vàng', 'f', ('Mỗi đường kiếm vẽ ra một vòng vàng, cô bay xuyên qua', 'Các vòng xếp thành đường hầm tới địch', 'Đâm xuyên một mạch, vòng nổ nối nhau'), 'Luật: mỗi vòng chui qua cô nhanh thêm một nấc. Địch thoát bằng cách bước ra khỏi hàng vòng.'),
 ('2B. Kim Tiễn: cắt giấy vàng bằng kiếm', 'g', ('Kiếm rạch lên tấm giấy vàng dựng giữa không', 'Giấy mở thành bức cắt giấy khổng lồ sau lưng địch', 'Rạch đôi bức tranh, mảnh giấy sắc cuốn quanh địch'), 'Luật: năm nhát múa là năm nhát cắt, cắt càng đủ thì nhát cuối càng nhiều mảnh.'),
 ('2C. Song Kiếm: kiếm thật và kiếm sáng tím', 'h', ('Rút thêm một kiếm sáng, múa đôi tay', 'Hai vệt vàng, tím bện nhau quanh địch', 'Hai lưỡi lớn khép lại như kéo cắt'), 'Luật: tay phải chém, tay trái đỡ rồi đổi vai; đây là chiêu nhanh và nhiều nhát nhất của cô.'),
 ('CHIÊU 3: lùi lại rồi chém chéo, dành cho kẻ to hơn mình, bỏ mặt băng', None),
 ('3A. Nhuyễn Kiếm: mượn lực, kiếm cong rồi bật', 'i', ('Địch bổ xuống, lưỡi kiếm mềm uốn cong mà đỡ', 'Trượt lùi, kiếm cong như cung, giữ nguyên lực', 'Kiếm bật thẳng, vết chém quất ra như roi'), 'Luật: địch đánh càng mạnh, nhát trả càng mạnh.'),
 ('3B. Trảm Ảnh: chém vào cái bóng của địch', 'j', ('Cô lùi, bóng địch đổ dài tới chân cô', 'Chém xuống cái bóng, bóng đứt đôi', 'Vết chém hiện lên trên người địch'), 'Luật: địch càng to, bóng càng dài, cô đứng xa vẫn chém tới. Ý này từng phác cho rìu nữ nhưng chưa dùng.'),
 ('3C. Thoái Bộ Liên Trảm: lùi ba bước, treo ba lưỡi kiếm', 'k', ('Mỗi bước lùi để lại một lưỡi sáng đứng im', 'Địch đuổi theo thì tự lao vào lưỡi sáng', 'Cô xông lên, các lưỡi nhập thành một nhát chéo'), 'Luật: địch đuổi thì bị cắt, địch đứng lại thì cô có thời gian gom đủ lưỡi.')]
hg = lambda y: 58 if y[1] is None else 48 + PH + 34 + 34 + 14
W = 3 * PW + 4 * K; V = Image.new('RGB', (W, 100 + sum(map(hg, Y))), (18, 17, 24)); d = ImageDraw.Draw(V)
d.text((K, 6), 'Kiếm nữ Yến Sương: ý mới cho chiêu 2 và chiêu 3', font=f(38, 1), fill=(255, 214, 110)); d.text((K, 60), 'Mỗi chiêu chọn một ý. Hoa mai và mặt băng đã bỏ hẳn. Đây là phác từng khoảnh khắc, chưa phải hoạt ảnh.', font=f(22), fill=(205, 200, 190)); y = 100
for v in Y:
    if v[1] is None: d.rectangle((0, y, W, y + 48), fill=(74, 50, 104)); d.text((K, y + 4), v[0], font=f(28, 1), fill=(255, 240, 210)); y += hg(v); continue
    d.text((K, y + 4), v[0], font=f(30, 1), fill=(255, 222, 130))
    for j in range(3):
        q = f'{v[1]}{j + 1}'; x = K + j * (PW + K); V.paste(Image.open(f'{R}{q}_{CHON[q]}_0.png').convert('RGB').crop((0, 0, 256, 166)).resize((PW, PH), 0), (x, y + 48)); assert f(22).getlength(v[2][j]) <= PW, v[2][j]; d.text((x, y + 48 + PH + 3), v[2][j], font=f(22), fill=(240, 236, 226))
    assert f(22, 1).getlength(v[3]) < W - 2 * K; d.text((K, y + 48 + PH + 36), v[3], font=f(22, 1), fill=(150, 214, 190)); y += hg(v)
V.save('gen_ai/tong_hop/kiem_nu_chieu23_y_moi.png'); print(V.size)
