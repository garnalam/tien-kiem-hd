"""Đưa 5 chiêu làm lại của kiếm nam (Thẩm Dạ, phím 1-5) vào game y như ảnh động đã duyệt: ngang tools/gif_kiem_nam_b3.py (chiêu 1), gif_kiem_nam_b3b.py (chiêu 2-5), xuống và lên tools/gif_kiem_nam_huong.py. Cách ghi: tools/ghep_canh.py.
python tools/ghep_kiem_nam.py 1|2|3|4|5 (chạy cùng lúc được), rồi n (khung người), i (biểu tượng). soi <chiêu> <east|south|north> <nhịp,..> ảnh: dán lại từ bảng đã ghi"""
import sys; sys.path.insert(0, 'tools')
import ghep_canh as gc


class Bo:
    ten, tam, bang, tep, kho = 'kim_kiem_nam', 'kn_knam', 'kiem_nam_hu', 'tools/ghep_kiem_nam.py', 'gen_ai/don_moi/kim_kiem_nam/moi/game'
    TEN = {1: 'Kim Quang Nhất Thiểm', 2: 'Mai Hoa Kiếm Vũ', 3: 'Kiếm Khí Trảm', 4: 'Ngự Kiếm Phi Tiên', 5: 'Vạn Kiếm Quy Tông'}
    HE_SO = {1: (.2, .25, .25, .2, .25, .25, 1.3), 2: (.4, .4, .35, .55, 1.8), 3: (.3, .4, .3, .3, .6, 1.5), 4: (.25, .35, .2, .2, .2, .2, 1.6), 5: (.15, .35, .4, .3, .3, .3, .3, .4, 2.7)}      # nhân sát thương từng nhát
    @property
    def P(s): import gif_kiem_nam_b3 as g; return g._P
    def bai(s, so, h): import gif_kiem_nam_huong as gd; return gd.goc(so) if h == 'east' else gd.BaiD(so, h)
    def so_nhip(s, so, h): return int(s.bai(so, h).het / gc.DT)
    def trung(s, so, h): z = s.bai(so, h); return [(float(z.that(q[0] - 1e-5)), q[1]) for q in z.H]
    def canh(s, so, h, k): import gif_kiem_nam_b3 as g, gif_kiem_nam_b3b as gb, gif_kiem_nam_huong as gd; return gd.canhd(so, h, k) if h != 'east' else g.canh(k) if so == 1 else gb.canh(so, k)
    def neo(s, c, h): return c['nguoi'][5]
    def bieu_tuong(s):
        import gif_kiem_nam_b3 as g, gif_kiem_nam_b3b as gb, numpy as np; from PIL import Image
        def sg(e): a = np.asarray(e).clip(0, 255); l = a.max(-1); return Image.fromarray(np.dstack([a / np.maximum(l, 1)[..., None] * 255, np.where(l > 70, 255, 0)]).astype(np.uint8))
        gc.bieu_tuong(s, 'kn_kiem_nam', [sg(g.den('ta3_1_0.png')[:168]), gb.mai('bong_2', 16), sg(g.den('d_trang_1/06.png')[:140]), gb.nguoi(gb.CB, gb.LUON[2]), gb.dac('cukiem_2_0.png').crop((0, 0, 112, 216))])


if __name__ == '__main__': gc.chay(Bo(), sys.argv[1:])
