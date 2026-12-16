"""Gen lại dáng chiêu (nhánh skill) trên nhân vật PixelLab nhập từ HÌNH MỚI (gen_ai/cuoi_ngua/nhan_vat.json 'goc').
   Giữ ý tưởng chiêu của docs/he_thong_ky_nang.md (nhánh skill); AI vẽ cả người lẫn vũ khí, không vẽ đè khung cũ.
   python tools/chieu_gen.py gen <nv> [chiêu...]   -> gửi việc (v3, 16+1 khung, 3 hướng)
   python tools/chieu_gen.py tai <nv>              -> chờ + tải về gen_ai/ky_nang/gen_lai/<nv>/<chiêu>/<hướng>/NN.png, ảnh soát
   Tốn ~12 lượt / chiêu (4 / hướng)."""
import json, os, re, subprocess, sys, time
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai

G = 'gen_ai/ky_nang/gen_lai/'
HUONG = ['east', 'south', 'north']
CHUNG = ('The {vk} keeps exactly the same shape, length and size in every frame and stays fully visible. The weapon follows the true line '
         'of the attack even when it passes over or in front of the head or face: never bend the motion to avoid the head. '
         'No magic effects, no glow, no water, no fire, no dust, only the character and the weapon.')
NHIN = {'east': 'Seen from the side, facing right: every attack goes to the right.',
        'south': 'Seen from the front, facing the viewer: every attack comes toward the viewer, down the screen.',
        'north': 'Seen from behind, facing away: every attack goes away from the viewer, up the screen.'}
VK = {'kim_kiem': 'long slender sword with a white jade hilt and long tassel', 'kim_kiem_nam': 'big broad zhanmadao sword with a gold-trimmed blade',
      'kim_giao': 'red-tasseled spear with a big leaf-shaped blade', 'kim_giao_nu': 'slender silver spear with a white tassel'}
KIEM = {
 'nhat_thiem': 'Kim Quang Nhat Thiem: sinks into a low stance with the sword drawn back at the hip, holds still for a moment, then explodes forward in one long lunging dash and thrusts the sword straight ahead at full arm length, then recovers upright',
 'mai_hoa': 'Mai Hoa Kiem Vu: steps forward and slashes rapidly back and forth five or six times in a blur, each slash a different angle, then a final big wide horizontal slash and a clean finishing pose',
 'kiem_khi': 'Kiem Khi Tram: crouches with the sword low near the ground, then swings it upward in one powerful rising slash from low to high above the head, the body rising with it, then lowers the sword',
 'ngu_kiem': 'Ngu Kiem Phi Tien: points the sword forward as if launching it, dashes a step, leaps high into the air raising the sword above the head with both hands, then plunges down and drives the sword point-first into the ground in front, then pulls it out',
 'van_kiem': 'Van Kiem Quy Tong: raises the sword straight up vertically above the head with both hands and holds it there gathering power, the body very still, then brings it down in one huge vertical cleaving strike through the center line to the ground, then rises back to a ready stance',
}
GIAO = {
 'xuyen_van': 'Long Thuong Xuyen Van: sinks into a low stance with the spear drawn back level, holds still, then charges forward in one long dash and thrusts the spear straight ahead at full length, then recovers',
 'bach_diem': 'Bach Diem Thuong Anh: stands in a firm wide stance and stabs the spear straight forward again and again very fast, six quick thrusts along the same straight line, the last thrust longest and strongest',
 'hoi_thuong': 'Phi Long Hoi Thuong: draws the spear back over the shoulder like a javelin, hurls it straight forward with the whole body, the empty throwing hand follows through, then the spear is pulled back and caught in the hand again',
 'thien_thuong': 'Thien Thuong Truy: leaps high into the air holding the spear point-down with both hands above the head, then drops and stabs the spear straight down into the ground in front, then pulls it out',
 'pha_thien': 'Kim Long Pha Thien: pulls the spear far back and coils the body low, gathering power and holding still, then thrusts one enormous straight lunge forward with the spear fully extended, holding the final pose',
}
CHIEU = {'kim_kiem': KIEM, 'kim_kiem_nam': KIEM, 'kim_giao': GIAO, 'kim_giao_nu': GIAO}


