"""Khung bat dau cho don sau: lay khung cuoi cua don truoc, dat lai dung cho chan nhu bd/dau_<huong>.png.
   python tools/dau_tiep.py <he/thu_muc> <hoat canh ngang> <hoat canh xuong> <hoat canh len> <ten ra>   (ra: bd/<ten ra>_<huong>.png)
   Doan lech bang khung 0 (chinh la khung bat dau) so voi dau_<huong>; khung cuoi dat theo lech do vao o vuong >=144."""
import sys, os
import numpy as np
from PIL import Image
t, an, ra = sys.argv[1], sys.argv[2:5], sys.argv[5]; goc = sys.argv[6] if len(sys.argv) > 6 else "dau"   # goc: khung bat dau cua chinh don nay
G = f'gen_ai/ket_qua/{t}'; A = f'{G}/dl/Idle/animations'
def hop(im):
    m = np.array(im)[..., 3] > 0; ys, xs = np.nonzero(m); return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
for a, h in zip(an, ('west', 'south', 'north')):
    p = f'{A}/{a}/{h}'; fs = sorted(os.listdir(p))
    f0 = Image.open(f'{p}/{fs[0]}').convert('RGBA'); fc = Image.open(f'{p}/{fs[-1]}').convert('RGBA')
    d = Image.open(f'{G}/bd/{goc}_{h}.png').convert('RGBA')
    b0, bd = hop(f0), hop(d); dx, dy = bd[0] - b0[0], bd[3] - b0[3]      # canh trai + day (chan)
    x0, y0, x1, y1 = hop(fc); x0 += dx; x1 += dx; y0 += dy; y1 += dy
    # o: 144, mo rong deu neu khung cuoi tran ra ngoai (giu chan cung hang)
    S = 144; L = max(0, -x0, x1 - S); T = max(0, -y0)
    W = S + 2 * L; H = S + T
    W += (-W) % 4; H += (-H) % 4
    o = Image.new('RGBA', (W, H)); o.alpha_composite(fc, (dx + L, dy + T))
    o.save(f'{G}/bd/{ra}_{h}.png'); print(f'{G}/bd/{ra}_{h}.png', o.size, (dx, dy))
