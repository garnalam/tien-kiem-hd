"""Đo cỡ thân (đỉnh tóc tới chân, bỏ vũ khí) theo hướng trong tấm đi lại 8 hướng; vẽ vạch để soát.
py -X utf8 tools/_do_co_huong.py <ra> -> <ra>0.png, <ra>1.png"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
N = 'kim_giao kim_giao_nu kim_kiem kim_kiem_nam moc_gay moc_gay_nam tho_riu tho_riu_nu hoa_dai_dao hoa_dai_dao_nu thuy_quat thuy_quat_nam thuy_truong thuy_truong_nu tho_dan_nam tho_dan_nu hoa_tieu4 hoa_tieu4_nam moc_cung moc_cung_nu'.split()
HG = {'trai': (2, 5, 8), 'cheo_xuong': (9, 11, 13), 'xuong': (1, 4, 7), 'cheo_len': (10, 12, 14), 'len': (0, 3, 6)}
def do(c):
    """(đỉnh đầu, chân, trái đầu, phải đầu) của phần thân: mở hình 7 điểm cho rụng cán vũ khí, lông, dây; rồi lấy cột quanh tâm chân."""
    a = np.array(c)[..., 3] > 0; ys, xs = np.where(a); d = ys.max(); cx = int(np.median(xs[(ys > d - 12)])); m = nd.binary_opening(a, np.ones((7, 7)))
    v = m[:, max(0, cx - 9):cx + 10]; t = int(np.where(v.any(1))[0].min()); return t, d, cx
if __name__ == '__main__':
    for t in range(2):
        W = Image.new('RGB', (15 * 128, 10 * 200), (90, 120, 110)); D = ImageDraw.Draw(W)
        for i, n in enumerate(N[t * 10:t * 10 + 10]):
            T = Image.open(f'nhan_vat/{n}_di_chuyen_8h.png').convert('RGBA'); o = T.height // 15; so = T.width // o; r = []
            for k in range(3):
                for x, (h, hang) in enumerate(HG.items()):
                    j = hang[k]; H = [np.subtract(*do(T.crop((q * o, j * o, q * o + o, j * o + o)))[1::-1]) + 1 for q in range(so) if T.crop((q * o, j * o, q * o + o, j * o + o)).getbbox()]
                    c = T.crop((0, j * o, o, j * o + o)); a, d, cx = do(c); m = o // 2; X = (k * 5 + x) * 128; c = c.crop((m - 32, m + 32 - 96, m + 32, m + 36)).resize((128, 200), 0); W.paste(c, (X, i * 200), c)
                    y = i * 200 + (a - (m - 64)) * 2; D.line((X + 30, y, X + 100, y), fill=(255, 0, 255)); r.append(f'{np.mean(H):.1f}'); D.text((X + 90, i * 200 + 2), r[-1], fill=(255, 255, 0))
            D.text((3, i * 200 + 2), n, fill=(255, 255, 255)); print(n.ljust(15), *[' '.join(r[k * 5:k * 5 + 5]).ljust(28) for k in range(3)])
        W.save(f'{sys.argv[1]}{t}.png')
