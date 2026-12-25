import sys, glob, os; from PIL import Image, ImageDraw
R = 'gen_ai/ket_qua/kim/lam_lai/kiem_nu/'; T = sys.argv[1].split(','); D = [d for t in T for d in sorted(glob.glob(f'{R}vet/d_{t}_*'))]; K = [0, 1, 2, 3, 4, 6, 8, 10, 12, 14, 16, 18, 20]
h = 130; W = Image.new('RGB', (len(K) * 146, len(D) * h)); d = ImageDraw.Draw(W)
for r, p in enumerate(D):
    for c, k in enumerate(K):
        f = f'{p}/{k:02d}.png'
        if os.path.exists(f): a = Image.open(f).convert('RGB'); W.paste(a.resize((144, round(144 * a.height / a.width)), Image.LANCZOS), (c * 146, r * h))
    d.text((3, r * h + 112), os.path.basename(p), fill='yellow')
W.save(sys.argv[2])
