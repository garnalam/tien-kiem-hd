"""Cách 'dáng trước, kiếm sau' (14/12): AI chỉ vẽ DÁNG trên nhân vật KHÔNG vũ khí (gen_ai/ve_lai/<nv>/khong_id.txt),
   tay nắm như đang cầm chuôi; rồi gắn thanh vũ khí THẬT cắt từ hình mới (không đổi hình, chỉ xoay kiểu RotSprite)
   vào tay theo khung xương (estimate_skeleton, 0.1 lượt/khung).
   python tools/chieu_gan_kiem.py gen <nv> <chiêu> [hướng,..]   (4 lượt/hướng)
   python tools/chieu_gan_kiem.py tai <nv> <chiêu>               tải khung + khung xương (0.1/khung)
   python tools/chieu_gan_kiem.py gan <nv> <chiêu>               gắn kiếm (không tốn lượt) -> .../gan/<hướng>/NN.png + so.png"""
import json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
import chieu_gen as cg

G = 'gen_ai/ky_nang/gan_kiem/'
HUONG = ['east', 'south', 'north']
TAY = ('Both hands are EMPTY and hold nothing at all: the two fists are clasped together, one fist right above the other, and they '
       'always move together as one; nothing is held, nothing extends from the fists. '
       'No effects, no glow, no light, no water, no dust, no sparks, only the character.')
MO = {
 'van_kiem': 'lifts the clasped fists straight up high above the head with arms fully extended, holds still there gathering power, '
             'then swings the clasped fists down in one huge fast vertical arc in front of the body down to knee height while bending forward, '
             'holds that low pose a moment, then rises back to a calm stance',
 'nhat_thiem': 'sinks into a low stance with both fists drawn back at the hip, holds still for a moment, then lunges far forward and '
               'thrusts both fists straight ahead at full arm length, then recovers upright',
 'mai_hoa': 'steps forward and slashes both fists rapidly back and forth five or six times at different angles, then one big wide '
            'horizontal slash and a finishing pose',
 'kiem_khi': 'crouches with both fists low near the ground, then swings them upward in one powerful rising slash from low to high above '
             'the head, the body rising with it, then lowers them',
 'ngu_kiem': 'points both fists forward, dashes a step, leaps high raising both fists above the head, then plunges down driving both '
             'fists down to the ground in front, then pulls back up',
}


def kvk(nv): return open(f'gen_ai/ve_lai/{nv}/khong_id.txt').read().strip()


def gen(nv, ten, hs=HUONG):
    hd = MO[ten] + '. ' + TAY
    P = {h: hd for h in ('south', 'south-west', 'west', 'north-west', 'north', 'north-east', 'east', 'south-east')}
    for h in HUONG: P[h] = hd + ' ' + cg.NHIN[h]
    d = f'{G}{nv}/{ten}'; os.makedirs(d, exist_ok=True)
    viec = json.load(open(d + '/viec.json')) if os.path.exists(d + '/viec.json') else {'lan': 0}
    lan = viec['lan'] + 1
    t = ai.mcp('animate_character', dict(character_id=kvk(nv), mode='v3', frame_count=16, directions=hs,
               animation_name=f'tay_{ten}_{lan}', action_description=hd, direction_prompts=P))
    print(t[:200] if 'job_ids' not in t else re.search(r'cost: [^\n]*', t).group(0), flush=True)
    viec.update(lan=lan, ten=f'tay_{ten}_{lan}', huong=hs); json.dump(viec, open(d + '/viec.json', 'w'))


def xuong(p):
    """Khung xương 1 khung -> {nhãn: (x, y) điểm ảnh}."""
    w, h = Image.open(p).size
    t = ai.mcp('estimate_skeleton', dict(image=ai.tai_len(p)))
    j = re.search(r'job_id: (\S+)', t) or re.search(r'([0-9a-f]{8}-[0-9a-f-]{27})', t)
    for _ in range(60):
        time.sleep(5); r = ai.mcp('estimate_skeleton', dict(job_id=j.group(1)))
        m = re.search(r'keypoints: (\[.*\])', r)
        if m: return {k['label']: (k['x'] * w, k['y'] * h) for k in json.loads(m.group(1))}
    raise RuntimeError(r[:200])


