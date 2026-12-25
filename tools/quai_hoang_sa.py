"""Bảng hình quái Hoàng Sa.   py -X utf8 tools/quai_hoang_sa.py   (ở thư mục project)
   Hình PixelLab: gen_ai/ban_do/hoa/hoang_sa/quai/<bo_cap|cuop|than_lan>/<động tác>_<khung>.png, đều quay mặt sang phải.
   -> chien_dau/bo_cap.png (+_khoi): 29 cột, ô 114x75, chân ở hàng 70: đứng 0-3, đi 4-11, chích đuôi 12-19, trúng đòn 20, ngã 21-28.
   -> chien_dau/cuop.png (+_khoi): 37 cột, ô 98x76, chân ở hàng 72: đứng 0-3, đi 4-11, chạy 12-19, chém 20-27, trúng đòn 28, cúi lục đồ 29-36.
   -> canh/hoa/hoang_sa/than_lan.png: 12 khung 56x34: nằm 0-3, chạy 4-11."""
import os, sys
sys.argv = sys.argv[:1]; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
_s = open(os.path.join(here, 'quai_san_ho.py'), encoding='utf8').read(); exec(_s[:_s.index('CH = [')].replace('ban_do/thuy/bai_san_ho/quai/', 'ban_do/hoa/hoang_sa/quai/'))      # dùng lại khung, nho, ghep, D
CH = [('bo_cap', D('dung', 1, 2, 3, 4) + D('di', *range(1, 9)) + D('danh', 1, 2, 3, 4, 5, 6, 7, 8) + ['dau_2'] + D('nga', *range(1, 9)), 208, 136, (114, 75)),
      ('cuop', D('dung', 1, 2, 3, 4) + D('di', *range(1, 9)) + D('chay', *range(1, 9)) + D('danh', *range(1, 9)) + ['dau_3'] + D('luc', *range(1, 9)), 176, 136, (98, 76))]
for k, ds, w, h, W2 in CH: im = ghep(k, k, ds, w, h, W2); luu(im, f'chien_dau/{k}.png'); khoi(im, f'chien_dau/{k}_khoi.png')
os.makedirs('canh/hoa/hoang_sa', exist_ok=True); ghep('than_lan', 'than_lan', ['chay_0'] * 4 + D('chay', *range(1, 9)), 80, 48, (56, 34)).save('canh/hoa/hoang_sa/than_lan.png')
