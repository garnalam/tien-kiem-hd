"""Như xoa_vet.py nhưng cắt ô 128x128 quanh người trước (khung ảnh to chỉ gửi được 1 khung / lần), xong dán lại đúng chỗ.
python tools/xoa_vet_cat.py <nv> <don> <hướng>/<lan>/<khung>@x0,y0 ...   (tối đa 4; x0,y0 = góc ô cắt; phần vệt vung ngoài ô bị xoá luôn)"""
import os, re, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import don_gen as dg
from xoa_vet import MO, bo_cham
from PIL import Image

if __name__ == '__main__':
    nv, don = sys.argv[1:3]; V = []; U = []
    for i, s in enumerate(sys.argv[3:7]):
        p, b = s.split('@'); h, l, k = p.split('/'); x, y = map(int, b.split(',')); q = f'{dg.G}{nv}/{don}/lan{l}/{h}/{int(k):02d}.png'; g = q.replace(f'/lan{l}/', f'/goc_lan{l}/'); os.makedirs(os.path.dirname(g), exist_ok=True)
        if not os.path.exists(g): shutil.copy(q, g)
        t = f'{dg.G}{nv}/{don}/_gui{os.getpid()}_{i}.png'; Image.open(g).convert('RGBA').crop((x, y, x + 128, y + 128)).save(t); U.append(dg.ai.tai_len(t)); os.remove(t); V.append((q, g, x, y))
    t = dg.ai.mcp('edit_image', dict(image_urls=U, description=MO.format(vk=dg.VK[nv]), width=128, height=128, no_background=True)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not m: raise SystemExit('LOI: ' + t[:500])
    j = m.group(1); print('job', j, flush=True)
    for _ in range(40):
        time.sleep(10); r = dg.ai.mcp('get_image', dict(job_id=j))
        if 'completed' in r: break
    for i, (q, g, x, y) in enumerate(V):
        subprocess.run(['curl', '-sS', '-L', '--fail', '-o', q + '.tmp', f'https://api.pixellab.ai/mcp/images/{j}/download?index={i}'], check=True)
        W = Image.new('RGBA', Image.open(g).size); W.paste(Image.open(q + '.tmp').convert('RGBA'), (x, y)); W.save(q); os.remove(q + '.tmp'); print(q, bo_cham(q, g))