def goc(nv):
    return json.load(open('gen_ai/cuoi_ngua/nhan_vat.json', encoding='utf8'))[nv]['goc']


SUA = {   # lời dặn thêm khi gen lại một hướng bị lỗi
 ('nhat_thiem', 'south'): 'The thrust goes straight TOWARD the viewer: the sword points down the screen at the viewer, foreshortened, held by the hilt in one hand; never hold the sword sideways across the body.',
 ('nhat_thiem', 'north'): 'The thrust goes straight AWAY from the viewer, up the screen; the sword is plain polished steel, no glow, no blue color.',
 ('mai_hoa', 'south'): 'The character holds the sword ONLY by its hilt in one hand the whole time, never by the blade, never with two hands on both ends; the final slash is one wide sweep.',
 ('mai_hoa', 'north'): 'The character holds the sword ONLY by its hilt in one hand the whole time, never by the blade, never with two hands on both ends; the final slash is one wide sweep.',
 ('van_kiem', 'east'): 'The sword stays gripped in the hands in every frame and never disappears, never turns into light, water or a splash; no glow on the body, no burst, no sparks.',
 ('van_kiem', 'south'): 'The sword stays gripped in the hands in every frame and never disappears, never turns into light, water or a splash; no glow on the body, no burst, no sparks.',
 ('van_kiem', 'north'): 'The sword stays gripped in the hands in every frame and never disappears, never turns into light, water or a splash; no glow on the body, no burst, no sparks.',
 ('ngu_kiem', 'north'): 'The sword stays gripped in the hands in every frame and never disappears, never turns into light, water or a splash; no glow on the body, no burst, no sparks.',
 ('mai_hoa', 'east'): 'The sword stays gripped in the hands in every frame and never disappears, never turns into light, water or a splash; no glow on the body, no burst, no sparks.',
 ('ngu_kiem', 'south'): 'There is exactly ONE straight sword the whole time, held by the hilt; it never splits into two blades and never bends or curves.',
}


def gen(nv, ds=None):
    """ds: ['ten'] (đủ 3 hướng) hoặc ['ten:south,north'] (chỉ gen lại các hướng đó)."""
    os.makedirs(G + nv, exist_ok=True)
    viec = json.load(open(G + nv + '/viec.json')) if os.path.exists(G + nv + '/viec.json') else {}
    muon = {}
    for x in (ds or CHIEU[nv]):
        ten, _, hs = x.partition(':'); muon[ten] = hs.split(',') if hs else HUONG
    for ten, hs in muon.items():
        mo = CHIEU[nv][ten]
        hd = mo + '. ' + CHUNG.format(vk=VK[nv])
        P = {h: hd for h in ('south', 'south-west', 'west', 'north-west', 'north', 'north-east', 'east', 'south-east')}
        for h in HUONG: P[h] = hd + ' ' + NHIN[h] + ' ' + SUA.get((ten, h), '')
        v = viec.get(ten, {'lan': 0, 'chon': {}, 'anim': {}}); v.setdefault('chon', {}); v.setdefault('anim', {})
        lan = v['lan'] + 1
        for thu in range(20):
            t = ai.mcp('animate_character', dict(character_id=goc(nv), mode='v3', frame_count=16, directions=hs,
                       animation_name=f'kn_{ten}_{lan}', action_description=hd, direction_prompts=P))
            if 'job_ids' in t: break
            print('cho hang doi:', t[:120].replace('\n', ' '), flush=True); time.sleep(30)
        v['lan'] = lan; v['anim'][str(lan)] = {'ten': f'kn_{ten}_{lan}', 'huong': hs}
        for h in hs: v['chon'][h] = lan
        viec[ten] = v
        print(nv, ten, 'lan', lan, hs, '|', re.search(r'cost: [^\n]*', t).group(0), flush=True)
        json.dump(viec, open(G + nv + '/viec.json', 'w'), indent=1)


