"""So do khoi bo cuc vung Trung Chau (dau vao cho PixelLab, khong phai anh game).
   python tools/so_do_vung.py <thu-muc-project>  -> gen_ai/ban_do/trung_chau/vung/so_do{,_nhan}.png"""
import sys, math
from PIL import Image, ImageDraw, ImageFont
G = sys.argv[1]; D = G + '/gen_ai/ban_do/trung_chau/vung/'
N = 400; C = N / 2; R = 196
hexp = [(C + R * math.cos(math.radians(a)), C + R * math.sin(math.radians(a))) for a in range(0, 360, 60)]   # dinh phang: canh tren/duoi
def ve(nhan):
    S = 3 if nhan else 1; im = Image.new('RGB', (N * S, N * S), (24, 26, 32)); d = ImageDraw.Draw(im)
    P = lambda pts: [(x * S, y * S) for x, y in pts]
    d.polygon(P(hexp), fill=(118, 168, 82))                              # dong co trung lap
    # 6 khu vuc: tam giac tu tam ra moi canh, to sac thai nuoc ben kia (nhat dan ve phia thanh)
    khu = {'N': ((70, 140, 200), 270), 'NE': ((196, 150, 80), 330), 'SE': ((214, 188, 70), 30), 'S': ((70, 54, 84), 90), 'SW': ((168, 170, 176), 150), 'NW': ((176, 70, 52), 210)}
    for k, (col, a) in khu.items():
        a0, a1 = math.radians(a - 30), math.radians(a + 30)
        for t in range(10, 0, -1):
            r = R * (0.42 + 0.58 * t / 10); mix = t / 10
            c = tuple(int(118 * (1 - mix) + col[i] * mix) if i == 0 else int((168, 82)[i - 1] * (1 - mix) + col[i] * mix) for i in range(3))
            d.polygon(P([(C, C), (C + r * math.cos(a0), C + r * math.sin(a0)), (C + r * math.cos(a1), C + r * math.sin(a1))]), fill=c)
    # rung phong (NW), doi (NE), ruong o vuong (SE), da (SW), pha tich (S)
    for i in range(8):                                                   # ruong lua: phia nam duong Tho, khong de len duong
        for j in range(4):
            x, y = 252 + i * 14 - j * 5, 268 + j * 16
            dx, dy = 75, 40; t = ((x + 6 - 262) * dx + (y + 6 - 240) * dy) / (dx * dx + dy * dy)
            xa, ya = 262 + dx * t, 240 + dy * t
            if ((x + 6 - xa) ** 2 + (y + 6 - ya) ** 2) ** .5 > 13 and abs(x + 6 - C) * .577 + abs(y + 6 - C) < 160 and x < 330:
                d.rectangle(P([(x, y), (x + 12, y + 13)]), fill=(232, 204, 90), outline=(150, 128, 50))
    # song Trung Ha: tu canh bac chay xuong hao thanh roi ra canh tay nam
    song = [(214, 4), (208, 40), (196, 80), (186, 112), (150, 128), (112, 150), (92, 200), (84, 250), (78, 280), (70, 300)]
    d.line(P(song), fill=(62, 132, 206), width=11 * S, joint='curve')
    # duong quan dao: tu cong thanh ra 6 ai
    huong = {'N': 270, 'NE': 330, 'SE': 30, 'S': 90, 'SW': 150, 'NW': 210}
    O = {k: (C + 158 * math.cos(math.radians(v)), C + 158 * math.sin(math.radians(v))) for k, v in huong.items()}   # ai: giua canh luc giac
    cong = {'N': (C, 136), 'NE': (262, 160), 'SE': (262, 240), 'S': (C, 264), 'SW': (138, 240), 'NW': (138, 160)}
    for k in O: d.line(P([cong[k], O[k]]), fill=(204, 184, 140), width=7 * S)
    # thanh Trung Chau: tuong vuong + 7 khu
    d.rectangle(P([(136, 136), (264, 264)]), fill=(150, 150, 144), outline=(96, 90, 84), width=6 * S)
    kv = {'Hau uyen': ((176, 140, 224, 160), (90, 160, 110)), 'Ngu Hanh Dien': ((166, 160, 234, 192), (212, 160, 60)),
          'Thien Co Cac': ((234, 150, 260, 192), (150, 110, 160)), 'Pho Tay': ((140, 192, 176, 258), (180, 130, 100)),
          'Quang truong': ((176, 192, 224, 232), (196, 196, 186)), 'Cho Dong': ((224, 192, 260, 258), (200, 110, 80)),
          'Dich tram': ((176, 232, 224, 260), (150, 116, 76))}
    for k, (b, col) in kv.items(): d.rectangle(P([b[:2], b[2:]]), fill=col, outline=(70, 64, 60), width=S)
    # dia diem ngoai thanh (cham) + ai (o vuong)
    dem = lambda k, t, l=0: (cong[k][0] + (O[k][0] - cong[k][0]) * t + l * -math.sin(math.radians(huong[k])), cong[k][1] + (O[k][1] - cong[k][1]) * t + l * math.cos(math.radians(huong[k])))
    dd = {'Ben do Trung Ha': dem('N', .62, -12), 'Rung Phong Do': dem('NW', .5), 'Doi Vong Nguyet': dem('NE', .5), 'Binh An tran': dem('SE', .25),
          'Ruong Lua Vang': dem('SE', .45, 30), 'Hoang Mieu': dem('S', .5, -22), 'Thach Linh': dem('SW', .4), 'Long Mach Dong': dem('SW', .62, 24)}
    for k, (x, y) in dd.items(): d.ellipse(P([(x - 7, y - 7), (x + 7, y + 7)]), fill=(90, 70, 50) if k != 'Long Mach Dong' else (30, 20, 20), outline=(40, 30, 24), width=S)
    ai = {'Ai Thuy': O['N'], 'Ai Hoa': O['NE'], 'Ai Tho': O['SE'], 'Ai Hac Am': O['S'], 'Ai Kim': O['SW'], 'Ai Moc': O['NW']}
    for k, (x, y) in ai.items():
        d.rectangle(P([(x - 10, y - 8), (x + 10, y + 8)]), fill=(120, 40, 32), outline=(250, 210, 120), width=S)
    if nhan:
        f = ImageFont.truetype('arial.ttf', 30); g = ImageFont.truetype('arial.ttf', 22)
        for k, (b, _) in kv.items(): d.text(((b[0] + b[2]) / 2 * S, (b[1] + b[3]) / 2 * S), k, fill=(0, 0, 0), font=g, anchor='mm')
        for k, (x, y) in dd.items(): d.text((x * S, (y + (-15 if y < C else 15)) * S), k, fill=(255, 255, 255), font=f, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
        for k, (x, y) in ai.items():
            d.text((x * S, (y + (-18 if y < C else 18)) * S), k, fill=(255, 230, 120), font=f, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
        d.text((C * S, 286 * S), '(Dia cung: duoi Quang truong)', fill=(220, 200, 255), font=g, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    return im
ve(False).save(D + 'so_do.png'); ve(True).save(D + 'so_do_nhan.png')
