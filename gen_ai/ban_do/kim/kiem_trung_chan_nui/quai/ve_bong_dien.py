"""2 bản 'bóng kiếm vàng hóa điên' đúng map_kim.json số 13: nhuộm vàng trong từ hình kiếm khách, giữ vết nứt và mắt đỏ, máu quỷ ngấm từ chân lên.
   py -X utf8 gen_ai/ban_do/kim/kiem_trung_chan_nui/quai/ve_bong_dien.py"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy import ndimage as nd
D = 'gen_ai/ban_do/kim/kiem_trung_chan_nui/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s); K = 4
def bong(n, ao=False):
    a = np.array(Image.open(D + f'quai/chon/{n}.png').convert('RGBA')).astype(float); al = a[..., 3] > 127; r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = a[..., :3] @ np.array([.3, .59, .11])
    do = al & (r > 90) & (r > 2.1 * g) & (r > 2.1 * b)                                       # vết nứt, mắt đỏ giữ nguyên
    if ao: y, x = np.mgrid[:96, :96]; do &= (x > 26)                                         # áo choàng đỏ thì nhuộm vàng như người
    lb, so = nd.label(do, np.ones((3, 3))); co = nd.sum(do, lb, range(1, so + 1)); do &= ~np.isin(lb, [i + 1 for i, s in enumerate(co) if s > 45])
    k = np.clip((l - np.percentile(l[al], 4)) / (np.percentile(l[al], 96) - np.percentile(l[al], 4)), 0, 1) ** .8
    M = np.array([(120, 58, 8), (176, 98, 14), (222, 146, 34), (250, 196, 72), (255, 236, 150)], float); c = M[np.digitize(k, (.16, .38, .6, .82))]
    y = np.mgrid[:96, :96][0]; chan = np.nonzero(al.any(1))[0].max(); q = np.clip((y - chan + 24) / 24, 0, 1); q = np.round(q * 5) / 5 * .82; c = c * (1 - q[..., None]) + np.array((112, 8, 40.)) * q[..., None]
    alpha = np.where(al, 165 + 70 * k, 0); vien = al & ~nd.binary_erosion(al); c[vien] = np.where((q[vien] > .3)[:, None], (150, 26, 44), (232, 158, 40)); alpha[vien] = 235; c[do] = (255, 44, 40); alpha[do] = 255
    P = 10; hao = nd.gaussian_filter(np.pad(al, P).astype(float), 3.4) * 120; o = np.zeros(hao.shape + (4,)); o[..., :3] = (255, 150, 50); o[..., 3] = np.where(np.pad(al, P), 0, hao)
    h = Image.fromarray(o.astype('uint8')); t = Image.fromarray(np.dstack([c, alpha]).clip(0, 255).astype('uint8')); h.alpha_composite(t, (P, P)); t.save(D + f'quai/chon/bong_dien_{n}.png'); return h, chan + P + 1
c = Image.open('gen_ai/ban_do/kim/y_tuong/kiem_trung_chan_chot.png').convert('RGB')
nv = Image.open('chien_dau/kim_kiem_nam_combo.png').convert('RGBA').crop((0, 0, 150, 150)); nv = nv.crop(nv.getbbox())
o = Image.new('RGB', (1560, 830), (26, 24, 34)); d = ImageDraw.Draw(o); d.text((20, 14), 'BÓNG KIẾM VÀNG HÓA ĐIÊN – 2 BẢN ĐỂ LỰA', fill=(240, 220, 150), font=F(26))
for j, (n, ao, ten, ds) in enumerate(((1, False, 'Bản 1: Kiếm khách tóc xõa', ('Người gầy, tóc rối, chĩa trường kiếm,', 'nửa dưới bị máu quỷ ăn đỏ')), (3, True, 'Bản 2: Tướng giáp sừng', ('Mũ sừng, giáp cũ, áo choàng rách, kéo kiếm lớn,', 'nứt đỏ trên giáp, mắt đỏ')))):
    x = 20 + j * 770; b = c.crop((190, 205, 340, 317)).resize((750, 560), 0); b = Image.blend(b, Image.new('RGB', b.size, (34, 36, 84)), .42).convert('RGBA'); q, day = bong(n, ao)
    t = q.resize((q.width * K, q.height * K), 0); b.alpha_composite(t, (540 - t.width // 2, 540 - day * K)); t = nv.resize((nv.width * K, nv.height * K), 0); b.alpha_composite(t, (165 - t.width // 2, 540 - t.height))
    o.paste(b.convert('RGB'), (x, 100)); d.text((x, 62), ten, fill=(255, 255, 255), font=F(24)); d.text((x + 60, 664), 'nhân vật (so cỡ)', fill=(200, 200, 215), font=F(18)); [d.text((x, 700 + k * 32), s, fill=(225, 225, 235), font=F(22)) for k, s in enumerate(ds)]
o.save(D + 'quai/chon_bong_dien.png')
