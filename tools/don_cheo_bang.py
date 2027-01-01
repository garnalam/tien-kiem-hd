"""Bảng ảnh động J-JJ-JJJ hướng chéo của cả 20 người (hoặc hướng thẳng xuống / lên của 10 người vẽ lại ở tools/don_doc.py), ghép từ chính tấm hình của game (đã tính hệ số cỡ từng hướng).
py -X utf8 tools/don_cheo_bang.py <xuong|len|doc_xuong|doc_len> <ra.gif>"""
import re, sys
from PIL import Image, ImageDraw, ImageFont
N = [('kim_giao', 'Kim: nam giáo'), ('kim_giao_nu', 'Kim: nữ giáo'), ('kim_kiem_nam', 'Kim: nam kiếm'), ('kim_kiem', 'Kim: nữ kiếm'), ('moc_gay_nam', 'Mộc: nam gậy'), ('moc_gay', 'Mộc: nữ gậy'),
     ('moc_cung', 'Mộc: nam cung'), ('moc_cung_nu', 'Mộc: nữ cung'), ('thuy_truong', 'Thủy: nam trượng'), ('thuy_truong_nu', 'Thủy: nữ trượng'), ('thuy_quat_nam', 'Thủy: nam quạt'), ('thuy_quat', 'Thủy: nữ quạt'),
     ('hoa_dai_dao', 'Hỏa: nam đại đao'), ('hoa_dai_dao_nu', 'Hỏa: nữ đại đao'), ('hoa_tieu4_nam', 'Hỏa: nam tiêu'), ('hoa_tieu4', 'Hỏa: nữ tiêu'), ('tho_riu', 'Thổ: nam rìu'), ('tho_riu_nu', 'Thổ: nữ rìu'), ('tho_dan_nam', 'Thổ: nam đàn'), ('tho_dan_nu', 'Thổ: nữ đàn')]
G = open('nhan_vat/nhan_vat.gd', encoding='utf8').read(); CO = dict((a, float(b)) for a, b in re.findall(r'"(\w+)": ([\d.]+)', G[G.index('const CO_NGUOI'):G.index('const CO_DI')]))
H = open('nhan_vat/co_huong.gd', encoding='utf8').read(); huong, ra = sys.argv[1:3]; DOC = huong.startswith('doc_'); huong = huong.replace('doc_', '')
if DOC: N = [x for x in N if x[0].startswith(('kim', 'moc', 'tho_riu'))]
C, Y, COT, BUOC = 190, 156 if DOC and huong == 'len' else 148, 5, 0.06; F = ImageFont.truetype('ui/phong_chu/ark_pixel_12.ttf', 12)
def chuoi(nv):
    t_ = '' if DOC else '_cheo'; s = open(f'chien_dau/{nv}_combo{t_}.gd', encoding='utf8').read(); im = Image.open(f'chien_dau/{nv}_combo{t_}.png').convert('RGBA'); w = im.width // int(re.search(r'COT := (\d+)', s)[1])
    g = [[float(x) for x in q.split(',')] for q in re.findall(r'gio = \[([^\]]*)\]', s)]; tr = [int(x) for x in re.findall(r'trung = (\d+)', s)]; r = []; le = int((re.search(r'O_LECH := (-?\d+)', s) or [0, 0])[1])
    hs = CO.get(nv, 1) * float(re.search(rf'"{nv}".*?"{'' if DOC else 'cheo_'}{huong}": \[([\d.]+)', H)[1])
    for d in range(3):
        j = d + (3 + 3 * (huong == 'len') if DOC else 5 * (huong == 'len')); n = len(g[j]) if d == 2 else min(tr[j] + 4, len(g[j]))
        for k in range(n):
            o = im.crop((k * w, j * w, k * w + w, j * w + w)); v = round(w * hs); o = o.resize((v, v), 0); o = o.transpose(0) if huong == 'len' and not DOC else o
            t = Image.new('RGBA', (C, C)); t.paste(o, (C // 2 - v // 2, Y - v // 2 - round((37 + le) * hs))); r.append((t, g[j][k]))
    return r
S = [chuoi(n) for n, _ in N]; tong = max(sum(t for _, t in s) for s in S) + .3; L = []
for f in range(int(tong / BUOC)):
    W = Image.new('RGB', (C * COT, C * (len(N) // COT)), (112, 132, 122)); D = ImageDraw.Draw(W)
    for i, s in enumerate(S):
        x, y, t, im = i % COT * C, i // COT * C, f * BUOC, s[-1][0]
        for a, g in s:
            if t < g: im = a; break
            t -= g
        D.ellipse((x + C // 2 - 22, y + Y - 6, x + C // 2 + 22, y + Y + 6), fill=(88, 106, 98)); W.paste(im, (x, y), im); D.text((x + 6, y + C - 17), N[i][1], font=F, fill=(255, 240, 190))
    L.append(W.resize((W.width * 2, W.height * 2), 0))
q = [x.quantize(160, dither=0) for x in L]; q[0].save(ra, save_all=True, append_images=q[1:], duration=int(BUOC * 1000), loop=0); L[7].save(ra + '_1.png'); print(ra, len(L), L[0].size)
