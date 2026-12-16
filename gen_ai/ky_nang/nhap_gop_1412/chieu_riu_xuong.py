"""Chiêu 1 Thổ rìu nam (Khai Sơn Liệt Địa, dáng kn_riu_bo): định đường vung rìu thật -> vị trí tay -> khung xương cho
   animate_with_skeleton_v3 (thân KHÔNG vũ khí), rồi dán rìu thật đúng chỗ tay nắm. AI không vẽ rìu nên rìu không méo.
   python tools/chieu_riu_xuong.py xem|gen|dan  <huong>"""
import json, math, os, re, sys, time
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

D = 'gen_ai/ky_nang/gen_lai/tho_riu/xuong/'
O = 200                      # khung thân (vuông), chân ở (100, 137)
CW, CH, CHAN = 240, 200, (120, 137)   # ô tấm chiêu trong game: rộng hơn 150 cho rìu dài; chân cách tâm ô 37 điểm như ô 150
NAM = 5.0                    # tay dưới cách đuôi cán (điểm ảnh)
HAI_TAY = 6.0                # tay trên cách tay dưới

# (góc rìu đuôi->đầu theo độ, 0 = trước mặt, -90 = thẳng lên; tay dưới so với tâm vai (dx, dy); hạ người; ngả tới; nhảy; bước)
DONG = {
 'east': [(-60, (4, 10), 0, 0, 0, 0), (-80, (3, 6), 1, 0, 0, 0), (-100, (1, 2), 2, -1, 0, 0), (-115, (-1, -1), 3, -1, 0, 0),
          (-125, (-3, -3), 4, -2, 0, 0), (-130, (-4, -4), 6, -3, 0, 0), (-133, (-4, -4), 8, -3, 0, 0), (-135, (-4, -3), 9, -3, 0, 0),
          (-132, (-4, -4), 7, -2, 0, 0), (-110, (-1, -5), 2, 0, 6, 4), (-70, (6, -3), 0, 3, 9, 8), (-35, (9, -2), 0, 6, 5, 12),
          ('dat', (12, 0), 8, 9, 0, 14), ('dat', (11, 2), 9, 9, 0, 14), (-40, (6, 6), 3, 3, 0, 8)],
}
# 15 dáng -> 17 ô (bước 1 chạy ô 0..11 gồng, bước 2 ô 12..16 bổ, trúng ở ô 13)
O17 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 8, 9, 10, 12, 13, 13, 14]


def riu_that():
    r = np.array(Image.open('gen_ai/ky_nang/thu/riu_moi_north.png').convert('RGBA'))
    return r[np.ix_(np.nonzero(r[..., 3].any(1))[0], np.nonzero(r[..., 3].any(0))[0])]


def dau_duoi(r):
    import gan_riu_chieu as g
    m = g.dau_lon(g.mau_rieng(r)); ys, xs = np.nonzero(m); H = np.array([xs.mean(), ys.mean()])
    ya, xa = np.nonzero(r[..., 3] > 0); i = np.argmax((xa - H[0]) ** 2 + (ya - H[1]) ** 2)
    return H, np.array([xa[i], ya[i]], float)


def goc_cham_dat(goc_kp, d):
    r = riu_that(); H0, E0 = dau_duoi(r); dx = CHAN[0] - O // 2
    tot = None
    for th in range(-30, 60):
        Q, t1, u = tu_the(goc_kp, (th,) + tuple(d[1:]))
        R = ve_riu(r, H0, E0, t1 - NAM * u + (dx, 0), u, 1)
        ys = np.nonzero(R[..., 3].any(1))[0]
        if len(ys) and (tot is None or abs(ys.max() - (CHAN[1] + 2)) < tot[0]): tot = (abs(ys.max() - (CHAN[1] + 2)), th)
    return tot[1]


