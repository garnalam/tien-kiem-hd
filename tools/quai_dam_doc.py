"""Bảng hình quái Đầm Độc.   py -X utf8 tools/quai_dam_doc.py   (ở thư mục project)
   Hình PixelLab: gen_ai/ban_do/hac_vuc/dam_doc/quai/<thiem|vuong|ran>/<động tác>_<khung>.png, đều quay mặt sang phải.
   -> chien_dau/thiem_yeu.png (+_khoi): 29 cột, ô 80x64, chân ở hàng 60: đứng 0-3, nhảy 4-11, lè lưỡi 12-19, trúng đòn 20, ngã 21-28.
   -> chien_dau/thiem_vuong.png (+_khoi): 29 cột, ô 180x141, chân ở hàng 135: đứng 0-3, bò 4-11, chồm lên đè 12-19, trúng đòn 20, ngã 21-28.
   -> chien_dau/ran_nuoc.png (+_khoi): 29 cột, ô 129x70, chân ở hàng 65: đứng 0-3, trườn 4-11, mổ 12-19, trúng đòn 20, ngã 21-28.
   Bỏ các khung PixelLab tự thêm hiệu ứng: thiem/dau_1 (vệt chém đỏ), vuong/dung_1 (gân trắng), vuong/dau_1 (tia lửa), ran/danh_4 (vệt tốc độ)."""
import os, sys
sys.argv = sys.argv[:1]; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
_s = open(os.path.join(here, 'quai_san_ho.py'), encoding='utf8').read(); exec(_s[:_s.index('CH = [')].replace('ban_do/thuy/bai_san_ho/quai/', 'ban_do/hac_vuc/dam_doc/quai/'))      # dùng lại khung, nho, ghep, D
L8 = range(1, 9)
def ra(im, p): luu(im, p + '.png'); khoi(im, p + '_khoi.png')
ra(ghep('thiem', 'thiem_yeu', D('dung', 1, 2, 3, 4) + D('di', *L8) + D('danh', *L8) + ['dau_3'] + D('nga', *L8), 160, 128, (80, 64)), 'chien_dau/thiem_yeu')
ra(ghep('vuong', 'thiem_vuong', D('dung', 0, 2, 3, 4) + D('di', *L8) + D('danh', *L8) + ['dau_3'] + D('nga', *L8), 224, 176, (180, 141)), 'chien_dau/thiem_vuong')
ra(ghep('ran', 'ran_nuoc', D('dung', 1, 2, 3, 4) + D('di', *L8) + D('danh', 1, 2, 3, 5, 5, 6, 7, 8) + ['nga_2'] + D('nga', *L8), 208, 112, (129, 70)), 'chien_dau/ran_nuoc')