def tai(nv):
    viec = json.load(open(G + nv + '/viec.json'))
    can = [(ten, lan, a) for ten, v in viec.items() for lan, a in v['anim'].items()
           if not all(os.path.exists(f'{G}{nv}/{ten}/lan{lan}/{h}/16.png') for h in a['huong'])]
    for k in range(60):
        t = ai.mcp('get_character', dict(character_id=goc(nv)))
        xong = {}
        for ten, lan, a in can:
            i = t.find(a['ten'] + ' ')
            seg = t[i:i + 3000].split('\n\n')[0] if i >= 0 else ''
            seg = re.split(r'\n\s{0,4}\S+ \S \d+ dir', seg)[0]          # chỉ khối của đúng hoạt cảnh này
            u = {h: m.group(1) for h in a['huong'] for m in [re.search(rf'\n\s+{h}: (https://\S+?\{{i\}}\.png\?t=\d+)', seg)] if m}
            if len(u) == len(a['huong']): xong[(ten, lan)] = u
        if len(xong) == len(can): break
        if k % 4 == 0: print(f'{k * 15}s: xong {len(xong)}/{len(can)}', flush=True)
        time.sleep(15)
    for (ten, lan), u in xong.items():
        for h in u:
            d = f'{G}{nv}/{ten}/lan{lan}/{h}'; os.makedirs(d, exist_ok=True)
            for i in range(17):
                subprocess.run(['curl', '-s', '-L', '-m', '60', u[h].replace('{i}', str(i)), '-o', f'{d}/{i:02d}.png'], check=True)
    gif(nv)


def thu_muc(nv, ten, h):
    v = json.load(open(G + nv + '/viec.json'))[ten]
    p = f'{G}{nv}/{ten}/lan{v["chon"][h]}/{h}'
    return p + '_sach' if os.path.isdir(p + '_sach') else p


def sach(a, he):
    """Sửa màu, không vẽ thêm: (1) ánh xanh lam/lục lam AI tự thêm lên lưỡi -> xám thép giữ độ sáng (trừ hệ Thủy/Mộc);
       (2) bỏ mảnh lẻ nhỏ tách khỏi người (khói, chấm)."""
    import numpy as np
    from scipy import ndimage
    x = np.array(a.convert('RGBA')).astype(float); rgb = x[..., :3] / 255
    mx = rgb.max(2); mn = rgb.min(2); s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    if he not in ('thuy', 'moc'):
        xanh = (x[..., 3] > 0) & (s > 0.25) & (b > r + 0.12) & (g > r)          # lam / lục lam
        y = 0.3 * r + 0.59 * g + 0.11 * b
        tham = np.clip(y * 1.08, 0, 1)
        for c, k in ((0, 0.97), (1, 0.99), (2, 1.04)):
            x[..., c] = np.where(xanh, np.clip(tham * k, 0, 1) * 255, x[..., c])
    # khói / chấm trắng tinh không viền (AI tự thêm): mảng trắng mà quanh nó phần lớn là nền trống -> bỏ
    rgb = x[..., :3] / 255; mx = rgb.max(2); mn = rgb.min(2)
    trang = (x[..., 3] > 0) & (mn > 0.9) & (mx - mn < 0.08)
    l, n = ndimage.label(trang, np.ones((3, 3)))
    for i in range(1, n + 1):
        c = l == i; vien = ndimage.binary_dilation(c, np.ones((3, 3))) & ~c
        if (x[..., 3][vien] > 0).mean() < 0.35: x[c, 3] = 0
    al = x[..., 3] > 0
    l, n = ndimage.label(al, np.ones((3, 3)))
    if n > 1:
        sz = ndimage.sum(al, l, range(1, n + 1)); lon = np.argmax(sz) + 1
        gan = ndimage.binary_dilation(l == lon, np.ones((7, 7)), iterations=2)
        for i in range(1, n + 1):
            if i != lon and sz[i - 1] < 60 and not (gan & (l == i)).any(): x[l == i, 3] = 0
    return Image.fromarray(x.astype('uint8'))


