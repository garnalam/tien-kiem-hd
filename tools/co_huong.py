"""Hệ số cỡ và độ hạ từng hướng cho 20 nhân vật (25/12/2026) -> nhan_vat/co_huong.gd.
Mỗi hướng được vẽ riêng nên to nhỏ lệch nhau 5-10%; vài hướng nhìn từ sau có chuôi vũ khí thò thấp hơn chân nên người bị nhấc lên.
DO: đọc trên thước (điểm ảnh, từ gót chân thật): đỉnh sọ, đỉnh búi tóc / mũ; NHAC: chân cách mặt đất bao nhiêu.
py -X utf8 tools/co_huong.py"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _do_co_huong import N, HG, do
from scipy import ndimage as nd
H = list(HG)      # trai, cheo_xuong, xuong, cheo_len, len
DO = {'kim_giao': ((62, 64, 63, 63, 61), (75, 79, 79, 73, 72)), 'kim_giao_nu': ((66, 67, 66.5, 67, 67), (75, 78, 79, 75, 76)),
      'kim_kiem': ((65, 66.5, 65, 66, 64), (75, 78, 76, 73, 73)), 'kim_kiem_nam': ((62, 63, 61, 64, 62), (76, 81, 81, 77, 77)),
      'moc_gay': ((61, 65, 65.5, 65, 64), (70, 75, 75, 74, 73)), 'moc_gay_nam': ((63, 67, 64, 64, 64), (71, 76, 74, 69.5, 73)),
      'tho_riu': ((59, 59.5, 60, 56.5, 58), (69, 70, 71, 61, 62)), 'tho_riu_nu': ((57, 58, 54, 59, 59), (67, 68, 65, 64, 65)),
      'hoa_dai_dao': ((55, 55, 54, 54, 57), (65, 66.5, 68.5, 63, 62)), 'hoa_dai_dao_nu': ((60.5, 64, 60, 62, 60), (71, 76, 73, 71, 69)),
      'thuy_quat': ((56.5, 56, 56, 56, 55), (62.5, 61.5, 61.5, 60.5, 62.5)), 'thuy_quat_nam': ((63, 66.5, 62.5, 64, 62), (71.5, 75.5, 72.5, 71, 73)),
      'thuy_truong': ((52.5, 53.5, 54, 53, 51), (60, 62, 64, 57, 60)), 'thuy_truong_nu': ((61, 66.5, 65, 65, 64), (71, 77, 75, 73, 73)),
      'tho_dan_nam': ((70, 71.5, 72, 75, 73), (77, 80, 82, 81, 81)), 'tho_dan_nu': ((61, 60.5, 60, 62.5, 60), (69, 72, 71, 70, 70)),
      'hoa_tieu4': ((58, 56, 55.5, 58, 55), (64, 63, 63, 62, 63)), 'hoa_tieu4_nam': ((75, 76, 76, 78, 78), (93, 92, 95, 92, 88)),
      'moc_cung': ((63, 67, 64.5, 67, 67), (73, 78, 76, 73, 74)), 'moc_cung_nu': ((73, 76, 74, 75, 73), (82, 83, 83, 79, 80))}
NHAC = {'kim_kiem_nam': (0, 0, 0, 2.5, 1), 'tho_riu': (0, 0, 0, 3.5, 3.5), 'hoa_dai_dao': (0, 0, 0, 4.5, 3.5), 'moc_gay_nam': (0, 0, 0, 1.5, 0), 'kim_giao': (0, 0, 0, 0, 1)}
if __name__ == '__main__':
    ra = ['extends Object', '## Tự sinh bởi tools/co_huong.py. Mỗi hướng: [hệ số cỡ, hạ lúc đứng, hạ lúc đi, hạ lúc chạy] (điểm ảnh).', 'const BANG := {']
    for n in N:
        s, t = (np.array(x, float) for x in DO[n]); r = .6 * s / s.mean() + .4 * t / t.mean(); co = 1 / r; co /= co.mean()
        T = Image.open(f'nhan_vat/{n}_di_chuyen_8h.png').convert('RGBA'); o = T.height // 15; d = []
        for x, h in enumerate(H):
            f = lambda k: np.median([o // 2 + 33 - do(c)[0] for i in range(16) for c in [T.crop((i * o, HG[h][k] * o, i * o + o, HG[h][k] * o + o))] if c.getbbox()])
            nh = NHAC.get(n, (0,) * 5)[x]; di = nh + float(np.clip(f(1) - f(0), -1, 4)); d.append(f'"{h}": [{co[x]:.3f}, {nh:.1f}, {di:.1f}, {nh:.1f}]')
        ra.append(f'\t"{n}": {{' + ', '.join(d) + '},'); print(ra[-1])
    ra.append('}'); L = []
    for n in N:      # cưỡi ngựa: đỉnh đầu người cưỡi phải ở cùng một chỗ khi quay hướng
        T = Image.open(f'nhan_vat/{n}_cuoi_ngua_8h.png').convert('RGBA'); r = []
        for row in (2, 6, 1, 7, 0):
            m = nd.binary_opening(np.array(T.crop((0, row * 176, 160, row * 176 + 176)))[..., 3] > 0, np.ones((9, 13))); r.append(166 - int(np.where(m[:, 50:110].any(1))[0].min()))
        L.append(r)
    L = np.array(L); print(L); m = np.median(L - L[:, :1], 0); print('lech ngua', m)
    ra += ['## Ngựa: hướng dọc và chéo canh theo móng trước, hạ xuống cho giữa thân ngựa đứng đúng chỗ nhân vật.', 'const NGUA := {' + ', '.join(f'"{h}": {v:.1f}' for h, v in zip(H, m)) + '}', '']
    open('nhan_vat/co_huong.gd', 'w', encoding='utf8', newline='\n').write('\n'.join(ra))
