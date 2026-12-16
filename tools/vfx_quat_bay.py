"""JJJ Thủy quạt nam: quạt phi ra xoay tròn trong vành nước rồi bay về tay. Quạt lấy từ khung 18 hướng lên (jjj_phi lan5), xoay bằng pixminimax."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_thuy_jjj as v
from PIL import Image
import numpy as np
v.O = O = 'gen_ai/ket_qua/thuy/quat_bay/'
CHU = 'an open folding war fan, dark ribs, pale blue and white wave pattern'


def cat():
    from scipy import ndimage as nd
    os.makedirs(O, exist_ok=True); J = 'gen_ai/don_moi/thuy_quat_nam/jjj_phi/'
    for ten, p in (('dau_nam', 'lan5/north/18.png'), ('dau_dung', 'lan1/east/21.png')):
        a = np.array(Image.open(J + p).convert('RGBA')); lb, m = nd.label(a[..., 3] > 0, np.ones((3, 3))); sz = nd.sum(lb > 0, lb, range(1, m + 1)); a[lb != np.argsort(-sz)[1] + 1] = 0
        b = Image.fromarray(a); b = b.crop(b.getbbox()); W = Image.new('RGBA', (112, 112)); W.paste(b, (56 - b.width // 2, 56 - b.height // 2)); W.save(O + ten + '.png')


if __name__ == '__main__' and sys.argv[1:] == ['gen']:
    cat(); J = {
     'x1': v.gui('dau_nam.png', 'dau_nam.png', 16, 'The flying fan whirls very fast around its own centre like a thrown disc seen a little from above, staying in the middle of the picture; a slim ring of sky blue and white water forms around it and swirls with the spin, a few small drops fly off; then the ring thins and the fan is as before', CHU),
     'x2': v.gui('dau_dung.png', 'dau_dung.png', 16, 'The fan spins round and round quickly like a propeller facing the viewer, always the same size, centred; its wave-painted edge draws a round whirl, with thin curved streaks of light blue water circling around it like a small whirlpool', CHU),
     'x3': v.gui('dau_nam.png', None, 16, 'The open fan rotates continuously at high speed like a spinning frisbee, flat and level, centred in the picture and keeping its size; two thin curved trails of pale blue water follow its tips and close into an oval ring around it; it keeps spinning until the end', CHU)}
    json.dump(J, open(O + 'viec.json', 'w'), indent=1)
    for k, j in J.items(): v.lay(j, k, 16)


def tam():
    """chien_dau/thuy_quat_nam_bay.png: 6x4 ô 112x112, tâm quạt (56, 56). 0-12 quạt xoay khi bay (x2 khung 3-15, lặp), 13-20 xoay tại chỗ giữa vành nước khép kín (x1 khung 5-12)."""
    from scipy import ndimage as nd
    W = Image.new('RGBA', (6 * 112, 4 * 112))
    for i, (k, n) in enumerate([('x2', n) for n in range(3, 16)] + [('x1', n) for n in range(5, 13)]):
        a = np.array(Image.open(f'{O}{k}/{n:02d}.png').convert('RGBA')); R, G, B = [a[..., c].astype(int) for c in range(3)]
        a[(a[..., 3] > 0) & (B > 225) & (R < 130) & (B - R > 110), :3] = (124, 205, 245)      # nước về cùng màu với J, JJ
        lb, m = nd.label(a[..., 3] > 0, np.ones((3, 3))); sz = nd.sum(lb > 0, lb, range(1, m + 1)); a[np.isin(lb, np.nonzero(sz < 6)[0] + 1), 3] = 0
        W.alpha_composite(Image.fromarray(a), (i % 6 * 112, i // 6 * 112))
    W.save('chien_dau/thuy_quat_nam_bay.png'); print(W.size)


if __name__ == '__main__' and sys.argv[1:] == ['tam']: tam()
