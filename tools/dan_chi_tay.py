"""Chỉ tay thế đàn (tho_dan_nam, tho_dan_nu) trong tấm ra đòn: khung chính chỉ bằng tay trên lưới phóng to, các khung giống vậy thì máy tự bám theo.
Tệp chỉ tay, mỗi dòng: "hàng:cột t|s x1,y1,x2,y2 | vùng đàn cũ… [| giu ô giữ nguyên]" (t = đàn trước người, s = sau lưng; toạ độ trên ảnh lưới) hoặc "hàng:cột = khung gốc".
  python tools/dan_chi_tay.py <người> <tệp>      -> ghi vào tools/lap_tay_sua.json
"""
import json, sys; sys.path.insert(0, 'tools')
import numpy as np, do_vu_khi as dv
from PIL import Image, ImageDraw
ng, tep = sys.argv[1:3]; A, cw, ch, cot = dv.tam(ng, 'combo'); hg = A.shape[0] // ch; khung = lambda r, q: A[r * ch:r * ch + ch, q * cw:q * cw + cw]
thay, VT = set(), {}
for r in range(hg):      # cùng cách xếp với ảnh lưới
    i = 0
    for q in range(cot):
        F = khung(r, q)
        if not (F[..., 3] > 127).any() or F.tobytes() in thay: continue
        thay.add(F.tobytes()); ys, xs = np.nonzero(F[..., 3] > 127); x0 = int(np.clip((xs.min() + xs.max()) // 2 - 50, 0, max(cw - 100, 0))); y0 = int(np.clip((ys.min() + ys.max()) // 2 - 46, 0, max(ch - 92, 0))); VT[f'{r}:{q}'] = (i % 6 * 300, i // 6 * 290 + 14, x0, y0); i += 1
def doi(o, s): X, Y, x0, y0 = VT[o]; t = np.array([float(z) for z in s.split(',')]).reshape(-1, 2); return ((t - (X, Y)) / 3 + (x0, y0) - .5)
K, theo = {}, []
for l in open(tep, encoding='utf8'):
    l = l.split('#')[0].strip()
    if not l: continue
    o, d = l.split(' ', 1)
    if d[0] == '=':
        g, *P = [z.strip() for z in d[1:].split('|')]; co = {z[0] for z in theo}
        if o.endswith('*'): theo += [(x, g, None) for x in VT if x.startswith(o[:-1]) and x != g and x not in K and x not in co]
        elif o in VT: theo.append((o, g, [doi(o, p.replace('giu', '')) for p in P] or None))
        continue
    if o not in VT: print('khung trùng, bỏ', o); continue
    P = d.split('|'); m, c = P[0].split(); K[o] = {'dan': doi(o, c), 'co': m, 'vung': [doi(o, p) for p in P[1:] if 'giu' not in p], 'giu': [doi(o, p.replace('giu', '')) for p in P[1:] if 'giu' in p]}
def ve_vung(V, no=0): m = Image.new('L', (cw, ch)); d = ImageDraw.Draw(m); [d.polygon([tuple(z) for z in p.tolist()], fill=1, outline=1) for p in V]; return np.array(m) > 0
xau = []
for o, g, gi in theo:      # bám: dịch vùng của khung gốc sao cho khớp hình nhất
    r, q = map(int, o.split(':')); r1, q1 = map(int, g.split(':')); F, B = khung(r, q).astype(int), khung(r1, q1).astype(int); b = K[g]; m = ve_vung(b['vung']) & (B[..., 3] > 127); ys, xs = np.nonzero(m); mau = B[ys, xs, :3]; tot = None; N = np.pad(F, ((80, 80), (80, 80), (0, 0)))
    for dy in range(-70, 71):
        for dx in range(-12, 13):
            t = N[ys + dy + 80, xs + dx + 80]
            e = np.minimum(np.where(t[:, 3] > 127, np.abs(t[:, :3] - mau).sum(1), 300), 300).mean() + .15 * (abs(dx) + abs(dy))
            if tot is None or e < tot[0]: tot = (e, dx, dy)
    e, dx, dy = tot; V_ = [p + (dx, dy) for p in b['vung']]; K[o] = {'dan': b['dan'] + (dx, dy), 'co': b['co'], 'vung': [p + (dx, dy) for p in b['vung']], 'giu': gi or [p + (dx, dy) for p in b['giu']]}; xau += [f'{o}={g}:{e:.0f}({dx},{dy})'] if e > 45 else []
J = json.load(open('tools/lap_tay_sua.json', encoding='utf8')); J[ng] = {'combo': {o: {'dan': v['dan'].ravel().round(1).tolist(), 'co': v['co'], 'vung': [p.ravel().round(1).tolist() for p in v['vung']], **({'giu': [p.ravel().round(1).tolist() for p in v['giu']]} if v['giu'] else {})} for o, v in K.items()}}
json.dump(J, open('tools/lap_tay_sua.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0); print(ng, 'chỉ tay', len(K) - len(theo), 'bám theo', len(theo), 'chưa chỉ', [x for x in VT if x not in K], 'bám kém', xau)
