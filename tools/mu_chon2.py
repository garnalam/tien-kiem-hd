"""Hai mũ kiếm nam vẽ lại theo hướng thép đen, nghiêm (29/12): hộ trán cấp 1 và mũ nhánh Ảnh Kiếm (hai mẫu). python tools/mu_chon2.py"""
import sys; sys.path.insert(0, 'tools')
import mu_dep as m; from mu_dep import *
L = [('thepD_2', '1. Hộ Trán Kiếm Gãy', 'Cấp 1', 'Mảnh kiếm gãy rèn lại thành tấm thép che trán'), ('bongA_2', '5A. Mặt Sa Ảnh Kiếm', 'Cấp 30, nhánh Ảnh Kiếm', 'Khăn đen che nửa mặt, vòng thép buộc tóc'), ('bongB_2', '5B. Hắc Thiết Khôi', 'Cấp 30, nhánh Ảnh Kiếm', 'Khôi thép đen, chùm lông đen, giáp vảy che gáy')]


def bang(ra, K=5):
    from PIL import ImageFont; f = lambda n, b='b': ImageFont.truetype(f'C:/Windows/Fonts/segoeui{b}.ttf', n); w, h, T = 74, 92, 84; V = (0, 1, 2, 4, 6)
    W = Image.new('RGB', (len(V) * w * K, len(L) * (h * K + T)), (50, 60, 53)); d = ImageDraw.Draw(W)
    for j, (t, ten, cap, y) in enumerate(L):
        Y = j * (h * K + T); d.rectangle((0, Y, W.width, Y + h * K + T - 8), fill=(62, 74, 64)); d.text((20, Y + 8), ten, font=f(34), fill=(255, 214, 120)); d.text((40 + d.textlength(ten, font=f(34)), Y + 20), cap, font=f(22), fill=(165, 212, 255)); d.text((21, Y + 54), y, font=f(23, ''), fill=(238, 238, 228))
        for k, i in enumerate(V): a = lap(t, i).crop((42, 16, 42 + w, 16 + h)).resize((w * K, h * K), 0); W.paste(a, (k * w * K, Y + T - 10), a)
    W.save(ra)


def ban_do(ra):
    from phac_riu_nu_map import nen_map
    N = nen_map().copy()
    for i, c in enumerate(L):
        for k, v in enumerate((1, 6, 4)): N.alpha_composite(lap(c[0], v).resize((288, 288), 0), (330 + i * 260 + k * 78 - 144, 470 + (k % 2) * 40 - 208))
    N.crop((235, 270, 1095, 610)).convert('RGB').resize((1720, 680), 0).save(ra)


if __name__ == '__main__':
    R = 'gen_ai/trang_bi/minh_hoa/'; m.CHON = L; m.noi(); bang(R + 'mu_chon_2_chiec.png'); ban_do(R + 'mu_chon_2_chiec_ban_do.png')
