"""Đưa 5 chiêu làm lại của giáo nam (Hàn Liệt, phím 1-5) vào game y như ảnh động đã duyệt: ngang tools/gif_giao_nam_b3.py, xuống và lên tools/gif_giao_nam_huong.py. Cách ghi: tools/ghep_canh.py.
python tools/ghep_giao_nam.py 1|2|3|4|5 (chạy cùng lúc được), rồi n (khung người), i (biểu tượng). soi <chiêu> <east|south|north> <nhịp,..> ảnh: dán lại từ bảng đã ghi"""
import sys; sys.path.insert(0, 'tools')
import ghep_canh as gc


class Bo:
    ten, tam, bang, tep, kho = 'kim_giao', 'kn_gnam', 'giao_nam_hu', 'tools/ghep_giao_nam.py', 'gen_ai/don_moi/kim_giao/moi/game'
    TEN = {1: 'Long Thương Xuyên Vân', 2: 'Bách Điểm Thương Ảnh', 3: 'Hoành Tảo Thiên Quân', 4: 'Thiên Thương Trụy', 5: 'Kim Long Phá Thiên'}
    HE_SO = {1: (.4, .6, 1.8), 2: (.45, .45, .4, .4, .4, 1.5), 3: (.6, .6, 2.3), 4: (.7, 2.4), 5: (.7, .9, 3.6)}      # nhân sát thương từng nhát
    goc = None
    def _g(s):      # máy dựng hướng dọc thay tạm mấy hàm chung: nhớ bản gốc để trả lại khi dựng hướng ngang; địch phụ không ghi vào hiệu ứng
        import gif_giao_nam_b3 as g
        if s.goc is None: s.goc = (g.FX, g.FY, g.kiem, g.nguoi); g.CO_PHU = False
        return g
    @property
    def P(s): return s._g()._P
    def bai(s, so, h):
        g = s._g(); import gif_giao_nam_huong as gd
        if h == 'east': g.FX, g.FY, g.kiem, g.nguoi = s.goc
        return g.Bai(so + 10) if h == 'east' else gd.BaiD(so + 10, h)
    def so_nhip(s, so, h): return int(s.bai(so, h).het / gc.DT)
    def trung(s, so, h): z = s.bai(so, h); return [(float(z.that(q[0] - 1e-5)), q[1]) for q in z.H]
    def canh(s, so, h, k):
        g = s._g(); import gif_giao_nam_huong as gd
        if h != 'east': return gd.canhd(so, h, k)
        g.FX, g.FY, g.kiem, g.nguoi = s.goc; return g.canh(so + 10, k)
    def neo(s, c, h): v = c['nguoi']; return v[5] if len(v) > 5 else (s.goc[0], s.goc[1])
    def bieu_tuong(s): g = s._g(); import gif_giao_nam_huong as gd; gc.bieu_tuong(s, 'kn_giao_nam', [g.net('mtr'), g.net('vong'), g.net('cls', 4), g.net('cots', 2).crop((40, 60, 216, 224)), g.net('rong', 0)])


if __name__ == '__main__': gc.chay(Bo(), sys.argv[1:])