HE = {'kim': 'kim', 'moc': 'moc', 'thu': 'thuy', 'hoa': 'hoa', 'tho': 'tho'}


def lam_sach(nv):
    viec = json.load(open(G + nv + '/viec.json'))
    for ten, v in viec.items():
        for h, lan in v['chon'].items():
            p = f'{G}{nv}/{ten}/lan{lan}/{h}'; os.makedirs(p + '_sach', exist_ok=True)
            for i in range(17):
                sach(Image.open(f'{p}/{i:02d}.png'), HE[nv[:3]]).save(f'{p}_sach/{i:02d}.png')
    print('sach xong', nv)


def soat(nv):
    """Ảnh soát: mỗi chiêu 3 hàng (ngang/xuống/lên) x 17 khung, phóng 2 lần."""
    viec = json.load(open(G + nv + '/viec.json')); F = ImageFont.truetype('ui/phong_chu/ark_pixel_12.ttf', 24)
    for ten, v in viec.items():
        d0 = f'{G}{nv}/{ten}/lan{v["lan"]}'
        if not os.path.isdir(d0): continue
        C = 132; W = Image.new('RGBA', (C * 17, C * 3 + 36), (44, 40, 52, 255)); dr = ImageDraw.Draw(W)
        dr.text((6, 4), f'{nv} · {ten} · lần {v["lan"]}   (hàng: ngang / xuống / lên)', font=F, fill=(255, 225, 150))
        for r, h in enumerate(HUONG):
            for i in range(17):
                a = Image.open(f'{d0}/{h}/{i:02d}.png').convert('RGBA')
                W.paste(a, (i * C + (C - a.width) // 2, 36 + r * C + (C - a.height) // 2), a)
        W.save(f'{d0}/soat.png')
    print('soat xong', nv)




def gif(nv, ra=None):
    """Ảnh động soát: mỗi hàng 1 chiêu, 3 cột ngang/xuống/lên, phóng 2 lần."""
    viec = json.load(open(G + nv + '/viec.json')); F = ImageFont.truetype('ui/phong_chu/ark_pixel_12.ttf', 12)
    ds = [(ten, None) for ten in viec]
    C = 256; TOP = 24; L = 110
    anh = []
    for i in range(17):
        W = Image.new('RGB', (L + 3 * C, TOP + len(ds) * C), (40, 36, 48)); d = ImageDraw.Draw(W)
        for k, t in enumerate(('ngang', 'xuống', 'lên')): d.text((L + k * C + 110, 6), t, font=F, fill=(255, 225, 150))
        for r, (ten, p) in enumerate(ds):
            if r % 2: d.rectangle([0, TOP + r * C, W.width, TOP + r * C + C - 1], fill=(48, 43, 58))
            d.text((8, TOP + r * C + 120), ten, font=F, fill=(255, 255, 255))
            for k, h in enumerate(HUONG):
                a = Image.open(f'{thu_muc(nv, ten, h)}/{i:02d}.png').convert('RGBA'); a = a.resize((a.width * 2, a.height * 2), Image.NEAREST)
                W.paste(a, (L + k * C + (C - a.width) // 2, TOP + r * C + (C - a.height) // 2), a)
        d.text((8, TOP + 4), f'khung {i:02d}', font=F, fill=(160, 160, 170))
        anh.append(W.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE))
    ra = ra or f'{G}{nv}/xem_{nv}.gif'
    anh[0].save(ra, save_all=True, append_images=anh[1:], duration=[90] * 16 + [500], loop=0, disposal=1)
    print('gif', ra)


if __name__ == '__main__':
    {'gen': lambda: gen(sys.argv[2], sys.argv[3:]), 'tai': lambda: tai(sys.argv[2]), 'soat': lambda: soat(sys.argv[2]),
     'gif': lambda: gif(sys.argv[2]), 'sach': lambda: (lam_sach(sys.argv[2]), gif(sys.argv[2]))}[sys.argv[1]]()
