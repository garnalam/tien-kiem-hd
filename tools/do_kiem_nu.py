"""Dò lưỡi kiếm của kiếm nữ từng khung (như do_kiem_nam). python tools/do_kiem_nu.py tên/seed,... -> .../moi/<tên>/east_<seed>/kiem.json: [chắn tay x,y, mũi x,y, sai số, góc]"""
import sys; sys.path.insert(0, 'tools')
import do_kiem_nam as d; from do_kiem_nam import *
d.G = 'gen_ai/don_moi/kim_kiem/moi/'
_a = Image.open('gen_ai/don_moi/kim_kiem/kn1_nhat_thiem/sach/east/09.png').convert('RGBA').crop((154, 114, 199, 140))
def xoay(g):      # tâm (65,65) = chắn tay, góc 0 = mũi lên
    b = Image.new('RGBA', (130, 130)); b.paste(_a, (65 - CX, 65 - CY)); return b.resize((1040, 1040), 0).rotate(90 - g, Image.NEAREST).resize((130, 130), 0)
_q = np.array(_a); _q[(_q[..., 0] < 60) & (_q[..., 1] < 60)] = 0
CX, CY = 3, 12
d.XO = {g: np.array(xoay(g)) for g in range(0, 360, 3)}
_do0 = d.do
def do(f): q = _do0(f); u = (math.sin(math.radians(q[5])), -math.cos(math.radians(q[5]))); x, y = q[0] - 4 * u[0], q[1] - 4 * u[1]; return [round(x, 1), round(y, 1), round(x + 39 * u[0], 1), round(y + 39 * u[1], 1), q[4], q[5]]
d.do = do
if __name__ == '__main__':
    if sys.argv[1] == 'mau': _a.resize((720, 416), 0).save(sys.argv[2]); sys.exit()
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(8) as ex:
        for v, o in ex.map(d.mot, sys.argv[1].split(',')): print(v, ' '.join(f'{k}:{g}/{s:.0f}' for k, g, s in o))