def tai(nv, ten):
    d = f'{G}{nv}/{ten}'; v = json.load(open(d + '/viec.json'))
    for k in range(60):
        t = ai.mcp('get_character', dict(character_id=kvk(nv)))
        i = t.find(v['ten'] + ' '); seg = t[i:i + 3000].split('\n\n')[0] if i >= 0 else ''
        seg = re.split(r'\n\s{0,4}\S+ \S \d+ dir', seg)[0]
        u = {h: m.group(1) for h in v['huong'] for m in [re.search(rf'\n\s+{h}: (https://\S+?\{{i\}}\.png\?t=\d+)', seg)] if m}
        if len(u) == len(v['huong']): break
        if k % 4 == 0: print(f'{k * 15}s cho', flush=True)
        time.sleep(15)
    viec = []
    for h in u:
        os.makedirs(f'{d}/{h}', exist_ok=True)
        for i in range(17):
            subprocess.run(['curl', '-s', '-L', '-m', '60', u[h].replace('{i}', str(i)), '-o', f'{d}/{h}/{i:02d}.png'], check=True)
            viec.append(f'{d}/{h}/{i:02d}.png')
    with ThreadPoolExecutor(8) as ex: kq = list(ex.map(xuong, viec))
    json.dump(dict(zip(viec, kq)), open(d + '/xuong.json', 'w'), indent=0)
    print('tai xong', len(viec), 'khung', flush=True)


# ------------------------------------------------------------------ thanh kiếm thật + xoay RotSprite
def scale2x(a):
    """EPX/Scale2x trên mảng RGBA (h, w, 4)."""
    P = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode='edge')
    B, D, E, F, H = P[:-2, 1:-1], P[1:-1, :-2], P[1:-1, 1:-1], P[1:-1, 2:], P[2:, 1:-1]
    eq = lambda x, y: (x == y).all(-1)
    c = ~eq(B, H) & ~eq(D, F)
    e0 = np.where((c & eq(D, B))[..., None], D, E); e1 = np.where((c & eq(B, F))[..., None], F, E)
    e2 = np.where((c & eq(D, H))[..., None], D, E); e3 = np.where((c & eq(H, F))[..., None], F, E)
    o = np.zeros((a.shape[0] * 2, a.shape[1] * 2, 4), a.dtype)
    o[0::2, 0::2], o[0::2, 1::2], o[1::2, 0::2], o[1::2, 1::2] = e0, e1, e2, e3
    return o


def kiem_that(nv):
    a = np.array(Image.open(f'{G}kiem_{nv}.png').convert('RGBA'))
    al = a[..., 3] > 0; ys, xs = np.nonzero(al); X = np.stack([xs, ys], 1).astype(float); c = X.mean(0)
    w, V = np.linalg.eigh(np.cov((X - c).T)); u = V[:, -1]
    t = (X - c) @ u
    vang = (a[..., 0].astype(int) - a[..., 2] > 60)[ys, xs]               # chuôi/đốc vàng
    if t[vang].mean() > 0: u = -u; t = -t                                  # u: chuôi -> mũi
    L = t.max() - t.min(); cham = c + u * t.min()
    nam = cham + u * L * 0.15                                              # chỗ nắm: giữa cán
    return a, nam, u, L


