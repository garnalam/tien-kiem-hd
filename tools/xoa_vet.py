"""Nhờ PixelLab xoá vệt sáng / đá vụn AI vẽ thêm ở các khung vung nhanh (edit_image: 4 khung <=128 một lần, 10 lượt), giữ nguyên dáng.
Bản gốc cất ở <lan>/goc/. Dùng: python tools/xoa_vet.py <nv> <don> <lan> east:6,7,8 north:10   (tối đa 4 khung mỗi lần)"""
import json, os, re, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import don_gen as dg
import numpy as np
from PIL import Image

MO = ('Remove every motion trail, slash arc, glow, water streak, spark, dust and flying rock. Keep ONLY the character and the weapon, '
      'exactly the same pose, position, size and colors, with clean dark outlines; where the trail covered the body, arms or weapon, '
      'draw them complete. The weapon stays one rigid piece: {vk}. Transparent background.')


MO = os.environ.get('MO') or MO        # yêu cầu riêng (vd trả lại màu da)


def bo_cham(p, g):
    """PixelLab hay sót chấm trắng (nền trắng) ở viền: chỗ bản gốc trống thì xoá, chỗ bản gốc là viền tối thì trả lại điểm gốc."""
    a = np.array(Image.open(p).convert('RGBA')).astype(int); o = np.array(Image.open(g).convert('RGBA')).astype(int)
    h = np.pad(a[..., 3] > 127, 1); kin = h[:-2, 1:-1] & h[2:, 1:-1] & h[1:-1, :-2] & h[1:-1, 2:]
    cham = (a[..., 3] > 0) & ~kin & (a[..., :3].min(2) > 215)
    xoa = cham & (o[..., 3] < 128); tra = cham & (o[..., 3] > 127) & (o[..., :3].max(2) < 150)
    a[xoa] = 0; a[tra] = o[tra]; Image.fromarray(a.astype(np.uint8)).save(p); return int(xoa.sum()), int(tra.sum())


def lam(nv, don, lan, viec):
    d = f'{dg.G}{nv}/{don}/lan{lan}'; P = [f'{d}/{h}/{k:02d}.png' for h, ks in viec for k in ks]; assert 1 <= len(P) <= 4
    for p in P:
        g = p.replace(f'/lan{lan}/', f'/lan{lan}/../goc_lan{lan}/'); os.makedirs(os.path.dirname(g), exist_ok=True)
        if not os.path.exists(g): shutil.copy(p, g)
    w = max(Image.open(p).width for p in P); hh = max(Image.open(p).height for p in P); U = []
    for i, p in enumerate(P):        # cùng cỡ khung mới gửi chung được
        a = Image.open(p).convert('RGBA'); t = Image.new('RGBA', (w, hh)); t.paste(a, (0, 0)); q = f'{dg.G}{nv}/{don}/_gui{i}.png'; t.save(q); U.append(dg.ai.tai_len(q)); os.remove(q)
    t = dg.ai.mcp('edit_image', dict(image_urls=U, description=MO.format(vk=dg.VK[nv]), width=w, height=hh, no_background=True))
    m = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not m: raise SystemExit('LOI: ' + t[:500])
    j = m.group(1); print('job', j, flush=True)
    for _ in range(30):
        time.sleep(12); r = dg.ai.mcp('get_image', dict(job_id=j)); L = re.findall(r'https://[^\s"\\,\]]+/download[^\s"\\,\]]*', r)
        if 'completed' in r and L: break
    L = [f'https://api.pixellab.ai/mcp/images/{j}/download?index={k}' for k in range(len(P))]
    for p, u in zip(P, L):
        subprocess.run(['curl', '-sS', '-L', '--fail', '-o', p + '.tmp', u], check=True)
        a = Image.open(p + '.tmp').convert('RGBA'); c = Image.open(p); a.crop((0, 0, c.width, c.height)).save(p); os.remove(p + '.tmp'); print(p, bo_cham(p, p.replace(f'/lan{lan}/', f'/goc_lan{lan}/')))


if __name__ == '__main__':
    lam(sys.argv[1], sys.argv[2], int(sys.argv[3]), [(x.split(':')[0], [int(k) for k in x.split(':')[1].split(',')]) for x in sys.argv[4:]])
