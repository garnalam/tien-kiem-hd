"""Tam khung hai au (PixelLab) -> canh/thuy/ben_cang/hai_au.png (8 o ngang)."""
import zipfile, io
from PIL import Image
z = zipfile.ZipFile('gen_ai/ban_do/thuy/ben_cang/ai/ha.bin'); fs = sorted(n for n in z.namelist() if 'frame_' in n and n.endswith('.png')); print(len(fs), fs[:1])
A = [Image.open(io.BytesIO(z.read(n))).convert('RGBA') for n in fs][:8]; w, h = A[0].size; o = Image.new('RGBA', (w * len(A), h)); [o.paste(a, (i * w, 0)) for i, a in enumerate(A)]; o.save('canh/thuy/ben_cang/hai_au.png'); print(o.size)