def tu_the(goc_kp, d):
    """Khung xương 1 dáng (toạ độ điểm ảnh) + vị trí 2 tay + trục rìu."""
    if d[0] == 'dat': d = (goc_cham_dat(goc_kp, d),) + tuple(d[1:])
    th, (gx, gy), ha, nga, nhay, buoc = d
    P = {p['label']: np.array([p['x'] * O, p['y'] * O]) for p in goc_kp}
    Q = {k: v.copy() for k, v in P.items()}
    tren = ['NOSE', 'NECK', 'RIGHT SHOULDER', 'LEFT SHOULDER', 'RIGHT EYE', 'LEFT EYE', 'RIGHT EAR', 'LEFT EAR']
    for k in tren: Q[k] += (nga, ha)
    for k in ('RIGHT HIP', 'LEFT HIP'): Q[k] += (nga * 0.3, ha)
    for k in ('RIGHT KNEE', 'LEFT KNEE'): Q[k] += (ha * 0.6, ha * 0.5)
    Q['LEFT KNEE'] += (buoc * 0.6, 0); Q['LEFT LEG'] += (buoc, 0)
    Q['RIGHT KNEE'] += (-buoc * 0.2, 0); Q['RIGHT LEG'] += (-buoc * 0.3, 0)
    for k in Q: Q[k] += (0, -nhay)
    S = (Q['RIGHT SHOULDER'] + Q['LEFT SHOULDER']) / 2
    u = np.array([math.cos(math.radians(th)), math.sin(math.radians(th))])
    t1 = S + (gx, gy); t2 = t1 + HAI_TAY * u
    Q['LEFT ARM'], Q['RIGHT ARM'] = t2, t1          # tay trước (gần đầu rìu) / tay sau
    for vai, khuyu, co in (('RIGHT SHOULDER', 'RIGHT ELBOW', 'RIGHT ARM'), ('LEFT SHOULDER', 'LEFT ELBOW', 'LEFT ARM')):
        a, b = Q[vai], Q[co]; m = (a + b) / 2; v = b - a; n = np.array([v[1], -v[0]]) / max(np.linalg.norm(v), 1e-6)
        if n[1] < 0: n = -n                         # khuỷu chĩa xuống
        Q[khuyu] = m + 3 * n
    return Q, t1, u


def kp_json(Q):
    return [{'label': k, 'x': round(float(v[0]) / O, 4), 'y': round(float(v[1]) / O, 4), 'z_index': 0} for k, v in Q.items()]


def xem(h):
    goc = json.load(open(D + 'goc.json'))[h]; r = riu_that(); H0, E0 = dau_duoi(r); L = np.linalg.norm(H0 - E0)
    W = Image.new('RGBA', (O * 15, O), (44, 40, 52, 255)); dr = ImageDraw.Draw(W)
    noi = [('NECK', 'RIGHT SHOULDER'), ('NECK', 'LEFT SHOULDER'), ('RIGHT SHOULDER', 'RIGHT ELBOW'), ('RIGHT ELBOW', 'RIGHT ARM'),
           ('LEFT SHOULDER', 'LEFT ELBOW'), ('LEFT ELBOW', 'LEFT ARM'), ('NECK', 'RIGHT HIP'), ('NECK', 'LEFT HIP'),
           ('RIGHT HIP', 'RIGHT KNEE'), ('RIGHT KNEE', 'RIGHT LEG'), ('LEFT HIP', 'LEFT KNEE'), ('LEFT KNEE', 'LEFT LEG'), ('NOSE', 'NECK')]
    for i, d in enumerate(DONG[h]):
        Q, t1, u = tu_the(goc, d); ox = i * O
        for a, b in noi: dr.line([tuple(Q[a] + (ox, 0)), tuple(Q[b] + (ox, 0))], fill=(255, 220, 150), width=1)
        e = t1 - NAM * u; hd = e + L * u
        dr.line([tuple(e + (ox, 0)), tuple(hd + (ox, 0))], fill=(150, 100, 60), width=2); dr.ellipse([hd[0] + ox - 8, hd[1] - 8, hd[0] + ox + 8, hd[1] + 8], outline=(200, 200, 210))
        dr.line([(ox, 137), (ox + O, 137)], fill=(90, 90, 90))
    W.save(D + f'xem_{h}.png'); print('L rìu', round(L, 1))



MO_TA = ('chibi young male warrior, wild spiky dark reddish-brown hair in a high ponytail with a gold band, gold headband, amber eyes, '
         'thick cream fur collar, dark brown and bronze-gold armored coat, bronze arm guards, ochre front panel, dark olive tattered half-cape, '
         'dark brown trousers, bronze armored boots, both fists clenched as if gripping a thick handle, holding nothing')


