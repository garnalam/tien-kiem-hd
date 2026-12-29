# chọn bản tách, đưa hình về giữa khung 256x172 (sen, nụ, nổ cùng tâm x=136, đáy y=164) -> vet/k_<tên>.png
import numpy as np; from PIL import Image
R = 'gen_ai/ket_qua/kim/lam_lai/kiem_nu/vet/'
def lay(n, s): a = np.array(Image.open(f'{R}t_{n}_{s}_0.png').convert('RGB')); a[a.max(-1) < 26] = 0; a[169:] = 0; return a
def doi(a, dx, dy=0): o = np.zeros_like(a); h, w = a.shape[:2]; o[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)] = a[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]; return o
def hop(a): y, x = np.nonzero(a.max(-1) > 60); return x.min(), y.min(), x.max(), y.max()
if __name__ == '__main__':
    for n, s in (('vong', 1), ('luoi', 2), ('dai', 1), ('lua1', 1), ('lua2', 1), ('nu', 1), ('sen', 1), ('no', 1)):
        a = lay(n, s); b = hop(a); print(n, b)
        if n in ('vong', 'luoi', 'lua1'): a = doi(a, 128 - (b[0] + b[2]) // 2, 86 - (b[1] + b[3]) // 2)
        if n == 'nu': c = 176; a[:, c:min(256, 2 * c)] = a[:, c - 1:c - 1 - (256 - c):-1]; a = doi(a, 136 - c, 0)
        if n == 'no': a = doi(a, 136 - 155, 0)
        print('  ->', hop(a)); Image.fromarray(a).save(f'{R}k_{n}.png')
    e = np.zeros((208, 256, 3), np.uint8); e[36:] = lay('en', 1); Image.fromarray(e).save(R + 'en_cao.png')