def xoay(a, nam, u, dich, W, Hh, keo=1.0):
    """Xoay kiếm (RotSprite: 3 lần scale2x, quay, lấy tâm ô) cho trục u -> dich, điểm nắm đặt tại (0,0) của ảnh ra; trả ảnh + gốc."""
    k = 8; b = scale2x(scale2x(scale2x(a)))
    im = Image.fromarray(b)
    g = np.degrees(np.arctan2(u[1], u[0]) - np.arctan2(dich[1], dich[0]))
    c = (nam * k + k / 2)
    pad = int(max(a.shape) * k * 1.5)
    nen = Image.new('RGBA', (pad * 2, pad * 2)); nen.paste(im, (int(pad - c[0]), int(pad - c[1])))
    r = nen.rotate(g, Image.NEAREST, center=(pad, pad))
    if keo != 1.0: r = r.resize((round(r.width * keo), round(r.height * keo)), Image.NEAREST)
    r = np.array(r); n = r.shape[0] // k
    o = r[k // 2::k, k // 2::k][:n, :n]
    return o, np.array([pad / k * keo, pad / k * keo])


def gan(nv, ten):
    d = f'{G}{nv}/{ten}'; X = json.load(open(d + '/xuong.json'))
    a, nam, u, L = kiem_that(nv)
    v = json.load(open(d + '/viec.json'))
    for h in v['huong']:
        os.makedirs(f'{d}/gan/{h}', exist_ok=True)
        P, U = [], []
        for i in range(17):
            x = X[f'{d}/{h}/{i:02d}.png']; f = lambda s: np.array(x[s])
            tay = (f('RIGHT ARM') + f('LEFT ARM')) / 2
            vai = (f('RIGHT SHOULDER') + f('LEFT SHOULDER')) / 2
            cang = tay - vai                                                            # cả cánh tay: vai -> nắm tay
            P.append(tay); U.append(cang / max(np.linalg.norm(cang), 1e-6))
        P, U = np.array(P), np.array(U)
        Ps = ndimage.uniform_filter1d(P, 3, axis=0, mode='nearest')                  # bớt rung khung xương
        Us = ndimage.uniform_filter1d(U, 3, axis=0, mode='nearest'); Us /= np.linalg.norm(Us, axis=1, keepdims=True)
        for i in range(17):
            body = np.array(Image.open(f'{d}/{h}/{i:02d}.png').convert('RGBA'))
            k_, g0 = xoay(a, nam, u, Us[i], *body.shape[:2])
            S = np.zeros_like(body); ox, oy = np.round(Ps[i] - g0).astype(int)
            hh, ww = k_.shape[:2]
            y0, x0 = max(oy, 0), max(ox, 0); y1, x1 = min(oy + hh, body.shape[0]), min(ox + ww, body.shape[1])
            S[y0:y1, x0:x1] = k_[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
            sa = S[..., 3:] > 0; ba = body[..., 3:] > 0
            if h == 'north':
                o = np.where(ba, body, S)                                               # nhìn sau: thân che kiếm
            else:
                o = np.where(sa, S, body)                                               # kiếm trước thân, rồi vẽ lại nắm tay
                yy, xx = np.mgrid[:body.shape[0], :body.shape[1]]
                for s in ('RIGHT ARM', 'LEFT ARM'):
                    q = np.array(X[f'{d}/{h}/{i:02d}.png'][s])
                    gan_ = ((xx - q[0]) ** 2 + (yy - q[1]) ** 2 <= 9) & ba[..., 0]
                    o[gan_] = body[gan_]
            Image.fromarray(o.astype('uint8')).save(f'{d}/gan/{h}/{i:02d}.png')
    so(nv, ten)


def so(nv, ten):
    d = f'{G}{nv}/{ten}'; v = json.load(open(d + '/viec.json')); C = 132
    W = Image.new('RGBA', (C * 17, C * 2 * len(v['huong'])), (44, 40, 52, 255))
    for r, h in enumerate(v['huong']):
        for j, p in enumerate((f'{d}/{h}', f'{d}/gan/{h}')):
            for i in range(17):
                a = Image.open(f'{p}/{i:02d}.png').convert('RGBA')
                W.paste(a, (i * C + (C - a.width) // 2, (r * 2 + j) * C + (C - a.height) // 2), a)
    W.save(d + '/so.png'); print('so', d + '/so.png')


if __name__ == '__main__':
    c, nv, ten = sys.argv[1:4]
    if c == 'gen': gen(nv, ten, sys.argv[4].split(',') if len(sys.argv) > 4 else HUONG)
    elif c == 'tai': tai(nv, ten)
    elif c == 'gan': gan(nv, ten)
