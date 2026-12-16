"""Xếp hiệu ứng PixelLab của phái đàn tranh (Thổ) vào chien_dau/:
- sóng âm nữ: hoa nhỏ / hoa lớn / bướm (gen_ai/ket_qua/tho/hoa_am, buom_am): song_dan_<hoa|hoa_lon|buom>, cùng kiểu xếp, thêm 3 khung cuối = búp nở.
- sóng âm nam J / JJ / JJJ (gen_ai/ket_qua/tho/am_nhan): song_dan_<nho|lon|loc>[_xuong|_len].png, 8 cột, khung 0-15 bay lặp, còn lại là tan. Bản _xuong / _len xoay sẵn.
- K chung nam nữ "Thiên Âm Phá" (gen_ai/ket_qua/tho/thien_am): thien_am_dan (0-13 tan, 14-29 ngân lặp), thien_am_tia (dây đàn giáng), thien_am_no (vòng nổ mặt đất)."""
import glob
from PIL import Image
D = 'gen_ai/ket_qua/tho/'


def doc(p): return [Image.open(q).convert('RGBA') for q in sorted(glob.glob(D + p + '/*.png'))]


def xep(F, cot, ten):
    w, h = F[0].size; W = Image.new('RGBA', (cot * w, -(-len(F) // cot) * h))
    for i, a in enumerate(F): W.paste(a, (i % cot * w, i // cot * h))
    W.save(f'chien_dau/{ten}.png'); print(ten, W.size, 'ô', (w, h), len(F), 'khung')


if __name__ == '__main__':
    for ten, bay, tan in (('nho', doc('am_nhan/nho_bay')[:16], doc('am_nhan/nho_tan')[1:]), ('lon', doc('am_nhan/bay')[:16], doc('am_nhan/tan')[1:]),
                          ('loc', doc('am_nhan/loc_vang_bay'), doc('am_nhan/loc_vang_tan'))):
        F = bay + tan; xep(F, 8, 'song_dan_' + ten)
        xep([a.rotate(-90, expand=True) for a in F], 8, f'song_dan_{ten}_xuong'); xep([a.rotate(90, expand=True) for a in F], 8, f'song_dan_{ten}_len')
    chon = lambda k, ks: [(L := doc(k))[i] for i in ks]
    for ten, bay, tan, no in (('hoa', doc('hoa_am/be_bay')[:16], doc('hoa_am/be_tan')[1:12], chon('hoa_am/be_khep', (8, 5, 3))), ('hoa_lon', doc('hoa_am/hoa_bay')[:16], doc('hoa_am/hoa_tan2')[2:12], chon('hoa_am/hoa_tan2', (4, 3, 2))),
                              ('buom', doc('buom_am/bay3')[:16], doc('buom_am/tan')[3:13], chon('buom_am/khep', (9, 7, 5)))):
        F = bay + tan + no; xep(F, 8, 'song_dan_' + ten)
        xep([a.rotate(-90, expand=True) for a in F], 8, f'song_dan_{ten}_xuong'); xep([a.rotate(90, expand=True) for a in F], 8, f'song_dan_{ten}_len')
    xep(doc('thien_am/dan_tan')[:14] + doc('thien_am/dan_ngan')[:16], 6, 'thien_am_dan')
    xep(doc('thien_am/tia_tan')[:11], 11, 'thien_am_tia'); xep(doc('thien_am/no_tron')[:12], 4, 'thien_am_no')
