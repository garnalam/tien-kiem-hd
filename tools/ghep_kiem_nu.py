"""Đưa 5 chiêu làm lại của kiếm nữ (Yến Sương, phím 1-5) vào game y như ảnh động đã duyệt: ngang tools/gif_kiem_nu_b3.py, xuống và lên tools/gif_kiem_nu_huong.py. Cách ghi: tools/ghep_canh.py.
python tools/ghep_kiem_nu.py 1|2|3|4|5 (chạy cùng lúc được), rồi n (khung người), i (biểu tượng). soi <chiêu> <east|south|north> <nhịp,..> ảnh: dán lại từ bảng đã ghi"""
import sys; sys.path.insert(0, 'tools')
import ghep_canh as gc


class Bo:
    ten, tam, bang, tep, kho = 'kim_kiem', 'kn_knu', 'kiem_nu_hu', 'tools/ghep_kiem_nu.py', 'gen_ai/don_moi/kim_kiem/moi/game'
    TEN = {1: 'Kim Quang Nhất Thiểm', 2: 'Ngũ Hoàn Kiếm Vũ', 3: 'Kiếm Khí Trảm', 4: 'Ngự Kiếm Phi Tiên', 5: 'Vạn Kiếm Quy Tông'}
    HE_SO = {1: (.35, .35, .35, .35, 1.3), 2: (.3, .4, .3, .6, 1.9), 3: (.45, .45, .5, 2.), 4: (.3, .3, .3, .3, 1.8), 5: (.3, .6, .5, .5, .6, 2.7)}      # nhân sát thương từng nhát
    @property
    def P(s): import gif_kiem_nu_b3 as g; return g._P
    def bai(s, so, h): import gif_kiem_nu_b3 as g, gif_kiem_nu_huong as gd; return g.Bai(so) if h == 'east' else gd.BaiD(so, h)
    def so_nhip(s, so, h): return int(s.bai(so, h).het / gc.DT)
    def trung(s, so, h): z = s.bai(so, h); return [(float(z.that(q[0] - 1e-5)), q[1]) for q in z.H]
    def canh(s, so, h, k): import gif_kiem_nu_b3 as g, gif_kiem_nu_huong as gd; return g.canh(so, k) if h == 'east' else gd.canhd(so, h, k)
    def neo(s, c, h): v = c['nguoi']; return v[5] if len(v) > 5 else (256 - 120 if v[0][2] else 120, 196)
    def bieu_tuong(s): import gif_kiem_nu_b3 as g, gif_kiem_nu_huong; gc.bieu_tuong(s, 'kn_kiem_nu', [g.dac('en'), g.dac('vongd'), g.dac('dai'), g.dac('xoay', 5), g.dac('sen')])


if __name__ == '__main__': gc.chay(Bo(), sys.argv[1:])
