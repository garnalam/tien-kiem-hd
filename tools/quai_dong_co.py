"""Bảng hình thú Đồng Cỏ Chăn Thả.   py -X utf8 tools/quai_dong_co.py   (ở thư mục project)
   Hình PixelLab: gen_ai/ban_do/tho/dong_co/quai/<cai|be|mong|hoang>/<động tác>_<khung>.png, đều quay mặt sang phải.
   -> chien_dau/bo_hoang.png (+_khoi): 45 cột, ô 166x109, chân ở hàng 102: đứng 0-3, đi 4-11, phi 12-19, cào đất 20-27, hất sừng 28-35, trúng đòn 36, ngã 37-44.
   -> chien_dau/soi_dong_co.png (+_khoi): hàng sói của quai_tuyet.png, đổi tông lông sang xám nâu; cùng số cột.
   -> canh/tho/dong_co/bo_cai.png, bo_cai_b.png (16 khung 143x88: gặm cỏ 0-7, đi 8-15), be.png (16 khung 69x56: gặm 0-7, chạy 8-15), bo_mong.png, bo_mong_b.png (44 khung 170x102: đẩy 0-7, trượt chân 8-15, cào đất 16-23, đi 24-31, phi 32-39, gồng ghì 40-43 = bốn khung cuối của 'vat', ba khung đầu con bò quay mặt ra nên bỏ), đều kèm _khoi."""
import os, sys
sys.argv = sys.argv[:1]; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
_s = open(os.path.join(here, 'quai_san_ho.py'), encoding='utf8').read(); exec(_s[:_s.index('CH = [')].replace('ban_do/thuy/bai_san_ho/quai/', 'ban_do/tho/dong_co/quai/'))      # dùng lại khung, nho, ghep, D
OUT = 'canh/tho/dong_co/'; os.makedirs(OUT, exist_ok=True); L8 = range(1, 9)
def tong(im, nhan, cong=(0, 0, 0)):                                                          # chỉnh tông lông cho hợp nắng của map
    a = np.array(im).astype(float); a[..., :3] = (a[..., :3] * np.array(nhan) + np.array(cong)).clip(0, 255); return Image.fromarray(a.astype(np.uint8))
def co_diu(im):                                                                              # cỏ trong miệng bò: xanh chói -> xanh vàng như cỏ dưới đất
    a = np.array(im).astype(float); k = (a[..., 1] > a[..., 0] * 1.6) & (a[..., 1] > a[..., 2] * 1.6) & (a[..., 3] > 0); g = a[..., 1:2] / 200; a[..., :3] = np.where(k[..., None], np.array((150., 160, 62)) * np.clip(g, .55, 1.15), a[..., :3]); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def ra(im, p): luu(im, p + '.png'); khoi(im, p + '_khoi.png')
ra(ghep('hoang', 'bo_hoang', D('dung', 1, 2, 3, 4) + D('di', *L8) + D('chay', *L8) + D('cao', *L8) + D('hat', *L8) + ['dau_3'] + D('nga', *L8), 208, 136, (166, 109)), 'chien_dau/bo_hoang')
c = co_diu(ghep('cai', 'bo_cai', D('an', *L8) + D('di', *L8), 168, 104, (143, 88))); ra(c, OUT + 'bo_cai'); ra(tong(c, (.74, .62, .60), (4, 2, 4)), OUT + 'bo_cai_b')
ra(tong(co_diu(ghep('be', 'be', D('an', *L8) + D('chay', *L8), 88, 72, (69, 56))), (.93, .90, .92)), OUT + 'be')
m = ghep('mong', 'bo_mong', D('day', *L8) + D('truot', *L8) + D('cao', *L8) + D('di', *L8) + D('phi', *L8) + D('vat', 5, 6, 7, 8), 200, 120, (170, 102)); ra(tong(m, (.92, .94, .96)), OUT + 'bo_mong'); ra(tong(m, (.58, .66, .78), (4, 3, 4)), OUT + 'bo_mong_b')
t = Image.open('chien_dau/quai_tuyet.png').convert('RGBA'); t = t.crop((0, 0, t.width, 80)); a = np.array(t).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = (r * .3 + g * .59 + b * .11) / 255; q = np.clip(l * 1.02 - .06, 0, 1)[..., None]
giu = (r > b + 45) | (a[..., :3].max(-1) - a[..., :3].min(-1) > 90); a[..., :3] = np.where(giu[..., None], a[..., :3], np.array((30., 25, 28)) * (1 - q) + np.array((200., 186, 162)) * q); ra(Image.fromarray(a.clip(0, 255).astype(np.uint8)), 'chien_dau/soi_dong_co')
