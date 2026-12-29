# python .../soi_net.py ảnh_ra tệp.. : bày các hình trên nền sân, phóng 2 lần (đúng cỡ trong game)
import sys; from PIL import Image, ImageDraw
R = 'gen_ai/ket_qua/kim/lam_lai/giao_nam/net/'; F = sys.argv[2:]; cot = 3 if "v" in F[0] else 5; W, H = 512, 480; n = Image.new('RGB', (cot * W, -(-len(F) // cot) * H), (132, 134, 124)); d = ImageDraw.Draw(n)
for i, f in enumerate(F): a = Image.open(R + f).convert('RGBA'); a = a.resize((a.width * 2, a.height * 2), 0); x, y = i % cot * W, i // cot * H; n.paste(a, (x + (W - a.width) // 2, y + (H - a.height) // 2), a); d.text((x + 6, y + 6), f + str(a.size), fill='black')
n.save(sys.argv[1])