def gen(h):
    import cuoi_ngua_ai as ai
    goc = json.load(open(D + 'goc.json'))[h]
    kps = [kp_json(tu_the(goc, d)[0]) for d in DONG[h]]
    t = ai.mcp('animate_with_skeleton_v3', dict(description=MO_TA, action='two-handed overhead smash', direction=h,
               first_frame_url=ai.tai_len(D + f'goc_{h}.png'), first_frame_keypoints=goc, keypoints=kps, view='low top-down', seed=11))
    print(t[:500], flush=True)
    job = re.search(r'job_id: ([0-9a-f-]{36})', t).group(1)
    os.makedirs(D + h, exist_ok=True)
    ai.cho_xong(job, D + h + '/{:02d}.png'.replace('{:02d}', '{}'), len(kps))
    for i in range(len(kps)):
        os.replace(D + h + f'/{i}.png', D + h + f'/{i:02d}.png')
    print('xong', h)



def luoi_ben(r, H0, E0):
    """+1 nếu lưỡi chính nằm phía pháp tuyến (-u.y, u.x) của trục đuôi->đầu, -1 nếu phía kia."""
    import gan_riu_chieu as g
    u0 = (H0 - E0) / np.linalg.norm(H0 - E0); n0 = np.array([-u0[1], u0[0]])
    ys, xs = np.nonzero(g.dau_lon(g.mau_rieng(r))); o = (np.stack([xs, ys], 1) - E0) @ n0
    return 1 if o.max() > -o.min() else -1


def ve_riu(r, H0, E0, E, u, ben):
    """Rìu thật vẽ lên ô CW x CH: đuôi cán ở E, trục theo u, lưỡi chính về phía ben * (-u.y, u.x). Lấy mẫu gần nhất (không vẽ thêm)."""
    u0 = (H0 - E0) / np.linalg.norm(H0 - E0); n0 = np.array([-u0[1], u0[0]]) * luoi_ben(r, H0, E0)
    n = np.array([-u[1], u[0]]) * ben
    yy, xx = np.mgrid[0:CH, 0:CW]; d = np.stack([xx + 0.5 - E[0], yy + 0.5 - E[1]], -1)
    a = d @ u; b = d @ n
    q = E0 + 0.5 + a[..., None] * u0 + b[..., None] * n0
    qx = np.floor(q[..., 0]).astype(int); qy = np.floor(q[..., 1]).astype(int)
    ok = (qx >= 0) & (qy >= 0) & (qx < r.shape[1]) & (qy < r.shape[0])
    o = np.zeros((CH, CW, 4), np.uint8); o[ok] = r[qy[ok], qx[ok]]; return o


def dan(h):
    goc = json.load(open(D + 'goc.json'))[h]; r = riu_that(); H0, E0 = dau_duoi(r)
    ra = D + h + '_riu/'; os.makedirs(ra, exist_ok=True)
    dx = CHAN[0] - O // 2
    for i, d in enumerate(DONG[h]):
        if d[0] == 'dat': d = (goc_cham_dat(goc, d),) + tuple(d[1:])
        Q, t1, u = tu_the(goc, d)
        E = t1 - NAM * u + (dx, 0)
        th = math.radians(d[0]); ben_mv = np.array([-math.sin(th), math.cos(th)])   # hướng đầu rìu đang quét tới
        ben = 1 if ben_mv @ np.array([-u[1], u[0]]) > 0 else -1
        R = ve_riu(r, H0, E0, E, u, ben)
        than = np.zeros((CH, CW, 4), np.uint8); than[:, dx:dx + O] = np.array(Image.open(D + h + f'/{i:02d}.png').convert('RGBA'))
        o = R.copy(); m = than[..., 3] > 0; o[m] = than[m]                 # rìu sau lưng người, tay nắm đè lên cán
        Image.fromarray(o).save(ra + f'{i:02d}.png')
    print('dan xong', h)


if __name__ == '__main__':
    {'xem': xem, 'gen': gen, 'dan': dan}[sys.argv[1]](sys.argv[2])
